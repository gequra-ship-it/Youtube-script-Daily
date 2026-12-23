# Chapter 1: The Guest Who Got Lost -------------------------------------------------------
@still((1, 1), "in", "dust")
def he_said_he_was_making_them_better():
    b = scrub(.12) + mv("still", "".join(quiet(q, w, s, i) for i, (q, w, s) in enumerate(((150, 940, .8), (440, 900, .7), (1560, 900, .7), (1800, 940, .8))))) + mv("sway:1.2,7,960,1080", doc(960, 1090, 1.6))
    return b + mv("still", tag(110, 160, "Australia, 1971", 54))


@still((2, 2), "in", "")
def a_stethoscope_on_the_door():
    b = nkit() + mv("still", steth(210, 330, 1.1)) + mv("still", noreen(960, 1010, 1.4, GOLD, 1, old=True, smile=True) + ntable() + cup(620, 940, 1.2) + ell(1290, 960, 110, 34, "#fdfdf8", K) + rect(1240, 926, 100, 34, "#c9965a", 'rx="12" stroke="#14181c" stroke-width="6"'))
    return b + mv("still", listener(1620, 940, 1.0, -30, pencil=False))


@still((3, 3), "in", "")
def a_job_about_counting():
    b = shop() + mv("still", clip(rect(1210, 140, 540, 500, "#000"), noreen(1480, 720, 1.05, GOLD, -1)) + rect(1180, 640, 600, 40, "#8a6a4a", K)) + mv("still", counter() + spike(960, 860, 1.0, 3))
    b += "".join(mv(f"appear:{.05 + i * .06:.2f},.03", circ(300 + (i % 5) * 80, 920 + (i // 5) * 70, 24, "#fdfdf8", K)) for i in range(10))
    return b + mv("still", hand(780, 920, .9, -50, NS, "#fbfcfa"))


@still((4, 4), "in", "")
def the_racket():
    b = hotel(.0, False) + mv("still", palm(250, 1010, 1.25) + palm(1720, 1000, 1.15)) + mv("still", who(960, 1090, 1.4, "#e0a585", "#a5a09a", "bald", "#f0c02e", GOLD, 1, smile=True, over=path("M-40 -250 Q0 -200 40 -250 Q30 -226 0 -222 Q-30 -226 -40 -250z", "#3a1410") + "".join(circ(q, w, 13, c) for q, w, c in ((-110, -100, "#d0402f"), (60, -90, "#3f8ac0"), (120, -50, "#fdfbf3"), (-40, -50, "#5fae5a")))) + bmic(1190, 1060, .8))
    return b + "".join(mv(f"rise:120,{2.4 + i * .5},{i * .3}", text(q, w, "la", 60, "#7a3f5a", IT)) for i, (q, w) in enumerate(((560, 200), (1290, 180), (1470, 300), (640, 780)))) + mv("still", tag(1290, 1010, "Alby Rourke", 48))


@still((5, 5), "right", "")
def eleven_had_got_lost():
    b = rect(0, 0, 1920, 1080, "#8a4a4a") + rect(0, 0, 1920, 300, "#a55a55") + "".join(line(f"M{q} 0 V300", "#8f4a48", 21) for q in range(60, 1920, 130)) + rect(560, 60, 800, 200, "#f0dcc0", E9) + text(720, 190, "B I N G O", 88, "#c9302a", BD)
    for i in range(8):
        x, y = 260 + (i % 4) * 460, 520 + (i // 4) * 330
        b += mv("still", ell(x, y, 170, 70, "#fdfbf3", K) + path(f"M{x - 170} {y} V{y + 130} H{x + 170} V{y}", "#e9e4d6", K) + ell(x, y, 170, 70, "#fdfbf3", K)) + mv(f"vanish:{.1 + i * .1:.2f},.05" if i in (1, 2, 4, 7) else "still", far(x, y - 30, .85, i))
    return b + mv("appear:.5,.1", tag(1330, 1010, "eleven gone", 56, RED))


@still((6, 6), "in", "")
def the_curtains_drawn():
    b = hotel(.0, False) + mv("still", rect(1420, 300, 180, 340, "#d0c0ae", K) + "".join(rect(1446 + i * 74, 330 + j * 100, 50, 62, "#8a4a5a", K) for i in range(2) for j in range(3)))
    return b + mv("still", kev(480, 1090, 1.4, GOLD, 1) + tag(1400, 750, "east wing", 46) + path("M200 900", "none")) + mv("still", at(1300, 1000, 1.2, ell(0, 0, 200, 40, "#c9d3da", K) + ell(-60, -14, 80, 24, "#fdfdf8", K) + ell(-60, -30, 44, 20, "#a5603a", K) + path("M70 -10 V-70 H120 V-10z", "#dfeef0", K)))


@still((7, 7), "in", "")
def he_had_the_head_of_a_bird():
    b = scrub(.1, y=760) + mv("drift:-60,0", docsmall(1330, 860, 1.15, True)) + mv("still", kev(420, 1090, 1.3, GOLD, 1))
    b += mv("still", at(820, 930, 1, path("M-150 0 Q0 -40 150 0 Q0 30 -150 0z M-80 -10 Q-80 -100 0 -96 Q80 -100 80 -10z", "#6b5a44", K)))
    return b + mv("appear:.2,.1", bub(560, 130, "caw! caw!", 54)) + mv("still", tag(1290, 1010, "19 witnesses", 52))


@still((8, 8), "in", "")
def she_knew_the_writing():
    b = shop(.08, False) + mv("still", kev(1500, 1010, 1.35, GOLD, -1)) + mv("still", counter() + spike(620, 930, 1.9, 6)) + mv("still", slip(1210, 860, ("White wax,",), .8, 4, 460))
    return b + mv("still", hand(800, 620, .9, -50, NS, "#fbfcfa"))


@still((9, 9), "in", "dust")
def one_hour_of_quiet():
    b = ntable(0) + mv("still", slip(480, 90, ("White wax, two ounces.", "Silk thread, black.", "One silver needle,", "to be boiled.", "", "One hour of quiet,", "to be taken before noon."), 1.1, -2, 860, 800, 53)) + mv("still", cup(1640, 330, 1.4) + hand(330, 820, 1.0, 40, "#ecd0c0", "#7a5a8f"))
    return b + mv("wipe:.3,.6", line("M540 690 Q800 674 1150 678", RED, 11))


@still((10, 10), "in", "dust")
def i_am_coming_to_see():
    b = tabletop("#6b5a48") + mv("still", at(250, 160, 1, page(0, 0, 640, 330, text(50, 130, "We have no quiet", 56, "#2f5a9a", IT) + text(50, 220, "in stock.", 56, "#2f5a9a", IT), -4))) + mv("appear:.3,.1", slip(960, 430, ("So I have heard, madam.", "", "I am coming to see."), 1.0, 3, 780, 400, 51))
    return b + mv("still", at(420, 850, 1, ell(0, 0, 130, 40, WAX, K) + path("M-130 0 V-90 H130 V0", WAX, K) + ell(0, -90, 130, 40, "#fffdf5", K)) + needle(720, 960, .8, 60))


# Chapter 2: Costume Night ----------------------------------------------------------------
def ball(d=.08):
    b = rect(0, 0, 1920, 1080, "#5a2f4f") + "".join(line(f"M{q} 0 V700", "#643858", 24) for q in range(60, 1920, 140)) + rect(0, 700, 1920, 380, "#a5703f", 'filter="url(#wood)"') + "".join(path(f"M{q} 40 Q{q + 160} 150 {q + 320} 40", "none", 'stroke="#f0c02e" stroke-width="9"') + "".join(circ(q + 40 + i * 60, 74 + (30 if 0 < i < 4 else 0), 17, c) for i, c in enumerate(("#d0402f", "#5fae7a", "#f0c02e", "#3f8ac0", "#e08ab0"))) for q in range(0, 1920, 320))
    return b + dim(d)


def reveller(x, y, s, i):
    b = who(x, y, s, face_(i), "#4a3322", "short", ("#7a4a2a", "#c9302a", "#2f4a8a", "#5fae7a")[i % 4], GOLD, 1 - 2 * (i % 2), smile=True)
    e = [path("M-90 -430 q-30 -60 20 -64 q30 4 24 44z M90 -430 q30 -60 -20 -64 q-30 4 -24 44z", "#7a4a2a", K), path("M-70 -440 L-90 -530 L-30 -470z M70 -440 L90 -530 L30 -470z", "#c9302a", K), path("M-160 -420 Q0 -560 160 -420 Q0 -460 -160 -420z", "#14181c", K) + circ(0, -470, 15, "#d0302a"), ""][i % 4]
    return b + at(x, y, s, e)


@still((11, 11), "in", "")
def a_pirate_and_a_nurse():
    b = ball(.05) + mv("still", noreen(1290, 1090, 1.45, GOLD, -1, nurse=True) + kev(620, 1090, 1.45, GOLD, 1, pirate=True))
    return b + mv("still", tag(720, 250, "Saturday, February 27", 50))


@still((12, 12), "right", "")
def nobody_there_but_a_trunk_of_costumes():
    b = ball(.04) + "".join(mv(f"bob:{8 + i % 3 * 3},{1.6 + i % 3 * .2:.1f},{i * .2:.1f}", reveller(200 + i * 300, 780 + i % 2 * 60, .72, i)) for i in range(6)) + mv("still", kev(960, 1110, 1.2, GOLD, 1, pirate=True))
    return b + mv("still", at(1700, 300, 1, rect(-110, -130, 220, 260, "#26345f", 'stroke="#fdfbf3" stroke-width="15"')))[:0] + mv("appear:.3,.1", bub(110, 210, "There isn't any man, is there.", 48))


@still((13, 13), "in", "")
def the_one_not_dancing():
    b = ball(.2) + mv("still", rect(700, 130, 520, 650, "#26345f", 'stroke="#fdfbf3" stroke-width="24"') + line("M960 130 V780", "#fdfbf3", 13)) + mv("sway:2,6,960,1000", doc(960, 1010, 1.35, 6))
    return b + mv("still", reveller(260, 1100, 1.1, 1) + reveller(1680, 1100, 1.1, 2))


@still((14, 14), "in", "")
def an_inch_off_that_black_collar():
    b = hotel(.12, y=640) + mv("still", at(1500, 980, 1, path("M-60 0 L-40 -150 H40 L60 0z", "#aab3b6", K) + ell(0, -156, 90, 24, "#c9d1d3", K) + path("M-10 -160 L30 -220 L34 -156z", "#59636b", K)))
    b += mv("still", at(1090, 1090, 1.5, path("M-210 0 Q-200 -180 -90 -220 L0 -240 L90 -220 Q200 -180 210 0z", BLK, E9) + path("M-100 -230 Q-110 -430 0 -440 Q110 -430 100 -230z", LEA, E9) + path("M-60 -420 V-240 M0 -436 V-236 M60 -420 V-240", "none", 'stroke="#6b4a2a" stroke-width="7" stroke-dasharray="4 11"') + path("M-170 -410 Q0 -450 170 -410 Q0 -380 -170 -410z M-86 -420 Q-90 -550 0 -546 Q90 -550 86 -420z", BLK, E9) + path("M-110 -230 Q0 -270 110 -230 Q0 -190 -110 -230z", "#2a2e3a", K)))
    return b + mv("still", kev(330, 1110, 1.25, ICE, 1, pirate=True)) + mv("drift:40,-14", hand(800, 740, 1.0, 66, "#e3b596", "#fdfbf3")) + mv("appear:.6,.06", bub(120, 130, "KRRK! They're coming out of the trees!", 44))


@still((15, 15), "in", "")
def the_man_in_the_mask_bowed():
    b = hotel(.12, y=640) + mv("still", noreen(520, 1090, 1.4, ICE, 1, nurse=True)) + mv("sway:5,6,1360,1090", doc(1360, 1100, 1.4, 14, flip=True))
    return b + mv("still", at(860, 990, 1, path("M-50 20 Q-60 -20 0 -10 L70 14 V26 H-50z", "#d0504f", K)) + at(980, 1030, 1, path("M-50 20 Q-60 -20 0 -10 L70 14 V26 H-50z", "#d0504f", K)))


@still((16, 16), "in", "")
def it_was_an_ear_trumpet():
    b = hotel(.25, y=640) + mv("still", noreen(1380, 1130, 1.9, ICE, -1)) + mv("sway:1.5,5,500,1080", doc(560, 1140, 1.7, 6))
    return b + "".join(mv(f"ripple:3.6,{i * 1.2}", circ(1190, 830, 90, "none", 'stroke="#ffe6b0" stroke-width="7" opacity=".7"')) for i in range(3))


@still((17, 17), "in", "")
def there_is_no_one_there():
    b = rect(0, 0, 1920, 1080, LEA) + path("M0 760 Q960 640 1920 820 V1080 H0z", "#8f6438") + "".join(path(d_, "none", 'stroke="#6b4a2a" stroke-width="13" stroke-dasharray="7 22"') for d_ in ("M0 200 Q400 120 700 0", "M1300 0 Q1500 300 1920 380", "M60 900 Q700 760 1900 960")) + circ(960, 500, 400, "#59381f", E9) + circ(960, 500, 330, "#dfe9e6", K) + ell(960, 500, 250, 170, "#f4f0ea", K) + "".join(path(d_, "none", 'stroke="#c9504a" stroke-width="6"') for d_ in ("M720 480 q60 10 90 -10 q20 10 40 0", "M1200 520 q-50 -20 -90 6", "M780 590 q40 -30 80 -20", "M1140 410 q-30 30 -60 30"))
    b += mv("sway:3,5,960,900", circ(960, 500, 120, "#8b979d", K) + circ(960, 500, 58, "#14181c") + circ(930, 466, 22, "#ffffff")) + mv("still", path("M690 330 Q960 190 1230 330 L1240 380 Q960 260 680 380z", "#c9a583", K))
    return b + mv("appear:.4,.12", bub(440, 900, "Madam, there is no one there.", 56))


@still((18, 18), "in", "")
def they_just_wouldnt_stop():
    b = scrub(.14, y=640) + mv("still", path("M700 1080 Q900 820 1920 900 V1080z", "#d9c08a", K) + line("M1700 900 V560", "#fdfbf3", 15) + path("M1700 560 L1840 600 L1700 640z", "#d0402f", K) + text(1730, 616, "9", 44, "#fdfbf3", BD))
    b += mv("drift:-26,0", "".join(quiet(q, w, s, i, side=-1) for i, (q, w, s) in enumerate(((960, 960, .95), (1230, 920, .85), (1480, 960, .9))))) + mv("still", who(420, 1110, 1.2, "#ecc9b3", "#c9963f", "short", "#3f5f8a", ICE, 1, hat=("cap", "#26345f")))
    return b + mv("still", tag(110, 170, "eyes like windows in an empty house", 42))


# Chapter 3: Home by Supper ---------------------------------------------------------------
@still((19, 19), "in", "")
def it_was_gone_upstairs():
    b = shop(.06, False) + mv("still", who(1500, 1010, 1.4, "#e0a98f", "#8f8a80", "part", "#26345f", GOLD, -1, beard="moustache", over="".join(circ(0, q, 9, BRASS) for q in (-120, -70, -20))) + at(1130, 830, .9, line("M0 0 V-520", "#8b979d", 17) + "".join(path(f"M{q - 50} {w} q24 34 48 0 q24 34 48 0", "#14181c", K) for q, w in ((-60, -440), (60, -360), (-60, -280), (60, -200)))))
    b += mv("still", kev(520, 1010, 1.4, GOLD, 1) + counter() + at(760, 900, 1, path("M-200 130 V-60 H200 V130z", "#c99a5f", E9) + path("M-200 -60 L-250 -120 M200 -60 L250 -120", "none", E9) + rect(-130, -110, 90, 70, "#3a4a6f", K) + rect(-20, -130, 90, 90, "#7a2f3a", K)))
    return b + mv("still", spike(1700, 960, .9, 6))


@still((20, 20), "right", "")
def home_by_supper():
    b = hotel(.04, False, y=640) + mv("still", at(560, 860, 1, rect(-440, -250, 880, 230, "#2a2e38", E9) + "".join(rect(-410 + i * 140, -220, 110, 90, "#7f9ab0", K) for i in range(6)) + "".join(circ(q, -10, 60, "#14181c", K) + circ(q, -10, 26, "#8b979d") for q in (-280, 280))))
    b += mv("still", "".join(at(80 + i * 118, 1070, .8, bk(0, 0, 1, "#1d2028", "#4a3322")) for i in range(11))) + mv("still", prew(1620, 1090, 1.3, GOLD, -1) + at(1290, 980, 1, rect(-110, -100, 220, 110, "#c99a5f", K) + "".join(rect(-90 + i * 48, -150, 26, 60, "#7a4a1f", K) for i in range(4))))
    return b + mv("still", tag(1200, 170, "sixteen men, two crates", 46))


@still((21, 21), "in", "")
def well_thats_that():
    b = shop(.16, False) + mv("still", noreen(620, 1010, 1.4, GOLD, 1)) + mv("still", counter() + recorder(1240, 800, 1.3)) + mv("pulse:.4,2", glow(1240, 700, 380, 240, .6)) + mv("still", at(1640, 930, 1, rect(-80, -120, 160, 120, "#5fae7a", K) + text(-62, -50, "COUGH", 40, "#fdfbf3", BD)))
    return b + mv("appear:.2,.1", bub(830, 170, "...no teeth.", 60)) + waves(1500, 560, 3, YEL, 1)


@still((22, 22), "in", "")
def then_the_tea_tree_stood_up():
    b = scrub(.1, y=600) + "".join(mv(f"appear:{.05 + i * .05:.2f},.04", far(140 + i * 150 + (i % 3) * 20, 760 + i % 3 * 90, 1.0 + i % 3 * .2, i)) for i in range(12))
    r = random.Random(4)
    b += mv("still", "".join(ell(r.randint(0, 1920), r.randint(700, 1060), 26, 11, r.choice(("#6b8a4a", "#8a9a4f", "#4f6f3a"))) for _ in range(60)))
    return b + mv("still", tag(110, 170, "thirty-nine", 60)) + mv("still", at(1700, 830, 1, bk(0, 260, 1.2, "#1d2028", "#4a3322")))


@still((23, 23), "in", "")
def he_was_murmuring_to_it():
    b = scrub(.12, y=640) + mv("still", at(1040, 980, 1, path("M-420 0 Q-430 -90 -340 -90 H380 Q450 -80 440 0z", "#5a4430", E9) + ell(420, -44, 40, 48, "#a5784a", K))) + mv("still", doc(960, 960, 1.35, 20))
    b += mv("still", at(1180, 900, 1, ell(0, 0, 96, 84, "#e0a585", E9) + path("M-40 -10 h26 M14 -10 h26 M-30 34 Q0 22 30 34", "none", 'stroke="#14181c" stroke-width="7"') + path("M-96 20 Q-60 100 0 96 Q60 100 96 20", "none", 'stroke="#c9c4ba" stroke-width="15"')) + hand(1070, 900, .7, 70, "#d9c0b0", BLK) + hand(1300, 890, .7, -70, "#d9c0b0", BLK, True))
    return b + mv("appear:.4,.12", bub(120, 130, "I shall come with you, and they will lie down.", 44))


@still((24, 24), "in", "")
def they_stood_in_the_rose_garden():
    b = hotel(.12, y=600) + mv("still", "".join(far(130 + i * 140, 800 + i % 2 * 50, .95, i) for i in range(13)) + "".join(circ(60 + i * 88, 890 + (i * 37) % 60, 24, ("#d0405a", "#e08ab0", "#f4e0d0")[i % 3], K) for i in range(22)) + rect(0, 940, 1920, 140, "#2f4a3a", K))
    return b + mv("still", doc(960, 1110, 1.2, 4)) + mv("still", tag(1290, 1020, "not a sound", 50))


# Chapter 4: The East Wing ----------------------------------------------------------------
@still((25, 25), "in", "")
def he_laid_one_finger_behind_the_ear():
    b = wing(.05) + mv("still", chair_(560, 1010, 1.25)) + mv("still", who(560, 1010, 1.2, "#d3a083", "#59402a", "short", "#6b7f8a", GOLD, 1, beard="stubble", shut=True, over=text(-70, -70, "4471", 56, "#fdfbf3", BD))) + mv("still", doc(1280, 1090, 1.5, 0, flip=True))
    return b + mv("drift:-30,0", hand(690, 610, .8, -76, "#d9c0b0", BLK, True)) + mv("still", tag(1330, 160, "Stan Weaver", 48))


@still((26, 26), "in", "")
def like_a_thread_from_a_hem():
    b = wing(.25) + mv("still", ear_(620, 640, 1.3)) + mv("wipe:.1,.7", path("M700 700 Q900 560 1080 640 T1420 500", "none", 'stroke="#0e0f14" stroke-width="11" stroke-linecap="round"')) + mv("still", circ(700, 706, 13, "#c9302a")) + mv("still", needle(1430, 660, .8, 10, False) + hand(1500, 540, 1.1, -50, "#d9c0b0", BLK, True))
    return b + mv("still", clockw(1660, 240, .9, 4, 4, 40) + tag(1420, 960, "four minutes", 50))


@still((27, 27), "in", "")
def no_need_to_shout_doc():
    b = wing(.05) + mv("still", who(1380, 1010, 1.35, "#d3a083", "#59402a", "short", "#6b7f8a", GOLD, -1, smile=True, over=text(-70, -70, "4471", 56, "#fdfbf3", BD)) + hallam(480, 1010, 1.35, GOLD, 1)) + mv("still", ktable(830, 0, False)) + mv("still", at(930, 900, 1, "".join(rect(-120 + (i % 6) * 40, -70 + (i // 6) * 26, 40, 26, "#23282f" if (i + i // 6) % 2 else "#fdfbf3") for i in range(30)) + "".join(circ(q, w, 14, c, K) for q, w, c in ((-60, -44, "#d0402f"), (20, -20, "#d0402f"), (60, 20, "#fdfbf3")))))
    return b + mv("still", at(620, 130, 1, page(0, 0, 330, 180, text(30, 116, "WHY NOT", 64, INK, BD), -5))) + mv("appear:.35,.1", page(1000, 90, 470, 200, text(36, 90, "no need", 54, "#2f5a9a", IT) + text(36, 156, "to shout Doc", 54, "#2f5a9a", IT), 4))


@still((28, 28), "in", "")
def he_shouted():
    b = hotel(.1, False, y=640) + mv("still", rect(1690, 300, 70, 340, "#a5583a", K)) + "".join(mv(f"rise:200,{4 + i * .7},{i}", circ(1725 + i * 14, 270 - i * 30, 46 + i * 9, "#59636b", 'opacity=".6"')) for i in range(4)) + mv("jitter:4", doc(620, 1090, 1.45, -10))
    return b + mv("still", noreen(1330, 1090, 1.25, GOLD, -1)) + mv("appear:.4,.06", bub(130, 110, "I gave you nine well men!", 60))


@still((29, 29), "in", "")
def a_finger_up_in_every_doorway():
    b = corr(.03) + mv("still", quiet(200, 1040, .95, 0, True, leaf=False) + quiet(1720, 1040, .95, 1, True, side=-1, leaf=False) + quiet(510, 820, .55, 2, True, leaf=False) + quiet(1410, 820, .55, 3, True, side=-1, leaf=False))
    return b + mv("still", at(960, 990, 1, ell(-60, 0, 40, 24, "#c9d3da", K, ) + line("M-26 0 H130", "#14181c", 21) + line("M-26 0 H130", "#c9d3da", 11))) + mv("ripple:2.6", ell(960, 1000, 200, 44, "none", 'stroke="#fdfbf3" stroke-width="7"'))


@still((30, 30), "in", "")
def some_people_go_and_look_at_the_sea():
    b = shop(.14, False) + mv("still", noreen(1330, 1030, 1.6, GOLD, -1, shut=True)) + mv("sway:1.2,6,560,1080", doc(560, 1070, 1.5, 8)) + mv("still", counter(900)) + mv("still", clockw(1700, 220, .9, 6, 0))
    return b + mv("pulse:.3,5", glow(1120, 780, 220, 200, .5))


@still((31, 31), "in", "")
def it_has_all_the_words():
    b = wing(.12) + mv("still", prew(420, 1010, 1.35, GOLD, 1) + doc(1440, 1040, 1.45, 4, flip=True)) + mv("still", rect(0, 860, 1920, 220, "#8a5a34", K) + tapeb(900, 960, 1.0))
    return b + mv("appear:.2,.1", bub(110, 120, "What do you call it?", 52)) + mv("appear:.5,.12", bub(980, 50, "It has all the words.", 54))


@still((32, 32), "in", "dust")
def a_language_nobody_could_think_in():
    b = rect(0, 0, 1920, 1080, "#33404f") + rect(180, 120, 1560, 800, "#4a3a2c", E9) + rect(230, 170, 1460, 700, "#7a2f3f") + mv("still", rect(380, 230, 560, 580, "#efe0bb", K) + rect(960, 230, 560, 580, "#efe0bb", K))
    r = random.Random(9)
    g_ = ""
    for q in (420, 1000):
        for w in range(290, 780, 52):
            x = q
            while x < q + 440:
                a = r.randint(16, 40)
                g_ += path(f"M{x} {w} q{a * .3:.0f} {-r.randint(10, 34)} {a * .6:.0f} 0 t{a * .5:.0f} {r.choice((-16, 24, 6))}", "none", 'stroke="#3a2414" stroke-width="5" stroke-linecap="round"')
                x += a + r.randint(6, 22)
    b += mv("still", g_) + mv("still", rect(180, 120, 1560, 800, "#dff0f6", 'opacity=".12"') + path("M260 900 L700 140 H860 L420 900z", "#ffffff", 'opacity=".12"')) + mv("still", tag(660, 1010, "second floor, case 9", 48))
    return b


# Chapter 5: What the Jars Said -----------------------------------------------------------
def fridge(d=.05, jars=True):
    b = rect(0, 0, 1920, 1080, "#33404f") + rect(380, 40, 1160, 1000, "#e9eef0", 'rx="40" stroke="#14181c" stroke-width="11"') + rect(440, 100, 1040, 880, "#bfe0e6", 'rx="20" stroke="#14181c" stroke-width="7"')
    if jars:
        for j, y in enumerate((370, 660, 950)):
            b += "".join(jarh(540 + i * 168, y - 10, .95, i) for i in range(6)) + rect(440, y - 12, 1040, 20, "#f7fbfc", K)
    return b + dim(d)


@still((33, 33), "in", "")
def like_a_hair_in_water():
    return fridge(.03) + mv("pulse:.25,5", glow(960, 500, 640, 480, .6, "cold")) + mv("still", noreen(180, 1100, 1.1, ICE, 1)) + mv("still", at(1680, 900, 1, rect(-70, -110, 140, 110, "#fdfbf3", K) + text(-58, -40, "INSULIN", 28, RED, BD)))


@still((34, 34), "in", "")
def that_is_alby_rourke_singing():
    b = shop(.12, False) + mv("still", kev(700, 960, 1.3, GOLD, 1, guard=True) + noreen(230, 1010, 1.1, GOLD, 1)) + mv("still", counter() + "".join(jarh(950 + i * 200, 890, 1.15, i) for i in range(5)))
    return b + "".join(mv(f"rise:160,{2.6 + i * .4},{i * .5}", text(900 + i * 70, 560, "la", 58, "#7a3f5a", IT)) for i in range(3)) + mv("appear:.4,.1", bub(900, 160, "That's Alby. Singing.", 56))


@still((35, 35), "right", "")
def they_will_find_you_out():
    b = shop(.4, False) + mv("still", counter(820) + "".join(jarh(260 + i * 350, 930, 1.75, i) for i in range(5)))
    for i, t in enumerate(("No good", "They'll find out", "Too late", "Look at you", "Your fault")):
        b += mv(f"appear:{.05 + i * .16:.2f},.1", bub((60, 330, 880, 1080, 1390)[i], (370, 180, 380, 180, 380)[i], t, 44))
    return b


@still((36, 36), "in", "")
def it_was_the_voice_in_your_head():
    b = rect(0, 0, 1920, 1080, "#e6d3a5") + "".join(at(260 + i * 460, 860, 1, path("M-170 160 Q-180 -60 -70 -90 Q-170 -180 -140 -330 Q-90 -470 60 -450 Q190 -420 180 -280 L220 -200 L176 -180 Q180 -90 80 -80 Q150 -40 160 160z", ("#8a6a4a", "#a5603a", "#4a6a7a", "#59405f")[i], E9)) for i in range(4))
    b += "".join(mv(f"appear:{.05 + i * .2:.2f},.1", hair_(270 + i * 460, 600, 2.0)) for i in range(4)) + mv("wipe:.1,.85", path("M300 380 Q490 250 700 390 Q900 250 1160 390 Q1380 250 1620 390", "none", 'stroke="#0e0f14" stroke-width="8" stroke-dasharray="20 14"'))
    return b + mv("still", tag(130, 160, "mother to child", 50) + tag(1320, 160, "700 years", 50))


@still((37, 37), "in", "")
def a_kitchen_when_everybodys_gone_out():
    b = nkit(.0) + mv("still", rect(560, 560, 560, 30, "#c9965a", K) + line("M600 590 V860 M1080 590 V860", "#8a5a34", 26) + cup(840, 510, .9)) + mv("still", noreen(1590, 1090, 1.25, GOLD, -1, old=True)) + mv("pulse:.25,7", glow(900, 460, 520, 330, .5))
    return b + mv("sway:2,7,450,300", at(450, 400, 1, path("M-60 -130 H60 L80 130 H-80z", "#d98a5a", K))) + mv("appear:.35,.12", bub(520, 90, "I know what I think. I just don't get told.", 40))


@still((38, 38), "in", "")
def it_broke_on_the_lino():
    b = shop(.12, False) + mv("still", rect(0, 640, 1920, 440, "#c9b48a", K) + "".join(rect(q, w, 160, 110, "#8a5a4a", 'opacity=".5"') for w in range(640, 1080, 220) for q in range((w // 220) % 2 * 160, 1920, 320)))
    b += mv("still", kev(560, 1090, 1.4, GOLD, 1, guard=True) + hand(700, 640, .7, -30, "#e3b596", "#262b36", True)) + mv("still", at(1290, 960, 1.4, "".join(path(d_, "#cfe0e2", K) for d_ in ("M-120 0 L-60 -70 L-20 10z", "M0 20 L40 -60 L90 10z", "M100 40 L160 0 L170 60z", "M-60 60 L-10 40 L0 90z")) + path("M-30 -100 Q20 -140 70 -100 L60 -70 H-20z", WAX, K)))
    return b + mv("appear:.35,.08", bub(880, 130, "Oh, that's odd.", 54)) + mv("appear:.6,.08", bub(1140, 300, "No it isn't.", 54))


@still((39, 39), "in", "")
def two_of_them_argued():
    b = wing(.1, True) + mv("still", kev(960, 1090, 1.7, ICE, 1, guard=True)) + "".join(mv(f"vanish:{.12 + i * .16:.2f},.08" if i % 2 else f"appear:{.05 + i * .13:.2f},.06", bub((110, 1210, 150, 1250, 90)[i], (190, 250, 440, 500, 690)[i], ("Yes you did", "No I didn't", "You did", "Who said so", "I did")[i], 46)) for i in range(5))
    return b + mv("still", at(1010, 620, 1, path("M0 0 q6 40 0 60", "none", 'stroke="#c9302a" stroke-width="9" stroke-linecap="round"')))[:0] + mv("appear:.7,.1", tag(1330, 1000, "thank you", 54))


@still((40, 40), "in", "")
def i_could_leave_the_gate_open():
    b = wing(.14, True) + mv("still", at(1370, 1010, 1, path("M-330 -230 H330 Q330 0 200 0 H-200 Q-330 0 -330 -230z", "#f4f6f4", E9) + rect(-350, -254, 700, 34, "#ffffff", K))) + mv("still", doc(1330, 860, 1.25, 12, flip=True) + path("M1040 780 H1700 V800 H1040z", "#ffffff", K)) + mv("still", noreen(480, 1090, 1.45, ICE, 1) + at(330, 1040, .5, jarh(0, 0)) + at(640, 1040, .5, jarh(0, 0)))
    return b + mv("still", at(1000, 1040, .9, far(0, 0, 1, 3, True)))[:0] + mv("appear:.4,.12", bub(60, 60, "I could leave the gate open.", 52))


# Chapter 6: Four Minutes -----------------------------------------------------------------
@still((41, 41), "in", "")
def this_is_him_working():
    b = rect(0, 0, 1920, 1080, "#a9d9ea") + hills(560, "#b9b06a") + rect(0, 620, 1920, 460, "#c9a86a", 'filter="url(#rough)"') + "".join(mv(f"bob:6,{2 + i % 3 * .4:.1f},{i * .3:.1f}", at(160 + i * 320, 800 + i % 2 * 50, 1, path("M-130 0 V-150 Q-130 -190 -80 -190 H90 Q130 -190 140 -230 L190 -250 L220 -180 L190 -140 L140 -130 V0 H110 V-70 H-90 V0z", ("#7a3f22", "#23180f", "#a5603a")[i % 3], E9) + path("M190 -190 q40 0 40 30 l-34 10z", "#f0dcc0", K))) for i in (0, 1, 4, 5))
    b += mv("still", rect(800, 860, 320, 220, "#8a5f3a", E9) + lenn(960, 900, 1.25, GOLD, 1, smile=True) + line("M690 780 H1240", "#59402a", 26)) + mv("still", rect(0, 0, 1920, 1080, "none", 'stroke="#f7f2e2" stroke-width="70"'))
    return b + mv("still", bub(1180, 230, "eighty-eighty-five-ninety!", 36))


@still((42, 42), "in", "")
def going_round_again():
    b = rect(0, 0, 1920, 1080, "#2f3a5f") + "".join(line(f"M{q} 0 V760", "#364268", 19) for q in range(60, 1920, 120)) + mv("still", rect(300, 700, 1500, 380, "#5f6f9a", E9) + noreen(1500, 800, .95, ICE, -1)[:0] + ell(1500, 700, 210, 70, "#c9d3e6", K)) + mv("still", lenn(640, 1010, 1.4, ICE, 1, hat=False))
    b += mv("appear:.15,.15", at(1230, 330, 1, ell(0, 0, 420, 210, "#4a5f8a", 'opacity=".9" stroke="#8f9ac0" stroke-width="7"') + path("M-380 60 Q0 20 380 60 V120 Q0 200 -380 120z", "#2f4a7a") + path("M-190 40 H150 L110 100 H-150z", "#59402a", K) + "".join(circ(-130 + i * 50, 14, 24, "#8f9a7a", K) for i in range(6)) + circ(270, 90, 24, "#e0b89f", K) + line("M270 110 L300 50", "#e0b89f", 11)))
    return b + mv("still", clockw(180, 220, .9, 2, 0)) + mv("still", tag(1480, 560, "Teddy", 42)[:0] + "")


@still((43, 43), "in", "")
def all_right_nor():
    b = rect(0, 0, 1920, 1080, "#a9d9ea") + hills(520, "#b9b06a") + rect(0, 600, 1920, 480, "#c9a86a", 'filter="url(#rough)"') + "".join(line(f"M0 {q} H1920", "#8a5f3a", 24) for q in (640, 730)) + "".join(rect(q, 590, 34, 220, "#6b4a2c", K) for q in range(100, 1920, 360))
    b += mv("still", lenn(1290, 1090, 1.5, GOLD, -1, hat=False) + noreen(620, 1090, 1.4, GOLD, 1) + at(960, 1010, 1, path("M-160 0 Q0 -46 160 0 Q0 34 -160 0z M-84 -12 Q-90 -122 0 -116 Q90 -122 84 -12z", "#c9a878", K)))
    return b + mv("appear:.4,.12", bub(860, 110, "All right, Nor. That'll do me.", 48))


@still((44, 44), "in", "")
def how_much_for_the_hotel():
    b = hotel(.12, y=600, lit=lambda i, j: False) + mv("still", "".join(circ(475 + i * 88, 372 + j * 100, 13, "#c9b0a0") for i in range(13) for j in range(3) if (i * 3 + j) % 4)) + mv("sway:3,4,1500,600", at(1700, 640, 1, line("M0 0 V-420", "#c9d3da", 13) + path("M6 -400 q24 180 4 330", "none", 'stroke="#fdfbf3" stroke-width="6"')))
    b += mv("still", "".join(circ(60 + i * 88, 900 + (i * 37) % 60, 24, ("#a5405a", "#c97a9a", "#d9c6c0")[i % 3], K) for i in range(22)) + lenn(760, 1110, 1.2, ICE, 1) + noreen(420, 1110, 1.1, ICE, 1) + docsmall(1420, 860, .9, True) + lampo(1330, 850, .7))
    return b + mv("appear:.25,.1", bub(500, 90, "Fine old property, sea views...", 46))


@still((45, 45), "in", "")
def going_once():
    b = wing(.2, True) + mv("still", chair_(960, 1010, 1.4)) + mv("still", lenn(960, 1030, 1.3, GOLD, -1, hat=False, shut=True) + noreen(350, 1090, 1.35, GOLD, 1) + doc(1620, 1090, 1.4, 6, flip=True)) + mv("still", hand(760, 960, .8, 74, NS, "#fbfcfa") + hand(1120, 620, .7, -72, "#d9c0b0", BLK, True))
    return b + mv("still", lampo(1240, 330, .8)[:0]) + mv("appear:.2,.1", bub(650, 110, "Going once...", 60)) + mv("still", tag(110, 160, "4:00", 60))


@still((46, 46), "in", "")
def his_whole_face_came_down():
    b = wing(.1, True) + mv("pulse:.3,6", glow(960, 560, 620, 460, .6)) + mv("still", chair_(960, 1010, 1.4) + lenn(960, 1030, 1.5, GOLD, 1, hat=False, shut=True))
    return b + mv("still", tag(1330, 960, "nine happy days", 50))


@still((47, 47), "in", "")
def he_did_that_whenever_she_made_a_noise():
    b = rect(0, 0, 1920, 1080, "#e3c9a0") + "".join(line(f"M{q} 0 V780", "#d9bb8c", 24) for q in range(60, 1920, 130)) + rect(960, 100, 460, 420, "#26345f", 'stroke="#fdfbf3" stroke-width="24"') + mv("slide:0,170,.15,.5", rect(972, 112, 436, 200, "#7f9ac0", 'stroke="#fdfbf3" stroke-width="17" opacity=".85"')) + rect(0, 780, 1920, 300, "#8a5f3a", 'filter="url(#wood)"')
    b += mv("still", lenn(1500, 1090, 1.35, GOLD, -1, hat=False) + sink(560, 880, .9)) + mv("still", noreen(330, 1090, 1.25, GOLD, 1)) + mv("still", at(980, 1000, 1.5, jarh(0, 0, 1, 0, "L.A.")))
    return b + mv("appear:.05,.05", bub(520, 170, "moooo", 54))[:0]


# Chapter 7: Seven to Nothing -------------------------------------------------------------
def office(d=.06):
    b = rect(0, 0, 1920, 1080, "#7a5f4a") + "".join(line(f"M{q} 0 V700", "#6b523f", 13) for q in range(50, 1920, 96)) + rect(700, 80, 520, 300, "#f0dcc0", E9) + rect(730, 110, 460, 240, "#7fb8cf") + path("M730 350 L900 220 L1040 300 L1190 240 V350z", "#5f9a5a")
    return b + dim(d)


SEVEN = (("#e0b89f", "#8f8a80"), ("#ecc9b3", "#59402a"), ("#d3a083", "#23180f"), ("#e0b89f", "#c9c4ba"), ("#ecc9b3", "#a5682a"))


@still((48, 48), "in", "")
def the_same_eight_words():
    b = office() + mv("still", "".join(who(120 + i * 280, 850, .8, *SEVEN[i % 5], ("short", "part")[i % 2], ("#3f4f6a", "#59503f", "#4a5a4f", "#5a3f4a", "#3a4252")[i % 5], GOLD, 1) for i in range(7))) + mv("still", prew(545, 860, .9, GOLD, 1)[:0]) + mv("still", rect(0, 780, 1920, 300, "#5a3420", K))
    return b + "".join(mv(f"appear:{.08 + i * .1:.2f},.06", page(60 + i * 266, 850 + (i % 2) * 24, 230, 190, text(18, 66, "What is a man", 26, INK, IT) + text(18, 108, "without his", 26, INK, IT) + text(18, 150, "own voice?", 26, INK, IT), (-4, 3, -2, 5, -3, 2, 4)[i])) for i in range(7))


@still((49, 49), "in", "")
def it_was_frightened():
    b = rect(0, 0, 1920, 1080, "#b9d3d0") + "".join(rect(q, r, 150, 150, "#aac6c2", 'stroke="#c9e0dd" stroke-width="7"') for r in range(0, 700, 160) for q in range(0, 1920, 160)) + mv("still", at(960, 980, 1.5, who(0, -90, 1, "#e0b89f", "#59402a", "short", "#e0b89f", GOLD, 1, over=path("M-80 -260 Q-90 -190 0 -186 Q90 -190 80 -260 Q40 -230 0 -236 Q-40 -230 -80 -260z", "#fdfdfb", 'stroke="#c9d3da" stroke-width="5"')) + path("M-420 -170 H420 Q420 100 260 100 H-260 Q-420 100 -420 -170z", "#fdfdfb", E9) + "".join(circ(q, -186, 40, "#ffffff", 'stroke="#c9d3da" stroke-width="5"') for q in range(-360, 400, 80))))
    return b + mv("sway:3,4,1330,300", hair_(1240, 330, 1.7)) + mv("appear:.35,.12", bub(1080, 90, "Quite sensible, really.", 46))


@still((50, 50), "in", "")
def seven_to_nothing():
    b = office(.1) + mv("still", noreen(380, 1090, 1.5, GOLD, 1) + prew(1500, 1010, 1.4, GOLD, -1, smile=True)) + mv("still", rect(800, 860, 1120, 220, "#5a3420", K)) + "".join(mv(f"appear:{.2 + i * .06:.2f},.04", hand(860 + i * 150, 800 + (i % 2) * 30, .6, (i - 3) * 4, SEVEN[i % 5][0], "#3f4f6a")) for i in range(7))
    return b + mv("appear:.7,.1", tag(800, 480, "7 - 0", 100, RED))


@still((51, 51), "in", "")
def he_was_begging():
    b = office(.2) + mv("jitter:3", doc(960, 1090, 1.75, -8, hat=False)) + mv("still", hand(520, 560, 1.0, -30, "#d9c0b0", BLK) + hand(1440, 560, 1.0, 30, "#d9c0b0", BLK, True)) + mv("still", noreen(1720, 1110, 1.0, GOLD, -1) + who(180, 1110, 1.0, *SEVEN[0], "short", "#59503f", GOLD, 1))
    return b + mv("appear:.35,.1", bub(520, 90, "Four minutes! Only four minutes!", 50))


@still((52, 52), "in", "")
def the_clock_went_past_four_minutes():
    b = office(.3) + mv("still", noreen(520, 1090, 1.6, GOLD, 1, ) + needle(860, 760, .8, 20, False) + hand(860, 700, .8, -10, NS, "#fbfcfa")) + mv("still", clockw(1400, 380, 2.0, 5, 5, 30)) + mv("still", at(1400, 1000, 1, path("M-420 60 Q-400 -60 -200 -70 H300 Q420 -60 430 60z", "#7a2f3a", E9) + ell(-330, -30, 80, 64, "#e6c8b8", K) + path("M-370 -40 h24 M-330 -40 h24", "none", 'stroke="#14181c" stroke-width="7"')))
    return b


# Chapter 8: The Last Prescription --------------------------------------------------------
@still((53, 53), "in", "dust")
def this_one_said_myself():
    b = ntable(0) + mv("still", slip(330, 330, ("",), .9, -16, 760, 560) + slip(380, 260, ("",), .9, -8, 760, 560)) + mv("still", slip(560, 100, ("For:  myself", "", "White wax.", "Black thread.", "One hour of quiet."), 1.15, 2, 760, 700, 64)) + mv("wipe:.2,.45", path("M720 240 Q940 260 1090 236", "none", f'stroke="{RED}" stroke-width="13"'))
    return b + mv("still", hand(330, 860, 1.0, 40, "#ecd0c0", "#7a5a8f") + listener(1720, 830, 1.0, -30, pencil=False))


@still((54, 54), "in", "")
def that_was_what_the_mask_was_for():
    b = rect(0, 0, 1920, 1080, "#3f4a63") + "".join(rect(60 + i * 0, q, 560, 24, "#8f9ab0", K) + "".join(rect(80 + j * 130, q - 70, 116, 70, c, K) for j, c in enumerate(("#fdfbf3", "#e9eef0", "#dfe6ea", "#fdfbf3"))) for i, q in enumerate((260, 480, 700))) + mv("still", doc(1160, 1080, 1.7, 4, hat=False, chain=True)) + mv("still", at(1450, 730, 1, "".join(ell(q, w, 34, 24, "#f4f0e2", K) for q, w in ((0, 0), (44, 20), (-30, 24)))))
    b += mv("still", line("M1700 0 V1080", "#14181c", 54) + line("M1700 0 V1080", "#8b979d", 38))
    return b + mv("appear:.35,.12", bub(700, 110, "I have come to doubt it.", 54))


@still((55, 55), "in", "")
def it_was_just_a_face():
    b = rect(0, 0, 1920, 1080, "#33405a") + mv("pulse:.25,6", glow(960, 520, 640, 500, .6)) + mv("still", who(960, 1080, 1.7, "#f4e6dc", "#e3dccb", "long", BLK, GOLD, 1)) + "".join(mv(f"fall:150,{3.4 + i * .6},{i * 1.1}", ell(960 + (-46, 48)[i], 560, 8, 14, "#dff0fa", 'stroke="#8fb0c8" stroke-width="3"')) for i in range(2))
    b += mv("still", at(1500, 940, 1.1, path("M-100 -90 Q-120 -270 0 -280 Q110 -270 104 -170 L300 -50 Q310 -36 290 -36 L70 -76 Q0 -40 -100 -90z", LEA, E9) + circ(44, -178, 38, "#5a4028", K) + circ(44, -178, 27, "#14181c"))) + mv("still", hand(420, 640, 1.0, 40, NS, "#fbfcfa"))
    return b


@still((56, 56), "in", "")
def she_drew_it_out_hand_over_hand():
    b = rect(0, 0, 1920, 1080, "#3f4a63") + mv("still", at(960, 860, 1.4, ell(0, 0, 420, 130, "#f4f6f4", E9) + ell(0, -10, 370, 104, "#dfe6ea", K)))
    d = "M980 420 Q700 560 760 760 Q880 960 1200 880 Q1420 800 1200 740 Q900 700 700 820 Q640 900 960 930 Q1300 920 1290 820 Q1200 760 960 780 Q820 800 900 860 Q1040 900 1130 850"
    b += mv("wipe:.05,.95", path(d, "none", 'stroke="#0e0f14" stroke-width="19" stroke-linecap="round"')) + mv("still", hand(900, 400, 1.0, 130, NS, "#fbfcfa") + hand(1090, 330, 1.0, 220, NS, "#fbfcfa", True))
    return b + mv("appear:.6,.12", bub(1390, 300, "I'm home!", 66))


@still((57, 57), "in", "")
def sticking_out_ears():
    b = rect(0, 0, 1920, 1080, "#8f9a9f", 'filter="url(#stone)"') + dim(.1) + mv("still", rect(560, 120, 800, 880, "#7a868c", E9) + "".join(ell(960 + q * 176, 560, 50, 74, "#e3b596", E9) for q in (-1, 1)) + doc(960, 1010, 1.5, 0))
    return b + mv("still", at(1660, 760, .9, page(-190, -200, 380, 300, path("M80 230 V120 Q80 60 130 60 Q180 60 180 120 V230 M180 110 L300 170", "none", 'stroke="#2f5a9a" stroke-width="9"') + text(220, 90, "me", 48, "#2f5a9a", IT), 6))) + mv("still", tag(110, 170, "eleven days", 54))


# Chapter 9: Why They're Quiet ------------------------------------------------------------
@still((58, 58), "in", "dust")
def frost_tonight_cover_the_beans():
    b = ntable(0) + mv("still", at(420, 700, 1.1, rect(-280, -330, 560, 520, "#c9483a", 'rx="30" stroke="#14181c" stroke-width="9"') + rect(-240, -290, 480, 440, "#8a2f28", 'rx="20"') + "".join(rect(-210, -260 + i * 56, 420, 330, ("#f7f0dc", "#e9dcb8", "#dfe6ea")[i % 3], K) for i in range(3)))) + mv("still", at(960, 180, 1.1, page(0, 0, 780, 460, path("M0 0 L390 200 L780 0", "none", 'stroke="#c9b484" stroke-width="7"') + text(60, 270, "frost tonight cover the beans.", 38, "#2f5a9a", IT) + text(60, 360, "You were singing in the bath.", 38, "#2f5a9a", IT), 3)))
    return b + mv("still", listener(1560, 860, 1.1, -24, pencil=False))


@still((59, 59), "in", "")
def and_he_talked():
    b = rect(0, 0, 1920, 1080, "#3a4460") + "".join(line(f"M{q} 0 V800", "#424d6b", 21) for q in range(60, 1920, 130)) + rect(1380, 130, 330, 360, "#5a6a8f", E9) + path("M1380 130 H1545 V490 H1380z M1545 130 H1710 V490 H1545z", "#8a4a5a", K) + mv("still", rect(120, 760, 1680, 320, "#7f9a8f", E9) + ell(640, 700, 330, 90, "#eef2f0", K)) + mv("still", lenn(720, 930, 1.3, GOLD, 1, hat=False, old=True) + noreen(1130, 960, 1.35, GOLD, -1, old=True) + rect(120, 860, 1680, 220, "#7f9a8f", K))
    return b + mv("still", tag(110, 160, "2002", 60)) + "".join(mv(f"appear:{.3 + i * .08:.2f},.06", ell(900 + i * 26, 540 - i * 3, 7, 7, "#fdfbf3")) for i in range(3))


@still((60, 60), "in", "")
def trying_the_doors():
    b = rect(0, 0, 1920, 1080, "#26345a") + stars(50, 260, 7) + "".join(at(260 + i * 470, 820, 1, rect(-190, -340, 380, 340, ("#8a7a6a", "#7a6a7a", "#6b7a7a", "#8a6a5a")[i], K) + path("M-220 -330 L0 -500 L220 -330z", "#59636b", K) + rect(-50, -180, 100, 180, "#59303a", K) + circ(30, -90, 8, BRASS) + rect(80, -260, 80, 80, "#26304a" if i == 2 else "#ffdf90", K)) for i in range(4)) + rect(0, 820, 1920, 260, "#3a4252", K)
    b += mv("drift:150,0", path("M-60 940 Q200 860 460 930 T900 880 Q1040 850 1120 780 M1120 780 q24 -10 36 -44", "none", 'stroke="#07080c" stroke-width="22" stroke-linecap="round"')) + mv("still", at(1340, 595, 1, circ(0, 26, 24, "#e0b89f", K)))[:0]
    return b + "".join(mv(f"rise:100,{3 + i * .5},{i * .4}", text(300 + i * 500, 420, "psst", 44, "#8f9ac0", IT)) for i in range(4) if i != 2) + mv("appear:.5,.1", tag(1090, 1000, "nobody in?", 48, RED))


@still((61, 61), "in", "")
def going_twice():
    b = nkit(.12, True) + mv("still", noreen(900, 1010, 1.5, GOLD, 1, old=True, smile=True) + ntable()) + mv("bob:9,1.2,0", at(1200, 880, 1, path("M-130 40 Q-150 -40 -60 -60 H60 Q120 -50 110 20 Q100 60 40 60 H-70z", "#ecd0c0", E9) + path("M-20 -60 V0 M30 -60 V0 M76 -50 V0", "none", 'stroke="#b58a7a" stroke-width="7"') + rect(-300, -40, 180, 110, "#7a5a8f", K)))
    return b + mv("appear:.35,.1", bub(1130, 560, "Going twice.", 60)) + "".join(mv(f"ripple:2.4,{i * .8}", ell(1290, 960, 90, 30, "none", 'stroke="#fdfbf3" stroke-width="7"')) for i in range(2))


@still((62, 62), "in", "")
def under_the_leeks():
    b = rect(0, 0, 1920, 1080, "#c9dfe6") + rect(0, 420, 1920, 180, "#8a9a6a") + rect(0, 560, 1920, 520, "#7a5438", 'filter="url(#rough)"') + mv("still", "".join(at(120 + i * 130, 590, 1, "".join(path(f"M0 0 Q{q} -90 {q * 1.6:.0f} -170", "none", 'stroke="#4f8a5a" stroke-width="17" stroke-linecap="round"') for q in (-34, 0, 34)) + rect(-12, -10, 24, 70, "#f4f4e6", K)) for i in range(7)) + "".join(jarh(150 + (i % 6) * 160, 840 + (i // 6) * 190, .75, i) for i in range(12)))
    b += mv("still", at(1500, 760, 1.1, rect(-150, -330, 300, 250, "#f0b82e", E9) + rect(-110, -300, 170, 130, "#7fb0c8", K) + rect(-200, -90, 400, 60, "#23282f", 'rx="30" stroke="#14181c" stroke-width="8"')) + path("M1360 520 L1180 380 L1080 620", "none", 'stroke="#14181c" stroke-width="44" stroke-linejoin="round"') + path("M1360 520 L1180 380 L1080 620", "none", 'stroke="#f0b82e" stroke-width="28" stroke-linejoin="round"') + path("M1030 610 H1130 L1110 720 H1000z", "#59636b", E9))
    return b + mv("still", who(1770, 1100, 1.0, "#d3a083", "#59402a", "short", "#e07a24", GOLD, -1, hat=("helmet", "#f0c02e")) + hand(1690, 760, .6, 24, "#d3a083", "#e07a24"))


# Chapter 10: One Hour of Quiet -----------------------------------------------------------
@still((63, 63), "in", "")
def she_listened_for_a_long_time():
    b = nkit(.2, True) + mv("still", noreen(760, 1090, 1.6, GOLD, 1, old=True, shut=True) + path("M668 600 Q690 780 760 820 M852 600 Q830 780 760 820 Q800 960 1000 950 Q1200 940 1300 800", "none", 'stroke="#14181c" stroke-width="19"') + circ(1310, 790, 40, "#c9d3da", E9)) + mv("still", hand(1260, 800, .9, 56, "#ecd0c0", "#7a5a8f"))
    b += mv("still", path("M1420 1080 Q1400 640 1560 560 H1920 V1080z", "#8a8f98", E9) + path("M1560 560 Q1500 800 1520 1080", "none", 'stroke="#6b7078" stroke-width="11"'))
    return b + "".join(mv(f"ripple:3.2,{i * 1.1}", circ(1310, 790, 70, "none", 'stroke="#ffe6b0" stroke-width="7" opacity=".7"')) for i in range(3))


@still((64, 64), "in", "dust")
def think_about_whos_asking():
    b = desk_h(.1) + mv("still", at(960, 760, 1.3, path("M-200 -110 L190 -130 L210 100 L-190 120z", "#e3cfa0", K) + path("M-196 -6 L200 -20", "none", 'stroke="#b59a64" stroke-width="7"') + path("M-200 -110 L-10 -40 L190 -130", "none", 'stroke="#b59a64" stroke-width="6"'))) + mv("still", listener(1290, 830, 1.1, -34, pencil=False))
    return b + mv("appear:.3,.1", bub(120, 130, "It would spoil the story.", 52)) + mv("sway:3,5,700,200", hair_(830, 160, 1.4))[:0]


@still((65, 65), "in", "")
def a_finger_to_their_lips():
    b = church(.03) + mv("still", "".join(at(q, w, s, bk(0, 0, 1, c, h)) for q, w, s, c, h in ((200, 900, .8, "#3a4252", "#d9d6cc"), (470, 900, .8, "#59405a", "#c9c4ba"), (1450, 900, .8, "#4a5a4f", "#e3e0d8"), (1720, 900, .8, "#3a3f4a", "#c9c4ba")))) + mv("still", at(960, 790, 1, path("M-190 0 L-150 -110 H150 L190 0z", "#a5703f", E9) + path("M-190 0 H190 V60 H-190z", "#8a5a34", K) + "".join(circ(q, -120, 24, c, K) for q, c in ((-60, "#fdfbf3"), (-10, "#e08ab0"), (40, "#fdfbf3")))))
    return b + mv("still", quiet(520, 1130, 1.15, 1, True, rim=GOLD, leaf=False, old=True) + quiet(1420, 1130, 1.15, 3, True, rim=GOLD, side=-1, leaf=False, old=True))


@still((66, 66), "in", "dust")
def there_will_be_a_bit_of_a_gap():
    b = desk_h(.45) + mv("still", at(960, 780, 1, path("M-150 -90 L140 -104 L156 80 L-146 96z", "#e3cfa0", K) + path("M-146 -4 L148 -14", "none", 'stroke="#b59a64" stroke-width="7"')))
    return b + mv("vanish:.55,.3", glow(960, 700, 520, 330, .6)) + mv("appear:.45,.2", bub(560, 220, "It was only a story.", 60)) + mv("sway:3,6,960,300", hair_(1560, 560, 1.7))
