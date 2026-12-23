# Chapter 1: Names at Night ---------------------------------------------------------------
def gag(x, y, s, sk=RS, sl="#3f6a94"):
    """A hand clapped over a mouth."""
    return hand(x + 4 * s, y - 262 * s, .62 * s, -78, sk, sl)


@still((1, 1), "in", "dust")
def my_hand_over_my_mouth():
    b = salt(.18) + mv("still", ruth(700, 1080, 1.7, GOLD, 1, hat=True) + hand(770, 655, .9, 74, RS, "#3f6a94", True)) + mv("pulse:.3,3", glow(960, 640, 280, 260, .6, "cold"))
    return b + mv("appear:.3,.12", bub(1260, 430, "Ruth.", 72)) + "".join(mv(f"ripple:3,{i}", circ(1150, 620, 90, "none", 'stroke="#fdf6dc" stroke-width="7" opacity=".6"')) for i in range(2))


@still((2, 2), "in", "dust")
def for_whoever_does_this_now():
    b = office(.1) + mv("still", cass(960, 720, 1.25, -3)) + mv("still", listener(1560, 860, 1.05, -30, pencil=False)) + mv("still", at(420, 900, 1, path("M-120 0 L0 -90 L120 0z", "#f0dcae", K) + rect(-120, 0, 240, 24, "#f0c02e", K)))
    return b


@still((3, 3), "in", "")
def she_never_drank_it():
    b = kit(.05) + mv("still", ruth(560, 1080, 1.35, GOLD, 1, age=1)) + mv("still", rect(0, 900, 1920, 180, "#a5784f", 'filter="url(#wood)"') + line("M0 900 H1920", "#14181c", 9) + pail(1180, 910, .9) + water(1520, 1000, 1.3) + recorder(830, 960, .6))
    return b


@still((4, 4), "in", "")
def doris_come_out_here_a_minute():
    b = rect(0, 0, 1920, 1080, "#1c2740") + stars(50, 300, 4) + rect(180, 130, 900, 720, "#b9a583", E9) + path("M120 160 L630 -90 L1140 160z", "#59483a", E9) + rect(430, 260, 400, 290, "#ffe19a", 'stroke="#fdfbf3" stroke-width="22"') + mv("still", clip(rect(441, 271, 378, 268, "#000"), who(630, 650, .75, "#e9cdb9", "#c9c4ba", "curly", "#a56b7a", GOLD, 1, old=True))) + path("M0 850 Q960 820 1920 850 V1080 H0z", "#33452f", E9) + mv("still", g(beast(1470, 900, .72, True), 'style="filter:brightness(.32)"'))
    return b + mv("appear:.35,.12", bub(1080, 400, "Doris, come out here a minute.", 40))


@still((5, 5), "in", "")
def you_could_have_stood_a_bucket_in_it():
    b = rect(0, 0, 1920, 1080, "#c9a99a", 'filter="url(#rough)"') + path("M0 0 L760 0 Q560 260 0 330z", "#efdcd3", E9) + dim(.05) + mv("still", at(820, 640, 1.5, ell(0, 60, 230, 190, "#8f6f64", E9) + "".join(path(f"M{-150 + i * 92} -90 Q{-160 + i * 104} -210 {-120 + i * 96} -230 Q{-80 + i * 92} -200 {-90 + i * 92} -90z", "#8f6f64", E9) for i in range(4)))) + mv("still", bucket(860, 800, .9)) + mv("still", at(1240, 200, 1, page(0, 0, 560, 330, text(30, 80, "The Belhaven Post", 44, INK, BD) + line("M30 100 H530", INK, 6) + text(30, 180, "BOYS WITH", 66, INK, BD) + text(30, 260, "SNOWSHOE", 66, INK, BD), 5)))
    return b


@still((6, 6), "in", "")
def why_isnt_she_knocking():
    b = bedroom(.2) + mv("still", ed(620, 1090, 1.4, ICE, 1, pj=True) + ruth(1320, 1090, 1.35, ICE, -1, home=True))
    return b + mv("appear:.2,.1", bub(700, 90, "Ruth, are you up?", 56))


@still((7, 7), "in", "")
def his_boots_by_hers():
    b = rect(0, 0, 1920, 1080, "#6b7a7a") + "".join(rect(120 + i * 290, 90, 250, 640, "#7f918f", K) + rect(170 + i * 290, 150, 150, 60, "#e9e4d4", K) + text(182 + i * 290, 194, ("HANK", "RUTH", "LLOYD", "GUS", "EARL", "VIC")[i], 42, INK, BD) for i in range(6)) + rect(0, 760, 1920, 320, "#59483a", 'filter="url(#wood)"') + dim(.05)
    return b + mv("still", boots(700, 990, 1.15, "#8a4a2a") + boots(1140, 1010, 1.5, "#3a332c")) + mv("still", lloyd(1640, 1100, 1.15, GOLD, -1, hat=False))


@still((8, 8), "in", "rain")
def did_you_folks_hear_that():
    b = yardn(.08) + mv("still", ruth(330, 1100, 1.15, GOLD, 1, hat=True) + lloyd(790, 1100, 1.1, GOLD, 1) + arne(1440, 1090, 1.3, GOLD, -1)) + mv("still", at(1160, 960, 1.1, rect(-50, -70, 100, 110, "#e9e4d4", K) + ell(0, -70, 50, 14, "#59381f", K))) + rise(1160, 860, 3, 120, .5)
    return b + mv("appear:.35,.1", bub(1010, 210, "Did you folks hear that?", 50))


# Chapter 2: Between the Hoppers ----------------------------------------------------------
def gap(d=.05, body=""):
    """Down between the third row and the fourth."""
    b = rect(0, 0, 1920, 1080, "#141b2c") + path("M0 60 L700 330 V760 L0 1010z", "#8a5a3f", E9) + path("M1920 60 L1220 330 V760 L1920 1010z", "#59707a", E9) + "".join(line(f"M{q} {60 + q * .386:.0f} V{1010 - q * .357:.0f}", "#14181c", 7) + line(f"M{1920 - q} {60 + q * .386:.0f} V{1010 - q * .357:.0f}", "#14181c", 7) for q in range(100, 700, 120)) + path("M0 1010 L700 760 H1220 L1920 1010 V1080 H0z", "#33405a", E9) + rect(700, 330, 520, 430, "#0a0e18") + body
    return b + dim(d)


@still((9, 9), "in", "rain")
def stuck_fast():
    b = gap(.03) + mv("still", at(420, 1000, 1.2, rect(-160, -110, 320, 130, "#b5322c", K) + rect(-60, -150, 120, 40, "none", 'stroke="#14181c" stroke-width="15"')) + at(420, 860, 1.0, rect(-46, -90, 92, 100, "#e9e4d4", K) + ell(0, -90, 46, 13, "#59381f", K))) + rise(420, 760, 3, 120, .5)
    return b + mv("appear:.12,.1", bub(640, 180, "I'm stuck fast.", 50)) + mv("appear:.6,.1", bub(760, 430, "I'm stuck fast.", 50))


@still((10, 10), "in", "rain")
def wheres_the_kid():
    b = yardn(.12) + mv("vanish:.45,.1", glow(1330, 700, 200, 120, .9) + circ(1330, 700, 17, "#fff6d0")) + mv("still", bill(420, 1090, 1.35, GOLD, 1) + ruth(1500, 1100, 1.2, GOLD, -1, hat=True))
    return b + mv("appear:.55,.1", bub(640, 160, "Where's the kid?", 54))


@still((11, 11), "in", "rain")
def then_he_went_round_the_end():
    b = yardn(.08) + mv("drift:90,0", at(1090, 960, .95, bk(0, 60, 1.15, "#6b4a3a", "#f0862e") + line("M170 60 L230 -190", "#14181c", 24) + line("M170 60 L230 -190", "#8b979d", 13)))
    return b + mv("appear:.12,.1", bub(840, 160, "It's all right. Something funny back here.", 38)) + mv("still", bill(330, 1100, 1.15, GOLD, 1))


@still((12, 12), "in", "rain")
def he_held_on_to_my_belt():
    b = yardn(.15) + mv("still", ruth(1130, 1090, 1.45, GOLD, 1, hat=True) + lloyd(500, 1090, 1.4, GOLD, 1)) + mv("still", path("M960 1000 H1300", "none", 'stroke="#14181c" stroke-width="50"') + path("M960 1000 H1300", "none", 'stroke="#8a5a34" stroke-width="34"') + hand(970, 990, .8, 74, "#e6b59a", "#6b7a4a", True))
    return b + mv("appear:.12,.1", bub(1050, 90, "Bill, come and look at this!", 46))


@still((13, 13), "in", "rain")
def like_youd_go_up_to_a_horse():
    b = gap(.0) + mv("still", bk(960, 1080, 1.5, "#4a5359", "#59402a") + "".join(hand(960 + q * 470, 800, .8, q * 34, "#e09a80", "#4a5359", q < 0) for q in (-1, 1)))
    b += mv("appear:.25,.06", bub(330, 120, "Give me a hand?", 40)) + mv("appear:.4,.06", bub(1130, 90, "It's all right.", 40)) + mv("appear:.55,.06", bub(720, 230, "Look at this!", 40)) + mv("appear:.7,.06", bub(1180, 260, "I can't leave them.", 40))
    return b


@still((14, 14), "in", "")
def theyd_gone_round_it_four_times():
    b = rect(0, 0, 1920, 1080, "#c9a3a0") + rect(0, 0, 1920, 330, "#d9b9a0") + "".join(path(f"M{60 + i * 480} 90 H{440 + i * 480} L{400 + i * 480} 330 H{100 + i * 480}z", ("#8a5a3f", "#6b7a7a", "#7a4a3f", "#59707a")[i], E9) for i in range(4)) + "".join(path(f"M{600 + i * 60} 130 Q{590 + i * 60} 210 {610 + i * 60} 300 l20 4 Q{610 + i * 60} 210 {618 + i * 60} 130z", "#e9eef0", K) for i in range(4)) + path("M0 330 H1920 V1080 H0z", "#a58079", E9)
    import math
    b += "".join(at(960 + 720 * math.cos(a / 10 * math.pi), 760 + 250 * math.sin(a / 10 * math.pi), .22, ell(0, 60, 230, 170, "#6b4a48") + "".join(ell(-150 + i * 100, -110, 46, 60, "#6b4a48") for i in range(4)), a * 18 + 180) for a in range(20))
    return b + mv("still", van(960, 900, 1.05, False)) + dim(.05)


# Chapter 3: The Second Telephone ---------------------------------------------------------
@still((15, 15), "in", "")
def it_wasnt_plugged_into_anything():
    b = rect(0, 0, 1920, 1080, "#aebcc4") + path("M0 640 H1920 V1080 H0z", "#8a8478", E9) + path("M60 640 Q80 420 330 400 H760 Q900 420 940 640z", "#23262b", E9) + rect(60, 600, 900, 180, "#e9ece4", E9) + mv("still", coatman(1300, 1090, 1.5, side=-1)) + mv("still", at(1080, 700, .9, handset_(0, 0, 1.2, 80, "#e8762a"))) + mv("still", oset(660, 990, 1.2))
    return b + mv("still", path("M770 1040 Q900 1060 880 990", "none", 'stroke="#14181c" stroke-width="13"') + tag(110, 150, "not one of ours", 56))


@still((16, 16), "in", "")
def what_men():
    b = rect(0, 0, 1920, 1080, "#9aa58a") + "".join(rect(q, 120, 240, 220, "#cfe0e6", E9) for q in (200, 900, 1500)) + rect(0, 760, 1920, 320, "#6b7a6a", K) + mv("still", lloyd(560, 1090, 1.45, GOLD, 1, hat=False, smile=True) + who(1500, 1090, 1.25, "#ecc9b3", "#8a4a2a", "bun", "#f4f7f7", ICE, -1, over=path("M-70 -470 H70 L56 -530 H-56z", "#fdfdf8", K) + rect(-9, -520, 18, 40, RED) + rect(-20, -509, 40, 18, RED))) + mv("still", at(1080, 1000, 1.1, rect(-230, 0, 460, 30, "#c9d3da", K) + "".join(at(-150 + i * 150, 0, .8, rect(-46, -80, 92, 80, "#fdfbf3", K) + ell(0, -80, 46, 13, "#a5683a", K)) for i in range(3)))) + rise(1080, 900, 3, 120, .5)
    return b + mv("appear:.35,.1", bub(740, 170, "What men?", 60))


@still((17, 17), "in", "")
def i_looked_at_my_own_cup():
    b = office(.12) + mv("still", at(960, 860, 2.0, ell(0, 20, 190, 40, "#e9ece4", K) + path("M-120 -160 H120 L100 10 H-100z", "#fdfbf3", E9) + ell(0, -160, 120, 32, "#a5683a", E9) + path("M120 -130 Q200 -120 180 -60 Q160 -20 104 -30", "none", 'stroke="#14181c" stroke-width="24"') + path("M120 -130 Q200 -120 180 -60 Q160 -20 104 -30", "none", 'stroke="#fdfbf3" stroke-width="9"')))
    return b + rise(960, 520, 4, 220, .5) + mv("still", at(1370, 250, 1, page(0, 0, 440, 250, text(30, 80, "The Foundation", 42, INK, BD) + text(30, 150, "rush job", 42, INK, IT) + text(30, 210, "double pay", 42, INK, IT), 5)))


@still((18, 18), "in", "")
def the_one_with_the_wet_boot():
    b = thall(.05) + mv("still", ilse(1340, 1080, 1.4, ICE, -1) + ruth(520, 1090, 1.3, GOLD, 1) + lloyd(170, 1100, 1.05, GOLD, 1, hat=False)) + mv("still", at(930, 1000, 1, rect(-170, -20, 340, 20, "#8b979d", K) + line("M-150 0 V120 M150 0 V120", "#59636b", 13)) + recorder(930, 960, .7))
    return b + mv("appear:.3,.1", bub(620, 130, "You're the one with the wet boot.", 46))


@still((19, 19), "in", "")
def four_in_the_morning():
    b = thall(.2) + mv("still", tapeb(960, 700, 1.5)) + mv("appear:.25,.1", bub(200, 180, "I can't just leave them.", 46)) + mv("appear:.45,.1", bub(1130, 260, "Something funny back here.", 42)) + mv("still", rect(560, 960, 800, 84, "#fdfbf3", K) + text(604, 1020, "Don't answer.", 62, RED, BD))
    return b


@still((20, 20), "in", "dust")
def the_only_one_whod_written_them_down():
    b = tabletop("#7a5a3a") + mv("still", at(500, 600, 1, rect(-330, -330, 660, 700, "#8b979d", E9) + ell(0, 90, 210, 170, "#f4f0e6", E9) + "".join(path(f"M{-140 + i * 84} -50 Q{-150 + i * 96} -170 {-110 + i * 88} -190 Q{-70 + i * 84} -160 {-84 + i * 84} -50z", "#f4f0e6", E9) for i in range(4))))
    nm = ("H. Quist", "D. Kowal", "bakery girl", "A.", "P. Marsh", "W. Oster", "J. Penner", "O. Lund", "Mrs. Reid")
    return b + mv("still", at(1020, 90, 1, page(0, 0, 720, 900, "".join(text(60, 100 + i * 88, t, 54, INK, IT) + path(f"M560 {84 + i * 88} l20 24 l44 -56", "none", 'stroke="#b5302a" stroke-width="11"') for i, t in enumerate(nm)), 2)))


@still((21, 21), "in", "")
def he_did_my_lunch_pail():
    b = kit(.08, True) + mv("still", ed(560, 1090, 1.45, GOLD, 1, pj=True)) + mv("still", rect(760, 900, 1160, 180, "#a5784f", 'filter="url(#wood)"') + line("M760 900 H1920", "#14181c", 9) + pail(1330, 930, 1.45, True))
    return b + mv("appear:.45,.1", bub(110, 90, "You make them come to the door.", 46))


@still((22, 22), "in", "rain")
def six_miles_downstream():
    b = river(.08) + mv("still", at(300, 900, 1, "".join(ell(q, w, 50, 26, "#22362c") for q, w in ((0, -200), (90, -160), (190, -130), (300, -110))))) + mv("jitter:4", at(520, 330, 1.5, handset_(0, 0, 1.3, -20)))
    return b + mv("appear:.3,.12", bub(700, 180, "Would someone give me a hand?", 40))


# Chapter 4: Fourteen Boxes ---------------------------------------------------------------
@still((23, 23), "in", "rain")
def nine_of_us_in_two_boats():
    b = river(.08) + mv("bob:9,4,0", at(620, 930, 1, "".join(sold(-380 + i * 170, -20, .55, i + 1) for i in range(5)) + path("M-520 -60 H480 L400 90 H-440z", "#4f5a3f", E9))) + mv("bob:9,4,1.5", at(1400, 1010, 1, sold(-260, -20, .55, 0) + sold(-80, -20, .55, 2) + ruth(110, -20, .55, GOLD, 1, hat=True) + lloyd(300, -20, .55, GOLD, 1) + path("M-420 -60 H470 L400 90 H-350z", "#4f5a3f", E9)))
    return b + mv("still", tag(110, 150, "nine of us", 60))


@still((24, 24), "in", "dust")
def arne_sewn_in_it_in_red():
    b = salt(.1) + mv("still", "".join(at(q, w, s, path("M-90 0 Q-90 -110 0 -116 Q90 -110 90 0z", c, K) + rect(-100, -20, 200, 36, c, K)) for q, w, s, c in ((300, 1000, 1.2, "#8a4a3a"), (500, 960, 1.0, "#4a5f4f"), (200, 890, .9, "#c9a24a"), (420, 850, .9, "#59485a"), (650, 1020, 1.0, "#6b6b6b"))) + shoes(820, 1010, .8) + at(380, 760, 1, circ(-40, 0, 36, "none", K) + circ(50, 0, 36, "none", K) + line("M-6 0 h20", "#14181c", 7)))
    return b + mv("still", at(1330, 600, 1.9, path("M-150 90 Q-160 -110 0 -120 Q160 -110 150 90z", "#3f7a9a", E9) + rect(-166, 60, 332, 70, "#2f5f7a", E9) + rect(-90, -30, 180, 70, "#fdfbf3", K) + text(-72, 22, "Arne", 56, RED, IT)) + hand(1130, 860, .95, 30, "#e6b59a", "#6b7a4a"))


@still((25, 25), "in", "dust")
def all_the_slots_at_twelve_oclock():
    b = wallw(.05) + mv("still", fbox(560, 520, 1.35, 1) + fbox(1500, 480, .8, 2)) + mv("sway:6,2,1130,900", at(1010, 760, 1, line("M-60 20 L-220 60", "#c9d3da", 17) + line("M-60 20 L80 -20", "#14181c", 50) + line("M-60 20 L80 -20", "#c4302b", 34))) + mv("still", hand(1080, 740, 1.0, -62, "#e6b59a", "#6b7a4a"))
    return b


@still((26, 26), "in", "dust")
def how_many_are_there():
    b = salt(.18) + mv("still", "".join(circ(560 + i * 130, 400 - i % 2 * 40, 24, "#fff6d0", K) + glow(560 + i * 130, 400 - i % 2 * 40, 120, 100, .8) for i in range(7))) + mv("still", ruth(960, 1100, 1.4, GOLD, 1, hat=True)) + mv("still", handset_(1130, 690, .8, 74))
    return b + mv("appear:.15,.08", bub(150, 150, "How many were in the boats?", 46)) + mv("appear:.5,.08", bub(1270, 300, "Seven.", 60)) + mv("drift:120,0", ell(700, 800, 420, 60, "#f4d9c0", 'opacity=".22" filter="url(#b16)"'))


@still((27, 27), "in", "dust")
def theres_a_lady_crying():
    b = salt(.12) + mv("still", at(520, 1000, 1, line("M-260 20 L260 -20", "#14181c", 40) + line("M-260 20 L120 -10", "#59402a", 24) + line("M120 -10 L260 -20", "#8b979d", 13))) + mv("drift:0,-30", at(960, 860, .8, bk(0, 60, 1.1, "#5f6b4a", "#4f5a3f")))
    return b + mv("appear:.2,.1", bub(1130, 330, "There's a lady crying.", 46)) + mv("appear:.6,.1", tag(110, 160, "your name is Ruth", 48))


@still((28, 28), "in", "dust")
def we_are_five():
    b = wallw(.1) + mv("wipe:.15,.6", text(170, 330, "WE ARE FIVE", 150, "#fdfdf8", BD)) + mv("still", sold(1560, 1090, 1.4, 0, GOLD, -1) + hand(1230, 470, .9, -20, "#ecc7ae", "#5f6b4a")) + mv("still", at(480, 960, 1.6, path("M-100 0 Q-104 -140 0 -146 Q104 -140 100 0z", "#4f5a3f", E9)))
    return b


@still((29, 29), "in", "dust")
def lloyd_never_had_a_sister():
    b = salt(.15) + mv("still", lloyd(1180, 1090, 1.5, GOLD, -1, smile=True) + ruth(620, 1090, 1.4, GOLD, 1, hat=True, shut=True)) + mv("still", path("M900 1010 H1420", "none", 'stroke="#14181c" stroke-width="50"') + path("M900 1010 H1420", "none", 'stroke="#8a5a34" stroke-width="34"') + hand(940, 1000, .75, 70, RS, "#3f6a94", True) + hand(1010, 1020, .75, 70, RS, "#3f6a94", True))
    return b + mv("appear:.15,.1", bub(1090, 90, "That's Peg.", 56))


# Chapter 5: Lloyd's Joke -----------------------------------------------------------------
@still((30, 30), "in", "dust")
def his_light_getting_smaller():
    b = salt(.18) + mv("drift:0,-24", glow(960, 640, 220, 170, .8) + at(960, 780, .5, bk(0, 60, 1.2, "#6b7a4a", "#e9e4d4"))) + mv("still", fbox(300, 600, 1.0, 8) + at(560, 1000, 1, ell(0, 0, 150, 50, "#59402a", K) + rect(-60, -150, 120, 150, "#8a5a34", K) + ell(0, -150, 150, 50, "#8a6a3a", K)))
    return b + mv("still", tag(1200, 170, "back at number three", 44))


@still((31, 31), "in", "dust")
def thats_who_i_am():
    b = wallw(.14) + mv("still", fbox(1500, 460, 1.15, 8)) + mv("still", ruth(760, 1090, 1.6, GOLD, 1, hat=True, smile=True) + handset_(930, 830, .95, 62)) + mv("still", path("M980 900 Q1200 960 1400 620", "none", 'stroke="#14181c" stroke-width="13"'))
    return b + mv("appear:.2,.1", bub(110, 100, "Hello, Ruthie. I'm having a sit-down.", 42))


@still((32, 32), "in", "")
def im_just_hoping():
    b = rect(0, 0, 960, 1080, "#c98f8a") + rect(960, 0, 960, 1080, "#59303a") + mv("still", ruth(480, 1080, 1.4, GOLD, 1, hat=True) + handset_(620, 840, .85, 62) + lloyd(1440, 1080, 1.35, GOLD, -1) + handset_(1290, 830, .85, -62)) + mv("still", line("M960 0 V1080", "#14181c", 15))
    return b + mv("appear:.12,.08", bub(1000, 110, "My phone's not working.", 44)) + mv("appear:.35,.08", bub(1130, 230, "I'm just hoping.", 44)) + mv("appear:.6,.08", bub(80, 160, "I'd have called her June.", 44))


@still((33, 33), "in", "dust")
def with_the_screwdriver_in_my_hand():
    b = wallw(.2) + mv("still", ruth(640, 1090, 1.6, GOLD, 1, hat=True) + handset_(800, 830, .95, 62)) + mv("still", hand(1290, 760, 1.0, -24, RS, "#3f6a94") + line("M1290 760 L1180 560", "#dfe6ea", 17) + line("M1290 760 L1330 840", "#c4302b", 34))
    return b + mv("appear:.15,.08", bub(1030, 130, "You betcha, Ruthie.", 48)) + mv("appear:.5,.08", bub(1030, 280, "A fellow rings up...", 48))


@still((34, 34), "in", "dust")
def theres_something_eating():
    b = salt(.3) + mv("still", beast(1000, 1000, 1.15, tel=True)) + mv("pulse:.2,3", glow(1200, 760, 330, 230, .45, "red"))
    return b + mv("appear:.3,.1", bub(200, 130, "Hello, Ruthie. I'm having a sit-down.", 46)) + mv("still", tag(1390, 1000, "number three", 48))


@still((35, 35), "in", "")
def i_counted_lloyds_screws():
    b = wallw(.3) + mv("still", fbox(1290, 560, 2.2, 8)) + mv("still", ruth(560, 1090, 1.6, GOLD, 1, hat=True, shut=True))
    return b + "".join(mv(f"appear:{.2 + i * .12:.2f},.05", circ(1290 + q * 255, 560 + w * 387, 46, "none", 'stroke="#ffe14a" stroke-width="9"')) for i, (q, w) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))))


@still((36, 36), "in", "dust")
def five_of_them_between_you_and_the_river():
    b = salt(.3) + "".join(mv(f"jitter:{4 + i % 2}", fbox(130 + i * 240, 420 + i % 2 * 40, .55, i + 1)) for i in range(8)) + "".join(mv(f"drift:{30 if i % 2 else -30},0", beast(q, 960 + i % 2 * 90, .42, flip=i % 2 == 1)) for i, q in enumerate((330, 700, 1080, 1500, 1720)))
    return b + mv("appear:.15,.06", bub(110, 110, "Bill, come and look!", 40)) + mv("appear:.3,.06", bub(720, 160, "Excuse me a moment.", 40)) + mv("appear:.45,.06", bub(1330, 100, "Something funny...", 40))


# Chapter 6: The Left Wall ----------------------------------------------------------------
def netgun(x, y, s=1, rot=0, hot=0):
    return at(x, y, s, rect(-260, -50, 420, 100, "#59636b", E9) + rect(160, -34, 90, 68, "#23262b", E9) + "".join(circ(-200 + i * 70, 0, 24, "#ffe14a" if i < hot else "#33404a", K) for i in range(5)) + path("M-120 50 L-150 150 H-90 L-60 50z", "#33404a", K), rot)


@still((37, 37), "in", "dust")
def forty_seconds_to_charge_up():
    b = salt(.12) + mv("still", sold(960, 1090, 1.45, 0, GOLD, 1) + ruth(420, 1100, 1.2, GOLD, 1, hat=True) + sold(1560, 1100, 1.15, 3, ICE, -1)) + mv("still", netgun(960, 1000, 1.0, -6, 2)) + mv("blink:1", glow(800, 1010, 60, 50, 1))
    return b + mv("still", tag(1230, 170, "the last net", 56))


def split(d=.08):
    """The place where it goes in two."""
    r = random.Random(6)
    b = rect(0, 0, 1920, 1080, SALT) + "".join(path(f"M{r.randint(-20, 1880)} {r.randint(0, 900)} l{r.randint(60, 150)} {r.randint(-40, 40)} l{r.randint(-40, 30)} {r.randint(40, 90)} z", r.choice(("#e6a7a0", "#cf827f", "#efbcb3"))) for _ in range(40)) + path("M430 900 Q400 500 480 180 Q540 420 560 900z", "#1d0f16", E9) + path("M1060 900 Q1060 330 1400 320 Q1740 330 1740 900z", "#33202b", E9) + path("M0 900 Q960 870 1920 900 V1080 H0z", "#a5605f", E9)
    return b + dim(d)


@still((38, 38), "in", "dust")
def put_your_hand_on_the_left_wall():
    b = split(.12) + mv("still", ruth(860, 1100, 1.15, GOLD, -1, hat=True)) + "".join(mv(f"drift:-90,{i * 6}", path(f"M{1560 + i * 40} {520 + i * 110} q-60 -24 -120 0 t-120 0", "none", 'stroke="#fbe9e0" stroke-width="9" opacity=".6"')) for i in range(3)) + "".join(mv(f"ripple:3,{i}", circ(490, 600, 60, "none", 'stroke="#fdf6dc" stroke-width="7" opacity=".7"')) for i in range(2))
    return b + mv("appear:.35,.1", bub(110, 90, "Ruth. No. Not that way.", 52))


@still((39, 39), "in", "dust")
def thats_you():
    b = salt(.2) + mv("still", sold(1290, 1090, 1.5, 0, GOLD, -1) + ruth(600, 1090, 1.5, GOLD, 1, hat=True) + hand(620, 860, .8, 30, RS, "#3f6a94"))
    return b + mv("appear:.3,.1", bub(1130, 100, "That's you.", 60))


@still((40, 40), "in", "dust")
def mum_mum_mum():
    b = salt(.34, False) + mv("pulse:.05,5", beast(1000, 960, 1.25, sleep=True, legs=False)) + mv("still", glow(960, 700, 800, 380, .35)) + mv("rise:60,4", ell(1420, 800, 90, 30, "#fbe9e0", 'opacity=".4"'))
    return b + "".join(mv(f"appear:{.2 + i * .2:.1f},.08", bub(1390 + i * 140, 400 - i * 120, "mum", 48)) for i in range(3))


@still((41, 41), "in", "dust")
def he_leaned_his_head_on_its_side():
    b = salt(.28, False) + mv("still", beast(1200, 930, 1.2, sleep=True, legs=False)) + mv("still", sold(620, 1090, 1.15, 3, ICE, 1, shut=True, smile=True)) + mv("still", glow(620, 760, 300, 260, .4))
    return b + mv("appear:.45,.1", bub(110, 110, "I told you. Come on, Ruth.", 48))


@still((42, 42), "in", "dust")
def whats_it_holding_its_breath_for():
    b = rect(0, 0, 1920, 1080, "#1d0f16") + path("M0 0 H620 Q560 500 640 1080 H0z", SALT, E9) + path("M1920 0 H1180 Q1260 500 1160 1080 H1920z", SALT2, E9) + mv("drift:60,0", clip(path("M620 0 H1180 Q1260 500 1160 1080 H640 Q560 500 620 0z", "#000"), beast(860, 820, .9))) + mv("still", hand(560, 560, 1.0, -8, RS, "#3f6a94")) + mv("still", pail(1500, 1040, .8))
    return b + mv("appear:.2,.1", bub(1230, 220, "Hold your breath.", 48)) + dim(.05)


@still((43, 43), "in", "dust")
def keep_it_busy():
    b = salt(.25, False) + mv("pulse:.04,2", maw(960, 640, 1.5)) + mv("still", sold(300, 1100, 1.15, 0, GOLD, 1)) + mv("still", netgun(480, 1010, .9, -14, 1))
    return b + mv("appear:.15,.1", bub(1230, 110, "Hello, Ruthie.", 52)) + mv("appear:.5,.1", bub(110, 330, "Forty.", 60))


@still((44, 44), "in", "")
def it_used_all_of_them_to_scream_with():
    b = rect(0, 0, 1920, 1080, "#fbf3e9") + "".join(path(f"M1200 560 L{q} {w} L{q + 120} {w + 60}z", "#f4d9c0") for q, w in ((0, 0), (300, 1080), (900, 1080), (1900, 0), (1880, 900), (700, 0), (1400, 0))) + mv("jitter:7", beast(1300, 960, 1.15, flip=True)) + mv("jitter:4", "".join(path(f"M{620 + i * 170} 330 L{560 + i * 190} 1000", "none", 'stroke="#33505c" stroke-width="9"') for i in range(8)) + "".join(path(f"M{600 - i * 10} {400 + i * 120} H{1860}", "none", 'stroke="#33505c" stroke-width="9"') for i in range(5))) + mv("still", sold(260, 1100, 1.15, 0, INK, 1) + netgun(440, 1000, .85, -6, 5))
    return b


# Chapter 7: What They Found --------------------------------------------------------------
@still((45, 45), "in", "")
def it_isnt_hunger():
    b = rect(0, 0, 1920, 1080, "#5f7a7f") + rect(180, 160, 1240, 780, "#2f6a7a", 'stroke="#c9d3da" stroke-width="30"') + mv("bob:14,6,0", beast(780, 780, .85)) + "".join(mv(f"rise:300,{3 + i * .5},{i * .6}", circ(300 + i * 230, 860, 13, "none", 'stroke="#cfeaf2" stroke-width="6"')) for i in range(5)) + mv("still", rect(180, 160, 1240, 780, "#9fd3ea", 'opacity=".16"') + ilse(1640, 1090, 1.3, ICE, -1))
    return b + rect(0, 960, 1920, 120, "#4a5359", K) + mv("still", tag(230, 110, "no eyes, hardly a heart", 52))


@still((46, 46), "in", "")
def he_never_could_get_off_the_telephone():
    b = lounge(.05) + mv("still", who(620, 1090, 1.45, "#ecc9b3", "#c4beb4", "curly", "#7a5a8a", GOLD, 1, old=True, glasses=True, smile=True, shut=True) + ruth(1200, 1090, 1.35, GOLD, -1, home=True)) + mv("still", boots(1530, 1040, 1.1, "#3a332c") + boots(1760, 1040, .85, "#8a4a2a"))
    return b


@still((47, 47), "in", "")
def she_was_using_ruths_staples():
    b = thall(.05) + mv("still", rect(330, 60, 1260, 700, "#7fb0c8", E9) + path("M420 160 Q600 120 700 200 L760 330 L680 460 L640 620 L560 500 L450 360z", "#c9c08a", K) + path("M940 160 Q1100 110 1290 150 L1500 230 L1450 400 L1290 430 L1200 330 L1130 480 L1180 640 L1060 560 L1000 380 L920 300z", "#c9c08a", K) + "".join(circ(q, w, 14, RED, K) for q, w in ((560, 240), (620, 300), (960, 240), (1010, 210))) + "".join(path(f"M{q} {w + 22} v-24 h30 v24", "none", 'stroke="#14181c" stroke-width="9"') for q, w in ((500, 330), (640, 420), (1090, 300), (1200, 230), (1360, 300), (1080, 460)))) + mv("still", ilse(1640, 1100, 1.25, ICE, -1))
    return b + mv("still", path("M480 460 Q700 700 980 250", "none", 'stroke="#b5302a" stroke-width="6" stroke-dasharray="16 12"'))


@still((48, 48), "in", "")
def she_said_it_in_my_voice():
    b = rect(0, 0, 1920, 1080, "#8a8f84") + "".join(line(f"M{q} 0 V1080", "#7d8278", 11) for q in range(100, 1920, 150)) + rect(760, 120, 420, 230, "#26345f", E9) + rect(60, 800, 760, 90, "#59636b", E9) + rect(1090, 800, 780, 90, "#59636b", E9) + mv("still", ruth(420, 1080, 1.35, GOLD, 1, home=True) + path("M80 1080 Q120 780 330 790 Q420 860 520 790 Q730 780 770 1080z", "#a5503f", E9)) + mv("still", june(1470, 890, 1.35, 4, pose="sit") + path("M1290 890 Q1290 680 1400 660 Q1470 700 1540 660 Q1660 680 1660 890z", "#59636b", E9))
    return b + mv("appear:.45,.1", bub(1130, 150, "Excuse me.", 58))


@still((49, 49), "in", "")
def some_of_them_come_out_like_us():
    b = rect(0, 0, 1920, 1080, "#7f918f") + mv("still", at(280, 60, 1, page(0, 0, 700, 560, at(330, 420, .62, beast(0, 0, .75)) + text(70, 520, "some like it", 52, INK, IT), -3)) + at(1040, 70, 1, page(0, 0, 560, 560, june(280, 440, .85, 4) + text(100, 520, "some like us", 50, INK, IT), 3))) + mv("still", ilse(560, 1100, .78, ICE, 1) + ruth(1360, 1100, .78, GOLD, -1, home=True)) + dim(.04)
    return b


# Chapter 8: June -------------------------------------------------------------------------
def porch(d=.03, night=False):
    b = rect(0, 0, 1920, 1080, "#1f2c4a" if night else "#a9d0e6") + path("M0 700 Q960 660 1920 700 V1080 H0z", "#3f5a3a" if night else "#b5b56a", E9) + rect(1000, 90, 920, 770, "#e6d3a5", E9) + path("M930 110 L1460 -120 L1920 60 V130 H930z", "#a5503f", E9) + rect(1130, 330, 260, 530, "#4a7a6a", E9) + circ(1350, 600, 17, BRASS, K) + rect(1520, 340, 300, 260, "#ffe19a", 'stroke="#fdfbf3" stroke-width="22"') + rect(940, 850, 980, 70, "#a5784f", K)
    return b + dim(d)


@still((50, 50), "in", "")
def youre_allowed_to_pick_me_up():
    b = porch() + mv("still", ed(1240, 1090, 1.4, GOLD, -1) + june(640, 1030, 1.4, 4, pose="up", smile=True) + ruth(240, 1100, 1.2, GOLD, 1, home=True))
    return b + mv("appear:.3,.1", bub(520, 110, "I'm June.", 60))


@still((51, 51), "in", "")
def only_it_was_in_lloyds():
    b = kit(.03) + mv("still", ed(1380, 1090, 1.35, GOLD, -1, smile=True, shut=True) + june(620, 1090, 1.45, 10, smile=True)) + mv("still", rect(0, 900, 1920, 180, "#a5784f", 'filter="url(#wood)"') + line("M0 900 H1920", "#14181c", 9) + at(900, 960, 1.3, path("M-40 0 H40 L26 -46 H-26z", "#fdfbf3", K) + ell(0, -66, 34, 44, "#f0dcc0", K)) + pail(300, 960, .7))
    return b + mv("appear:.25,.1", bub(640, 110, "A fellow rings up the phone company...", 42))


@still((52, 52), "in", "")
def like_having_the_radio_on():
    b = kit(.05) + mv("still", june(960, 1010, 1.5, 10)) + mv("still", rect(0, 900, 1920, 180, "#a5784f", 'filter="url(#wood)"') + line("M0 900 H1920", "#14181c", 9) + at(1200, 980, 1.1, rect(-34, -90, 68, 100, "#e9ece4", K) + rect(-34, -110, 68, 26, "#8b979d", K) + text(-15, -26, "S", 48, INK, BD)))
    fs = lambda i: (arne, bill, lloyd, pete)[i]
    b += "".join(mv(f"pulse:.3,{4 + i}", g(at(q, w, 1, circ(0, -70, 130, "#fdf6dc", 'opacity=".8"') + clip(circ(0, -70, 122, "#000"), fs(i)(0, 90, .52))), 'opacity=".75"')) for i, (q, w) in enumerate(((500, 560), (640, 250), (1330, 270), (1650, 560))))
    return b


@still((53, 53), "in", "")
def just_to_listen():
    b = kit(.08) + mv("still", june(960, 1040, 1.65, 10, pose="reach")) + mv("still", at(1380, 560, 1.0, rect(-110, -150, 220, 300, "#23262b", E9) + circ(0, 40, 70, "#e9ece4", K) + circ(0, 40, 34, "#23262b", K) + rect(-90, -130, 180, 40, "#59636b", K))) + mv("still", handset_(1165, 330, .95, 78) + path("M1190 430 Q1220 640 1300 640", "none", 'stroke="#14181c" stroke-width="13"')) + mv("still", pail(480, 1030, .85))
    return b


@still((54, 54), "in", "")
def there_were_seven():
    b = kit(.14, True) + mv("still", june(420, 1090, 1.45, 18, rim=ICE)) + mv("still", rect(0, 900, 1920, 180, "#a5784f", 'filter="url(#wood)"') + line("M0 900 H1920", "#14181c", 9) + water(780, 1010, 1.35, 7, 118))
    return b + "".join(mv(f"fall:110,{1.4 + i * .3:.1f},{i * .4}", ell(1050, 636, 7, 15, "#9fd3ea")) for i in range(2))


@still((55, 55), "in", "dust")
def they_dont_know_themselves():
    b = tabletop("#7a5a3a") + mv("still", at(260, 160, 1, page(0, 0, 640, 760, circ(320, 330, 190, "#8a6440", K) + path("M140 330 Q200 560 320 520 Q440 560 500 330 Q420 250 320 290 Q220 250 140 330z", "#e0502f", K) + circ(270, 230, 11, INK) + path("M320 250 l50 14 l-50 16z", "#f0a02e", K) + path("M280 520 v70 M350 520 v70", "none", 'stroke="#59402a" stroke-width="11"') + "".join(line(f"M{160 + i * 34} {120 + i % 3 * 22} l50 40", ("#4a7a9a", "#3f8a5a", "#c98a3a")[i % 3], 9) for i in range(9)), -4)))
    return b + mv("still", at(1010, 200, 1, page(0, 0, 700, 640, "".join(text(50, 110 + i * 80, t, 46, "#2f4a8a", IT) for i, t in enumerate(("Eleven, in houses.", "Some ask for the water.", "Some never do.", "They don't know.", "We don't tell them.", "", "Please burn this."))), 3)))


@still((56, 56), "in", "")
def its_all_right_it_isnt_cold():
    b = river(.03, False, False, ice=True) + mv("bob:10,4,0", clip(rect(0, 0, 1920, 850, "#000"), beast(1080, 1010, 1.05, flip=True))) + mv("still", path("M560 850 q100 -26 200 0 t200 0 t200 0 t200 0 t200 0 V880 H560z", "#cfe3ec", K)) + mv("still", bk(330, 1090, 1.05, "#8a5a3a", "#59483a") + bk(640, 1100, .95, "#3f6a94", "#9a5a2a")) + mv("still", shoes(1000, 1030, .8, "#8a3f5a"))
    return b + mv("appear:.4,.12", bub(500, 200, "Mum? It isn't cold.", 56))


@still((57, 57), "in", "")
def there_was_a_horse_in_the_pocket():
    b = river(.12, True, False) + mv("pulse:.2,4", glow(300, 420, 300, 260, .8)) + mv("still", line("M300 760 V400", "#14181c", 19) + rect(262, 330, 76, 90, "#ffe9a8", E9) + path("M250 330 L300 280 L350 330z", "#33404a", K)) + mv("still", at(1180, 880, 2.3, path("M-90 -60 Q-100 -110 -40 -110 H30 Q50 -170 90 -180 L104 -200 L116 -176 Q140 -150 136 -124 L104 -118 Q90 -60 70 -50 Q0 -30 -90 -60z", "#a89a86", K) + "".join(path(f"M{q} -56 L{q - 6} 10 H{q + 20} L{q + 24} -54z", "#a89a86", K) for q in (-80, -48, 20, 52)) + circ(108, -152, 5, INK) + "".join(path(f"M{40 + i * 12} {-140 - i * 11} l-14 10", "none", 'stroke="#59483a" stroke-width="6"') for i in range(4))))
    return b


@still((58, 58), "in", "rain")
def so_what_am_i():
    b = river(.18, True, False) + mv("still", rect(1130, 330, 640, 500, "#6b5a48", E9) + path("M1070 350 L1450 130 L1830 350z", "#33404a", E9) + rect(1230, 440, 440, 300, "#ffe19a", 'stroke="#fdfbf3" stroke-width="22"')) + mv("still", at(1440, 780, .62, beast(0, 0, 1, flip=True, tel=True, open_=False)))
    return b + mv("appear:.35,.1", bub(260, 200, "I like horses. So what am I?", 50))


@still((59, 59), "in", "")
def shes_always_dry():
    b = rect(0, 0, 1920, 1080, "#59707a") + rect(300, 80, 980, 520, "#26345f", 'stroke="#fdfbf3" stroke-width="28"') + mv("still", clip(rect(314, 94, 952, 492, "#000"), beast(700, 560, .7))) + mv("still", who(1450, 1090, 1.4, "#d9a98c", "#23180f", "bob", "#3f5a7a", GOLD, -1, over=rect(-110, -150, 70, 44, "#fdfbf3", K))) + mv("still", rect(0, 900, 1920, 180, "#7a5a3a", 'filter="url(#wood)"') + line("M0 900 H1920", "#14181c", 9) + water(900, 1010, 1.4, 1) + rect(200, 830, 330, 100, "#4a5359", E9) + circ(260, 880, 22, RED, K) + circ(340, 880, 22, "#3f8a5a", K))
    return b


@still((60, 60), "in", "dust")
def shed_learned_it_off_me():
    b = wallw(.32) + mv("still", glow(700, 620, 520, 420, .5)) + mv("still", fbox(1130, 400, 1.0, 6)) + mv("still", june(700, 1000, 1.55, 4, pose="sit") + handset_(815, 560, .9, 74) + path("M840 640 Q980 700 1070 480", "none", 'stroke="#14181c" stroke-width="13"'))
    return b + mv("appear:.35,.1", bub(1010, 830, "...a dog, and a man called Ed", 44))


# Chapter 9: Ten Past Four ----------------------------------------------------------------
@still((61, 61), "in", "")
def four_brass_screws():
    b = kit(.05) + mv("still", rect(0, 820, 1920, 260, "#a5784f", 'filter="url(#wood)"') + line("M0 820 H1920", "#14181c", 9) + pail(520, 960, 1.4, True) + fbox(1080, 830, .8) + at(1430, 960, 1.2, "".join(ell(0, 0, 120 - i * 18, 60 - i * 9, "none", 'stroke="#23262b" stroke-width="11"') for i in range(4))) + "".join(circ(1660 + i % 2 * 90, 900 + i // 2 * 90, 30, BRASS, E9) + line(f"M{1660 + i % 2 * 90} {880 + i // 2 * 90} v40", "#3a2a10", 8) for i in range(4)))
    return b


@still((62, 62), "in", "")
def thats_the_time():
    b = kit(.05) + mv("still", at(-20, 0, 1, clockw(320, 220, 1.0, 4, 0))) + mv("still", ruth(760, 1090, 1.45, GOLD, 1, age=1)) + mv("still", rect(980, 900, 940, 180, "#a5784f", 'filter="url(#wood)"') + line("M980 900 H1920", "#14181c", 9) + recorder(1240, 960, .75) + water(1480, 1010, 1.0, 4, 100, .0) + pail(420, 1060, .8))
    return b + mv("appear:.45,.1", bub(900, 480, "You be nice to people.", 50))


@still((63, 63), "in", "")
def he_couldnt_tell_which_was_which():
    b = river(.05, False) + mv("still", line("M760 1080 V420", "#14181c", 74) + line("M760 1080 V420", "#8a6440", 56) + fbox(760, 560, 1.15) + path("M840 740 Q960 900 1130 860 Q1240 830 1300 900", "none", 'stroke="#14181c" stroke-width="13"') + shoes(420, 1030, 1.0, "#59303a") + at(1010, 1030, 1, path("M-110 0 L-60 -50 L20 -30 L90 -56 L120 6z", "#f4ecd0", K)))
    return b + mv("appear:.3,.08", bub(1130, 210, "ha ha ha", 54)) + mv("appear:.45,.08", bub(1290, 340, "ha ha ha", 54))


# Chapter 10: The Thirty-First Card -------------------------------------------------------
def card(x, y, no, rows, s=1, rot=0):
    return at(x, y, s, rect(8, 12, 640, 330, "#000", 'opacity=".4" filter="url(#b8)"') + rect(0, 0, 640, 330, "#fdfbf3", K) + rect(0, 0, 640, 70, "#e3a59a", K) + text(26, 54, f"No. {no}", 50, INK, BD) + "".join(text(30, 130 + i * 60, t, 44, "#2f3f5a", IT) for i, t in enumerate(rows)), rot)


@still((64, 64), "in", "dust")
def tells_a_joke():
    b = tabletop("#59483a") + mv("still", rect(200, 760, 1520, 330, "#6b7a7f", E9) + rect(860, 880, 200, 60, "#c9d3da", K)) + mv("still", card(160, 130, 4, ("Arne", "gate, 4 a.m."), .95, -3) + card(1120, 110, 12, ("L. Bascombe", "tells a joke"), .95, 3) + card(580, 420, 15, ("R. Dyck", "living", "may be more like this"), 1.15, -1)) + mv("wipe:.4,.6", line("M614 706 H810", RED, 9))
    return b


@still((65, 65), "in", "dust")
def as_if_to_one_person():
    b = tabletop("#4f4238") + mv("still", card(300, 170, 31, ("Living, we think.", "Learned, not taken.", "Tells a story, as if", "to one person."), 1.35, -2)) + mv("still", at(1500, 480, 1, circ(0, 0, 230, "#8b979d", E9) + "".join(at(0, 0, 1, ell(0, -130, 50, 60, "#33404a", K), i * 120) for i in range(3)) + circ(0, 0, 40, "#33404a", K))) + mv("still", water(1530, 1010, 1.7)) + mv("still", listener(1180, 900, 1.1, -20, pencil=False))
    return b


@still((66, 66), "in", "")
def somebody_might_be_learning_them():
    b = rect(0, 0, 1920, 1080, "#26304a") + rect(420, 60, 1080, 760, "#16203f", 'stroke="#c9d3da" stroke-width="30"') + mv("still", clip(rect(435, 75, 1050, 730, "#000"), stars(40, 300, 9) + "".join(rect(460 + i * 180, 300 + i * 53 % 120, 140, 400, "#202c52", K) + "".join(rect(480 + i * 180 + j * 44, 340 + i * 53 % 120 + k * 70, 24, 34, "#ffd98a" if (i + j + k) % 4 == 0 else "#16203f") for j in range(3) for k in range(3)) for i in range(6)) + rect(420, 610, 1080, 220, "#2f5a7a") + "".join(path(f"M{480 + i * 260} {680 + i % 2 * 50} q50 -16 100 0 t100 0", "none", 'stroke="#5f8fae" stroke-width="7"') for i in range(4)))) + line("M960 75 V600", "#c9d3da", 15) + rect(400, 820, 1120, 44, "#c9d3da", K) + rect(0, 940, 1920, 140, "#59483a", K)
    return b + mv("still", water(1130, 1010, 1.4)) + mv("still", at(700, 960, 1.0, bmic(0, 0, 1))) + mv("pulse:.4,5", ell(1250, 720, 150, 30, "#101a30", 'opacity=".9"')) + mv("rise:40,4", circ(1250, 700, 9, "none", 'stroke="#9fd3ea" stroke-width="5"'))
