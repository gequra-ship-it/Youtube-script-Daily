# Scenes for echo that came first: one picture per paragraph.

SK = ("#c98f66", "#4f7f86")
HH = ("#c79a80", "#4a5564")


# ---------------------------------------------------------------- The Clapboard
@still((1, 1), "in", "mist|")
def the_echo_came_first():
    b = falls(.03) + ST(ledgek()) + ST(ratna(560, 1080, 1.2, hat=True)) + ST(sndw(1350, 560, 1.3, "#ffffff", 180))
    return b + ST(T(110, 90, "a valley in West Java", 56)) + AP(.6, T(860, 1012, "A scream came three days early.", 56))


@still((2, 2), "in", "")
def faulty_pre_echo():
    b = baseml(.04) + ST(libd()) + ST(tinr(560, 960, 1.5, True)) + ST("".join(reelk(1000 + i * 200, 800 + (i % 2) * 150, .8, str(i + 1)) for i in range(4)))
    return b + ST(T(110, 90, "eleven little reels, in a rice tin", 54)) + AP(.6, B(1180, 200, "Ibu?", 60))


@still((3, 3), "in", "")
def it_would_be_along():
    b = baseml(.05) + ST(libr(1300, 1080, 1.3)) + ST(libd()) + ST(at(1580, 880, 1, path("M0 -20 Q-90 -10 -80 70 Q-60 130 0 130 Q60 130 80 70 Q90 -10 0 -20z", "#b5c44a", E9) + line("M0 -20 Q6 -60 24 -70", "#59402a", 11))) + ST(reelk(560, 900, 1.5, "1"))
    return b + ST(T(110, 90, "It's wound up tight, one layer on the next.", 50)) + AP(.6, B(860, 200, "It'll be along.", 60))


@still((4, 4), "in", "")
def four_hundred_and_something_birds():
    bd = lambda x, y, c, f=1: at(x, y, .8, f'<g transform="scale({f} 1)">' + path("M-80 0 Q-90 -90 0 -90 Q70 -90 140 -40 L60 20 Q0 50 -80 0z", c, E9) + circ(-66, -96, 38, c, E9) + path("M-100 -100 l-34 10 l34 12z", "#e6a53a", K) + circ(-74, -102, 7, INK) + path("M-10 -60 Q60 -70 90 -30 Q40 -6 -10 -20z", "#33383f", 'opacity=".4"') + "</g>")
    b = jungle(.03) + ST(ratna(620, 1110, 1.3, cans=True)) + ST(recd(1240, 960, .9)) + ST(bd(1500, 330, "#c94a35") + bd(1220, 420, "#e6c04a", -1) + bd(1700, 540, "#4f9ab5"))
    return b + ST(T(110, 90, "I collect birds, but only the noise.", 54)) + AP(.6, T(860, 1030, "I've got most of them in shoeboxes.", 52))


@still((5, 5), "in", "")
def as_wide_as_a_truck():
    b = falls(.02, "dusk") + ST(ahool(1130, 420, .78)) + ST(ledgek()) + ST(dutch(420, 1090, 1.15))
    return b + ST(T(110, 90, "1925", 64)) + AP(.6, T(860, 1012, "He was a proper naturalist, and nobody believed him.", 46))


@still((6, 6), "in", "")
def its_got_his_name_on_it_now():
    b = desk_(960, 460) + ST(rect(420, 200, 1080, 680, "#f4ecd2", E9) + at(960, 470, 2.1, path("M-80 0 Q-90 -90 0 -90 Q70 -90 140 -40 L60 20 Q0 50 -80 0z", "#8a6240", E9) + circ(-66, -96, 38, "#8a6240", E9) + path("M-100 -100 l-34 10 l34 12z", "#33261d", K) + circ(-74, -102, 7, INK) + line("M-20 20 V60 M20 20 V60", "#59402a", 9)) + rect(640, 690, 640, 130, "#fbfaf4", E9) + text(690, 774, "(the professor's name)", 40, RD, IT))
    return b + ST(T(110, 90, "a little brown bird, three years back", 54)) + AP(.6, T(860, 1012, "So she worked by herself.", 58))


@still((7, 7), "in", "")
def he_would_shout_back():
    b = wallg(.02) + ST(adi4(960, 806, 1.15, "up", smile=True)) + ST(sndw(1080, 420, 1.2, "#fff4cf", -10))
    return b + ST(T(110, 90, "every evening, at six o'clock", 56)) + AP(.6, T(860, 1012, "It was five hundred kilometers.", 56))


@still((8, 8), "in", "")
def she_sharpened_it_again():
    b = market(.02) + ST(euis(1240, 1080, 1.25)) + ST(rect(-60, 880, 2040, 280, "#8a5a34", E9)) + ST(duck(330, 860, 1.1) + duck(620, 870, .9)) + ST(parang(1000, 960, 1.25, -4)) + ST(lantk(420, 1040, .8, False))
    return b + ST(B(110, 390 - 200, "Who's going up there with you?", 52)) + AP(.6, B(1180, 60 + 300 - 200, "Nobody.", 58))


@still((9, 9), "in", "")
def thats_me():
    b = jungle(.02) + ST(trk(520, 860, .62)) + ST(darsa(1330, 1110, 1.05, hat=False)) + ST(path("M1010 1040 L1180 910 L1350 1040z", "#c9a55a", E9)) + ST(at(520, 1060, 1, rect(-190, -130, 250, 150, "#7a6a4a", E9) + rect(80, -100, 170, 120, "#4f6b70", E9) + line("M-160 -130 V20 M30 -130 V20", "#c9a24a", 9)))
    return b + ST(T(110, 90, "as far as where you could hear the waterfall", 50)) + AP(.6, B(1160, 200, "That's me.", 62))


@still((10, 10), "in", "")
def she_put_her_tent_up_by_the_water():
    b = falls(.03) + ST(ledgek(900)) + ST(tentk(520, 940, 1.0)) + ST(ratna(1360, 1110, 1.2, hat=True, side=-1))
    return b + ST(T(110, 90, "Don't you sleep by the water.", 56)) + AP(.6, T(640, 200, "Then why has nobody written it down?", 54))


@still((11, 11), "in", "")
def nearly_all_birds():
    b = jungle(.02, "dawn") + ST(ratna(560, 1110, 1.3, cans=True, shut=True, smile=True)) + ST(at(1390, 500, 1.6, path("M-200 60 Q0 30 240 70", "none", 'stroke="#59402a" stroke-width="22" stroke-linecap="round"') + path("M-80 10 Q-90 -80 0 -80 Q70 -80 170 -10 L60 30 Q0 50 -80 10z", "#a5653a", E9) + circ(-66, -86, 38, "#fbf6e8", E9) + path("M-100 -92 l-34 10 l34 12z", "#33261d", K) + circ(-74, -92, 7, INK)) + sndw(1230, 350, .7, "#ffffff", 190))
    return b + ST(T(110, 90, "four whole days, with wet feet", 54)) + AP(.6, T(860, 1012, "I could happily have stopped the tape there.", 48))


# ---------------------------------------------------------------- Ahead of the Hand
@still((12, 12), "in", "mist|")
def and_then_she_clapped():
    b = falls(.02) + ST(ledgek()) + ST(ratna(420, 1090, 1.15, hat=True)) + ST(clapb(900, 960, 1.2, 34)) + ST(sndw(1500, 520, 1.3, "#ffffff", 180))
    return b + ST(T(110, 90, "She had the two boards apart, ready.", 52)) + AP(.6, T(860, 200, "And I heard them clap.", 60))


@still((13, 13), "in", "mist|")
def is_there_anyone_there():
    b = falls(.04) + ST(ledgek()) + ST(ratna(480, 1090, 1.25, hat=True))
    return b + ST(B(1060, 180, "Is there anyone there?", 52)) + AP(1.6, B(110, 330, "Is there anyone there?", 52)) + ST(T(110, 90, "in her own voice, only a bit flatter", 50))


@still((14, 14), "in", "")
def on_the_wrong_side():
    b = desk_(960, 460) + ST(strip(960, 480, 1.15)) + ST(hand(1480, 830, .9, -40, *SK)) + ST(at(560, 860, 1, rect(-220, -20, 440, 44, "#4f9ab5", 'rx="20" stroke="#14181c" stroke-width="9"') + rect(130, -56, 100, 40, "#ffffff", K)))
    return b + ST(T(110, 90, "just under four centimeters apart", 54)) + AP(.6, T(860, 1012, "It's a fifth of a second, and it's the wrong side.", 46))


@still((15, 15), "in", "mist|")
def you_cant_not():
    b = falls(.04) + ST(ledgek()) + ST(ratna(560, 1090, 1.25, hat=True)) + ST(clapb(1120, 1000, .9, 6)) + mv("fall:300,5", at(1000, 360, 1, path("M0 0 Q40 -40 90 -10 Q50 30 0 0z", "#d9a53a", K)))
    return b + ST(T(110, 90, "She folded her arms, for ten minutes.", 52)) + AP(.6, T(860, 200, "It always gets said. You can't not.", 52))


@still((16, 16), "in", "mist|")
def ibu():
    b = falls(.02, "dusk") + ST(ledgek()) + ST(ratna(480, 1090, 1.2, hat=True)) + mv("bob:8,6", f'<g opacity=".28">{at(1180, 900, 1, path("M-120 0 Q-120 -200 -50 -230 Q-70 -330 0 -340 Q70 -330 50 -230 Q120 -200 120 0z", "#33383f"))}</g>')
    return b + ST(T(110, 90, "Somebody called out, down in the mist.", 50)) + AP(.6, B(1180, 330, "Ibu?", 70))


@still((17, 17), "in", "mist|")
def and_a_bit_of_it_stood_up():
    b = falls(.02) + ST(ahool(1080, 640, .86)) + mv("bob:10,6", fog(960, 200, .9, "#f1f6f7")) + ST(ledgek(960)) + ST(ratna(330, 1110, 1.05, hat=True))
    return b + ST(T(110, 90, "The mist was going round, like it does in a sink.", 46)) + AP(.6, T(860, 200, "It went on opening out.", 58))


@still((18, 18), "in", "")
def a_lovely_recording_of_my_own_spoon():
    b = falls(.05) + ST(ledgek()) + ST(ratna(560, 1090, 1.3, smile=True)) + ST(at(1240, 980, 1, ell(0, 20, 170, 50, "#8a949a", E9) + path("M-140 10 Q0 -90 140 10z", "#fbf6e8", E9) + at(110, -60, 1, ell(0, 0, 40, 26, "#c9d3d6", E9) + line("M34 -14 L190 -110", INK, 26) + line("M34 -14 L190 -110", "#c9d3d6", 12), 0)))
    return b + ST(T(110, 90, "I'm the first, she said, about nine times.", 50)) + AP(.6, T(860, 200, "It never said a word.", 60))


@still((19, 19), "in", "")
def its_got_thumbs():
    b = jungle(.02, "dawn") + ST(claws(776, 230, .62)) + ST(claws(1578, 240, .62)) + ST(ratna(500, 1110, 1.1, hat=True)) + ST(tentk(1180, 1010, .75)) + ST(path("M1430 1010 q60 30 20 60 q-60 20 -10 50 q80 10 120 -30", "none", 'stroke="#e6d2a5" stroke-width="13" stroke-linecap="round"'))
    return b + ST(T(110, 90, "higher up than she could reach with a stick", 50)) + AP(.6, T(940, 200, "The rope had been undone.", 48))


@still((20, 20), "in", "")
def thats_where_it_wants_me():
    b = desk_(960, 460) + ST(rect(360, 180, 1200, 740, "#f0e2bd", E9) + path("M620 330 Q420 560 700 740 Q1000 880 1280 720 Q1500 520 1290 350 Q1120 240 900 260", "none", f'stroke="{RD}" stroke-width="10" stroke-dasharray="26 18"') + "".join(at(q, p, .3, tentk(0, 0, 1)) for q, p in ((620, 380), (640, 740), (1260, 740), (1300, 420))) + path("M860 200 V300 Q840 380 900 440", "none", 'stroke="#4f9ab5" stroke-width="40"') + text(940, 240, "the falls", 44, BLU, IT))
    return b + ST(T(110, 90, "three times in four days", 56)) + AP(.6, B(860, 940, "Well, that's where it wants me, then.", 48))


# ---------------------------------------------------------------- Mouth Shut
@still((21, 21), "in", "")
def it_sounded_hurt():
    b = jungle(.12, "night") + ST(tentk(960, 960, 1.25, True)) + mv("pulse:.2,4", "".join(ell(960, 760, 520 + i * 190, 260 + i * 110, "none", f'stroke="#cfe0f0" stroke-width="12" opacity="{.5 - i * .12:.2f}"') for i in range(4)))
    return b + ST(T(110, 90, "the tenth night", 58)) + AP(.6, T(860, 1030, "It's hurt, she said.", 62))


@still((22, 22), "in", "")
def all_by_itself():
    b = desk_(960, 460) + ST(rect(260, 370, 1400, 130, "#6b4a30", E9) + "".join(line(f"M{700 + i * 16} {435 - 52 * abs(math.sin(i * .43)) - 4:.0f} V{435 + 52 * abs(math.sin(i * .43)) + 4:.0f}", "#ffd98a", 8) for i in range(34) if not 13 < i < 18) + rect(260, 520, 1400, 90, "#e6c06a", E9) + "".join(line(f"M{290 + i * 33} 524 v{34 if i % 5 == 0 else 20}", INK, 5) for i in range(41))) + ST(hand(620, 800, .9, 50, *SK))
    return b + ST(T(110, 90, "not a thing before it, or behind it", 54)) + AP(.6, T(860, 1012, "It's as if I've only got the one half.", 50))


@still((23, 23), "in", "")
def as_if_shed_come_to_the_wrong_house():
    b = jungle(.1, "night") + ST(path("M700 170 Q1200 120 1980 190 V250 Q1200 190 700 220z", "#3b302c", E9)) + ST(hangk(1290, 210, .88)) + ST(ratna(430, 1110, 1.15)) + ST(lantk(760, 820, 1.0))
    return b + ST(T(110, 90, "She'd really thought that it was a person.", 50)) + AP(.6, T(860, 1030, "It had its arms folded.", 58))


@still((24, 24), "in", "")
def his_mouths_shut():
    b = jungle(.05, "night") + ST(ahool(1080, 520, .9)) + mv("flicker:.2", glow(960, 1010, 900, 420, .95) + "".join(path(f"M{820 + i * 70} 1060 Q{800 + i * 70} {960 - (i % 2) * 50} {840 + i * 70} {900 - (i % 3) * 30} Q{880 + i * 70} 980 {860 + i * 70} 1060z", "#ff9a3a", K) for i in range(5))) + ST(ratna(330, 1120, 1.05))
    return b + ST(T(110, 90, "And then that call came.", 56)) + AP(.6, T(860, 200, "It's not him. His mouth's shut.", 56))


@still((25, 25), "in", "")
def it_folded_its_ears_down():
    b = falls(.05, "night") + ST(at(1040, 640, 1.7, face_(0, 1, False, 1))) + ST(at(220, 1040, 1, line("M0 0 V-330", "#7a5230", 18) + path("M0 -330 Q70 -350 120 -300 L100 -230 Q50 -260 0 -240z", "#ffffff", E9)))
    return b + ST(T(110, 90, "It didn't like it any more than she did.", 50)) + AP(.6, T(860, 1012, "a white handkerchief on a stick", 54))


@still((26, 26), "in", "")
def hes_not_come_yet():
    b = jungle(.02, "dawn") + ST(darsa(1330, 1110, 1.2)) + ST(ratna(500, 1110, 1.2)) + ST("".join(ell(860 + i * 62, 1010 + (i % 2) * 14, 32, 40, "#f4e2c9", E9) for i in range(4)) + path("M800 1030 Q950 1120 1110 1030z", "#a5783f", E9))
    return b + ST(B(860, 170, "It doesn't call. It never has.", 52)) + AP(.6, B(110, 330, "Oh, him. He's not come yet.", 50)) + ST(T(110, 90, "It eats crabs.", 54))


@still((27, 27), "in", "")
def none_of_them_got_a_picture():
    b = jungle(.03) + ST(ratna(560, 1110, 1.3, hat=True)) + ST(at(1500, 960, .55, darsa(0, 0, 1))) + ST(rect(1000, 860, 60, 180, "#33383c", E9) + ell(1030, 850, 46, 56, "#8a949a", E9) + line("M1000 830 H1060 M990 856 H1070", INK, 6))
    return b + ST(T(110, 90, "all of them had gone home to their tea", 52)) + AP(.6, T(640, 200, "They've none of them got a picture.", 56))


# ---------------------------------------------------------------- How Much You Mean It
@still((28, 28), "in", "")
def she_talks_all_the_way_over_it():
    b = jungle(.1, "night") + ST(at(1460, 560, 1.5, path("M-300 130 Q0 100 330 140", "none", 'stroke="#3b302c" stroke-width="34" stroke-linecap="round"') + path("M-100 120 Q-130 -120 0 -140 Q130 -120 100 120z", "#8a6240", E9) + path("M-80 -110 l-14 -56 l54 30 M80 -110 l14 -56 l-54 30", "#8a6240", E9) + "".join(circ(q, -60, 38, "#f4e2c9", E9) + circ(q, -60, 17, INK) for q in (-42, 42)) + path("M-12 -26 L0 4 L12 -26z", "#e6a53a", K))) + ST(ratna(480, 1110, 1.25)) + ST(camf(980, 960, .72))
    return b + ST(T(110, 90, "an owl starts up, right on top of her", 52)) + AP(.6, T(860, 1030, "She didn't say what bird it was.", 54))


@still((29, 29), "in", "")
def she_saved_the_camera():
    b = falls(.05) + ST(ledgek(840)) + ST(ratna(660, 1110, 1.2, shut=True)) + ST(camf(1140, 960, .8)) + ST(at(1560, 960, 1, path("M-120 -160 Q0 -200 110 -150 L90 140 H-80z", "#c98f66", E9) + ell(0, -20, 52, 40, RD, 'opacity=".85"') + "".join(line(f"M{-30 + i * 24} -40 l10 40", "#7a1f1a", 7) for i in range(3))))
    return b + ST(T(110, 90, "It was her knee that got it.", 56)) + AP(.6, T(860, 200, "She'd heard the yell, eleven seconds before.", 50))


@still((30, 30), "in", "")
def it_isnt_how_loud_it_is():
    b = desk_(960, 460) + ST(graph(960, 530, 1.12)) + ST(penk_(1480, 760, .9, 130))
    return b + ST(T(110, 90, "It isn't how loud it is.", 58)) + AP(.6, T(860, 1030, "It's how much you mean it.", 60))


@still((31, 31), "in", "")
def my_back_to_the_wall():
    b = baseml(.1) + ST(host(620, 1080, 1.3)) + ST(libd()) + ST(sheetk(1080, 560, ["1/5 s", "1/2 s", "2 s", "11 s", "", ""], .78, 3, 420, "", 52)) + ST(libr(1660, 1010, .75))
    return b + ST(T(110, 90, "I said a name that I don't generally say.", 50)) + AP(.6, T(860, 200, "There was a lot of room left at the bottom.", 48))


@still((32, 32), "in", "")
def four_minutes():
    b = falls(.06, "dusk") + ST(ledgek()) + ST(ratna(700, 1090, 1.3, shut=True, over="".join(line(f"M{q} -310 Q{q - 4} -270 {q + 2} -240", "#cfe6f0", 10) for q in (-38, 38)))) + ST(cup(1160, 960, 1.0) + cup(1420, 970, 1.0))
    return b + ST(T(110, 90, "the sort that you'd do into a towel", 52)) + AP(.6, T(860, 200, "I'd made myself a cup of tea.", 56))


@still((33, 33), "in", "")
def left_him_for_nothing():
    b = jungle(.08, "night") + ST(tentk(1420, 960, 1.0, True)) + ST(ratna(560, 1110, 1.3, cans=True)) + ST(recd(1080, 1010, .7, False)) + ST(circ(1080, 520, 230, "#e69a6b", 'opacity=".9"') + clip('<circle cx="1080" cy="520" r="226"/>', rect(840, 590, 480, 200, "#d9c4a5", E9) + adi4(1080, 640, .62, "up", smile=True)) + circ(1080, 520, 230, "none", E9))
    return b + ST(T(110, 90, "He's got a very loud voice, for four.", 52)) + AP(.6, B(110, 210, "A week.", 60))


@still((34, 34), "in", "rain|")
def up_to_the_shoulder():
    b = rect(0, 0, 1920, 1080, "#59706b", 'filter="url(#stone)"') + "".join(path(f"M{60 + i * 130} -20 Q{100 + i * 130} 400 {40 + i * 130} 1100", "none", f'stroke="{("#3f6a4a", "#4f7a4f")[i % 2]}" stroke-width="{26 + i % 3 * 8}"') + "".join(path(f"M{70 + i * 130} {120 + j * 190} q70 -40 110 10 q-60 50 -110 -10z", ("#5f8a5f", "#4f7a4f")[j % 2], K) for j in range(5)) for i in range(15)) + ST(ell(1080, 560, 190, 230, "#0f1413", E9)) + ST(hand(900, 560, 1.15, 74, *SK)) + ST(path("M820 340 q80 60 40 150 q100 -30 150 -160z M1190 330 q-20 120 60 190 q60 -100 20 -200z", "#5f8a5f", E9))
    return b + ST(T(110, 90, "She got to twenty-six, and there wasn't any wall.", 46)) + AP(.6, B(1180, 200, "Oh.", 70))


# ---------------------------------------------------------------- The Star
@still((35, 35), "in", "")
def shell_go_straight_to_it():
    b = cavek(.02) + ST(ratna(470, 1110, 1.15, hat=True, rim=ICE)) + ST(torch(800, 800, .9, -26))
    return b + ST(T(110, 90, "as big as a railway station", 56)) + AP(.6, T(860, 1012, "Each one's baby calls back.", 56))


@still((36, 36), "in", "")
def theres_a_picture():
    b = cavek(.02, bats=False) + mv("pulse:.06,6", glow(960, 560, 1000, 520, .4)) + ST(painting(960, 720, .84)) + ST(ell(960, 520, 780, 380, "#cfe6e0", 'opacity=".08"'))
    return b + ST(T(110, 90, "as high as a house, and done in red", 54)) + AP(.6, T(860, 1030, "They'd made the mouth wide open.", 54))


@still((37, 37), "in", "")
def somebodys_given_her_a_star():
    b = rect(0, 0, 1920, 1080, "#59524c", 'filter="url(#stone)"') + glow(960, 560, 900, 500, .5) + ST(clip('<rect x="0" y="0" width="1920" height="1080"/>', painting(960, 330, 2.3))) + ST(circ(960 + 62 * 2.8, 330 + (130 - 92 * 1.25) * 2.3, 1, "none"))
    return b + ST(T(110, 90, "They'd got their arms up.", 56)) + AP(.6, T(860, 1030, "It's a little star, said Ratna.", 56))


@still((38, 38), "in", "")
def i_am_the_first_one_who_knows():
    b = cavek(.04, bats=False) + ST(painting(1240, 640, .56)) + ST(ratna(470, 1110, 1.3, hat=True)) + ST(at(1680, 1000, 1, rect(-40, -20, 80, 40, "#e6a5b5", K) + path("M-40 0 l-44 -24 v48z M40 0 l44 -24 v48z", "#e6a5b5", K)))
    return b + ST(T(110, 90, "But they didn't know what it was, did they?", 48)) + AP(.6, T(860, 1030, "They hadn't measured it.", 58))


@still((39, 39), "in", "")
def good_night_whoever_you_are():
    b = cavek(.08, bats=False) + ST(painting(1130, 560, .6, .8)) + ST(tentk(960, 960, .8, True)) + ST(rect(1400, 850, 220, 130, "#8a6038", E9) + camf(1510, 800, .5)) + ST(parang(360, 1010, .8, -3)) + ST(tinr(1720, 1000, .55))
    return b + ST(T(110, 90, "right underneath the picture", 54)) + AP(.6, T(860, 1040, "Good night, whoever you are.", 54))


# ---------------------------------------------------------------- Three Days Early
@still((40, 40), "in", "")
def the_cave_was_empty():
    b = cavek(.06, bats=False) + ST(painting(1130, 600, .7)) + ST(ratna(420, 1110, 1.2)) + ST(at(700, 880, 1, line("M-90 60 L80 -60", INK, 26) + line("M-90 60 L80 -60", "#4f9ab5", 14) + rect(60, -96, 60, 34, "#ffffff", K)))
    return b + ST(T(110, 90, "ten past seven, on the sixteenth day", 54)) + AP(.6, T(860, 1012, "It was coming from the back wall.", 54))


@still((41, 41), "in", "")
def thirty_eight_minutes():
    b = baseml(.16, False) + ST(host(960, 1080, 1.4)) + ST(libd()) + ST(recd(400, 1000, .8, False)) + ST(clockw(1540, 420, .9, 7, 48))
    return b + ST(T(110, 90, "I won't do it for you.", 60)) + AP(.6, T(860, 1030, "until there wasn't any more", 56))


@still((42, 42), "in", "")
def how_long_have_i_got():
    b = desk_(960, 460) + ST(graph(760, 700, .92, True)) + ST(penk_(1500, 520, .9, 140))
    return b + ST(T(60, 90, "She meant it as sums.", 50)) + AP(.6, B(1180, 860, "How long have I got?", 56))


@still((43, 43), "in", "")
def go_home():
    b = cavek(.03, "#7ac4a5", bats=False) + ST(ratna(860, 1110, 1.3, hat=True, rim=ICE, side=-1)) + ST(at(1180, 900, 1, rect(-120, -220, 240, 320, "#a5783f", 'rx="40" stroke="#14181c" stroke-width="10"') + rect(-90, -80, 180, 120, "#c9a055", E9)))
    return b + ST(T(110, 90, "I said it out loud. I said, go home.", 54)) + AP(.6, T(860, 200, "There was a truck on a Thursday.", 54))


@still((44, 44), "in", "")
def i_knew_that_pop():
    b = desk_(960, 460) + ST(camf(860, 680, 1.4)) + ST("".join(circ(1420 + (i % 2) * 180, 560 + (i // 2) * 210, 62, "#d9e6f0", E9) + rect(1392 + (i % 2) * 180, 618 + (i // 2) * 210, 56, 44, "#c9a24a", K) for i in range(4)))
    return b + ST(T(110, 90, "It was one of her own bulbs. So it goes off.", 48)) + AP(.6, T(860, 1012, "She's not listening to the rest of it.", 50))


@still((45, 45), "in", "")
def it_will_have_been_the_knife():
    b = cavek(.05, bats=False) + ST(painting(1180, 600, .66)) + ST(ratna(470, 1110, 1.3)) + ST(parang(820, 980, 1.2, -10))
    return b + ST(T(110, 90, "Perhaps I just twist my knee again.", 54)) + AP(.6, T(860, 200, "They didn't look very happy, for people in church.", 44))


@still((46, 46), "in", "mist|")
def a_parcel_for_the_boy():
    b = falls(.03) + ST(ledgek()) + ST(ratna(480, 1100, 1.2, hat=True)) + ST(darsa(1500, 1100, .95)) + ST(at(980, 960, 1, rect(-190, -90, 380, 180, "#c9a578", E9) + line("M0 -90 V90 M-190 0 H190", "#7a5230", 9) + text(-160, -36, "Adi, Surabaya", 34, INK, IT)))
    return b + ST(T(110, 90, "The plates came off the shelf.", 56)) + AP(.6, T(860, 200, "She'd not said a word to him about Friday.", 48))


# ---------------------------------------------------------------- The Flash
@still((47, 47), "in", "")
def friday():
    b = baseml(.12) + ST(libd(800)) + ST(reelk(620, 760, 1.9, "10") + reelk(1300, 760, 1.9, "11")) + ST(at(960, 1000, 1, circ(-70, 0, 34, "none", 'stroke="#c9a24a" stroke-width="16"') + line("M-36 0 H100 M70 0 V34 M96 0 V30", "#c9a24a", 16)))
    return b + ST(T(110, 90, "two reels left in the tin", 56)) + AP(.6, T(860, 200, "He's getting nearer, she said.", 56))


@still((48, 48), "in", "")
def nine_minutes_past():
    b = cavek(.16, bats=False) + ST(painting(1180, 560, .62, .45)) + ST(ratna(560, 1110, 1.25, rim=ICE)) + ST(camf(980, 900, .7)) + mv("pass:-1500,-200,7", "".join(path(f"M{1400 + i * 120} {600 + (i % 3) * 60} q-20 -24 -44 -6 q20 0 44 20 q24 -20 44 -20 q-24 -18 -44 6z", "#0c0e10") for i in range(8)))
    return b + ST(T(110, 90, "It's nine minutes past.", 58)) + AP(.6, T(860, 1030, "It was right on time.", 62))


@still((49, 49), "in", "")
def oh_hes_a_mother():
    b = cavek(.02, bats=False) + ST(ahool(1090, 560, .92, 0, 0, True)) + ST(ratna(330, 1120, 1.05, rim=ICE))
    return b + ST(T(110, 90, "It hadn't got a mark on it.", 56)) + AP(.6, B(110, 210, "Oh. He's a mother.", 60))


@still((50, 50), "in", "")
def shed_got_her_picture():
    b = rect(0, 0, 1920, 1080, "#e9f1f5") + ST(path("M0 0 H1920 V1080 H1800 Q1760 260 960 160 Q160 260 120 1080 H0z", "#b9c6cc")) + ST(painting(960, 560, .8, .35)) + ST(ahool(960, 520, 1.05, 0, 1, True, True)) + ST(camf(420, 1000, .8, True))
    return b + ST(T(110, 90, "And there was the pop.", 58)) + AP(.6, T(860, 1012, "She was standing in the way out.", 56))


@still((51, 51), "in", "")
def it_opened_its_mouth():
    b = cavek(.05, bats=False) + ST(ahool(1000, 600, 1.0, 1, 1, True, True, True)) + mv("pulse:.2,3", "".join(ell(1000, 480, 420 + i * 200, 240 + i * 110, "none", f'stroke="#ffe9a8" stroke-width="12" opacity="{.5 - i * .13:.2f}"') for i in range(3))) + ST(parang(260, 1010, .9, 8))
    return b + ST(T(110, 90, "She only hit it the once.", 58)) + AP(.6, T(860, 1030, "I knew it to the second.", 60))


@still((52, 52), "in", "")
def that_was_me():
    b = cavek(.1, bats=False) + ST(at(560, 960, 1, f'<g transform="rotate(-62)">{ratna(0, 160, 1.1, rim=ICE)}</g>')) + ST(path("M-60 990 Q700 930 1980 990 V1160 H-60z", "#3a4040", E9)) + ST(recd(1300, 1000, .85, False)) + ST(rect(880, 900, 44, 130, "#33383c", E9) + ell(902, 890, 36, 44, "#8a949a", E9))
    return b + ST(T(110, 90, "It never made it before, did it?", 56)) + AP(.6, B(1060, 330, "I did it. That was me.", 60))


@still((53, 53), "in", "")
def asking_her_to_go():
    b = jungle(.12, "night") + ST(tentk(640, 980, .95, True)) + ST(path("M840 170 Q1300 120 1980 190 V250 Q1300 190 840 220z", "#3b302c", E9)) + ST(hangk(1380, 210, .86, True, 1))
    return b + ST(T(110, 90, "the worst thing that was ever done to it", 52)) + AP(.6, T(860, 1030, "I think it might've been asking her to go.", 48))


# ---------------------------------------------------------------- Reel Eleven
@still((54, 54), "in", "")
def twenty_six_that_ive_got_left():
    b = cavek(.1, bats=False) + ST(at(620, 760, 1.3, circ(0, 0, 150, "#c9a24a", E9) + rect(-60, -290, 120, 150, "#6b4326", E9) + rect(-60, 140, 120, 150, "#6b4326", E9)) + clockw(620, 760, .95, 7, 22)) + ST(reelk(1330, 760, 1.5, "11"))
    return b + ST(T(110, 90, "She was very sorry about the mess.", 54)) + AP(.6, T(860, 200, "that's twenty-six that I've got left", 54))


@still((55, 55), "in", "")
def it_isnt_a_star():
    b = rect(0, 0, 1920, 1080, "#59524c", 'filter="url(#stone)"') + glow(960, 620, 620, 440, .9) + ST(at(1000, 640, 5.2, path("M0 -50 V20 L-20 70 M0 20 L20 70 M0 -34 L44 -70", "none", f'stroke="{OCH}" stroke-width="12" stroke-linecap="round"') + circ(0, -84, 20, OCH) + path("M-34 -100 H34", "none", f'stroke="{OCH}" stroke-width="10"') + "".join(line(f"M64 -92 l{20 * math.cos(a):.0f} {20 * math.sin(a):.0f}", OCH, 8) for a in (0, .79, 1.57, 2.36, 3.14, 3.93, 4.71, 5.5)) + line("M-22 38 L2 30", "#e6d2b5", 7))) + ST("".join(at(q, 760, 3.0, path("M0 -50 V20 L-20 64 M0 20 L20 64 M0 -36 L-34 -60 L-18 -88 M0 -36 L34 -60 L18 -88", "none", f'stroke="{OCH}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"') + circ(0, -84, 19, OCH)) for q in (300, 560, 1560, 1790)))
    return b + ST(T(110, 90, "They've got their hands over their ears.", 48)) + AP(.6, T(860, 1030, "It isn't a star. It's a flash.", 58))


@still((56, 56), "in", "")
def so_i_was_the_first():
    b = cavek(.05, "#d9a55a", bats=False) + ST(painting(960, 600, .7)) + ST(line("M1500 1000 L1360 120 M1600 1000 L1460 120", "#8a6038", 18) + "".join(line(f"M{1486 - i * 17.5:.0f} {910 - i * 110} l100 0", "#8a6038", 14) for i in range(8))) + ST(at(1500, 520, 1, path("M-40 160 Q-60 0 0 -30 Q60 0 40 160z", "#7a4a34", E9) + circ(0, -80, 44, "#8a5a3f", E9) + path("M-46 -90 Q0 -150 46 -90 Q40 -130 0 -136 Q-40 -130 -46 -90z", "#1a1512", E9) + line("M-20 0 L-120 -60", "#7a4a34", 28)))
    return b + ST(T(110, 90, "five thousand years, and a ladder", 54)) + AP(.6, T(860, 1030, "I'm the only one who had to be told.", 52))


@still((57, 57), "in", "")
def ever_so_good():
    b = cavek(.12, bats=False) + ST(tinr(960, 960, 1.6, False, True)) + ST(at(560, 960, 1, rect(-60, -120, 120, 140, "#33383f", E9) + rect(-60, -90, 120, 60, "#e6c04a", K) + rect(-26, -150, 52, 30, "#33383f", K))) + ST(hand(1420, 900, .9, -50, *SK))
    return b + ST(T(110, 90, "It's the only one that there is.", 56)) + AP(.6, T(860, 200, "I wish that I'd shouted a bit louder.", 52))


@still((58, 58), "in", "")
def whos_that_calling_his_mother():
    b = cavek(.1, bats=False) + mv("pulse:.15,5", glow(1240, 560, 460, 420, .7)) + ST(painting(1240, 560, .5, .5)) + ST(ratna(480, 1110, 1.25, rim=ICE, shut=False))
    return b + ST(B(1080, 720, "Ibu?", 76)) + AP(1.2, T(110, 90, "Who's that? Who's that calling his mother?", 50))


@still((59, 59), "in", "")
def youre_so_tall():
    b = cavek(.03, bats=False) + mv("pulse:.1,5", glow(1240, 640, 620, 560, 1)) + ST(f'<g opacity=".82">{adi(1240, 1100, 1.45)}</g>') + ST(ratna(430, 1120, 1.1, smile=True))
    return b + ST(T(110, 90, "He said that he'd shout.", 58)) + AP(.6, B(110, 220, "Oh, look at you. You're so tall.", 52))


@still((60, 60), "in", "")
def i_heard_you_the_very_first_time():
    b = baseml(.12, False) + ST(libd()) + ST(recd(640, 1000, 1.1, False)) + ST(at(1340, 1000, 1.3, path("M-150 -20 Q-160 -210 0 -216 Q160 -210 150 -20", "none", 'stroke="#59636b" stroke-width="26"') + rect(-190, -80, 80, 130, "#33383c", 'rx="30" stroke="#14181c" stroke-width="10"') + rect(110, -80, 80, 130, "#33383c", 'rx="30" stroke="#14181c" stroke-width="10"')))
    return b + ST(B(110, 180, "I'm here, sweetheart. I heard you.", 56)) + AP(.6, T(860, 1040, "It wasn't for me.", 60))


# ---------------------------------------------------------------- Hat
@still((61, 61), "in", "")
def he_was_given_a_wooden_whistle():
    b = desk_(960, 460) + ST(sheetk(330, 190, ["Surabaya, November 2004.", "I teach geography.", "I'd been told that she'd", "gone off with somebody."], 1.02, -2, 900, "Mr. A. Suhendra", 50)) + ST(whist(1530, 760, .9))
    return b + ST(T(110, 90, "a letter, in the bottom of the tin", 54)) + AP(.6, T(860, 1012, "Pak Darsa had buried her by the stream.", 48))


@still((62, 62), "in", "")
def a_couple_of_small_ones():
    b = falls(.02, "dusk") + ST(ahool(1000, 420, .5, wound=True) + ahool(1560, 560, .24) + ahool(1370, 700, .2)) + ST(ledgek()) + ST(euis(400, 1100, 1.15, old=True, baby=False, side=1))
    return b + ST(T(110, 90, "It's got a bad wing.", 58)) + AP(.6, T(860, 1012, "Nobody's heard it since, not once.", 54))


@still((63, 63), "in", "")
def thirty_six_of_them_all_gray():
    b = wall("#c9b99a", .04) + ST("".join(rect(250 + (i % 12) * 120, 200 + (i // 12) * 150, 100, 110, "#fbfaf4", K) + rect(258 + (i % 12) * 120, 208 + (i // 12) * 150, 84, 72, ("#8f9499", "#9a9fa3", "#858a8f")[i % 3]) for i in range(36))) + ST(rect(-60, 820, 2040, 340, "#7a5a3f", E9)) + ST(at(480, 830, 1, circ(0, -140, 110, "#5fa5c9", E9) + path("M-60 -200 q50 -30 70 20 q-10 50 -60 40z M20 -120 q50 -10 50 40 q-40 40 -60 -10z", "#7ab565", K) + rect(-60, -30, 120, 30, "#8a6038", E9)))
    return b + ST(T(110, 90, "gray, from one end to the other", 54)) + AP(.6, T(860, 1012, "He put them up over his desk.", 56))


@still((64, 64), "in", "")
def there_wasnt_any_echo():
    b = cavek(.03, bats=False) + ST(painting(1200, 580, .68)) + ST(adi(520, 1110, 1.3, side=1))
    return b + ST(T(110, 90, "He shouted for her.", 60)) + AP(.6, T(860, 1030, "There wasn't any echo at all.", 58))


@still((65, 65), "in", "rain|")
def id_left_it_in_the_truck():
    b = jungle(.05) + ST(trk(1120, 940, 1.05)) + ST(at(1390, 770, .9, path("M-150 0 Q0 -46 150 0 Q80 26 0 26 Q-80 26 -150 0z M-76 -12 Q-60 -100 0 -102 Q60 -100 76 -12z", "#d9b56a", E9))) + ST(adi(400, 1110, 1.15, side=1))
    return b + ST(T(110, 90, "She was quite right, by the way. It was pouring.", 48)) + AP(.6, T(860, 1030, "I'd left it in the truck.", 60))
