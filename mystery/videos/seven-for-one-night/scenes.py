LIST = ("S", "G", "A", "L", "A", "I", "I")


# Chapter 1: Hook Eight ---------------------------------------------------------------------
@still((1, 1), "in", "snow|")
def the_seven_worst_guests_in_the_world():
    b = passk("night", .0, 640) + ST("".join(gsm(i, 90 + (i - 1) * 112, 1010 - (i % 2) * 16, .95) for i in range(1, 8)))
    return b + ST(T(110, 90, "the second Thursday of November", 48)) + AP(.6, T(860, 1040, "They asked for extra blankets.", 48))


@still((2, 2), "in", "dust|")
def ten_of_them_in_photocopy():
    b = archk(.1) + "".join(ST(nbook(160 + i * 420, 640 - (i % 2) * 30, .46, ("boiler noisy", "2 eggs", "room 3 tap"), str(1974 + i), (i - 1) * 3)) for i in range(4))
    return b + ST(T(110, 90, "a basement reading room", 50)) + AP(.6, T(760, 1040, "a coffee ring, always in the same corner", 46))


@still((3, 3), "in", "dust|")
def i_dont_sleep_she_wrote():
    b = lobby(.04, True, False) + mv("still", rosalba(640, 1050, 1.35)) + rect(300, 850, 1320, 240, WD2, E9) + rect(270, 820, 1380, 46, WD, E9) + ST(nives(1180, 720, .85, 3))
    return b + ST(T(110, 90, "Rosalba Quadri, thirty-two", 50)) + AP(.6, B(860, 210, "I don't sleep.", 56))


@still((4, 4), "in", "")
def a_face_like_a_horse_in_the_rain():
    b = kitch(.04) + mv("still", otto(760, 1110, 1.6, side=1)) + ST(bowlk(1240, 1000, 1.2)) + steam(1230, 660, 180, 240, 6)
    return b + ST(T(110, 1020, "Signor Otto", 54)) + AP(.6, T(700, 90, "he stood there until it was gone", 50))


@still((5, 5), "in", "dust|")
def there_was_a_key_on_hook_eight():
    b = rect(0, 0, 1920, 1080, "#a5835a") + ST(boardk(960, 420, 1.75)) + ST(hand(760, 860, 1, -8, PINK, "#6b4a6f"))
    return b + ST(T(110, 90, "five, six, seven, and then nine", 50)) + AP(.6, B(1300, 860, "That one's not in use.", 50))


@still((6, 6), "in", "dust|")
def he_smoothed_every_one_of_them():
    b = rect(0, 0, 1920, 1080, "#b59a72") + rect(0, 760, 1920, 320, "#7a5a3f", E9) + ST(rect(260, 480, 1300, 420, "#6b4526", E9) + rect(290, 440, 1240, 90, "#fffaf0", 'rx="30" stroke="#14181c" stroke-width="9"') + rect(290, 520, 1240, 330, "#a5503f", E9) + "".join(rect(290, 560 + i * 110, 1240, 40, "#d9ab4a", K) for i in range(3))) + mv("slide:260,0,.2,.8", hand(820, 560, 1.25, 12, "#c3bcb0", "#5f6b73"))
    return b + ST(T(110, 90, "a party of seven, for one night", 50)) + AP(.6, B(900, 230, "They're all in the same line.", 50))


@still((7, 7), "in", "")
def with_snow_on_their_shoulders():
    b = lobby(.06, True, False, flip=True, desk=False) + ST("".join(gsm(i, 180 + (i - 1) * 205, 1010, 1.55) for i in range(1, 8))) + "".join(ST(ell(180 + (i - 1) * 205 + q, 1010 - 1.55 * (286 if i != 7 else 372), 24, 9, "#fdfefe", K)) for i in range(1, 8) for q in (-66, 66) if i not in (1,))
    return b + ST(T(110, 90, "November 14, 1974", 50)) + AP(.6, T(110, 200, "now it was facing the wall", 50))


@still((8, 8), "in", "dust|")
def seven_signatures():
    b = desk_() + ST(rect(420, 170, 1080, 760, "#f7efd9", E9) + "".join(line(f"M480 {330 + i * 88} H1440", "#b5a58a", 5) + text(510, 312 + i * 88, f"{i + 1}", 44, "#8a7a5f") + text(620, 316 + i * 88, c, 70, "#26304a", BD) + path(f"M690 {306 + i * 88} q{20 + i * 6} -34 50 0 t60 -6 t50 6 t70 -8 t{80 + i * 9} 4", "none", 'stroke="#26304a" stroke-width="6"') for i, c in enumerate(LIST)))
    return b + ST(T(110, 90, "She'd been told not to read them", 48)) + AP(.6, T(1130, 1020, "She numbered them.", 52))


# Chapter 2: In Order of Arrival ------------------------------------------------------------------
@still((9, 9), "in", "dust|")
def room_one():
    b = doork(1) + mv("still", g7(1, 1330, 1110, 1.55, side=-1)) + ST(at(520, 860, 1.5, path("M-80 0 V-170 Q-80 -210 -40 -220 H40 Q80 -210 80 -170 V0z", "#d9e6ec", E9) + path("M80 -170 Q140 -160 130 -100 Q124 -60 80 -56", "none", E9) + path("M-70 -190 L-30 -230 L0 -200 L34 -236 L70 -190", "#f4fbff", E9) + "".join(line(q, "#8fb5c9", 7) for q in ("M-40 -140 l30 40 l-20 30", "M20 -120 l24 50"))))
    return b + ST(T(110, 90, "He carried all their bags.", 50)) + AP(.6, B(110, 230, "I sat in somebody's chair once.", 48))


@still((10, 10), "in", "dust|")
def room_two():
    b = doork(2) + mv("still", g7(2, 1330, 1110, 1.55, side=-1)) + ST(mugk_(520, 860, 1.5)) + steam(520, 560, 140, 200, 5) + "".join(mv(f"bob:{8 + i % 3 * 4},{1 + i * .2}", ell(1040 + (i * 173) % 560, 240 + (i * 97) % 380, 11, 7, "#14181c", K)) for i in range(9))
    return b + ST(T(110, 90, "her wedding ring was on her thumb", 48)) + AP(.6, T(110, 220, "They would keep hoping.", 52))


@still((11, 11), "in", "dust|")
def room_three():
    b = doork(3) + mv("still", g7(3, 1330, 1110, 1.55, side=-1)) + ST(at(520, 880, 1.3, ell(0, 0, 210, 54, "#fffaf0", E9) + ell(0, -6, 150, 32, "#e6e0d0", K) + circ(-60, -16, 30, "#3f5a7a", K) + circ(20, -24, 26, "#a5503f", K) + circ(80, -10, 40, "#c9cfd2", E9) + text(68, 4, "5", 40, INK, BD)))
    return b + ST(T(110, 90, "He never once looked at my face.", 48)) + AP(.6, T(110, 220, "He paid for all seven.", 52))


@still((12, 12), "in", "dust|")
def room_four():
    b = doork(4) + mv("still", g7(4, 1330, 1110, 1.55, side=-1)) + "".join(ST(polar(170 + i * 270, 480 + (i % 2) * 40, .8, i)) for i in range(3))
    return b + ST(T(110, 90, "a lady? a boy? a schoolmistress?", 48)) + AP(.6, B(110, 900, "It's easier for everybody.", 48))


@still((13, 13), "in", "dust|")
def room_five():
    b = doork(5) + mv("still", g7(5, 1330, 1110, 1.5, side=-1)) + ST(at(480, 760, 1.3, path("M-190 -100 Q0 -140 190 -100 Q220 0 190 100 Q0 140 -190 100 Q-220 0 -190 -100z", RD, E9) + ell(0, 0, 100, 50, "#8f2a24") + "".join(circ(q * 190, r_ * 100, 18, BRS, K) for q in (-1, 1) for r_ in (-1, 1))))
    return b + ST(T(110, 90, "a cushion, gone flat in the middle", 48)) + AP(.6, B(110, 260, "You'll knock for us at three.", 50))


@still((14, 14), "in", "dust|")
def room_six():
    b = doork(6) + ST("".join(path(f"M{1330 + 60 * i} 1090 Q{1500 + 60 * i} {960 - 40 * i} {1760 + 30 * i} 1050", "none", f'stroke="{c}" stroke-width="{w}" stroke-linecap="round"') for i, c, w in ((0, "#14181c", 104), (0, "#2f7a55", 84), (0, "#59a57f", 10)))) + mv("still", g7(6, 1330, 1110, 1.5, side=-1)) + ST(nives(480, 700, 1.3, -4))
    return b + ST(T(110, 90, "there was still some of her going past", 46)) + AP(.6, B(110, 230, "How lovely for you.", 54))


@still((15, 15), "in", "dust|")
def room_seven():
    b = doork(7) + mv("still", g7(7, 1330, 1110, 1.34, side=-1)) + ST(boots(470, 940, 1.7, "#4a3322")) 
    return b + ST(T(110, 90, "his boots, carried up in front of him", 46)) + AP(.6, B(110, 250, "I'm sorry to be a nuisance.", 50))


@still((16, 16), "in", "dust|")
def seven_people_all_letting_go():
    b = corrk(.2, nums=(1, 2, 3, 4)) + "".join(ST(path(f"M{q} 780 q60 -40 120 0 t120 0 t120 0", "none", 'stroke="#c9b5c9" stroke-width="15" stroke-linecap="round" opacity=".6"')) for q in (60, 420, 780, 1140, 1500)) + ST(at(960, 990, 1.4, rect(-260, -15, 210, 30, "#e6c060", E9) + path("M-50 -15 L-20 -4 L-44 4 L-16 15 H-50z", "#d9b98a", K) + rect(60, -15, 200, 30, "#e6c060", E9) + path("M60 -15 L36 -2 L56 6 L30 15 H60z", "#d9b98a", K) + path("M260 -15 L310 0 L260 15z", "#ecd3a9", E9)))
    return b + ST(T(110, 84, "a sort of long breath", 52)) + AP(.6, T(1000, 84, "I hadn't been angry before that", 48))


@still((17, 17), "in", "snow|")
def at_three_i_knocked():
    b = passk("night", .0, 620, tl=1) + ST("".join(gsm(i, q, r_, s, back=True) for i, q, r_, s in ((1, 930, 1010, .8), (2, 700, 960, .8), (3, 480, 1020, .9), (4, 260, 940, .75), (5, 1080, 900, .7), (6, 90, 1010, .9), (7, 1700, 1020, .9)))) + ST(clockw(1000, 330, .8, 3, 0))
    return b + ST(T(110, 90, "none of them went the same way", 50)) + AP(.6, T(860, 1045, "I couldn't find it", 50))


# Chapter 3: Twenty to Four ----------------------------------------------------------------------------
@still((18, 18), "in", "dust|")
def cuttings_from_the_valley_paper():
    b = desk_() + "".join(ST(at(q, r_, 1, rect(0, 0, 470, 300, "#e9e2cc", E9) + text(26, 64, t1, 40, INK, BD) + text(26, 112, t2, 40, INK, BD) + "".join(line(f"M26 {150 + j * 26} H{430 - (j * 47) % 120}", "#8f8a7a", 7) for j in range(5)), rot)) for q, r_, t1, t2, rot in ((170, 220, "BARN BURNED", "IN ORZO", -4), (740, 180, "POLICE:", "40 CALLS", 3), (1290, 260, "SAUSAGES", "HALF PRICE", -2), (430, 610, "BROTHERS", "FIGHT", 4), (1030, 620, "A GATE", "DISPUTE", -3)))
    return b + ST(T(110, 90, "every one of them from a Friday", 50)) + AP(.6, T(1130, 1040, "It had been over a gate.", 50))


@still((19, 19), "in", "")
def it_wouldnt_be_big_enough():
    b = rect(0, 0, 1920, 1080, "#a5835a") + "".join(ST(clockw(270 + i * 330, 340, .85, 3, m) + text(190 + i * 330, 560, str(1974 + i), 66, "#33261c", BD)) for i, m in enumerate((0, 20, 40))) + mv("still", otto(1420, 1110, 1.4)) + ST(keyk(1090, 800, 1.3, "8", True, -12)) + ST(hand(1000, 960, .8, 60, PINK, "#6b4a6f"))
    return b + ST(T(110, 90, "They were getting slower.", 50)) + AP(.6, B(110, 700, "It wouldn't be big enough.", 48))


@still((20, 20), "in", "")
def in_the_stove():
    b = rect(0, 0, 1920, 1080, "#59463a") + rect(0, 800, 1920, 280, "#3f2f24", E9) + ST(at(960, 900, 1, rect(-260, -560, 520, 560, "#33383d", E9) + rect(-180, -430, 360, 270, "#ff9a3a", E9) + path("M-120 -160 Q-140 -300 -60 -380 Q-40 -280 0 -330 Q50 -400 60 -290 Q120 -330 120 -160z", "#ffcf5a", K) + rect(-60, -720, 120, 170, "#33383d", E9))) + glow(960, 620, 760, 460, .9) + "".join(ST(at(q, r_, 1, rect(0, 0, 150, 190, "#fffaf0", K) + "".join(line(f"M18 {30 + j * 26} h{110 - (j * 31) % 40}", "#26304a", 5) for j in range(6)), a)) for q, r_, a in ((1290, 700, 14), (1420, 800, -8), (480, 760, -16)))
    return b + ST(T(110, 90, "four sides, to my sister", 50)) + AP(.6, T(860, 1030, "nights I didn't like myself", 50))


@still((21, 21), "in", "")
def it_had_been_over_a_card():
    b = tabletop("#59704a", 960, 480) + ST(at(620, 560, 1.7, rect(-130, -190, 260, 380, "#fffaf0", 'rx="20" stroke="#14181c" stroke-width="9"') + "".join(at(q, r_, .52, path("M-50 -60 H50 Q50 10 8 20 V50 H30 V64 H-30 V50 H-8 V20 Q-50 10 -50 -60z", BRS, E9)) for q, r_ in ((-70, -120), (0, -120), (70, -120), (0, -20), (-70, 90), (0, 90), (70, 90))), -8)) + ST(at(1330, 680, 1.4, path("M-60 -110 Q-90 -30 -20 60 L10 40 Q60 -20 40 -110 Q0 -150 -60 -110z", "#fdf3e4", E9) + ell(0, 90, 260, 50, "#fffaf0", E9) + path("M-30 80 L-10 40 L20 44 L16 90z", "#fdf3e4", E9)))
    return b + ST(T(110, 90, "the seven of cups", 52)) + AP(.6, T(1000, 1020, "and Pia had eaten a whole ham", 50))


@still((22, 22), "in", "dust|")
def which_was_her_good_foot_for_hopping():
    b = desk_() + ST(nbook(260, 230, 1.15, ("He sat up with me until it was light.", "He asked about Nives. It hadn't hurt as much.", "*He looks terrible this morning."), "1976")) + ST(nives(1540, 520, 1.25, 5))
    return b + ST(T(110, 90, "a page with only three lines on it", 50))


@still((23, 23), "in", "")
def then_it_stops():
    b = kitch(.08) + mv("still", lunghi(560, 1110, 1.35, side=1)) + ST(phone_(1180, 980, 1.1)) + ST(bowlk(900, 1020, .8))
    return b + ST(T(110, 90, "Brigadier Lunghi, who came for the soup", 44)) + AP(.55, B(860, 180, "Forty calls. And then it stops.", 48))


@still((24, 24), "in", "dust|")
def or_the_sins_of_course():
    b = archk(.02) + mv("still", aurelio(560, 1110, 1.45, side=1)) + ST(at(1020, 260, 1, rect(0, 0, 640, 690, "#fffaf0", E9) + text(170, 74, "SEVEN SINS", 46, RD, BD) + "".join(text(60, 160 + i * 74, f"{i + 1}. {w}", 50, "#26304a", BD) for i, w in enumerate(("superbia", "gula", "avaritia", "luxuria", "acedia", "invidia", "ira"))), 3))
    return b + ST(T(110, 90, "each with its own devil, by name", 48))


@still((25, 25), "in", "dust|")
def i_did_it_on_the_back_of_my_hand():
    b = desk_() + ST(hand(900, 330, 2.6, 6, "#c79a80", "#4a5564")) + ST(at(1190, 260, 1, rect(0, 0, 560, 640, "#f7efd9", E9) + "".join(text(40, 86 + i * 82, f"{i + 1}", 54, RD, BD) + text(120, 86 + i * 82, w, 54, "#26304a", IT) for i, w in enumerate(("pride", "gluttony", "greed", "lust", "sloth", "envy", "wrath"))), 2)) + ST(text(752, 842, "SALIGIA", 56, "#26304a", BD))
    return b + ST(T(110, 90, "they used to learn it as one word", 48)) + AP(.6, T(860, 1020, "He'd thanked her for the blanket.", 48))


# Chapter 4: Flour on the Stairs ----------------------------------------------------------------------------
@still((26, 26), "in", "dust|")
def shed_put_flour_down():
    b = corrk(.06, flour=True, nums=(5, 6, 7, 9)) + ST(at(560, 760, 1.5, ell(0, 0, 160, 44, "#c9cfd2", E9) + path("M-160 0 V-60 H160 V0 Q160 44 0 44 Q-160 44 -160 0z", "#a5703f", E9) + ell(0, -60, 160, 40, "#fffdf6", E9))) + "".join(mv(f"fall:200,{1.4 + i * .2}", circ(430 + i * 44, 860, 7, "#fffdf6", K)) for i in range(7))
    return b + ST(T(110, 84, "November 9, 1978", 50)) + AP(.6, T(860, 1030, "I'd have their feet", 52))


@still((27, 27), "in", "")
def there_wasnt_a_mark_on_it():
    b = corrk(.16, flour=True) + mv("still", rosalba(560, 1120, 1.2)) + ST(lampo(960, 1020, .9)) + ST(line("M760 1080 L900 760", "#33383d", 21)) + "".join(mv(f"drift:{-60},0", line(f"M1160 {870 + i * 34} q-60 -14 -130 0", "#c9d9e6", 9, 'opacity=".7"')) for i in range(3))
    return b + ST(T(110, 84, "nobody stirred", 52)) + AP(.6, T(900, 84, "only a draft, from the linen cupboard", 48))


@still((28, 28), "in", "")
def he_stepped_back():
    b = doork(7, d=.12) + rect(0, 870, 1920, 210, "#eee6d6", E9) + mv("still", g7(7, 1330, 1110, 1.28, side=-1, over=path("M-150 -180 Q0 -110 150 -180 L190 300 H-190z", "#a5503f", E9) + "".join(path(f"M{-160 - i * 8} {-40 + i * 90} Q0 {20 + i * 90} {160 + i * 8} {-40 + i * 90}", "none", f'stroke="{BRS}" stroke-width="15"') for i in range(3)))) + mv("still", rosalba(420, 1110, 1.2)) + ST(line("M700 1060 L640 600", "#33383d", 23))
    return b + ST(T(110, 90, "in his vest, with the blanket round him", 44)) + AP(.6, B(110, 260, "Why are you doing this to us?", 46))


@still((29, 29), "in", "dust|")
def where_did_you_think_it_went_to():
    b = doork(7, d=.2) + rect(0, 870, 1920, 210, "#eee6d6", E9) + ST(at(1330, 1050, 1, figure(0, 0, 1.9, "#a5503f", "#33261c", "#d98a6b", "#4a1f17"))) + ST(at(440, 880, 1.2, path("M-200 0 V-60 Q-200 -110 -130 -110 Q-60 -110 -30 -60 L120 -40 Q170 -30 170 0z", "#7a3a2f", E9) + path("M-60 -120 V-250 H60 V-140 Q150 -130 160 -100 H-60z", "#23262c", E9)))
    return b + ST(T(110, 90, "a man who trod on your foot, on a bus", 46)) + AP(.6, B(110, 250, "Where did you think it went to?", 48))


@still((30, 30), "in", "dust|")
def so_we_go_round():
    b = passk("day", .05, 620, False, True, False, True) + ST(loadk(960, 700, 1.6)) + ST(gsm(7, 960, 1030, 1.35, back=True)) + "".join(ST(vman(i, q, 1000, 1)) for i, q in enumerate((200, 380, 1540, 1720))) + "".join(mv(f"drift:{d},-40", line(f"M{q} 760 q{d * .6:.0f} -40 {d} -30", "#4a3040", 11, 'stroke-linecap="round"')) for q, d in ((230, 150), (410, 150), (1500, -150), (1690, -150)))
    return b + ST(T(110, 90, "about two million a day", 52)) + AP(.6, B(1130, 200, "It's quite heavy.", 54))


@still((31, 31), "in", "dust|")
def always_afraid_hed_slam_it():
    b = doork(7, d=.1, open_=False) + ST(circ(1110, 520, 26, BRS, E9)) + ST(hand(1010, 560, 1.1, 96, PINK, "#6b4a6f")) + ST(clockw(400, 330, .85, 2, 15))
    return b + ST(T(110, 90, "only here, for a few hours", 50)) + AP(.6, T(110, 960, "He asked if I would shut the door.", 48))


@still((32, 32), "in", "")
def signor_otto_had_put_the_cups_out():
    b = kitch(.05) + ST("".join(gsm(i, 130 + (i - 1) * 165, 1040, 1.25) for i in range(1, 8))) + ST(rect(60, 860, 1130, 40, WD2, E9)) + "".join(ST(mugk_(130 + i * 165, 862, .7)) for i in range(7)) + mv("still", otto(1560, 1110, 1.25))
    return b + ST(T(110, 90, "they'd only been carrying it", 50)) + AP(.6, B(1130, 250, "How was it, this year?", 50))


# Chapter 5: Other People's Devils ------------------------------------------------------------------------------
@still((33, 33), "in", "")
def a_big_woman_with_a_lion_skin_collar():
    lion = path("M-170 -100 Q-190 -230 -90 -220 Q0 -170 90 -220 Q190 -230 170 -100 Q0 -10 -170 -100z", "#c98a3f", E9) + "".join(line(f"M{q} -110 l{q * .12:.0f} 34", "#8a5a24", 11) for q in range(-140, 160, 35)) + path("M-60 -120 Q0 -60 60 -120 Q50 -50 0 -40 Q-50 -50 -60 -120z", "#e6b36a", K)
    b = lobby(.05, False, False, desk=False) + mv("still", who(620, 1110, 1.6, "#c99a7a", "#4a2f20", "messy", "#6b4a3a", GOLD, 1, over=lion)) + ST(rect(1240, 260, 470, 830, "#33261c", E9) + rect(1290, 310, 370, 780, "#c9b58f", E9)) + ST(at(1475, 190, 1, circ(0, 0, 76, "#a5703f", E9) + "".join(circ(q, -14, 15, "#14181c") for q in (-28, 28)) + path("M-40 24 H40 V44 H-40z", "#fffaf0", K) + path("M-60 -60 L-84 -110 L-24 -76z M60 -60 L84 -110 L24 -76z", "#a5703f", E9)))
    return b + ST(T(110, 90, "the spring of 1979", 50)) + AP(.6, B(110, 230, "May I have my supper in the hall?", 44))


@still((34, 34), "in", "")
def that_was_only_a_fever():
    b = lobby(.14, False, False) + ST(nives(960, 660, 1.25)) + ST(at(1420, 800, 1.1, path("M-210 -20 H120 Q180 -20 200 0 L-210 16z", "#d9e0e3", E9) + rect(-360, -26, 156, 46, WD2, E9))) + ST(lampo(480, 820, 1))
    return b + ST(T(110, 90, "Was she one of yours?", 54)) + AP(.6, B(110, 230, "No, signora. That was only a fever.", 48))


@still((35, 35), "in", "")
def he_tries_to_stop_the_sun():
    b = rect(0, 0, 1920, 1080, "#17203a") + stars(60, 600, 4) + ST(path("M0 760 Q500 700 960 760 T1920 740 V1080 H0z", "#26405f", E9)) + ST(circ(1420, 620, 150, "#ffb03a", E9)) + ST(path("M1100 720 H1740 Q1700 830 1600 830 H1240 Q1140 830 1100 720z", "#c98a3f", E9) + "".join(at(1230 + i * 120, 724, .42, figure(0, 0, 1, "#fffaf0", "#fffaf0", "#a5703f", "#14181c")) for i in range(4))) + ST(line("M-60 900 Q200 700 420 880 Q640 1040 820 860 Q940 720 1000 560", "#14181c", 104) + line("M-60 900 Q200 700 420 880 Q640 1040 820 860 Q940 720 1000 560", "#5f7a4a", 86) + line("M-60 900 Q200 700 420 880 Q640 1040 820 860 Q940 720 1000 560", "#8fa56b", 34, 'stroke-dasharray="26 34"') + path("M930 570 Q910 440 1010 420 Q1130 420 1130 500 Q1110 580 1050 590z", "#5f7a4a", E9) + circ(1040, 480, 15, "#ffe08a", K) + line("M1024 462 L1062 470", "#14181c", 9))
    return b + ST(T(110, 90, "too long for room eleven", 50)) + AP(.6, B(110, 230, "If I didn't go, they'd get slack.", 48))


@still((36, 36), "in", "")
def its_a_hotel():
    b = lobby(.1, False, False) + ST(rect(1250, 60, 560, 640, "#a53a4a", E9) + "".join(line(f"M{q} 60 V700", "#7a2733", 15) for q in range(1330, 1800, 90)) + rect(1220, 40, 620, 34, BRS, E9)) + mv("still", who(1500, 1000, 1.25, "#dfe3e6", "#14181c", "part", "#1f2226", ICE, -1, over=path("M-150 -120 L-90 -250 L0 -120 L90 -250 L150 -120", "#7a1f2a", E9))) + rect(300, 850, 1320, 240, WD2, E9) + rect(270, 820, 1380, 46, WD, E9) + ST(line("M760 800 H930", "#8a959a", 17) + ell(960, 800, 40, 20, "#b5bfc4", E9)) + ST(at(480, 820, 1, rect(-110, -100, 220, 100, "#d9574a", E9) + "".join(circ(-60 + i * 60, -110, 32, ("#ffcf5a", "#e58a9a", "#8fd9b5")[i], K) for i in range(3))))
    return b + ST(T(110, 90, "he couldn't pick up a spoon", 50)) + AP(.55, B(110, 230, "You're very kind to us here.", 48)) + AP(.78, T(110, 420, "It's a hotel.", 54))


@still((37, 37), "in", "")
def he_had_followed_it_up_a_mountain():
    b = lobby(.05, True, False, desk=False) + mv("still", strahm(640, 1110, 1.55, side=1)) + ST(at(1160, 620, 1, rect(-60, -40, 520, 100, "#fffaf0", E9) + rect(60, -56, 230, 132, "#e6e0d0", E9) + "".join(line(f"M{-44 + i * 26} -36 v{34 if i % 4 == 0 else 20}", "#26304a", 5) for i in range(19)), -10))
    return b + ST(T(110, 90, "Dr. Emil Strahm, 1979", 50)) + AP(.6, T(860, 960, "one night a year, with a bump in it", 48))


@still((38, 38), "in", "")
def there_was_my_knock():
    b = rect(0, 0, 1920, 1080, "#59705f") + ST(boxgraph(260, 250, 1400, 600)) + ST(text(560, 920, "10 PM", 60, "#fffaf0", BD) + text(1080, 920, "MY KNOCK", 60, "#ffcf5a", BD) + line("M1150 860 V780", "#ffcf5a", 13))
    return b + ST(T(110, 90, "it was the whole world", 52)) + AP(.6, T(1000, 1030, "over nine thousand lives", 54))


@still((39, 39), "in", "dust|")
def three_meters_longer_on_the_outside():
    b = corrk(.06) + ST(line("M1120 960 H1470", "#ffcf5a", 13) + line("M1120 930 V990 M1470 930 V990", "#ffcf5a", 13) + text(1230, 1040, "3 m", 70, "#ffcf5a", BD)) + mv("still", strahm(420, 1110, 1.3, side=1)) + ST(at(760, 1000, 1, rect(-60, -80, 180, 120, "#e6c060", 'rx="24" stroke="#14181c" stroke-width="9"') + line("M120 10 H360", "#fffaf0", 17)))
    return b + ST(T(110, 80, "They've nowhere else to go.", 40)) + AP(.6, B(860, 6, "It's a lot to pay for somebody's rest.", 42))


@still((40, 40), "in", "")
def it_went_every_four_minutes():
    b = corrk(.1, nums=(1, 2, 3, 4)) + "".join(mv("sway:9,.6," + f"{q},120", at(q, 120, 1, path("M-50 90 Q-50 0 0 -6 Q50 0 50 90 L66 110 H-66z", BRS, E9) + circ(0, 118, 15, "#7a5a1f", K))) for q in (215, 575, 935, 1295, 1655)) + ST(line("M0 100 H1920", "#c93a2f", 9))
    return b + ST(T(110, 960, "six assistants, and a clock", 50)) + AP(.6, T(1000, 1030, "They've got a number.", 54))


@still((41, 41), "in", "snow|")
def as_flat_as_a_table():
    b = passk("dawn", .04, 560, True, True, False, False) + ST(boxgraph(110, 220, 700, 330, "flat")) + ST("".join(gsm(i, 180 + (i - 1) * 150, 1020, 1, back=True) for i in range(1, 8)))
    return b + ST(T(110, 90, "five o'clock, and off down the road", 48)) + AP(.6, T(860, 180, "He shook my hand.", 52))


@still((42, 42), "in", "")
def then_they_began_to_drop_it():
    b = rect(0, 0, 1920, 1080, "#c9b58f") + rect(0, 860, 1920, 220, "#8a6a48", E9) + ST(rect(120, 220, 1200, 640, "#e6d9b9", E9) + rect(120, 160, 1200, 90, "#a5503f", E9) + text(520, 226, "PANETTERIA", 64, "#fffaf0", BD) + "".join(rect(690, 260 + j * 60, 64, 56, "#a5573f", E9) for j in range(10))) + ST(vman(1, 400, 1000, 1.5, dress=True) + vman(3, 1040, 1000, 1.5, dress=True)) + "".join(ST(bowlk(1480 + (i % 2) * 230, 560 + (i // 2) * 170, .55, False)) for i in range(6))
    return b + ST(T(110, 90, "a wall, down the middle of the shop", 48)) + AP(.6, T(1130, 1030, "forty bowls of soup a day", 48))


# Chapter 6: Five O'Clock --------------------------------------------------------------------------------------------
@still((43, 43), "in", "")
def seven_hours():
    b = kitch(.06) + mv("still", strahm(560, 1110, 1.45, side=1, eye=True)) + ST(clockw(1000, 560, 1, 10, 0) + clockw(1400, 700, 1, 5, 0) + line("M1160 600 L1240 636", "#33261c", 17))
    return b + ST(T(110, 84, "September, 1981, a black eye", 48)) + AP(.6, B(820, 230, "How long do they need, to do it properly?", 40))


@still((44, 44), "in", "")
def all_i_had_to_do_was_stay_awake():
    b = lobby(.1, True, False) + mv("still", rosalba(960, 1070, 1.35)) + rect(300, 850, 1320, 240, WD2, E9) + rect(270, 820, 1380, 46, WD, E9) + ST(clockw(480, 720, .6, 10, 0) + clockw(690, 730, .5, 10, 0) + ell(1330, 770, 46, 54, "#fffaf0", E9) + line("M1284 770 H1376", RD, 9))
    return b + ST(T(110, 90, "November 12, 1981", 50)) + AP(.6, T(1000, 130, "awake since the spring of 1973", 48))


@still((45, 45), "in", "")
def would_you_let_me_take_your_hand():
    b = tabletop("#7a5638", 960, 520) + ST(hand(900, 500, 1.6, 84, PINK, "#6b4a6f")) + ST(hand(1010, 590, 1.6, 262, "#c3bcb0", "#5f6b73")) + ST(bowlk(960, 960, .9))
    return b + ST(T(110, 90, "It was very cold.", 54)) + AP(.6, T(1000, 200, "it had stopped hurting", 54))


@still((46, 46), "in", "")
def twenty_past_five():
    b = lobby(.0, True, False, day=True) + ST(clockw(960, 330, 1.25, 5, 20)) + ST(at(860, 818, 1.3, path("M-170 0 Q-190 -90 -60 -100 H140 Q200 -80 200 0z", "#6b4a6f", E9) + ell(20, -100, 84, 66, "#e8bf9c", E9) + path("M-66 -90 Q-70 -180 30 -176 Q120 -170 104 -90 Q60 -140 -66 -90z", "#2b211c", E9) + circ(90, -180, 40, "#2b211c", E9) + line("M-20 -90 q12 8 24 0 M30 -90 q12 8 24 0", "#14181c", 6))) + rect(0, 0, 1920, 1080, "#7fa9e6", 'opacity=".22"')
    return b + ST(T(110, 90, "blue light, off the snow", 50)) + AP(.6, T(1130, 1010, "I dreamed about nothing at all", 48))


@still((47, 47), "in", "snow|")
def that_morning_neither_would():
    b = passk("dawn", .04, 460, False, True, False, False) + ST(path("M0 760 H1920 V830 H0z", "#8a8f94", E9) + "".join(rect(q, 700, 20, 66, "#59636b", K) for q in range(20, 1920, 130)) + path("M560 830 Q960 1200 1360 830", "#4a5a6b", E9) + path("M600 830 Q960 1130 1320 830z", "#23304a", E9)) + ST(busk(500, 760, 1.15) + lorryk(1400, 760, 1.15, True)) + glow(960, 650, 300, 160, 1)
    return b + ST(T(110, 90, "wide enough for one", 52)) + AP(.6, T(1000, 1010, "I'm not moving for him.", 56))


@still((48, 48), "in", "dust|")
def bread_not_delivered():
    b = desk_() + ST(at(300, 180, 1.35, rect(0, 0, 940, 560, "#f7efd9", E9) + text(50, 80, "November 12", 48, "#7a3a2f", BD) + "".join(path(f"M{60 + (i % 2) * 430} {150 + (i // 2) * 66} q30 -26 60 0 t60 0 t60 -4 t{60 + (i * 23) % 60} 2", "none", 'stroke="#26304a" stroke-width="6"') for i in range(9)) + text(60, 510, "bread not delivered", 52, "#26304a", IT)))
    return b + ST(T(110, 90, "a list of names", 54)) + AP(.6, T(1000, 1030, "I went and stood in the car park.", 48))


@still((49, 49), "in", "")
def that_one_was_mine():
    b = lobby(.1, False, False, desk=False, day=True) + "".join(rect(1100 + i * 90, 880 - i * 100, 900, 110, ("#8a5f3a", "#7a5230")[i % 2], E9) for i in range(7)) + mv("still", g7(1, 960, 1110, 1.6, shut=True)) + mv("still", g7(5, 330, 1110, 1.15))
    return b + ST(T(110, 90, "He'd felt it go.", 54)) + AP(.6, B(560, 230, "That one was mine.", 54))


# Chapter 7: The Older List ------------------------------------------------------------------------------------------------
@still((50, 50), "in", "dust|")
def there_were_eight_on_it():
    b = lobby(.06, True, False) + mv("still", aurelio(560, 1070, 1.4, side=1)) + rect(300, 850, 1320, 240, WD2, E9) + rect(270, 820, 1380, 46, WD, E9) + ST(rect(1010, 560, 380, 260, "#c9a57a", E9) + rect(1050, 520, 300, 230, "#7a2f2a", E9) + text(1096, 660, "MCDXC", 50, BRS, BD))
    return b + ST(T(110, 90, "a book, in a bread bag", 50)) + AP(.6, B(700, 200, "There were eight on it.", 54))


@still((51, 51), "in", "dust|")
def a_pope_had_a_tidy_up():
    b = desk_() + ST(at(420, 160, 1, rect(0, 0, 1080, 800, "#efe0bd", E9) + path("M40 40 H1040 V760 H40z", "none", 'stroke="#a5703f" stroke-width="7"') + "".join(text(110 + (i // 4) * 480, 190 + (i % 4) * 150, w, 60, c, BD) for i, (w, c) in enumerate((("gula", INK), ("luxuria", INK), ("avaritia", INK), ("tristitia", "#2f5fa5"), ("ira", INK), ("acedia", INK), ("vana gloria", INK), ("superbia", INK))))) + ell(680, 780, 250, 74, "none", f'stroke="{RD}" stroke-width="11"')) + ST(hand(700, 880, 1, 10, "#e8c0a0", "#1f2226"))
    return b + ST(T(110, 90, "Evagrius, out in the desert", 50)) + AP(.6, T(1130, 1030, "It's sadness.", 60))


@still((52, 52), "in", "dust|")
def sette_otto():
    b = lobby(.1, True, True) + mv("still", rosalba(960, 1110, 1.2)) + ST(text(330, 560, "sette", 70, "#fffaf0", IT))
    return b + AP(.6, T(1130, 640, "Otto.", 110))


@still((53, 53), "in", "")
def i_opened_an_inn():
    b = kitch(.05) + mv("still", otto(620, 1110, 1.5, side=1)) + ST(rect(960, 930, 640, 60, "#c98a4a", E9) + "".join(at(1060 + i * 130, 920, 1, circ(0, -50, 52, "#f4e3d9", E9) + "".join(path(f"M{q} -96 Q{q * 2.2} -50 {q} -6", "none", 'stroke="#c98a9a" stroke-width="6"') for q in (-16, 0, 16)) + line("M0 -100 l-8 -26 M0 -100 l12 -24", "#8a7a4a", 8)) for i in range(3)) + keyk(1510, 800, .75, "8", True, 80))
    return b + ST(T(110, 1020, "since the first burial", 50)) + AP(.6, B(700, 230, "They told me I wasn't needed.", 48))


@still((54, 54), "in", "")
def no_one_has():
    b = passk("night", .0, 620, True, True, True, True) + "".join(ST(vman(i, 120 + i * 160, 1020 - (i % 2) * 30, .95, back=True) + loadk(120 + i * 160, 1020 - (i % 2) * 30 - 190, .32, "#2f4a7a")) for i in range(6))
    return b + ST(T(110, 90, "Who's been taking it off people?", 50)) + AP(.6, B(110, 230, "No one, Rosalba. No one has.", 50))


@still((55, 55), "in", "")
def with_a_spoon():
    b = tabletop("#7a5638", 960, 500) + ST(bowlk(720, 800, 2.1, False)) + ST(at(1270, 480, 1, path("M-190 60 Q-220 0 -160 -20 L240 -110 L250 -70 L-60 30 Q-120 100 -190 60z", "#b5bfc4", E9) + ell(-140, 22, 66, 34, "#2f5fa5", K))) + ST(hand(1560, 380, 1.1, 250, "#c3bcb0", "#5f6b73")) + steam(720, 330, 260, 260, 5)
    return b + ST(T(110, 90, "She'd thought it was time that did it", 48)) + AP(.6, T(1000, 1010, "and then he took the whole lot", 50))


@still((56, 56), "in", "")
def we_neither_of_us_ate():
    b = kitch(.16, False) + ST(rect(260, 860, 1400, 50, WD, E9) + rect(300, 910, 40, 180, WD2, E9) + rect(1580, 910, 40, 180, WD2, E9)) + ST(bowlk(560, 830, .9) + bowlk(1360, 830, .9)) + ST(nives(960, 700, .9)) + "".join(ST(path(f"M{430 + i * 118} 330 V280 H{470 + i * 118}", "none", 'stroke="#14181c" stroke-width="9"') + path(f"M{404 + i * 118} 340 H{470 + i * 118} L{482 + i * 118} 480 H{392 + i * 118}z", ("#5f6f7a", "#7a5a4a", "#4a6b5a")[i % 3], E9)) for i in range(9))
    return b + ST(T(110, 90, "There were nine people.", 52)) + AP(.6, T(860, 1035, "I knew all their coats.", 54))


@still((57, 57), "in", "dust|")
def he_never_does_us_you_know():
    b = lobby(.05, True, False) + mv("still", g7(6, 620, 1070, 1.35)) + rect(300, 850, 1320, 240, WD2, E9) + rect(270, 820, 1380, 46, WD, E9) + ST(hand(1010, 900, .75, 96, "#cfe0cc", "#2f7a55") + hand(1230, 900, .75, 262, PINK, "#6b4a6f")) + ST(keyk(1180, 895, .45, "6", False, 90))
    return b + ST(T(110, 90, "five, to the second", 50)) + AP(.6, B(760, 230, "He never does us, you know.", 50))


# Chapter 8: Not to Be Disturbed -------------------------------------------------------------------------------------------------
@still((58, 58), "in", "dust|")
def if_shed_polish_the_key():
    b = rect(0, 0, 1920, 1080, "#a5835a") + rect(0, 860, 1920, 220, "#6b4a30", E9) + "".join(rect(960 + i * 130, 820 - i * 110, 1100, 116, ("#8a5f3a", "#7a5230")[i % 2], E9) for i in range(7)) + mv("still", otto(660, 1110, 1.5, side=1, shut=True)) + ST(keyk(1120, 560, 1.7, "8", True, 14))
    return b + ST(T(110, 90, "Signor Otto had got old in it", 50)) + AP(.6, T(1000, 1030, "he had never once put it down", 50))


@still((59, 59), "in", "dust|")
def dust_as_thick_as_felt():
    b = corrk(.05, False, True) + ST(at(1295, 780, .62, rect(-160, -40, 320, 120, "#a5a095", E9) + rect(-150, -80, 90, 50, "#fffaf0", E9) + ell(20, -44, 130, 20, "#c9c5ba", K))) + mv("still", otto(620, 1110, 1.35, side=1))
    return b + ST(T(110, 960, "He'd never had a night.", 52)) + AP(.6, T(1000, 1030, "turned the other way", 50))


@still((60, 60), "in", "")
def youd_have_yours_again():
    b = kitch(.2) + mv("still", otto(480, 1110, 1.35, side=1, apron=True)) + mv("still", rosalba(1430, 1110, 1.4, side=-1))
    return b + ST(T(110, 84, "all of it, from the start", 50)) + AP(.55, B(560, 190, "I'd understand if you said no.", 48))


@still((61, 61), "in", "dust|")
def i_shut_the_book_on_my_finger():
    b = archk(.12) + ST(nbook(560, 420, 1, ("Boiler still knocking.",), "November 10, 1983")) + ST(hand(700, 960, 1.05, 20, "#c79a80", "#4a5564")) + ST(clockw(1640, 330, .8, 5, 40))
    return b + ST(T(110, 90, "they'd started putting the chairs up", 48)) + AP(.6, T(860, 1035, "would I hand over a key?", 52))


@still((62, 62), "in", "snow|")
def he_signed_under_the_others():
    b = lobby(.05, False, False) + mv("still", otto(960, 1070, 1.45, apron=False, tie=True)) + rect(300, 850, 1320, 240, WD2, E9) + rect(270, 820, 1380, 46, WD, E9) + ST(rect(1150, 640, 330, 200, "#f7efd9", E9) + text(1200, 800, "T", 150, "#26304a", IT) + path("M1240 800 Q1300 850 1440 800", "none", 'stroke="#26304a" stroke-width="7"')) + ST(gsm(1, 330, 1040, 1.6) + rect(290, 700, 90, 110, "#c9a57a", E9)) + ST(gsm(7, 1720, 1050, 1.3))
    return b + ST(T(110, 90, "He'd put on a tie.", 54)) + AP(.6, T(1130, 210, "carried it like a crown", 50))


@still((63, 63), "in", "")
def i_had_her_for_seven_hours():
    b = lobby(.14, True, True, gone=(1, 2, 3, 4, 5, 6, 7, 8), desk=False) + mv("still", pia(640, 1110, 1.3, side=1, shut=True)) + mv("still", rosalba(1040, 1110, 1.35, side=-1, shut=True)) + "".join(mv(f"fall:300,{2 + i * .5}", path(f"M{q} 720 q14 22 0 34 q-14 -12 0 -34z", "#8fc4e6", K)) for i, q in enumerate((600, 1000, 1080)))
    return b + ST(T(110, 1035, "nobody was shouting", 50)) + AP(.6, T(1130, 1035, "All of her.", 60))


@still((64, 64), "in", "dust|")
def mama_watch():
    b = rect(0, 0, 1920, 1080, "#b5cbd6") + rect(0, 760, 1920, 320, "#8fb586", E9) + "".join(ST(at(420 + i * 230, 930, 1, rect(-90, -20, 180, 120, "none", 'stroke="#fffaf0" stroke-width="11"') + text(-20, 70, str(i + 1), 70, "#fffaf0", BD))) for i in range(5)) + ST(nives_(880, 930, 1.7))
    return b + ST(T(110, 90, "it was in there, with the rest", 50)) + AP(.55, B(1080, 330, "Mama, watch.", 72))


@still((65, 65), "in", "")
def let_him_sleep():
    b = corrk(.1, True, True) + mv("still", rosalba(860, 1110, 1.35)) + mv("still", g7(5, 330, 1110, 1.15)) + ST(hand(1190, 850, .8, 60, PINK, "#6b4a6f")) + "".join(mv(f"rise:120,{3 + i}", text(1330 + i * 70, 560 - i * 60, "z", 70 + i * 16, "#4a6b9a", BD)) for i in range(3))
    return b + ST(T(110, 84, "Somebody will have to.", 48)) + AP(.6, B(1130, 6, "I know. Let him sleep.", 50))


@still((66, 66), "in", "snow|")
def she_signed_it_with_a_t():
    b = passk("dawn", .02, 600, True) + mv("still", rosalba(480, 1110, 1.35, coat=True)) + ST(gsm(7, 860, 1030, 1.05)) + ST(rect(930, 860, 100, 80, WD2, 'rx="10" stroke="#14181c" stroke-width="9"'))
    return b + ST(T(110, 90, "Guest in room eight: not to be disturbed", 46)) + AP(.6, B(700, 230, "It's mostly walking.", 54))


@still((67, 67), "in", "dust|")
def it_dipped():
    b = desk_() + ST(boxgraph(260, 240, 1300, 560, "dip")) + ST(text(1080, 720, "Nov 1983", 54, "#59636b", IT)) + ST(penk_(1500, 900, 1, -24))
    return b + ST(T(110, 90, "They never found her.", 54)) + AP(.6, T(860, 1035, "It wasn't by much.", 56))


@still((68, 68), "in", "")
def i_counted_seven():
    b = corrk(.06, True, False) + "".join(mv(f"ripple:{2 + i * .3}", ell(q, 560, 60, 80, "none", 'stroke="#fff4cf" stroke-width="7" opacity=".6"')) for i, q in enumerate((215, 575, 935, 1655))) + ST(marmot(1295, 1040, .9))
    return b + ST(T(110, 960, "at five on the dot, knocking", 50)) + AP(.6, B(860, 130, "The old gentleman's a long-stay.", 46))


@still((69, 69), "in", "snow|")
def she_leaves_you_the_voice():
    b = rect(0, 0, 1920, 1080, "#3f4a5f") + rect(420, 90, 1080, 640, "#17203a", E9) + stars(40, 500, 9) + path("M424 640 Q760 520 1040 620 T1496 600 V726 H424z", "#8fa3c4", E9) + ST(at(1130, 690, 1.15, vman(1, 0, 0, 1, back=True).replace("#a56b8a", "#59483a"))) + rect(420, 90, 1080, 640, "none", 'stroke="#fffaf0" stroke-width="26"') + line("M960 90 V730 M420 400 H1500", "#fffaf0", 17) + rect(0, 800, 1920, 280, "#59636b", E9) + ST(rect(300, 770, 700, 60, "#a5b5ba", E9) + "".join(ell(440 + i * 130, 760, 90, 24, "#fffaf0", E9) for i in range(4)))
    return b + ST(T(110, 90, "it had been a whole hour", 50)) + AP(.6, T(860, 1000, "She leaves you the voice.", 60))
