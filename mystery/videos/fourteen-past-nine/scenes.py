# Chapter 1: Dish Soap ----------------------------------------------------------------
@still((1, 1), "in", "")
def so_i_washed_it_in_a_sink():
    b = trailer(.03) + mv("still", clockw(960, 200, .8)) + mv("still", sink(700, 780, 1.25, True)) + mv("bob:4,3,0", drone(700, 650, 1.0, True, False))
    return b + mv("still", soap(1240, 780, 1.1) + towel(1530, 480, 1.0)) + mv("bob:6,1.8,0", hand(480, 640, 1.0, 30, SK, SLV))


@still((2, 2), "in", "dust")
def the_wrong_folder():
    b = desk_h(.04) + mv("still", at(420, 120, 1, path("M0 40 H260 L300 0 H1080 V840 H0z", "#e0b866", K)) + sheet_t(510, 210, 880, ("STATEMENT", "Drew Kessler", "Kearney, Nebraska", "roofs, corn, weddings"), 60, 1, 640))
    return b + mv("still", at(760, 740, .8, rect(-170, -100, 340, 130, "#e9eef0", K) + path("M-170 -100 L-120 -160 H90 L170 -100z", "#8fb5c4", K) + text(-140, -30, "KESSLER", 44, RED, BD) + "".join(circ(q, 36, 32, "#23282f", K) for q in (-100, 100)))) + mv("bob:4,3,0", listener(1500, 760, 1.1, -30))


@still((3, 3), "in", "dust")
def the_brides_uncle_found_it_in_the_punch():
    b = rect(0, 0, 1920, 1080, "#f0dcd0") + "".join(path(f"M{x} 0 Q{x + 160} 190 {x + 320} 0z", c) for x, c in ((0, "#e6a5b0"), (320, "#fbf6e4"), (640, "#e6a5b0"), (960, "#fbf6e4"), (1280, "#e6a5b0"), (1600, "#fbf6e4"))) + rect(0, 780, 1920, 300, "#fbf6e9", K) + dim(.03)
    b += mv("still", ell(620, 800, 230, 40, "#d9d6cf") + path("M360 560 H880 Q870 790 620 800 Q370 790 360 560z", "#dfeef0", 'opacity=".9" stroke="#14181c" stroke-width="8"') + path("M376 620 H864 Q840 780 620 786 Q400 780 376 620z", "#f05a6b") + ell(620, 620, 244, 40, "#ff8a94"))
    b += mv("bob:7,2.4,0", at(660, 612, 1, rect(-24, -60, 46, 70, SK, 'rx="22" stroke="#14181c" stroke-width="7"') + rect(-12, -56, 24, 22, "#f0d0bc", 'rx="8"')))
    return b + mv("bob:10,1.3,0", drone(1330, 330, .9)) + mv("still", at(1160, 620, 1, rect(0, 0, 560, 300, CREAM, K) + text(40, 80, "CHECKLIST", 52, INK, BD) + text(40, 160, "[x] batteries x2", 42, INK) + text(40, 240, "[x] clean aircraft", 42, RED, BD), 3))


@still((4, 4), "in", "")
def there_was_a_man_in_there_talking():
    b = country(.03) + mv("bob:3,3.4,0", rancher(1220, 1090, 1.35, GOLD, -1))
    return b + "".join(mv(f"ripple:2.4,{i * .8}", circ(430, 780, 230, "none", 'stroke="#fff3c8" stroke-width="8"')) for i in range(3)) + mv("still", text(130, 590, "...fourteen past...", 54, INK, IT))


@still((5, 5), "in", "")
def then_the_camera_adjusted_it_was_snow():
    b = country(.04) + mv("still", rect(560, 830, 1200, 40, "#e9e4d4", K) + line("M640 870 V1080 M1680 870 V1080", "#8b979d", 17) + path("M700 340 Q1160 120 1640 340 L1560 330 Q1160 220 780 330z", RED, K) + line("M1160 220 V400", "#8b979d", 13))
    scr = country(0, True, False, False, True)
    return b + mv("still", monitor(820, 400, 720, 405, scr)) + mv("vanish:.25,.25", rect(820, 400, 720, 405, "#fff")) + mv("bob:3,2.6,0", hand(900, 880, .85, 10, SK, SLV) + hand(1420, 880, .85, -10, SK, SLV, True, 0)) + mv("wipe:.0,.4", line("M680 900 Q520 980 440 850", "#ff9a3a", 8))


@still((6, 6), "in", "")
def well_thats_my_hat():
    scr = country(0, True, False, False, True) + pickup(900, 860, 1.9, "#c9582a", True, True) + line("M1500 700 V960 M1420 760 H1900", "#6b4a30", 30)
    b = rect(0, 0, 1920, 1080, "#c9b36a", 'filter="url(#rough)"') + dim(.1) + mv("still", monitor(170, 160, 1180, 664, scr)) + mv("bob:3,3.2,0", rancher(1600, 1100, 1.3, GOLD, -1))
    return b + mv("still", at(1330, 960, 1, rect(-40, -140, 80, 170, "#2f5fb5", 'rx="14" stroke="#14181c" stroke-width="8"') + circ(0, -56, 30, "#fff") + path("M-30 -56 Q0 -90 30 -56z", RED))) + mv("appear:.45,.1", bub(1240, 170, "Well, that's my hat.", 46))


@still((7, 7), "in", "dust")
def standing_at_the_filing_cabinet():
    b = wall("#8a94a0") + rect(0, 900, 1920, 180, "#5a4a3c", 'filter="url(#wood)"') + dim(.05)
    b += mv("still", "".join(rect(260, 160 + i * 200, 520, 190, "#6b7a88", K) + rect(460, 230 + i * 200, 120, 34, "#c3cbd1", K) for i in range(4)) + rect(230, 350, 640, 210, "#7f8e9c", K) + rect(490, 430, 120, 34, "#c3cbd1", K) + "".join(rect(260 + i * 64, 300, 54, 60, ("#e0b866", "#c9a052")[i % 2], K) for i in range(9)))
    return b + mv("still", sheet_t(990, 210, 640, ("one hand up", "on the visor"), 62, 4, 600)) + mv("still", at(1300, 660, .62, pickup(0, 0, 1, "#c9582a", True, True))) + mv("bob:4,3,0", listener(1560, 780, 1.05, -26, pencil=False))


@still((8, 8), "right", "")
def like_flying_over_a_photograph():
    b = rect(0, 0, 1920, 1080, "#f1f5f8", 'filter="url(#rough)"') + path("M0 760 Q500 660 960 760 T1920 700", "none", 'stroke="#8fb5c4" stroke-width="70"') + dim(.03)
    cow = lambda x, y, c, f: at(x, y, 1, ell(0, 0, 96, 50, c, K) + ell(100, -14, 34, 26, c, K) + path("M86 -36 l-6 -24 M116 -36 l8 -22", "none", 'stroke="#14181c" stroke-width="7"') + (ell(-20, -6, 34, 20, "#fff") if c != "#fbf6e4" else ell(-20, -6, 34, 20, "#3a2a20")), 0, f)
    b += mv("still", "".join(cow(x, y, c, f) for x, y, c, f in ((300, 320, "#6b3f2a", False), (560, 260, "#23201e", True), (520, 420, "#fbf6e4", False), (800, 350, "#6b3f2a", True), (330, 500, "#23201e", False))))
    b += mv("still", "".join("".join(circ(x + 62 * math.cos(q), y + 56 * math.sin(q), 42, "#d9a320", K) for q in (0, 1.05, 2.1, 3.14, 4.2, 5.25)) + circ(x, y, 74, "#e6b32f") + "".join(ell(x + a, y + c, 26, 11, "#fff") for a, c in ((-40, -40), (30, -52), (10, 10), (-50, 26), (56, 20))) for x, y in ((1180, 560), (1400, 600), (1620, 540), (1300, 840), (1560, 850))))
    return b + mv("slide:260,60,0,1", at(900, 600, 1, "".join(line(f"M-90 {q} H90", "#8b979d", 13) for q in (-50, 50)) + rect(-40, -30, 80, 60, "#59646c", K) + "".join(circ(p, q, 42, "#23282f", 'opacity=".5"') for p in (-90, 90) for q in (-50, 50)))) + mv("slide:260,60,0,1", ell(960, 760, 110, 36, "#8b979d", 'opacity=".4"'))


@still((9, 9), "in", "")
def one_low_note():
    b = trailer(.05) + mv("bob:2,1.1,0", drone(960, 560, 1.5, True, False)) + mv("still", hand(560, 640, 1.15, 40, SK, SLV) + hand(1360, 640, 1.15, -40, SK, SLV, True, 0))
    return b + hum(960, 250, 900, 3, 34) + mv("still", at(230, 720, 1, rect(-80, -60, 160, 100, "#23282f", K) + text(-66, 6, "OUT", 60, "#7ad06b", BD)))


@still((10, 10), "in", "")
def she_said_good_man():
    b = trailer(.03) + mv("bob:3,3.2,0", pruitt(1480, 1000, 1.4, GOLD, -1, smile=True)) + mv("still", rect(0, 860, 1920, 220, "#8a9aa0", K) + sink(430, 880, .9, True) + drone(900, 800, .72, False, False) + soap(700, 860, .7) + seedcan(1690, 960, .9)) + mv("still", towel(960, 180, .9))
    return b + mv("appear:.35,.1", bub(1060, 180, "Good man.", 64))


# Chapter 2: The Early Service ----------------------------------------------------------------
@still((11, 11), "right", "")
def nine_cars_at_the_light():
    b = tulley(.02) + "".join(mv(a, light(960, 420, .8, i)) for i, a in ((0, "blink:3.2"),)) + mv("still", light(1140, 420, .8, 2))
    return b + mv("still", "".join(at(x, y, k, path("M-110 0 V-60 L-70 -110 H60 L110 -60 V0z", c, K) + path("M-64 -62 L-44 -96 H-4 V-62z M8 -62 V-96 H46 L78 -62z", "#bfe0ec", K) + circ(-60, 4, 26, "#23282f", K) + circ(64, 4, 26, "#23282f", K) + path("M-74 -112 Q0 -136 64 -112 L60 -100 H-70z", "#fff")) for x, y, k, c in ((880, 720, .8, RED), (1040, 730, .8, "#3f74b5"), (840, 810, 1.0, "#5a9a5a"), (1080, 820, 1.0, "#e0a83f"), (780, 930, 1.3, "#8a4a8a"), (1120, 945, 1.3, "#c3cbd1")))) + mv("slide:60,30,0,1", drone(330, 760, .7))


@still((12, 12), "in", "")
def i_followed_it():
    b = rect(0, 0, 1920, 1080, "#c9d6de") + rect(0, 760, 1920, 320, "#eef3f6", 'filter="url(#rough)"') + mv("still", rect(1100, 330, 520, 450, "#fbf6e9", K) + path("M1060 340 L1360 170 L1660 340z", "#8b979d", K) + rect(1270, -20, 180, 250, "#fbf6e9", K) + path("M1250 -10 L1360 -160 L1470 -10z", "#8b979d", K) + rect(1290, 540, 140, 240, "#3a2414", K) + path("M1240 540 h50 v240 h-50z M1430 540 h50 v240 h-50z", RED, K) + "".join(path(f"M{x} 640 V500 q40 -70 80 0 V640z", "#7ab5d9", K) for x in (1140, 1500)) + rect(1344, 60, 32, 110, "#8a5f3a") + rect(1314, 90, 92, 28, "#8a5f3a"))
    return b + mv("slide:240,-20,0,1", drone(330, 620, .95)) + hum(900, 420, 640, 3, 30, .9, "#8a6bd9") + dim(.02)


@still((13, 13), "in", "dust")
def every_mouth_open_on_the_same_word():
    b = church(.03) + mv("still", pews()) + mv("still", organ(540, 600, .62) + person(960, 600, .72, GOLD, 1, fill="#23282f", hat=False) + line("M990 440 L1040 330", "#23282f", 24))
    return b + hum(960, 130, 1300, 3, 26, .75, "#8a6bd9") + mv("bob:4,2.8,0", drone(960, 880, .6))


@still((14, 14), "in", "dust")
def nobody_had_told_her_to_let_go():
    b = church(.08) + mv("still", organ(800, 880, 1.75)) + mv("still", clockw(1500, 330, .8, 2, 36))
    return b + hum(800, 230, 1000, 3, 34, .85, "#8a6bd9")


@still((15, 15), "in", "dust")
def the_time_from_other_things():
    b = rect(0, 0, 1920, 1080, "#e6cfa5", 'filter="url(#rough)"') + rect(960, 0, 960, 1080, "#8fa5a0") + rect(0, 860, 1920, 220, "#7a5a40", 'filter="url(#wood)"') + rect(950, 0, 20, 1080, "#14181c") + dim(.03)
    b += mv("still", rect(150, 250, 640, 620, "#c3cbd1", K) + rect(210, 470, 520, 320, "#3a2414", K) + "".join(path(f"M{260 + i * 150} 740 q0 -90 60 -90 q60 0 60 90z", "#e0a050", K) for i in range(3)) + rect(210, 300, 520, 110, "#14181c", K) + text(320, 380, "9:14:00", 74, "#ff9a4a", BD))
    return b + mv("still", rect(1130, 820, 640, 70, "#3a444c", K) + line("M1700 820 V430 H1560", "#59636b", 26) + rect(1440, 330, 250, 150, "#14181c", K) + text(1460, 430, "9:14", 84, "#7ad06b", BD) + person(1300, 830, 1.2, GOLD, 1, fill="#c9582a", hat=False))


@still((16, 16), "in", "dust")
def even_the_mold_had_stopped():
    b = rect(0, 0, 1920, 1080, "#f0dca5") + "".join(rect(x, y, 116, 116, "#e6c98a") for x in range(0, 1920, 240) for y in range(0, 760, 240)) + rect(0, 760, 1920, 320, "#c9785a", K) + rect(980, 90, 520, 380, "#c9d6de", 'stroke="#fff" stroke-width="28"') + dim(.03)
    b += mv("still", who(430, 960, 1.3, "#e6bfa4", "#c9a06b", "curly", "#7ab5a5", GOLD, 1)) + mv("still", hand(610, 560, .8, -20, "#e6bfa4", "#7ab5a5", True) + rect(560, 480, 80, 140, "#14181c", 'rx="12" stroke="#59636b" stroke-width="6"') + text(568, 560, "9:14", 28, "#7ad06b", BD))
    b += mv("still", rect(0, 860, 1920, 220, "#b5684a", K) + at(1120, 940, 1.2, ell(0, 20, 190, 40, "#fbfaf2", K) + path("M-130 10 L20 -110 L140 10z", "#e6b56b", K) + path("M-120 0 L20 -100 L130 0", "none", 'stroke="#6baa4a" stroke-width="15"') + "".join(circ(q, r_, 13, "#5a8a7a") for q, r_ in ((-30, -20), (10, -44), (50, -16)))))
    return b + mv("still", "".join(at(x, 470, 1, ell(0, -10, 26, 12, "#f0c33a", K) + line("M-6 -20 V0 M6 -20 V0", "#14181c", 6) + ell(-4, -26, 20, 9, "#fff", 'opacity=".8"')) for x in (1080, 1190, 1370)))


@still((17, 17), "in", "")
def i_blew_the_snow_off_it():
    b = rect(0, 0, 1920, 1080, "#8a9aa5") + "".join(rect(0, y, 1920, 84, "#9aabb5", 'stroke="#7a8a94" stroke-width="6"') for y in range(0, 1080, 90)) + rect(420, 540, 1080, 400, "#8a6a4a", K) + dim(.02)
    b += mv("still", at(520, 600, 1, rect(0, 0, 880, 280, "#f4f2ea", K) + text(40, 90, "TULLEY HERALD", 78, "#23282f", BD) + line("M30 116 H850", "#23282f", 6) + rect(410, -10, 60, 300, RED, 'opacity=".8"') + typed(40, 190, 340, 70, 2, 3) + typed(500, 190, 340, 70, 2, 6)))
    b += mv("slide:760,120,.15,.75", path("M500 610 Q700 520 960 580 T1430 600 V900 Q1100 940 900 890 T500 880z", "#fff", 'stroke="#d3dce2" stroke-width="6"'))
    return b + mv("bob:8,1.6,0", drone(960, 270, 1.3)) + "".join(mv(f"pass:{(i - 3) * 60},320,1.2,{i * .17:.2f}", line(f"M{760 + i * 66} 380 v60", "#fff", 7, 'opacity=".7"')) for i in range(7))


@still((18, 18), "in", "dust")
def she_said_thirty_eight_days():
    b = rect(0, 0, 1920, 1080, "#e0b866", 'filter="url(#rough)"') + path("M0 0 H1920 V170 Q960 320 0 170z", RED) + dim(.04) + mv("bob:3,3.4,0", pruitt(480, 1060, 1.5, GOLD, 1))
    b += mv("still", at(960, 210, 1, rect(0, 0, 640, 690, CREAM, K) + rect(0, 0, 640, 230, "#8fc8e6", K) + path("M180 220 V130 L280 60 L380 130 V220z", RED, K) + text(180, 300, "OCTOBER", 60, INK, BD) + "".join(text(44 + (i % 7) * 82, 380 + (i // 7) * 70, str(i + 1), 40, RED if i == 19 else INK, BD if i == 19 else "") for i in range(31))))
    return b + mv("wipe:.3,.5", ell(960 + 44 + 5 * 82 + 24, 210 + 380 + 2 * 70 - 14, 48, 38, "none", f'stroke="{RED}" stroke-width="9"')) + mv("bob:5,2.2,0", hand(1500, 760, .95, -40, "#ecc6ac", "#5a7a4a")) + mv("appear:.6,.1", bub(230, 300, "Thirty-eight days.", 52))


@still((19, 19), "in", "")
def forty_one():
    b = country(.12, False, True) + mv("still", person(430, 850, .5, GOLD, 1, fill="#4f6f94", hat=True))
    return b + mv("pulse:.35,3", text(720, 460, "41 days", 230, YEL, BD))


@still((20, 20), "in", "dust")
def should_i_bother_buying_hay():
    b = cellar(.04) + mv("bob:3,3.4,0", tieman(960, 1040, 1.25, GOLD, 1)) + mv("bob:3,3,1", rancher(1540, 1090, 1.35, GOLD, -1)) + mv("bob:3,3.8,0", pruitt(400, 1090, 1.25, GOLD, 1))
    return b + mv("appear:.45,.1", bub(1120, 190, "Do I buy hay, or not?", 48))


@still((21, 21), "in", "")
def way_down_in_the_drain():
    b = rect(0, 0, 1920, 1080, "#a5c0b8") + "".join(rect(x, y, 116, 76, "#b5cfc6") for x in range(0, 1920, 128) for y in range(0, 640, 88)) + rect(560, 60, 700, 380, "#dfeef0", K) + dim(.08) + mv("still", clip(rect(566, 66, 688, 368, "#000"), drew(900, 560, .82, GOLD, 1, hat=None))) + mv("still", rect(0, 640, 1920, 440, "#7a5a40", 'filter="url(#wood)"') + sink(910, 820, 1.2, False, False))
    return b + hum(910, 730, 520, 3, 24, .95) + mv("still", at(1520, 640, 1, rect(-40, -120, 80, 130, "#e6a5b0", K) + line("M-10 -120 L-40 -230 M14 -120 L30 -240", "#3f74b5", 13)))


# Chapter 3: Four People and a Bird ----------------------------------------------------------------
@still((22, 22), "in", "dust")
def four_names_inside_the_ring():
    b = desk_h(.04) + mv("still", sheet_t(470, 90, 980, ("", "  Capt. Marisol Quade", "  Howard Teague", "  Benny Otero", "  Sgt. Lorna Fitch"), 64, -1, 860)) + mv("wipe:.05,.4", circ(930, 440, 330, "none", 'stroke="#8a5a2c" stroke-width="26" opacity=".6"'))
    return b + mv("still", cup(1640, 330, 1.4)) + mv("bob:4,3,0", listener(1500, 860, 1.1, -30))


@still((23, 23), "in", "")
def marisol_howard_benny_lorna():
    b = country(.04) + mv("bob:3,3.4,0", quade(300, 1060, 1.15, GOLD, 1)) + mv("bob:3,3,1", teague(760, 1060, 1.15, GOLD, 1) + at(960, 900, 1, "".join(rect(-30, -150, 90, 130, CREAM, K + f' transform="rotate({-30 + i * 22})"') for i in range(4)) + text(26, -60, "A", 50, RED, BD))) + mv("bob:4,2.2,0", benny(1200, 1060, 1.15, GOLD, -1)) + mv("bob:3,3.6,1", fitch(1640, 1060, 1.15, GOLD, -1))
    return b


@still((24, 24), "in", "dust")
def excuse_me():
    b = church(.05) + mv("still", organ(1220, 930, 1.6, True, True)) + mv("bob:3,3.4,0", quade(620, 1050, 1.4, GOLD, 1)) + mv("slide:-30,90,.2,.7", hand(1000, 640, .9, 56, "#a56f4c", "#6b7a4a"))
    return b + hum(1000, 190, 1100, 3, 28, .8, "#8a6bd9") + mv("appear:.5,.1", bub(180, 250, "I can't leave her", 50) + bub(180, 370, "like that.", 50))


@still((25, 25), "in", "")
def and_the_chord_went_on():
    b = church(.1) + mv("bob:3,3.2,0", fitch(560, 1050, 1.45, GOLD, 1)) + mv("still", hand(860, 560, .95, -8, "#ecccb8", "#6b7a4a", True) + at(860, 520, 1, rect(-44, -70, 88, 90, "#23282f", K) + rect(-28, -110, 14, 44, BRASS) + rect(14, -110, 14, 44, BRASS)) + path("M860 540 Q1010 760 1300 700 T1700 940", "none", 'stroke="#23282f" stroke-width="17"')) + mv("still", organ(1500, 860, 1.0, True, True))
    return b + hum(960, 160, 1500, 4, 34, .95, "#8a6bd9")


@still((26, 26), "in", "dust")
def the_clocks_over_there_were_fine():
    b = desk_h(.06, "#4a5a6a") + mv("still", sheet_t(330, 130, 860, ("The clocks over there", "were fine. The sun", "went around."), 62, -2, 800)) + mv("still", clockw(1440, 380, 1.15, 4, 50))
    return b + mv("slide:300,-60,0,1", circ(560, 720, 56, "#ffb03a", K)) + mv("still", path("M420 840 Q700 560 1080 840", "none", 'stroke="#59503f" stroke-width="7" stroke-dasharray="18 16"')) + mv("bob:4,3,0", listener(1360, 880, 1.1, -30))


@still((27, 27), "in", "")
def people_in_the_middle_of_something():
    b = tulley(.05) + mv("still", person(520, 960, 1.25, GOLD, 1, fill="#c98a3a", hat=False) + person(760, 960, .8, GOLD, -1, fill="#4f8a94", hat=False) + line("M600 700 L700 790", "#c98a3a", 24) + path("M800 560 l70 40 l-20 60 l-70 -30z", CREAM, K))
    b += mv("bob:3,3.2,0", teague(1400, 1080, 1.4, GOLD, -1))
    return b + "".join(mv(f"ripple:3,{i}", ell(640, 740, 380, 330, "none", f'stroke="#8a6bd9" stroke-width="9"')) for i in range(3)) + mv("still", at(1090, 1000, .8, rect(-60, -90, 90, 130, CREAM, K) + rect(-20, -80, 90, 130, CREAM, K)))


@still((28, 28), "in", "dust")
def sunflower_seeds_all_across_the_floor():
    scr = cellar(.1, True) + rect(480, 700, 960, 60, "#8a5f3a", K) + rect(520, 760, 60, 320, "#6b4a30", K) + rect(1340, 760, 60, 320, "#6b4a30", K) + "".join(rect(700 + i * 30, 670 - i * 10, 420, 22, CREAM, K) for i in range(3)) + at(900, 660, 1.0, path("M-200 40 Q-180 -90 0 -100 Q150 -90 160 40z", "#5a7a4a", K) + circ(150, -30, 82, "#b5b0a8", K)) + seedcan(1240, 690, .9, True)
    b = rect(0, 0, 1920, 1080, "#a58a68", 'filter="url(#stone)"') + dim(.15) + mv("still", monitor(170, 170, 1180, 664, scr)) + mv("bob:3,3.8,0", pruitt(1620, 1080, 1.25, GOLD, -1)) + mv("still", seedcan(1370, 1010, .8))
    return b


@still((29, 29), "in", "dust")
def a_check_by_each_one():
    b = tabletop("#8a6236", 960, 400) + mv("still", at(430, 80, 1, rect(0, 0, 1000, 900, "#f4efdc", K) + text(60, 100, "STAFF", 70, "#2a2620", BD) + "".join(text(60 + (i // 8) * 480, 200 + (i % 8) * 84, t, 44, "#3a3426") for i, t in enumerate(("cook", "cook", "guard", "guard", "guard", "driver", "typist", "the tie", "nurse", "doctor", "guard", "cook", "driver", "E. Pruitt", "labs", "labs")))))
    b += "".join(mv(f"appear:{.03 + i * .045:.3f},.03", path(f"M{840 + (i // 8) * 480} {262 + (i % 8) * 84} l18 22 l40 -50", "none", f'stroke="{RED}" stroke-width="11"')) for i in range(16))
    return b + mv("bob:6,2,0", hand(1540, 800, 1.05, -34, "#ecc6ac", "#5a7a4a"))


@still((30, 30), "in", "dust")
def thirty_four_take_away_twenty_nine():
    b = rect(0, 0, 1920, 1080, "#4a5a5a", 'filter="url(#rough)"') + rect(0, 0, 1920, 1080, "none", 'stroke="#8a5f3a" stroke-width="50"') + mv("still", text(190, 250, "34 - 29 = 5", 130, CREAM, BD))
    f = (quade, teague, benny, fitch)
    b += "".join(mv(f"appear:{.1 + i * .1:.2f},.08", h(300 + i * 330, 1060, .95, GOLD, 1)) for i, h in enumerate(f))
    return b + mv("appear:.62,.1", person(1650, 1060, 1.55, GOLD, -1, fill="#23282f", hat=True) + text(1610, 860, "?", 130, CREAM, BD))


@still((31, 31), "in", "dust")
def every_line_had_been_ticked():
    b = cellar(.05, True) + mv("still", rect(120, 700, 1680, 60, "#8a5f3a", K) + rect(180, 760, 60, 320, "#6b4a30", K) + rect(1680, 760, 60, 320, "#6b4a30", K))
    b += mv("still", at(720, 700, 1, rect(-260, -150, 520, 150, "#23282f", K) + path("M-260 -150 L-230 -440 H290 L260 -150z", "#2f3a44", K) + rect(-120, -410, 280, 230, CREAM, K) + "".join(line(f"M-90 {-370 + i * 44} h30 M-40 {-370 + i * 44} h160", INK, 7) + path(f"M-88 {-374 + i * 44} l10 12 l22 -28", "none", f'stroke="{RED}" stroke-width="7"') for i in range(4)) + rect(-220, -110, 440, 90, "#4a545c", K)) + "".join(rect(200 + i * 100, 620, 70, 80, "#59646c", K) + circ(236 + i * 100, 640, 9, "#7ad06b") for i in range(2)))
    return b + mv("still", sink(1350, 730, .62, False, False) + soap(1660, 700, .95)) + mv("pulse:.6,2.4", glow(1660, 610, 180, 190, .8))


# Chapter 4: The Man With the Beard ----------------------------------------------------------------
@still((32, 32), "in", "dust")
def captain_theres_one_more():
    b = cellar(.12, True) + mv("still", rect(700, 120, 520, 800, "#4a3424", K) + rect(740, 160, 440, 740, "#5a7a6a", K) + circ(1130, 540, 20, BRASS, K) + path("M720 850 Q960 810 1200 850 L1230 930 Q960 960 700 930z", "#a5442f", K)) + mv("bob:3,3.2,0", fitch(1500, 1080, 1.35, GOLD, -1)) + mv("bob:3,3.8,0", quade(330, 1090, 1.2, GOLD, 1))
    return b + hum(960, 540, 380, 3, 20, .7) + mv("appear:.4,.1", bub(1060, 190, "Captain, there's one more.", 48))


def radioroom(d=.1):
    b = rect(0, 0, 1920, 1080, "#7a7086", 'filter="url(#stone)"') + rect(0, 860, 1920, 220, "#4f4656", 'filter="url(#rough)"') + rect(1050, 700, 800, 50, "#8a5f3a", K) + rect(1110, 750, 50, 320, "#6b4a30", K) + rect(1750, 750, 50, 320, "#6b4a30", K)
    return b + glow(1300, 420, 700, 460, .6) + dim(d)


@still((33, 33), "in", "dust")
def a_beard_down_to_here():
    b = radioroom(.06) + mv("still", lastdrew(620, 1000, 1.45, GOLD, 1)) + mv("still", mic(1190, 610, .85)) + mv("still", recorder(1550, 580, .85, False)) + mv("still", cans(150, 1060, 1.1, 4) + cans(1240, 1060, 1.1, 5))
    return b + mv("bob:5,2.6,0", drone(260, 260, .7))


@still((34, 34), "in", "dust")
def eleven_weeks_maybe_twelve():
    b = radioroom(.1) + mv("bob:3,3,0", teague(1370, 1060, 1.5, GOLD, -1)) + mv("still", lastdrew(460, 1040, 1.4, GOLD, 1))
    return b + mv("wipe:.1,.6", line("M720 640 V920", YEL, 11) + "".join(line(f"M700 {640 + i * 46} h40", YEL, 8) for i in range(7))) + mv("appear:.5,.1", text(700, 330, "11 weeks...", 84, YEL, IT) + text(700, 440, "maybe 12", 84, YEL, IT))


@still((35, 35), "in", "")
def the_pointer_finger_stopped():
    scr = radioroom(.05) + at(960, 330, 2.0, hand(0, 0, 1, 0, "#c9b0a0", "#4a5a70", True, 0)) + mic(1500, 700, 1.4)
    b = rect(0, 0, 1920, 1080, "#4a4438") + dim(.05) + mv("still", monitor(200, 110, 1520, 855, scr)) + mv("pulse:.7,2.2", circ(1045, 480, 100, "none", f'stroke="{RED}" stroke-width="13"'))
    return b + mv("still", text(260, 900, "unknown male, 50 or 60", 60, YEL, IT))


@still((36, 36), "in", "dust")
def i_put_my_own_hand_in_my_jacket_pocket():
    b = cellar(.1) + mv("bob:2,3.8,0", drew(700, 900, 1.9, GOLD, 1)) + mv("still", rect(840, 850, 330, 230, "#45638a", K) + line("M850 866 H1160", "#2f4a6b", 11)) + mv("slide:0,110,.15,.6", clip(rect(700, 300, 700, 552, "#000"), hand(1010, 720, 1.0, 4, SK, SLV, True, 0)))
    return b + mv("bob:3,3.4,0", pruitt(1560, 1090, 1.2, GOLD, -1)) + mv("appear:.6,.1", bub(1160, 230, "You okay, Kessler?", 50))


@still((37, 37), "in", "")
def something_in_my_eye():
    b = rect(0, 0, 1920, 1080, "#4a4a58", 'filter="url(#rough)"') + glow(960, 420, 900, 560, .7) + dim(.05) + mv("bob:2,3.8,0", drew(960, 1130, 2.0, GOLD, 1))
    return b + mv("still", hand(900, 420, .8, 24, SK, SLV)) + mv("fall:260,3", ell(1040, 500, 13, 19, "#a9dcf0")) + mv("appear:.4,.1", text(1330, 380, "I kept quiet.", 60, YEL, IT))


@still((38, 38), "in", "dust")
def a_word_and_then_a_lot_of_mud():
    b = cellar(.08) + mv("bob:3,3,0", benny(430, 1070, 1.35, GOLD, 1, smile=False)) + recorder(1080, 860, 1.05)
    b += mv("still", at(760, 190, 1, rect(0, 0, 1060, 330, "#23282f", K) + wave(40, 170, 220, 60, 4, "#7ad06b", 9) + path("M300 170 q20 -30 40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0", "none", 'stroke="#8a6a4a" stroke-width="50" opacity=".8"') + wave(720, 170, 200, 60, 4, "#7ad06b", 9)))
    return b + mv("still", text(810, 300, "don't send", 50, CREAM, BD) + text(1200, 470, "(mud)", 54, "#c9a57a", IT) + text(1560, 300, "home", 50, CREAM, BD))


@still((39, 39), "in", "")
def that_team_had_gone_home():
    b = country(.06, True, False, True) + mv("still", person(780, 900, .82, GOLD, -1, fill="#6b7a4a", hat=True) + person(920, 910, .82, GOLD, -1, fill="#6b7a4a") + person(1060, 900, .82, GOLD, -1, fill="#6b7a4a", hat=False) + person(1200, 910, .82, GOLD, -1, fill="#6b7a4a", hat=True))
    return b + "".join(mv(f"ripple:2.6,{i * .6:.1f}", circ(780 + i * 140, 760, 130, "none", 'stroke="#8a6bd9" stroke-width="8"')) for i in range(4)) + mv("wipe:.1,.5", line("M1300 990 H560", RED, 11, 'stroke-dasharray="30 20"') + path("M580 960 L530 990 L580 1020", "none", f'stroke="{RED}" stroke-width="11"')) + mv("still", bub(130, 180, "Don't send them home.", 60))


@still((40, 40), "in", "")
def it_had_to_be_all_four():
    b = cellar(.1, True) + mv("bob:2,3.8,0", quade(960, 1000, 1.3, GOLD, 1)) + mv("bob:2,3.4,1", teague(330, 1090, 1.2, GOLD, 1)) + mv("bob:2,3,0", benny(1370, 1090, 1.2, GOLD, -1, smile=False)) + mv("bob:2,3.6,1", fitch(1740, 1080, 1.1, GOLD, -1))
    return b + mv("still", rect(560, 990, 800, 100, "#6b5a3a", K) + text(700, 1056, "3:40 p.m.", 54, YEL, BD)) + mv("appear:.35,.1", bub(1130, 260, "Oh.", 70))


@still((41, 41), "in", "")
def a_farmhouse_with_a_woodstove():
    b = farmhouse(.03, True) + mv("still", person(500, 960, .85, GOLD, 1, fill="#6b7a4a") + person(700, 980, .85, GOLD, -1, fill="#6b7a4a", hat=False) + person(1290, 970, .85, GOLD, 1, fill="#6b7a4a") + person(1480, 960, .85, GOLD, -1, fill="#6b7a4a", hat=False)) + mv("bob:5,2.4,0", drone(1000, 830, .55))
    return b + "".join(mv(f"rise:130,{3 + i * .6:.1f}", circ(1150 + i * 20, 160, 26 + i * 8, "#dfe6ea", 'opacity=".5"')) for i in range(3)) + snow(16)


@still((42, 42), "in", "")
def she_sang_her_the_song():
    b = rect(0, 0, 1920, 1080, "#a5683a", 'filter="url(#wood)"') + rect(90, 300, 420, 620, "#23282f", K) + rect(150, 430, 300, 220, "#ff8a2a", K) + line("M300 300 V0", "#23282f", 70) + glow(300, 540, 620, 480, .9) + dim(.05) + mv("bob:4,2.8,0", quade(1000, 1120, 1.9, GOLD, -1, smile=True))
    return b + hum(1380, 300, 800, 3, 26, .7) + "".join(mv(f"rise:200,{3 + i * .5:.1f}", text(1300 + i * 150, 620 - i * 40, "♪", 110, YEL)) for i in range(3)) + mv("still", at(620, 880, 1, rect(-110, -80, 220, 110, "#f4c6d0", K) + "".join(line(f"M{-90 + i * 23} -80 v-50", (RED, BLUE)[i % 2], 9) + ell(-90 + i * 23, -140, 6, 11, "#ffb03a") for i in range(9))))


@still((43, 43), "in", "")
def id_better_go_on_home():
    b = country(.08, True, True) + mv("wipe:.0,.5", path("M1700 600 Q1100 700 760 820 T440 800", "none", 'stroke="#ff9a3a" stroke-width="9"')) + mv("slide:-420,160,0,1", drone(1130, 560, .95, True)) + snow(20)
    return b + mv("still", rect(1430, 90, 340, 120, "#14181c", K) + rect(1460, 120, 70, 60, "#e0a83f") + rect(1770, 126, 20, 48, "#14181c") + text(1600, 172, "30%", 60, "#e0a83f", BD)) + mv("still", text(150, 230, "It was a machine.", 70, YEL, IT) + text(150, 320, "It couldn't catch anything.", 56, YEL, IT))


@still((44, 44), "in", "")
def he_wrote_the_names_in_it():
    b = country(.06, False, False, False) + mv("still", plug(700, 800, 1.25)) + mv("bob:3,3.4,0", person(1290, 960, 1.05, GOLD, -1, fill="#5a7a4a", hat=False) + person(1450, 980, 1.1, GOLD, -1, fill="#a5442f", hat=False) + person(1620, 970, 1.1, GOLD, -1, fill="#4a4f5c", hat=False))
    return b + mv("still", line("M1010 900 L1140 760", "#8a5f3a", 15)) + mv("still", at(1700, 640, .55, rect(-200, -160, 260, 160, "#e0a83f", K) + ell(90, -120, 150, 90, "#c3cbd1", K) + "".join(circ(q, 10, 40, "#23282f", K) for q in (-140, 0, 140))))


# Chapter 5: The Other Concrete ----------------------------------------------------------------
@still((45, 45), "in", "dust")
def thinner_paper():
    b = desk_h(.05) + mv("still", sheet_t(560, 170, 900, ("forty hours of it,", "and I sat in that", "cellar with the", "lights off"), 62, 3, 800, "#a59c88") + sheet_t(500, 130, 900, ("They kept me on to", "go through the", "pictures."), 66, -1, 820).replace('fill="#f4efdc"', 'fill="#f4efdc" opacity=".82"'))
    return b + mv("slide:-160,0,0,.6", rect(1460, 240, 420, 560, "#fff", 'stroke="#c9c4b5" stroke-width="5"')) + mv("bob:4,3,0", listener(1560, 780, 1.1, -30, pencil=False))


@still((46, 46), "in", "dust")
def you_get_so_you_hum_along():
    b = rect(0, 0, 1920, 1080, "#c9a57a") + "".join(line(f"M{x} 0 V860", "#b5936a", 11) for x in range(60, 1920, 120)) + rect(0, 860, 1920, 220, "#7a5a6a") + dim(.04)
    b += mv("still", rect(960, 200, 560, 700, "#dfe8ec", K) + rect(1010, 250, 460, 120, BLUE, K) + text(1120, 336, "ICE", 90, "#fff", BD) + rect(1040, 480, 400, 260, "#23282f", K) + "".join(rect(1080 + i * 74, 620 + (i % 2) * 40, 54, 54, "#d9f0f7", K) for i in range(5)) + rect(1600, 660, 250, 200, "#c3cbd1", K))
    return b + mv("bob:3,3,0", who(500, 1070, 1.4, "#c98f6b", "#3a2a1c", "short", "#5a7a94", GOLD, 1, hat=("cap", "#3f7a55"), beard="moustache", smile=True)) + hum(1240, 440, 420, 2, 22, .95, "#8a6bd9") + hum(500, 300, 400, 2, 20, .95, "#8a6bd9")


@still((47, 47), "in", "")
def it_was_concrete():
    scr = country(0, True, False, False) + plug(760, 860, 1.3, True)
    b = rect(0, 0, 1920, 1080, "#3a3440") + dim(.05) + mv("still", monitor(240, 130, 1440, 810, scr)) + mv("pulse:.6,2.4", rect(520, 590, 580, 260, "none", f'stroke="{RED}" stroke-width="13"'))
    return b + mv("still", text(1240, 230, "19 days", 74, RED, BD))


@still((48, 48), "in", "")
def i_could_read_the_q():
    b = rect(0, 0, 1920, 1080, "#b9bcba", 'filter="url(#stone)"') + mv("still", path("M0 0 H1920 V190 Q1400 330 960 230 T0 260z", "#fff") + path("M0 1080 V880 Q500 800 1000 900 T1920 840 V1080z", "#fff"))
    b += mv("appear:.05,.1", text(260, 520, "Q", 270, "#59605f", IT)) + mv("appear:.2,.1", text(450, 520, "uade", 270, "#8f9694", IT)) + mv("appear:.35,.1", text(860, 760, "Tea", 270, "#59605f", IT)) + mv("appear:.5,.1", text(1345, 760, "gue", 270, "#8f9694", IT))
    return b + mv("still", hand(1720, 800, 1.0, -40, SK, SLV)) + dim(.08)


@still((49, 49), "in", "dust")
def i_made_sure_the_office_was_locked():
    b = wall("#8a94a0") + rect(0, 900, 1920, 180, "#5a4a3c", 'filter="url(#wood)"') + dim(.1) + mv("still", rect(700, 80, 560, 840, "#5a3f28", K) + rect(760, 140, 440, 300, "#c9d6de", K) + text(800, 310, "RECORDS", 80, INK, BD) + circ(1180, 640, 34, BRASS, K) + rect(1150, 720, 60, 90, BRASS, K))
    return b + mv("bob:5,2.4,0", at(1190, 760, 1, circ(0, 90, 40, "none", f'stroke="{BRASS}" stroke-width="15"') + line("M0 50 V-10", BRASS, 15)) + hand(1230, 860, 1.05, -24, HOST_SKIN, HOST_SLEEVE))


@still((50, 50), "in", "")
def what_did_go_home():
    b = cellar(.16) + mv("still", rect(200, 760, 1520, 60, "#8a5f3a", K)) + mv("still", drone(960, 640, 1.25, False, False)) + mv("pulse:.45,3", glow(960, 640, 560, 360, .9))
    return b + mv("grow:.9", drew(250, 1120, 1.4, GOLD, 1)) + mv("appear:.45,.12", text(1250, 260, "Not them.", 84, YEL, IT)) + mv("appear:.6,.1", text(1250, 370, "Her.", 100, RED, IT))


@still((51, 51), "in", "dust")
def only_one_small_word():
    b = rect(0, 0, 1920, 1080, "#5a6b7a") + "".join(rect(x, y, 150, 150, "#4a5a68", K) for x in range(20, 1920, 170) for y in (20, 190, 360)) + rect(0, 780, 1920, 300, "#3a444c", K) + dim(.05) + mv("bob:3,2.8,0", who(420, 1050, 1.35, "#e6bfa4", "#c9522a", "curly", "#e0a83f", GOLD, 1, over=headset()))
    b += mv("still", at(760, 250, 1, rect(0, 0, 1040, 420, "#14181c", K) + text(60, 130, "don't send", 70, CREAM, BD) + text(790, 130, "home", 70, CREAM, BD) + wave(40, 280, 330, 70, 7, "#7ad06b", 9) + wave(720, 280, 280, 70, 6, "#7ad06b", 9)))
    return b + mv("vanish:.35,.1", rect(1180, 300, 250, 320, "#8a6a4a", 'opacity=".85" filter="url(#b8)"')) + mv("appear:.45,.1", text(1235, 470, "it", 150, RED, BD))


@still((52, 52), "in", "dust")
def this_guy_sounds_a_lot_like_you():
    b = rect(0, 0, 1920, 1080, "#5a6b7a") + "".join(rect(x, y, 150, 150, "#4a5a68", K) for x in range(20, 1920, 170) for y in (20, 190, 360, 530)) + dim(.06) + mv("bob:3,2.8,0", who(480, 1080, 1.5, "#e6bfa4", "#c9522a", "curly", "#e0a83f", GOLD, 1)) + mv("still", at(480, 1010, 1.3, headset())) + mv("bob:2,3.6,0", drew(1440, 1090, 1.55, GOLD, -1))
    return b + mv("appear:.25,.1", bub(110, 110, "This guy sounds a lot like you.", 46)) + mv("appear:.55,.1", bub(1160, 212, "I get that a lot.", 46))


@still((53, 53), "in", "dust")
def how_many_times_in_the_sink():
    b = cellar(.12) + mv("bob:2,3.8,0", pruitt(620, 1040, 1.6, GOLD, 1)) + mv("still", rect(0, 900, 1920, 180, "#8a5f3a", 'filter="url(#wood)"') + rect(0, 886, 1920, 22, "#c9925a", K) + seedcan(1000, 960, 1.2)) + mv("still", hand(1420, 560, 1.15, -6, SK, SLV, True, 0))
    return b + mv("appear:.5,.1", bub(1010, 180, "How many times", 48) + bub(1010, 296, "in the sink?", 48))


# Chapter 6: What Everybody Was Humming ----------------------------------------------------------------
@still((54, 54), "in", "dust")
def one_screw_at_a_time():
    b = rect(0, 0, 1920, 1080, "#c3cfd4", 'filter="url(#rough)"') + dim(.03) + mv("still", rect(180, 130, 1560, 820, "#eef3f4", K) + "".join(line(f"M{180 + i * 195} 130 V950", "#d3dce0", 5) for i in range(1, 8)))
    pr = [rect(-60, -30, 120, 60, "#9aa6ad", K), rect(-70, -9, 140, 18, "#23282f"), circ(0, 0, 34, "#4a90c0", K), line("M-60 0 H60", "#59646c", 22), rect(-26, -34, 52, 68, "#3a444c", K), ell(0, 0, 60, 12, "#23282f")]
    b += mv("still", "".join(at(280 + (i % 8) * 195, 240 + (i // 8) * 160, .85, pr[(i * 5 + i // 8) % 6] if i % 3 else circ(0, 0, 15, "#8b979d", K) + line("M-9 0 H9", "#14181c", 5), (i * 37) % 40 - 20) for i in range(32)))
    return b + mv("bob:4,2.6,0", at(1290, 640, 1, circ(0, 0, 150, "#fff", 'opacity=".35"') + circ(0, 0, 150, "none", 'stroke="#23282f" stroke-width="22"') + line("M106 106 L250 250", "#5a3f28", 40)))


@still((55, 55), "in", "")
def like_you_would_a_seashell():
    b = country(.05, False, False, False) + mv("still", path("M0 820 H700 L760 1080 H0z M1240 1080 L1300 820 H1920 V1080z", "#a58a4a", K) + rect(700, 820, 600, 260, "#5a4630", 'filter="url(#stone)"') + pipe(700, 990, 1300, 990, 60))
    return b + mv("bob:2,3.8,0", who(980, 1000, 1.45, "#d9a585", "#3a2a1c", "short", "#e0a83f", GOLD, 1, hat=("helmet", "#f4f2ea"))) + mv("still", jar(1190, 600, .9, "#8a6a42", "", False) + hand(1230, 560, .7, -60, "#d9a585", "#e0a83f", True)) + hum(1500, 420, 420, 2, 22, .95, "#8a6bd9")


@still((56, 56), "in", "")
def and_from_there_youve_got_your_pick():
    b = rect(0, 0, 1920, 1080, "#e6d9b0", 'filter="url(#rough)"') + path("M0 0 H330 Q250 300 360 560 T280 1080 H0z", "#6bb0cf", K) + "".join(path(f"M{x} {y} l50 -90 l50 90z", "#b59a6b", K) for x, y in ((700, 300), (860, 260), (1180, 380), (1420, 300), (980, 760), (1240, 820))) + dim(.03)
    b += mv("still", path("M1640 780 Q1500 800 1400 700 Q1260 600 1100 640 Q940 660 860 540 Q720 440 560 480 Q450 500 350 470", "none", 'stroke="#6bb0cf" stroke-width="30"') + circ(1640, 780, 24, INK, K) + text(1520, 870, "Tulley", 56, INK, BD) + text(1160, 560, "Snake", 50, "#2f6f94", IT) + text(560, 420, "Columbia", 50, "#2f6f94", IT) + circ(560, 480, 20, INK, K) + text(500, 580, "Portland", 50, INK, BD))
    return b + mv("slide:0,0,0,1", path("M1640 780 Q1500 800 1400 700 Q1260 600 1100 640 Q940 660 860 540 Q720 440 560 480 Q450 500 350 470", "none", f'stroke="{RED}" stroke-width="13" stroke-dasharray="34 22"')) + "".join(mv(f"ripple:3,{i}", circ(200, 480, 200, "none", f'stroke="{RED}" stroke-width="9"')) for i in range(3)) + mv("bob:4,3,0", hand(1560, 660, .8, 60, "#ecc6ac", "#5a7a4a"))


@still((57, 57), "in", "")
def was_i():
    b = rect(0, 0, 1920, 1080, "#c9d9c9") + rect(0, 0, 1920, 200, "#c9473a") + rect(1160, 60, 640, 390, "#23282f", K) + rect(1186, 86, 588, 338, "#5aa55a") + "".join(circ(1206 + (i % 24) * 24, 110 + (i // 24) * 26, 10, ("#f0c33a", "#d0402f", "#fbf6e4", "#3f74b5")[(i * 7 + i // 24) % 4]) for i in range(168)) + path("M1400 420 L1480 330 L1560 420z", "#c98a52") + dim(.03)
    b += mv("bob:3,2.6,0", who(480, 900, 1.35, "#e6b89a", "#c9522a", "bun", "#7ac0b5", GOLD, 1, over=path("M-80 -160 H80 L100 300 H-100z", "#fff", K))) + mv("bob:3,3.2,1", who(960, 960, 1.35, "#c98f6b", "#5a4a3c", "short", "#a5442f", GOLD, -1, hat=("cap", "#23304a"), beard="full"))
    return b + mv("still", rect(0, 860, 1920, 230, "#fbf6e4", K) + cup(960, 900, 1.2) + cup(1360, 920, 1.0) + rect(640, 700, 100, 150, "#3a444c", K)) + hum(480, 240, 420, 2, 20, .95, "#8a6bd9") + hum(960, 300, 420, 2, 20, .95, "#8a6bd9") + hum(1480, 300, 560, 2, 20, .95, "#fff")


@still((58, 58), "in", "")
def over_the_boys_hands():
    b = rect(0, 0, 1920, 1080, "#8fc8e6") + path("M0 700 H1920 V1080 H0z", "#8b8f94", 'filter="url(#rough)"') + "".join(line(f"M{x} 780 L{x - 120} 1080", "#f4f2ea", 11) for x in range(200, 2100, 300)) + rect(1330, 330, 420, 380, "#fbf6e9", K) + path("M1300 340 L1540 200 L1780 340z", "#8b979d", K) + rect(1520, 90, 34, 130, "#8a5f3a") + rect(1484, 126, 106, 28, "#8a5f3a") + dim(.02)
    b += mv("still", person(560, 1000, 1.5, GOLD, 1, fill=SLV, hat=True) + kid(730, 1010, .95, "stand", smile=True, top="#e0a83f")) + mv("still", rect(700, 780, 110, 60, "#23282f", K) + line("M730 780 V730 M780 780 V730", "#8b979d", 9))
    return b + mv("bob:16,2.2,0;drift:60,-30", drone(1110, 330, .85)) + mv("still", at(190, 380, 1, rect(-60, -100, 240, 150, CREAM, 'rx="30" stroke="#14181c" stroke-width="7"') + text(-34, -10, "Kay?", 64, INK, IT)))


@still((59, 59), "in", "")
def he_had_the_top_note():
    b = rect(0, 0, 1920, 1080, "#5a7a94", 'filter="url(#rough)"') + rect(1290, 160, 400, 380, "#26345a", 'stroke="#fbf6e9" stroke-width="26"') + "".join(circ(x, y, 5, "#fff") for x, y in ((1360, 260), (1500, 220), (1600, 340), (1420, 420))) + rect(0, 900, 1920, 180, "#8a5f3a", 'filter="url(#wood)"') + glow(820, 440, 700, 480, .8) + dim(.05)
    b += mv("bob:3,3,0", kid(820, 1020, 1.75, "stand", True, False, top="#c9473a")) + mv("still", phone(968, 330, .9, 14, "#d9b04a") + path("M960 420 Q1060 700 1200 960", "none", 'stroke="#d9b04a" stroke-width="13"'))
    return b + hum(820, 160, 700, 3, 24, .9, "#fff3c8")


@still((60, 60), "in", "")
def they_went_around_the_names():
    b = country(.1, False, True, False) + mv("still", plug(700, 820, 1.3)) + mv("still", glow(700, 720, 700, 420, .8)) + mv("jitter:5", at(1260, 760, 1, rect(-20, -60, 330, 120, "#e0a83f", K) + path("M-20 -36 L-200 -14 V14 L-20 36z", "#8b979d", K) + "".join(line(f"M{-180 + i * 34} -18 l20 36", "#59636b", 8) for i in range(5)) + "".join(circ(q, 96, 46, "#23282f", K) for q in (60, 240))))
    return b + mv("still", person(1660, 960, 1.05, GOLD, -1, fill="#5a7a4a", hat=False)) + mv("still", text(1050, 230, "4 days... 2...", 90, YEL, BD)) + "".join(mv(f"pass:{60 + i * 20},{160 + i * 10},1.1,{i * .2:.1f}", circ(1060, 750, 9, "#dfe3e2")) for i in range(4))


@still((61, 61), "in", "")
def a_laundry_basket():
    b = country(.02, False, False, True) + mv("bob:3,3.4,0", pruitt(1500, 1080, 1.35, GOLD, -1)) + mv("still", at(850, 960, 1.25, drone(-60, -190, .62, False, False) + drone(70, -150, .62, False, False) + "".join(line(f"M{-130 + i * 60} -120 l30 -110", "#c3cbd1", 26) for i in range(2)) + path("M150 -110 Q220 -60 210 60 L160 50 Q170 -40 120 -90z", "#3f74b5", K) + path("M-210 -110 H210 L170 90 H-170z", CREAM, K) + "".join(rect(-170 + (i % 7) * 50, -80 + (i // 7) * 60, 30, 34, "#c9bfa0") for i in range(21))) + jar(1090, 930, .7, "#8a6a42", "", False))
    return b + mv("still", clockw(1000, 200, .72, 8, 55)) + mv("appear:.5,.1", bub(1100, 190, "See you at a quarter past.", 40))


@still((62, 62), "in", "")
def gone_to_see_the_ocean():
    b = rect(0, 0, 1920, 1080, "#b58a5a", 'filter="url(#wood)"') + rect(1250, 80, 460, 420, "#c9d6de", 'stroke="#fbf6e9" stroke-width="28"') + rect(90, 320, 380, 520, "#23282f", K) + rect(140, 420, 280, 190, "#3a444c", K) + line("M280 320 V0", "#23282f", 64) + dim(.03) + mv("still", table(820, "#c9925a"))
    return b + mv("still", at(760, 800, 1, rect(0, -30, 760, 330, CREAM, K) + text(50, 70, "Gone to see", 80, INK, IT) + text(50, 170, "the ocean.", 80, INK, IT) + text(50, 254, "Back whenever.", 56, INK, IT), -3)) + mv("still", jar(1430, 900, 1.35))


@still((63, 63), "right", "")
def tire_tracks_going_off_west():
    b = rect(0, 0, 1920, 1080, "#f0b57a") + rect(0, 0, 1920, 260, "#8fb0d0", 'filter="url(#b30)"') + mv("still", circ(420, 520, 110, "#ffdf7a")) + glow(420, 520, 700, 400, .9) + path("M0 600 Q500 560 1000 590 T1920 560 V1080 H0z", "#8a6a48", 'filter="url(#rough)"') + "".join(ell(x, y, 170, 24, "#eef3f6") for x, y in ((1300, 690), (1650, 900), (180, 1000))) + dim(.02)
    b += mv("still", path("M1200 1080 Q900 820 470 610 M1420 1080 Q1000 800 490 606", "none", 'stroke="#5a4028" stroke-width="26" stroke-dasharray="26 14"'))
    return b + mv("slide:-70,-20,0,1;grow:1", at(560, 640, .5, pickup(0, 0, 1, "#3f74b5", False, False), 0, True) + "".join(circ(x, y, 13, c) for x, y, c in ((520, 570, "#a56f4c"), (560, 566, "#e6bfa4"), (620, 574, "#c98f68"), (650, 572, "#ecccb8")))) + mv("still", drew(1560, 1100, 1.25, GOLD, -1, smile=True))


@still((64, 64), "in", "")
def about_in_the_middle_in_the_dark():
    b = tube_in(.1, True) + mv("still", path("M520 1080 Q560 800 820 780 Q980 780 1010 900 L1000 1080z", SLV, K) + circ(1010, 800, 84, "#6b4a30", K) + path("M930 800 Q930 700 1016 700 Q1100 706 1096 780z", "#c9582a", K) + line("M930 940 L1080 1040", SLV, 60) + circ(1090, 1046, 30, SK, K))
    return b + "".join(mv(f"ripple:2.4,{i * .5:.1f}", ell(960, 560, 900, 520, "none", f'stroke="{HUM}" stroke-width="13"')) for i in range(4)) + mv("still", text(1310, 330, "9:14", 130, "#fff", BD))


# Chapter 7: Forty Steps ----------------------------------------------------------------
@still((65, 65), "in", "")
def she_had_saved_me_some_of_the_seeds():
    b = country(.02) + mv("still", rect(900, 700, 900, 220, "#e9e4d4", K) + rect(860, 680, 90, 260, "#c3cbd1", K) + circ(1500, 940, 90, "#23282f", K) + circ(1500, 940, 40, "#aab6bd")) + mv("still", pruitt(1230, 920, 1.15, GOLD, -1)) + mv("still", rect(900, 910, 400, 40, "#c3cbd1", K))
    return b + mv("still", at(830, 800, .95, hand(0, 0, 1, -90, "#ecc6ac", "#5a7a4a") + "".join(path(f"M{90 + i * 26} {-6 + (i % 2) * 14} q12 -16 24 0 q-12 16 -24 0z", "#3a3428", 'stroke="#d9d0b8" stroke-width="3"') for i in range(4)))) + mv("still", clockw(230, 230, .7, 9, 16))


@still((66, 66), "right", "")
def i_could_hear_it_fine_from_the_street():
    b = tulley(.03, False) + mv("still", light(960, 420, .8, 2)) + mv("still", "".join(at(x, y, 1.1, path("M-110 0 V-60 L-70 -110 H60 L110 -60 V0z", c, K) + path("M-64 -62 L-44 -96 H-4 V-62z M8 -62 V-96 H46 L78 -62z", "#bfe0ec", K) + circ(-60, 4, 26, "#23282f", K) + circ(64, 4, 26, "#23282f", K)) for x, y, c in ((820, 780, RED), (1070, 800, "#5a9a5a"), (1150, 960, "#e0a83f"))))
    b += mv("still", path("M250 960 q40 -50 90 -20 l70 -50 l-20 60 l60 40 l-90 -4 q-60 20 -110 -26z", "#7a4a2a", K)) + mv("still", person(620, 1010, 1.0, GOLD, 1, fill=SLV, hat=True))
    return b + hum(1400, 220, 900, 3, 30, .95, "#8a6bd9")


@still((67, 67), "in", "")
def it_was_me_being_tidy():
    b = rect(0, 0, 1920, 1080, "#4a8aa5") + rect(0, 0, 1920, 1080, "#2f6f94", 'filter="url(#rough)" opacity=".5"') + dim(.04) + mv("still", sink(420, 330, .8, True)) + mv("wipe:.1,.8", path("M420 480 V640 Q440 760 640 760 Q860 760 900 880 Q960 1000 1300 960 Q1620 920 1700 640", "none", f'stroke="{HUM}" stroke-width="26"'))
    g_ = lambda x, y, t: mv(f"appear:{t},.08", at(x, y, 1, path("M-60 -130 H60 L46 40 H-46z", "#dff4fa", K) + path("M-52 -70 H52 L44 32 H-44z", HUM)))
    return b + g_(1000, 420, .4) + g_(1240, 420, .5) + g_(1480, 420, .6) + mv("appear:.7,.08", cup(1700, 440, 1.2, "#f7f8f4", HUM))


@still((68, 68), "in", "")
def every_beach_to_themselves():
    b = rect(0, 0, 1920, 1080, "#8fd3ea") + circ(1500, 220, 90, "#ffe07a") + rect(0, 470, 1920, 240, "#2f94b5", 'filter="url(#rough)"') + path("M0 700 Q500 650 1000 700 T1920 690 V1080 H0z", "#f0dca0", 'filter="url(#rough)"') + dim(.01)
    ppl = "".join(person(560 + i * 240, 930, .95, GOLD, 1 if i % 2 else -1, fill="#6b7a4a", hat=i == 1) for i in (0, 1, 3)) + person(1040, 720, .7, GOLD, -1, fill="#e0704a", hat=False)
    return b + "".join(mv(f"slide:{60 - i * 30},0,0,1", path(f"M{200 + i * 560} {600 + i * 40} q50 -26 100 0 t100 0 t100 0", "none", 'stroke="#fff" stroke-width="11" opacity=".8"')) for i in range(3)) + mv("still", ppl) + mv("still", at(1540, 880, .9, pickup(0, 0, 1, "#3f74b5"))) + mv("still", at(300, 960, 1, phone(0, 0, .8, 80, "#23282f") + text(110, 24, "Kay", 60, "#7a5a2c", IT)))


@still((69, 69), "in", "dust")
def well_there_he_is():
    b = rect(0, 0, 1920, 1080, "#d9d4c4", 'filter="url(#rough)"') + rect(0, 0, 1920, 150, RED, K) + text(120, 110, "DAIRY", 100, "#fff", BD) + mv("still", rect(640, 220, 900, 760, "#8fb5c4", K) + clip(rect(650, 230, 880, 740, "#000"), who(1090, 1010, 1.55, "#c9a58c", "#7a6a58", "long", SLV, GOLD, -1, beard="full")) + path("M700 240 L900 240 L660 640 V340z M1000 240 h60 L720 960 h-60z", "#fff", 'opacity=".3"'))
    return b + dim(.03) + mv("still", jar(250, 960, 1.3) + jar(440, 980, 1.1)) + mv("still", person(1720, 1060, 1.3, GOLD, -1, fill=SLV, hat=False)) + mv("appear:.45,.1", text(690, 940, "unknown male, 50 or 60", 52, "#fff", IT))


@still((70, 70), "in", "dust")
def only_the_word_tulley():
    b = desk_h(.05) + mv("still", at(400, 110, 1, rect(0, 0, 1120, 860, "#f4efdc", K) + text(70, 130, "STATEMENT", 84, "#2a2620", BD) + text(70, 270, "Name:  D. Kessler", 60, "#3a3426") + text(70, 400, "Address:", 60, "#3a3426") + rect(70, 440, 980, 330, "#fffdf2", K) + text(110, 540, "Tulley", 74, "#59503f") + text(420, 700, "Tulley", 92, INK, BD)))
    return b + mv("wipe:.1,.3", path("M500 660 L800 600 M500 610 L800 664", "none", f'stroke="{RED}" stroke-width="11"')) + mv("bob:4,3,0", listener(1420, 840, 1.1, -30))


@still((71, 71), "in", "")
def i_hadnt_heard_a_bird_since_october():
    b = tube_in(.02, False) + mv("still", ell(960, 540, 420, 290, "#8fc8e6", K) + clip(ell(960, 540, 414, 284, "#000"), rect(500, 620, 920, 260, "#7fb55a", 'filter="url(#rough)"') + circ(1220, 390, 50, "#ffe07a") + at(980, 700, .35, pickup(0, 0, 1, "#5a9a5a")))) + mv("still", glow(960, 540, 900, 600, .8))
    bird = lambda x, y, s: path(f"M{x} {y} q{20 * s} {-24 * s} {40 * s} 0 q{20 * s} {-24 * s} {40 * s} 0", "none", 'stroke="#14181c" stroke-width="8"')
    return b + mv("slide:120,-30,0,1", bird(760, 430, 1) + bird(860, 380, .8)) + mv("slide:-60,20,0,1", bird(1000, 440, 1)) + mv("still", lastdrew(300, 1110, 1.1, GOLD, 1))


@still((72, 72), "in", "")
def its_your_side():
    b = rect(0, 0, 1920, 1080, "#8fc8e6") + rect(0, 560, 1920, 520, "#7fb55a", 'filter="url(#rough)"') + "".join(rect(x, 330, 300, 260, c, K) + path(f"M{x - 30} 340 L{x + 150} 210 L{x + 330} 340z", "#7a4a3a", K) + rect(x + 110, 450, 80, 140, "#5a3a28", K) for x, c in ((120, "#f0dca5"), (1480, "#e6a58a"))) + dim(.01)
    b += mv("slide:300,0,0,1", person(620, 860, .95, GOLD, 1, fill="#c98a3a", hat=True) + path("M700 860 L820 740", "none", 'stroke="#59636b" stroke-width="13"') + rect(800, 800, 150, 70, RED, K) + circ(830, 876, 28, "#23282f", K) + circ(930, 876, 28, "#23282f", K))
    b += mv("still", person(1290, 820, .85, GOLD, -1, fill="#8a4a8a", hat=False) + kid(1420, 830, .55, top=BLUE, smile=True) + path("M200 960 h60 l20 -40 h90 l20 40 h60 v40 H200z", "#23282f", K))
    return b + mv("still", path("M0 0 H1920 V1080 H0z M960 540 m-900 0 a900 500 0 1 0 1800 0 a900 500 0 1 0 -1800 0z", "#1f191f", 'fill-rule="evenodd"'))


@still((73, 73), "in", "")
def never_past_where_my_hand_would_reach():
    b = tube_in(.04, True) + mv("still", "".join(ell(960 + (-1) ** i * 70, 1030 - i * 56, 40 - i * 4, 14 - i, "#5a4a54") for i in range(7)) + text(1290, 940, "40 steps", 76, YEL, BD)) + mv("bob:5,3,0", hand(800, 620, 1.1, 18, "#c9a58c", SLV))
    return b + mv("still", at(1450, 330, .8, ell(0, 0, 270, 160, "#fff6dc", 'opacity=".92"') + kid(-40, 130, .55, top="#e0a83f", smile=True) + path("M60 -70 L110 -20 L60 50 L20 -20z", RED, K) + path("M60 50 q20 40 -10 70", "none", 'stroke="#14181c" stroke-width="5"'))) + hum(620, 900, 420, 2, 20, .8)


@still((74, 74), "in", "dust")
def i_felt_sorry_for_the_guy():
    b = desk_h(.08, "#4a5a6a") + mv("still", sheet_t(300, 120, 760, ("I'd thought that the", "man in the chair was", "waiting for help."), 56, -2, 800)) + mv("still", clip(rect(1130, 180, 520, 640, "#000"), radioroom(.05) + lastdrew(1390, 860, 1.1, GOLD, 1)) + rect(1130, 180, 520, 640, "none", 'stroke="#fffdf2" stroke-width="24"') + cans(400, 850, .9, 5))
    return b + mv("bob:4,3,0", listener(1080, 860, 1.1, -30, pencil=False))


@still((75, 75), "in", "")
def forty_steps_to_go():
    b = radioroom(.08) + mv("still", rect(230, 120, 440, 800, "#5a7a6a", K) + circ(620, 540, 20, BRASS, K) + path("M200 860 Q450 800 700 860 L730 950 Q450 980 170 950z", "#a5442f", K)) + mv("bob:2,4,0", lastdrew(1130, 1100, 1.55, GOLD, -1))
    return b + mv("still", glow(450, 860, 420, 90, .7)) + mv("still", cans(1520, 1070, 1.1, 5)) + "".join(mv(f"rise:90,{3 + i * .5:.1f}", text(330 + i * 110, 780, "♪", 74, YEL)) for i in range(3)) + mv("still", text(790, 250, "11 weeks", 90, YEL, BD))


@still((76, 76), "in", "dust")
def nine_copies():
    b = radioroom(.05) + mv("still", mic(1190, 610, .85)) + recorder(1560, 580, .85) + mv("bob:3,3,0", lastdrew(560, 1090, 1.4, GOLD, 1))
    return b + mv("still", "".join(at(1080 + (i % 3) * 180, 1000 - (i // 3) * 82, 1, rect(0, 0, 164, 74, ("#e0a83f", "#c9785a", "#7a94a5")[i // 3], K) + circ(50, 38, 15, CREAM, K) + circ(112, 38, 15, CREAM, K)) for i in range(9))) + mv("appear:.4,.1", bub(130, 190, "Leave it dirty.", 70))


@still((77, 77), "in", "dust")
def going_back_through_his_notes():
    b = tabletop("#5a5068", 960, 420, .8) + mv("still", notebook(420, 260, 2.1, -4, 9) + jar(1600, 420, 1.1)) + mv("slide:-260,-20,.2,.7", path("M960 330 Q1200 250 1360 340 V950 Q1200 880 960 960z", CREAM, K))
    return b + mv("bob:5,2.4,0", hand(1300, 830, 1.1, -30, "#c9a58c", SLV))


@still((78, 78), "in", "dust")
def the_first_week_of_september():
    b = rect(0, 0, 1920, 1080, "#c9b48a", 'filter="url(#rough)"') + dim(.04) + mv("still", line("M160 700 H1780", INK, 15) + "".join(line(f"M{x} 660 V740", INK, 11) for x in (420, 960, 1500)))
    b += mv("still", text(300, 820, "Sept 3", 64, INK, BD) + text(850, 820, "Sept 9", 64, INK, BD) + text(1390, 820, "Sept 19", 64, INK, BD) + at(420, 600, .42, rect(-160, -340, 320, 380, "#dfe8ec", K) + rect(-130, -310, 260, 90, BLUE, K) + text(-70, -240, "ICE", 80, "#fff", BD)) + drone(960, 540, .7) + at(1500, 620, .42, plug(0, 0, 1)))
    return b + hum(420, 340, 380, 2, 22, .95, "#7a5ad0") + mv("pulse:.6,2.2", circ(420, 700, 74, "none", f'stroke="{RED}" stroke-width="13"')) + mv("appear:.45,.1", text(230, 950, "before I flew", 70, RED, IT))


@still((79, 79), "in", "")
def giving_it_to_us_over_the_air():
    b = country(.05, False, True, True) + "".join(mv(f"ripple:3,{i * .75:.2f}", ell(430, 790, 620, 420, "none", f'stroke="{HUM}" stroke-width="11"')) for i in range(4)) + mv("still", "".join(rect(x, 700, 130, 210, "#23282f", K) + circ(x + 65, 770, 38, "#59636b", K) + circ(x + 65, 860, 26, "#59636b", K) for x in (800, 1000)))
    return b + mv("still", "".join(person(1190 + i * 130, 970 + (i % 2) * 40, .85, GOLD, -1, fill=("#5a7a4a", "#4a4f5c", "#a5442f", "#4f8a94", "#c98a3a")[i], hat=i % 2 == 0) + cup(1190 + i * 130 - 50, 850 + (i % 2) * 40, .34) for i in range(5))) + mv("still", glow(1300, 760, 620, 360, .7))


@still((80, 80), "in", "dust")
def number_four_on_the_label():
    b = desk_h(.06) + mv("still", at(380, 120, 1, rect(0, 0, 780, 840, "#e0b866", K)) + sheet_t(430, 180, 660, ("there's my voice,", "and there's", "something under it"), 54, -1, 720)) + mv("still", at(1230, 340, 1, rect(0, 0, 430, 300, "#d9c08a", K) + rect(50, 50, 330, 200, "#23282f", 'rx="16" stroke="#59636b" stroke-width="6"') + rect(80, 72, 270, 90, CREAM) + text(190, 142, "4", 80, RED, BD) + circ(140, 206, 22, CREAM) + circ(290, 206, 22, CREAM), 4))
    return b + hum(1450, 250, 400, 2, 18, .8) + mv("bob:4,3,0", listener(1330, 780, 1.1, -24, pencil=False))


@still((81, 81), "in", "")
def somebody_brought_it_home():
    b = rect(0, 0, 1920, 1080, "#e0b87a") + rect(0, 760, 1920, 320, "#a5683f", 'filter="url(#wood)"') + rect(180, 130, 480, 400, "#26345a", 'stroke="#fbf6e9" stroke-width="28"') + rect(1340, 100, 420, 760, "#dfe8ec", K) + line("M1340 380 H1760", "#14181c", 8) + line("M1390 200 V330 M1390 440 V620", "#8b979d", 17) + dim(.06)
    b += mv("still", rect(700, 740, 560, 50, "#7a4a2a", K) + at(980, 740, 1, rect(-190, -180, 380, 180, "#c9473a", 'rx="22" stroke="#14181c" stroke-width="9"') + circ(-90, -90, 60, "#23282f", K) + rect(10, -140, 150, 60, "#ffdf90", K) + circ(50, -40, 18, CREAM, K) + circ(120, -40, 18, CREAM, K)))
    return b + hum(980, 470, 620, 3, 24, .9, "#7a5ad0") + mv("pulse:.4,3", glow(980, 640, 420, 300, .7))


@still((82, 82), "in", "")
def tell_me_thats_just_the_room():
    b = rect(0, 0, 1920, 1080, "#2c2a40", 'filter="url(#rough)"') + glow(960, 480, 760, 560, .9) + mv("still", mic(960, 620, 2.0)) + mv("pulse:.6,4", circ(1140, 940, 17, "#ff4a3a"))
    return b + hum(960, 200, 1500, 2, 14, .35, HUM, 4.5) + mv("still", person(330, 1060, 1.4, GOLD, 1, fill="#3f5474", hat=False)) + dim(.05)
