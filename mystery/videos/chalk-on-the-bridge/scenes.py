# Chapter 1: Next Thursday ----------------------------------------------------------------
@still((1, 1), "in", "")
def the_date_was_next_thursday():
    b = under(.02) + mv("still", rect(560, 120, 800, 700, BG, K) + "".join(bolt(700 + (i % 2) * 520, 260 + (i // 2) * 420, .75) for i in range(4)) + mark(820, 440, "x", 1.3, "4 Sept.", "I.S."))
    return b + mv("still", ing(300, 1090, 1.15, GOLD, 1, work=True)) + mv("still", hand(1500, 640, 1.1, -30, "#efc8b0", "#c94a35"))


@still((2, 2), "in", "rain")
def i_would_keep_an_eye_on_yours():
    b = cafe(.02) + mv("still", ing(620, 880, 1.45, GOLD, 1)) + mv("still", ftable(820) + waffle(1000, 930, 1.1) + hand(330, 870, .9, 16, "#efc8b0", "#c94a35"))
    return b + mv("still", listener(1600, 850, .9, -14, pencil=False)) + mv("appear:.4,.1", bub(900, 130, "I'd keep an eye on yours.", 50))


@still((3, 3), "in", "")
def it_goes_tock():
    b = plate(.02, n=0) + mv("still", bolt(560, 620, 1.9) + bolt(1380, 620, 1.9, rust=True) + path("M1290 540 L1360 610 L1340 650 L1450 720", "none", 'stroke="#14181c" stroke-width="13"'))
    b += mv("sway:16,2,900,1000", ham(960, 1040, 1.6, -10)) + mv("still", tag(430, 300, "ting", 84)) + mv("appear:.45,.08", tag(1250, 300, "tock", 84, RED))
    return b + "".join(mv(f"ripple:3,{i}", circ(560, 620, 230, "none", 'stroke="#fdfdf6" stroke-width="8"')) for i in range(2))


@still((4, 4), "in", "")
def three_marks_on_the_tabletop():
    b = rect(0, 0, 1920, 1080, "#5a8a90", 'filter="url(#rough)"') + dim(.04) + mv("still", mark(330, 330, "o", 1.5, "", "") + mark(330, 600, "w", 1.4, "", "") + mark(330, 900, "x", 1.4, "", ""))
    b += mv("still", text(520, 360, "good", 84, "#fdfdf6", BD) + text(520, 640, "watch it", 84, "#fdfdf6", BD) + text(520, 930, "change it", 84, "#ffb0a0", BD)) + mv("still", folder(1420, 380, 1.2, 6)) + mv("still", chalk(1200, 860, 1.2, -40) + hand(1290, 830, 1.0, -34, "#efc8b0", "#c94a35"))
    return b


@still((5, 5), "in", "")
def ten_minutes_with_the_car_door_open():
    b = town(.08) + mv("still", at(1180, 960, 1.5, path("M-260 0 V-90 Q-240 -130 -150 -140 L-90 -220 H90 L160 -140 Q250 -130 260 -60 V0z", "#d0502f", K) + path("M-80 -206 H-6 V-140 H-120z M14 -206 H80 L130 -140 H14z", "#a9cfdc", K) + circ(-160, 0, 54, "#14181c") + circ(160, 0, 54, "#14181c") + path("M-120 -140 L-250 -180 V-20 L-120 0z", "#b5402a", K)))
    b += mv("still", who(480, 1090, 1.25, "#efc4aa", "#7a4a2c", "short", "#3f6f9a", "#ff8a6a", 1)) + mv("pulse:.5,4", eyes2(960, 250, 2.6))
    return b + mv("still", tag(1370, 200, "10 minutes", 62))


@still((6, 6), "in", "dust")
def she_had_agreed_with_the_owl():
    b = rect(0, 0, 1920, 1080, "#5a8a90", 'filter="url(#rough)"') + dim(.04)
    ow = path("M-90 120 Q-140 -120 -80 -170 L-60 -130 Q0 -160 60 -130 L80 -170 Q140 -120 90 120z", "#8a6a44", K) + circ(-42, -60, 40, "#ffe0a0", K) + circ(42, -60, 40, "#ffe0a0", K) + circ(-42, -60, 16, "#14181c") + circ(42, -60, 16, "#14181c") + path("M-14 -30 L0 6 L14 -30z", "#e0a02e", K)
    for i, (q, t, pic) in enumerate(((380, "a new bird", path("M-120 90 L40 -120 L120 -40 L60 100z", "#d9e6ea", K) + circ(70, -90, 34, "#8b8f98", K) + circ(82, -96, 9, RED)), (960, "a story", at(0, 100, .26, moth(0, 0, 1)) ), (1540, "an owl", ow))):
        b += mv("still", at(q, 480, 1, rect(-240, -330, 480, 660, "#fdfbf3", K) + rect(-200, -290, 400, 420, "#b9cfd6", K) + clip(rect(-200, -290, 400, 420, "#000"), at(0, -50, 1.1, pic)) + text(-len(t) * 18, 230, t, 60, INK, BD), (-4, 2, 4)[i]))
    return b + mv("wipe:.45,.6", circ(1540, 700, 190, "none", f'stroke="{RED}" stroke-width="13"')) + mv("still", hand(1730, 940, 1.0, -30, "#efc8b0", "#c94a35"))


# Chapter 2: Forty-Four People ----------------------------------------------------------------
@still((7, 7), "in", "")
def that_is_a_big_heron():
    b = rect(0, 0, 1920, 1080, "#e6b48a") + "".join(path(f"M{q - 90} 640 L{q} {200 + (i * 53) % 120} L{q + 90} 640z", "#3f6250", K) for i, q in enumerate(range(40, 1960, 150))) + at(1480, 660, 1, rect(-200, -230, 400, 230, "#fdfbf3", K) + path("M-220 -226 L0 -340 L220 -226z", "#3a424c", K) + rect(-60, -420, 120, 120, "#fdfbf3", K) + path("M-70 -416 L0 -560 L70 -416z", "#3a424c", K)) + rect(0, 640, 1920, 440, "#7a9a5a", K) + dim(.03)
    b += "".join(path(f"M{q} 760 V690 Q{q + 40} 640 {q + 80} 690 V760z", "#a5aeb0", K) for q in (180, 420, 1250, 1700)) + mv("still", rect(620, 860, 560, 260, "#33261c", K) + path("M1200 900 Q1330 760 1480 900z", "#6b4a30", K) + circ(780, 900, 50, "#efc8b0", K) + path("M728 896 Q730 836 780 836 Q832 836 832 896z", "#3a4a5a", K) + circ(1000, 910, 50, "#d9b8a2", K) + path("M948 906 Q950 846 1000 846 Q1052 846 1052 906z", "#8a3a2a", K))
    return b + mv("slide:340,-60,0,1", mothfly(760, 330, .9))


@still((8, 8), "in", "")
def the_two_lights_turned_round():
    b = rect(0, 0, 1920, 1080, "#26304f") + stars(60, 400, 3) + rect(1050, 180, 330, 560, "#3a4256", K) + rect(1120, -20, 90, 220, "#33394a", K) + rect(1380, 380, 560, 360, "#33394a", K) + rect(0, 730, 1920, 350, "#2a3040") + dim(.04)
    b += mv("pulse:.4,4", eyes2(1210, 330, 2.0)) + mv("still", path("M-20 1090 V120 Q300 60 960 60 Q1620 60 1940 120 V1090 H1840 V200 Q960 120 80 200 V860 H1840 V1090z", "#a5432a", K) + rect(0, 860, 1920, 230, "#33261c", K) + circ(480, 960, 170, "none", 'stroke="#14181c" stroke-width="34"') + rect(400, 940, 160, 40, "#14181c"))
    return b + mv("appear:.35,.1", tag(1430, 260, "ting", 72))


@still((9, 9), "in", "")
def it_knocked_on_the_wall_twice():
    b = rect(0, 0, 1920, 1080, "#26304f") + stars(40, 300, 8) + rect(980, 140, 960, 760, "#e6c26a", K) + "".join(line(f"M980 {200 + i * 76} H1920", "#c9a24a", 6) for i in range(9)) + rect(1130, -20, 200, 330, "#b5573a", K) + "".join(line(f"M1130 {40 + i * 50} H1330", "#e6d9bc", 5) for i in range(5)) + path("M1240 -20 L1210 80 L1260 160 L1230 310", "none", 'stroke="#14181c" stroke-width="9"') + rect(1500, 420, 240, 260, "#ffd76a", K) + rect(0, 890, 1920, 190, "#33483a", K) + dim(.04)
    b += mv("still", line("M0 330 Q480 390 980 300", "#fdfbf3", 7) + "".join(path(f"M{q} {350 + i * 6} h110 l-10 150 h-90z", c, K) for i, (q, c) in enumerate(((130, "#fdfbf3"), (300, "#d98a8a"), (730, "#a9cfdc"))))) + mv("still", moth(800, 1010, .85, 1.0, tool=False)) + mv("still", aas(330, 1090, 1.2, "#ff8a6a", 1))
    return b + mv("still", line("M940 560 Q1040 440 1110 330", "#23262e", 50) + line("M940 560 Q1040 440 1110 330", FUR, 36)) + "".join(mv(f"ripple:2,{i}", circ(1130, 300, 80, "none", 'stroke="#fdfdf6" stroke-width="8"')) for i in range(2))


@still((10, 10), "right", "")
def level_with_his_cab():
    b = fjord(.04, night=True, y=640) + rect(0, 700, 1920, 380, "#33384a", K) + "".join(mv(f"pass:-1920,0,3,{i * .5}", rect(300 + i * 400, 960, 200, 18, "#f4efdc")) for i in range(4))
    b += mv("bob:5,1.4,0", van(1240, 900, 1.9, "#d0502f", True)) + mv("bob:16,3,1", mothfly(560, 430, .85, tool="ham"))
    return b + mv("still", tag(120, 200, "50 mph, 6 miles", 58)) + mv("appear:.5,.1", at(930, 830, 1, mark(0, 0, "x", .6, "", "")))


@still((11, 11), "in", "")
def two_red_lights_below_the_railing():
    b = rect(0, 0, 1920, 1080, "#1c2440") + stars(60, 400, 5) + mv("bob:16,9,0", path("M-40 330 Q300 90 700 260 T1400 170 T2000 260 V360 Q1700 280 1400 330 T700 420 T-40 480z", "#5fd0a0", 'opacity=".45" filter="url(#b16)"')) + mv("bob:16,11,2", path("M200 200 Q700 40 1200 190 T2000 90 V170 Q1600 180 1200 290 T200 300z", "#a58af0", 'opacity=".4" filter="url(#b16)"'))
    b += mv("still", rect(-10, 640, 1940, 60, "#2a5444", K) + rect(-10, 520, 1940, 18, "#3a6b58", K) + "".join(rect(q, 520, 13, 124, "#3a6b58") for q in range(20, 1920, 90)) + at(560, 640, 1.2, rect(-160, -110, 320, 84, "#3f74b5", K) + path("M-100 -110 L-60 -190 H70 L110 -110z", "#a9cfdc", K) + circ(-40, -140, 24, "#efc8b0", K) + circ(36, -140, 24, "#d9b8a2", K) + circ(-90, -20, 34, "#14181c") + circ(90, -20, 34, "#14181c")))
    return b + mv("slide:1000,0,0,1", eyes2(460, 800, 2.0)) + mv("still", path("M0 980 H1920 V1080 H0z", "#1c3a52"))


@still((12, 12), "in", "")
def in_less_than_a_minute():
    b = fjord(.05, dusk=True) + mv("still", bridge(600, c="#8a8f98", fallen=True)) + mv("still", "".join(at(q, r, .8, rect(-50, -30, 100, 26, c, K) + path("M-30 -30 L-18 -56 H20 L34 -30z", "#33475a", K), a) for q, r, c, a in ((700, 900, "#d0502f", 24), (880, 950, "#fdfbf3", -14), (1120, 920, "#3f74b5", 30), (1250, 960, "#e6c26a", 8))))
    b += "".join(mv(f"ripple:5,{i * 1.6}", ell(960, 930, 420, 60, "none", 'stroke="#fdfbf3" stroke-width="8"')) for i in range(3))
    return b + mv("still", tag(120, 200, "13 Jan., 4 p.m.", 60) + tag(1450, 200, "11 cars", 60, RED))


@still((13, 13), "right", "")
def half_of_them_said_it_did_it():
    b = church(.04) + mv("still", at(0, 0, 1, "".join(who(150 + i * 170, 1000, .85, f, h, st, c, GOLD, 1) for i, (f, h, st, c) in enumerate((("#efc8b0", "#7a4a2c", "bob", "#3f6f9a"), ("#d9b8a2", "#d9d6cc", "short", "#5a6b4a"), ("#efcdb8", "#c98a3f", "part", "#7a3f4a"), ("#e3b498", "#33241c", "curly", "#4a5a70")))) + "".join(who(1260 + i * 170, 1000, .85, f, h, st, c, GOLD, -1) for i, (f, h, st, c) in enumerate((("#efc4aa", "#59595c", "short", "#6b4a30"), ("#e6bba0", "#a5432a", "long", "#3f6250"), ("#efcdb8", "#e0a84a", "part", "#59303a"), ("#d9a584", "#23180f", "bob", "#8a6a3a"))))))
    return b + mv("still", tag(130, 330, "it warned us", 62)) + mv("still", tag(1400, 330, "it did it", 62, RED)) + mv("still", rect(900, 560, 120, 540, "#8a5f3a", K))


# Chapter 3: My Sort of Cross --------------------------------------------------------------------
@still((14, 14), "in", "")
def eight_hundred_and_thirty_two_bolts():
    b = fjord(.0) + mv("still", bridge(660, cars=6)) + mv("still", knut(1640, 1090, 1.15, GOLD, -1) + ing(300, 1090, 1.15, GOLD, 1))
    b += mv("still", at(960, 960, 1, circ(0, 0, 60, "none", 'stroke="#59636b" stroke-width="15"') + "".join(at(0, 0, 1, line("M0 60 V190 M0 170 H34 M0 130 H26", "#d9b04a", 21), a) for a in (-28, 4, 34))))
    return b + mv("still", tag(690, 170, "104 x 8 = 832", 66))


@still((15, 15), "in", "")
def it_was_my_sort_of_cross():
    b = under(.0) + mv("still", rect(700, 60, 860, 620, BG, K) + "".join(bolt(860 + (i % 2) * 540, 190 + (i // 2) * 360, .7) for i in range(4)) + mark(1000, 350, "x", 1.4, "4 Sept.", "I.S.")) + mv("sway:1.4,5,300,-200", line("M330 -10 V640", "#e6c26a", 13) + ing(330, 1130, 1.25, GOLD, 1, work=True)) + mv("sway:1.4,6,1720,-200", line("M1720 -10 V640", "#e6c26a", 13) + odd(1720, 1150, 1.05, GOLD, -1, work=True))
    return b


@still((16, 16), "in", "")
def like_a_bottle_top():
    b = plate(.03, n=0) + mv("still", circ(560, 560, 210, "#aab6bd", K) + circ(560, 560, 96, "#33383f", K) + circ(560, 560, 60, "#dfe6ea", K) + "".join(line(f"M{520 + i * 24} 520 l10 76", "#fff", 7) for i in range(4)))
    b += mv("slide:150,-40,.15,.55", bolt(1000, 560, 1.7)) + mv("still", hand(1330, 700, 1.4, -44, "#c9a05a", "#c94a35"))
    return b + mv("still", tag(130, 200, "Thursday", 72)) + mv("appear:.6,.1", tag(610, 960, "fresh that morning", 52, RED))


@still((17, 17), "right", "")
def not_one_date_had_happened_yet():
    b = plate(.02, n=8) + mv("still", mark(210, 540, "o", .7, "9 Sept.", "I.S.") + mark(630, 540, "x", .7, "11 Sept.", "I.S.") + mark(1050, 540, "w", .7, "2 Oct.", "I.S.") + mark(1450, 540, "o", .7, "8 Oct.", "I.S.") + mark(210, 910, "x", .6, "17 Sept.", "I.S.") + mark(630, 910, "o", .6, "1 Nov.", "I.S."))
    b += mv("still", odd(1650, 1140, 1.15, GOLD, -1, work=True))
    return b + mv("appear:.45,.1", bub(760, 60, "Ingrid, how early do you get up?", 46))


@still((18, 18), "in", "")
def the_only_photograph_in_the_folder():
    b = rect(0, 0, 1920, 1080, "#5a8a90", 'filter="url(#rough)"') + dim(.04) + mv("still", folder(480, 540, 1.6, -6))
    pic = rect(-330, -340, 660, 560, "#c9b48a") + path("M-190 -80 H190 L140 200 H-140z", "#9aa7ad", K) + ell(0, -80, 190, 50, "#59636b", K) + "".join(bolt(-120 + i * 80, -110 - (i % 2) * 40, .5) for i in range(4))
    b += mv("still", at(1290, 530, 1.05, rect(-380, -400, 760, 860, "#fdfbf3", K) + clip(rect(-330, -340, 660, 560, "#000"), pic) + rect(-330, -340, 660, 560, "none", K) + text(-290, 340, "6 bolts, cut. perfect.", 44, INK, IT), 4))
    return b + mv("still", hand(1000, 960, .9, 34, "#efc8b0", "#c94a35"))


# Chapter 4: The Likeness ----------------------------------------------------------------------------
@still((19, 19), "in", "")
def now_it_has_come_to_us():
    b = rect(0, 0, 1920, 1080, "#f0c9a0") + "".join(rect(60, 230 + k * 190, 860, 22, "#a5693f", K) + "".join(ell(140 + i * 140, 200 + k * 190, 60, 34, "#d9954a", K) + line(f"M{110 + i * 140} {190 + k * 190} q30 -16 60 0", "#8a5a2a", 6) for i in range(6)) for k in range(2)) + rect(1080, 110, 760, 500, "#b9dbe6", K) + clip(rect(1080, 110, 760, 500, "#000"), at(1080, 110, .4, fjord(0) + bridge(700))) + rect(1080, 110, 760, 500, "none", 'stroke="#fdfbf3" stroke-width="22"') + dim(.03)
    b += mv("still", who(500, 900, 1.35, "#efcdb8", "#a5693f", "bun", "#fdfbf3", GOLD, 1, over=rect(-110, -110, 220, 120, "#d98a8a", K)) + rect(0, 860, 1920, 230, "#c98a5a", K) + ing(1420, 1090, 1.25, GOLD, -1))
    return b + mv("still", at(900, 850, 1, path("M-100 0 L-80 -130 H80 L100 0z", "#e6d2a5", K))) + mv("appear:.3,.1", bub(180, 60, "and then down she goes", 48))


@still((20, 20), "in", "")
def the_one_face_everybody_agreed_on():
    b = rect(0, 0, 1920, 1080, "#5a8a90", 'filter="url(#rough)"') + dim(.03)
    sk = rect(-330, -440, 660, 880, "#fdfbf3", K) + clip(rect(-330, -440, 660, 880, "#000"), g(at(0, 560, 1.15, moth(0, 0, 1, .4, tool=False, chalky=False, half=True)), 'opacity=".5"') + "".join(circ(q * 90, -188, 58, EYE, K) + circ(q * 90, -188, 20, "#ffd0a0") for q in (-1, 1)))
    return b + mv("still", at(820, 540, 1, sk, -3)) + mv("still", turid(1560, 1090, 1.35, GOLD, -1)) + mv("still", hand(330, 760, 1.1, 40, "#efc8b0", "#c94a35")) + mv("pulse:.4,4", glow(820, 360, 330, 190, .7, "red"))


@still((21, 21), "in", "")
def what_it_would_want_with_chalk():
    b = rect(0, 0, 1920, 1080, "#4a4a68") + rect(560, 80, 1060, 640, "#e6f0f2", K) + dim(.05)
    cr = path("M0 0 Q-160 -30 -200 90 Q-60 130 80 60 Q60 10 0 0z", "#a9b3bb", K) + path("M40 20 Q110 -120 60 -230", "none", 'stroke="#14181c" stroke-width="40"') + path("M40 20 Q110 -120 60 -230", "none", 'stroke="#a9b3bb" stroke-width="26"') + circ(56, -250, 36, "#a9b3bb", K) + path("M30 -272 Q56 -300 84 -270z", RED, K) + path("M86 -256 L170 -236 L86 -234z", "#59636b", K) + circ(66, -254, 7, "#14181c") + line("M-60 110 L-70 290 M10 100 L20 290", "#33383f", 13)
    b += mv("still", at(1060, 430, .95, cr) + text(740, 640, "5 ft", 66, INK, BD)) + mv("still", who(330, 1000, 1.25, "#e6c0a4", "#8b8b86", "part", "#6b5a3a", GOLD, 1, glasses="#23282f", old=True) + rect(130, 900, 440, 190, "#8a5f3a", K)) + mv("still", bk(900, 1090, .85, "#5a6b4a", "#7a4a2c") + bk(1160, 1090, .85, "#7a3f4a", "#e0a84a") + bk(1420, 1090, .85, "#3f6f9a", "#33241c") + bk(1690, 1090, 1.0, "#c94a35", "#c98a3f"))
    return b + mv("appear:.45,.1", bub(1150, 500, "And the chalk?", 50))


@still((22, 22), "in", "")
def it_was_not_a_spoon():
    b = rect(0, 0, 1920, 1080, "#f4e2b0") + rect(0, 900, 1920, 180, "#c98a5a", K) + dim(.02)
    crayon = lambda col, w=13: f'fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'
    small = lambda q, r, body, a: at(q, r, 1, rect(-170, -130, 340, 260, "#fff", K) + body, a)
    b += mv("still", small(280, 230, f'<path d="M-60 60 V-10 L0 -60 L60 -10 V60z" {crayon("#3f74b5")}/><path d="M-110 -70 q50 -40 100 0 q50 -40 100 0" {crayon("#d0402f", 17)}/>', -4) + small(280, 560, f'<path d="M-100 60 H100 V20 H60 L40 -20 H-40 L-60 20 H-100z" {crayon("#4f8a5a")}/><path d="M-60 -90 q60 50 120 0" {crayon("#d0402f", 17)}/>', 5) + small(1690, 240, f'<circle cx="-40" cy="-10" r="34" {crayon("#d0402f", 17)}/><circle cx="50" cy="-10" r="34" {crayon("#d0402f", 17)}/>', 3))
    big = rect(-520, -380, 1040, 780, "#fff", K) + f'<path d="M-460 120 H460" {crayon("#4f9a78", 26)}/><path d="M-460 -260 Q0 260 460 -260" {crayon("#4f9a78", 13)}/><path d="M-60 100 Q-110 -120 0 -140 Q110 -120 60 100z" {crayon("#8b8f98", 21)}/><path d="M-30 120 V250 M30 120 V250" {crayon("#8b8f98", 21)}/><circle cx="-34" cy="-70" r="20" fill="#d0402f"/><circle cx="34" cy="-70" r="20" fill="#d0402f"/><path d="M80 0 L170 -60 M130 -110 L210 -20" {crayon("#6b4a30", 21)}/><path d="M-440 300 q60 -40 120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0" {crayon("#3f74b5", 17)}/>'
    return b + mv("still", at(980, 480, 1, big, -2)) + mv("wipe:.5,.65", circ(1150, 420, 130, "none", f'stroke="{RED}" stroke-width="11"')) + mv("still", listener(1680, 880, .95, -24, pencil=False))


@still((23, 23), "in", "")
def it_had_been_swept():
    b = fjord(.03, dusk=True) + mv("still", rect(160, 560, 1600, 540, BG, K) + rect(100, 520, 1720, 70, BG2, K) + path("M-20 300 Q200 480 330 540 M1940 300 Q1720 480 1590 540", "none", 'stroke="#14181c" stroke-width="46"') + path("M-20 300 Q200 480 330 540 M1940 300 Q1720 480 1590 540", "none", 'stroke="#59aa86" stroke-width="30"'))
    b += mv("still", "".join(at(560 + i * 90, 520, 1, rect(-24, -90, 48, 90, c, K) + rect(-18, -112, 36, 24, "#c3cad0", K)) for i, c in enumerate(("#d0402f", "#3f74b5", "#e6c26a", "#4f8a5a", "#fdfbf3", "#c97a9a", "#33383f", "#e0782e"))))
    return b + mv("still", ing(1500, 1090, 1.2, GOLD, -1, work=True)) + mv("still", at(420, 960, 1, rect(-210, -60, 420, 130, "#3f5f94", 'rx="60" stroke="#14181c" stroke-width="8"') + rect(-200, -50, 110, 110, "#fdfbf3", 'rx="50" stroke="#14181c" stroke-width="8"')))


@still((24, 24), "in", "")
def two_red_lights_on_the_cable():
    b = fjord(.05, night=True) + circ(1560, 170, 60, "#fff1c4") + mv("still", bridge(700, night=True)) + mv("slide:90,18,.3,.45;", eyes2(820, 632, 1.0))
    return b + mv("still", tag(130, 180, "1 a.m.", 66))


@still((25, 25), "in", "")
def the_way_they_teach_you():
    b = rect(0, 0, 1920, 1080, "#1f2a44") + stars(70, 1000, 4) + dim(.02) + mv("still", path("M-20 330 Q900 760 1940 700", "none", 'stroke="#14181c" stroke-width="76"') + path("M-20 330 Q900 760 1940 700", "none", 'stroke="#33614f" stroke-width="58"') + "".join(rect(q - 40, r - 50, 80, 110, "#2a5444", K) + rect(q - 13, r + 50, 26, 600, "#2a5444", K) for q, r in ((330, 480), (900, 655), (1470, 706))))
    b += mv("bob:4,3,0", moth(1130, 690, .62, 1.0)) + mv("still", mark(960, 850, "o", .8, "", "") + mark(390, 690, "o", .8, "", "")) + "".join(mv(f"ripple:3,{i * 1.4}", circ(900, 660, 130, "none", 'stroke="#fdfdf6" stroke-width="7"')) for i in range(2))
    return b + mv("still", tag(1240, 120, "better than Odd", 58))


# Chapter 5: The Third of October ------------------------------------------------------------------------
@still((26, 26), "in", "dust")
def on_what_grounds():
    b = wall("#c9b48a", .02) + rect(1300, 110, 460, 330, "#e6f0e0", K) + path("M1340 400 Q1400 200 1500 260 Q1620 130 1720 200 V410z", "#a9cfa0", K) + mv("still", halv(1200, 900, 1.35, GOLD, -1) + ing(420, 1090, 1.35, GOLD, 1)) + mv("still", rect(620, 850, 1300, 240, "#8a5f3a", K) + "".join(at(860 + i * 190, 930, 1, rect(-80, -60, 160, 120, "#fdfbf3", K) + rect(-66, -48, 132, 96, BG, K) + mark(0, 0, "x", .4, "", ""), (-6, 5, -3)[i]) for i in range(3)) + at(1700, 880, 1, rect(-40, -110, 80, 120, "#fdfbf3", K) + text(-34, -40, "ANTACID", 17, INK, BD)))
    return b + mv("appear:.3,.1", bub(130, 120, "The third of October.", 48)) + mv("appear:.6,.08", tag(1000, 220, "chalk?", 64, RED))


@still((27, 27), "in", "")
def a_man_with_a_wedding_cake():
    b = fjord(.0, y=560) + mv("still", rect(0, 640, 1920, 440, "#8b9096", K) + rect(0, 600, 1920, 40, BG, K)) + mv("still", at(420, 900, 1.6, van(0, 0, 1, "#e0782e", False)) + text(170, 700, "SALT", 110, "#fdfbf3", BD))
    b += "".join(mv("still", at(1000 + (i % 4) * 260, 760 + (i // 4) * 140, 1.0, rect(-100, -60, 200, 52, c, K) + path("M-60 -60 L-36 -112 H40 L68 -60z", "#a9cfdc", K) + circ(-56, -8, 22, "#14181c") + circ(56, -8, 22, "#14181c"))) for i, c in enumerate(("#d0502f", "#3f74b5", "#e6c26a", "#fdfbf3", "#4f8a5a", "#c97a9a", "#7a5ab0", "#e0782e")))
    b += mv("still", who(1500, 1090, 1.0, "#efc4aa", "#33241c", "part", "#23282f", GOLD, -1) + at(1290, 1080, 1, rect(-120, -110, 240, 110, "#fff", K) + rect(-84, -200, 168, 94, "#fff", K) + rect(-50, -276, 100, 80, "#fff", K) + "".join(circ(-100 + i * 50, -110, 13, "#f0a0b0") for i in range(5)) + circ(-14, -296, 13, "#23282f") + circ(14, -296, 13, "#fdfbf3", K)))
    return b + mv("still", tag(1180, 180, "200 cars", 64))


@still((28, 28), "in", "rain")
def the_third_leg_went_tock():
    b = cafe(.04) + mv("still", at(960, 760, 1, rect(-620, -40, 1240, 56, "#8fb0b5", K) + "".join(rect(q - 22, 16, 44, 330, "#59636b", K) for q in (-540, 540, 200, -200)) + at(-420, -40, 1, path("M-60 -90 H60 L50 0 H-50z", "#fdfbf3", K) + rect(-40, -110, 80, 24, "#fff", K)) + waffle(60, -60, .8)))
    b += mv("still", listener(1390, 900, 1.0, -80, pencil=False)) + "".join(mv(f"ripple:3,{i * 1.4}", circ(1160, 930, 100, "none", f'stroke="{RED}" stroke-width="8"')) for i in range(2))
    return b + mv("appear:.45,.08", tag(1370, 560, "tock", 80, RED))


@still((29, 29), "in", "")
def i_had_written_it_backward():
    b = rect(0, 0, 1920, 1080, "#5a8a90", 'filter="url(#rough)"') + dim(.03) + mv("still", ibook(430, 140, 1, (("16 September", "#14181c"), "", "hanger  41  14", "bolts 2 and 6", "change", "", "      I.S."), -2))
    b += mv("still", at(430, 140, 1, line("M282 288 L378 258", RED, 13), -2))
    return b + mv("still", hand(1540, 820, 1.1, -34, "#efc8b0", "#c94a35"))


@still((30, 30), "in", "")
def it_was_copying_you():
    b = rect(0, 0, 1920, 1080, "#5a8a90", 'filter="url(#rough)"') + dim(.03) + mv("still", ibook(120, 220, .78, (("16 September", "#14181c"), "", "hanger  41  14", "bolts 2 and 6", "change"), -3) + at(120, 220, .78, line("M282 288 L378 258", RED, 13), -3))
    b += mv("still", at(1390, 560, 1, rect(-410, -360, 820, 740, "#fdfbf3", K) + rect(-370, -320, 740, 560, BG, K) + text(-250, 20, "41", 180, "#fdfdf6", BD) + line("M-270 0 L-20 -70", "#fdfdf6", 17) + text(30, 40, "14", 110, "#fdfdf6", BD) + mark(230, -180, "x", .8, "", "") + text(-340, 330, "photo: 28 August", 56, INK, BD), 3))
    return b + mv("appear:.45,.1", tag(700, 150, "3 weeks before", 62, RED))


@still((31, 31), "in", "")
def it_had_gone_back_to_look():
    b = plate(.06, night=False, n=0) + mv("still", rect(330, 60, 1260, 960, "#59636b", K) + ibook(460, 130, 1, (("Monday", "#14181c"), "", "you missed one on 62"), 0, thumb=True))
    return b + mv("wipe:.45,.6", mark(1330, 330, "o", .8, "", "", "#7a7a70")) + mv("still", hand(1690, 700, 1.0, -40, "#efc8b0", "#c94a35"))


# Chapter 6: The Thirteenth --------------------------------------------------------------------------------
def kitch(d=.03):
    return wall("#b9cfd6", 0) + rect(0, 560, 1920, 520, "#8a9fa8") + rect(300, 120, 420, 330, "#26304f", K) + rect(300, 120, 420, 330, "none", 'stroke="#fdfbf3" stroke-width="22"') + rect(1360, 200, 440, 400, "#fdfbf3", K) + line("M1580 200 V600", "#8b9199", 7) + circ(1550, 400, 11, "#59636b") + circ(1610, 400, 11, "#59636b") + dim(d)


@still((32, 32), "in", "")
def that_will_be_great_uncle():
    b = kitch() + mv("still", odd(1160, 900, 1.4, GOLD, -1)) + mv("still", ing(560, 900, 1.35, GOLD, 1) + circ(1130, 560, 13, "#fff", 'stroke="#c9ccc4" stroke-width="3"') + circ(1156, 572, 9, "#fff", 'stroke="#c9ccc4" stroke-width="3"')) + mv("still", rect(0, 860, 1920, 230, "#c98a5a", K) + at(1500, 900, 1.1, rect(-140, -110, 280, 110, "#fff", K) + path("M-94 -110 V-200 H40 V-110z", "#fff", K) + path("M40 -200 L90 -110 H40z", "#e6c98a", K) + "".join(circ(-120 + i * 50, -110, 13, "#f0a0b0") for i in range(5))) + "".join(at(500 + i * 200, 950, 1, rect(-80, -50, 160, 110, "#fdfbf3", K) + rect(-66, -38, 132, 86, BG) + mark(0, 4, ("x", "o")[i % 2], .4, "", ""), i * 6 - 6) for i in range(3)))
    return b + mv("appear:.35,.1", bub(900, 40, "That'll be Great-Uncle.", 52))


@still((33, 33), "in", "")
def let_the_bridge_have_it():
    b = rect(0, 0, 1920, 1080, "#6b4a34", 'filter="url(#wood)"') + "".join(line(f"M0 {110 + i * 130} H1920", "#4a3020", 9) for i in range(7)) + rect(240, 130, 260, 230, "#1f2a44", K) + rect(1420, 400, 300, 460, "#23282f", K) + rect(1480, 540, 180, 130, "#ff9a3c", K) + rect(1530, -10, 70, 420, "#33383f", K) + rect(0, 860, 1920, 230, "#4a3324", K) + dim(.05)
    b += mv("pulse:.3,3", glow(1570, 620, 560, 380, 1)) + mv("still", who(800, 1090, 1.5, "#e3c0a8", "#c9a06a", "long", "#e9e6de", GOLD, 1, shut=True)) + mv("still", at(1180, 1000, 1.1, rect(-150, -90, 300, 130, "#a5693f", K) + circ(0, -20, 13, BRASS, K) + path("M-120 -90 Q-60 -150 0 -130 Q90 -150 120 -90z", "#fdfbf3", K) + circ(-60, -120, 36, "#f0c0b0", K) + ell(-60, -106, 13, 13, "#5b1f1c")))
    b += mv("still", "".join(circ(120 + i * 84, 700 + (i % 3) * 14, 30, "#efc8b0", K) + path(f"M{88 + i * 84} {700 + (i % 3) * 14} q0 -40 32 -40 q34 0 32 40z", ("#c98a3f", "#7a4a2c", "#e0a84a")[i % 3], K) for i in range(5)) + rect(60, 730, 460, 160, "#5a6b9a", K))
    return b + mv("still", snow(1, 1)) + mv("still", tag(1130, 250, "January 1908", 60))


@still((34, 34), "in", "")
def no_room_at_the_table():
    b = rect(0, 0, 1920, 1080, "#59402e", 'filter="url(#wood)"') + "".join(line(f"M0 {110 + i * 130} H1920", "#3a2818", 9) for i in range(7)) + rect(0, 860, 1920, 230, "#3a2818", K) + dim(.1)
    b += mv("grow:.75", at(1300, 960, .62, moth(0, 0, 1, 1.0, tool=False, chalky=False, half=True)) + rect(1110, 890, 380, 150, "#a5693f", K) + circ(1300, 966, 15, BRASS, K))
    b += mv("still", rect(60, 720, 860, 330, "#8a5f3a", K) + "".join(circ(140 + i * 100, 690 + (i % 2) * 16, 50, "#efc8b0", K) + path(f"M{88 + i * 100} {690 + (i % 2) * 16} q0 -60 52 -60 q54 0 52 60z", ("#c98a3f", "#e0a84a", "#7a4a2c")[i % 3], K) + circ(126 + i * 100, 696 + (i % 2) * 16, 6, "#14181c") + circ(158 + i * 100, 696 + (i % 2) * 16, 6, "#14181c") for i in range(8)) + path("M50 750 Q480 700 930 750 V960 H50z", "#5a6b9a", K))
    return b


@still((35, 35), "in", "")
def every_night_until_she_died():
    b = fjord(.02, dusk=True, y=700) + mv("still", who(420, 860, 1.15, "#e3c0a8", "#a59f94", "long", "#59434a", GOLD, 1, hat=("scarf", "#7a3f4a"))) + mv("still", path("M0 760 H1920 V1090 H0z", "#8b8f94", K) + "".join(rect(-40 + (j % 2) * -110 + i * 220, 760 + j * 110, 220, 110, ("#a5a9ad", "#8f949a", "#b5b8ba")[(i + j) % 3], K) for j in range(3) for i in range(10)))
    b += mv("still", mark(640, 940, "x", .9, "3 May", "K.H.") + mark(1240, 830, "o", .6, "", "")) + mv("still", at(1050, 750, 1.1, path("M-90 -60 H90 Q80 0 0 0 Q-80 0 -90 -60z", "#d9794a", K) + ell(0, -60, 90, 20, "#f4efdc", K))) + steam(1050, 660, 70, 200)
    return b + mv("appear:.45,.1", at(1500, 750, 1.2, rect(-24, -90, 48, 90, "#d0402f", K) + rect(-18, -112, 36, 24, "#c3cad0", K)))


@still((36, 36), "right", "")
def they_stopped_at_every_hanger():
    b = rect(0, 0, 1920, 1080, "#dfe9ee") + path("M560 0 H1360 L1920 1080 H0z", "#f7fafb", K) + "".join(line(f"M{560 - i * 130} {i * 250} V{-10} M{1360 + i * 130} {i * 250} V-10", "#2f6b52", 21 + i * 8) for i in range(1, 5)) + path("M500 0 L-60 1080 M1420 0 L1980 1080", "none", f'stroke="{BG}" stroke-width="50"') + dim(.03)
    for i in range(7):
        k = .4 + i * .13
        q, r = 960 + (-1) ** i * 90 * k, 90 + i * 150
        b += mv(f"appear:{i * .08:.2f},.04", at(q, r, k, path("M-20 100 Q-40 -20 0 -60 Q40 -20 20 100z", "#a9bcc9") + "".join(line(f"M0 -40 l{(j - 1) * 50} -80", "#a9bcc9", 26) for j in range(3))))
    return b + mv("still", tag(110, 200, "20 Oct.", 64)) + mv("still", snow(26, 4))


@still((37, 37), "in", "")
def they_shot_a_satellite_dish():
    b = town(.05, snow_=True) + mv("still", at(1130, 250, 1.3, dish(0, 0, 1)) + "".join(circ(1080 + (i * 37) % 120, 190 + (i * 53) % 110, 10, "#14181c") for i in range(7)))
    for i, q in enumerate((260, 620, 1560)):
        b += mv("still", who(q, 1090, 1.05, ("#efc4aa", "#d9b8a2", "#e6bba0")[i], "#59422e", "short", ("#5a6b4a", "#7a3f2a", "#3a4a5a")[i], ICE, 1, beard="full" if i == 1 else None, hat=("beanie", "#d0502f")) + at(q + 150, 960, 1, line("M0 120 L60 -330", "#14181c", 26) + line("M0 120 L14 20", "#7a4f2a", 40)))
    return b + mv("blink:3", glow(1700, 610, 130, 90, 1)) + mv("still", at(1010, 1000, 1, rect(-150, -190, 300, 250, "#fdfbf3", K) + text(-120, -110, "REWARD", 62, RED, BD) + text(-120, -20, "40,000 kr", 44, INK, BD)))


@still((38, 38), "in", "")
def it_bit_the_bank_manager():
    b = town(.02, night=False, snow_=True) + mv("still", at(960, 1000, 1.2, rect(-330, -430, 660, 430, "#c98a4f", K) + rect(-280, -380, 560, 330, "#59402c", K)))
    go = path("M-160 0 Q-190 -130 0 -140 Q110 -140 130 -60 Q130 10 0 20z", FUR, K) + path("M80 -90 Q160 -200 120 -290", "none", 'stroke="#14181c" stroke-width="56"') + path("M80 -90 Q160 -200 120 -290", "none", f'stroke="{FUR}" stroke-width="42"') + circ(120, -310, 44, FUR, K) + path("M160 -320 L240 -300 L160 -280z", "#e0902e", K) + circ(106, -330, 26, RED, K) + circ(148, -336, 26, RED, K) + path("M-60 -120 L-190 -250 L-150 -150 L-240 -180 L-120 -60z", "#23282f", K) + line("M-40 20 V60 M30 20 V60", "#e0902e", 15)
    b += mv("jitter:9", at(930, 900, 1.1, go)) + mv("still", "".join(rect(620 + i * 130, 540, 21, 410, "#c98a4f", K) for i in range(6))) + mv("still", who(1590, 1090, 1.2, "#efc4aa", "#59595c", "bald", "#33383f", GOLD, -1, glasses="#23282f") + ing(280, 1090, 1.2, GOLD, 1))
    return b + mv("still", tag(780, 380, "20 kroner", 60))


@still((39, 39), "in", "")
def nine_pins():
    b = rect(0, 0, 1920, 1080, "#59636b", 'filter="url(#rough)"') + rect(150, 90, 1100, 660, "#a9cfdc", K) + dim(.06)
    b += "".join(path(d, "#e6dcc0", K) for d in ("M210 180 Q330 130 440 200 L400 330 L330 400 L290 330z", "M380 440 Q470 430 450 560 L400 690 L360 560z", "M640 190 Q740 130 820 220 L760 300 L650 290z", "M680 350 Q800 330 790 470 L720 620 L670 480z", "M850 180 Q1060 120 1190 230 L1110 370 L940 390 L860 290z", "M1050 540 Q1160 520 1180 600 L1080 650z"))
    b += mv("still", "".join(line(f"M{q} {r} v-40", "#14181c", 7) + circ(q, r - 46, 17, RED, K) for q, r in ((300, 270), (390, 230), (420, 540), (700, 200), (720, 470), (930, 260), (1090, 280), (1120, 600))) + line("M744 176 v-40", "#14181c", 7)) + mv("pulse:.8,2", circ(744, 130, 24, "#ffd76a", K))
    return b + mv("still", dahl(1560, 1090, 1.5, ICE, -1)) + mv("still", rect(300, 890, 760, 200, "#33383f", K) + rect(480, 850, 180, 50, "#fdfbf3", K) + rect(740, 850, 180, 50, "#fdfbf3", K))


@still((40, 40), "in", "")
def she_heard_the_bone_go():
    b = rect(0, 0, 1920, 1080, "#1f2a44") + stars(40, 300, 2) + rect(0, 760, 1920, 330, "#33384a", K) + "".join(rect(q, 520, 17, 250, "#2a5444") for q in range(30, 1920, 110)) + rect(0, 500, 1920, 30, "#2a5444", K) + dim(.03)
    b += mv("still", moth(860, 1040, .9, .75, tool=False, wing=True)) + mv("still", "".join(line(f"M{420 + i * 100} 250 Q{480 + i * 80} 600 {400 + i * 110} 1040", "#d9d2b8", 7) for i in range(10)) + "".join(line(f"M400 {300 + i * 90} Q860 {240 + i * 90} 1390 {310 + i * 90}", "#d9d2b8", 7) for i in range(9)))
    return b + mv("still", at(1660, 1000, 1.3, van(0, 0, 1, "#fdfbf3", True, flip=True))) + mv("appear:.5,.08", tag(1230, 260, "tock", 80, RED))


# Chapter 7: The Boat Shed ----------------------------------------------------------------------------------
@still((41, 41), "in", "dust")
def i_have_ruined_every_coat():
    b = shed(.1) + mv("still", moth(1050, 960, .95, .2, tool=False, wing=True)) + mv("still", path("M640 960 Q1050 860 1460 960 L1380 1060 H720z", "#3f74b5", K) + line("M650 990 H1450", "#fdfbf3", 9) + "".join(ell(760 - i * 44, 1040 + (i % 2) * 6, 26, 13, "none", 'stroke="#8b979d" stroke-width="9"') for i in range(7)))
    return b + mv("still", ing(330, 1090, 1.25, GOLD, 1))


@still((42, 42), "in", "")
def that_is_a_work_light():
    b = rect(0, 0, 1920, 1080, "#c9594a", 'filter="url(#wood)"') + rect(0, 860, 1920, 220, "#8a3a2f", K) + mv("still", at(1370, 470, 1, circ(0, 0, 330, "#ff8a72", 'opacity=".55" filter="url(#b16)"') + path("M-190 -280 L-120 -120 L-160 -30 L-40 90 L-70 180 L20 300", "none", 'stroke="#05060a" stroke-width="21"')))
    b += mv("still", moth(420, 1060, 1.0, 1.0, tool=False, wing=False)) + mv("still", who(960, 1090, 1.1, "#ffc0a8", "#f0a070", "bob", "#ffd9cc", "#ff8a72", 1))
    return b + mv("still", tag(1130, 960, "cracks go black", 60)) + mv("pulse:.25,4", glow(420, 410, 900, 500, .8, "red"))


@still((43, 43), "in", "")
def it_knocked_twice_on_the_breastbone():
    b = shed(.12) + mv("still", moth(500, 1100, 1.05, .9, tool=False)) + mv("still", ing(1390, 1130, 1.6, "#ff8a6a", -1))
    b += mv("slide:26,0,.2,.26", line("M690 760 Q960 700 1290 900", "#23262e", 60) + line("M690 760 Q960 700 1290 900", FUR, 44) + line("M1290 900 L1340 910", "#23262e", 34)) + "".join(mv(f"ripple:2.4,{i}", circ(1380, 910, 110, "none", 'stroke="#fdfdf6" stroke-width="8"')) for i in range(2))
    return b + mv("appear:.6,.1", mark(1530, 940, "x", .9, "", ""))


@still((44, 44), "in", "")
def nineteen_days():
    b = plate(.06, n=8) + mv("still", tag(170, 200, "26 Oct.", 60) + tag(1340, 200, "14 Nov.", 60)) + "".join(mv(f"appear:{.1 + i * .1:.2f},.05", path(f"M{330 + (j % 4) * 420 - 60} {300 + (j // 4) * 470 - 70} l70 60 l-30 40 l80 60", "none", 'stroke="#14181c" stroke-width="15"')) for i, j in enumerate((1, 6, 3, 4, 0, 7)))
    return b + mv("still", ing(960, 1160, 1.2, GOLD, 1, work=True)) + mv("still", tag(690, 520, "day 2: 4, day 5: 11", 54, RED))


@still((45, 45), "in", "")
def they_came_in_a_biscuit_tin():
    b = under(.06, night=True) + mv("still", at(520, 940, 1.4, rect(-190, -150, 380, 170, "#d0502f", 'rx="20" stroke="#14181c" stroke-width="8"') + text(-160, -40, "BISCUITS", 62, "#fdfbf3", BD) + ell(0, -150, 190, 40, "#59636b", K) + "".join(bolt(-110 + i * 72, -170 - (i % 2) * 16, .36) for i in range(4))))
    b += mv("still", who(1370, 1090, 1.45, "#e6bba0", "#59422e", "short", "#59636b", GOLD, -1, over=path("M-96 -230 Q-130 -420 0 -520 Q130 -420 96 -230 Q80 -260 74 -330 Q60 -440 0 -450 Q-60 -440 -74 -330 Q-80 -260 -96 -230z", "#fdfbf3", K) + ell(60, -270, 30, 26, "#f0a090", 'opacity=".9"') + path("M-20 -520 l-50 -40 l50 10 l20 -40 l14 44 l54 -16 l-44 44z", "#fdfbf3", K)))
    return b + mv("still", mark(1500, 900, "x", .7, "", ""))


@still((46, 46), "in", "")
def it_said_nineteen_ninety_six():
    b = gym(.05) + mv("still", aune(420, 1010, 1.35, GOLD, 1)) + mv("still", at(1130, 800, 1.1, rect(-400, -480, 800, 480, "#23282f", 'rx="20" stroke="#14181c" stroke-width="9"') + rect(-370, -450, 740, 420, "#12303a", K) + at(-370, -400, .385, bridge(640, c="#5fd0a0")) + text(90, -300, "", 40) + path("M-440 0 H440 L500 40 H-500z", "#59636b", K))) + mv("still", rect(0, 840, 1920, 250, "#a5693f", K))
    return b + mv("appear:.35,.1", text(860, 440, "1996", 190, "#ff6a4a", BD)) + mv("still", at(1700, 850, 1, rect(-50, -200, 100, 200, "#3f8a5f", 'rx="20" stroke="#14181c" stroke-width="8"') + rect(-40, -250, 80, 56, "#c3cad0", K)))


@still((47, 47), "right", "")
def a_row_of_thirteens():
    b = rect(0, 0, 1920, 1080, "#7a3a3a", 'filter="url(#rough)"') + rect(0, 900, 1920, 180, "#4a2526", K) + dim(.05) + mv("pulse:.2,5", glow(960, 500, 1100, 600, .7, "red"))
    b += mv("still", "".join(text(130 + (i % 6) * 290, 150 + (i // 6) * 160, t, 66, "#fdeee6", BD) + mark(330 + (i % 6) * 290, 130 + (i // 6) * 160, ("o", "x", "o", "w")[i % 4], .34, "", "", "#fdeee6") for i, t in enumerate(("A.R.", "A.R.", "J.T.", "J.T.", "J.T.", "O.B.", "O.B.", "K.L.", "K.L.", "K.L.", "K.L.", "K.L.", "K.L.", "K.L.", "K.L.", "K.L.", "I.S.", "I.S."))) + "".join(text(160 + i * 130, 740, "13", 56, "#fdeee6", IT) for i in range(9)))
    b += mv("still", path("M80 980 Q120 860 330 880 Q560 860 600 980z", "#8a9a6a", K) + "".join(at(780 + i * 230, 1000, 1, rect(-70, -140, 140, 140, ("#d0502f", "#3f74b5", "#e6c26a", "#4f8a5a")[i], K) + ell(0, -140, 70, 20, "#59636b", K) + text(-56, -50, "KAFFE", 38, "#fdfbf3", BD)) for i in range(4)))
    return b


@still((48, 48), "in", "")
def she_had_written_the_dates_in_two_rows():
    b = gym(.06) + mv("still", rect(560, 70, 1240, 800, "#fdfbf3", K) + text(640, 180, "driven off", 62, INK, BD) + text(1290, 180, "fell", 62, RED, BD))
    for i, (p, q) in enumerate((("April", "June"), ("+ bells", "5 weeks"), ("May", "July"), ("...", "..."), ("8 Dec.", "13 Jan."))):
        b += mv(f"appear:{.06 + i * .12:.2f},.06", text(640, 310 + i * 120, p, 66, INK) + text(1290, 310 + i * 120, q, 66, RED, BD) + line(f"M1010 {290 + i * 120} H1220", "#59636b", 9) + path(f"M1220 {290 + i * 120} l-30 -18 v36z", "#59636b"))
    return b + mv("still", aune(320, 1090, 1.3, GOLD, 1))


@still((49, 49), "in", "")
def knut_shut_the_door():
    b = rect(0, 0, 1920, 1080, "#e6c26a") + "".join(line(f"M0 {70 + i * 80} H1920", "#c9a24a", 7) for i in range(14)) + rect(760, 120, 560, 860, "#fdfbf3", K) + rect(800, 160, 480, 820, "#33261c", K) + rect(0, 970, 1920, 120, "#8b9096", K) + dim(.03)
    b += mv("still", clip(rect(804, 160, 472, 810, "#000"), knut(1060, 1010, 1.25, GOLD, -1))) + mv("slide:240,0,.35,.7", rect(560, 160, 480, 820, "#b5432a", K) + rect(610, 220, 380, 300, "none", 'stroke="#7a2a1a" stroke-width="11"') + rect(610, 580, 380, 330, "none", 'stroke="#7a2a1a" stroke-width="11"') + circ(1000, 580, 17, BRASS, K)) + mv("still", rect(0, 120, 760, 850, "#e6c26a") + "".join(line(f"M0 {150 + i * 80} H760", "#c9a24a", 7) for i in range(11)) + rect(724, 120, 40, 860, "#fdfbf3", K))
    return b + mv("still", ing(400, 1090, 1.35, GOLD, 1) + folder(620, 960, .75, 8))


@still((50, 50), "in", "")
def i_can_put_it_down_as_urgent():
    b = rect(0, 0, 1920, 1080, "#59636b", 'filter="url(#rough)"') + dim(.08) + mv("still", dahl(960, 860, 1.5, ICE, 1)) + mv("still", rect(0, 800, 1920, 290, "#33383f", K) + at(960, 920, 1, rect(-260, -70, 520, 170, "#fdfbf3", K) + text(-220, 20, "committee: the 20th", 38, INK, BD)) + hand(600, 830, .9, 30, "#d9c0b0", "#23282f") + hand(1330, 830, .9, -30, "#d9c0b0", "#23282f", True))
    return b + mv("still", "".join(ell(560 + i * 22, 850 - (i % 2) * 8, 6, 8, RED) for i in range(4))) + mv("appear:.45,.1", at(1500, 480, 1, rect(-230, -90, 460, 170, "none", f'stroke="{RED}" stroke-width="15"') + text(-190, 30, "URGENT", 104, RED, BD), -10))


# Chapter 8: Held -----------------------------------------------------------------------------------------------
@still((51, 51), "in", "")
def and_under_that_it_said_held():
    b = plate(.08, night=True, n=0) + mv("still", ibook(420, 110, 1.08, (("14 November", "#14181c"), "41, all eight, top pin", "42, three of them", "21:40, wind SW"), -2))
    return b + mv("appear:.45,.12", at(420, 110, 1.08, text(300, 660, "held", 150, "#2b3a66", IT), -2)) + mv("still", hand(1640, 820, 1.0, -34, "#efc8b0", "#c94a35"))


@still((52, 52), "in", "rain")
def they_put_a_chain_on_the_salt_truck():
    b = town(.1) + mv("still", at(1080, 930, 1.9, van(0, 0, 1, "#e0782e", False)) + text(820, 640, "SALT", 110, "#fdfbf3", BD) + "".join(ell(660 + i * 72, 780 + 60 * math.sin(i / 2.0), 44, 22, "none", 'stroke="#8b979d" stroke-width="13"') for i in range(13)) + rect(1040, 800, 110, 100, BRASS, K) + circ(1095, 846, 13, "#14181c"))
    return b + mv("still", ing(300, 1090, 1.25, ICE, 1) + phone(200, 780, .9)) + mv("appear:.3,.1", bub(110, 210, "Oh, Ingrid.", 58))


@still((53, 53), "in", "rain")
def i_expect_i_will_be_very_surprised():
    b = rect(0, 0, 1920, 1080, "#4a3526", 'filter="url(#wood)"') + "".join(line(f"M{q} 0 V900", "#2f2016", 9) for q in range(60, 1920, 130)) + rect(1180, 180, 520, 760, "#33241a", K) + line("M1440 180 V940", "#1c130c", 11) + rect(1400, 520, 90, 100, BRASS, K) + rect(0, 920, 1920, 170, "#33384a", K) + dim(.08)
    b += mv("still", dahl(980, 1090, 1.5, ICE, -1) + ing(360, 1090, 1.3, ICE, 1)) + mv("still", at(690, 760, 1.2, circ(0, 0, 34, "none", f'stroke="{BRASS}" stroke-width="15"') + line("M34 0 H150 M120 0 V34 M146 0 V30", BRASS, 17), 10) + hand(840, 780, .8, -60, "#d9c0b0", "#23282f"))
    return b + mv("still", tag(1290, 130, "27 children", 60))


@still((54, 54), "in", "rain")
def on_its_hands_and_feet():
    b = fjord(.05, night=True, storm=True) + mv("bob:9,3,0", bridge(560, night=True, cars=5)) + mv("still", rect(0, 880, 1920, 210, "#33384a", K))
    run = path("M-300 -40 Q-260 -200 -40 -190 Q140 -190 200 -120 L160 -20 Q20 -80 -120 -60 L-200 10z", FUR, K) + path("M-260 -110 Q-420 -160 -500 -40 Q-380 -60 -280 -20z", FUR2, K) + line("M120 -60 L220 80 L300 90 M60 -60 L20 90 L90 110 M-200 -20 L-300 90 L-240 120 M-140 -40 L-90 100", "#23262e", 34) + circ(220, -150, 74, FUR, K) + circ(246, -166, 32, EYE, K) + circ(246, -166, 12, "#ffd0a0")
    b += mv("slide:300,0,0,1", at(700, 900, 1.0, run) + glow(1000, 740, 330, 170, .7, "red")) + mv("slide:120,0,0,1", van(200, 1020, 1.1, "#c94a35", False) + beam(500, 930, 1000, 960, 160, .5, anim="still"))
    return b


@still((55, 55), "in", "rain")
def it_came_away_at_the_top():
    b = rect(0, 0, 1920, 1080, "#1a2236") + "".join(ell(q, 60 + i % 2 * 80, 320, 110, "#121828") for i, q in enumerate(range(100, 1960, 230))) + dim(.02) + mv("still", path("M-20 160 Q960 300 1940 160", "none", 'stroke="#14181c" stroke-width="80"') + path("M-20 160 Q960 300 1940 160", "none", 'stroke="#33614f" stroke-width="60"') + rect(330, 200, 60, 720, "#2a5444", K) + rect(1530, 200, 60, 720, "#2a5444", K) + rect(0, 880, 1920, 210, "#2a5444", K))
    b += mv("slide:90,0,.3,.6", at(980, 890, 1, rect(-32, -600, 64, 610, "#59aa86", K) + "".join(bolt(q, -560 - i * 20, .3) for i, q in enumerate((-60, 60))), 11)) + mv("still", ing(620, 1120, 1.2, ICE, 1, work=True) + hand(850, 700, .9, 20, "#efc8b0", "#c94a35"))
    return b + "".join(mv(f"appear:{.2 + i * .1:.2f},.04", text(1180 + i * 130, 480 - i * 30, t, 100, RED, BD)) for i, t in enumerate(("1", "2", "3")))


@still((56, 56), "in", "rain")
def the_road_was_hanging_off_that_rod():
    b = rect(0, 0, 1920, 1080, "#1a2236") + dim(.02) + mv("still", rect(0, 940, 1920, 150, "#2a5444", K))
    b += mv("bob:3,1.6,0", rect(930, 420, 64, 530, "#59aa86", K) + at(960, 80, 1.1, path("M-190 60 Q-240 330 -120 480 H120 Q240 330 190 60z", FUR, K) + path("M-190 80 Q-380 160 -420 460 Q-300 400 -210 440z M190 80 Q380 160 420 460 Q300 400 210 440z", FUR2, K) + "".join(circ(q * 78, 330, 58, EYE, K) + circ(q * 78, 330, 24, "#ffd0a0") for q in (-1, 1)) + line("M-160 200 Q-220 420 -20 470 M160 200 Q220 420 20 540", "#23262e", 60) + line("M-160 200 Q-220 420 -20 470 M160 200 Q220 420 20 540", FUR, 44))) + mv("still", path("M-20 120 Q960 260 1940 120", "none", 'stroke="#14181c" stroke-width="84"') + path("M-20 120 Q960 260 1940 120", "none", 'stroke="#33614f" stroke-width="64"'))
    b += mv("pulse:.4,2", glow(960, 460, 560, 330, .9, "red")) + mv("slide:-120,0,.4,1", glow(1580, 900, 330, 150, 1) + circ(1580, 900, 17, "#fff4c0"))
    return b


@still((57, 57), "in", "rain")
def and_she_waved():
    b = rect(0, 0, 1920, 1080, "#1a2236") + dim(.02) + mv("slide:-420,0,0,1", bus(1300, 560, 1.7, flip=False)) + mv("still", rect(0, 540, 1920, 110, "#2a5444", K) + "".join(line(f"M{q} 650 L{q + 240} 900 M{q + 240} 650 L{q} 900", "#2a5444", 34) for q in range(-80, 1920, 480)))
    b += mv("still", clip(rect(0, 648, 1920, 440, "#000"), at(560, 600, .86, g(ing(0, 0, 1, "#ff8a6a", 1, work=True), 'transform="rotate(180)"'))) + at(1130, 860, 1, bolt(0, 0, 1.0) + bolt(230, 40, 1.0))) + mv("pulse:.3,2", glow(1130, 860, 620, 330, .9, "red"))
    return b + mv("still", tag(1300, 1010, "8 bolts, 1 pin", 56))


@still((58, 58), "in", "rain")
def i_wrote_down_that_it_held():
    b = rect(0, 0, 1920, 1080, "#1a2236") + dim(.02) + mv("still", rect(0, 760, 1920, 330, "#2a5444", K) + ibook(560, 190, .9, (("14 November", "#14181c"), "41, all eight, top pin", "42, three of them", "21:40, wind SW"), -3)) + mv("wipe:.4,.6", at(560, 190, .9, text(300, 660, "held", 150, "#2b3a66", IT), -3))
    b += mv("still", hand(1330, 860, 1.1, -34, "#efc8b0", "#c94a35")) + mv("pulse:.3,4", eyes2(1700, 230, 2.4))
    return b


# Chapter 9: A Good Long Interval ----------------------------------------------------------------------------------
@still((59, 59), "in", "")
def it_put_a_thirteen_next_to_mine():
    b = rect(0, 0, 1920, 1080, "#26304f") + "".join(line(f"M{q} 0 V1080", "#33614f", 13) for q in range(40, 1920, 150)) + "".join(line(f"M0 {r} H1920", "#33614f", 13) for r in range(60, 1080, 180)) + dim(.08)
    b += mv("still", moth(1180, 1090, 1.05, .7, tool=False, helmet_=True, wing=True) + path("M900 760 Q1180 600 1460 760 L1500 1090 H860z", "#c94a35", K) + line("M1480 640 L1600 1020 M1450 700 L1660 900", "#e6c26a", 21)) + mv("still", ing(440, 1090, 1.3, "#ff8a6a", 1, work=True))
    return b + mv("still", mark(1560, 210, "x", .8, "", "") + text(1640, 200, "I.S.", 60, "#fdfdf6", BD)) + mv("appear:.5,.1", text(1640, 290, "13", 72, "#fdfdf6", BD))


@still((60, 60), "in", "")
def strong_winds_no_damage():
    b = fjord(.0) + circ(1500, 190, 80, "#fff1c4") + mv("still", bridge(620, cars=6)) + mv("still", at(620, 700, 1, rect(-400, -260, 800, 560, "#fdfbf3", K) + text(-350, -170, "page 6", 44, "#8b8b86") + text(-350, -70, "Strong winds on the", 56, INK, BD) + text(-350, 10, "Hollesund Bridge.", 56, INK, BD) + text(-350, 90, "No damage.", 56, INK, BD) + "".join(line(f"M-350 {150 + i * 40} H{340 - i * 80}", "#a59f94", 6) for i in range(3)), -3))
    return b + mv("still", at(1500, 960, 1.4, path("M-80 -140 H80 L64 0 H-64z", "#fdfbf3", K) + path("M80 -110 Q150 -110 130 -50 Q110 -20 70 -30", "none", K)) ) + mv("still", "".join(line(f"M{1430 + i * 34} 766 v-40", "#14181c", 7) + circ(1430 + i * 34, 720, 14, RED, K) for i in range(5)))


@still((61, 61), "in", "")
def the_hollesund_moths():
    b = rect(0, 0, 1920, 1080, "#b9dbe6") + rect(0, 560, 1920, 520, "#6fae5a", K) + "".join(rect(0, 560 + i * 130, 1920, 65, "#7dba66") for i in range(4)) + rect(1100, 250, 640, 330, "none", 'stroke="#fdfbf3" stroke-width="21"') + "".join(line(f"M{1100 + i * 64} 250 V580 M1100 {250 + i * 33} H1740", "#fdfbf3", 3) for i in range(11)) + dim(.02)
    b += mv("bob:14,1.4,0", who(620, 960, 1.35, "#efc8b0", "#59595c", "short", FUR, GOLD, 1, smile=True, over=path("M-110 -200 Q-130 -500 0 -510 Q130 -500 110 -200 Q86 -240 84 -320 Q80 -430 0 -434 Q-80 -430 -84 -320 Q-86 -240 -110 -200z", FUR, K) + circ(-50, -480, 34, EYE, K) + circ(50, -480, 34, EYE, K) + text(-90, -60, "MOTHS", 60, "#fdfbf3", BD)) + path("M440 700 L200 560 L260 900 L440 880z M800 700 L1040 560 L980 900 L800 880z", FUR2, K))
    b += mv("still", at(1450, 900, 1.2, ell(0, 20, 200, 50, "#fdfbf3", K) + path("M-130 10 Q-130 -110 0 -110 Q130 -110 130 10z", "#d9954a", K) + circ(-46, -50, 26, "#c9203a", K) + circ(46, -50, 26, "#c9203a", K)))
    return b


@still((62, 62), "in", "rain")
def a_thin_white_one():
    b = cafe(.06) + mv("still", who(960, 1240, 2.2, "#efc8b0", "#c98a3f", "bob", "#c94a35", GOLD, 1, over=path("M-70 -214 L0 40 L70 -214 Q0 -180 -70 -214z", "#efc8b0", K) + line("M0 -176 V10", "#fff6ee", 8) + "".join(line(f"M-9 {-160 + i * 24} H9", "#f7dccb", 4) for i in range(7)), smile=False))
    return b + mv("still", hand(1200, 900, 1.2, -40, "#efc8b0", "#c94a35"))


@still((63, 63), "in", "")
def what_does_a_cross_mean():
    b = rect(0, 0, 1920, 1080, "#cfe0dc") + rect(0, 600, 1920, 480, "#a9c3bd") + "".join(rect(q, 40, 330, 26, "#fff", K) for q in (180, 1400)) + dim(.03) + mv("still", odd(380, 1090, 1.25, GOLD, 1) + at(560, 960, 1, path("M-70 90 V-20 Q-60 -80 0 -80 Q60 -80 70 -20 V90z", "#fff", K) + "".join(line(f"M-64 {-10 + i * 30} H64", "#c9d6d2", 5) for i in range(3))))
    b += mv("still", rect(760, 110, 720, 820, "#14181c", K) + path("M900 930 V430 Q910 300 1120 290 Q1330 300 1340 430 V930z", "#2f4450") + "".join(path(f"M1120 {430 + i * 80} Q{1120 + q * 180} {410 + i * 80} {1120 + q * 190} {500 + i * 80}", "none", 'stroke="#8fb0c0" stroke-width="13"') for q in (-1, 1) for i in range(5)) + path("M1120 640 V480 Q1130 400 1200 420 Q1260 440 1240 560 V880", "none", 'stroke="#e6eef2" stroke-width="40"')) + mv("pulse:.35,1.2", ell(1190, 430, 70, 60, "#ffb0a0", K))
    return b + mv("still", who(1690, 1090, 1.15, "#e6bba0", "#23180f", "part", "#4f9aa0", GOLD, -1, hat=("beanie", "#4f9aa0"))) + mv("appear:.3,.1", bub(110, 210, "What does a cross mean?", 42))


@still((64, 64), "in", "")
def after_that_it_was_nh():
    b = plate(.03, n=8) + "".join(mv(f"appear:{.05 + i * .11:.2f},.06", mark(q, r, "o", .66, t, w, "#fdfdf6" if w == "I.S." else "#ffe08a")) for i, (q, r, t, w) in enumerate(((480, 180, "2019", "I.S."), (900, 180, "2027", "I.S."), (180, 540, "2033", "I.S."), (600, 540, "2038", "I.S."), (1020, 540, "2041", "I.S."), (1440, 540, "2042", "N.H."), (1340, 900, "2043", "N.H."))))
    return b


@still((65, 65), "in", "rain")
def it_said_nora_hagen():
    b = cafe(.02) + mv("still", who(1080, 1010, 1.5, "#f0ccb8", "#e0a84a", "long", "#2f5f8a", GOLD, -1, over=ell(-40, -300, 20, 12, "#f08a7a", 'opacity=".7"') + ell(40, -300, 20, 12, "#f08a7a", 'opacity=".7"') + rect(30, -140, 130, 60, "#fdfbf3", K) + text(40, -98, "N. HAGEN", 23, INK, BD)) + ing(420, 1010, 1.3, GOLD, 1, smile=True)) + mv("still", ftable(900) + ham(1500, 1000, .9, 80)) + mv("still", waffle(760, 980, .8))
    return b + mv("appear:.35,.1", bub(1140, 60, "Is it maths?", 58))


@still((66, 66), "in", "")
def a_good_long_way_off():
    b = cafe(.05) + mv("still", at(960, 560, 1, path("M-620 560 L-560 -420 Q-300 -500 0 -430 Q300 -500 560 -420 L620 560z", "#59616c", K) + path("M0 -430 L-430 560 H470z", "#c9a45a", K) + "".join(line(f"M{-360 + i * 110} 560 L{-20 + i * 8} -350", "#b5914a", 5) for i in range(8)) + path("M0 -430 L-200 -300 L-60 40 L-430 560 H-620 L-560 -420 Q-300 -500 0 -430z", "#6b7480", K)))
    b += mv("wipe:.15,.4", mark(1010, 640, "o", 1.4, "", "")) + mv("appear:.45,.1", text(900, 860, "20", 80, "#fdfdf6", BD) + rect(1010, 800, 150, 70, "#fdfdf6", 'opacity=".55" filter="url(#b8)"')) + mv("still", chalk(1290, 700, 1.0, -40) + hand(1360, 700, 1.0, -36, "#efc8b0", "#c94a35"))
    return b
