# Scenes for the umbrella that got off: one picture per paragraph.

HH = ("#c79a80", "#4a5564")
KH = ("#e6c4a0", "#9aa5ad")
KY = ("#e6c4a0", "#a5607a")
GH = ("#dfb58c", "#8a8f7a")
IH = ("#dfb893", "#2f3f5a")


def desk2(d=.04):
    return desk_(960, 420) + dim(d)


def pillow(x, y, s=1, tag=None, coat="#fffaf0", shut=False):
    """Shinji on his bed, breathing."""
    b = rect(-560, -10, 1160, 150, "#e6e0f0", E9 + ' rx="40"') + rect(-600, -60, 260, 120, "#ffffff", E9 + ' rx="40"') + rect(-320, -90, 900, 170, "#7a9ab5", E9 + ' rx="60"') + rect(-360, -80, 260, 130, coat, E9 + ' rx="40"')
    b += ell(-440, -70, 100, 84, "#e6c4a0", E9) + path("M-536 -90 Q-560 -190 -440 -170 Q-400 -160 -390 -140 Q-470 -140 -500 -40 Q-530 -50 -536 -90z", "#1a1818", E9) + (path("M-440 -100 q14 8 28 0 M-430 -30 q20 6 36 -4", "none", K) if shut else ell(-420, -96, 12, 9, "#ffffff", K) + circ(-420, -96, 5, INK) + line("M-420 -30 h26", INK, 6))
    return at(x, y, s, b)


# ---------------------------------------------------------------- Item, One Man
@still((1, 1), "in", "")
def nobody_would_come_down_and_ask():
    b = car(.12, umb=True) + ST(clip('<rect x="0" y="0" width="1920" height="900"/>', folk(0, 960, 880, .9)) + rect(700, 860, 520, 60, "#34507a", E9)) + mv("sway:3,4,1210,170", tong("M1240 180 Q1180 300 1200 420 Q1210 500 1150 540", 18))
    return b + ST(T(110, 90, "the spring of 1978, on one small railway", 56)) + AP(.6, B(160, 330, "Nobody would come down and ask for you.", 48))


@still((2, 2), "in", "rain")
def an_old_umbrella_at_the_other():
    b = plat(.02, "dusk") + ST(benchk(960, 900, 1.0, 1500)) + ST(at(1560, 1040, .72, umbr(0, 0, 1, 8))) + ST(clip('<rect x="0" y="0" width="1920" height="900"/>', host(420, 1010, 1.05)) + rect(210, 880, 440, 40, "#8a5f3a", E9))
    return b + ST(T(110, 90, "Japan, the twenty-eighth of June, 2022", 56)) + AP(.6, T(560, 1012, "I'd supposed it was so we could see.", 54))


@still((3, 3), "in", "rain")
def whos_expecting_you():
    b = plat(.03, "dusk") + ST(benchk(960, 940, 1.0, 1700) + at(1700, 1060, .72, umbr(0, 0, 1, 6))) + ST(host(420, 1100, 1.15) + kin(1040, 1110, 1.2))
    return b + ST(T(110, 90, "She sat down in the middle, between us.", 54)) + AP(.6, B(560, 350, "Who's expecting you?", 60))


@still((4, 4), "in", "rain")
def tea_in_the_lid():
    b = plat(.03, "dusk") + ST(kin(1280, 1110, 1.25) + host(420, 1110, 1.2)) + ST(flaskk(960, 1060, .9) + cup(700, 990, 1.0, "#d9d3c4")) + mv("rise:60,4", path("M690 900 q20 -30 0 -60 q-20 -30 0 -60", "none", 'stroke="#f4f7f8" stroke-width="9" opacity=".6"'))
    return b + ST(T(110, 90, "She'd run the lost property office for forty years.", 52)) + AP(.6, B(560, 335, "Seeing as you're on that end of the bench.", 44))


@still((5, 5), "in", "")
def a_pencil_on_a_chain():
    b = tickw(.03) + ST(clip('<rect x="630" y="230" width="680" height="546"/>', kin(970, 880, 1.15, age=24))) + ST(rect(560, 780, 820, 60, "#7a5a3c", E9)) + ST(tagk(330, 650, ["ITEM|", "COLOR|", "VALUE|"], .85, -5, 500, 60))
    return b + ST(T(110, 90, "two green lines and thirty-one stations", 54)) + AP(.6, T(860, 1000, "I'd never been in that basement in my life.", 52))


@still((6, 6), "in", "")
def color_ordinary():
    b = car(.1) + ST(clip('<rect x="0" y="0" width="800" height="900"/>', folk(0, 400, 960, 1.15, coat="#5a6b8a")) + rect(120, 900, 560, 80, "#34507a", E9)) + ST(tagk(1240, 640, ["ITEM|one man", "COLOR|ordinary", "VALUE|none"], 1.15, 3, 660, 74))
    return b + ST(T(110, 90, "He'd filled it in himself.", 60)) + AP(.6, T(130, 1012, "ten past eleven, in the end carriage", 50))


@still((7, 7), "in", "")
def she_never_said_died():
    b = roomt(.06) + ST(pillow(1080, 900, 1.05)) + ST(folk(2, 330, 1110, 1.15, coat="#7a6b5a")) + ST(cup(620, 960, .9))
    return b + ST(T(110, 90, "His mother sat with him and sang.", 56)) + AP(.6, T(760, 200, "They stopped, like something nobody had wound.", 50))


@still((8, 8), "in", "rain")
def the_same_black_umbrellas():
    b = hillf(.03)
    return b + ST(T(110, 90, "a funeral every week, going up the hill", 56)) + AP(.6, T(860, 1012, "It was in the child's own handwriting.", 50))


@still((9, 9), "in", "")
def the_other_ones_goro():
    b = desk2() + ST(at(960, 580, 1, rect(-600, -400, 1200, 800, "#fffaf0", E9) + rect(-560, -360, 1120, 680, "#c9dfd3", K) + rect(-560, 60, 1120, 260, "#7ab0b5", K) + clip('<rect x="-560" y="-360" width="1120" height="520"/>', at(-290, 250, .95, shinj(0, 0, 1, smile=True, side=1)) + at(290, 250, .9, goro(0, 0, 1, smile=True))) + rect(-560, 150, 1120, 170, "#7ab0b5") + path("M-330 120 Q-200 40 -60 110 Q80 180 200 90 Q300 40 360 110", "none", 'stroke="#14181c" stroke-width="48" stroke-linecap="round"') + path("M-330 120 Q-200 40 -60 110 Q80 180 200 90 Q300 40 360 110", "none", 'stroke="#59614a" stroke-width="32" stroke-linecap="round"') + circ(-326, 114, 6, "#ffffff")))
    return b + ST(T(110, 90, "He sang in the bath, and he ate like a horse.", 54)) + AP(.6, T(860, 1012, "The one on the left is Shinji.", 54))


# ---------------------------------------------------------------- The Kitchen Door
@still((10, 10), "in", "")
def one_brother_not_needed():
    b = homek(.06, "day") + ST(rect(-20, 780, 1300, 340, "#a5764a", E9) + path("M60 830 H1180 L1230 1040 H20z", "#e6e2d3", E9) + "".join(hook(170 + i * 170, 910, .5 + i * .12) for i in range(6))) + ST(tagk(1560, 560, ["ITEM|one brother", "COLOR|", "VALUE|not needed"], .9, 5, 730, 66))
    return b + ST(T(110, 90, "He'd laid the hooks out in order of size.", 54)) + AP(.6, T(130, 235, "They were going after eels on the Sunday.", 50))


@still((11, 11), "in", "")
def the_house_was_so_quiet():
    b = roomt(.12) + ST(pillow(760, 900, 1.05)) + ST(at(1600, 1110, 1.2, path("M-150 200 Q-190 -150 -70 -210 H70 Q190 -150 150 200z", "#59504a", E9) + rect(-30, -270, 60, 70, "#c99a72", E9) + path("M-86 -300 Q-100 -480 0 -480 Q100 -480 86 -300 Q60 -230 0 -230 Q-60 -230 -86 -300z", "#6b6864", E9)))
    return b + ST(T(110, 90, "Her father sat facing the wall.", 58)) + AP(.6, T(560, 200, "He stopped on the Sunday.", 60))


@still((12, 12), "in", "rain")
def you_dont_buy_hooks():
    b = rect(0, 0, 1920, 1080, "#59647f") + rect(1100, 60, 840, 1040, "#8a7a5a", E9) + rect(1220, 200, 520, 900, "#e0c48a", E9) + rect(-20, 900, 1140, 200, "#59595a", E9) + dim(.03) + ST(fath(1480, 1110, 1.2)) + ST(goro(560, 1110, 1.15, wet=True, side=1))
    b += AP(.55, path("M1240 860 Q1060 700 860 760 Q780 790 760 860 Q880 830 960 880 Q1080 870 1240 930z", "#a9d0dc", E9)) + ST(at(1240, 900, 1, path("M-120 -40 H120 L80 50 H-80z", "#c3cbd1", E9)))
    return b + ST(T(110, 90, "Sir, I don't believe it.", 60)) + AP(.3, B(330, 250, "He'd bought hooks. You don't buy hooks.", 48))


@still((13, 13), "in", "rain")
def the_kitchen_door_sticks():
    b = rect(0, 0, 1920, 1080, "#3f4a63") + path("M-20 700 Q600 640 1940 720 V1100 H-20z", "#4a5a45", E9) + path("M-20 960 Q600 880 1940 980 V1060 Q600 960 -20 1040z", "#6b8794", E9) + rect(1340, 200, 600, 520, "#8a7a5a", E9) + path("M1290 220 L1600 60 L1960 200z", "#33383f", E9) + rect(1480, 400, 180, 320, "#ffd98a", E9) + dim(.03)
    b += ST(goro(480, 1110, 1.1, wet=True, side=1) + kin(1080, 1120, 1.1, age=24, wet=True)) + ST(hand(800, 960, .75, -76, *KY, True))
    return b + ST(T(110, 90, "I went out the back in my slippers.", 56)) + AP(.6, B(560, 260, "Come at midnight. Lift the door.", 54))


@still((14, 14), "in", "")
def he_said_hello_to_him():
    b = roomt(.2, "night") + mv("flicker:.2", glow(960, 640, 760, 460, .9, "warm")) + ST(pillow(1090, 940, 1.1)) + ST(goro(250, 1010, 1.0, side=1) + kin(1660, 1080, 1.1, age=24)) + ST(at(1400, 760, 1, rect(-22, -110, 44, 130, "#f4efe0", E9) + path("M0 -190 Q34 -140 0 -112 Q-34 -140 0 -190z", "#ffb84a", E9)) + hand(1420, 850, .7, 10, *KY))
    return b + ST(T(110, 90, "We had one candle.", 60)) + AP(.6, B(560, 280, "Kinu, hold that light down here.", 52))


@still((15, 15), "in", "")
def smooth_as_a_plate():
    b = rect(0, 0, 1920, 1080, "#4a4038") + glow(960, 480, 900, 560, .9, "warm") + dim(.03)
    b += ST(shinj(960, 1180, 1.9, shut=True, coat="#fffaf0", over=path("M-52 -226 Q0 -202 52 -226 V-210 Q0 -184 -52 -210z", "#e6a59a")))
    b += ST(path("M150 560 q50 -50 100 0 q50 50 100 0 q50 -50 100 0 M150 600 q50 -50 100 0 q50 50 100 0 q50 -50 100 0", "none", 'stroke="#e6d2a5" stroke-width="15"')) + ST(text(200, 700, "string", 50, "#e6d2a5", IT) + text(1440, 700, "this", 50, "#e6d2a5", IT) + line("M1400 580 H1700", "#d99a8f", 34))
    return b + ST(T(110, 90, "There wasn't a knot. There wasn't a scratch on him.", 52)) + AP(.6, T(560, 1012, "It was smooth as a plate.", 60))


@still((16, 16), "in", "rain")
def four_little_round_bruises():
    b = plat(.04, "dusk") + ST(host(760, 1110, 1.35)) + ST(kin(1180, 940, 1.05, over="")) + ST(path("M480 1110 Q520 880 700 840 H820 Q1000 880 1040 1110z", "#4a5564") + "".join(ell(q, p, 13, 17, "#e6c4a0", K) for q, p in ((560, 900), (590, 880), (622, 866), (656, 856), (864, 856), (898, 866), (930, 880), (960, 900)))) + ST(at(1730, 1060, .7, umbr(0, 0, 1, 6)))
    return b + ST(T(110, 90, "He let someone.", 60)) + AP(.6, B(1230, 225, "Four on each side.", 54))


@still((17, 17), "in", "")
def a_footprint_in_the_sink():
    b = homek(.14) + ST(rect(500, 420, 920, 560, "#8f9a9f", E9) + rect(560, 500, 800, 420, "#c9d3d6", E9) + circ(960, 860, 30, INK) + path("M940 420 V320 H1060 V400", "none", 'stroke="#14181c" stroke-width="40"') + path("M940 420 V320 H1060 V400", "none", 'stroke="#c3cbd1" stroke-width="22"')) + ST(at(840, 700, 1, path("M-50 120 Q-70 40 -46 -20 Q-70 -110 0 -124 Q70 -110 50 -20 Q66 40 44 120 Q0 146 -50 120z", "#59463a", K) + "".join(line(f"M-44 {q} H44", "#8a7a6b", 8) for q in (-80, -50, -20)))) + ST(fath(1640, 1110, 1.1))
    b += mv("sway:3,5", path("M1500 220 Q1540 340 1500 480 L1560 480 V220z", "#e6dfd0", K))
    return b + ST(T(110, 90, "with his boots in his teeth", 58)) + AP(.6, T(560, 1012, "He never said anything about it.", 58))


@still((18, 18), "in", "")
def under_name_of_complainant():
    b = tickw(.05) + ST(smast(420, 1120, 1.2, side=1) + goro(1580, 1130, 1.1, tie=True)) + ST(sheetk(660, 560, ["Name:", "axle greaser"], 1.0, -2, 640, "COMPLAINT", 70))
    return b + ST(T(110, 90, "Goro put on a tie.", 60)) + AP(.6, B(820, 330, "Kinu, they're going to let it have everyone.", 46))


# ---------------------------------------------------------------- Sixty Percent
@still((19, 19), "in", "")
def it_was_the_pickles_that_did_it():
    b = rect(0, 0, 1920, 1080, "#b5c4cc") + path("M100 700 V360 L340 240 V360 L580 240 V360 L820 240 V700z", "#a5503f", E9) + rect(880, 160, 90, 540, "#8a4a3f", E9) + rect(-20, 700, 1960, 400, "#8a8780", E9) + dim(.03)
    b += ST("".join(at(q, 960, 1, rect(-100, -200, 200, 200, "#c9a570", E9 + ' rx="18"') + line("M-100 -150 H100 M-100 -50 H100", "#6b4a30", 13) + ell(0, -200, 100, 24, "#8f3f5a" if i % 2 else "#e6dfa5", E9)) for i, q in enumerate((250, 500, 750)))) + ST(sheetk(1100, 320, ["leaving:  19", "in one week"], 1.05, 3, 660, "PICKLE FACTORY", 66))
    return b + ST(T(110, 90, "sixty percent of the company's money", 56)) + AP(.6, B(1040, 780, "We'll buy some buses.", 54))


@still((20, 20), "in", "")
def hed_never_been_known_to_sit_back():
    b = wall("#8f9a8a", .04) + ST(rect(1180, 180, 500, 640, "#59463a", E9) + path("M1180 180 Q1430 60 1680 180z", "#59463a", E9) + rect(1230, 240, 400, 420, "#8a3f3f", E9)) + ST(higu(760, 1110, 1.4, side=1)) + ST(punch(1330, 860, .7, 20))
    return b + ST(T(110, 90, "Mr. Higuchi, the chief inspector of the line", 56)) + AP(.6, T(860, 1012, "Forty went in. He'd walked out with two.", 50))


@still((21, 21), "in", "")
def he_asked_shinjis_pardon():
    b = roomt(.08) + ST(pillow(1080, 960, 1.05, shut=True)) + ST(higu(460, 1080, 1.2, side=1, cap=False)) + ST(kin(1600, 1040, .95, age=24)) + mv("flicker:.2", glow(1380, 640, 260, 240, .8, "warm")) + ST(lantp(1380, 660, .7))
    return b + ST(T(110, 90, "out loud, on his knees", 60)) + AP(.6, T(680, 200, "He was a good deal quicker.", 56))


@still((22, 22), "in", "")
def put_the_pencil_in_his_hand():
    b = roomt(.1) + ST(higu(960, 1110, 1.35, cap=False)) + ST(fath(1630, 1120, 1.15) + kin(300, 1120, 1.1, age=24, side=1)) + ST(punch(620, 640, .75, -20))
    return b + ST(T(110, 90, "Sir, your son did not hand himself in.", 58)) + AP(.6, B(700, 210, "Something sat behind him.", 58))


@still((23, 23), "in", "")
def im_sorry_about_the_basin():
    b = roomt(.05) + ST(fath(1180, 1110, 1.3)) + ST(kin(480, 1110, 1.2, age=24, side=1)) + ST(at(1650, 980, 1.2, path("M-130 -40 H130 L90 60 H-90z", "#c3cbd1", E9) + ell(0, -40, 130, 24, "#a9d0dc", E9)))
    return b + ST(T(110, 90, "There was a boy here with big ears.", 58)) + AP(.6, B(560, 220, "Tell him that I'm sorry about the basin.", 52))


@still((24, 24), "in", "rain")
def number_seven():
    b = yardr(.03, "day", True) + ST(clip('<rect x="1186" y="386" width="508" height="378"/>', trainx(1760, 780, 1.1, False, 1, "7"))) + ST(higu(560, 1110, 1.2, side=1)) + ST(at(880, 790, 1, circ(0, -60, 44, "none", 'stroke="#14181c" stroke-width="30"') + circ(0, -60, 44, "none", 'stroke="#c9a04a" stroke-width="16"') + line("M0 -14 V110 M0 70 H44 M0 104 H34", INK, 32) + line("M0 -14 V110 M0 70 H44 M0 104 H34", "#c9a04a", 16)) + hand(820, 910, .75, 30, *IH))
    return b + ST(T(110, 90, "They burned the seats and hosed it out.", 56)) + AP(.6, T(860, 200, "Nobody had ever looked in one.", 58))


@still((25, 25), "in", "rain")
def he_gave_him_his_cap_to_hold():
    b = yardr(.03, "night") + ST(higu(1180, 1110, 1.2, cap=False)) + ST(goro(480, 1150, 1.05, wet=True, side=1)) + ST(at(830, 850, 1.1, path("M-120 0 Q-120 -110 0 -110 Q120 -110 120 0z", "#26324a", E9) + path("M-150 0 H120 L-120 40z", "#14181c", E9) + circ(0, -56, 20, "#e0b23a", K)) + hand(960, 900, .7, -80, *IH, True)) + ST(lantp(1640, 700, 1.0, hang=False))
    return b + ST(T(110, 90, "Please, sir, he bought hooks.", 58)) + AP(.6, T(560, 200, "something to give back to him", 56))


# ---------------------------------------------------------------- What It Said to Mr. Higuchi
@still((26, 26), "in", "")
def somebodyll_be_missing_that():
    b = shedw(.03, True, car(0, umb=True) + clip('<rect x="0" y="0" width="1920" height="1080"/>', higu(700, 900, .95, side=1) + lantp(980, 500, .7, hang=False)) + rect(1250, 640, 170, 70, "#c3cbd1", E9)) + ST(goro(330, 1190, .95, side=1) + kin(1600, 1180, .95, age=24))
    return b + ST(T(110, 90, "It was so tidy.", 62)) + AP(.6, T(500, 1012, "Somebody'll be missing that.", 56))


@still((27, 27), "in", "")
def it_went_down_in_a_string():
    b = car(.1, umb=True) + ST(clip('<rect x="0" y="0" width="1920" height="1080"/>', higu(1000, 1110, 1.3, side=1))) + ST(lantp(640, 640, .9, hang=False)) + mv("fall:420,2.4", ell(1330, 240, 10, 26, "#dfe6d3", K)) + ST(line("M1330 220 V640", "#dfe6d3", 7) + hand(1420, 760, .9, -40, *IH))
    return b + ST(T(110, 90, "And something dripped on his hand.", 58)) + AP(.6, T(130, 300, "like egg white", 58))


@still((28, 28), "in", "")
def nobody_would_mind_if_you_leaned_back():
    b = car(.2, umb=True) + ST(higu(760, 1110, 1.35, side=1)) + mv("sway:4,5,1240,180", tong("M1240 180 Q1200 340 1110 420 Q1040 470 1010 560", 20)) + ST(text(150, 340, "you've had a long day", 48, "#e6b0b3", IT) + text(1280, 520, "you were born", 48, "#e6b0b3", IT) + text(1280, 584, "to get men lost", 48, "#e6b0b3", IT) + text(120, 560, "thirty-seven", 48, "#e6b0b3", IT) + text(120, 624, "called you sir", 48, "#e6b0b3", IT))
    return b + ST(T(110, 90, "It had a very pleasant voice.", 60)) + AP(.6, T(860, 1012, "Nobody would mind if you leaned back.", 54))


@still((29, 29), "in", "")
def like_someone_doing_his_taxes():
    b = car(.16) + ST(higu(480, 1010, 1.25, cap=True)) + ST(rect(130, 940, 780, 160, "#34507a", E9)) + ST(tagk(1290, 640, ["ITEM|one inspector", "COLOR|gray", "VALUE|"], 1.1, 3, 790, 70)) + ST(penk_(1400, 850, 1.0, -150) + hand(1620, 950, .85, -60, *IH))
    return b + ST(T(110, 90, "I'd never seen that man lean back.", 58)) + AP(.6, T(130, 1012, "He stopped at value.", 60))


@still((30, 30), "in", "")
def quite_politely():
    b = car(.2, umb=True) + ST(higu(820, 1110, 1.4, side=1, smile=True, shut=True)) + mv("sway:3,4,1240,180", tong("M1240 180 Q1230 440 1100 640 Q980 830 830 842 Q740 842 736 790", 24)) + ST(hand(1130, 700, .85, -40, *IH))
    return b + ST(T(110, 90, "as if it was coaxing a cat", 60)) + AP(.6, T(560, 1012, "He wound it round his neck himself.", 58))


@still((31, 31), "in", "")
def hed_punched_his_ticket():
    b = car(.22) + ST(punch(960, 480, 1.7, 30)) + AP(.5, ST("".join(line(f"M{960 + 240 * math.cos(a)} {480 + 240 * math.sin(a)} L{960 + 340 * math.cos(a)} {480 + 340 * math.sin(a)}", "#ffe9a0", 16) for a in (-2.8, -2.3, -1.8, -1.2, -.7, -.2)))) + ST(hand(640, 940, 1.2, 30, *IH))
    return b + ST(T(110, 90, "It'd been thirty years in that hand.", 58)) + AP(.6, B(1160, 780, "Click.", 72))


@still((32, 32), "in", "")
def it_opened_wider_than_it_ought_to():
    b = car(.12) + mv("jitter:5", umbr(1290, 420, 1.15, 14, True, scorch=False)) + ST(higu(480, 1110, 1.25, side=1)) + AP(.4, tong("M620 830 Q760 760 800 620", 22) + tong("M1150 640 Q1080 560 1000 600 Q900 640 960 520", 22)) + ST(at(690, 660, 1, path("M-10 -110 L22 -90 V40 H-22z", "#dfe6ea", E9) + rect(-24, 40, 48, 100, "#6b3f20", E9)) + hand(690, 800, .8, 6, *IH))
    return b + ST(T(110, 90, "It whipped back up like a tape measure.", 56)) + AP(.6, T(560, 1012, "And it all came down on the floor.", 58))


# ---------------------------------------------------------------- It Grew Back
@still((33, 33), "in", "")
def with_its_legs_folded():
    b = car(.18, rack=True) + ST(ell(1080, 1010, 460, 50, "#33281f", 'opacity=".5"')) + mv("bob:4,5", creat(1080, 1010, 1.12, lap=True)) + ST(lantp(300, 960, .9, hang=False))
    return b + ST(T(110, 90, "with a pattern of little fans", 58)) + AP(.6, T(130, 230, "And then there was a snake.", 56))


@still((34, 34), "in", "")
def it_was_a_brass_one():
    b = car(.2) + ST(creat(620, 1060, 1.1, True)) + ST(circ(1440, 520, 330, "#26282b", E9) + brass(1440, 520, 1.3)) + ST(line("M660 810 L1130 640", "#ffe9a0", 9, 'stroke-dasharray="20 14"'))
    return b + ST(T(110, 90, "I'd say it was embarrassed.", 60)) + AP(.6, T(1000, 1012, "It had a tag on.", 64))


@still((35, 35), "in", "")
def its_tongue_was_growing():
    b = car(.2) + ST(creat(960, 1080, 1.15, talk=True)) + mv("grow:.7", tong("M960 660 Q1000 760 1130 780 Q1330 800 1320 900 Q1300 990 1180 960 Q1090 920 1160 870 Q1240 850 1250 900", 30)) + ST(higu(280, 1120, 1.05, side=1))
    return b + ST(T(110, 90, "gray and new, going round in a coil", 58)) + AP(.6, T(1130, 235, "It's like cutting dough.", 56))


@still((36, 36), "in", "")
def he_wasnt_going_to_start_for_that():
    b = car(.2) + ST(creat(1420, 1060, 1.0, talk=True)) + ST(higu(480, 1120, 1.25, side=1, hurt=True)) + mv("sway:4,1.6,1400,700", tong("M1400 690 Q1160 560 980 720 Q860 830 740 880", 26)) + ST("".join(at(q, p, .7, path("M-26 40 Q-40 0 -30 -20 L-34 -60 M-12 -20 L-14 -76 M8 -20 L10 -76 M26 -10 L34 -60", "none", 'stroke="#a5302f" stroke-width="17" stroke-linecap="round"') + ell(0, 14, 32, 30, "#a5302f")) for q, p in ((800, 640), (1000, 670), (1190, 700))))
    return b + ST(T(110, 90, "He hadn't sat back in thirty-three years.", 56)) + AP(.6, T(560, 1012, "He wouldn't sit.", 66))


@still((37, 37), "in", "rain")
def you_were_awake():
    b = shedw(.05, True, car(.1) + creat(960, 1010, 1.2, talk=True)) + ST(kin(1500, 1180, 1.1, age=24, wet=True))
    return b + ST(T(110, 90, "It looked straight past him, at the window.", 56)) + AP(.6, B(110, 950, "You were awake on Friday night, weren't you?", 46))


@still((38, 38), "in", "")
def he_said_never_mind():
    b = roomt(.22, "night") + ST(rect(1360, 160, 420, 620, "#e0b56a", E9) + clip('<rect x="1366" y="166" width="408" height="608"/>', shinj(1570, 900, 1.1))) + ST(at(620, 940, 1, rect(-520, -40, 1060, 160, "#e6e0f0", E9 + ' rx="40"') + rect(-560, -90, 250, 120, "#ffffff", E9 + ' rx="40"') + rect(-300, -120, 830, 180, "#a5607a", E9 + ' rx="60"') + ell(-410, -100, 96, 80, "#e6c4a0", E9) + path("M-500 -120 Q-520 -220 -400 -200 Q-330 -190 -320 -110 Q-400 -160 -460 -50 Q-496 -70 -500 -120z", "#1a1818", E9) + path("M-420 -110 q14 9 28 0 M-370 -110 q14 9 28 0", "none", K)))
    return b + ST(T(110, 90, "I breathed as if I was asleep.", 58)) + AP(.6, B(760, 260, "Kin, are you awake?", 58))


@still((39, 39), "in", "rain")
def she_was_very_kind_about_it():
    b = yardr(.05, "night") + ST(drum(1040, 1010, 1.0)) + ST(kin(620, 1120, 1.25, age=24, wet=True, side=1)) + ST(text(1130, 220, "you could go", 50, "#e6b0b3", IT) + text(1130, 284, "and sit with him", 50, "#e6b0b3", IT))
    return b + ST(T(110, 90, "I'd got one foot down off that drum.", 56)) + AP(.6, T(560, 1012, "I'd got the words ready for the tag.", 58))


@still((40, 40), "in", "rain")
def mind_out_kinu():
    b = yardr(.04, "night") + ST(goro(760, 1110, 1.3, wet=True, hot=True, side=1)) + ST(drum(1180, 1090, 1.25)) + ST(hand(1040, 900, .9, 70, *GH)) + ST(at(1420, 470, .55, path("M-120 0 Q-120 -110 0 -110 Q120 -110 120 0z", "#26324a", E9) + path("M-150 0 H120 L-120 40z", "#14181c", E9)))
    return b + ST(T(110, 90, "Yes. Yes, I know.", 62)) + AP(.6, B(130, 230, "I'm stupid, but I said that I'd take him fishing.", 48))


# ---------------------------------------------------------------- Eels
@still((41, 41), "in", "")
def he_brought_most_of_the_door():
    b = car(.15) + ST(creat(1380, 1060, 1.05, True, oil=True)) + ST(goro(420, 1110, 1.25, side=1)) + ST(drum(800, 620, .95, 100)) + AP(.3, path("M930 640 Q1080 660 1180 800 Q1240 900 1400 980 Q1100 1040 900 1010 Q1000 900 920 700z", "#1c1c22", E9)) + ST(rect(30, 180, 150, 560, TRG, E9 + ' transform="rotate(-9 100 460)"'))
    return b + ST(T(110, 90, "twenty liters of black axle oil", 58)) + AP(.6, T(560, 1012, "It turned right round to look at him.", 56))


@still((42, 42), "in", "")
def you_dont_pull():
    b = car(.17) + ST(goro(560, 1010, 1.3, side=1)) + ST(creat(1500, 1060, .95, oil=True, talk=True)) + mv("jitter:3", tong("M1480 700 Q1240 740 1000 800 Q900 830 820 850", 28)) + ST(hand(800, 880, .95, 62, *GH) + tong("M760 800 Q820 760 860 830 M730 850 Q800 800 840 880", 22) + hand(980, 940, .95, 40, *GH) + tong("M940 850 Q1000 800 1040 880", 22))
    return b + ST(T(110, 90, "the thing about an eel is that you don't pull", 54)) + AP(.6, T(560, 200, "You take a turn round your wrist.", 58))


@still((43, 43), "in", "")
def what_else_am_i():
    b = car(.17) + ST(goro(620, 1110, 1.4, side=1, smile=True)) + ST(creat(1560, 1070, .92, oil=True)) + mv("jitter:4", tong("M1540 720 Q1300 720 1130 820 Q1030 870 960 900", 28)) + ST(hand(960, 930, 1.0, 56, *GH) + tong("M910 850 Q970 810 1020 880", 22))
    return b + ST(T(110, 90, "It was the first time it had tried to get away.", 52)) + AP(.6, B(820, 210, "Go on, then. What else am I?", 56))


@still((44, 44), "in", "")
def the_whole_of_that_end_went_orange():
    b = car(.12) + mv("flicker:.25", glow(1500, 700, 760, 560, 1.4, "warm")) + ST(creat(1520, 1060, .95, oil=True)) + mv("sway:3,1.1", "".join(path(f"M{q} 1070 q-50 -{h} 20 -{h + 90} q10 60 50 40 q50 -60 40 -{h} q60 120 0 {h + 90}z", c, E9) for q, h, c in ((1200, 160, "#f0a03a"), (1420, 250, "#e8742f"), (1640, 190, "#f0a03a")))) + ST(higu(420, 1110, 1.2, side=1, hurt=True) + kin(860, 1130, 1.0, age=24, side=1)) + mv("slide:420,60,.05,.35", lantp(900, 620, .8, hang=False))
    return b + ST(T(110, 90, "Goro nodded. He threw it underarm.", 58)) + AP(.6, T(180, 230, "like a sheet being shaken out", 54))


@still((45, 45), "in", "")
def faster_and_faster():
    b = car(.12) + mv("flicker:.25", glow(1360, 700, 800, 600, 1.4, "warm")) + ST(creat(1360, 1060, 1.05, oil=True, talk=True)) + mv("sway:3,1", "".join(path(f"M{q} 1080 q-50 -{h} 20 -{h + 80} q10 60 50 40 q50 -60 40 -{h} q60 120 0 {h + 80}z", c, E9) for q, h, c in ((1010, 120, "#f0a03a"), (1230, 90, "#e8742f"), (1480, 110, "#f0a03a"), (1700, 160, "#e8742f")))) + ST(higu(480, 1110, 1.25, side=1, hurt=True))
    return b + ST(T(110, 90, "It was going through the list for him.", 58)) + AP(.6, T(130, 230, "He was nodding, as you'd nod at the radio.", 50))


@still((46, 46), "in", "")
def because_youre_late():
    b = car(.14) + mv("flicker:.2", glow(1400, 800, 700, 460, 1.2, "warm")) + ST(creat(1420, 1080, 1.0, True, oil=True)) + ST(higu(560, 1110, 1.45, side=1, cap=False)) + mv("sway:3,1.2", "".join(path(f"M{q} 1080 q-40 -80 20 -150 q10 50 40 30 q40 -50 30 -90 q50 100 0 210z", c, E9) for q, c in ((1090, "#f0a03a"), (1700, "#e8742f"))))
    return b + ST(T(110, 90, "Why doesn't it go in?", 62)) + AP(.6, B(720, 210, "Because you're late. I say it every night.", 50))


@still((47, 47), "in", "rain")
def ive_come():
    b = rect(0, 0, 1920, 1080, "#1a2238") + path("M-20 760 Q700 680 1940 740 V1100 H-20z", "#2f3f38", E9) + "".join(line(f"M-20 {q} H1940", INK, 20) + line(f"M-20 {q} H1940", "#a9b4b9", 8) for q in (1010, 1060)) + rect(1660, 180, 30, 580, "#59626b", E9) + circ(1675, 210, 40, "#5ad98a", E9) + dim(.03)
    b += mv("bob:3,1.2", rect(520, 860, 860, 50, "#8a5f3a", E9) + circ(640, 950, 44, "#33383f", E9) + circ(1260, 950, 44, "#33383f", E9) + at(1000, 840, .9, pillow(0, 0, .8, coat="#8a8f7a", shut=False)) + "".join(ell(620 + q, 790, 15, 22, "#dfb58c", K) for q in (0,))) + ST(higu(230, 1110, 1.05, side=1, hurt=True) + kin(1620, 1120, 1.1, age=24, wet=True) + lantp(1360, 700, .7, hang=False))
    return b + ST(T(110, 90, "Who's going to come and fetch me?", 58)) + AP(.6, B(700, 260, "I am. I'm here. I've come.", 58))


# ---------------------------------------------------------------- Goro's Night
@still((48, 48), "in", "")
def half_for_each():
    b = rect(0, 0, 1920, 1080, "#a9b5b5") + path("M-20 620 Q700 480 1940 560 V1100 H-20z", "#6b7f59", E9) + dim(.03) + ST("".join(at(q, 860, 1, rect(-120, -420, 240, 420, "#a9aaa5", E9) + rect(-160, -10, 320, 50, "#8a8b86", E9) + text(-94, -230, n_, 50, INK, BD)) for q, n_ in ((520, "SHINJI"), (1000, "GORO")))) + ST(at(520, 980, 1, rect(-150, -50, 300, 110, "#e6e2d3", E9) + "".join(hook(-100 + i * 90, 10, .5 + i * .1) for i in range(3))) + at(1000, 980, 1, rect(-150, -50, 300, 110, "#e6e2d3", E9) + "".join(hook(-100 + i * 90, 10, .5 + i * .1) for i in range(3)))) + ST(fath(1570, 1110, 1.2))
    return b + ST(T(110, 90, "No. He died. That's a different thing.", 58)) + AP(.6, T(660, 200, "He knew who was there.", 60))


@still((49, 49), "in", "")
def a_stone_up_by_the_line():
    b = rect(0, 0, 1920, 1080, "#59647f") + path("M-20 560 Q700 420 1940 520 V800 H-20z", "#3f5a4a", E9) + rect(-20, 780, 1960, 320, "#59695a", E9) + "".join(line(f"M-20 {q} H1940", INK, 20) + line(f"M-20 {q} H1940", "#a9b4b9", 8) for q in (720, 760)) + dim(.03) + ST(trainx(1500, 720, .55, True, 2)) + ST(rect(560, 330, 420, 640, "#a9aaa5", E9 + ' rx="60"') + text(668, 520, "GORO", 88, INK, BD) + text(634, 620, "28.6.1978", 48, INK, BD) + rect(500, 950, 540, 70, "#8a8b86", E9)) + ST(lantp(1160, 920, .8, hang=False) + higu(280, 1110, 1.05, side=1, sling=True))
    return b + ST(T(110, 90, "and nothing about pickles", 60)) + AP(.6, T(860, 1012, "The year after, there was one at every station.", 48))


@still((50, 50), "in", "rain")
def its_always_tonight():
    b = plat(.02, "night") + ST(trainx(960, 800, .62, True, 3)) + ST(rect(-20, 800, 1960, 300, "#59595a", E9) + rect(-20, 800, 1960, 22, "#e0c04a", K)) + ST(kin(1300, 1110, 1.15) + host(500, 1110, 1.1)) + ST("".join(lantp(q, 330, .72) for q in (330, 580, 830, 1230, 1480)))
    return b + ST(T(110, 90, "Goro's Night. The last train runs with all its lamps on.", 50)) + AP(.6, B(560, 392, "Well, you did say nobody.", 56))


@still((51, 51), "in", "")
def a_card_with_a_little_ring_on_it():
    b = desk2() + ST(jarh(560, 740, 1.15)) + ST(at(1370, 560, 1, rect(-360, -230, 720, 460, "#fbf7ea", E9) + circ(-180, 0, 110, "none", f'stroke="{INK}" stroke-width="18"') + "".join(path("M0 -150 V-50 M-26 -76 L0 -44 L26 -76", "none", f'stroke="{INK}" stroke-width="18" transform="translate(-180 0) rotate({a})"') for a in (0, 120, 240)) + "".join(line(f"M20 {-90 + i * 56} H{300 - (i % 2) * 70}", "#8a8a85", 12) for i in range(4)))) + ST(hand(1700, 860, .9, -60, "#e9c4aa", "#59626b"))
    return b + ST(T(110, 90, "They'd sent a tall Englishman with a cold.", 56)) + AP(.6, T(900, 1012, "I believe that you'd know him.", 56))


@still((52, 52), "in", "")
def id_had_a_desk_on_the_same_corridor():
    b = rect(0, 0, 1920, 1080, "#8a9595") + path("M620 220 H1300 L1940 -20 H-20z", "#c9d0cc", E9) + path("M620 760 H1300 L1940 1100 H-20z", "#59626b", E9) + rect(620, 220, 680, 540, "#6b7a7a", E9) + rect(820, 300, 280, 460, "#33485a", E9) + circ(1070, 540, 14, "#c9a04a", K) + rect(880, 350, 160, 110, "#a9c4a0", E9) + "".join(path(p, "#7a8585", E9) for p in ("M120 120 L360 210 V850 L120 960z", "M1800 120 L1560 210 V850 L1800 960z")) + dim(.12)
    b += ST(host(430, 1120, 1.2)) + ST(rect(640, 960, 420, 160, "#a5764a", E9) + rect(740, 910, 180, 60, "#e6c48f", E9 + ' rx="18"')) + mv("pulse:.4,6", tong("M960 460 Q960 560 900 640 Q840 730 780 760", 14))
    return b + ST(T(110, 90, "I used to eat my lunch by myself.", 58)) + AP(.6, B(1120, 330, "That's how it does it.", 56))


# ---------------------------------------------------------------- Item Number One
@still((53, 53), "in", "")
def this_was_formerly_a_person():
    b = desk2() + ST(sheetk(270, 190, ["It lives on shame.", "It has to have it", "fresh.", "This was formerly", "a person. Please", "find out who."], 1.1, -2, 760, "", 62)) + ST(sheetk(1240, 420, ["Received", "with thanks"], .9, 4, 540, "RECEIPT", 62)) + ST(penk_(1190, 860, 1.0, -150) + hand(1420, 960, .85, -60, *IH))
    return b + ST(T(110, 90, "She'd seen the letter before it was posted.", 54)) + AP(.6, T(560, 1012, "Nobody ever did.", 64))


@still((54, 54), "in", "")
def item_number_one():
    b = plat(.12, "dusk") + ST(brass(960, 560, 1.45)) + ST(hand(620, 900, 1.3, 50, *HH))
    return b + ST(T(110, 90, "The railway opened in May of 1926.", 58)) + AP(.6, T(860, 1012, "It was as big as a coin.", 58))


@still((55, 55), "in", "")
def you_put_a_tag_on_it():
    b = car(.08) + ST(itemg(960, 1010, 1.3)) + ST(rect(560, 940, 800, 160, "#34507a", E9)) + ST(who(330, 1120, 1.1, "#dfb58c", "#1a1818", "part", "#33302f", GOLD, 1, beard="moustache", hat=("cap", "#26324a"), over=collar("#ffffff", "#14181c")))
    return b + ST(T(110, 90, "in the end carriage, at ten past eleven at night", 54)) + AP(.6, B(1180, 300, "There's a procedure.", 56))


@still((56, 56), "in", "")
def so_theyd_given_her_a_shelf():
    b = basem(.06, True) + ST(rect(560, 420, 860, 240, "#59402a", E9) + rect(560, 640, 860, 28, "#59402a", E9)) + ST(clip('<rect x="560" y="200" width="860" height="440"/>', at(980, 700, 1, itemg(0, 0, .92))) + rect(700, 600, 560, 50, "#a5503f", E9)) + ST(line("M850 190 V400", "#c9d3cf", 0) + rect(1500, 300, 320, 220, "#f0e4c4", E9) + text(1530, 376, "1 blanket", 44, INK, IT) + text(1530, 450, "3 sen", 44, INK, IT))
    return b + ST(T(110, 90, "You keep a thing for six months.", 58)) + AP(.6, T(560, 1012, "from May until November, with the hats", 56))


@still((57, 57), "in", "")
def told_her_that_nobody_has_come():
    b = desk2() + ST(ledgk(960, 570, ["Item 1 inquired again.", "Told her that nobody has come.", "Told her nobody has asked.", "Item 1 would not eat. Told her", "that nobody would mind either way."], 1.1, -1, 1370, 60)) + ST(penk_(1610, 900, 1.0, -150))
    return b + ST(T(110, 90, "every Saturday, in pencil", 60)) + AP(.6, T(860, 1012, "He didn't mean it cruelly.", 58))


@still((58, 58), "in", "")
def it_was_only_passing_it_on():
    b = basem(.06) + ST(higu(1200, 1110, 1.3) + kin(560, 1110, 1.2, age=31, side=1)) + ST(ledgk(880, 830, ["nobody has come", "nobody has come", "nobody has come"], .5, -2, 760, 60))
    return b + ST(T(110, 90, "It was twenty-six Saturdays.", 60)) + AP(.6, T(700, 280, "It was only passing it on.", 60))


@still((59, 59), "in", "")
def it_would_tuck_them_in():
    b = car(.18) + ST(clip('<rect x="0" y="0" width="1920" height="960"/>', folk(1, 640, 1010, 1.05, shut=True)) + rect(330, 900, 620, 130, "#34507a", E9)) + ST(creat(1290, 1060, 1.0, True)) + mv("sway:2,6", tong("M1290 720 Q1080 640 860 740 Q760 800 640 800", 20))
    return b + ST(T(110, 90, "Oh, I know this one. I know what you say to them.", 54)) + AP(.6, T(560, 200, "It never knew it was doing any harm.", 56))


@still((60, 60), "in", "")
def issued_with_one_umbrella():
    b = car(.12) + ST(itemg(560, 1010, 1.2, side=-1)) + ST(rect(200, 940, 760, 160, "#34507a", E9)) + ST(at(900, 1040, .95, umbr(0, 0, 1, 10, scorch=False))) + ST(ledgk(1430, 560, ["Returned to train.", "Issued with one", "umbrella, blue,", "unclaimed."], 1.0, 3, 760, 60, ""))
    return b + ST(T(110, 90, "They put her back in the same seat.", 58)) + AP(.6, T(1000, 1012, "It was a wet night.", 60))


# ---------------------------------------------------------------- Returned to Train
@still((61, 61), "in", "")
def it_isnt_anybodys():
    b = plat(.03, "night") + ST(benchk(960, 940, 1.0, 1700)) + ST(at(1420, 1050, 1.1, umbr(0, 0, 1, 7))) + ST(kin(560, 1110, 1.25, side=1)) + mv("fall:120,3", ell(1420, 1020, 8, 20, "#a5d9f0", K))
    return b + ST(T(110, 90, "a scorch right up the one side", 58)) + AP(.6, B(700, 335, "It isn't anybody's. That's the trouble.", 50))


@still((62, 62), "in", "rain")
def it_always_turns_up():
    b = plat(.04, "night") + ST(benchk(900, 940, 1.0, 1100)) + ST(clip('<rect x="0" y="0" width="1920" height="940"/>', folk(1, 660, 1040, 1.0, coat="#26324a")) + rect(420, 910, 480, 40, "#8a5f3a", E9)) + ST(at(1130, 1040, .95, umbr(0, 0, 1, 6, eye=True))) + ST(kin(1600, 1120, 1.1))
    return b + ST(T(110, 90, "a schoolgirl at Mizuno, with a face like chalk", 56)) + AP(.6, B(960, 400, "I ask it who's expecting it.", 52))


@still((63, 63), "in", "")
def ive_come_about_item_number_one():
    b = plat(.03, "night") + ST(benchk(1260, 940, 1.0, 1200)) + ST(at(1480, 1050, 1.05, umbr(0, 0, 1, 6))) + ST(kin(860, 1110, 1.25, side=1)) + ST(sheetk(120, 640, ["Item 1", "Claimed by:", "K. Asahino"], .8, -4, 520, "RELEASE", 62))
    return b + ST(T(110, 90, "I'm sorry that it took so long.", 60)) + AP(.6, B(560, 300, "Good evening, I'm Asahino.", 54))


@still((64, 64), "in", "")
def i_told_it_about_my_day():
    b = homek(.08) + mv("flicker:.2", glow(1260, 760, 460, 340, .8, "warm")) + ST(rect(1120, 620, 300, 380, "#33383f", E9) + rect(1170, 760, 200, 130, "#f0903a", E9) + rect(1240, 100, 60, 520, "#33383f", E9)) + ST(at(980, 1050, 1.0, umbr(0, 0, 1, -5))) + ST(kin(440, 1110, 1.25, side=1, hatk=False)) + ST(cup(760, 1010, .8))
    return b + ST(T(110, 90, "Last year it had stayed for Christmas.", 58)) + AP(.6, T(520, 235, "forty-three, against twenty-six", 58))


@still((65, 65), "in", "")
def i_told_him_that_it_was_allowed():
    b = basem(.06) + ST(rect(1080, 420, 440, 700, "#59463a", E9 + ' rx="40"')) + ST(at(1290, 1080, 1, higu(0, 0, 1.2, cap=False, shut=True), 8)) + ST(kin(520, 1110, 1.2, age=35, side=1)) + ST(rect(700, 960, 420, 160, "#8a5f3a", E9) + ell(910, 950, 150, 34, "#f4efe0", E9) + path("M800 940 Q880 900 980 930 L1030 904 V966 L980 946 Q880 970 800 940z", "#6b8794", E9))
    return b + ST(T(110, 90, "That's wrong, I've done you a mackerel.", 58)) + AP(.6, B(640, 240, "I forgot to say my list last night.", 50))


@still((66, 66), "in", "")
def the_whole_train_was_talking():
    b = plat(.02, "night", y=860) + ST(rect(-20, 330, 1960, 470, TRG, E9) + rect(-20, 310, 1960, 40, "#d9d3bd", E9) + "".join(rect(40 + i * 380, 400, 320, 260, "#ffe29a", E9) for i in range(5)) + "".join(clip(f'<rect x="{46 + i * 380}" y="406" width="308" height="248"/>', folk(i, 130 + i * 380, 740, .5, smile=True) + folk(i + 3, 280 + i * 380, 740, .5, side=-1, smile=True)) for i in range(5)) + line("M-20 720 H1940", "#e6d2a5", 16)) + ST(rect(-20, 860, 1960, 260, "#59595a", E9) + rect(-20, 860, 1960, 22, "#e0c04a", K)) + ST(glov(1600, 1120, 1.0, smile=True) + kin(560, 1120, 1.05, side=1))
    return b + ST(T(110, 90, "He said it was much more dangerous now.", 56)) + AP(.6, B(130, 190, "And he had another helping.", 52))


@still((67, 67), "in", "")
def if_found_alone():
    b = plat(.06, "night") + ST(tagk(520, 650, ["ITEM|one guest", "VALUE|see over"], 1.0, -4, 660, 74)) + ST(tagk(1360, 680, ["If found alone,", "please return to", "K. Asahino"], 1.0, 4, 660, 74))
    return b + ST(T(110, 90, "She hung it round my neck like a medal.", 58)) + AP(.6, T(960, 1012, "And it wasn't dripping.", 62))


@still((68, 68), "in", "")
def good_i_was_expecting_you():
    b = wall("#59647a", .12) + ST(rect(1240, 120, 520, 980, "#6b4a30", E9) + circ(1310, 640, 24, "#c9a04a", E9)) + ST(line("M1500 330 V380", INK, 22) + tagk(1500, 690, ["If found", "alone"], .72, 2, 460, 84)) + ST(host(480, 1110, 1.3)) + ST(at(700, 720, .9, phone(0, 0, 1.0, 70)))
    return b + ST(T(110, 90, "If it's very polite, I go and get the tag down.", 56)) + AP(.6, B(560, 250, "Good, I was expecting you.", 60))
