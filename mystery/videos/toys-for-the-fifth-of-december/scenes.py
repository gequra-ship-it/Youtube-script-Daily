# Chapter 1: The Free Toy -----------------------------------------------------------------
@still((1, 1), "in", "")
def something_with_bells_on():
    b = lane(.05) + mv("drift:80,0", hims(760, 1010, 1.3)) + mv("still", wren(1560, 1000, 1.0))
    return b + mv("still", tag(1130, 130, "the fifth of December", 54))


@still((2, 2), "in", "dust")
def an_order_book_in_a_damp_box():
    b = base(.12) + bdesk(700) + mv("still", obook(960, 760, .95, pencil_(("3 tops         1.20", "1 doll         4.80", "2 trains       9.60", "Mar. 6 geese   7.20"), c="#7a3f6a"), pencil_(("Kranz's Toys,", "Church Lane, Hallbruck.", "", "My name is", "Matthias Lindner.", "I'm thirty-six,", "I think. I carve.")), -2)) + mv("still", shav(4, 14, 560, 1400, 640, 1040))
    return b + mv("still", listener(1700, 860, 1.05, -30, pencil=False))


@still((3, 3), "in", "")
def an_older_thing_under_it():
    b = base(.12) + bdesk(780) + mv("still", at(960, 130, 1, rect(0, 0, 560, 560, "#fdfbf3", K) + rect(0, 0, 560, 260, "#8fc3e0", K) + circ(280, 190, 60, "#fff", K) + circ(280, 104, 40, "#fff", K) + path("M300 104 l44 8 l-44 8z", "#f0862e") + circ(268, 96, 5, INK) + circ(292, 96, 5, INK) + rect(248, 40, 64, 40, INK) + rect(236, 74, 88, 10, INK) + text(40, 340, "NOVEMBER", 60, RED, BD) + "".join(text(40 + (i % 7) * 72, 410 + (i // 7) * 50, str(i + 1), 34, INK) for i in range(21))))
    return b + mv("still", at(560, 930, 1.2, ell(0, 20, 190, 40, "#fdfdf8", K) + path("M-120 10 L0 -80 L120 10z", "#f0dcae", K) + path("M-120 10 H120 V30 H-120z", "#f0c02e", K))) + mv("still", listener(300, 900, 1.0, 30, pencil=False))


@still((4, 4), "right", "")
def his_knife_was_still_stuck_in_a_duck():
    b = bench_(.04) + mv("still", matt(1340, 1010, 1.4, GOLD, -1)) + mv("still", rect(0, 840, 1920, 240, "#a5784a", 'filter="url(#wood)"') + line("M0 840 H1920", "#14181c", 9) + shav(3, 22, 80, 1840, 880, 1060) + cow(300, 930, 1.1) + goose(960, 960, 1.15) + line("M940 900 L1010 760", "#14181c", 30) + line("M966 846 L1010 760", "#8a4a2a", 19) + line("M940 900 L964 850", "#dfe6ea", 15))
    return b + mv("still", lampo(620, 830, .8))


@still((5, 5), "right", "")
def they_all_put_on_the_same_red_cap():
    b = shopf(.06) + mv("still", "".join((matt if i == 1 else man)(200 + i * 380, 1090 - i % 2 * 30, 1.0, **({"red": True} if i == 1 else {"i": i, "hat": False, "rim": GOLD})) + ("" if i == 1 else at(200 + i * 380, 1090 - i % 2 * 30, 1.0, cap_())) for i in range(5)))
    return b + mv("still", at(960, 960, 1, rect(-19, -80, 38, 80, "#fdf6dc", K)) + ell(1340, 960, 34, 28, "#a5683a", K)) + mv("flicker:.3", ell(960, 856, 11, 24, "#ffb02e") + glow(960, 860, 120, 100, .7))


@still((6, 6), "in", "")
def written_in_charcoal():
    b = shopf(.12) + mv("still", kranz(560, 1080, 1.1, GOLD, 1, red=True) + boots(300, 1050, 1.1, "#23262b") + matt(1330, 960, 1.35, GOLD, -1, red=True)) + mv("still", rect(900, 860, 1020, 220, "#7a4a2a", 'filter="url(#wood)"') + spike(1720, 960, .85, 7))
    return b + mv("still", rect(980, 760, 190, 110, "#8b979d", K) + text(1000, 830, "9.60", 48, "#f4fbf4", BD)) + mv("still", slip(1000, 890, ("Anton Haas",), .75, -3, 520, 170))


@still((7, 7), "in", "dust")
def anton_haas_a_boat():
    b = tabletop("#8a5f3a") + mv("still", slip(520, 210, ("ANTON HAAS", "A BOAT"), 1.5, -3, 520, 330, 72)) + mv("still", shav(6, 14)) + mv("still", hand(330, 760, 1.0, 34, MS, "#4a5a3f"))
    return b + mv("appear:.35,.1", bub(760, 860, "Who do I bill for this?", 52)) + mv("appear:.6,.1", tag(1360, 160, "no charge", 60, RED))


# Chapter 2: The Man Who Gave at Night ----------------------------------------------------
@still((8, 8), "in", "")
def he_put_gold_in_at_the_window():
    b = rect(0, 0, 1920, 1080, "#26345f") + stars(60, 420, 9) + circ(1640, 190, 74, "#fff3d0") + rect(0, 520, 1100, 560, "#e6cfa0", E9) + path("M0 520 H1100 V460 H0z", "#c98a5a", K) + path("M520 1000 V700 Q520 600 640 600 Q760 600 760 700 V1000z", "#5a3f2a", E9) + "".join(at(q, 1000, .62, kid(0, 0, 1, hair=h, top=c, legs=c, skin="#d9a583", girl=True, shut=True)) for q, h, c in ((560, "#23180f", "#a5503f"), (640, "#3a2414", "#4a7a9a"), (720, "#23180f", "#c98a3a"))) + rect(0, 1000, 1920, 80, "#8a7a5a", K)
    b += mv("still", who(1330, 1090, 1.45, "#c98f6b", "#f4f2ea", "short", "#a5302b", ICE, -1, beard="full", old=True, over=path("M-80 -430 Q-70 -560 0 -620 Q70 -560 80 -430z", "#fdf6dc", K) + rect(-9, -580, 18, 120, BRASS) + rect(-40, -540, 80, 18, BRASS) + path("M-30 -200 V0 M30 -200 V0", "none", f'stroke="{BRASS}" stroke-width="13"')) + hand(850, 720, .9, -62, "#c98f6b", "#a5302b", True))
    return b + mv("fall:70,3", "".join(circ(790 + i * 34, 700 + i % 2 * 20, 21, "#f0c02e", K) for i in range(3)))


@still((9, 9), "in", "dust")
def soft_heart_scratched_out():
    b = tabletop("#6b4f34") + mv("still", tsheet(460, 60, 1000, 960, pencil_(("Three times, one for each girl.", "He took good care that nobody", "saw him.", "", "Some rich old man in the", "valley, with a", "    soft heart", "", "sends the brown slips."), 60, 140, 48), -2)) + mv("still", "".join(circ(1640, 300 + i * 130, 56, "#e6b43a", E9) + path(f"M1610 {280 + i * 130} q14 -20 34 -18", "none", 'stroke="#fff3c0" stroke-width="8"') for i in range(3)))
    return b + mv("wipe:.3,.6", path("M650 560 L980 520 L660 510 L990 560 L680 540 L960 500", "none", 'stroke="#3a3a3e" stroke-width="11" stroke-linejoin="round"'))


@still((10, 10), "in", "")
def cheeks_like_apples():
    b = shopf(.05) + mv("still", yoder(520, 1090, 1.45, GOLD, 1, smile=True)) + mv("still", at(960, 260, 1, page(0, 0, 640, 700, rect(30, 30, 580, 540, "#f7e3c0") + santa(320, 540, 1.15) + text(70, 650, "THE PAUSE!", 74, FELT, BD), 4)))
    return b + mv("still", hand(930, 820, .9, 60, "#ecc4aa", "#7a7448"))


@still((11, 11), "in", "")
def hes_had_his_teeth_out():
    b = bench_(.08) + mv("still", kranz(520, 1010, 1.45, GOLD, 1)) + mv("still", rect(0, 860, 1920, 220, "#a5784a", 'filter="url(#wood)"') + shav(5, 16, 800, 1840, 890, 1060) + santa(1290, 900, 1.35, "#d9b98a")) + mv("still", lampo(1700, 850, .8))
    return b + mv("appear:.35,.1", bub(180, 120, "He's had his teeth out.", 56))


@still((12, 12), "in", "")
def hed_ask_them_one_by_one():
    b = rect(0, 0, 1920, 1080, "#8a5a3a") + "".join(line(f"M0 {q} H1920", "#7a4d30", 13) for q in range(90, 780, 110)) + rect(1060, 90, 640, 560, "#1f2c55", 'stroke="#59381f" stroke-width="30"') + mv("bob:8,1.4,0", at(1380, 640, 1, who(0, 0, 1.05, "#c98f6b", "#b9b3aa", "long", "#59483a", ICE, -1, beard="full", old=True, hat=("beanie", "#59483a"), over="".join(path(f"M{q} {w} q-8 20 4 36", "none", 'stroke="#8a7a66" stroke-width="9"') for q, w in ((-130, -120), (-70, -150), (-20, -110), (50, -140), (110, -110)))) + line("M-190 40 L-120 -420", "#3a2414", 13))) + mv("still", rect(1030, 636, 700, 34, "#59381f", K) + rect(1030, 670, 700, 110, "#8a5a3a"))
    return b + mv("still", rect(0, 780, 1920, 300, "#6b4a30", 'filter="url(#wood)"') + "".join(crowdk(180 + i * 200, 1040, 1.15 - i * .12, i, shut=i == 2) for i in range(4))) + mv("appear:.2,.05", tag(1240, 860, "rap rap rap", 54))


@still((13, 13), "in", "")
def id_found_some_damp():
    b = base(.12) + mv("still", rect(1240, 160, 380, 620, "#33404a", E9) + who(1430, 1010, 1.4, "#d9b09a", "#8f8a80", "short", "#59636b", ICE, -1, old=True, beard="moustache", hat=("cap", "#4a5359")) + bdesk(860)) + mv("still", at(640, 720, 1, page(-210, -290, 420, 470, rect(20, 20, 380, 430, "#f3d9cf") + santa(210, 400, .85, "#e0a096") + line("M210 0 V470 M0 235 H420", "#c9b0a0", 5), -4))) + mv("sway:9,2,1620,760", at(1620, 760, 1, circ(0, 0, 26, "none", 'stroke="#c9a24a" stroke-width="8"') + line("M0 26 V90 M-14 26 V80 M14 26 V76", "#c9a24a", 9)))
    return b + mv("still", listener(330, 900, 1.0, 30, pencil=False)) + mv("still", tag(760, 960, "belt, 60", 60))


# Chapter 3: Thirteen Masks ---------------------------------------------------------------
@still((14, 14), "in", "dust")
def there_were_sixty():
    b = tabletop("#7a5636") + "".join(mv("still", belt(300, 200 + i * 270, 1340, 14)) for i in range(3)) + mv("still", hand(1130, 700, .9, 8, MS, "#4a5a3f"))
    return b + mv("appear:.4,.1", tag(1500, 1010, "60", 90)) + mv("sway:5,2,360,300", glow(560, 290, 200, 120, .5))


@still((15, 15), "right", "")
def only_lads_from_the_sawmill():
    b = lane(.08, y=640) + "".join(mv(f"bob:{14 + i % 3 * 5},{1.1 + i % 3 * .15:.2f},{i * .2:.1f}", perch(170 + i * 310, 960 + i % 2 * 60, 1.0, i)) for i in range(6))
    return b


@still((16, 16), "in", "")
def i_counted_thirteen():
    b = lane(.05, y=640) + "".join(mv(f"bob:12,{1.1 + i % 3 * .1:.1f},{i * .2:.1f}", perch(1840 - i * 150, 800 + i % 2 * 20, .52, i)) for i in range(5)) + mv("drift:46,0", hims(860, 1010, 1.15)) + mv("still", matt(260, 1110, 1.15, GOLD, 1, coat=True) + at(470, 960, 1, circ(0, 0, 50, "#c98a42", K) + circ(0, 0, 16, "#59381f", K)))
    return b + mv("appear:.4,.1", tag(1290, 1010, "thirteen", 66, RED))


@still((17, 17), "in", "")
def just_a_square_in_the_snow():
    b = rect(0, 0, 1920, 1080, "#9fb3cf") + rect(0, 0, 1920, 420, "#8a5a38", 'filter="url(#wood)"') + rect(700, 0, 520, 420, "#4a3020", E9) + rect(420, 400, 1080, 150, "#b9bfc9", E9) + path("M0 540 Q960 480 1920 540 V1080 H0z", SNW, E9) + path("M440 400 Q960 370 1480 400 L1470 460 Q960 430 450 460z", "#fdfdff", K) + mv("still", rect(840, 396, 230, 62, "#8f959f", K))
    b += mv("appear:.4,.12", "".join(at(700 - i * 90, 640 + i * 70 + i % 2 * 24, 1, ell(0, 0, 40, 17, "#9fb3cf") if i % 2 else path("M-34 0 L-10 -20 L20 0 L10 18 H-20z", "#9fb3cf")) for i in range(6)))
    return b + mv("still", at(1500, 900, 1, rect(-170, -120, 340, 170, "#7a5636", E9) + rect(-160, -150, 320, 60, "#fdfbf3", K) + path("M-60 -160 H70 L80 -100 H-70z", "#dfe6f0", K))) + mv("still", tag(130, 980, "December 6", 54))


@still((18, 18), "in", "dust")
def it_came_to_sixty_one():
    b = tabletop("#7a5636") + mv("still", belt(240, 260, 1440, 12)) + mv("pulse:.6,2.4", glow(1620, 350, 180, 140, 1)) + mv("still", at(420, 640, 1, page(0, 0, 640, 330, text(40, 80, "Hallbruck News", 48, INK, BD) + line("M40 100 H600", INK, 6) + text(40, 180, "GIRL, 5, LOST", 60, INK, BD) + text(40, 250, "IN THE SNOW", 60, INK, BD), -4))) + mv("still", slip(1180, 620, ("ROSINA THALER", "A CRADLE"), 1.0, 4, 560, 270))
    return b + mv("appear:.3,.1", tag(1500, 190, "61", 80, RED))


@still((19, 19), "in", "")
def they_went_down_and_down():
    b = shopf(.18) + mv("still", kranz(1450, 1010, 1.35, GOLD, -1) + matt(420, 1010, 1.35, GOLD, 1)) + mv("still", rect(0, 860, 1920, 220, "#7a4a2a", 'filter="url(#wood)"') + rect(1640, 730, 220, 140, "#8b979d", K))
    r = random.Random(7)
    b += "".join(mv(f"appear:{.05 + i * .04:.2f},.04", at(r.randint(560, 1250), r.randint(860, 1010), .42, slip(0, 0, ((("HAAS", "THALER", "BAUER", "HUBER", "EGGER", "MOSER")[i % 6]),), 1, r.randint(-40, 40), 300, 170))) for i in range(12))
    return b + mv("appear:.6,.1", bub(720, 110, "Did you see a body, Matthias?", 50))


@still((20, 20), "in", "")
def a_school_in_the_high_snow():
    b = rect(0, 0, 1920, 1080, "#a9c3e0") + path("M0 700 L420 200 L800 560 L1200 130 L1600 520 L1920 300 V1080 H0z", "#dfe9f6", E9) + path("M0 900 Q900 760 1920 880 V1080 H0z", "#fdfdff", E9) + pines(880, 9, "#4a6a5a", 150)
    b += mv("still", himf(960, 1120, 1.35, GOLD, 1, belt=False, away=True)) + mv("still", "".join(crowdk(q, 1070, .95, i) for i, q in enumerate((250, 470, 1450, 1680))))
    return b + mv("still", tag(110, 160, "the Master", 58)) + snow(30, 5, -40)


@still((21, 21), "in", "dust")
def drawn_round_the_horse():
    b = tabletop("#6b4f34") + mv("still", tsheet(420, 50, 1080, 980, "", -1)) + mv("still", at(960, 640, 2.7, path("M-90 -60 Q-100 -110 -40 -110 H30 Q50 -170 90 -180 L104 -200 L116 -176 Q140 -150 136 -124 L104 -118 Q90 -60 74 -54 L76 20 H46 L44 -46 Q10 -40 -20 -46 L-22 20 H-50 L-54 -50 L-58 20 H-86z", "none", 'stroke="#4a4a4e" stroke-width="4" stroke-linejoin="round"'))) + mv("still", text(560, 860, "I'm not proud of it.", 60, "#4a4a4e", IT))
    return b + mv("still", listener(1560, 700, 1.1, -40, pencil=False))


@still((22, 22), "in", "dust")
def they_were_all_in_there():
    b = tabletop("#59402a") + mv("pulse:.25,4", glow(960, 560, 700, 460, .7)) + mv("still", at(900, 560, 1, circ(0, 0, 400, BRASS, 'stroke="#14181c" stroke-width="16"') + circ(0, 0, 330, "#8a6a2a", E9) + path("M-290 -120 Q-180 -270 0 -290", "none", 'stroke="#ffe9a8" stroke-width="24" stroke-linecap="round" opacity=".6"') + text(-200, -10, "Rosina", 100, "#2a1d08", IT) + text(-200, 110, "Thaler", 100, "#2a1d08", IT)))
    return b + mv("sway:3,5,1500,900", at(1330, 560, 1, circ(0, 0, 190, "#dff0f6", 'opacity=".22"') + circ(0, 0, 190, "none", 'stroke="#23262b" stroke-width="30"') + line("M140 140 L330 340", "#23262b", 44))) + mv("still", tag(110, 170, "three in the morning", 48))


# Chapter 4: The Cat ----------------------------------------------------------------------
@still((23, 23), "in", "")
def she_drew_a_second_train():
    b = rect(0, 0, 1920, 1080, "#6b4426") + rect(120, 80, 1680, 800, "#c9dff0", 'stroke="#59381f" stroke-width="34"') + "".join(line(f"M{q} 80 V880", "#59381f", 17) for q in (540, 1380)) + mv("still", resi(900, 1130, 1.9, pose="reach")) + mv("still", ell(1200, 360, 150, 120, "#fdfdff", 'opacity=".75"') + g(path("M1090 540 h50 v-40 h30 v40 h50 v30 h-130z M1240 570 v-40 h50 v40z M1110 586 a10 10 0 1 0 .1 0 M1180 586 a10 10 0 1 0 .1 0 M1262 586 a10 10 0 1 0 .1 0", "none", 'stroke="#4a6a8a" stroke-width="8" stroke-linejoin="round"'), 'transform="translate(16 -170)"'))
    return b + mv("still", rect(80, 880, 1760, 200, "#8a5a34", K) + at(420, 880, 1.0, rect(-200, -80, 110, 70, "#c4302b", K) + rect(-180, -130, 40, 50, "#23262b", K) + rect(-70, -70, 110, 60, "#3f8a5a", K) + rect(60, -70, 110, 60, "#f0c02e", K) + "".join(circ(q, -4, 17, "#23262b", K) for q in range(-180, 180, 44)))) + mv("still", slip(1380, 900, ("THERESIA PICHLER",), .7, 3, 640, 150))


@still((24, 24), "in", "")
def the_size_of_a_barn():
    b = rect(0, 0, 1920, 1080, "#1f2c55") + stars(60, 300, 3) + path("M0 760 Q960 690 1920 760 V1080 H0z", "#dbe6f4", E9) + mv("sway:1.5,7,1180,800", path("M620 800 Q560 420 760 380 L740 210 L900 330 Q1000 300 1080 340 L1230 220 L1220 400 Q1700 420 1740 800z", "#11141f", E9) + path("M1720 700 Q1880 620 1800 460", "none", 'stroke="#11141f" stroke-width="60" stroke-linecap="round"') + "".join(ell(q, 470, 44, 30, "#ffe14a", K) + ell(q, 470, 9, 27, "#11141f") for q in (860, 1080)) + path("M950 540 l24 18 l24 -18 M974 558 v24", "none", 'stroke="#59637a" stroke-width="8"') + path("M700 540 l120 14 M700 580 l120 0 M1250 540 l-120 14 M1250 580 l-120 0", "none", 'stroke="#59637a" stroke-width="5"'))
    return b + mv("still", chal(330, 1000, .8) + chal(1330, 1030, .65, "#7a4f3a")) + mv("still", tag(110, 160, "Iceland", 56))


@still((25, 25), "in", "")
def somebody_has_to_see_whos_got_no_socks():
    b = shopf(.08) + mv("still", who(1290, 1090, 1.5, "#f0cdb8", "#e3cf90", "tail", "#3f6a8a", GOLD, -1, over=path("M-90 -210 Q0 -140 90 -210 L100 -160 Q0 -90 -100 -160z", "#fdfbf3", K) + "".join(path(f"M{q} -150 l12 14 l12 -14", "none", 'stroke="#3f6a8a" stroke-width="5"') for q in range(-80, 80, 32))) + matt(420, 1090, 1.3, GOLD, 1))
    return b + mv("bob:5,1.2,0", at(980, 860, 1.2, path("M-50 -120 H40 V30 L120 50 Q150 90 110 110 H-20 Q-60 100 -50 40z", "#c4302b", E9) + rect(-56, -130, 102, 40, "#fdfbf3", K) + line("M-110 -150 L60 -60 M90 -170 L-20 -70", "#c9d3da", 13)))


@still((26, 26), "in", "")
def my_ears_go_red():
    b = shopf(.1) + mv("still", "".join(ell(560 + q * 118, 1010 - 325 * 1.45, 30, 44, "#e0503f", K) for q in (-1, 1)) + matt(560, 1010, 1.45, GOLD, 1) + kranz(1400, 1010, 1.4, GOLD, -1)) + mv("pulse:.5,2", glow(440, 540, 90, 90, .7, "red") + glow(690, 540, 90, 90, .7, "red")) + mv("still", rect(0, 860, 1920, 220, "#7a4a2a", 'filter="url(#wood)"') + hand(1130, 800, .9, -20, "#d9b09a", "#4a3550") + hand(1650, 800, .9, 20, "#d9b09a", "#4a3550", True))
    return b + mv("still", slip(500, 900, ("A WHISTLE",), .55, -4, 460, 150)) + mv("appear:.35,.1", bub(900, 120, "Matthias, make the whistle.", 52))


@still((27, 27), "in", "dust")
def please_send_somebody():
    b = tabletop("#6b4f34") + mv("still", at(300, 170, 1, page(0, 0, 760, 700, pencil_(("Please send somebody.", "It has a belt with", "sixty-seven bells.", "It takes them from", "their beds.", "I counted thirteen."), 60, 130, 54, "#2f4a8a"), -3))) + mv("still", at(1130, 520, 1, page(0, 0, 620, 360, text(50, 200, "WIEN I", 70, INK, BD) + text(50, 280, "Briefmarken", 48, INK, IT) + rect(440, 40, 140, 160, "#3f7a5a", 'stroke="#fdfbf3" stroke-width="13" stroke-dasharray="13 9"') + text(456, 134, "1.50", 48, "#fdfbf3", BD), 4)))
    return b + mv("still", hand(1010, 850, 1.0, -10, MS, "#4a5a3f"))


@still((28, 28), "in", "")
def two_forward_and_one_back():
    b = bench_(.08) + mv("still", matt(1300, 1010, 1.4, GOLD, -1)) + mv("still", rect(0, 850, 1920, 230, "#a5784a", 'filter="url(#wood)"') + belt(120, 870, 1500, 12) + horse(300, 800, 1.0)) + mv("bob:26,2.2,0", hand(1010, 830, .8, 20, MS, "#4a5a3f") + line("M1000 830 L960 900", "#dfe6ea", 8)) + mv("still", lampo(640, 800, .8))
    return b + mv("still", tag(1450, 170, "68", 90))


@still((29, 29), "in", "")
def there_wasnt_any_mask():
    b = yard(.12) + mv("drift:70,0", hims(560, 1000, 1.3)) + mv("still", path("M0 0 H190 V1080 H0z", "#2a2018", E9) + path("M190 200 L250 220 V1080 H190z", "#3a2c20", K)) + mv("rise:90,3", ell(740, 440, 60, 24, "#fdfdff", 'opacity=".5"'))
    return b + mv("still", tag(1330, 1000, "a step and a shake", 48))


@still((30, 30), "in", "")
def shed_got_her_shoes_on():
    b = yard(.05) + mv("still", clip(rect(1093, 243, 394, 354, "#000"), resi(1290, 760, 1.05))) + mv("still", rect(1050, 610, 480, 34, "#eef3fb", K)) + mv("sway:4,5,560,900", hims(560, 960, 1.25, bend=34, walk=False))
    return b + mv("pulse:.2,5", glow(1290, 420, 420, 330, .5))


@still((31, 31), "in", "")
def she_put_hers_on_the_other_side():
    b = rect(0, 0, 1920, 1080, "#59463a") + rect(300, 60, 1320, 900, "#ffd98a", 'stroke="#59381f" stroke-width="40"') + mv("still", resi(1130, 1330, 2.3, pose="reach")) + mv("still", rect(320, 80, 1280, 860, "#dff0fa", 'opacity=".16"')) + mv("still", at(1600, 1110, 1, himf(0, 0, 1.4, GOLD, -1, sad=True)))
    b += mv("still", at(1440, 380, .95, path("M-90 150 V-20 Q-120 -110 -86 -120 Q-60 -120 -52 -50 L-50 -170 Q-30 -200 -8 -170 L-4 -60 L10 -180 Q34 -204 50 -172 L42 -50 L70 -130 Q96 -140 100 -110 L84 20 L80 150z", FUR, E9)))
    return b + mv("still", rect(300, 940, 1320, 140, "#eef3fb", K))


# Chapter 5: The Woman with Two Faces -----------------------------------------------------
def pmask(x, y, s=1, old=False):
    """Perchta: a lovely young woman on the front, and an old one behind."""
    if old:
        return at(x, y, s, path("M-150 -200 Q-130 -340 0 -340 Q140 -340 150 -190 Q150 20 60 130 Q0 190 -50 130 Q-150 20 -150 -200z", "#a58a6a", E9) + path("M-10 -100 Q90 -110 110 0 Q120 60 60 60 Q60 20 10 30z", "#a58a6a", E9) + ell(-66, -110, 34, 22, "#f7efcf", K) + ell(50, -130, 34, 22, "#f7efcf", K) + circ(-60, -108, 9, INK) + circ(50, -128, 9, INK) + path("M-110 -160 L-30 -130 M100 -180 L20 -156 M-120 -40 Q-80 -20 -70 40 M-60 90 Q0 60 60 96 M-20 78 v20 M20 78 v18", "none", 'stroke="#3a2a1a" stroke-width="9" stroke-linecap="round"') + path("M-150 -210 Q-190 -60 -170 80 M150 -200 Q190 -60 176 70", "none", 'stroke="#c9c4ba" stroke-width="30" stroke-linecap="round"'))
    return at(x, y, s, path("M-140 -190 Q-130 -330 0 -330 Q130 -330 140 -190 Q140 20 50 120 Q0 160 -50 120 Q-140 20 -140 -190z", "#f4dcc0", E9) + path("M-146 -170 Q-150 -350 0 -356 Q150 -350 146 -170 Q90 -270 0 -276 Q-90 -270 -146 -170z", "#c9803a", E9) + "".join(path(f"M{q - 30} -110 Q{q} -140 {q + 30} -110 Q{q} -92 {q - 30} -110z", "#fdfdf8", K) + circ(q, -114, 11, "#3a5a7a") for q in (-60, 60)) + path("M-4 -90 L-14 -20 H10", "none", 'stroke="#a5786a" stroke-width="8"') + path("M-34 46 Q0 24 34 46 Q0 76 -34 46z", "#c4504a", K) + circ(-90, -20, 24, "#f0a99a", 'opacity=".8"') + circ(90, -20, 24, "#f0a99a", 'opacity=".8"'))


@still((32, 32), "in", "dust")
def a_mask_with_two_sides():
    b = tabletop("#6b4a2c") + mv("still", pmask(560, 560, 1.5)) + mv("still", pmask(1360, 560, 1.5, True)) + mv("still", shav(8, 18, 100, 1800, 900, 1050))
    return b + mv("still", path("M860 480 Q960 400 1060 480 M1030 440 L1064 484 L1012 500", "none", f'stroke="{CREAM}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"'))


@still((33, 33), "in", "")
def you_could_have_eaten_off_it():
    b = rect(0, 0, 1920, 1080, "#c9a070") + "".join(line(f"M0 {q} H1920", "#bb9264", 11) for q in range(90, 720, 90)) + "".join(ell(200 + i * 170, 240, 56, 56, "#d98a4a", E9) + path(f"M{176 + i * 170} 216 q14 -16 30 -14", "none", 'stroke="#ffe0b0" stroke-width="9"') for i in range(4)) + rect(0, 720, 1920, 360, "#d9b07a", 'filter="url(#wood)"') + "".join(path(f"M{q} 740 L{q - 90} 1080", "none", 'stroke="#fff6df" stroke-width="24" opacity=".25"') for q in range(200, 1900, 300))
    b += mv("still", who(1500, 1040, 1.4, "#dfa98c", "#3a2a1a", "part", "#59636b", GOLD, -1, smile=True, beard="moustache") + who(860, 1050, 1.25, "#e3b89c", "#8a5a3a", "bob", "#3f5a6a", GOLD, 1) + pmask(860, 720, .82) + matt(260, 1090, 1.2, GOLD, 1, coat=True) + lampo(520, 960, .7))
    return b + mv("still", at(1180, 960, 1, shoes(0, 0, .9) + circ(30, -90, 19, "#e9eef0", K)))


@still((34, 34), "in", "")
def can_i_see_your_other_face():
    b = rect(0, 0, 1920, 1080, "#a5805a") + "".join(line(f"M0 {q} H1920", "#987450", 11) for q in range(90, 760, 90)) + rect(160, 260, 480, 560, "#59636b", E9) + rect(220, 520, 360, 200, "#23262b", K) + mv("flicker:.3", glow(400, 620, 300, 190, .9) + path("M320 710 Q340 600 380 650 Q400 560 430 640 Q470 600 480 710z", "#ff9a3a")) + rect(0, 780, 1920, 300, "#c9a070", 'filter="url(#wood)"')
    b += mv("still", resi(860, 1040, 1.5)) + mv("still", who(1500, 1090, 1.45, "#e3b89c", "#8a5a3a", "bob", "#3f5a6a", GOLD, -1) + pmask(1500, 700, .95))
    return b + mv("appear:.3,.1", bub(640, 130, "Can I see your other face?", 52)) + mv("still", at(1160, 960, .9, path("M-40 60 V-20 Q-70 -60 -46 -70 Q-30 -70 -26 -40 L-24 -90 Q0 -110 26 -90 L40 -10 V60z", "#4a7a9a", K) + rect(-46, 50, 92, 26, "#fdfbf3", K)))


@still((35, 35), "in", "")
def he_carved_her_the_whistle():
    b = lane(.18, False) + mv("still", chal(1500, 960, .9, "#59483a", False)) + mv("still", matt(620, 1090, 1.4, ICE, 1, coat=True, shut=True)) + mv("still", wren(960, 1010, 1.2)) + mv("still", tag(110, 160, "Monday, February 7", 52))
    return b + snow(34, 6, -50) + mv("sway:16,2.6,960,330", at(960, 360, 1, path("M-34 40 Q-30 -40 0 -44 Q30 -40 34 40z", BRASS, K) + circ(0, 48, 9, "#59401a")))


@still((36, 36), "in", "dust")
def id_carved_for_eight_of_them():
    b = base(.2) + bdesk(120) + mv("still", tsheet(330, 90, 900, 950, pencil_(("I went to see about", "the others.", "", "A. Haas    arm, twice", "R. Thaler  only the", "           grandfather", "The drum   weighed as", "           a goose", "...eight of them."), 60, 142, 52), -2))
    return b + mv("still", at(1530, 560, 1, path("M-80 -110 H80 L60 110 H-60z", "#f4f0e6", K) + ell(0, -110, 80, 20, "#a5683a", K))) + mv("still", listener(1390, 880, 1.05, -24, pencil=False))


@still((37, 37), "in", "")
def it_wasnt_a_menu():
    b = rect(0, 0, 1920, 1080, "#7a6a5a") + "".join(line(f"M0 {q} H1920", "#6e5f50", 11) for q in range(90, 1080, 90)) + rect(1150, 60, 620, 1020, "#59402a", E9) + mv("still", circ(1460, 200, 13, "#c9d3da", K) + pmask(1460, 560, 1.15, True)) + mv("still", berger(400, 1090, 1.4, GOLD, 1) + matt(900, 1090, 1.3, GOLD, -1, coat=True)) + mv("still", horse(1010, 1000, .5))
    return b + mv("appear:.35,.12", bub(110, 90, "When they were gone, I used to be glad.", 42))


# Chapter 6: What Was Sawing --------------------------------------------------------------
@still((38, 38), "in", "")
def hed_left_room_for_her():
    b = bench_(.08) + mv("still", rect(0, 700, 1920, 380, "#a5784a", 'filter="url(#wood)"') + line("M0 700 H1920", "#14181c", 9) + belt(180, 770, 1500, 10, gap=True)) + mv("sway:7,3,560,700", bear(560, 700, 1.4)) + mv("still", at(1130, 700, 1, rect(-90, -110, 180, 110, "#c9d3da", K) + ell(0, -110, 90, 24, "#f4ecc0", K) + text(-76, -40, "GOOSE", 48, INK, BD)))
    return b + mv("pulse:.5,3", circ(1605, 850, 90, "none", f'stroke="{RED}" stroke-width="11"')) + mv("still", slip(1300, 180, ("GEORG WINKLER", "A BEAR"), .8, 4, 560, 270))


@still((39, 39), "in", "")
def the_trees_healed():
    b = rect(0, 0, 1920, 1080, "#c9b48a") + circ(960, 200, 330, "#7fb0c8", E9) + path("M760 100 Q820 40 900 90 Q960 160 880 210 Q780 220 760 100z M1010 240 Q1100 200 1140 290 Q1080 380 1000 330z", "#7fae6a", K) + mv("still", path("M860 480 Q900 700 760 1080 H1160 Q1020 700 1060 480z", "#7a5030", E9) + "".join(path(d_, "none", 'stroke="#59381f" stroke-width="9"') for d_ in ("M920 560 Q930 760 880 1000", "M1000 560 Q1000 760 1040 1000"))) + mv("still", path("M600 830 H1010 l-20 24 l-20 -20 l-20 20 l-20 -20 l-20 20 l-20 -20 l-20 20 l-20 -20 l-20 20 l-20 -20 l-20 20 l-20 -20 l-20 20 l-20 -20 l-20 20 l-20 -20 l-20 20 l-20 -20 l-20 20z", "#dfe6ea", K))
    b += mv("slide:26,0,0,1", "".join(at(q, 980, s, path("M-70 0 Q-90 -160 0 -170 Q90 -160 70 0z", "#3a332c", E9) + "".join(line(f"M{w} -120 l-10 30", "#6b5a48", 8) for w in (-40, -10, 24, 46)) + circ(-24, -110, 14, "#ffe14a", K) + circ(24, -110, 14, "#ffe14a", K) + path("M-60 -150 L-90 -210 L-30 -170z M60 -150 L90 -210 L30 -170z", "#3a332c", K)) for q, s in ((540, 1.2), (330, .9), (180, .7))))
    return b + mv("still", at(1560, 940, 1, path("M-150 0 Q0 90 150 0", "none", 'stroke="#14181c" stroke-width="64" stroke-linecap="round"') + path("M-150 0 Q0 90 150 0", "none", 'stroke="#b5502f" stroke-width="46" stroke-linecap="round"') + path("M-60 -20 Q-100 -140 -20 -200", "none", 'stroke="#fff" stroke-width="9" opacity=".5"')))


@still((40, 40), "right", "")
def would_there_be_a_dog():
    b = lane(.2) + mv("drift:-90,0", hims(1130, 1010, 1.35, True, "#59402a")) + mv("still", matt(330, 1110, 1.1, ICE, 1, coat=True, hat=("beanie", "#4a5f7a")))
    return b + mv("appear:.2,.1", bub(1190, 110, "Will there be a dog?", 44)) + mv("appear:.5,.1", bub(1330, 250, "Do they hurt?", 46))


@still((41, 41), "in", "")
def he_was_waiting_for_me_to_catch_up():
    b = rect(0, 0, 1920, 1080, "#141d42") + stars(130, 620, 12) + path("M0 1080 V860 Q700 780 1200 560 Q1560 420 1920 380 V1080z", "#c3d3ea", E9) + mv("still", hims(1490, 500, .62, basket=True, walk=False, kid_="#59402a"))
    b += mv("still", "".join(ell(1400 - i * 110, 560 + i * 46, 26, 11, "#8fa3c9") for i in range(11))) + mv("drift:30,-12", at(330, 1110, 1.2, bk(0, 60, 1, "#3f4a3a", "#4a5f7a")))
    return b + snow(20, 9, -40)


@still((42, 42), "in", "")
def it_was_coming_up_out_of_the_ground():
    b = rect(0, 0, 1920, 1080, "#141d42") + stars(80, 380, 13) + path("M0 1080 V560 Q500 500 960 520 Q1500 540 1920 480 V1080z", "#c3d3ea", E9) + path("M900 760 Q940 460 1260 440 Q1660 460 1700 760z", "#59637a", E9) + mv("flicker:.25", path("M1010 760 Q1300 690 1600 760 L1590 800 Q1300 740 1020 800z", "#ffc95a", K) + glow(1300, 780, 480, 170, .9)) + "".join(mv(f"slide:{120 * (1 if i % 2 else -1)},0,0,1", at(1130 + i * 160, 790, .26, path("M-70 0 Q-60 -170 20 -170 Q90 -150 70 0z", "#2a1d10"))) for i in range(3))
    b += mv("still", at(480, 960, 1, path("M-260 40 Q-280 -50 -160 -70 L120 -80 Q200 -70 220 -10 Q200 50 100 50z", "#3f4a3a", E9) + circ(230, -70, 62, MS, K) + path("M170 -84 Q176 -150 236 -146 Q296 -140 294 -76 Q230 -100 170 -84z", "#4a5f7a", K)))
    return b + "".join(mv(f"rise:90,{2.4 + i * .4},{i * .5}", text(1080 + i * 180, 420, "hrrsh", 46, "#8fa3c9", IT)) for i in range(3))


@still((43, 43), "in", "")
def they_were_children():
    b = rockroom(.0) + mv("still", rect(980, 640, 620, 90, "#c9a066", 'rx="40" stroke="#14181c" stroke-width="9"') + "".join(line(f"M{q} 730 V900", "#8a5a34", 24) for q in (1040, 1540))) + mv("slide:60,0,0,1", crowdk(860, 960, 1.05, 0) + crowdk(1720, 960, 1.05, 3) + path("M930 610 H1650 l-20 30 l-20 -26 l-20 26 l-20 -26 l-20 26 H990 l-20 -26 l-20 26z", "#dfe6ea", K))
    b += mv("still", crowdk(430, 1040, 1.3, 1, smile=True) + crowdk(650, 1040, .85, 2) + cradle(170, 1010, 1.15, True)) + mv("still", shav(9, 24, 100, 1840, 900, 1060))
    return b


@still((44, 44), "in", "")
def to_be_polite():
    b = rockroom(.04) + mv("still", himf(960, 980, 1.35, GOLD, 1, belt=False, away=True)) + mv("still", at(1540, 560, .8, belt(0, 0, 420, 5)) + at(1230, 900, 1, path("M-60 -20 H60 Q50 40 0 40 Q-50 40 -60 -20z", "#a5784a", K))) + rise(1230, 860, 2, 90, .5)
    return b + mv("still", rect(0, 900, 1920, 180, "#7a5030", 'filter="url(#wood)"') + line("M0 900 H1920", "#14181c", 9)) + mv("still", "".join(clip(rect(0, 0, 1920, 1080, "#000"), crowdk(200 + i * 300, 1160, 1.0, i, shut=True)) for i in range(6) if i not in (2, 3)))


@still((45, 45), "in", "")
def the_wax_had_melted():
    b = bench_(.12) + rect(160, 200, 420, 640, "#7a8f86", E9) + rect(220, 560, 300, 170, "#23262b", K) + mv("flicker:.3", glow(370, 640, 330, 200, .9) + path("M280 720 Q300 620 340 670 Q370 580 400 660 Q440 620 460 720z", "#ff9a3a")) + mv("still", matt(900, 1090, 1.55, GOLD, -1, coat=True, shut=True))
    return b + mv("still", horse(1430, 960, 1.6, wax=False)) + "".join(mv(f"fall:110,{2 + i * .4},{i * .5}", ell(1420 + i * 24, 900, 9, 17, "#e6b43a", K)) for i in range(3)) + mv("still", tag(1130, 180, "sunrise, December 6", 46))


@still((46, 46), "in", "dust")
def florian_egger_a_horse():
    b = tabletop("#6b4a2c") + "".join(mv("still", slip(60 + (i % 6) * 310, 60 + (i // 6) * 180, (("DUCK", "TOP", "DRUM", "BOAT", "DOLL", "COW")[(i * 5) % 6],), .5, (i * 7) % 9 - 4, 500, 280)) for i in range(12)) + mv("still", horse(600, 800, 2.3, wax=False, up=False) + text(470, 660, "Florian", 78, "#59381a", IT)) + mv("appear:.4,.12", slip(1100, 540, ("FLORIAN EGGER", "A HORSE", "Dec. 1928"), 1.15, 3, 560, 360))
    return b


@still((47, 47), "in", "")
def that_took_you_long_enough():
    b = shopf(.1) + mv("still", kranz(1400, 1010, 1.45, GOLD, -1, smile=True) + matt(500, 1010, 1.4, GOLD, 1)) + mv("still", rect(0, 860, 1920, 220, "#7a4a2a", 'filter="url(#wood)"') + rect(1660, 720, 220, 150, "#8b979d", K) + horse(1130, 980, .9, wax=False)) + mv("sway:18,1.2,760,780", bell_(760, 830, 1.0))
    b += mv("appear:.45,.15", at(260, 250, 1, ell(0, 0, 230, 130, "#fdfbf3", 'opacity=".9" stroke="#14181c" stroke-width="6"') + path("M-90 60 V0 Q-90 -40 -40 -40 H40 L60 -80 L110 -70 L124 -40 L96 -20 L84 0 V60 H64 V20 H-66 V60z", "#f0c02e", K) + circ(88, -52, 6, INK) + path("M-90 -10 Q-130 -40 -120 -80", "none", 'stroke="#14181c" stroke-width="13"')))
    return b + mv("still", tag(1130, 160, "bell 43", 56))


@still((48, 48), "in", "")
def he_said_whoever_comes():
    b = rect(0, 0, 1920, 1080, "#dcc09a") + rect(80, 180, 700, 24, "#8a5a34", K) + rect(80, 420, 700, 24, "#8a5a34", K) + "".join(ell(170 + (i % 4) * 170, 150 + (i // 4) * 240, 74, 36, "#c98a42", K) + path(f"M{130 + (i % 4) * 170} {144 + (i // 4) * 240} l30 -14 M{170 + (i % 4) * 170} {144 + (i // 4) * 240} l30 -14", "none", 'stroke="#f0dcae" stroke-width="7"') for i in range(8)) + rect(1160, 110, 480, 720, "#a9c3dc", E9) + path("M1160 700 Q1400 660 1640 700 V830 H1160z", SNW, K)
    b += mv("still", who(620, 1010, 1.5, "#ecc4aa", "#8f8a80", "bald", "#fdfbf3", GOLD, 1, hat=("cook", "#fdfdf8")) + rect(0, 860, 1920, 220, "#a5703f", 'filter="url(#wood)"') + at(1000, 930, 1.2, ell(0, 0, 170, 80, "#c98a42", E9) + g(goose(0, 40, .5, "#e9c488"), ""))) + mv("still", rect(1200, 790, 400, 30, "#fdfbf3", K) + "".join(ell(1250 + i * 76, 780, 34, 22, "#c98a42", K) for i in range(5)))
    return b + mv("appear:.4,.1", bub(830, 560, "Whoever comes.", 56))


# Chapter 7: Seventy Bells ----------------------------------------------------------------
@still((49, 49), "in", "")
def he_brushed_some_sawdust_off_my_collar():
    b = lane(.1) + mv("still", himf(1330, 1080, 1.35, GOLD, -1)) + mv("still", matt(560, 1090, 1.4, GOLD, 1, coat=True)) + mv("bob:7,1.4,0", at(780, 850, .8, path("M260 -60 L40 -50 Q-60 -40 -90 0 Q-100 30 -60 30 Q-90 60 -40 60 Q0 70 40 50 L260 60z", FUR, E9)))
    return b + "".join(mv(f"fall:90,{2 + i * .3},{i * .3}", circ(700 + i * 24, 880, 6, "#f0dcb0")) for i in range(5)) + mv("still", tag(110, 160, "1956", 64))


@still((50, 50), "in", "")
def filed_under_livestock():
    b = shopf(.12) + mv("still", solberg(1340, 1010, 1.4, ICE, -1, smile=True) + matt(480, 1010, 1.4, GOLD, 1)) + mv("still", rect(0, 860, 1920, 220, "#7a4a2a", 'filter="url(#wood)"') + at(780, 890, 1, page(0, 0, 330, 170, text(30, 90, "WIEN I", 48, INK, BD) + rect(236, 20, 70, 84, "#3f7a5a", K) + text(242, 74, "1.50", 26, "#fdfbf3", BD), -4)))
    return b + mv("appear:.35,.1", bub(760, 100, "It had been filed under livestock.", 44))


@still((51, 51), "in", "")
def he_gave_her_a_sweet_and_ticked_her_off():
    b = rect(0, 0, 1920, 1080, "#c9cfa8") + rect(500, 80, 920, 420, "#2f5a4a", 'stroke="#8a5a34" stroke-width="24"') + text(620, 260, "Were you good?", 84, "#f0f4ea", IT) + rect(0, 760, 1920, 320, "#a5784a", 'filter="url(#wood)"') + mv("still", "".join(crowdk(420 + i * 230, 1010, 1.05, i) for i in range(4)) + liesl(1390, 1010, 1.05)) + mv("still", who(180, 1090, 1.15, "#ecc9b3", "#59402a", "part", "#59616f", ICE, 1, over=path("M-46 -206 L0 -110 L46 -206z", "#fdfbf3")) + at(330, 960, 1, page(-70, -110, 170, 220, "".join(path(f"M20 {40 + i * 44} l12 14 l24 -30", "none", 'stroke="#3f7a4a" stroke-width="8"') + rect(70, 34 + i * 44, 74, 8, INK) for i in range(4)), 6)))
    return b + mv("still", matt(1740, 1100, 1.05, GOLD, -1)) + mv("pulse:.4,3", circ(1390, 800, 190, "none", f'stroke="{RED}" stroke-width="9"'))


@still((52, 52), "in", "dust")
def the_department_was_a_tray():
    b = base(.12) + bdesk(700) + mv("still", at(620, 860, 1.2, path("M-300 -60 L-260 90 H260 L300 -60z", "#59636b", E9) + rect(-270, -110, 540, 60, "#f4efdc", K) + rect(-250, -160, 520, 60, "#f7f3e4", K) + rect(-280, -210, 540, 60, "#efe8d0", K) + text(-250, -166, "Moser, L. (hands)", 42, INK) + rect(-190, 0, 380, 60, "#fdfbf3", K) + text(-160, 46, "WELFARE", 52, INK, BD)))
    return b + mv("still", owl(1330, 900, 1.5) + slip(1480, 740, ("LIESL MOSER", "AN OWL"), .72, 5, 520, 270)) + mv("still", tag(1230, 170, "medal: yes", 48))


@still((53, 53), "in", "")
def he_stuffed_every_one_of_those_bells():
    b = bench_(.12) + mv("still", guard(1600, 1010, 1.15, ICE, -1) + matt(620, 1010, 1.4, GOLD, 1)) + mv("still", rect(0, 850, 1920, 230, "#a5784a", 'filter="url(#wood)"') + belt(200, 880, 1500, 12, wool=True)) + mv("still", "".join(circ(1130 + (i % 4) * 50, 830 - (i // 4) * 40, 34, "#f4f0e4", K) for i in range(8)) + hand(900, 860, .8, 24, MS, "#4a5a3f") + line("M880 860 L840 930", "#dfe6ea", 9))
    return b + mv("appear:.35,.1", bub(800, 170, "It keeps the damp out.", 52))


@still((54, 54), "in", "")
def hed_picked_the_wool_out():
    b = rect(0, 0, 1920, 1080, "#141d42") + stars(90, 500, 14) + path("M0 1080 V820 Q960 720 1920 820 V1080z", "#c3d3ea", E9) + mv("still", himf(960, 1010, 1.35, ICE, 1, belt=False)) + mv("still", belt(260, 960, 1400, 11) + hand(720, 900, .9, 40, "#8d8a86", "#77736f") + hand(1210, 900, .9, -40, "#8d8a86", "#77736f", True))
    return b + "".join(mv(f"drift:{60 + i * 14},{-30 + i * 24}", circ(1100 + i * 90, 1030 - i % 3 * 40, 17, "#f4f0e4", K)) for i in range(7)) + mv("still", tag(110, 160, "seventy", 60))


@still((55, 55), "in", "")
def thats_what_theyre_for():
    b = rect(0, 0, 1920, 1080, "#26304f") + path("M1920 1080 V400 H1700 V560 H1480 V720 H1260 V880 H1040 V1080z", "#3a4566", E9) + rect(160, 120, 420, 700, "#59381f", E9) + mv("still", crowdk(760, 1030, 1.5, 0)) + mv("still", at(1700, 400, 1, path("M-90 0 L-60 -420 Q0 -460 60 -420 L90 0z", "#0c0e18", 'opacity=".85"')))
    return b + mv("pulse:.35,3", glow(300, 300, 520, 420, .8)) + "".join(mv(f"ripple:3,{i}", circ(240, 330, 90, "none", 'stroke="#ffe9a8" stroke-width="8" opacity=".8"')) for i in range(3)) + mv("sway:12,1.4,240,300", bell_(240, 340, 1.0))


@still((56, 56), "in", "")
def hed_gone_down_on_his_knees_to_look_for_it():
    b = lane(.2, False) + mv("still", glow(960, 820, 700, 330, .7, "cold") + himf(960, 1040, 1.3, ICE, 1, sad=True)) + mv("still", owl(1230, 1010, .8) + hand(1230, 940, .9, 4, "#8d8a86", "#77736f"))
    b += mv("still", "".join(path(f"M{560 + i * 100} 330 L{420 + i * 135} 1080", "none", 'stroke="#c9d3da" stroke-width="9"') for i in range(9)) + "".join(path(f"M{556 - i * 24} {400 + i * 130} Q960 {330 + i * 130} {1364 + i * 24} {400 + i * 130}", "none", 'stroke="#c9d3da" stroke-width="9"') for i in range(6)))
    return b + mv("still", at(180, 1030, 1, rect(-130, -200, 260, 200, "#c99a5a", E9) + "".join(line(f"M-126 {-160 + i * 44} H126", "#8a6430", 11) for i in range(4)) + path("M-90 -200 Q-80 -290 -20 -200 M20 -200 Q80 -290 90 -200", "none", 'stroke="#23262b" stroke-width="15"')))


@still((57, 57), "in", "")
def then_she_held_up_her_arms():
    b = lane(.12) + mv("still", chal(1560, 940, 1.3, "#7a4f3a")) + mv("still", matt(620, 1090, 1.5, GOLD, 1, coat=True) + at(330, 760, 1, rect(-70, -60, 150, 340, "#c99a5a", E9) + "".join(line(f"M-66 {-10 + i * 70} H76", "#8a6430", 11) for i in range(4)))) + mv("still", liesl(1290, 1050, 1.2, smile=True, pose="up")) + mv("sway:14,1,900,760", at(900, 780, 1.2, circ(0, 0, 34, "none", 'stroke="#c9a24a" stroke-width="11"') + "".join(line(f"M{q} 30 l{q * .4:.0f} 90", "#c9d3da", 15) for q in (-24, 0, 24))))
    return b + mv("still", wren(1120, 960, .7)) + mv("appear:.25,.1", bub(1130, 190, "Where's the bells?", 50))


# Chapter 8: The Man at the Window --------------------------------------------------------
@still((58, 58), "in", "")
def measuring_a_bit_of_lime_wood():
    b = bench_(.12) + mv("still", matt(500, 1010, 1.4, GOLD, 1)) + mv("still", rect(0, 860, 1920, 220, "#a5784a", 'filter="url(#wood)"') + rect(900, 560, 330, 330, LIME, E9) + path("M960 860 Q940 700 1000 640 Q1060 600 1130 640 Q1190 700 1170 860", "none", 'stroke="#4a4a4e" stroke-width="7" stroke-dasharray="16 11"') + path("M1000 640 Q930 610 940 580 M1130 640 Q1200 610 1190 580", "none", 'stroke="#4a4a4e" stroke-width="7" stroke-dasharray="16 11"') + ell(1030, 730, 17, 12, "none", 'stroke="#4a4a4e" stroke-width="6"') + ell(1100, 730, 17, 12, "none", 'stroke="#4a4a4e" stroke-width="6"')) + mv("still", shav(10, 14, 700, 1840, 910, 1060))
    return b + mv("still", tag(1340, 580, "January 3, 1958", 46)) + mv("still", lampo(1660, 850, .8))


@still((59, 59), "in", "dust")
def do_it_first():
    b = base(.12) + bdesk(120) + mv("still", tsheet(400, 80, 1060, 960, pencil_(("They come to wherever", "this order book is.", "A child isn't a fool.", "", "There'll be one in", "November. Do it first.", "There's no charge."), 70, 200, 62), -1)) + mv("still", at(1230, 780, 1, page(0, 0, 430, 200, text(30, 90, "No further value.", 38, INK) + text(30, 150, "Solberg", 44, "#2f4a8a", IT) + rect(180, -8, 60, 14, "#8b979d"), 5)))
    return b + mv("still", listener(330, 900, 1.05, 30, pencil=False))


@still((60, 60), "in", "")
def facing_the_door():
    b = rect(0, 0, 1920, 1080, "#8f9a9a") + "".join(rect(q, r, 190, 100, "#97a2a2", 'stroke="#838e8e" stroke-width="6"') for r in range(0, 780, 110) for q in range(-(r // 110) % 2 * 95, 1920, 200)) + rect(1420, 180, 330, 640, "#59666b", E9) + rect(1480, 260, 210, 110, "#23282f", K) + rect(0, 820, 1920, 260, "#6b7577", K) + mv("still", rect(420, 800, 620, 90, "#59636b", K) + himf(730, 900, 1.35, ICE, 1, belt=False, sad=True) + rect(420, 880, 620, 60, "#4a5359", K)) + mv("still", at(860, 1050, 1.1, path("M-46 0 V-140 H36 V-66 Q96 -56 98 0z", "#3a2a1c", K)))
    return b + mv("still", at(1540, 960, 1, rect(-180, -30, 360, 90, KRAFT, K) + "".join(rect(-170 + i * 20, -60 - i * 16, 320, 40, (KRAFT, "#a57c4a", "#c9a26e")[i % 3], K) for i in range(4)))) + mv("still", tag(1130, 90, "until 1961", 48))


@still((61, 61), "in", "dust")
def there_were_forty_seven():
    b = base(.2) + bdesk(60) + "".join(mv(f"appear:{.02 + i * .03:.2f},.04", slip(60 + (i % 6) * 305, 110 + (i // 6) * 235, (("A DRUM", "A DOG", "A ROCKET", "A BOAT", "A DOLL", "A HORSE", "A BIRD", "A TRAIN")[i % 8], str(1958 + i * 2)), .55, (i * 5) % 9 - 4, 510, 300, 72)) for i in range(24))
    return b + mv("still", listener(1700, 900, 1.05, -30, pencil=False)) + mv("appear:.8,.1", tag(720, 1010, "nobody could carve", 56, RED))


@still((62, 62), "in", "")
def goes_to_every_house():
    b = lane(.12) + mv("drift:50,0", at(860, 1030, 1.35, path("M-110 0 Q-120 -330 0 -350 Q120 -330 110 0z", "#6b5a48", E9) + "".join(path(f"M{q} {w} q-8 24 4 40", "none", 'stroke="#8f7a62" stroke-width="9"') for q, w in ((-60, -280), (0, -300), (50, -270), (-70, -180), (-10, -190), (50, -170), (-40, -90), (30, -80))) + circ(20, -400, 66, "#d9a98c", E9) + path("M-46 -390 Q-40 -290 20 -280 Q90 -290 86 -390 Q40 -350 -46 -390z", "#d9d6cc", K) + path("M-54 -410 Q-60 -490 20 -496 Q96 -490 92 -410 Q20 -440 -54 -410z", "#6b5a48", K) + circ(36, -410, 7, INK) + line("M90 -200 L200 -470", "#3a2414", 13) + path("M-130 -230 Q-200 -100 -120 -60 Q-60 -90 -80 -230z", "#8a5a34", K)))
    return b + mv("appear:.35,.06", tag(1330, 160, "rap rap rap", 52)) + mv("still", tag(1130, 1000, "one set of bells, on foot", 46))


@still((63, 63), "in", "")
def have_they_been_good_to_you():
    b = rect(0, 0, 1920, 1080, "#c98f5a") + rect(560, 40, 1120, 760, "#1f2c55", 'stroke="#59381f" stroke-width="36"') + mv("still", clip(rect(578, 58, 1084, 724, "#000"), who(1120, 900, 1.6, MS, "#d9d6cc", "short", "#6b5a48", GOLD, -1, beard="full", old=True, hat=("beanie", "#6b5a48"), over="".join(path(f"M{q} {w} q-8 24 4 40", "none", 'stroke="#8f7a62" stroke-width="9"') for q, w in ((-130, -120), (-70, -150), (-20, -110), (50, -140), (110, -110)))))) + mv("still", rect(520, 790, 1200, 44, "#8a5a34", K))
    return b + mv("still", crowdk(330, 1080, 1.7, 2)) + mv("appear:.4,.12", bub(330, 860, "Have they been good to you?", 60))


@still((64, 64), "in", "")
def the_word_under_it_was_rabbit():
    b = rect(0, 0, 1920, 1080, "#c9d3c0") + rect(0, 640, 1920, 440, "#a5784f", 'filter="url(#wood)"') + dim(.12) + mv("pulse:.2,5", glow(960, 640, 820, 460, .7)) + mv("still", slip(180, 300, ("", "A RABBIT"), 1.2, -5, 520, 330, 74) + rect(228, 330, 420, 70, "#1d1a18")) + mv("still", at(1130, 900, 1.5, rect(-110, -170, 220, 170, LIME, E9) + path("M-60 -170 L-40 -110 L-90 -80 M70 -170 L50 -90", "none", 'stroke="#8a6430" stroke-width="7"'))) + mv("still", shav(11, 18, 800, 1800, 880, 1060))
    return b + mv("bob:12,1.6,0", listener(1420, 720, 1.05, -40, pencil=False) + line("M1400 700 L1300 640", "#14181c", 24) + line("M1400 700 L1300 640", "#dfe6ea", 13))


def rabbit(x, y, s=1):
    """It looked like a potato that had heard some bad news."""
    return at(x, y, s, path("M-120 -30 Q-150 -150 -40 -170 Q80 -190 120 -100 Q140 -20 60 0 H-70z", LIME, E9) + path("M-50 -160 Q-90 -290 -50 -320 Q-10 -300 -10 -170z", LIME, E9) + path("M20 -172 Q30 -250 60 -254 Q90 -240 70 -160z", LIME, E9) + circ(20, -110, 9, INK) + circ(70, -104, 9, INK) + path("M30 -62 Q46 -76 64 -60", "none", 'stroke="#14181c" stroke-width="7"') + path("M-70 -2 V26 H-40 V0 M50 0 V16 H80 V-6", LIME, K) + path("M-90 -60 L-50 -90 M-30 -30 L10 -50", "none", 'stroke="#a5834a" stroke-width="7"'))


@still((65, 65), "in", "rain")
def out_on_the_ledge_in_the_rain():
    b = rect(0, 0, 1920, 1080, "#26345a") + "".join(rect(100 + i * 260, 420 + (i * 83) % 200, 200, 700, "#33426a", K) + "".join(rect(130 + i * 260 + j * 60, 480 + (i * 83) % 200 + k * 90, 34, 44, "#ffd98a" if (i + j * k) % 3 == 0 else "#26345a") for j in range(3) for k in range(4)) for i in range(7)) + mv("still", rect(0, 0, 200, 1080, "#efe6d0", E9) + rect(1720, 0, 200, 1080, "#efe6d0", E9) + rect(0, 860, 1920, 220, "#d9d3c0", E9) + rect(0, 0, 1920, 60, "#efe6d0", E9))
    return b + mv("still", rabbit(960, 900, 1.7) + at(1430, 900, 1, path("M-70 -110 H70 L54 0 H-54z", "#c9703f", K) + path("M0 -110 Q-40 -200 -80 -210 M0 -110 Q10 -220 40 -240 M0 -110 Q50 -170 90 -170", "none", 'stroke="#4f8a4a" stroke-width="13" stroke-linecap="round"')))


@still((66, 66), "in", "")
def im_getting_better_at_legs():
    b = rect(0, 0, 1920, 1080, "#bcd6e6") + "".join(rect(100 + i * 260, 420 + (i * 83) % 200, 200, 700, "#a9bccb", K) for i in range(7)) + mv("still", rect(0, 0, 200, 1080, "#efe6d0", E9) + rect(1720, 0, 200, 1080, "#efe6d0", E9) + rect(0, 800, 1920, 280, "#c3bda9", E9) + ell(560, 900, 190, 44, "#e9e4d4")) + mv("still", at(1540, 860, 1, path("M-70 -110 H70 L54 0 H-54z", "#c9703f", K) + path("M0 -110 Q-40 -200 -80 -210 M0 -110 Q10 -220 40 -240 M0 -110 Q50 -170 90 -170", "none", 'stroke="#4f8a4a" stroke-width="13" stroke-linecap="round"')))
    b += mv("still", at(740, 300, 1, rect(8, 12, 720, 470, "#000", 'opacity=".4" filter="url(#b8)"') + path("M0 0 L300 6 L720 -4 L726 470 L300 464 L-4 474z", KRAFT, 'stroke="#7a5a34" stroke-width="5"') + line("M0 236 H720", "#9a7446", 6) + "".join(text(50, 110 + i * 84, t, 56, "#3a3a3e", IT) for i, t in enumerate(("She liked it.", "", "Next year do the", "legs first."))), -3))
    return b + mv("still", at(1010, 860, 1.3, ell(0, 0, 44, 32, "#c4302b", K) + path("M-44 0 l-40 -24 v48z M44 0 l40 -24 v48z", "#e9b0a0", K) + path("M-20 -16 q14 -10 30 -4", "none", 'stroke="#fff" stroke-width="7"')))
