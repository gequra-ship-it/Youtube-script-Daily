# Scenes for fire on the sandbar: one picture per paragraph.

SH = ("#a8714a", "#dfe3e6")
BH = ("#a8714a", "#e6dfcc")
NH = ("#d9a882", "#a9c3d0")
PH = ("#e6c3a9", "#6b737b")
HH = ("#c79a80", "#4a5564")
MH = ("#a8714a", "#26323f")
AH = ("#b98560", "#c9b58a")


def six(x=520, y=780, s=1.0, body="", **k):
    """Salim, in bed six."""
    return inbed(x, y, s, sali(x, y + 90 * s, 1.0 * s, side=1, **k) + body)


def ticks(x, y, n, c=INK, w=11):
    return "".join(line(f"M{x + i * 34} {y} v70", c, w) for i in range(n))


def shadow(y=600, o=.5):
    return path(f"M-20 {y} Q500 {y - 60} 1100 {y} T1940 {y - 20} V1100 H-20z", "#1a1c26", f'opacity="{o}"')


# ---------------------------------------------------------------- The Man in Bed Six
@still((1, 1), "in", "dust")
def something_came_up_out_of_the_sand():
    b = flat(.1, "dusk", 640) + ST(fsh(1010, 640, .92, -58, 60)) + ST(path("M820 1000 Q960 820 1260 960 Q1400 900 1500 1020 Q1160 1100 820 1000z", "#c9a08a", E9)) + ST(boy(330, 1040, 1.0)) + ST(shadow(980, .3))
    return b + ST(T(110, 90, "It blocked out the sun, and the inspector was gone.", 54)) + AP(.6, T(860, 1030, "It never chased a single one of them.", 50))


@still((2, 2), "in", "")
def navigation_hazards():
    b = base2(.08) + ST(crate(500, 1060, 1.3)) + ST(sheetk(800, 240, ["31 pages", "November 1970", "typed by a nurse"], 1.0, -3, 860, "NAVIGATION HAZARDS", 62)) + ST(ell(1390, 420, 90, 70, "none", 'stroke="#a5703f" stroke-width="13" opacity=".6"')) + ST(hand(700, 700, .9, 60, *HH))
    return b + ST(T(110, 90, "I'd only been sent down there to find the buoy.", 56)) + AP(.6, T(860, 1012, "I turned a crate over and sat on it.", 54))


@still((3, 3), "in", "")
def bed_six_by_the_window():
    b = ward(.04) + six(560, 800) + ST(lockk(1060, 760, 1.0, .35)) + ST(pell(1560, 1110, 1.1)) + ST(rect(1690, 700, 56, 330, "#e6dfcc", E9)) + mv("bob:10,.8", hand(330, 850, .6, 190, *SH))
    return b + ST(T(110, 90, "Salim, fifty-two, in bed six, by the window", 56)) + AP(.6, T(110, 1012, "He wouldn't let anybody wash the sock.", 52))


@still((4, 4), "in", "dust")
def he_was_sulking():
    b = gatew(.03, "day") + ST(cam(1180, 1020, 1.0, body=at(-40, -380, .62, amin(0, 0, 1, side=-1)) + rect(-180, -330, 280, 110, "#a5303f", E9), flip=True)) + ST(yshoe(1180, 830, .6, 10, True)) + ST(donk(620, 1000, .01) + at(700, 1000, .9, "".join(rect(q, -110, 24, 110, "#59504a", E9) for q in (-80, -40, 40, 80)) + path("M-110 -170 Q0 -200 110 -170 L150 -240 Q190 -260 210 -210 L160 -100 H-100z", "#f4efe0", E9) + path("M160 -240 Q130 -300 160 -320 M186 -244 Q180 -300 206 -316", "none", f'stroke="{INK}" stroke-width="13"') + circ(184, -220, 6, INK) + line("M196 -190 l4 40", INK, 9)))
    return b + ST(T(110, 90, "Yusuf Amin, October 1929, nine days on a camel", 54)) + AP(.6, B(230, 230, "Is this all there is?", 58))


@still((5, 5), "in", "")
def a_fountain_indoors():
    b = rect(0, 0, 1920, 1080, "#d9cfe0") + "".join(path(f"M{q} 760 V340 Q{q + 150} 180 {q + 300} 340 V760z", "#f4efe6", E9) for q in (60, 480, 1140, 1560)) + rect(-20, 760, 1960, 360, "#b5a5bd", E9) + dim(.03) + mv("ripple:3", at(960, 900, 1, path("M0 -400 Q-150 -480 -190 -200 M0 -400 Q150 -480 190 -200 M0 -400 Q-70 -500 -90 -220 M0 -400 Q70 -500 90 -220", "none", 'stroke="#8ac9d9" stroke-width="16" stroke-linecap="round"'))) + ST(ell(960, 740, 260, 50, "#8ac9d9", E9) + path("M700 740 Q760 860 900 860 L880 960 H1040 L1020 860 Q1160 860 1220 740 Q960 840 700 740z", "#ffffff", E9)) + ST(amin(420, 1110, 1.15, side=1)) + ST(sheetk(1330, 560, ["Find: water boys", "Pay: none"], .72, 4, 720, "MINISTRY", 58))
    return b + ST(T(110, 90, "He was hoping to marry a judge's daughter.", 58)) + AP(.6, T(860, 1030, "There was no money in water boys.", 54))


@still((6, 6), "in", "")
def wed_been_a_pearling_town():
    b = beachb(.03) + ST(at(960, 1000, 1, path("M-250 0 Q-240 -110 -40 -130 Q170 -130 250 -20 Q160 60 -20 60 Q-200 60 -250 0z", "#a5a08a", E9) + path("M-190 -10 Q-100 -80 40 -80 Q160 -70 200 -14 Q80 30 -20 30 Q-150 30 -190 -10z", "#f0e6ee", K) + circ(20, -24, 34, "#fffdf8", K)))
    return b + ST(T(110, 90, "eleven boats, with their seams opening up", 58)) + AP(.6, T(420, 235, "They were growing pearls in Japan, like beans.", 52))


@still((7, 7), "in", "")
def what_i_did_was_count():
    b = flat(.06, "night", 620) + ST(zayd(1380, 1110, 1.2, side=1)) + ST(boy(560, 1050, 1.25)) + mv("wipe:0,12", ticks(130, 940, 7, "#dfe3e6"))
    return b + ST(T(110, 90, "Zayd would watch the stars and I'd count the steps.", 52)) + AP(.6, T(860, 235, "never out by more than ten", 56))


@still((8, 8), "in", "dust")
def the_donkey_came_home():
    b = gatew(.03, "dusk") + ST(donk(760, 1010, 1.15, True)) + ST("".join(path(f"M{q} 640 q50 -30 100 0 q20 60 -10 110 h-80 q-30 -50 -10 -110z", "#6b4a2f", E9) for q in (660, 780, 860))) + ST(lstone(1380, 600, .0001) + at(1390, 640, 1.2, path("M-34 34 Q-46 -36 4 -36 Q54 -36 42 34", "none", f'stroke="{INK}" stroke-width="22" stroke-linecap="round"') + path("M-34 34 Q-46 -36 4 -36 Q54 -36 42 34", "none", 'stroke="#8a4a26" stroke-width="12" stroke-linecap="round"')))
    return b + ST(T(110, 90, "Faraj, and two other lads, for water", 58)) + AP(.6, T(560, 235, "He took his nose clip everywhere. It was from her.", 50))


# ---------------------------------------------------------------- Things That Shine
@still((9, 9), "in", "")
def he_held_up_his_hand_and_closed_it():
    b = lunchr(.04) + ST(mubk(1300, 1110, 1.25, side=-1)) + ST(amin(440, 1110, 1.1, side=1)) + ST(ell(880, 940, 240, 64, "#e6dfcc", E9) + path("M690 930 Q720 830 880 820 Q1050 830 1070 930 Q880 990 690 930z", "#a5653f", E9)) + ST("".join(at(620 + i * 96, 330, .5, rect(-26, -100, 52, 100, "#8a8a5f", K) + circ(0, -130, 32, SKB, K) + line("M34 -20 V-190", INK, 12)) for i in range(6)))
    return b + ST(T(110, 90, "Captain Mubarak. The boats had been his.", 58)) + AP(.6, T(560, 1030, "six men with rifles, off in a line", 54))


@still((10, 10), "in", "dust")
def seven_pairs_of_sandals():
    b = flat(.03, "day", 480, True) + ST(cam(380, 760, .62, "#c99a5f", 0) + cam(960, 730, .58, "#b5865a", 0, flip=True) + cam(1520, 770, .62, "#d9b07a", 0)) + ST("".join(sandp(260 + i * 236, 940, 1.1) for i in range(7)))
    return b + ST(T(110, 90, "as if they'd been left outside a door", 60)) + AP(.6, B(1000, 200, "It sounds like bandits to me.", 50))


@still((11, 11), "in", "")
def everybodys_teeth():
    b = lunchr(.2, True) + ST(mubk(420, 1110, 1.15, side=1, smile=True) + ghan(960, 1130, 1.0, smile=True) + amin(1500, 1110, 1.15, side=-1, smile=True)) + ST(at(960, 1110, 1, rect(-150, -90, 300, 130, "#7a4a2a", E9) + path("M-150 -90 L-120 -230 H120 L150 -90z", "#59351d", E9))) + mv("flicker:.15", lstone(960, 990, .7))
    return b + ST(T(110, 90, "He had the shutters closed, in the middle of the day.", 50)) + AP(.6, B(960, 200, "What stones?", 60))


@still((12, 12), "in", "")
def we_called_it_a_lamp_stone():
    b = rect(0, 0, 1920, 1080, "#2a231e") + ST(rect(-20, 830, 1960, 300, "#4a3526", E9)) + mv("pulse:.22,5", lstone(960, 560, 2.4)) + ST(book(180, 560, ["You could", "read by it."], .7, -5, "", 740, 78)) + ST(ell(1560, 860, 74, 100, "#f4efe0", E9)) + ST(text(1480, 1016, "an egg", 46, "#e6dfcc", IT))
    return b + ST(T(110, 90, "a light in it that didn't come from anywhere", 58)) + AP(.6, T(860, 1030, "One of those would buy a street.", 54))


@still((13, 13), "in", "")
def a_gap_with_no_dust_in_it():
    b = rect(0, 0, 1920, 1080, "#3f4744") + rect(-20, 760, 1960, 40, "#7a828a", E9) + dim(.05) + ST("".join(rect(100 + i * 118, 300 + i % 3 * 24, 100, 460 - i % 3 * 24, ("#a58a5f", "#8a9a94", "#b5a078", "#7a6a5a")[i % 4], E9) + rect(116 + i * 118, 420, 68, 90, "#f4efe0", K) for i in range(15) if i not in (8,))) + ST(path("M1046 756 H1160", "none", 'stroke="#d9e0dc" stroke-width="16"') + "".join(ell(150 + i * 90, 752, 40, 8, "#b5b0a5") for i in range(20) if not 9 < i < 12)) + ST(hand(1250, 900, .9, -30, *HH, True)) + ST(torch(700, 940, .9, 20))
    return b + ST(T(110, 90, "I looked under stones, and glow, and salt.", 58)) + AP(.6, T(420, 235, "a gap, four inches wide, with no dust in it", 54))


@still((14, 14), "in", "")
def a_light_under_the_inner_door():
    b = rect(0, 0, 1920, 1080, "#4a3a2e") + rect(-20, 900, 1960, 220, "#33281f", E9) + dim(.1) + ST(rect(1080, 240, 420, 660, "#6b4a2f", E9) + "".join(line(f"M{1180 + i * 110} 250 V890", INK, 7) for i in range(3)) + rect(1100, 560, 50, 90, "#d9a53f", E9)) + mv("flicker:.2", path("M1086 896 H1494 L1640 1060 H920z", "#ffe08a", 'opacity=".6"') + line("M1090 894 H1490", "#fff3b5", 16)) + ST("".join(jarb(220 + i * 190, 960, .8, False) for i in range(3))) + ST(boy(860, 1040, 1.05))
    return b + ST(T(110, 90, "Nine, said the captain, and all nine to the palace.", 54)) + AP(.6, T(420, 235, "There'd been a light under the inner door.", 54))


@still((15, 15), "in", "")
def to_see_how_deep_it_went():
    b = lunchr(.05) + ST(at(960, 1090, 1, path("M-420 40 Q-440 -560 -200 -640 H200 Q440 -560 420 40z", "#c9b58a", E9) + path("M-120 -640 L0 -420 L120 -640", "#fffaf0", E9) + line("M0 -420 V40", INK, 9) + "".join(rect(q, p, 220, 190, "#d9c79a", E9) + line(f"M{q} {p + 44} h220", INK, 7) for q, p in ((-330, -400), (110, -400), (-330, -140), (110, -140))))) + ST(hand(1370, 700, .95, -76, *AH, True)) + ST(rect(1070, 760, 220, 146, "#d9c79a", E9))
    return b + ST(T(110, 90, "his whole fist, down inside one", 60)) + AP(.6, T(420, 235, "I thought it must be for his notebook.", 56))


# ---------------------------------------------------------------- What the Old Man Said at the Wall
@still((16, 16), "in", "")
def theres_a_shelf_by_our_gate():
    b = gatew(.08, "night", True) + ST(amin(560, 1110, 1.1, side=1)) + ST(bash(1120, 1110, 1.1, side=-1)) + ST(stickk(900, 1090, 1.0)) + ST(circ(700, 760, 9, "#ff8a4a") + rect(664, 754, 34, 12, "#f4efe0", K))
    return b + ST(T(110, 90, "It was old Bashir, with a stick.", 60)) + AP(.6, B(560, 220, "Is it you that's going out to the fish?", 52))


@still((17, 17), "in", "")
def empty_yourself_out_first():
    b = gatew(.12, "night", False, False) + ST(rect(260, 620, 1300, 70, "#8a8374", E9) + path("M700 620 Q900 660 1120 620", "none", f'stroke="{INK}" stroke-width="10"') + rect(360, 690, 90, 430, "#a59a80", E9) + rect(1360, 690, 90, 430, "#a59a80", E9)) + ST(hand(520, 470, .9, 90, "#9a6540", "#59707a")) + ST(at(1120, 600, 1, path("M-60 -120 H60 L46 0 H-46z", "#c96a3f", E9), 0)) + ST(path("M1240 520 Q1300 640 1290 900", "none", 'stroke="#8ac9d9" stroke-width="16" stroke-linecap="round"') + ell(1290, 930, 120, 22, "#59808a", K))
    return b + ST(T(110, 90, "Whatever it is you're after, leave it here.", 58)) + AP(.6, T(860, 1012, "If you take it with you, he'll smell it.", 54))


@still((18, 18), "in", "")
def bashir_went_down_on_his_back():
    b = gatew(.1, "night") + ST(mubk(480, 1110, 1.2, side=1)) + ST(hand(860, 930, 1.0, 88, *MH)) + ST(at(1330, 1010, 1, limb("M-40 -30 Q120 -60 260 -20", "#59707a", 110) + limb("M240 -20 Q340 -90 420 0 M240 0 Q330 40 430 40", "#7a6b50", 46) + limb("M-40 -40 Q-60 -160 40 -190", "#59707a", 44) + circ(-130, -40, 74, "#9a6540", E9) + path("M-196 -70 Q-220 -40 -190 10 L-150 -100z", "#5a94a5", E9) + circ(-120, -56, 7, INK) + path("M-104 -20 q-20 16 -34 6", "none", f'stroke="{INK}" stroke-width="8"'))) + ST(stickk(1000, 1010, .8, 86))
    return b + ST(T(110, 90, "I'd never seen him move fast before.", 58)) + AP(.6, B(760, 330, "This one's cracked.", 56))


@still((19, 19), "in", "")
def look_at_that_salim():
    b = rect(0, 0, 1920, 1080, "#0f1629") + stars(170, 900, 3) + ST(path("M-20 1100 V860 H1940 V1100z", "#3f382f", E9)) + ST(at(860, 950, 1.1, limb("M-40 -30 Q160 -60 320 -20", "#59707a", 110) + limb("M300 -20 Q460 10 600 0", "#7a6b50", 46) + circ(-130, -40, 74, "#9a6540", E9) + path("M-196 -70 Q-220 -40 -190 10 L-150 -100z", "#5a94a5", E9) + circ(-120, -56, 7, INK) + path("M-104 -24 q-20 6 -34 -10", "none", f'stroke="{INK}" stroke-width="8"'))) + ST(boy(300, 1050, .9)) + ST(stickk(420, 1050, .7))
    return b + ST(T(110, 90, "He was still lying there, looking up.", 58)) + AP(.6, B(420, 330, "You don't get stars like that lying on your front.", 46))


@still((20, 20), "in", "")
def dont_stop():
    b = gatew(.14, "night") + ST(bash(1440, 1110, 1.2, side=-1)) + ST(boy(420, 1060, 1.25)) + ST(hand(800, 880, .9, 74, *BH) + hand(1090, 900, .9, -76, "#9a6540", "#59707a", True))
    return b + ST(T(110, 90, "Don't start being a person until you're home.", 56)) + AP(.6, T(420, 1012, "When he stopped tapping, that sock got brighter.", 50))


@still((21, 21), "in", "dust")
def he_had_asked_for_that_bed():
    b = yardh(.03, "white", True, False) + ST(nurs(1380, 1110, 1.15, side=-1))
    return b + ST(T(110, 90, "a wall you could have stepped over, and then the Flat", 50)) + AP(.6, T(860, 235, "She had thought it was for the view.", 54))


# ---------------------------------------------------------------- A Bank That Wasn't There
@still((22, 22), "in", "dust")
def i_started_from_one():
    b = gatew(.05, "dawn") + ST(cam(240, 1040, .72, "#c99a5f", 1) + cam(1680, 1040, .72, "#b5865a", 1, flip=True)) + ST(boy(1120, 1040, 1.1, "reach")) + ST(at(1290, 560, .9, path("M-40 -60 H40 L30 40 H-30z", "#c96a3f", E9), 110)) + ST(path("M1300 610 Q1320 700 1310 1000", "none", 'stroke="#8ac9d9" stroke-width="13" stroke-linecap="round"') + ell(1310, 1010, 80, 16, "#8a9a94", K))
    return b + ST(T(110, 90, "Three of the camels had empty baskets on.", 58)) + AP(.6, T(420, 235, "I tipped it out, there by the gate.", 56))


@still((23, 23), "in", "dust")
def standing_in_it_on_their_heads():
    b = flat(.0, "white", 520, True) + ST(zayd(1500, 1110, 1.05, side=-1, shut=True)) + ST(amin(560, 1110, 1.2, side=1)) + ST(hand(740, 690, .75, 200, *AH))
    return b + ST(T(110, 90, "You go blind out there, very gently.", 60)) + AP(.6, T(860, 235, "He looked for longer than you'd look at nothing.", 48))


@still((24, 24), "in", "dust")
def is_it_near_here_that_you_find_them():
    b = flat(.02, "day", 520) + ST("".join(sandp(700 + i * 110, 900, .7) for i in range(4))) + ST(amin(400, 1110, 1.15, side=1)) + ST(ghan(1480, 1110, 1.1)) + ST(cam(1040, 780, .55, "#c99a5f", 1))
    return b + ST(T(110, 90, "He walked round it once.", 60)) + AP(.6, B(560, 230, "And the stones, is it near here?", 54))


@still((25, 25), "in", "dust")
def zayd_said_that_it_was_new():
    b = flat(.01, "white", 520) + ST(bankd(1080, 860, 1500, 330)) + ST(zayd(360, 1110, 1.1, side=1)) + ST(cam(1600, 1040, .7, "#c99a5f", 1, True))
    return b + ST(T(110, 90, "eleven thousand four hundred from the gate", 58)) + AP(.5, B(560, 220, "It's new.", 56)) + AP(.75, B(1080, 300, "Wind.", 56))


@still((26, 26), "in", "dust")
def dont_light_a_fire_on_it():
    b = flat(.02, "white", 460) + ST(bankd(960, 960, 1900, 460)) + ST(fire5(960, 700, .9)) + ST(at(960, 610, .9, path("M-60 0 L-46 -120 H46 L60 0z M50 -90 Q110 -110 100 -40", "#59626b", E9) + line("M-40 -124 H40", INK, 14))) + ST(ghan(1480, 1130, 1.0)) + ST(boy(420, 1060, 1.0, "sit"))
    return b + ST(T(110, 90, "a sandbar that isn't on the chart", 60)) + AP(.6, T(420, 1012, "It was warm on the shady side as well.", 54))


@still((27, 27), "in", "dust")
def it_rose_about_the_width_of_a_hand():
    b = flat(.02, "white", 460) + mv("bob:16,9", bankd(960, 960, 1800, 460) + fire5(1240, 660, .6) + at(1240, 600, .6, path("M-60 0 L-46 -120 H46 L60 0z", "#59626b", E9))) + ST(path("M-20 940 Q960 1000 1940 940 V1100 H-20z", "#ded8c8", E9)) + ST(hand(640, 760, 1.0, 30, *BH)) + ST(line("M1700 560 V760 M1670 600 L1700 556 L1730 600 M1670 720 L1700 764 L1730 720", RD, 13))
    return b + ST(T(110, 90, "At nine hundred it came up.", 62)) + AP(.6, T(860, 1030, "It was nine hundred the second time, too.", 52))


@still((28, 28), "in", "dust")
def wheres_the_inspector():
    b = flat(.04, "white", 480) + ST(bankd(1500, 900, 1400, 380)) + ST(zayd(1180, 1110, 1.15, side=-1)) + ST(boy(620, 1060, 1.1))
    return b + ST(T(110, 90, "If it's your trade, you'd know a breath.", 58)) + AP(.35, B(420, 250, "How long between?", 54)) + AP(.65, B(1080, 390, "Get your sandals. Slowly.", 50))


# ---------------------------------------------------------------- Pockets
@still((29, 29), "in", "dust")
def brighter_than_the_sun():
    b = flat(.03, "white", 540) + mv("pulse:.22,4", at(1380, 780, 1.0, pile(0, 0))) + ST(amin(420, 1110, 1.2, side=1, smile=True)) + ST(hand(640, 740, .75, 185, *AH))
    return b + ST(T(110, 90, "hundreds of them, and gold with it", 60)) + AP(.6, T(420, 235, "He rubbed his eyes, like a man in a play.", 54))


@still((30, 30), "in", "dust")
def then_he_ran():
    run = at(1180, 985, 1.15, limb("M-10 -190 Q-70 -110 -130 -60 M10 -190 Q70 -120 40 -10", "#a5946b", 40) + path("M-60 -400 Q0 -430 60 -400 L70 -180 H-70z", "#c9b58a", E9) + limb("M50 -370 Q130 -340 190 -390 M-50 -370 Q-110 -310 -80 -250", "#c9b58a", 34) + circ(10, -460, 54, "#b98560", E9) + path("M-40 -490 L-30 -550 H50 L60 -490z", "#a5302f", E9) + circ(34, -466, 6, INK) + path("M20 -440 q20 12 34 0", "none", f'stroke="{INK}" stroke-width="7"'))
    b = flat(.02, "white", 540) + ST(run) + ST(yshoe(1236, 975, .5) + yshoe(620, 930, 1.1, -16)) + ST(glow(1860, 760, 420, 360, .9, "warm")) + ST("".join(line(f"M{880 - i * 90} {560 + i * 70} h-160", "#b5ae9c", 9) for i in range(4)))
    return b + ST(T(110, 90, "He said he was just going to stretch his legs.", 56)) + AP(.6, T(420, 235, "I never saw anybody so happy.", 58))


@still((31, 31), "in", "dust")
def and_it_was_sand():
    b = flat(.02, "white", 540) + ST(amin(960, 1080, 1.35, stuffed=True, smile=True)) + ST(path("M400 1100 Q700 900 960 930 Q1240 900 1540 1100z", "#e6d2a0", E9)) + mv("fall:170,2", "".join(ell(700 + i * 56, 820 + i % 3 * 26, 8, 14, "#d9bd80") for i in range(11))) + ST(hand(690, 950, .85, 50, *AH) + hand(1240, 950, .85, -50, *AH, True))
    return b + ST(T(110, 90, "He did the big pockets, and then the small ones.", 54)) + AP(.6, T(860, 235, "And it was sand. That's all it was.", 58))


@still((32, 32), "in", "dust")
def it_wasnt_there():
    b = flat(.04, "white", 500) + ST(mubk(960, 900, .62, side=1) + ghan(1220, 900, .62)) + ST(path("M640 1100 Q820 880 1100 910 Q1400 890 1560 1100z", "#e6d2a0", E9)) + ST(at(1600, 900, .55, path("M-60 -10 Q-80 -200 0 -210 Q80 -200 60 -10z", "#c9b58a", E9) + circ(0, -260, 54, "#b98560", E9) + path("M-46 -290 L-36 -350 H36 L46 -290z", "#a5302f", E9))) + ST(zayd(300, 1110, 1.1, side=1)) + ST(boy(560, 1070, 1.0)) + mv("jitter:5", at(860, 1060, .9, path("M-60 0 L-46 -120 H46 L60 0z M50 -90 Q110 -110 100 -40", "#59626b", E9)))
    return b + ST(T(110, 90, "The coffee pot had begun to rattle.", 60)) + AP(.6, T(560, 235, "The bank wasn't on my back anymore.", 56))


@still((33, 33), "in", "dust")
def it_had_him_in_its_mouth():
    b = flat(.12, "dusk", 700) + ST(fsh(1100, 520, 1.12, 34, 90)) + ST(at(1560, 960, .75, path("M-60 -10 Q-80 -200 0 -210 Q80 -200 60 -10z", "#c9b58a", E9) + circ(0, -260, 54, "#b98560", E9) + path("M-46 -290 L-36 -350 H36 L46 -290z", "#a5302f", E9))) + mv("fall:260,2.4", "".join(ell(520 + (i * 131) % 1100, 760 + i % 4 * 30, 8, 18, "#c9a08a") for i in range(16)))
    return b + ST(T(110, 90, "First it was the shadow.", 62)) + AP(.6, T(110, 1012, "He was looking up as well, and he was smiling.", 52))


@still((34, 34), "in", "dust")
def it_was_a_fish():
    b = flat(.05, "dusk", 700) + ST(fsh(960, 640, 1.18, -4, 26)) + ST(path("M-20 960 Q960 900 1940 960 V1100 H-20z", "#c9a08a", E9))
    return b + ST(T(110, 90, "I know fish, Salim said.", 62)) + AP(.6, T(860, 1030, "And it had two arms, with elbows.", 56))


@still((35, 35), "in", "dust")
def ghanim_was_in_front():
    runner = lambda x, y, s, c, h, sk, fat: at(x, y, s, limb("M-10 -190 Q-70 -110 -130 -60 M10 -190 Q70 -120 40 -10", "#6b5a45", 44) + path(f"M{-60 - fat} -400 Q0 -440 {60 + fat} -400 L{76 + fat} -180 H{-76 - fat}z", c, E9) + limb("M50 -370 Q130 -340 180 -400 M-50 -370 Q-120 -310 -90 -250", c, 38) + circ(10, -470, 58, sk, E9) + path("M-54 -490 Q-60 -560 10 -566 Q80 -560 72 -490 Q10 -520 -54 -490z", h, E9) + circ(38, -472, 7, INK) + ell(46, -436, 12, 16, INK))
    b = flat(.06, "dusk", 620) + ST(fsh(420, 640, .55, 20, 40)) + ST(path("M-20 880 Q400 780 860 890 V1000 H-20z", "#c9a08a", E9)) + ST(runner(920, 1000, 1.15, "#26323f", "#fbf6e8", "#a8714a", 34) + runner(1420, 1010, 1.25, "#8a8a5f", "#a5503f", "#9a6540", 0))
    return b + ST(T(110, 90, "Then they turned round, and they ran.", 60)) + AP(.6, T(860, 235, "He'd have made it to the camels.", 56))


@still((36, 36), "in", "dust")
def he_put_out_his_foot():
    b = flat(.1, "dusk", 480) + ST(limb("M-60 520 Q340 640 700 860", "#26323f", 170) + at(760, 900, 1.5, path("M-120 -40 Q-60 -80 20 -60 Q110 -40 130 0 H-120z", "#a5503f", E9))) + ST(limb("M1940 560 Q1500 600 1160 800", "#8a8a5f", 130) + at(1080, 880, 1.5, path("M130 -40 Q60 -90 -20 -60 Q-110 -30 -130 10 H130z", "#6b4a2f", E9))) + ST(line("M920 690 l40 -70 M980 700 l80 -50 M860 700 l-20 -80", RD, 15))
    return b + ST(T(110, 90, "It was a small thing.", 64)) + AP(.6, T(420, 235, "He'd worked for him for eleven years.", 58))


# ---------------------------------------------------------------- What Bashir's Father Kept in a Jar
@still((37, 37), "in", "dust")
def the_wrong_order():
    b = flat(.05, "dusk", 540) + ST(cam(1560, 700, .42, "#c99a5f", 2, body=at(-40, -400, .4, mubk(0, 0, 1)))) + ST(zayd(1080, 1110, 1.05, side=1)) + ST(boy(700, 1060, 1.1)) + mv("pulse:.6,4", at(200, 760, 1, path("M-60 0 Q-70 -200 0 -230 Q70 -200 60 0z M0 -300 a44 44 0 1 0 1 0", "#f4e6d0", 'opacity=".5"') + path("M90 -240 h130 v130 h-130z", "#ffffff", 'opacity=".5"')))
    return b + ST(T(110, 90, "I kept seeing something, off on the left side.", 56)) + AP(.6, T(860, 235, "I wasn't going to look at it.", 58))


@still((38, 38), "in", "")
def youve_been_looked_at():
    b = fishm(.05) + ST(bash(1360, 1040, 1.2, side=-1)) + ST(netk(1360, 1050, 1.6)) + ST(mubk(700, 1240, 1.15, side=1)) + ST(boy(240, 1060, 1.0))
    return b + ST(T(110, 90, "in front of a man he'd spat on the night before", 54)) + AP(.6, B(560, 250, "Well, now you're asking.", 56))


@still((39, 39), "in", "dust")
def you_had_to_say_it_out_loud():
    b = gatew(.03, "dawn") + ST(kid(300, 1040, .95, "stand", hair="#1a1512", top="#a5765f", legs="#c9b58a", skin=SKB) + kid(560, 1040, .85, "stand", hair="#1a1512", top="#8a9a6b", legs="#c9b58a", skin=SKB)) + ST(kid(1060, 1040, 1.0, "reach", hair="#1a1512", top="#5f8a9a", legs="#c9b58a", skin=SKB)) + ST(at(1380, 690, 1, path("M-40 -60 H40 L30 0 H-30z", "#c96a3f", E9))) + AP(.3, B(130, 380, "I want a knife.", 50)) + AP(.5, B(760, 300, "I want my sister's bread.", 50))
    return b + ST(T(110, 90, "It isn't magic. It's so you'd know what it was.", 56))


@still((40, 40), "in", "dust")
def hes_blind_on_top():
    b = rect(0, 0, 1920, 1080, "#e9e6dc") + rect(-20, 330, 1960, 780, "#a98a58", E9) + "".join(ell((i * 263) % 1900, 420 + (i * 151) % 620, 40, 12, "#94774a") for i in range(26)) + dim(.05) + ST(fsh(960, 800, .92, 0, 14)) + ST(at(560, 340, .28, amin(0, -200, 1)) + at(560, 332, 1, "")) + mv("pulse:.7,3", at(1500, 330, .5, pile(0, 0))) + ST("".join(path(f"M{1330 + i * 40} {620 - i * 70} q30 -20 10 -60", "none", 'stroke="#ffe08a" stroke-width="13" stroke-linecap="round"') for i in range(4)))
    return b + ST(T(110, 90, "He can tell when there's a big want in you.", 56)) + AP(.6, T(860, 1030, "You all go to him.", 62))


@still((41, 41), "in", "")
def like_a_fly_in_honey():
    b = fishm(.14) + ST(jarb(560, 940, 1.6)) + mv("pulse:.22,4", lstone(1180, 560, 2.0, "bell")) + ST(hand(1400, 760, .95, -52, "#9a6540", "#59707a", True))
    return b + ST(T(110, 90, "a tiny little copper bell, right in the middle", 58)) + AP(.6, T(110, 1030, "My father showed me this, every night.", 52))


@still((42, 42), "in", "")
def thats_rashid():
    b = rect(0, 0, 1920, 1080, "#2a231e") + ST(lstone(960, 560, 3.0, "bell")) + ST(at(960, 560, 1, circ(0, -300, .01, INK))) + mv("pulse:.35,4", at(960, 1000, .8, path("M-74 -180 Q-84 -330 -30 -338 H30 Q84 -330 74 -180 L60 0 H-60z M0 -480 a72 72 0 1 0 1 0", "#a5793f", 'opacity=".5"')))
    return b + ST(T(110, 90, "a boy of nine who'd lost a goat", 60)) + AP(.55, B(80, 330, "That's not a jewel.", 54)) + AP(.75, B(1300, 760, "That's Rashid.", 60))


@still((43, 43), "in", "")
def i_read_the_fire_drill():
    b = rect(0, 0, 1920, 1080, "#6b7a74") + rect(-20, 900, 1960, 220, "#4a524e", E9) + dim(.05) + ST(rect(360, 190, 900, 620, "#b58a5a", E9)) + ST(sheetk(430, 240, ["1. Leave everything.", "2. Walk.", "3. Do not go back", "   for anything."], .8, -1, 900, "FIRE DRILL", 62)) + ST(host(1560, 1120, 1.2, side=-1))
    return b + ST(T(110, 90, "I went and stood in the corridor.", 60)) + AP(.6, T(130, 1012, "How much does a big one weigh, Pell had asked.", 50))


@still((44, 44), "in", "")
def he_ran_out_of_fingers():
    b = fishm(.08) + ST(mubk(700, 1110, 1.3, side=1)) + ST(bash(1330, 1110, 1.2, side=-1)) + ST(hand(420, 700, .85, 10, *MH) + hand(960, 740, .85, -8, *MH, True))
    return b + ST(T(110, 90, "He'd gone a very bad color.", 60)) + AP(.6, T(560, 235, "The captain ran.", 64))


# ---------------------------------------------------------------- The Gate
@still((45, 45), "in", "")
def there_were_forty_in_all():
    b = storer(.12) + ST(mubk(700, 1130, 1.1, side=1)) + ST(redb(1180, 940, .8, 12)) + ST("".join(at(q, p, 1, rect(-60, -80, 120, 160, "#f4efe0", K) + "".join(line(f"M{-40 + i * 18} -30 v50", INK, 6) for i in range(5)), r_) for q, p, r_ in ((1420, 930, 30), (1560, 860, -20), (1000, 1010, 60)))) + ST(boy(1760, 1060, .9))
    return b + ST(T(110, 90, "nine for the palace, and forty in all", 60))


@still((46, 46), "in", "")
def all_i_wanted_was_a_piece_of_paper():
    b = storer(.2, 20) + ST(sheetk(860, 230, ["It was bandits.", "It is dealt with.", "All clear.", "Signed: ________"], .95, 3, 900, "REPORT", 64)) + ST(circ(1590, 760, 74, "#a5302f", E9) + text(1552, 780, "SEAL", 32, "#f0c97a", BD)) + ST(mubk(440, 1120, 1.25, side=1))
    return b + ST(T(110, 90, "He had the form ready.", 62)) + AP(.6, T(860, 1012, "It was already filled in.", 60))


@still((47, 47), "in", "")
def the_animal_had_been_removed():
    b = desk_(960, 420) + dim(.08) + ST(sheetk(480, 210, ["The matter has been", "looked into.", "The animal has been", "removed.", "", "A. Pell          x"], 1.0, -2, 960, "FOUNDATION", 60)) + ST(penk_(1500, 720, 1.0, 130)) + ST(hand(1560, 860, .9, -50, *HH, True))
    return b + ST(T(110, 90, "I used to get it every couple of years.", 58)) + AP(.6, T(130, 1030, "dated the day before he ever sat by that bed", 50))


@still((48, 48), "in", "")
def off_to_say_his_prayers():
    b = gatew(.1, "dusk") + ST(cam(700, 1050, 1.0, "#c99a5f", 2, body=at(-40, -400, .62, chest(0, 0)))) + ST(mubk(260, 1110, 1.0, side=1)) + ST(bash(1440, 1110, 1.0, side=-1)) + ST(netk(1600, 1060, .8)) + ST(boy(1180, 1060, .9))
    return b + ST(T(110, 90, "thirty-one stones, rolled up in his wives' shawls", 54)) + AP(.6, T(860, 235, "The shelf was bare.", 60))


@still((49, 49), "in", "")
def just_put_it_down():
    b = gatew(.1, "dusk") + ST(mubk(640, 1110, 1.2, side=1)) + ST(chest(640, 1100, .85)) + ST(bash(1700, 1110, 1.05, side=-1)) + AP(.3, B(860, 210, "Just put it down, and say what it is.", 48)) + AP(.7, B(110, 330, "You'd like that, wouldn't you.", 48))
    return b + ST(T(110, 90, "I honestly think that he might have.", 58))


@still((50, 50), "in", "dust")
def nine_steps_out():
    b = flat(.12, "dusk", 480) + ST(shadow(760, .55)) + ST(cam(420, 960, .8, "#c99a5f", 2, True)) + ST(mubk(1080, 1080, 1.15, side=-1)) + ST(chest(1080, 1090, .8)) + ST(ell(1080, 610, .1, .1, INK))
    return b + ST(T(110, 90, "It had never come that close before.", 60)) + AP(.6, T(860, 235, "And the gate jumped on its hinge.", 56))


@still((51, 51), "in", "dust")
def he_held_on_tighter():
    b = flat(.16, "dusk", 640) + ST(ffront(960, 1040, 1.0)) + ST(at(960, 1090, .46, path("M-180 200 Q-230 -40 -120 -160 H120 Q230 -40 180 200z", "#26323f", E9) + circ(0, -260, 110, "#fbf6e8", E9) + path("M-100 -290 Q0 -380 100 -290 M-104 -250 Q0 -330 104 -250", "none", 'stroke="#c9c0a5" stroke-width="13"') + limb("M-130 -100 Q-240 -30 -120 60 M130 -100 Q240 -30 120 60", "#26323f", 60))) + mv("fall:300,2.6", "".join(ell(330 + (i * 173) % 1280, 420 + i % 4 * 60, 8, 22, "#d9b07a") for i in range(16)))
    return b + ST(T(110, 90, "He could have dropped it. He'd got time.", 56))


@still((52, 52), "in", "")
def dont_want_anything_until_you_die():
    b = gatew(.12, "dusk") + ST(at(1380, 686, 1, path("M-110 -10 Q-120 -50 -40 -54 Q70 -50 120 -10z", "#d9a53f", E9) + path("M20 -46 Q70 -60 118 -14", "none", f'stroke="{INK}" stroke-width="7"'))) + ST(bash(700, 1110, 1.25, side=1)) + ST(boy(1080, 1060, 1.05))
    return b + ST(T(110, 90, "He picked up the captain's slipper.", 58)) + AP(.6, B(860, 220, "He's tasted you now, captain.", 54))


# ---------------------------------------------------------------- A Sandstorm
@still((53, 53), "in", "")
def i_said_that_it_was_a_storm():
    b = lunchr(.05) + ST(grayk(1100, 1090, 1.2) + folk(3, 1600, 1110, 1.0, side=-1)) + ST(boy(380, 1060, 1.15)) + ST(at(380, 330, 1, path("M-240 90 Q-260 -90 -60 -80 Q40 -150 160 -60 Q290 -40 240 90z", "#b5946b", E9) + path("M-170 30 q60 -60 120 0 t120 0 M-120 -20 q60 -50 120 0", "none", 'stroke="#8a6a45" stroke-width="11" stroke-linecap="round"')))
    return b + ST(T(110, 90, "brown, and it came down from the north", 58)) + AP(.6, T(860, 1030, "I looked at his shoes when I said it.", 54))


@still((54, 54), "in", "")
def it_had_a_nose_clip_in_it():
    b = ward(.24, "night") + ST(at(960, 860, 1.6, path("M-240 60 Q-260 -20 -120 -30 Q60 -50 220 -10 Q280 30 220 70 Q0 110 -240 60z", "#8a9096", E9))) + mv("pulse:.22,4", lstone(960, 640, 2.0, "clip")) + ST(hand(560, 800, .9, 66, *SH) + hand(1370, 800, .9, -66, *SH, True))
    return b + ST(T(110, 90, "All along the ward the men's faces went yellow.", 54)) + AP(.6, T(420, 235, "by the shelf, where he'd poured his cup", 54))


@still((55, 55), "in", "")
def she_thanked_me():
    b = gatew(.06, "dusk") + ST(lati(1240, 1110, 1.15, age=19)) + ST(boy(560, 1060, 1.2)) + ST(at(880, 900, 1, path("M-110 0 Q-120 -90 0 -100 Q120 -90 110 0 Q0 40 -110 0z", "#e6dfcc", E9) + path("M-30 -96 L-60 -150 L0 -110 L60 -150 L30 -96", "#e6dfcc", E9))) + ST(circ(610, 880, 60, "#ffe08a", 'opacity=".5"'))
    return b + ST(T(110, 90, "Latifa. She was nineteen.", 62)) + AP(.4, B(860, 220, "Did they find any small thing?", 54)) + AP(.75, T(130, 1012, "I said no.", 64))


@still((56, 56), "in", "")
def a_cross_on_his_map():
    b = ward(.08) + ST(pell(1500, 1110, 1.2)) + ST(at(640, 610, 1, rect(-500, -330, 1000, 660, "#f0e6c9", E9) + path("M-490 120 Q-200 60 60 130 T490 60", "none", 'stroke="#7ab0b5" stroke-width="16"') + rect(-420, 160, 120, 70, "#c9a570", K) + text(-440, 290, "TOWN", 40, INK, BD) + text(-100, -150, "THE FLAT", 70, "#a58a5f", IT) + circ(200, 0, 110, "none", 'stroke="#c93a2f" stroke-width="11" stroke-dasharray="26 20"') + text(180, 30, "?", 90, RD, BD), -3)) + ST(pumps(1220, 1030, 1.1))
    return b + ST(T(110, 90, "They ran things off them.", 62)) + AP(.6, T(130, 1030, "a light in a room, for two hundred years", 52))


@still((57, 57), "in", "")
def i_worked_under_those_lights():
    b = corrf(.03) + mv("pulse:.22,6", glow(960, 260, 900, 520, .5, "warm")) + ST(host(960, 1110, 1.0)) + ST(folk(0, 420, 1110, .0001))
    return b + ST(T(110, 1020, "It was a warm sort of light.", 50)) + AP(.6, T(1140, 1020, "like my dad's workshop", 50))


@still((58, 58), "in", "")
def she_was_hanging_out_washing():
    b = ward(.08, "dusk", 2) + six(480, 800, 1.0) + ST(nurs(1060, 1110, 1.05, side=-1)) + mv("pulse:.6,4", at(1620, 640, .62, path("M-60 0 Q-70 -200 0 -230 Q70 -200 60 0z", "#f4e6d0", 'opacity=".8"') + circ(0, -262, 44, "#f4e6d0", 'opacity=".8"') + limb("M40 -200 Q90 -250 110 -300", "#f4e6d0", 20)))
    return b + ST(T(110, 90, "She's been there every day for forty-one years.", 54)) + AP(.6, T(860, 1012, "If I'm counting I can't want her.", 54))


# ---------------------------------------------------------------- Mondays
@still((59, 59), "in", "")
def a_hundred_and_four():
    b = ward(.24, "night") + ST(pillowk(560, 800) + sali(560, 890, 1.0, side=1)) + ST(bedk(560, 800)) + ST(lati(1060, 1050, 1.15, lit=True)) + mv("pulse:.22,4", lstone(1050, 960, .8, "clip")) + ST(hand(900, 990, .7, 60, "#a5603f", "#2e2e34"))
    return b + ST(T(110, 90, "She wasn't meant to take the sock.", 60)) + AP(.6, B(860, 220, "A hundred and four.", 60))


@still((60, 60), "in", "")
def you_could_have_said():
    b = ward(.3, "night") + ST(lati(1560, 1110, 1.25, lit=True)) + mv("pulse:.22,4", lstone(900, 700, 1.7, "clip")) + ST(hand(640, 820, .9, 60, "#a5603f", "#2e2e34") + hand(1150, 880, .9, -66, "#a5603f", "#2e2e34", True))
    return b + ST(T(110, 90, "You could have said.", 64)) + AP(.6, T(130, 1030, "I would have been out there by Christmas.", 52))


@still((61, 61), "in", "")
def like_two_children():
    b = yardh(.06, "dawn", True) + ST(sali(1080, 1110, 1.05, side=1, coat_=True)) + ST(lati(1520, 1110, 1.05)) + ST(lstone(1330, 990, .5, "clip")) + ST(at(1760, 960, .9, path("M-60 -160 H60 Q50 -130 80 -100 Q100 0 50 10 H-50 Q-100 0 -80 -100 Q-50 -130 -60 -160z", "#dfe3e6", E9) + path("M74 -110 Q140 -90 80 -20", "none", f'stroke="{INK}" stroke-width="16"')))
    return b + ST(T(110, 90, "They put their hands down flat on top of the wall.", 54)) + AP(.6, T(860, 235, "I expect that there was a lot to leave.", 52))


@still((62, 62), "in", "dust")
def she_put_the_stone_into_it():
    b = flat(.05, "dawn", 460) + mv("bob:10,9", bankd(1300, 640, 1100, 230)) + ST(path("M-20 640 Q960 610 1940 640 V1100 H-20z", "#e9dccb", E9)) + ST(bigh(1240, 860, 1.45)) + mv("pulse:.22,4", lstone(1220, 840, .8, "clip")) + ST(lati(420, 1110, 1.2, side=1)) + ST(hand(720, 990, .8, 84, "#a5603f", "#2e2e34"))
    return b + ST(T(110, 90, "And a hand came up. It was as long as a door.", 56)) + AP(.6, T(860, 1030, "It lay there open.", 60))


@still((63, 63), "in", "dust")
def he_was_such_a_tidy_man():
    b = flat(.05, "dawn", 500) + ST(car(1440, 760, .8, True, False, True)) + ST(pell(760, 1080, 1.3, smile=True)) + ST(path("M280 1100 Q500 930 760 960 Q1040 930 1280 1100z", "#e6d2a0", E9)) + ST(hand(510, 960, .85, 50, *PH) + hand(1020, 960, .85, -50, *PH, True)) + ST(at(1440, 960, .9, path("M-150 0 Q0 -36 150 0 Q0 30 -150 0z", "#59626b", E9) + path("M-86 -8 Q-88 -106 0 -96 Q88 -106 86 -8 Q0 -30 -86 -8z", "#59626b", E9)))
    return b + ST(T(110, 90, "a long way over, where there was nothing at all", 54)) + AP(.6, T(860, 235, "He began to put sand in his pockets.", 54))


@still((64, 64), "in", "")
def thank_god_for_that():
    b = ward(.03, "dawn") + six(560, 800, 1.0, smile=True) + ST(lockk(1060, 760, 1.0, None)) + ST(at(1130, 750, .7, path("M-50 0 H50 L34 -50 H-34z", "#ffffff", E9) + ell(0, -70, 40, 54, "#f4d9b5", E9))) + ST(nurs(1500, 1110, 1.05, side=-1))
    return b + ST(T(110, 90, "He'd left off. It was quiet.", 62)) + AP(.6, B(860, 220, "Thank God for that.", 58))


@still((65, 65), "in", "")
def there_was_light_coming_through_the_weave():
    b = base2(.2) + ST(rect(560, 620, 800, 420, "#a58a5f", E9) + rect(600, 660, 720, 340, "#59472f", K)) + mv("flicker:.12", lstone(960, 800, 1.5, "nib")) + ST(path("M640 960 Q780 860 960 920 Q1140 860 1290 960 V1000 H640z", "#c9b58a", E9)) + ST(sheetk(1240, 380, ["found on the flat", "1970", "not yet processed"], .55, 5, 760, "", 64)) + ST(hand(620, 780, .9, 60, *HH))
    return b + ST(T(110, 90, "at the bottom of the box, under some newspaper", 56)) + AP(.6, T(130, 1040, "It had a pen nib in it.", 60))


@still((66, 66), "in", "")
def what_i_wanted():
    b = base2(.3) + ST(host(560, 1110, 1.2, side=1)) + ST(rect(960, 560, 700, 40, "#7a828a", E9) + path("M1180 556 Q1200 460 1310 470 Q1430 460 1450 556z", "#d9d2bd", E9) + "".join(line(f"M{1210 + i * 30} 530 h20", INK, 5) for i in range(7))) + mv("pulse:.6,5", glow(1310, 510, 260, 160, .8, "warm")) + ST(at(1000, 800, 1, path("M-60 -60 H60 L46 60 H-46z", "#fffaf0", E9), 110)) + ST(path("M1010 850 Q1040 920 1030 1010", "none", 'stroke="#59351d" stroke-width="16" stroke-linecap="round"') + ell(1030, 1030, 170, 26, "#3f2616", E9)) + ST(hand(850, 930, .8, 80, *HH))
    return b + ST(T(110, 90, "I said it out loud, to the shelf.", 60)) + AP(.6, T(1100, 235, "I'd never said it before.", 56))
