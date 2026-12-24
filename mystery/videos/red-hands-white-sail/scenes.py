# Scenes for red hands white sail: one picture per paragraph.

HH = ("#c79a80", "#4a5564")
OM = ("#d9a57c", "#6b7f8a")


# ---------------------------------------------------------------- Red Hands
@still((1, 1), "in", "")
def nine_years_for_a_sail():
    b = shedm(.12) + ST(man(560, 1110, 1.3)) + ST(redarm(1120, 560, 1.15, -8) + redarm(1500, 560, 1.15, 8, True))
    return b + ST(T(110, 90, "He'd done nine years for killing a girl.", 54)) + AP(.6, T(860, 200, "All he'd done was help her wash a sail.", 52))


@still((2, 2), "in", "")
def i_lost_my_nerve():
    b = yard(.02) + ST(man(620, 1080, 1.2, old=True)) + ST(table_()) + ST(melon(1100, 960, 1.0)) + ST(at(1560, 980, 1, rect(-170, -120, 340, 220, "#d9b98a", E9) + path("M-170 -120 L0 10 L170 -120", "none", E9)))
    return b + ST(T(110, 90, "a boat repair yard, August 2022", 54)) + AP(.6, T(860, 200, "I'd meant to hand it to him at the gate.", 50))


@still((3, 3), "in", "")
def one_finger_at_a_time():
    b = yard(.05) + ST(man(520, 1110, 1.25, old=True)) + ST(hand(1100, 560, 1.15, -6, *OM) + hand(1460, 560, 1.15, 6, *OM, True))
    return b + ST(T(110, 90, "He'd put his bench so that his back was to it.", 48)) + AP(.6, T(860, 200, "very clean hands", 62))


@still((4, 4), "in", "")
def hed_never_seen_old_men_look_like_that():
    b = seaw("dusk", .02, False, 520) + ST("".join(at(240 + i * 290, 640 + (i % 2) * 60, .42, boatk(0, 0, 1) + aboard("".join(vill(j * 2 + 1, -120 + j * 220, 40, .55) for j in range(2))) + path("M-330 -90 Q-300 60 -200 80 H200 Q300 60 330 -90 Q0 -40 -330 -90z", "#b5804f", E9)) for i in range(6))) + ST(man(420, 1120, 1.15))
    return b + ST(T(110, 90, "June 1974, dead calm", 56)) + AP(.6, T(860, 200, "eleven boats, rowing like mad", 56))


@still((5, 5), "in", "")
def dont_call_it_anything():
    b = seaw("dusk", .04, False, 620) + ST(ell(1180, 60, 520, 120, "#6b6f80", E9)) + ST(path("M1130 120 Q1160 360 1120 640 H1230 Q1200 360 1250 120z", "#a5adb9", E9)) + mv("jitter:3", "".join(path(f"M{1130 + (i % 2) * 20} {220 + i * 90} q50 34 90 0", "none", f'stroke="{SCL}" stroke-width="30" stroke-linecap="round"') for i in range(5))) + ST(who(480, 1110, 1.2, "#d9a57c", "#1d1917", "messy", "#c9a55a", GOLD, 1, hat=("cap", "#33485f")))
    return b + ST(T(110, 90, "like a rope let down out of a cloud", 52)) + AP(.6, B(110, 210, "Whatever you do, don't shout.", 50))


@still((6, 6), "in", "")
def its_only_june():
    b = jetty(.03) + ST("".join(vill(i * 2, 180 + i * 260, 900, .72, shut=i % 2 == 0) for i in range(7)) + rect(-60, 880, 2040, 60, "#8a6a4a", E9)) + ST(vill(4, 960, 1130, 1.1))
    return b + ST(T(110, 90, "They counted the boats, and then the heads.", 50)) + AP(.6, B(1180, 200, "It's only June. It's early.", 52))


@still((7, 7), "in", "")
def it_had_been_taking_men():
    b = seaw("storm", .03, False, 520, True) + ST(loops(700, 820, 1.0)) + ST(at(1620, 860, .7, boatk(0, 0, 1))) + ST(harp(420, 960, .7, -24))
    return b + ST(T(110, 90, "always just ahead of the bad weather", 52)) + AP(.6, T(860, 200, "They'd tried harpoons, and dynamite.", 52))


@still((8, 8), "in", "")
def it_didnt_say_what_the_boat_was_for():
    b = desk_(960, 460) + ST(sheetk(300, 180, ["One small boat, one mast.", "Before the summer.", "I can pay in rice."], 1.0, -2, 900, "", 54)) + ST(rect(1080, 420, 620, 520, "#fbf6e8", E9) + shipd(1390, 720, 1.2)) + ST(penk_(860, 860, .8, 140))
    return b + ST(T(110, 90, "a letter, that May, from a nun", 54)) + AP(.6, T(860, 1012, "It didn't say what the boat was for.", 52))


# ---------------------------------------------------------------- What the Monk Said
@still((9, 9), "in", "")
def when_that_opens_i_shall_need_my_boat():
    b = hermit(.02, "day", False) + ST(jiwol(1000, 1110, 1.2)) + ST(man(1560, 1120, 1.1, side=-1))
    return b + ST(B(110, 60, "When that opens, I shall need my boat.", 48)) + AP(.6, T(860, 260, "up four hundred steps", 54))


@still((10, 10), "in", "")
def as_smooth_as_a_cup():
    b = shedm(.06) + ST(path("M200 520 Q700 420 1980 560 V980 Q900 1000 420 900 Q240 760 200 520z", "#a5764a", E9) + "".join(path(f"M{230 + i * 26} {600 + i * 90} Q900 {560 + i * 100} 1980 {650 + i * 84}", "none", 'stroke="#6b4a2c" stroke-width="9"') for i in range(4))) + ST(path("M300 800 Q360 770 430 840 L400 880 Q340 830 312 840z", "#6b4326", E9)) + ST(hand(520, 780, .95, -40, "#d9a57c", "#4f6b82")) + ST(at(1240, 420, 1, rect(-26, -100, 52, 150, "#fbf6e8", E9) + path("M0 -106 Q-22 -140 0 -180 Q22 -140 0 -106z", "#ff9a3a", K)))
    return b + ST(T(110, 90, "I knew what that was. That's from a rope.", 50)) + AP(.6, T(860, 1012, "There's nobody under the water to pull.", 50))


@still((11, 11), "in", "rain|")
def you_wont_thank_me_for_this():
    b = hermit(.08, "day", True) + ST(monk(1000, 1110, 1.3))
    return b + ST(T(110, 90, "the summer of 1961", 56)) + AP(.6, B(1080, 200, "You won't thank me for this.", 50))


@still((12, 12), "in", "")
def it_wants_to_be_a_dragon():
    b = rect(0, 0, 1920, 1080, "#26445a") + rect(0, 860, 1920, 220, "#59604a", E9) + "".join(path(f"M{100 + i * 230} 880 q-30 -90 10 -170 q40 -80 0 -170", "none", 'stroke="#4f7a4f" stroke-width="20" stroke-linecap="round"') for i in range(9)) + ST(path("M640 800 Q900 900 1100 800 Q1300 700 1500 800 Q1700 880 1980 780", "none", 'stroke="#14181c" stroke-width="150"') + path("M640 800 Q900 900 1100 800 Q1300 700 1500 800 Q1700 880 1980 780", "none", f'stroke="{SCL}" stroke-width="130"')) + ST(at(560, 740, 1.0, shead(shut=True))) + mv("rise:300,5", "".join(circ(300 + i * 40, 640 - i * 30, 10 + i % 3 * 5, "none", 'stroke="#a5d0e0" stroke-width="6"') for i in range(6)))
    return b + ST(T(110, 90, "on the bottom for a thousand years", 54)) + AP(.6, T(860, 1012, "And what do you suppose he shouted?", 54))


@still((13, 13), "in", "")
def seventeen_men():
    b = cliff(.04) + ST("".join(at(110 + (i % 9) * 100, 800 + (i // 9) * 170, 1, path("M-36 0 V-90 Q-36 -130 0 -130 Q36 -130 36 -90 V0z", "#a5a99f", E9)) for i in range(17))) + ST(vill(0, 1300, 1120, .9) + vill(2, 1530, 1120, .9) + vill(6, 1760, 1120, .9))
    return b + ST(T(110, 90, "There weren't bodies under most of them.", 50)) + AP(.6, T(860, 200, "They could all count.", 60))


@still((14, 14), "in", "")
def room_in_the_boat_for_a_blanket():
    b = rect(0, 0, 1920, 1080, "#b59a78") + rect(0, 780, 1920, 300, "#8a6a4a", E9) + ST(mija(620, 1110, 1.3)) + ST(rect(1080, 700, 700, 60, "#7a5a3f", E9) + rect(1180, 480, 150, 220, "#7a4a2f", E9) + clockw(1255, 570, .5, 8, 20)) + ST(at(1560, 700, 1.3, ell(0, -50, 90, 56, "#d98a3a", E9) + circ(-80, -100, 40, "#d98a3a", E9) + path("M-112 -126 l-4 -34 l28 16 M-60 -134 l14 -30 l14 34", "#d98a3a", K) + path("M80 -30 Q140 -20 130 -90", "none", 'stroke="#d98a3a" stroke-width="18" stroke-linecap="round"') + line("M-96 -100 h14 M-74 -100 h12", INK, 6)))
    return b + ST(T(110, 90, "with a clock and a cat", 58)) + AP(.6, B(110, 210, "Would there be room for a blanket?", 50))


@still((15, 15), "in", "")
def with_the_toes_to_the_sea():
    b = beach(.03, "dawn") + ST(at(1300, 860, .9, boatk(0, 0, 1, None, True))) + ST(shoesk(480, 830, .9))
    return b + ST(T(110, 90, "It was empty, and there was a bit of rope.", 50)) + AP(.6, T(860, 1012, "a pair of shoes, side by side", 56))


@still((16, 16), "in", "")
def and_it_worked():
    b = jetty(.03, "day") + ST("".join(line(f"M{100 + j * 900} {260 + 0 * j} H{860 + j * 900}", INK, 9) + "".join(at(160 + j * 900 + i * 110, 264, .7, path("M-40 0 L0 -20 L40 0 L30 120 H-30z", "#e6b5a5", E9) + "".join(line(f"M{-24 + k * 12} 120 V190", "#e6b5a5", 9) for k in range(5))) for i in range(7)) for j in range(2))) + ST(vill(1, 420, 1120, 1.1, side=-1) + vill(2, 1500, 1120, 1.1, side=1))
    return b + ST(T(110, 90, "a whole year with not so much as a cap lost", 50)) + AP(.6, T(860, 1012, "And they couldn't stand each other.", 54))


@still((17, 17), "in", "")
def the_second_selection():
    b = desk_(960, 460) + ST(rect(380, 190, 1160, 720, "#4f7a5a", E9) + path("M380 190 V150 H760 L800 190z", "#4f7a5a", E9) + rect(500, 330, 920, 460, "#fbf6e8", E9) + text(560, 440, "the second selection", 58, INK, BD) + text(560, 560, "the carpenter", 58, INK, BD) + line("M560 640 H1340 M560 700 H1240", "#a5a59a", 10))
    return b + ST(T(110, 90, "wedged behind some tide tables", 54)) + AP(.6, T(860, 1012, "I ate my melon. I said, go on.", 54))


# ---------------------------------------------------------------- The Headman's Daughter
@still((18, 18), "in", "")
def he_smelled_it_before_he_saw_it():
    b = hermit(.03, "dusk") + ST(boatk(1240, 980, 1.0)) + ST(man(760, 1120, 1.05))
    return b + ST(T(110, 90, "the twenty-sixth of June", 56)) + AP(.6, T(860, 1012, "By that night the wind had got up.", 54))


@still((19, 19), "in", "")
def its_that_time_again():
    b = shedm(.08) + "".join(path(f"M{i * 240 - 40} 90 Q{i * 240 + 80} 260 {i * 240 + 200} 90", "none", 'stroke="#8a7a5a" stroke-width="7"') for i in range(9)) + ST(yun(960, 960, 1.1)) + ST("".join(vill(i, 160 + i * 320, 1130, .9) for i in range(6)))
    return b + ST(B(110, 170, "It's that time again.", 54)) + AP(.6, B(1000, 290, "You can have mine when I'm dead.", 48))


@still((20, 20), "in", "")
def ill_go_father():
    b = shedm(.05) + ST(path("M-60 1000 Q300 820 760 900 Q1200 820 1980 980 V1160 H-60z", "#6b7a6b", E9) + "".join(path(f"M{i * 130} 1080 q60 -90 130 -110 M{i * 130 + 60} 1100 q50 -60 110 -60", "none", 'stroke="#4a5a4f" stroke-width="7"') for i in range(15))) + ST(suno(860, 1090, 1.35))
    return b + ST(B(1120, 230, "I'll go, father.", 60)) + AP(.6, T(110, 90, "She'd been ashamed of that bed for a year.", 50))


@still((21, 21), "in", "")
def hold_on_to_him_until_its_done():
    b = shedm(.1) + ST(suno(1080, 1000, 1.25)) + ST(at(760, 1160, 1, yun(0, 0, 1.15, side=1, shut=True, tears=True)))
    return b + ST(T(110, 90, "he used to do her hair himself, badly", 52)) + AP(.6, B(960, 200, "Would somebody please hold on to him?", 48))


@still((22, 22), "in", "")
def a_very_stupid_young_man():
    b = yard(.05) + ST(man(1250, 1080, 1.2, old=True)) + ST(table_()) + ST(melon(700, 960, .8)) + ST(at(360, 970, 1, rect(-150, -110, 300, 200, "#d9b98a", E9) + path("M-150 -110 L0 10 L150 -110", "none", E9)))
    return b + ST(T(110, 90, "I thought, do it now, put it on the bench.", 50)) + AP(.6, B(960, 190, "I was a very stupid young man.", 50))


@still((23, 23), "in", "")
def i_knew_exactly_where_id_stand():
    b = shedm(.12, False) + ST(rect(1160, 520, 460, 460, "#59453a", E9) + path("M1220 980 V760 Q1390 640 1560 760 V980z", "#1f1512", E9)) + mv("flicker:.2", glow(1390, 860, 560, 420, 1) + path("M1300 970 Q1270 860 1340 800 Q1360 860 1400 780 Q1500 860 1470 970z", "#ff9a3a", K)) + ST(man(460, 1110, 1.2)) + ST(harp(1000, 700, .85, -14))
    return b + ST(T(110, 90, "two meters long, with a barb on it", 54)) + AP(.6, T(860, 200, "He'd burned his thumb.", 56))


@still((24, 24), "in", "")
def the_bravest_person_i_ever_saw():
    b = cliff(.03, "night") + ST(circ(1500, 230, 80, "#fdf3d0", K)) + ST(at(1600, 700, .35, boatk(0, 0, 1))) + ST(suno(860, 1110, 1.15, rim=ICE)) + ST(man(340, 1110, 1.2, rim=ICE)) + ST(harp(330, 620, .42, -30))
    return b + ST(T(110, 90, "She nearly went off the edge.", 54)) + AP(.6, B(960, 330, "Who are you?", 58))


@still((25, 25), "in", "")
def that_its_the_snake_im_afraid_of():
    b = cliff(.05, "night") + ST(suno(960, 1110, 1.45, rim=ICE))
    return b + ST(B(110, 60, "What makes you think that it's the snake I'm afraid of?", 44)) + AP(.6, T(860, 260, "He'd heard her perfectly well.", 56))


# ---------------------------------------------------------------- In Her Dress
@still((26, 26), "in", "")
def it_didnt_do_up():
    b = shedm(.04) + ST(man(660, 1110, 1.35, dress=True)) + ST(suno(1360, 1110, 1.15, side=-1, smile=True))
    return b + ST(T(110, 90, "He'd got a neck like a post.", 56)) + AP(.6, T(860, 200, "She was having to work at not laughing.", 50))


@still((27, 27), "in", "rain|")
def i_had_to_not_turn_round():
    b = beach(.05, "storm") + ST(at(1180, 760, .8, aboard(man(0, -30, .85, dress=True)) + boatk(0, 0, 1))) + ST(shoesk(420, 830, .7, "#59402a")) + ST(yun(760, 1120, .95, side=1, tears=True))
    return b + ST(T(110, 90, "He went into the sea up to his chest.", 52)) + AP(.6, T(860, 200, "calling her by a baby name", 56))


@still((28, 28), "in", "")
def and_it_shut_its_eyes():
    b = seaw("storm", .02, False, 480, False) + ST(loops(1290, 760, .8, 2)) + ST(at(620, 860, 1.0, aboard(man(-60, 30, .9, dress=True, side=1)) + boatk(0, 0, 1))) + ST(neckk(1130, 640, .95, shut=True))
    return b + ST(T(110, 90, "as if somebody had shut a door", 54)) + AP(.6, T(860, 1012, "It put its chin down on the side of the boat.", 46))


@still((29, 29), "in", "")
def his_harpoon_had_gone_with_it():
    b = seaw("storm", .08, False, 520, True) + ST(neckk(1080, 700, 1.05, fork=True, sad=1)) + ST(at(420, 640, .75, f'<g transform="rotate(-42)">{boatk(0, 0, 1)}</g>')) + mv("fall:200,2", "".join(ell(300 + i * 160, 500 + (i % 3) * 60, 12, 26, "#d9e8f0") for i in range(9)))
    return b + ST(T(110, 90, "It made a noise like a ferry.", 56)) + AP(.6, T(860, 1012, "What sort of an animal shuts its eyes?", 50))


@still((30, 30), "in", "")
def in_his_spare_trousers():
    b = beach(.05, "night") + ST("".join(vill(i, 200 + i * 300, 960, .66, rim=ICE) for i in range(6))) + ST(rect(-60, 950, 2040, 220, "#4a4f5a")) + ST(suno(700, 1120, 1.15, rim=ICE)) + ST(yun(1180, 1120, 1.15, tears=True, smile=True))
    return b + ST(T(110, 90, "The wind had dropped.", 58)) + AP(.6, T(860, 200, "things you shouldn't have been in the room for", 46))


@still((31, 31), "in", "")
def and_then_id_be_yours_would_i():
    b = beach(.06, "night") + ST(suno(520, 1110, 1.2, rim=ICE)) + ST(yun(960, 1110, 1.15, smile=True)) + ST(man(1420, 1110, 1.2, side=-1, smile=True))
    return b + ST(B(860, 170, "She's yours.", 58)) + AP(.6, B(110, 310, "And then I'd be yours, would I?", 48)) + ST(T(110, 90, "Everybody clapped.", 56))


@still((32, 32), "in", "")
def white_or_red():
    b = seaw("night", .02, False, 600) + ST(at(620, 820, .85, boatk(0, 0, 1, "#fbfaf4"))) + ST(at(1380, 820, .85, boatk(0, 0, 1, DYE)))
    return b + ST(T(110, 90, "He'd need a hundred days.", 56)) + AP(.6, T(430, 1012, "alive", 58)) + AP(1.2, T(1290, 1012, "dead", 58))


@still((33, 33), "in", "")
def doesnt_look_at_his_sail():
    pg = lambda x, body, c: rect(x, 200, 480, 660, "#f7e9c9", E9) + rect(x + 30, 230, 420, 600, c, K) + clip(f'<rect x="{x + 34}" y="234" width="412" height="592"/>', body)
    b = desk_(960, 460) + ST(pg(180, rect(180, 560, 480, 300, "#4f93ab") + at(420, 660, .5, boatk(0, 0, 1, "#fbfaf4")) + at(520, 720, .3, loops(0, 0, 1, 2)), "#cfe6ee") + pg(720, rect(720, 560, 480, 300, "#4f93ab") + at(960, 660, .5, boatk(0, 0, 1, DYE)), "#f0c9a0") + pg(1260, rect(1260, 640, 480, 220, "#7ab565") + myrt(1510, 770, .6), "#cfe6ee"))
    return b + ST(T(110, 90, "You'll have heard that one.", 56)) + AP(.6, T(860, 1012, "What sort of a sailor doesn't look at his sail?", 46))


# ---------------------------------------------------------------- Forty Days
@still((34, 34), "in", "")
def he_put_my_thumb_on_the_first_one():
    b = desk_(960, 460) + ST(stickk(980, 520, 1.15, 40)) + ST(hand(330, 740, .95, 12, *HH))
    return b + ST(T(110, 90, "a notch in it for every day", 56)) + AP(.6, T(860, 1012, "He'd got a second harpoon, and a speech.", 50))


@still((35, 35), "in", "")
def i_thought_that_i_was_lucky():
    b = seaw("storm", .02, False, 520) + ST(loops(1080, 720, .9)) + ST(at(820, 560, .7, path("M150 300 Q60 160 120 -20 L330 -20 Q290 180 400 300z", SCL, E9) + at(140, -20, 1, shead()))) + ST(at(330, 900, .75, boatk(0, 0, 1, "#fbfaf4")))
    return b + ST(T(110, 90, "It never went faster than he could sail.", 50)) + AP(.6, T(860, 1012, "An hour later, there'd be a wind.", 54))


@still((36, 36), "in", "")
def a_finger_on_her_lips():
    b = seaw("day", .02, False, 520) + ST(path("M-60 760 Q300 640 700 760 Q1100 860 1980 780 V1160 H-60z", "#c9b98a", E9)) + ST(path("M1000 880 Q1300 980 1500 880 Q1700 800 1980 880", "none", 'stroke="#14181c" stroke-width="140"') + path("M1000 880 Q1300 980 1500 880 Q1700 800 1980 880", "none", f'stroke="{SCL}" stroke-width="122"')) + ST(at(930, 860, .95, shead(shut=True, mark=True))) + ST(mija(420, 1110, 1.15, side=1, over=rect(-56, -196, 112, 90, "#bd7f56", E9 + ' rx="34"') + path("M-14 -190 V-262 Q0 -284 14 -262 V-190", "#bd7f56", E9) + rect(-46, -112, 92, 200, "#e6e2d4", E9))) + ST(at(1500, 330, 1, "".join(ell(q, p, r_, r_ * .6, "#d3d8da", 'opacity=".7"') for q, p, r_ in ((0, 180, 40), (20, 110, 60), (-10, 20, 80)))))
    return b + ST(T(110, 90, "On the fortieth day there was smoke.", 54)) + AP(.6, T(860, 200, "She'd put her finger on her lips.", 54))


@still((37, 37), "in", "")
def the_idiot_with_the_fork():
    b = seaw("day", .04, False, 480) + ST(path("M-60 780 Q900 700 1980 800 V1160 H-60z", "#c9b98a", E9)) + ST(mija(560, 1110, 1.25, side=1, smile=True)) + ST(man(1440, 1110, 1.2, side=-1)) + ST(at(1000, 960, 1, path("M-80 -40 H80 Q70 50 0 50 Q-70 50 -80 -40z", "#8a5a3f", E9) + ell(0, -40, 80, 20, "#e6c98a", K)))
    return b + ST(B(110, 180, "Are you the idiot with the fork?", 52)) + AP(.6, T(860, 90, "She'd been dead for a year.", 56))


@still((38, 38), "in", "")
def it_tells_them_to_go_home():
    b = seaw("storm", .03, False, 520, True) + ST(neckk(760, 660, .9)) + ST(at(260, 860, .6, boatk(0, 0, 1) + aboard(vill(1, 0, 40, .7)) + path("M-330 -90 Q-300 60 -200 80 H200 Q300 60 330 -90 Q0 -40 -330 -90z", "#b5804f", E9))) + ST(path("M1500 0 L1420 260 L1520 260 L1440 520", "none", 'stroke="#ffe9a8" stroke-width="22" stroke-linejoin="round"'))
    return b + ST(T(110, 90, "It can't stand to see anybody go out in that.", 48)) + AP(.6, T(860, 1012, "It had gone in after them, every time.", 52))


@still((39, 39), "in", "")
def it_only_wanted_to_know_which_way():
    b = seaw("night", .02, False, 560) + ST(at(1340, 820, .9, aboard(mija(-130, 10, .72, rim=ICE), -40) + boatk(0, 0, 1))) + ST(at(700, 760, .85, shead())) + ST(path("M580 830 Q800 960 1050 780", "none", 'stroke="#14181c" stroke-width="22"') + path("M580 830 Q800 960 1050 780", "none", 'stroke="#d9b56a" stroke-width="13"'))
    return b + ST(T(110, 90, "like a dog holds its lead", 56)) + AP(.6, T(860, 200, "She had never been asked before.", 56))


@still((40, 40), "in", "")
def with_my_fork_in_its_neck():
    b = desk_(960, 460) + ST(rect(260, 190, 1400, 720, "#f4f6ee", E9) + "".join(line(f"M260 {190 + i * 60} H1660", "#b5d6cc", 4) for i in range(1, 12)) + "".join(line(f"M{260 + i * 60} 190 V910", "#b5d6cc", 4) for i in range(1, 24))) + ST(at(980, 560, 1.15, path("M-420 40 Q-200 -120 0 0 Q200 120 420 -40", "none", 'stroke="#59636b" stroke-width="44"') + path("M-420 40 Q-200 -120 0 0 Q200 120 420 -40", "none", 'stroke="#aab2b8" stroke-width="30" stroke-dasharray="8 22"') + "".join(path(f"M{430 + i * 16} {-50 + i * 6} l30 -16", "none", 'stroke="#59636b" stroke-width="8"') for i in range(4)))) + ST(line("M360 840 H660 M360 820 V860 M660 820 V860", INK, 8) + text(440, 810, "20 cm", 44, INK, BD))
    return b + ST(T(110, 90, "in pencil, on graph paper, with a scale", 52)) + AP(.6, T(860, 1012, "It went back to the island to warn them.", 50))


@still((41, 41), "in", "")
def tell_them_what():
    b = seaw("dusk", .03, False, 480) + ST(path("M-60 780 Q900 700 1980 800 V1160 H-60z", "#b59a7a", E9)) + ST(at(1230, 880, 1.15, shead(sad=1, mark=True))) + ST(man(400, 1110, 1.2)) + ST(mija(1650, 1120, .95))
    return b + ST(T(110, 90, "He'd told it that he was sorry.", 56)) + AP(.6, B(1100, 200, "Tell them what?", 58))


# ---------------------------------------------------------------- What Would You Like?
@still((42, 42), "in", "")
def it_wouldnt_come_right():
    b = hermit(.06, "night") + ST(man(860, 1110, 1.25, rim=ICE)) + ST("".join(path(f"M{40 + i * 130} 1100 q-20 -80 40 -120 m-24 60 l-34 -20 m30 -10 l36 -4", "none", 'stroke="#1a2a22" stroke-width="13" stroke-linecap="round"') for i in range(15)))
    return b + ST(T(110, 90, "with no light, round the back", 56)) + AP(.6, T(860, 200, "Some other girl would get up off the nets.", 48))


@still((43, 43), "in", "")
def nobodys_ever_asked_me_that():
    b = kitn(.05, False) + ST(suno(560, 1110, 1.3)) + ST(man(1360, 1110, 1.2, side=-1)) + ST(at(940, 980, 1.1, path("M-120 -30 H120 Q100 60 0 60 Q-100 60 -120 -30z", "#8a5a3f", E9) + "".join(ell(-80 + i * 32, -36 - (i % 2) * 12, 22, 15, "#8ab56a", K) for i in range(6))))
    return b + ST(B(860, 170, "What would you like?", 56)) + AP(.6, B(110, 310, "Nobody's ever asked me that.", 52)) + ST(T(110, 90, "She thought about it for so long.", 50))


@still((44, 44), "in", "")
def ive_got_one_of_those():
    b = kitn(.05, False) + ST(rect(960, 180, 260, 640, "#6b4a30", E9) + line("M1090 180 V820", INK, 8) + circ(1070, 520, 11, "#c9a24a", K) + circ(1110, 520, 11, "#c9a24a", K)) + ST(jiwol(1500, 1110, 1.2)) + ST(suno(480, 1110, 1.2))
    return b + ST(B(110, 60, "There's a story for that already, isn't there?", 48)) + AP(.6, B(1100, 210, "It's in the long cupboard.", 50))


@still((45, 45), "in", "")
def as_red_as_a_persimmon():
    b = desk_(960, 460) + ST(path("M300 860 L420 240 Q960 160 1500 260 L1640 880 Q960 780 300 860z", DYE, E9) + path("M560 220 L520 830 M900 196 L900 806 M1240 212 L1310 824", "none", 'stroke="#8a261c" stroke-width="8"')) + ST("".join(at(q, 940, .8, rect(-22, -110, 44, 130, "#fbf6e8", E9) + path("M0 -116 Q-18 -146 0 -180 Q18 -146 0 -116z", "#ff9a3a", K)) for q in (190, 1760)))
    return b + ST(T(110, 90, "Do you know what blood does? It goes brown.", 50)) + AP(.6, T(860, 1012, "Well, this wasn't brown.", 60))


@still((46, 46), "in", "")
def the_thread_was_red():
    b = desk_(960, 460) + ST(rect(-60, 220, 2040, 640, DYE, E9) + path("M-60 500 H820 Q960 420 1100 500 H1980", "none", 'stroke="#8a261c" stroke-width="12"') + ell(960, 540, 170, 80, "#d9503c", E9) + "".join(line(f"M{40 + i * 90} 470 l40 60", "#a5301f", 11) for i in range(9)) + "".join(line(f"M{1140 + i * 90} 470 l40 60", "#a5301f", 11) for i in range(9)) + path("M860 480 q40 -60 90 -30 q50 40 100 -10", "none", 'stroke="#a5301f" stroke-width="11" stroke-linecap="round"')) + ST(hand(1240, 660, .9, -50, "#d9a57c", "#4f6b82") + line("M1130 610 L1010 540", INK, 18) + line("M1130 610 L1010 540", "#c9d3d6", 9))
    return b + ST(T(110, 90, "I did two stitches, in the seam.", 56)) + AP(.6, T(860, 1012, "He'd helped her with it.", 60))


@still((47, 47), "in", "")
def theyll_believe_anything_if_its_sad():
    b = kitn(.12) + f'<g opacity=".72">{ST(who(480, 1080, 1.15, "#d9a57c", "#1d1917", "short", "#a59a80", GOLD, 1, over=circ(0, -470, 40, "#1d1917", E9) + path("M-60 -210 L30 -60 M60 -210 L-30 -110", "none", E9)) + who(1450, 1080, 1.1, "#ecc4a0", "#1d1917", "bun", "#d9b5b5", GOLD, -1, over=path("M-60 -210 L30 -60 M60 -210 L-30 -110", "none", E9)))}</g>'
    return b + ST(T(110, 90, "three hundred years ago, in that same kitchen", 50)) + AP(.6, B(1080, 200, "Will they believe it?", 54))


@still((48, 48), "in", "")
def it_comes_up_like_wine():
    b = kitn(.02) + ST(man(420, 1090, 1.1) + redarm(700, 900, .62, 20) + suno(1500, 1090, 1.05, smile=True, side=-1)) + ST(path("M800 520 Q860 380 960 440 Q1060 360 1120 520z", "#fbfaf4", E9) + path("M800 520 Q860 460 960 500 Q1060 450 1120 520z", "#e69a8a")) + ST(clip('<rect x="0" y="0" width="1920" height="488"/>', jiwol(1160, 640, .82)))
    return b + ST(T(110, 90, "the ninety-eighth night", 56)) + AP(.6, T(860, 1030, "She was singing the names of ships.", 52))


@still((49, 49), "in", "")
def the_best_night_of_my_life():
    b = kitn(.04, False) + ST(redarm(560, 440, 1.0, -6) + redarm(860, 440, 1.0, 6, True) + hand(1180, 460, .92, -6, "#d05545", "#8a9299") + hand(1450, 460, .92, 6, "#d05545", "#8a9299", True))
    return b + ST(T(110, 90, "Nobody told me that it doesn't come off.", 52)) + AP(.6, T(860, 1012, "It was the best night of my life.", 56))


# ---------------------------------------------------------------- The Hundredth Day
@still((50, 50), "in", "")
def the_sun_full_on_it():
    b = cliff(.0) + ST(at(1500, 740, .8, boatk(0, 0, 1, DYE))) + ST("".join(vill(i, 90 + i * 170, 960, .6) for i in range(4)) + rect(-60, 930, 940, 240, "#6b9a5a")) + ST(suno(800, 1100, 1.0))
    return b + ST(T(110, 90, "the eighth of October, a beautiful clear day", 50)) + AP(.6, T(860, 200, "Even he'd thought it was horrible.", 54))


@still((51, 51), "in", "")
def about_as_wide_as_a_bed():
    b = cliff(.02) + ST(path("M1060 860 H1260 L1230 920 H1080z", "#6b9a5a", E9)) + ST(at(1170, 860, .42, figure(0, 0, 1, "#8a9299", "#8a9299", "#ecc4a0", "#1d1917", True))) + ST("".join(vill(i, 90 + i * 190, 1010, .75) for i in range(4))) + mv("fall:500,2.4", "".join(path(f"M{1330 + i * 60} {640 + (i % 2) * 90} l26 -22 l28 16 l-10 28z", "#8a8272", K) for i in range(4)))
    return b + ST(T(110, 90, "She bowed to him, right down to the ground.", 50)) + AP(.6, T(860, 200, "And then she ran.", 62))


@still((52, 52), "in", "")
def as_a_good_oak_door():
    b = beach(.04, "dusk") + ST(suno(1120, 860, 1.0, side=-1, smile=True)) + ST(man(900, 1120, 1.3)) + ST(path("M640 960 Q760 880 860 960 M1140 960 Q1060 880 960 960", "none", 'stroke="#8a9299" stroke-width="50" stroke-linecap="round"')) + ST(radk(1500, 1030, .8))
    return b + ST(T(110, 90, "She talked all the way down.", 56)) + AP(.6, B(1060, 200, "Do you think there'll be a customs?", 48))


@still((53, 53), "in", "")
def good_evening_dragon():
    b = beach(.04, "night", 520) + ST(at(1560, 800, .7, boatk(0, 0, 1, None, False, True))) + ST(at(1010, 830, 1.15, shead(shut=True, mark=True)) + path("M1180 790 Q1500 1000 1980 900 V1000 Q1500 1100 1160 930z", SCL, E9)) + ST(suno(360, 1120, 1.1, rim=ICE))
    return b + ST(B(110, 180, "Good evening, dragon.", 60)) + AP(.6, T(860, 90, "Nobody ever had.", 62))


@still((54, 54), "in", "")
def you_dont_want_to_sit_on_a_wet_deck():
    b = beach(.03, "night") + ST(stoolk(1080, 720, 1.4)) + ST(hand(760, 760, .95, 64, "#c4483a", "#4f6b82")) + ST(hand(1420, 760, .85, -64, "#d05545", "#8a9299", True)) + ST(shoesk(420, 850, .8))
    return b + ST(T(110, 90, "three legs, made from the offcuts", 54)) + AP(.6, T(860, 1012, "They'd started on the drum.", 58))


@still((55, 55), "in", "")
def you_could_come_theres_room():
    b = beach(.03, "night", 520) + ST(at(1330, 760, 1.0, boatk(0, 0, 1, DYE, False, True) + aboard(suno(-190, 4, .6, rim=ICE) + mija(170, 4, .6, rim=ICE), -40) + HULL)) + ST(man(420, 1120, 1.25, rim=ICE)) + mv("rise:60,2", "".join(circ(900 + i * 40, 880 + (i % 2) * 20, 12, "none", 'stroke="#a5d0e0" stroke-width="6"') for i in range(5)))
    return b + ST(B(760, 170, "You could come. There's room.", 56)) + AP(.6, T(110, 90, "I hadn't thought of that.", 58))


# ---------------------------------------------------------------- Nine Years
@still((56, 56), "in", "")
def it_must_be_the_blood():
    b = jetty(.06) + ST("".join(vill(i, 940 + i * 190, 1000, .7, shut=True) for i in range(3)) + rect(860, 960, 1120, 200, "#59483a", 'opacity=".0"')) + ST(yun(1640, 1130, 1.0, tears=True, shut=True)) + ST(man(480, 1110, 1.25, over="")) + ST(redarm(760, 840, .8, 14))
    return b + ST(B(110, 180, "Oh no, it must be the blood. I never noticed.", 46)) + AP(.6, T(860, 90, "I'd been so pleased with that line.", 52))


@still((57, 57), "in", "")
def two_red_arms():
    b = rect(0, 0, 1920, 1080, "#c9b08a") + ST(rect(560, 100, 800, 1000, "#5a4030", E9) + rect(610, 150, 700, 950, "#33261d", E9)) + ST(man(960, 1080, 1.25)) + ST(redarm(700, 800, .85, -10) + redarm(1220, 800, .85, 10, True)) + ST(polc(280, 1120, 1.1, young=False, side=1) + polc(1660, 1120, 1.1, young=False))
    return b + ST(T(110, 90, "one set of footprints, a man's, and deep", 50)) + AP(.6, T(860, 200, "I might as well have had a sign on.", 52))


@still((58, 58), "in", "")
def a_vegetable_dye():
    b = desk_(960, 460) + ST(sheetk(400, 190, ["Red, both arms.", "Not blood.", "Vegetable dye, sappan."], 1.15, -1, 940, "POLICE CHEMIST", 60)) + ST(at(1330, 800, 1, rect(-190, -56, 380, 112, "none", f'stroke="{RD}" stroke-width="13"') + text(-140, 26, "FILED", 88, RD, BD), -8))
    return b + ST(T(110, 90, "He only heard about it years afterward.", 52)) + AP(.6, T(860, 1012, "I told her that nobody would come and look.", 48))


@still((59, 59), "in", "")
def i_didnt_know_if_id_killed_her():
    b = rect(0, 0, 1920, 1080, "#33383c") + rect(0, 820, 1920, 260, "#23272a", E9) + ST(rect(1240, 140, 380, 300, "#1f2f50", E9) + circ(1500, 230, 40, "#fdf3d0") + "".join(line(f"M{1300 + i * 70} 140 V440", INK, 16) for i in range(5))) + ST(man(620, 1110, 1.3, rim=ICE)) + ST(stickk(1300, 860, .7, 60, -4))
    return b + ST(T(110, 90, "He built the prison a very good gate.", 54)) + AP(.6, T(860, 1012, "I didn't know if I'd killed her.", 58))


@still((60, 60), "in", "")
def she_had_a_blanket():
    b = prison(.08) + ST(yun(1300, 1060, 1.3, old=True)) + ST(man(520, 1080, 1.2)) + ST(wirek())
    return b + ST(B(1000, 180, "I only want to know if she was cold.", 46)) + AP(.6, B(110, 330, "No, sir. She had a blanket.", 48)) + ST(T(110, 90, "He put his cap on his knee.", 50))


@still((61, 61), "in", "")
def seventy_nine_of_those():
    b = desk_(960, 460) + ST("".join(rect(150 + (i % 6) * 280, 180 + (i // 6) * 250, 250, 220, "#fbf6e8", E9) + "".join(line(f"M{170 + (i % 6) * 280} {204 + (i // 6) * 250 + j * 24} h{190 - (j * 37) % 60}", "#a5a59a", 6) for j in range(3)) + shipd(300 + (i % 6) * 280, 354 + (i // 6) * 250, .28) for i in range(17)) + rect(1550, 680, 250, 220, "#eef0ec", E9) + "".join(line(f"M1570 {710 + j * 30} h{200 - j * 24}", "#59636b", 8) for j in range(4)))
    return b + ST(T(110, 90, "on the first of every month", 56)) + AP(.6, T(860, 1012, "and then one in a different hand", 54))


@still((62, 62), "in", "")
def not_ours_to_correct():
    b = desk_(960, 460) + ST(rect(240, 170, 1440, 760, "#4f7a5a", E9)) + ST(at(620, 550, 1, rect(-290, -290, 580, 600, "#e9e2c9", E9) + text(-250, -200, "CARPENTER", 58, INK, BD) + text(-250, -130, "FOUND GUILTY", 58, INK, BD) + rect(-250, -90, 230, 260, "#a5a99f", K) + "".join(line(f"M10 {-70 + i * 40} H250", "#8a8a80", 8) for i in range(8)) + line("M-250 230 H240 M-250 270 H160", "#8a8a80", 8), -3)) + ST(text(1000, 520, "not ours to correct", 52, "#e6ebe0", IT) + line("M1000 560 Q1300 540 1600 566", "#e6ebe0", 6))
    return b + ST(T(110, 90, "a file since before he was born", 54)) + AP(.6, T(860, 1012, "They knew that you hadn't done it.", 56))


@still((63, 63), "in", "")
def day_one_hundred_and_one():
    b = desk_(960, 460) + ST(aerial(960, 540, 1.15, .8)) + ST(hand(300, 900, .8, 50, *OM) + hand(1630, 900, .8, -50, *OM, True))
    return b + ST(T(60, 90, "taken from an airplane", 50)) + AP(.6, T(860, 1040, "He found her at once.", 58))


@still((64, 64), "in", "")
def it_isnt_rocking():
    b = desk_(960, 460) + ST(circ(960, 540, 440, "#a9adb0", E9) + clip('<circle cx="960" cy="540" r="434"/>', path("M480 760 Q960 640 1440 760 V1000 H480z", "#8f7f6b", E9) + "".join(line(f"M{500 + i * 110} 780 V1000", "#6b5f50", 6) for i in range(9)) + at(900, 760, .92, stoolk(0, -120, 1.1) + path("M-90 -150 Q-110 -340 0 -350 Q110 -340 90 -150z", "#7a7f84", E9) + circ(0, -410, 70, "#c4bfb8", E9) + path("M-70 -420 Q-60 -500 20 -490 Q160 -520 260 -440 Q140 -450 70 -400 Q30 -460 -70 -420z", "#33302e", E9)) + at(1200, 780, .8, radk(0, 0, .9))) + circ(960, 540, 440, "none", 'stroke="#33383c" stroke-width="34"')) + ST(line("M1270 850 L1560 1100", "#33383c", 60))
    return b + ST(T(60, 90, "He'd got a magnifying glass, for splinters.", 48)) + AP(.6, B(1240, 170, "It's level.", 64))


# ---------------------------------------------------------------- White
@still((65, 65), "in", "")
def and_he_didnt():
    b = yard(.02, "dusk", True) + ST(rect(120, 560, 760, 34, "#8a6038", E9) + aerial(480, 410, .38, .8) + jar(200, 560, .8, "#e6d2a5", "", False)) + ST(man(1320, 1110, 1.25, old=True, side=1))
    return b + ST(T(110, 90, "I waited for him to hold them up and look.", 50)) + AP(.6, T(860, 200, "It's the pink bit.", 58))


@still((66, 66), "in", "")
def it_didnt_swing():
    b = seaw("dusk", .0, True, 540) + ST(at(900, 700, .55, boatk(0, 0, 1, "#ffffff"))) + mv("pass:1700,0,6", "".join(line(f"M{-900 + i * 260} {760 + (i % 3) * 60} h150", "#e6d2c4", 9) for i in range(12))) + ST(man(380, 1120, 1.15, old=True, side=1)) + ST(stickk(1330, 990, .6, 52, -3))
    return b + ST(T(110, 90, "a small old thing with one mast", 54)) + AP(.6, T(860, 200, "Fifty-two days, he said.", 60))


@still((67, 67), "in", "")
def as_white_as_a_plate():
    b = rect(0, 0, 1920, 1080, "#14181c") + ST(clip('<path d="M960 220 A430 430 0 1 0 960 860 A430 430 0 1 0 960 220z"/>', seaw("dusk", 0, False, 640) + at(960, 800, 1.0, boatk(0, 0, 1, "#ffffff"))))
    return b + ST(T(110, 90, "He had built it.", 60)) + AP(.6, T(860, 1012, "It's what you put up if you're alive.", 54))


@still((68, 68), "in", "")
def well_ive_done_the_ferry():
    b = yard(.04, "dusk") + ST(boatk(1390, 960, .95)) + ST(man(560, 1110, 1.3, old=True, smile=True)) + ST(line("M880 480 V1060", "#8a6038", 22) + path("M820 1050 H940 L970 1130 H790z", "#d9b56a", E9))
    return b + ST(T(110, 90, "I was asked. That's the only thing.", 56)) + AP(.6, T(860, 200, "and find that I'd gone up to bed", 54))


@still((69, 69), "in", "")
def the_photograph_wasnt_on_the_shelf():
    b = yard(.05, "day", False) + ST(rect(120, 560, 760, 34, "#8a6038", E9) + jar(200, 560, .8, "#e6d2a5", "", False) + rect(330, 330, 300, 214, "none", 'stroke="#ffffff" stroke-width="6" stroke-dasharray="18 14" opacity=".6"')) + ST(table_(840)) + ST(at(960, 940, 1, rect(-260, -60, 520, 130, "#fbf6e8", E9) + text(-220, 20, "Propeller: ready.", 46, INK, IT)))
    return b + ST(T(110, 90, "I was three days late.", 60)) + AP(.6, T(860, 200, "Everything had been oiled and put away.", 50))


@still((70, 70), "in", "")
def what_you_say():
    b = seaw("day", .0, True, 520) + ST(path("M560 1160 L820 620 H1200 L1500 1160z", "#a59a88", E9) + "".join(line(f"M{800 - i * 52} {700 + i * 100} H{1230 + i * 56}", "#8a8072", 8) for i in range(5))) + ST(shoesk(1020, 780, .9, "#8a5f3f")) + ST(polc(300, 1120, 1.15, side=1))
    return b + ST(T(110, 90, "side by side, with the toes toward the water", 50)) + AP(.6, T(860, 200, "I told the policeman that I didn't know.", 50))
