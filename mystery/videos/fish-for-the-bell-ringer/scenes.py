# Scenes for fish for the bell ringer: one picture per paragraph.

HH = ("#c79a80", "#4a5564")
IL = ("#e8bf9f", "#a5617a")
IY = (SKN, "#5f86a0")
SQ = [("#c93a2f", "animal"), ("#26406b", "nothing"), ("#2f5a45", "nothing"), ("#d9583a", "animal"), ("#7a5a94", "nothing"), ("#a5282a", "animal")]


# ---------------------------------------------------------------- The Shoes on the Stairs
@still((1, 1), "in", "dust|")
def eleven_kilometers_of_red():
    b = lake(.03, "night", 1) + ST(heapm(1320, 640, .6)) + ST(standing(830, "".join(hand4(i, 170 + i * 150, 830, .55) for i in range(6)))) + ST(jett(-60, 1100, 820))
    return b + ST(T(110, 90, "You could see it from the train.", 54)) + AP(.6, T(860, 200, "They looked for the mill, and it wasn't there.", 44))


@still((2, 2), "in", "")
def all_pointing_at_the_stairs():
    b = stairw(.04) + ST(shoep(255, 920, .9, "#7a3f2f", 0) + shoep(675, 920, .9, "#33506b", 1) + shoep(1095, 920, .9, "#26282c", 2)) + ST(paper(1420, 160, 420, ["Lake animal.", "No further", "interest.", "CLOSED."], 46, 4))
    return b + ST(T(110, 90, "Dervana, on Lake Como: the third floor", 50)) + AP(.6, T(110, 1035, "I noticed the shoes.", 60))


@still((3, 3), "in", "")
def it_ate_his_boat():
    b = flat(.05) + ST(ila(480, 900, 1.25)) + ST(ytab(880)) + ST(sampl(860, 560, .5, SQ[:5], -3, 760, 760)) + ST(at(1460, 700, 1, rect(-220, -170, 440, 330, "#fbf6e8", E9) + rect(-196, -146, 392, 282, "#a5a596", K) + clip('<rect x="-196" y="-146" width="392" height="282"/>', boatk(20, 90, .42, crew=at(20, 60, .9, tomm(0, 0, 1)))), 5)) + ST(hand(1240, 900, .9, 30, *IL))
    return b + ST(B(620, 190, "You have to start with my father.", 50)) + AP(.6, T(860, 1035, "It ate his boat.", 62))


# ---------------------------------------------------------------- Lucia
@still((4, 4), "in", "")
def a_fish_on_the_step():
    b = rect(-60, -60, 2040, 1220, "#a58f7a") + rect(560, 120, 560, 780, "#4f6b5a", E9) + circ(1050, 520, 20, "#c9a24a", K) + rect(420, 890, 840, 60, "#b5b0a5", E9) + rect(340, 950, 1000, 260, "#9f9a8f", E9) + ST("".join(at(660 + i * 180, 870, 1.1, path("M-120 24 Q0 -50 120 24 Q0 60 -120 24z", "#5f8a4f", E9) + fishk(0, 0, .8)) for i in range(3))) + ST(tomm(1610, 1110, 1.3))
    return b + ST(T(110, 90, "in the hungry years, in the war", 54)) + AP(.6, T(860, 200, "three fish, if you'd got children", 54))


@still((5, 5), "in", "")
def a_pot_of_white_paint():
    b = lake(.04, "winter") + path("M-60 1160 V820 Q900 760 1980 860 V1160z", "#a59f94", E9) + ST(boatk(1020, 860, 1.25, scarf=False, wet=False)) + ST(tomm(380, 1110, 1.2)) + ST(at(1640, 1010, 1, path("M-70 -110 H70 L58 20 H-58z", "#8a959a", E9) + ell(0, -110, 70, 18, "#fffaf0", E9) + line("M40 -120 L110 -240", "#8a5f38", 17))) + ST(hand(700, 880, .8, 60, "#d19a72", "#4f6b7a"))
    return b + ST(T(110, 90, "Her name was Lucia.", 60)) + AP(.6, T(860, 200, "a fever, no medicine, and four days", 52))


@still((6, 6), "in", "")
def like_a_tongue():
    b = lake(.02, "dawn") + ST(boatk(1050, 760, 1.35, crew=at(150, 60, .85, tomm(0, 0, 1)))) + mv("sway:2,5,470,760", path("M480 610 Q400 640 400 720 Q410 800 300 850 Q210 880 120 860 Q230 830 330 780 Q360 720 366 670 Q380 590 480 594z", RD, E9))
    return b + ST(T(110, 90, "her wedding headscarf, tied on the bow", 52)) + AP(.6, T(860, 1000, "He used to talk to that boat.", 56))


@still((7, 7), "in", "")
def she_had_trodden_on_his_foot():
    b = lake(.02, "day") + ST(boatk(700, 830, 1.15, crew=at(40, 60, .9, tomm(0, 0, 1, shut=True)))) + ST(at(1430, 470, 1, ell(0, 0, 400, 290, "#fff4d9", 'stroke="#14181c" stroke-width="8" opacity=".95"') + clip('<ellipse rx="394" ry="284"/>', luci(-90, 190, .85) + tomm(130, 200, .85, hat=False, smile=True)))) + ST(circ(1010, 660, 20, "#fff4d9", K) + circ(1070, 610, 30, "#fff4d9", K))
    return b + ST(T(110, 90, "the end of September, 1946", 54)) + AP(.6, T(860, 1000, "He hadn't once thought of the four days.", 50))


@still((8, 8), "in", "")
def he_was_humming():
    b = lake(.02, "gold") + rect(1040, 600, 940, 560, "#33404a", 'opacity=".55"') + ST(boatk(840, 860, 1.25, crew=at(20, 60, .9, tomm(0, 0, 1, smile=True)))) + ST("".join(fishk(660 + i * 90, 800 - (i % 2) * 18, .55, -10 + i * 8) for i in range(6))) + mv("bob:10,3", text(640, 330, "la la, la", 62, "#59402a", IT))
    return b + ST(T(110, 90, "sixty kilos, the best for a year", 54)) + AP(.6, T(860, 1000, "He had never hummed in his life.", 54))


@still((9, 9), "in", "")
def too_many_laces():
    b = stairw(.04) + ST(kid(1240, 950, 1.35, "stand", hair="#59352a", top="#8fb4d9", legs="#8fb4d9")) + ST(shoep(660, 1000, 1.25, "#4a5a45", 1) + shoep(300, 1000, 1.1, "#7a3f2f", 0))
    return b + ST(T(110, 90, "He put them down next to hers.", 52)) + AP(.6, B(960, 190, "Those have got too many laces, mister.", 46))


# ---------------------------------------------------------------- What Came Up at Sunset
@still((10, 10), "in", "")
def there_was_only_the_one_wave():
    b = lake(.03, "gold") + ST(path("M-60 830 Q300 770 620 800 Q960 850 1300 790 Q1660 760 1980 820 V880 Q1660 830 1300 860 Q960 900 620 860 Q300 830 -60 890z", "#8f7452", E9)) + ST(boatk(560, 800, .95, crew=at(20, 60, .9, tomm(0, 0, 1)))) + mv("bob:8,.5", "".join(path(f"M{1300 + i * 60} {680 + (i % 3) * 20} q14 -50 28 0 q-14 -20 -28 0z", "#fff0cc", K) for i in range(8)))
    return b + ST(T(110, 90, "across flat water, from nowhere", 54)) + AP(.6, T(860, 200, "The water had begun to jump.", 56))


@still((11, 11), "in", "")
def like_a_horn_that_was_asking():
    b = lake(.03, "gold") + ST(boatk(420, 900, .8, crew=at(20, 60, .9, tomm(0, 0, 1)))) + mv("pulse:.05,2.4", waves(1010, 560, 5, "#7a4f30", -1, 120, 90)) + ST("".join(path(f"M{700 + (i * 97) % 700} {250 + (i * 61) % 190} q16 -20 30 0 q14 -20 30 0", "none", 'stroke="#33261f" stroke-width="7" stroke-linecap="round"') for i in range(11)))
    return b + ST(T(110, 90, "He could never do it for me.", 54)) + AP(.6, T(860, 1000, "nobody on that whole lake", 60))


@still((12, 12), "in", "")
def and_up_it_came():
    b = lake(.03, "gold") + mv("bob:6,5", lari(980, 900, 1.05)) + ST(boatk(280, 950, .62, crew=at(20, 60, .9, tomm(0, 0, 1))))
    return b + ST(T(110, 90, "a neck as long as a ladder", 56)) + AP(.6, T(860, 200, "It looked over him, at the mountain.", 52))


@still((13, 13), "in", "")
def like_a_dog_follows_a_butcher():
    b = lake(.03, "gold") + mv("drift:-60,0", boatk(560, 850, 1.1, crew=at(60, 60, .95, tomm(0, 0, 1))) + line("M640 720 L420 960", "#59402a", 20)) + ST(ell(1460, 890, 260, 40, "#8f7452")) + mv("drift:-60,0", at(1500, 900, 1.05, path("M-250 0 Q-240 -60 -130 -70 Q-90 -124 -20 -120 Q70 -110 70 0z", DK, E9) + path("M-230 -10 Q-210 -50 -124 -58 Q-80 -108 -20 -108 Q-60 -50 -130 -20z", WARM) + circ(-40, -66, 28, "#15120f", E9) + circ(-40, -66, 21, "none", 'stroke="#e6b33a" stroke-width="7"') + path("M300 0 Q400 -50 520 0z", DK, E9)))
    return b + ST(T(110, 90, "He was fifty-one. He rowed like a boy.", 50)) + AP(.6, T(860, 200, "And he thought, I'm alive.", 60))


@still((14, 14), "in", "")
def two_bumps_and_two_bumps():
    b = lake(.02, "gold", y=430) + rect(-60, 560, 2040, 600, "#33404a", 'opacity=".9"') + mv("bob:16,.7", boatk(960, 520, 1.1, crew=at(120, 60, .8, tomm(0, 0, 1)))) + ST(larid(900, 900, .95, red=False)) + ST("".join(path(f"M{440 + i * 40} {650 + i * 10} l-24 -50 M{500 + i * 40} {650 + i * 10} l10 -56", "none", 'stroke="#fff0cc" stroke-width="9" stroke-linecap="round"') for i in range(1)))
    return b + ST(T(110, 84, "looking up at the front of the boat", 50)) + AP(.6, T(860, 1000, "Two bumps. Then it stopped. Two bumps.", 50))


@still((15, 15), "in", "")
def only_the_l_and_the_u():
    b = lake(.04, "gold") + ST(boatk(1100, 840, 1.25, broken=True)) + ST(clip('<rect x="0" y="0" width="1920" height="925"/>', tomm(470, 1000, .95))) + ST(at(560, 930, 1, rect(-220, -44, 440, 90, "#6b7f73", E9) + text(-60, 30, "LU", 84, "#fffaf0", BD), -5)) + ST(at(1600, 930, 1, ell(0, 0, 90, 42, "#c98a4a", E9) + "".join(line(f"M{q} -26 l14 30", "#8a5a2a", 7) for q in (-40, 0, 40))))
    return b + ST(T(110, 90, "She was forty years old.", 56)) + AP(.6, T(860, 200, "He said sorry to it.", 62))


@still((16, 16), "in", "")
def as_near_as_i_am_to_you():
    b = lake(.08, "gold") + ST(at(1220, 760, 2.3, path("M60 -20 Q70 -110 -20 -120 Q-90 -120 -130 -76 Q-230 -70 -250 -24 Q-250 16 -190 22 Q-60 44 30 30 Q58 16 60 -20z", DK, E9) + path("M40 -90 Q240 -60 420 -110 V40 Q200 60 30 30z", DK, E9) + path("M-236 -22 Q-220 -60 -124 -64 Q-80 -108 -20 -108 Q-60 -60 -130 -30 Q-190 -14 -236 -22z", WARM) + path("M-240 4 Q-150 30 -50 0", "none", E9) + circ(-40, -66, 32, "#15120f", E9) + circ(-40, -66, 23, "none", 'stroke="#e6b33a" stroke-width="7"') + circ(-50, -76, 7, "#fffaf0") + circ(-216, -36, 7, DK2))) + ST(tomm(330, 1090, 1.3)) + ST(at(960, 990, 1.3, path("M-460 -60 L-380 40 L-440 120 H-120 L-160 30 L-100 -40z M160 -20 L220 60 L180 120 H520 L560 0z", "#6b7f73", E9)))
    return b + ST(T(110, 90, "very big eyes, with a gold line in them", 50)) + AP(.6, T(110, 200, "I'd never seen anything so well made.", 52))


@still((17, 17), "in", "")
def like_money_out_of_a_pocket():
    b = under(.02) + mv("drift:120,30", "".join(fishk(560 + (i * 113) % 760, 480 + (i * 71) % 330, .8, 170 + (i * 13) % 26) for i in range(18))) + ST(line("M420 -40 L400 420 M560 -40 L520 420", "#59483a", 44) + path("M340 400 H470 V470 H330z M480 400 H600 V470 H480z", "#26201d", E9)) + ST(larid(1520, 420, .62, red=False)) + ST(path("M640 -20 Q700 300 620 560 M760 -20 Q800 260 720 520", "none", 'stroke="#d9c08a" stroke-width="7" stroke-dasharray="16 12"'))
    return b + ST(T(860, 90, "all sixty kilos, past his legs", 54)) + AP(.6, T(860, 1000, "like when you nod to a man who's paid you", 48))


@still((18, 18), "in", "")
def he_still_had_hold_of_that_plank():
    b = lake(.03, "night") + path("M-60 1160 V900 Q700 780 1980 880 V1160z", "#59564f", E9) + "".join(ell(80 + (i * 167) % 1800, 930 + (i * 53) % 190, 44, 22, ("#6f6b63", "#4a4842")[i % 2], K) for i in range(18)) + ST(at(820, 980, 1.15, path("M-360 40 Q-340 -60 -180 -70 H160 Q250 -50 260 40z", "#4f6b7a", E9) + circ(-410, -24, 74, "#d19a72", E9) + path("M-484 -34 Q-484 -110 -410 -106 Q-344 -104 -340 -50 Q-410 -76 -484 -34z", "#2b211c") + path("M-440 -14 q10 8 20 0 M-404 -16 q10 8 20 0", "none", K))) + ST(at(430, 1050, 1, rect(-200, -34, 400, 72, "#6b7f73", E9) + text(-50, 26, "LU", 70, "#fffaf0", BD), -6)) + ST(figure(1560, 1010, 1.05, "#c9574a", "#59483a", SKN, "#33221c", dress=True))
    return b + ST(T(110, 90, "a bell: one stroke, very low", 56)) + AP(.6, T(860, 200, "He thought it was in his own ears.", 52))


# ---------------------------------------------------------------- A Cake Named After It
@still((19, 19), "in", "")
def the_baker_did_a_cake():
    b = tabletop() + ST(at(560, 660, 1, ell(0, 60, 360, 70, "#fffaf0", E9) + rect(-260, -80, 520, 130, "#c9833f", 'rx="30" stroke="#14181c" stroke-width="9"') + path("M-260 -80 Q0 -130 260 -80 L250 -30 Q200 0 150 -30 Q100 10 50 -30 Q0 10 -60 -30 Q-120 8 -170 -30 Q-220 0 -250 -30z", "#fff4e0", E9) + at(60, -100, .42, lari(0, 0, 1, bodyb=False)))) + ST(at(1390, 500, 1, slab(0, 0, .85), -3)) + ST(tag(1130, 720, "found 1830", 50))
    return b + ST(T(110, 90, "a round nose, and feet like a duck", 54)) + AP(.6, T(860, 1000, "They gave ours the same name.", 54))


@still((20, 20), "in", "")
def ours_knocks():
    b = rect(-60, -60, 2040, 1220, "#a5b0a8") + rect(-60, 860, 2040, 300, "#6b5a45") + ST(rect(560, 340, 860, 420, "#dfeaea", E9) + slab(990, 540, .85) + rect(520, 750, 940, 60, "#59402a", E9)) + ST(tomm(330, 1110, 1.25)) + ST(ila(680, 1130, .75, age=11)) + ST(who(1650, 1110, 1.25, "#e6bf9f", "#8a7a6a", "short", "#33506b", glasses=None, smile=True, shut=True, over=rect(40, -100, 100, 50, "#e6c060", K) + collar("#fffaf0")))
    return b + ST(B(1190, 60, "Is this the culprit?", 48)) + AP(.6, B(130, 190, "No. Ours knocks. Twice, and he waits.", 46))


@still((21, 21), "in", "")
def i_dont_like_owing():
    b = lake(.04, "night") + ST(boatk(960, 850, 1.2, crew=at(60, 60, .9, tomm(0, 0, 1)))) + ST(buckf(470, 760, 1.2, True, -70)) + mv("fall:200,2.2", fishk(300, 800, .6, 60) + fishk(250, 740, .5, 90))
    return b + ST(T(110, 90, "every Friday, one full bucket", 56)) + AP(.6, B(1050, 200, "It let me off. I don't like owing.", 50))


@still((22, 22), "in", "")
def with_its_feet_in_the_water():
    b = lake(.02, "day") + ST(millk(1080, 760, 1.05)) + ST(sampl(130, 240, .62, SQ[:5], -4)) + ST(jett(1520, 1980, 800))
    return b + ST(T(110, 90, "the Ravasi mill, 1957: four hundred people", 48)) + AP(.6, T(860, 1000, "Not a single shoe was kicked.", 54))


@still((23, 23), "in", "")
def hello_you_had_my_fathers_boat():
    b = lake(.02, "day") + ST(ell(1130, 900, 640, 150, "#c9463a", 'opacity=".9"') + ell(900, 960, 360, 80, "#d9604a", 'opacity=".8"')) + mv("bob:6,4", lari(1240, 900, 1.05)) + ST(path("M-60 1160 V780 H480 V1160z", "#8f8a7f", E9) + rect(470, 830, 90, 90, "#1d1d22", E9)) + ST(ila(280, 1040, 1.1, age=22))
    return b + ST(T(110, 90, "a scarlet, forty kilos", 56)) + AP(.6, T(860, 200, "It looked up at the mountain.", 56))


@still((24, 24), "in", "")
def one_thing_at_a_time():
    b = tabletop() + ST(sampl(180, 80, 1.1, SQ, -2)) + ST(ila(1430, 1110, 1.35, age=22)) + ST(penk_(1010, 830, 1.2, -30))
    return b + ST(T(1080, 90, "nineteen squares", 58)) + AP(.6, T(1000, 200, "Five said yes, and those five were red.", 42))


@still((25, 25), "in", "")
def two_pulls_and_two_more():
    b = lake(.02, "day") + mv("bob:5,2.4", lari(1080, 900, 1.15, look=16)) + ST(path("M560 700 Q700 760 800 640 L830 600", "none", f'stroke="{RD}" stroke-width="44" stroke-linecap="round"')) + ST(path("M-60 1160 V820 H420 V1160z", "#8f8a7f", E9)) + ST(ila(230, 1060, 1.1, age=22, smile=True)) + ST(hand(650, 760, .75, 84, *IY)) + ST(boatk(1690, 690, .3, "", crew=at(-60, 60, .8, hand4(1, 0, 0, 1)) + at(120, 60, .8, hand4(2, 0, 0, 1)), scarf=False))
    return b + ST(T(110, 90, "a groove, like a horse gets from a collar", 48)) + AP(.6, T(860, 200, "Two pulls. He waited. And two more.", 52))


@still((26, 26), "in", "")
def pretending_he_hadnt_seen():
    b = lake(.04, "night") + ST(boatk(1080, 860, 1.0, crew=at(60, 60, .9, tomm(0, 0, 1)))) + mv("bob:6,4", lari(560, 900, .85, True, red=False)) + ST("".join(fishk(640 + i * 50, 960 + (i % 2) * 30, .5, 160) for i in range(3))) + ST(ila(1720, 1120, .9, age=22))
    return b + ST(T(110, 90, "She'd thought she had offended him.", 52)) + AP(.6, T(860, 200, "He was sitting with his back to it.", 52))


# ---------------------------------------------------------------- One Stroke
@still((27, 27), "in", "")
def put_your_ear_on_the_pipe():
    b = dyer(.04) + ST(vat(1560, 860, 1, "#a5282a")) + ST(pipef(660, 900, 1.5)) + ST(ila(430, 1110, 1.2, age=22, shut=True)) + ST(pinu(1130, 1110, 1.2)) + mv("pulse:.06,3", waves(760, 560, 3, "#e6c060", 1, 60, 50))
    return b + ST(T(110, 90, "one stroke, and a long, long gap", 54)) + AP(.6, B(1040, 210, "Oh, him.", 60))


@still((28, 28), "in", "")
def a_hundred_and_fourteen_people():
    b = under(.02) + ST(churchu(960, 960, 1.05, loop=False)) + ST("".join(at(q, 980, z, rect(-90, -110, 180, 110, "#5f7673", E9) + path("M-110 -104 L0 -190 L110 -104z", "#4a605e", E9) + rect(-20, -60, 40, 60, "#162a30", K)) for q, z in ((180, 1), (400, .8), (1600, 1), (1800, .85))))
    return b + ST(T(110, 90, "Santa Vera, sixty meters down", 56)) + AP(.6, T(860, 200, "1783: the whole village, in the night", 52))


@still((29, 29), "in", "")
def get_up_ringer():
    b = lake(.03, "day") + path("M-60 1160 V820 H1980 V1160z", "#94996a", E9) + ST(stonem(1240, 940, 1.1)) + ST(ila(420, 1110, 1.1, age=11))
    return b + ST(T(110, 90, "She'd learned to read off it.", 54)) + AP(.6, T(110, 200, "He had a very good arm.", 58))


@still((30, 30), "in", "")
def she_had_done_it_in_breaths():
    b = flat(.06) + ST(at(900, 480, 1, rect(-150, -250, 300, 480, "#fbf6e8", E9) + "".join(text(-50, -170 + i * 76, q, 58, INK, BD) for i, q in enumerate(("31", "24", "17", "12", "9"))))) + ST(rect(1100, 400, 70, 110, "#fffaf0", E9) + rect(1122, 436, 26, 40, "#8a959a", K)) + ST(shoep(900, 990, 1.4, "#7a3f2f", 2) + path("M850 900 q-60 40 -30 90 M960 900 q50 40 20 90", "none", 'stroke="#fffaf0" stroke-width="9"')) + ST(sampl(160, 330, .8, [("#d9583a", "May      40"), ("#a5282a", "June     38")], -3, 640, 420))
    return b + ST(T(110, 90, "It was bad luck to count. She'd counted.", 50)) + AP(.6, T(1040, 1035, "the laces undone ready", 56))


@still((31, 31), "in", "")
def the_shoes_youd_get_married_in():
    b = rect(-60, -60, 2040, 1220, "#d9c9a5") + rect(-60, 880, 2040, 280, "#8a5a3f") + "".join(rect(q, 160, 240, 420, "#b5cfd9", E9) + path(f"M{q - 30} 130 h70 q-10 240 -70 460z M{q + 270} 130 h-70 q10 240 70 460z", "#a5402f", E9) for q in (200, 1460)) + ST(fenn(960, 1110, 1.4)) + ST(hand4(1, 470, 1110, 1.05, apron=False) + hand4(3, 1480, 1110, 1.05, apron=False)) + ST(shoep(1740, 1040, 1, "#15151a", 2))
    return b + ST(T(110, 90, "from the water board, they said", 54)) + AP(.6, T(860, 200, "I'd sat under that man's portrait.", 52))


@still((32, 32), "in", "")
def and_i_said_it_before_he_did():
    b = lake(.03, "day") + ST(ell(1240, 760, 520, 110, "#d9604a", 'opacity=".85"')) + ST(lari(1330, 770, .62)) + ST(jett(-60, 1980, 900)) + ST(fenn(560, 1110, 1.2)) + ST(ila(200, 1110, 1.05, age=22)) + ST(clockw(860, 720, .8, 6, 33)) + ST(hand4(3, 1640, 1110, 1.05, apron=False, over=path("M-88 -330 Q-90 -500 0 -500 Q90 -500 88 -330", "none", 'stroke="#1c2026" stroke-width="22"') + rect(-108, -380, 44, 90, "#1c2026", E9) + rect(64, -380, 44, 90, "#1c2026", E9)))
    return b + ST(T(110, 90, "I was next to him, breathing.", 54)) + AP(.6, B(560, 220, "Thirty-three.", 64))


@still((33, 33), "in", "")
def which_end_you_drank_from():
    b = lake(.04, "day") + ST(jett(-60, 1980, 900)) + ST(aldo(960, 1110, 1.35, suit=True)) + ST(helmb(420, 1000, 1.25)) + ST(pinu(1560, 1110, 1.15)) + ST(at(1200, 860, 1.1, path("M-40 -90 H40 Q50 -10 0 0 Q-50 -10 -40 -90z", "#dff0f4", E9) + path("M-34 -50 H34 Q36 -10 0 -6 Q-36 -10 -34 -50z", "#c98a3a") + line("M0 0 V60", "#c9d0d3", 10) + ell(0, 62, 34, 9, "#dff0f4", K)))
    return b + ST(T(110, 90, "He was down for twenty-six minutes.", 52)) + AP(.6, T(860, 200, "He didn't say a word.", 60))


@still((34, 34), "in", "")
def as_if_it_was_putting_on_a_tie():
    b = under(.02) + ST(churchu(560, 980, 1.15, loop=False)) + ST(line("M290 410 Q560 560 1000 640", "#d9c08a", 16)) + mv("sway:2,5,1240,760", larid(1240, 850, 1.0, loop=True)) + ST(at(1700, 890, .7, helmb(0, 0, 1) + path("M-130 20 Q-180 200 -150 330 H150 Q180 200 130 20z", "#a58f5a", E9) + path("M110 -190 Q200 -500 120 -1400", "none", 'stroke="#c9574a" stroke-width="14"')))
    return b + ST(T(110, 90, "a new rope, plaited out of old nets", 52)) + AP(.6, T(860, 200, "Then it leaned back.", 62))


@still((35, 35), "in", "")
def in_and_out():
    b = flat(.05) + ST(ila(820, 1110, 1.5, shut=False, over=path("M-70 -230 Q0 -150 70 -230 L130 -560", "none", 'stroke="#d9c08a" stroke-width="13"'))) + ST(at(1560, 760, 1, line("M-60 -200 H60", "#59402a", 20) + circ(0, -190, 13, "#c9a24a", K) + path("M-90 -170 Q0 -210 90 -170 L120 220 H-120z", "#4f6b5a", E9) + path("M50 90 q40 -60 90 -30 l-10 70 h-70z", "#c98a4a", E9)))
    return b + ST(T(110, 90, "It was counting. In and out.", 56)) + AP(.6, T(860, 200, "a loaf in the coat pocket", 58))


@still((36, 36), "in", "")
def he_drove_the_bus():
    b = lake(.03, "day") + path("M-60 1160 V800 H1980 V1160z", "#8f8f85", E9) + ST(stonem(1500, 880, .72)) + ST(at(520, 900, 1, rect(-440, -400, 880, 360, "#4f7a94", 'rx="40" stroke="#14181c" stroke-width="9"') + "".join(rect(-390 + i * 158, -350, 126, 130, "#dff0f4", E9) for i in range(5)) + rect(-440, -190, 880, 30, "#fffaf0", K) + text(-90, -90, "No. 4", 66, "#fffaf0", BD) + "".join(circ(q, -36, 66, "#23282c", E9) + circ(q, -36, 26, "#a5b0b5", K) for q in (-270, 270)))) + ST(aldo(1130, 1110, 1.15, shut=True))
    return b + ST(T(110, 90, "He never so much as had a bath again.", 50)) + AP(.6, T(860, 200, "They thought that he was praying.", 52))


# ---------------------------------------------------------------- Blue for a Year
@still((37, 37), "in", "")
def sixty_different_blues():
    b = dyer(.05) + ST("".join(vat(260 + i * 330, 860, .85, ("#26406b", "#3a5f9a", "#4f7a94", "#2b3a5f", "#5f7aa5")[i], str(i + 4)) for i in range(5))) + ST(rect(640, 180, 640, 330, "#fbf6e8", E9) + "".join(text(680, 260 + i * 84, q, 62, (RD, RD, INK)[i], BD) for i, q in enumerate(("NO REDS", "NO PINKS", "FOR NOW")))) + ST(ila(1590, 1130, 1.1, age=22))
    return b + ST(T(110, 90, "But he won't be able to see.", 54)) + AP(.6, T(560, 1035, "I shut my thumb in a vat lid.", 52))


@still((38, 38), "in", "")
def red_is_the_first_thing_to_go():
    b = lake(.0, "day", y=240) + rect(-60, 400, 2040, 260, "#4f7f94") + rect(-60, 640, 2040, 260, "#2f5464") + rect(-60, 880, 2040, 280, "#15262f") + ST("".join(rect(460, 270 + i * 205, 150, 130, c, E9) for i, c in enumerate(("#c93a2f", "#7a3f3f", "#33333a", "#15181c")))) + ST("".join(text(660, 352 + i * 205, q, 54, "#fffaf0", BD) for i, q in enumerate(("at the top", "a few meters", "ten", "sixty")))) + ST(larid(1430, 990, .75))
    return b + ST(T(110, 84, "Red is the first thing to go.", 54)) + AP(.6, T(1010, 200, "January 28, Easter 24", 54))


@still((39, 39), "in", "")
def something_a_bit_like_that():
    b = rect(-60, -60, 2040, 1220, "#59686b") + rect(-60, 900, 2040, 260, "#3f4a4d") + ST(rect(420, 160, 900, 720, "#4f8a8a", E9) + rect(450, 190, 840, 660, "#6fa5a0") + "".join(ell(760, 520, r_, r_ * .6, "none", 'stroke="#cfe6e0" stroke-width="7" opacity=".7"') for r_ in (40, 90, 140)) + path("M980 760 Q940 620 860 560 Q820 530 780 530", "none", 'stroke="#2f5a5a" stroke-width="40" stroke-linecap="round"')) + ST(rect(1340, 200, 60, 680, "#26282a", E9)) + ST(hand(1530, 900, 1, -20, *HH))
    return b + ST(T(110, 90, "It used to tap on the glass, all night.", 50)) + AP(.6, T(860, 1035, "I never found out what about.", 54))


@still((40, 40), "in", "")
def she_couldnt_get_across():
    b = crackh(.02, "day", 1.0, True, True) + ST(ila(420, 1110, 1.2, age=22)) + ST(tomm(1560, 1110, 1.2, old=True)) + ST(at(1290, 1080, 1, path("M-90 0 L-70 -90 H70 L90 0z", "#c9a05a", E9) + "".join(at(-40 + i * 40, -90, .5, rect(-14, -40, 28, 44, "#f4ecd9", K) + path("M-50 -34 Q0 -100 50 -34z", "#8a5a3a", E9)) for i in range(3))))
    return b + ST(T(110, 90, "When she was small, she used to hop.", 52)) + AP(.6, T(860, 200, "two old iron pins", 60))


@still((41, 41), "in", "")
def you_could_have_drawn_it_with_a_ruler():
    b = tabletop() + ST(at(420, 80, 1, rect(12, 16, 1000, 860, "#000", 'opacity=".35"') + rect(0, 0, 1000, 860, "#f7f1dc", E9) + text(80, 100, "pins", 60, "#26304a", BD) + text(560, 100, "breaths", 60, "#26304a", BD) + line("M480 40 V820", "#e0a5a5", 6) + "".join(text(80, 210 + i * 110, a, 64, "#26304a", IT) + text(600, 210 + i * 110, c, 64, "#c93a2f", IT) for i, (a, c) in enumerate((("70 cm", "24"), ("80 cm", "21"), ("90 cm", "19"), ("100 cm", "17"), ("110 cm", "16")))) + path("M700 700 L880 800", "none", K), -1)) + ST(at(1600, 560, 1, circ(0, 0, 110, "#e6c060", E9) + circ(0, 0, 40, "#8a6b2a", K) + path("M100 40 Q160 200 60 420", "none", 'stroke="#14181c" stroke-width="44"') + path("M100 40 Q160 200 60 420", "none", 'stroke="#fff4c4" stroke-width="30"')))
    return b + AP(.6, T(860, 1035, "every Sunday, and then the pipe", 54))


@still((42, 42), "in", "")
def he_was_looking_up_here():
    b = crackh(.03, "gold", 1.35) + ST(tomm(1520, 1110, 1.3, old=True)) + ST(ila(380, 1110, 1.2, age=22)) + ST(path("M560 900 Q960 960 1330 900", "none", 'stroke="#14181c" stroke-width="30"') + path("M560 900 Q960 960 1330 900", "none", 'stroke="#fff4c4" stroke-width="18"')) + mv("fall:500,6", "".join(path(f"M{860 + i * 60} {520 + (i % 3) * 70} q18 -20 36 0 q-18 20 -36 0z", ("#c9702a", "#d9a03a")[i % 2], K) for i in range(5)))
    return b + ST(T(110, 90, "You couldn't hear the leaves land.", 52)) + AP(.6, B(960, 230, "I thought he was looking at me.", 50))


@still((43, 43), "in", "")
def he_s_got_his_belly_on_it():
    b = rect(-60, -60, 2040, 1220, "#dce6e6") + path("M-60 520 H1000 V1160 H-60z", "#4f7f94") + path("M-60 980 Q300 960 520 900 Q760 850 1000 660 L1300 420 L1500 340 L1700 430 L1980 560 V1160 H-60z", "#7a7a6b", E9) + "".join(line(f"M{900 + i * 40} {1040 - i * 90} L{960 + i * 46} {1080 - i * 90}", "#5f5f52", 9) for i in range(9)) + ST(larid(400, 890, .72)) + ST(at(1500, 350, .6, figure(0, 0, 1, "#a5617a", "#59483a", "#e8bf9f", "#dcdad6"))) + mv("pulse:.05,2", "".join(path(f"M{560 + i * 130} {880 - i * 75} q40 -14 50 -44", "none", f'stroke="{RD}" stroke-width="13" stroke-linecap="round"') for i in range(6)))
    return b + ST(T(110, 90, "He's lying on it. It's the same mountain.", 50)) + AP(.6, T(110, 200, "You're up there with your shoes on.", 50))


# ---------------------------------------------------------------- One Bucket
@still((44, 44), "in", "")
def that_left_the_priest():
    b = shelves(.08) + rect(-60, 880, 2040, 280, "#6b4a30", E9) + ST(priest(1260, 1110, 1.35)) + ST(at(560, 880, 1, rect(-260, -210, 520, 220, "#8a6238", E9) + "".join(rect(-220 + i * 90, -300 + (i % 2) * 24, 70, 130, ("#6b3f2f", "#59483a", "#7a5a3a")[i % 3], E9) for i in range(5)) + rect(-260, -180, 520, 190, "#a5784a", E9) + text(-200, -60, "S. VERA", 80, "#2f2318", BD)))
    return b + ST(T(110, 90, "The foreman wouldn't. The hotel wouldn't.", 48)) + AP(.6, T(860, 200, "a few old books, sent up to be checked", 50))


@still((45, 45), "in", "")
def go_back():
    b = tabletop("#59463a") + ST(at(260, 80, 1, rect(12, 16, 1080, 860, "#000", 'opacity=".4"') + rect(0, 0, 1080, 860, "#e6d6ac", E9) + text(80, 110, "October 1782", 58, "#4a3324", BD) + "".join(text(80, 240 + i * 130, q, 54, "#4a3324" if i != 2 and i != 3 else "#8a2424", IT) for i, q in enumerate(("To the washerwoman, two lire", "For candles, one lira", "To the ringer of the bell,", "one bucket of fish", "To the roof, five lire"))), -2)) + ST(priest(1640, 1110, 1.05))
    return b + AP(.6, B(1130, 120, "Perhaps he was fond of it.", 40))


@still((46, 46), "in", "")
def the_same_as_anybody():
    b = lake(.04, "dawn", corno=True) + ST(at(520, 860, 1, rect(-260, -330, 460, 400, "#c9bfa5", E9) + path("M-300 -320 L-30 -500 L240 -320z", "#a5583f", E9) + rect(-400, -560, 160, 630, "#d9cfb5", E9) + rect(-366, -520, 92, 130, "#33383a", E9) + path("M-350 -500 h60 q0 60 20 80 h-100 q20 -20 20 -80z", "#c9a24a", K) + path("M-440 -550 L-320 -680 L-200 -550z", "#a5583f", E9) + rect(200, 0, 200, 40, "#a59f94", E9) + rect(200, 40, 260, 40, "#8f8a7f", E9))) + ST(path("M210 420 Q420 560 1080 640", "none", 'stroke="#d9c08a" stroke-width="13"')) + mv("bob:5,4", lari(1160, 960, .95, red=False)) + ST(buckf(860, 860, .9))
    return b + ST(T(110, 90, "in the accounts, the same as anybody", 52)) + AP(.6, T(860, 200, "He'd worked there for ninety-one years.", 50))


@still((47, 47), "in", "")
def a_red_cloth_from_the_window():
    b = lake(.02, "day", corno=False) + path("M760 1160 Q900 800 1200 560 L1500 260 L1980 160 V1160z", "#94996a", E9) + ST(at(1560, 340, 1, rect(-130, -150, 260, 160, "#a5835a", E9) + path("M-170 -140 L0 -260 L170 -140z", "#6b4632", E9) + rect(-60, -110, 90, 80, "#33261d", E9))) + ST(path("M1520 300 Q1100 620 760 930 Q700 980 640 1000", "none", 'stroke="#14181c" stroke-width="52"') + path("M1520 300 Q1100 620 760 930 Q700 980 640 1000", "none", f'stroke="{RD}" stroke-width="36"')) + ST(ell(620, 1010, 190, 44, "#c9463a", 'opacity=".6"'))
    return b + ST(T(110, 90, "a hut by the crack, with somebody in it", 50)) + AP(.6, T(110, 200, "You didn't have to shout.", 60))


@still((48, 48), "in", "")
def to_say_that_he_had_it():
    b = tabletop() + ST(at(960, 520, 1, rect(-800, -400, 1600, 800, "#fbf6e8", E9) + line("M-266 -400 V400 M266 -400 V400", "#14181c", 8))) + ST(clip('<rect x="164" y="124" width="526" height="792"/>', rect(160, 560, 540, 360, "#4f7f94") + lari(420, 850, .62, look=14) + path("M160 420 Q220 560 250 640", "none", f'stroke="{RD}" stroke-width="30"')) + clip('<rect x="698" y="124" width="524" height="792"/>', path("M690 700 L960 260 L1230 560 V920 H690z", "#7a9488", E9) + rect(690, 700, 540, 220, "#4f7f94") + lari(980, 900, .5, look=24)) + clip('<rect x="1230" y="124" width="526" height="792"/>', rect(1226, 120, 540, 800, "#1f3f4c") + churchu(1530, 880, .62, loop=False) + larid(1560, 660, .4, True))) + ST("".join(text(200 + i * 532, 200, q, 58, c, BD) for i, (q, c) in enumerate((("1. PULL", INK), ("2. LOOK", INK), ("3. RING", "#fffaf0")))))
    return b + AP(.6, T(860, 1035, "The faster he rang, the less time you had.", 48))


@still((49, 49), "in", "")
def he_came_up_to_see_who_was_asking():
    b = flat(.08) + ST(tomm(1330, 1110, 1.35, old=True, hat=False)) + ST(ila(540, 1130, 1.15, age=22)) + ST(path("M880 1000 Q1000 860 1160 940 Q1100 1060 960 1110z", "none", 'stroke="#d9c08a" stroke-width="7" stroke-dasharray="14 10"') + "".join(line(f"M{860 + i * 44} 900 V1120 M850 {930 + i * 44} H1200", "#d9c08a", 5) for i in range(5)))
    return b + ST(B(130, 200, "Papa, where was Mamma's scarf?", 50)) + AP(.6, B(130, 340, "It wasn't after you.", 54))


@still((50, 50), "in", "")
def id_have_done_him_two():
    b = flat(.05) + ST(tomm(780, 1110, 1.5, old=True, hat=False)) + ST(buckf(1330, 1010, 1.5) + buckf(1640, 1010, 1.5, False))
    return b + ST(T(110, 90, "I had sixty kilos on me. Well, no wonder.", 48)) + AP(.6, B(960, 220, "If I'd known he was working...", 50))


@still((51, 51), "in", "")
def no_fish_for_three_days():
    b = tabletop("#59463a") + ST(at(320, 90, 1, rect(12, 16, 1240, 830, "#000", 'opacity=".4"') + rect(0, 0, 1240, 830, "#e6d6ac", E9) + text(80, 120, "October 1783", 62, "#4a3324", BD) + "".join(text(80, 260 + i * 120, q, 60, "#4a3324" if i < 2 else "#8a2424", IT) for i, q in enumerate(("Rung three times in the night.", "Nothing fell down. Complaints.", "The ringer, for false ringing,", "no fish for three days."))) + line("M80 660 H920", "#8a2424", 13) + path("M880 640 l40 26 -30 30", "none", 'stroke="#59463a" stroke-width="13"'), 1))
    return b + AP(.6, T(860, 1035, "She had pressed so hard that it went through.", 46))


# ---------------------------------------------------------------- Eighty Kilos, Forty, Sixty
@still((52, 52), "in", "")
def she_stood_on_a_table():
    b = rect(-60, -60, 2040, 1220, "#a58f7a") + rect(-60, 900, 2040, 260, "#59483f") + "".join(rect(120 + i * 460, 140, 300, 330, "#22304a", E9) for i in range(4)) + ST(at(960, 860, 1, figure(0, 0, 1.25, "#5f86a0", "#e6d3c4", SKN, "#33221c", dress=True)) + rect(640, 850, 640, 40, "#8a5f42", E9) + rect(680, 890, 40, 260, "#6b4632", E9) + rect(1200, 890, 40, 260, "#6b4632", E9)) + ST(galli(1560, 1110, 1.15)) + ST(hand4(0, 300, 1110, 1.0) + hand4(2, 560, 1130, .9))
    return b + ST(T(110, 84, "Six. Then six. And then it was five.", 54)) + AP(.6, B(1090, 200, "Get out! All of you!", 56))


@still((53, 53), "in", "")
def straight_in_with_no_silk():
    b = dyer(.06, dark=True) + ST(vat(960, 960, 1.35, "#c9302a", "4")) + ST(vat(420, 900, .95, "#a5282a", "3") + vat(1540, 900, .95, "#d9583a", "5")) + ST(at(1130, 400, 1.2, path("M-60 -70 H60 L50 60 H-50z", "#8a959a", E9) + text(-44, 12, "RED", 44, "#fffaf0", BD), -130)) + mv("fall:240,1.4", "".join(circ(1040 + i * 14, 470 + (i % 3) * 30, 9, RD) for i in range(7)))
    return b + ST(T(110, 90, "a year's worth, in tins", 58)) + AP(.6, T(860, 200, "They won't come out for me.", 56))


@still((54, 54), "in", "mist|")
def she_pulled_eleven_chains():
    b = lake(.03, "night") + ST(millk(480, 780, .85, True)) + ST(path("M120 820 Q600 700 1000 780 Q1500 820 1980 720 V1160 H-60 V880z", "#a5262a", E9) + path("M300 900 Q800 820 1200 880 Q1600 900 1900 840", "none", 'stroke="#d9604a" stroke-width="22"') + path("M200 1010 Q700 930 1300 1000", "none", 'stroke="#d9604a" stroke-width="16"')) + ST(ila(1520, 1110, 1.1, age=22))
    return b + ST(T(860, 90, "I never weighed it.", 58)) + AP(.6, T(860, 200, "It came in a great roll.", 60))


@still((55, 55), "in", "")
def some_fool_to_pull_back():
    b = lake(.04, "night", 1) + ST(lari(1130, 930, 1.3, look=8)) + ST(path("M-60 1160 V860 H560 V1160z", "#6f6b63", E9)) + ST(ila(370, 1080, 1.25, age=22)) + ST(hand(1010, 800, 1.05, 82, *IY))
    return b + ST(B(60, 190, "I know. I know. Go on.", 52)) + AP(.6, T(860, 84, "a hundred and seventy-five years", 56))


@still((56, 56), "in", "")
def there_wasnt_any_gap():
    b = lake(.04, "night", 1) + ST(millk(420, 740, .8, True)) + ST(standing(970, "".join(hand4(i, 860 + i * 170, 1080, .85, smile=True) for i in range(6)))) + ST(jett(560, 1980, 960)) + mv("jitter:4", waves(640, 480, 4, "#e6c060", 1, 90, 60))
    return b + ST(T(110, 90, "Bang. Bang. Bang.", 66)) + AP(.6, B(960, 210, "Come and look at the water!", 54))


@still((57, 57), "in", "dust|")
def as_long_as_it_takes_to_boil_an_egg():
    b = rect(-60, -60, 2040, 1220, "#4a463f") + "".join(circ((i * 311) % 1980, 300 + (i * 173) % 700, 170 + (i * 37) % 130, ("#6b655a", "#5f594f", "#7a7467")[i % 3], 'opacity=".55"') for i in range(16)) + ST(jett(-60, 1980, 960)) + ST(ila(720, 1130, 1.15, age=22)) + ST(hand4(5, 1160, 1130, 1.1)) + ST(line("M1330 1110 L1500 640", "#8a5f38", 20) + path("M1470 640 L1540 560 L1600 610 L1530 680z", "#c9a05a", E9)) + "".join(circ(q, 300, 26, "#26241f", E9) + line(f"M{q} 326 V840", "#26241f", 14) for q in (200, 480, 1760))
    return b + ST(T(110, 90, "a wind, out of a dry sky", 56)) + AP(.6, T(860, 200, "And then the moon went.", 60))


@still((58, 58), "in", "mist|")
def he_had_not_spilled_it():
    b = lake(.04, "night", 1) + ST(heapm(620, 760, .75)) + ST(galli(1130, 1110, 1.3)) + ST(ila(1580, 1110, 1.25, age=22)) + ST(jett(760, 1980, 1080)) + ST(at(1350, 900, 1.2, path("M-40 -110 H40 L32 20 H-32z", "#dff0f4", 'stroke="#14181c" stroke-width="8" opacity=".9"') + path("M-36 -70 H36 L31 16 H-31z", "#8fc4d9")))
    return b + ST(T(110, 90, "ninety-seven people on a jetty", 56)) + AP(.6, T(860, 200, "one stroke, and they got up to fifty", 52))


# ---------------------------------------------------------------- Get Up, Ringer
@still((59, 59), "in", "")
def i_knew_what_it_said():
    b = lake(.07, "night", 1) + ST(jett(-60, 1980, 940)) + ST(fenn(560, 1110, 1.35, paj=True)) + ST(ila(1000, 1110, 1.15, age=22)) + ST(at(1500, 560, 1, rect(-260, -190, 520, 380, "#fbf6e8", E9) + "".join(text(-220, -100 + i * 90, q, 52, INK, BD) for i, q in enumerate(("Lake animal.", "No further", "interest.")))  + text(-90, 172, "CLOSED", 46, RD, BD), 4))
    return b + ST(T(110, 90, "He tore it in half, and wrote it again.", 50)) + AP(.6, B(560, 220, "Still taking out the clapper?", 46))


@still((60, 60), "in", "")
def it_wasnt_even_friday():
    b = lake(.03, "night", 1) + ST(tomm(700, 1080, 1.3, night=True, old=True, hat=False)) + ST(jett(-60, 1100, 1000)) + ST(buckf(1080, 860, 1.2, True, 60) + buckf(360, 990, 1.1, False)) + mv("fall:200,2", fishk(1240, 860, .7, 70) + fishk(1300, 800, .6, 100) + fishk(1210, 930, .6, 50))
    return b + ST(T(110, 90, "He took his hat off to the water.", 54)) + AP(.6, T(860, 200, "She's up to about 1841.", 60))


@still((61, 61), "in", "")
def where_would_you_like_us_to_live():
    b = lake(.03, "night") + path("M-60 1160 V800 H1980 V1160z", "#4a4f4a", E9) + ST(at(1330, 860, 1, rect(-300, -620, 600, 640, "#c9b594", E9) + "".join(rect(-250 + (i % 4) * 132, -570 + (i // 4) * 140, 90, 90, "#ffdf9a" if i % 3 else "#33404a", E9) for i in range(16)) + rect(-50, -110, 100, 130, "#59402a", E9))) + ST(ila(420, 1110, 1.25, over=path("M-150 -190 L-180 200 H180 L150 -190 L40 -204 L0 -100 L-40 -204z", "#4f6b5a", E9))) + ST(shoep(830, 1050, 1.2, "#4a5a45", 1))
    return b + ST(B(130, 200, "It's all mountains.", 56)) + AP(.6, T(1010, 1035, "The boots fitted.", 60))


@still((62, 62), "in", "")
def who_rang():
    b = lake(.06, "night") + path("M-60 1160 V840 H1980 V1160z", "#4a4f3f", E9) + ST(line("M430 900 V260 Q440 200 520 200", "#26282c", 22) + path("M470 200 H590 L570 250 H490z", "#26282c", E9)) + glow(540, 420, 460, 420, .5) + ST(stonem(1000, 960, 1.2, cut=True)) + ST(at(1620, 640, 1, rect(-190, -230, 380, 460, "#8a5f38", E9) + rect(-150, -190, 300, 380, "#fbf6e8", K) + "".join(text(-126, -110 + i * 80, q, 34, INK, BD) for i, q in enumerate(("Comune di", "Dervana", "To Sig. Pezzi", "The chisel."))), 3))
    return b + ST(T(110, 90, "He was no mason.", 60)) + AP(.6, T(1010, 1035, "He'd had the letter framed.", 52))


@still((63, 63), "in", "")
def and_go_down_again():
    b = lake(.03, "night") + ST(jett(-60, 900, 900)) + ST(line("M880 880 V600 M560 880 V600 M560 620 H900", "#59636b", 20)) + ST(ila(300, 1090, 1.15, over=path("M-150 -190 L-180 200 H180 L150 -190 L40 -204 L0 -100 L-40 -204z", "#4f6b5a", E9))) + ST(ell(1130, 960, 260, 60, "#c9463a", 'opacity=".75"') + ell(1240, 1000, 180, 40, "#d9604a", 'opacity=".6"')) + mv("bob:16,1.6", path("M890 620 Q960 760 980 940", "none", f'stroke="{RD}" stroke-width="9"')) + ST(ell(1560, 790, 200, 26, "#34556b", E9)) + ST(buckf(640, 800, .8, False))
    return b + ST(T(110, 90, "a spoonful of scarlet, like smoke", 54)) + AP(.6, T(860, 200, "I didn't see him.", 62))


@still((64, 64), "in", "")
def i_said_four():
    b = rect(-60, -60, 2040, 1220, "#a5a58f") + rect(-60, 860, 2040, 300, "#7a6f62") + ST("".join(rect(160 + (i % 5) * 110, 230 + (i // 5) * 110, 96, 90, "#8a959a", E9) + rect(184 + (i % 5) * 110, 256 + (i // 5) * 110, 48, 10, "#33383a") for i in range(15))) + ST(ila(1180, 1110, 1.4)) + mv("sway:9,.7,840,660", bellh(840, 830, 1.7)) + ST(hand(1680, 700, 1.1, -20, *HH))
    return b + ST(T(110, 90, "I'm not used to being asked.", 56)) + AP(.6, B(1240, 200, "Four.", 76))


@still((65, 65), "in", "")
def every_door_opened():
    b = stairw(.04, n=3) + "".join(rect(120 + i * 420, 240, 270, 590, "#ffdf9a", E9) for i in range(3)) + ST(hand4(1, 260, 1110, 1.05, apron=False, over=at(90, -110, 1, ell(0, 0, 120, 60, "#fffaf0", E9) + circ(-70, -20, 40, "#ecc4a4", E9))) + hand4(4, 660, 1110, 1.05, apron=False) + hand4(5, 1090, 1110, 1.05, apron=False)) + ST(hand4(2, 1530, 1110, 1.1, apron=False, over=at(0, -80, 1, rect(-130, -60, 260, 90, "#fff4e0", E9) + path("M-130 -60 q32 40 65 0 q32 40 65 0 q32 40 65 0 q32 40 65 0", RD, K) + "".join(line(f"M{q} -60 V-110", "#8fc4d9", 9) + circ(q, -120, 9, "#ffd23a") for q in (-60, 0, 60)))))
    return b + ST(T(110, 90, "forty-three people, and their shoes", 54)) + AP(.6, T(860, 200, "Nobody asked how sure we were.", 54))


@still((66, 66), "in", "mist|")
def and_waited_for_it_to_get_light():
    b = lake(.03, "dawn", y=520) + path("M-60 1160 V700 Q900 660 1980 700 V1160z", "#6f8f5a", E9)  + ST("".join(hand4(i, 160 + (i % 8) * 230, 870, .5, apron=False) for i in range(8))) + ST(path("M-60 1160 V884 Q960 850 1980 884 V1160z", "#6f8f5a")) + ST(ila(800, 1110, 1.2, smile=True)) + ST(hand(1010, 990, .8, -60, *HH))
    return b + ST(T(110, 90, "What if it's nothing?", 58)) + AP(.6, B(960, 200, "Then on Friday he gets two buckets.", 50))
