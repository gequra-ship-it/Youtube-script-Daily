# Scenes for number zero in the button tin: one picture per paragraph.

HH = ("#c79a80", "#4a5564")
GH = ("#ecc4a4", "#4f7fae")


# ---------------------------------------------------------------- Ear Tags
@still((1, 1), "in", "")
def born_humming_the_same_tune():
    b = workk(.04, False) + ST(straw(860)) + ST(hare(520, 860, .9, True) + pony(1080, 860, 1.1, n="301") + sealk(1580, 880, .9)) + notesk(620, 380, .8, 8, "#33566b")
    return b + ST(T(110, 90, "Every one of them was born humming the same tune.", 50)) + AP(.6, T(860, 200, "what his gran sang over the washing up", 52))


@still((2, 2), "in", "")
def or_forty_four():
    b = cafe() + ST(geth(620, 1040, 1.35, old=True)) + ST(ctable(870)) + ST(cup(1080, 890, 1.1)) + ST(host(1560, 1120, 1.15))
    return b + ST(T(110, 90, "He was forty-three, he said.", 54)) + AP(.6, B(960, 230, "Or forty-four.", 60))


@still((3, 3), "in", "")
def well_dont_run_about():
    b = tips(.02, "dust", 640) + ST(at(1280, 800, 1, rect(-330, -270, 640, 250, "#f4f6f4", E9) + rect(150, -230, 130, 110, "#a9d0dc", E9) + rect(-190, -220, 40, 140, "#c93a2f") + rect(-240, -170, 140, 40, "#c93a2f") + circ(-190, -10, 56, "#33383c", E9) + circ(180, -10, 56, "#33383c", E9))) + ST(kid(520, 990, 1.3, hair="#d9b36a", top="#a5503f")) + ST(who(830, 1130, 1.05, "#e6bfa0", "#59402a", "bun", "#7fa9c4", GOLD, -1)) + dustk(.7)
    return b + ST(T(110, 90, "every time it blew, you got the powder", 52)) + AP(.6, B(960, 180, "Well, don't run about.", 54))


@still((4, 4), "in", "")
def it_blew_it_about():
    b = desk_(960, 460) + ST(at(960, 540, 1, path("M-560 -400 L540 -420 L570 400 L-540 420z", "#fbfaf4", E9)) + at(900, 860, 1, path("M-60 0 L-44 -430 H44 L60 0z M-90 -430 H90 V-520 H-90z M-300 0 H330", "none", 'stroke="#33566b" stroke-width="11" stroke-linejoin="round" stroke-linecap="round"')) + "".join(circ(620 + (i * 97) % 700, 190 + (i * 53) % 140, 9, "#33566b") for i in range(34)) + path("M700 820 q60 -40 110 -20 M1120 820 q-60 -40 -110 -20", "none", 'stroke="#33566b" stroke-width="9" stroke-linecap="round"'))
    return b + ST(T(60, 90, "two hundred feet high, with a brass band", 48)) + AP(.6, T(860, 1012, "It was twice as bad by the Christmas.", 52))


@still((5, 5), "in", "")
def a_filter_on_a_monday():
    b = tips(.03, "dust", 620) + ST(gardens(1300, 800, .95)) + ST(guard(1, 420, 1110, 1.2, GOLD)) + dustk(.6) + ST(at(800, 850, 1, circ(0, 0, 90, "#f4ecd2", E9) + circ(0, 0, 56, "#e6d9b5", K) + "".join(line(f"M0 0 L{math.cos(i) * 54:.0f} {math.sin(i) * 54:.0f}", "#c9b98a", 6) for i in range(6))))
    return b + ST(T(110, 90, "All under one glass roof, with a sky painted on.", 50)) + AP(.6, T(860, 1030, "the stuff you get round chips", 54))


@still((6, 6), "in", "")
def animal_technician_own_boots():
    b = farmk(.02, "day") + ST(gran(1380, 1090, 1.15)) + ST(geth(700, 1100, 1.3)) + ST(at(330, 560, 1, rect(-250, -190, 500, 340, "#fbf6e8", E9) + text(-215, -120, "ANIMAL", 60, INK, BD) + text(-215, -55, "TECHNICIAN", 60, INK, BD) + text(-215, 20, "No experience.", 44, INK) + text(-215, 90, "Own boots.", 44, INK), -4))
    return b + ST(T(110, 90, "a card in the post office, February 1999", 52)) + AP(.6, T(860, 1012, "He only told her that he'd got something.", 48))


@still((7, 7), "in", "")
def every_eleven_minutes():
    b = labk(.02) + ST(ceil_(960, 330, 1.3)) + ST(who(1440, 1090, 1.15, "#e9c4aa", "#8a5a34", "bob", "#a5b5d9", ICE, -1)) + ST(geth(560, 1100, 1.25, coat="#eef0ec")) + ST(rect(860, 930, 1120, 220, "#8a6a4a", E9) + at(1020, 920, 1, path("M-70 -40 H70 Q60 30 0 30 Q-60 30 -70 -40z", "#7fa9c4", E9) + "".join(circ(q, -46, 15, "#fffaf0", K) for q in (-36, 0, 36))))
    return b + ST(T(110, 90, "You can take that off now.", 56)) + AP(.6, T(860, 1030, "a small cloud, every eleven minutes", 52))


@still((8, 8), "in", "")
def mend_what_was_breathing_it():
    b = labk(.03) + ST(finch(620, 1100, 1.35)) + ST(at(1260, 560, 1, rect(-300, -250, 640, 540, "#f7f3e2", E9) + ell(-120, -90, 70, 50, "#4a5a3a", E9) + line("M-120 -140 V-40 M-190 -90 h-34 M-50 -90 h34 M-180 -60 l-30 26 M-60 -60 l30 26", INK, 8) + text(30, -70, "+", 100, INK, BD) + at(210, -60, .34, hare(0, 0, 1)) + path("M20 20 V90 m-26 -26 l26 30 l26 -30", "none", E9) + text(-20, 230, "?", 140, RD, BD)))
    return b + ST(T(110, 90, "They'd stopped trying to mend the air.", 52)) + AP(.6, T(860, 1012, "a bit of this one and a bit of that one", 50))


@still((9, 9), "in", "")
def try_not_to_say_what_it_looks_like():
    b = workk(.02, False) + ST(straw(800)) + ST("".join(hare(380 + i * 560, 760, .55, sneeze=True, flip=i % 2 == 1) for i in range(3))) + ST(hare(960, 990, 1.0, sneeze=True))
    return b + ST(T(110, 90, "Try not to say what it looks like.", 54)) + AP(.6, T(860, 200, "He put the big light on, and all nine sneezed.", 48))


@still((10, 10), "in", "")
def shed_got_hold_of_my_thumb():
    b = workk(.05, False) + ST(straw(900)) + ST(hare(1240, 860, 1.3, True)) + ST(hand(560, 760, 1.1, 62, *GH)) + ST(path("M850 780 Q900 740 950 770 L1100 860", "none", 'stroke="#14181c" stroke-width="66" stroke-linecap="round"') + path("M850 780 Q900 740 950 770 L1100 860", "none", f'stroke="{BISC}" stroke-width="48" stroke-linecap="round"'))
    return b + ST(T(110, 90, "My first was three hundred and eighty-eight.", 50)) + AP(.6, T(860, 200, "She'd got hold of my thumb.", 56))


@still((11, 11), "in", "")
def somebody_had_used_a_razor_blade():
    b = desk_(960, 460) + ST(rect(300, 170, 1320, 780, "#4a6b4a", E9) + rect(340, 200, 1240, 720, "#fbf6e8", E9) + "".join(line(f"M360 {300 + i * 100} H1560", "#b5c4b5", 5) for i in range(6)) + rect(380, 226, 1140, 66, "#e6dcc4", 'stroke="#8a7a5a" stroke-width="5" stroke-dasharray="14 10"') + text(400, 370, "No. 1    3 Nov 1974    beetle", 50, INK) + text(400, 470, "No. 2    3 Nov 1974    beetle", 50, INK) + text(400, 570, "No. 3    9 Nov 1974    hare", 50, INK)) + ST(at(1380, 800, 1, rect(-110, -56, 220, 112, "#c9d3d6", E9) + rect(-50, -14, 100, 28, "#59656b", K), -16))
    return b + ST(T(110, 90, "He'd turned back to the front, for a look.", 50)) + AP(.6, T(860, 1012, "You always do a spare first.", 56))


# ---------------------------------------------------------------- The Tune
@still((12, 12), "in", "")
def that_was_the_job():
    b = workk(.05, False) + ST(straw(880)) + ST(sealk(1320, 860, 1.25)) + ST(geth(520, 1090, 1.25, coat="#eef0ec")) + ST(at(840, 900, 1, path("M-150 -120 L0 -96 L150 -120 V70 L0 96 L-150 70z", "#e9e6da", E9) + line("M0 -96 V96", INK, 7) + "".join(line(f"M{-130 + j * 150} {-70 + i * 32} h{110}", "#8a8a80", 7) for i in range(4) for j in range(2))))
    return b + ST(T(110, 90, "It liked to have the paper read to it.", 52)) + AP(.6, T(860, 200, "It had nine days.", 58))


@still((13, 13), "in", "")
def it_had_a_tune():
    b = workk(.38) + ST(straw(900)) + ST(hare(1240, 880, 1.15, True, shut=True)) + notesk(1290, 440, .9, 5) + ST(geth(420, 1100, 1.2, coat="#eef0ec", rim=ICE))
    return b + ST(T(110, 90, "It wasn't a purr. It had a tune.", 54)) + AP(.6, T(860, 200, "up a step, and it hung on, and down two", 50))


@still((14, 14), "in", "")
def like_people_in_chapel():
    b = workk(.3) + ST("".join(hare(240 + i * 470, 640, .5, shut=True) for i in range(4))) + "".join(notesk(130 + i * 470, 340, .5, 3) for i in range(4)) + ST(desk_(960, 1100) if False else rect(-60, 860, 2040, 320, "#8a6236", E9)) + ST(at(960, 960, 1, ell(-260, 0, 130, 78, "#c9d3d6", E9) + rect(-140, -16, 520, 32, "#c9d3d6", E9) + path("M-300 14 Q-260 40 -220 14", "none", E9)))
    return b + ST(T(110, 90, "like people humming in chapel", 56)) + AP(.6, T(860, 200, "I looked at my own mouth in the spoon.", 52))


@still((15, 15), "in", "")
def theyd_got_it_off_me():
    b = farmk(.02, "day") + ST(gran(560, 1010, 1.25, shut=True)) + ST(sink(760, 900, 1.2, suds=True)) + ST(kid(1420, 1060, 1.3, hair="#d9b36a", top="#a5b5d9")) + notesk(780, 400, .9, 6, "#33566b")
    return b + ST(T(110, 90, "She did it at the sink. It's got no words.", 52)) + AP(.6, T(860, 1030, "I was quite proud, to be honest with you.", 50))


@still((16, 16), "in", "")
def where_is_this_job_of_yours():
    b = farmk(.05) + ST(geth(480, 1060, 1.2, smile=True)) + ST(gran(1420, 1060, 1.25)) + ST(ctable(900)) + ST("".join(at(q, 960, 1, ell(0, 0, 170, 44, "#fffaf0", E9) + path("M-70 -20 Q-20 -60 40 -30 Q60 0 -20 10z", "#8a4a2f", E9) + circ(80, -10, 24, "#f0dca0", K)) for q in (520, 1360))) + ST(line("M1130 900 V1040", INK, 24) + line("M1130 904 V1036", "#c9d3d6", 13))
    return b + ST(T(110, 90, "She put her knife down very straight.", 54)) + AP(.6, B(960, 190, "Where is this job of yours, again?", 50))


@still((17, 17), "in", "")
def it_wasnt_interested():
    b = wall("#a9c4c0", .12) + rect(0, 800, 1920, 280, "#6b8a85", E9) + ST(path("M620 700 H1560 Q1550 990 1400 1000 H780 Q630 990 620 700z", "#fbfaf4", E9) + ell(1090, 706, 470, 44, "#cfe6ee", E9)) + ST(hare(1090, 730, .7, shut=True)) + notesk(1240, 380, .85, 5, "#fff0b5") + ST(olw(330, 1100, 1.2)) + ST(at(1700, 560, 1, rect(-120, -90, 240, 180, "#c9402f", E9) + circ(-40, 10, 54, INK) + circ(-40, 10, 16, "#e6c04a") + text(16, -48, "ELVIS", 28, "#fffaf0", BD)))
    return b + ST(T(110, 90, "one that had never heard a soul", 54)) + AP(.6, T(860, 200, "Gethin had only ever known the one line.", 50))


# ---------------------------------------------------------------- One Small Animal
@still((18, 18), "in", "")
def ten_past_four_in_the_afternoon():
    b = yardk(.02, "dust") + mv("rise:260,3", "".join(path(f"M{1040 + i * 90} {250 + (i % 3) * 34} l60 -14 l10 40 l-60 14z", "#59606a", K) for i in range(8))) + mv("pulse:.4,2", glow(1400, 320, 460, 260, 1)) + ST(path("M1500 780 V600 L1560 560 L1650 590 L1690 780z", INK)) + ST(hare(1330, 850, .5)) + ST(geth(440, 1110, 1.25, coat="#eef0ec")) + ST(at(800, 1000, 1, path("M-160 -80 H120 L70 40 H-100z", "#5f8a5f", E9) + circ(-120, 50, 44, "#33383c", E9) + line("M110 -70 L220 -110", INK, 16)))
    return b + ST(T(110, 90, "When the lights went off, the doors opened.", 50)) + AP(.6, T(860, 200, "They never even stopped their tennis.", 50))


@still((19, 19), "in", "")
def all_this_for_a_rabbit():
    b = labk(.03) + ST(ceil_(1460, 330, .9)) + ST("".join(guard(i, 240 + i * 300, 1000, .85, mask=False) for i in range(6))) + ST(rect(-60, 930, 2040, 240, "#7a8585", E9) + "".join(line(f"M{160 + i * 420} 1070 l250 -50", INK, 30) + line(f"M{160 + i * 420} 1070 l250 -50", "#4a5540", 18) for i in range(5)))
    return b + ST(T(110, 90, "twenty of them, from a firm in Shrewsbury", 50)) + AP(.6, B(110, 390, "All this for a rabbit?", 56))


@still((20, 20), "in", "")
def this_one_could_take_all_of_it():
    b = labk(.03) + ST(chart_(1180, 470, 1.25, ("HEAT", "DUST", "COLD", "ALL"))) + ST(finch(520, 1100, 1.25, side=1))
    return b + ST(T(110, 90, "If you cut it, it closed up.", 56)) + AP(.6, T(860, 1012, "That's what he wanted, for people.", 54))


@still((21, 21), "in", "")
def nothing_that_would_do_you_any_harm():
    b = labk(.05) + ST(hand(760, 420, 3.2, 0, *GH)) + ST(text(620, 886, "nothing in", 42, "#33566b", IT) + text(620, 932, "there that", 42, "#33566b", IT) + text(620, 978, "would do you", 42, "#33566b", IT) + text(620, 1024, "any harm", 42, "#33566b", IT)) + ST(finch(1500, 1110, 1.2))
    return b + ST(T(110, 90, "Alive, please. Or all in one piece.", 54)) + AP(.6, T(860, 200, "Gethin wrote that on the back of his hand.", 50))


@still((22, 22), "in", "")
def like_walking_about_in_tea():
    b = dusth(.04) + ST("".join(at(q, p, .5, badger(0, 0, 1)) for q, p in ((560, 270),))) + ST(guard(0, 420, 1110, 1.15) + guard(1, 1500, 1110, 1.15)) + ST(geth(960, 1110, 1.2, over=rect(-58, -300, 116, 96, "#33383c", E9) + "".join(circ(q, -250, 25, "#8a9299", K) for q in (-34, 34)))) + motes()
    return b + ST(T(110, 90, "bark like roof slates, coming down on your sleeves", 48)) + AP(.6, T(860, 200, "making rabbit noises on the radio", 50))


@still((23, 23), "in", "")
def and_then_they_werent():
    b = dusth(.3) + ST(hand(520, 700, 1.1, 20, *GH)) + ST(at(900, 620, 1.3, rect(-100, -170, 200, 360, "#33383c", E9) + rect(-70, -140, 140, 90, "#a9b58a", E9) + "".join(line(f"M-60 {-10 + i * 30} H60", "#8a9299", 9) for i in range(4)) + line("M70 -170 V-320", INK, 18))) + notesk(1130, 520, 1.1, 5) + motes()
    return b + ST(T(110, 90, "One by one, they came in on it.", 56)) + AP(.6, B(1080, 760, "Derek? Derek!", 62))


@still((24, 24), "in", "")
def there_wasnt_a_tag():
    b = dusth(.08) + ST(big(1160, 900, 1.35, lace=True, sad=True)) + ST("".join(at(250 + i * 330, 1000, 1, path("M-150 50 Q-150 -40 -20 -46 H100 Q160 -30 160 50z", "#3a4650", E9) + circ(-160, 0, 44, ("#e6bfa0", "#d9a57c", "#c98f66")[i % 3], E9) + path("M-184 0 q12 10 24 0", "none", K)) for i in range(5))) + motes()
    return b + ST(T(110, 90, "It was tucking somebody's coat in.", 54)) + AP(.6, T(860, 200, "There wasn't a tag, or a hole for one.", 50))


@still((25, 25), "in", "")
def would_you_mind_describing_it_again():
    b = dusth(.1) + ST(big(1420, 930, 1.35, sad=True, lace=True)) + ST("".join(circ(q, p, 20, "#33211a", E9) for q, p in ((1320, 830), (1510, 790), (1440, 990)))) + ST("".join(dart(q, p, .8, 20) for q, p in ((1260, 930), (1560, 930)))) + ST(guard(1, 420, 1110, 1.2, side=1)) + motes()
    return b + ST(T(110, 90, "They shut up like a mouth.", 58)) + AP(.6, B(110, 210, "Would you mind describing it again? Slowly.", 46))


@still((26, 26), "in", "")
def you_know_when_a_man_wants_something():
    b = cafe(.02) + ST(geth(620, 1040, 1.3, old=True)) + ST(ctable(870)) + ST(cup(960, 890, 1.1)) + ST(at(1420, 960, 1, rect(-240, -30, 480, 70, "#6b4a30", E9) + circ(0, -60, 40, "#c9d3d6", E9) + text(-32, -46, "10", 44, INK, BD)))
    return b + ST(B(960, 190, "I've sold sheep.", 58)) + AP(.6, T(110, 90, "He'd turned his head before I heard it.", 52))


# ---------------------------------------------------------------- What She Was Doing
@still((27, 27), "in", "")
def id_got_it_written_on_my_hand():
    b = dusth(.2, "night") + ST(geth(860, 1110, 1.3, rim=ICE)) + ST(at(1400, 560, 1, line("M0 -330 V-110", "#33383c", 14) + rect(-80, -110, 160, 100, "#a9d0dc", E9) + line("M-50 -100 L-10 -60 L-24 -40 L40 -14", INK, 8) + rect(-64, -14, 128, 110, "#33383c", E9) + "".join(circ(q, 50, 28, "#8a9299", K) for q in (-36, 36)))) + motes()
    return b + ST(T(110, 90, "With no mask you'd have about two hours.", 52)) + AP(.6, T(860, 1012, "He couldn't hear any shooting.", 56))


@still((28, 28), "in", "")
def there_was_this_mist():
    b = dusth(.15, "night") + ST(hare(960, 760, 1.25, quills=True, shut=True)) + notesk(1290, 420, .9, 5) + mv("pulse:.35,4", fog(860, 180, .6, "#dfe6c9")) + ST(pony(330, 960, 1.0, down=True, shut=True, n="406") + pony(1560, 950, 1.0, True, down=True, shut=True) + badger(960, 1000, .8))
    return b + ST(T(110, 90, "as big as a calf by now", 58)) + AP(.6, T(860, 200, "They were all lying down.", 56))


@still((29, 29), "in", "")
def and_it_went_on_standing_up():
    b = dusth(.12, "night") + ST(pony(360, 940, 1.1, n="406", shut=True, down=True)) + ST(at(860, 900, 1, path("M-150 60 Q-170 -190 -40 -330 Q60 -360 90 -240 Q150 -60 130 60z", "#7a6a5f", E9) + circ(20, -290, 13, INK) + path("M-150 -60 L-220 30", "none", 'stroke="#7a6a5f" stroke-width="40" stroke-linecap="round"'))) + ST(big(1480, 900, 1.2, sad=True, notch=False)) + ST(at(1130, 1010, .5, tagk(0, 0, 1, "406", rot=14)))
    return b + ST(T(110, 90, "And it got longer.", 60)) + AP(.6, T(860, 200, "like somebody cracking their knuckles", 50))


@still((30, 30), "in", "")
def id_watched_them_all_shoot_at_derek():
    b = cafe(.08) + ST(at(1330, 600, 1, circ(0, 0, 400, "#a5834f", E9) + clip('<circle cx="0" cy="0" r="394"/>', big(0, 180, 1.35, lace=True, sad=True) + path("M200 -60 Q250 -30 290 -40", "none", 'stroke="#33211a" stroke-width="30"') + circ(246, -44, 30, "#c9d3d6", E9)))) + ST(geth(480, 1100, 1.25, old=True))
    return b + ST(T(110, 90, "Six men in that line, and we'd found five.", 50)) + AP(.6, T(860, 1012, "It had been tucking its mates in.", 54))


@still((31, 31), "in", "")
def hello_you():
    b = dusth(.12, "night") + ST(hare(1160, 760, 1.15, quills=True)) + ST(geth(560, 1130, 1.25, rim=ICE)) + ST(hand(930, 960, .9, 40, *GH)) + motes()
    return b + ST(T(110, 90, "I'd known her since she was an hour old.", 52)) + AP(.6, B(110, 210, "Hello, you.", 66))


@still((32, 32), "in", "")
def somebody_taught_her_that():
    b = dusth(.1, "night") + ST(ear(960, 700, 1.35, True, quill=True)) + ST(path("M2000 700 Q1700 420 1420 300 L1190 220", "none", 'stroke="#14181c" stroke-width="100" stroke-linecap="round"') + path("M2000 700 Q1700 420 1420 300 L1190 220", "none", f'stroke="{BISC}" stroke-width="80" stroke-linecap="round"'))
    return b + ST(T(110, 90, "exactly where the notch was", 56)) + AP(.6, T(860, 1012, "Well, somebody taught her that.", 56))


@still((33, 33), "in", "")
def as_if_he_was_a_kettle():
    b = dusth(.2, "night") + ST(hare(1300, 820, 1.25, quills=True)) + ST(geth(520, 1130, 1.1, rim=ICE, shut=True) + "".join(ell(200 + i * 90, 1010 + (i % 2) * 40, 80, 36, ("#8a7a4a", "#6b5f3a", "#a58a4f")[i % 3], E9) for i in range(8))) + mv("pulse:.5,3", "".join(glow(520 + q, 700 + p, 260, 220, .8, c) for q, p, c in ((0, 0, "warm"), (120, 60, "cool"))))
    return b + ST(T(110, 90, "It went red, then all sorts of colors.", 52)) + AP(.6, T(860, 200, "I'd let my toast go cold.", 56))


# ---------------------------------------------------------------- Own Boots
@still((34, 34), "in", "")
def three_miles_off_up_a_hill():
    b = tips(.05, "night", 640) + ST(at(1500, 520, 1, rect(-110, -100, 220, 130, "#e6dcc4", E9) + path("M-130 -100 L0 -190 L130 -100z", "#59606a", E9) + rect(-70, -60, 50, 50, "#ffd98a", K))) + ST(big(500, 900, 1.25)) + ST(clockw(1080, 560, .9, 4, 40)) + "".join(mv("pulse:.6,2", ell(1080, 560, 170 + i * 60, 130 + i * 44, "none", 'stroke="#fff0b5" stroke-width="8" opacity=".5"')) for i in range(3))
    return b + ST(T(110, 90, "It was the clock on Gran's landing.", 54)) + AP(.6, T(860, 1012, "that was three miles off, up a hill", 52))


@still((35, 35), "in", "")
def it_went_down_like_milk():
    b = dusth(.06) + ST(big(760, 860, 1.45)) + ST(ell(1180, 420, 210, 170, "#dff0f8", 'opacity=".85"') + ell(1180, 420, 150, 116, "#ffffff", 'opacity=".7"')) + ST(bhand(1560, 760, .75, 10)) + motes()
    return b + ST(T(110, 90, "When it came out again, it was clean.", 54)) + AP(.6, T(860, 1012, "There was a good deal more of him.", 54))


@still((36, 36), "in", "")
def look_for_the_second_bit():
    b = dusth(.08) + ST(big(560, 880, 1.3, boot=True)) + ST(pony(1360, 940, .9, shut=False)) + motes()
    return b + ST(T(110, 90, "I'm Gethin Pugh.", 60)) + AP(.6, B(960, 210, "I live at...", 60)) + AP(1.4, T(1180, 420, "Cwm Farm.", 56))


@still((37, 37), "in", "")
def he_went_back_for_the_pugh():
    b = dusth(.1) + ST(big(1300, 900, 1.3, sad=True, boot=True)) + ST("".join(ell(170 + i * 110, 980 + (i % 3) * 30, 84, 34, ("#8a7a4a", "#6b5f3a", "#a58a4f")[i % 3], E9) for i in range(8))) + ST(at(420, 900, 1, text(-130, 0, "Pugh", 110, "#fff0b5", IT), -8))
    return b + ST(T(110, 90, "It went in order, like clearing a house.", 52)) + AP(.6, T(860, 200, "He'd dropped the Pugh somewhere.", 54))


@still((38, 38), "in", "")
def all_id_got_left():
    b = yardk(.03, "dawn") + ST(big(1000, 980, 1.5, boot=True, arm="up")) + ST("".join(line(f"M{q} 640 V1100", "#59656b", 20) for q in (120, 280, 440, 1560, 1720, 1880)) + line("M60 700 H500 M1500 700 H1980", "#59656b", 20))
    return b + ST(T(110, 90, "All I'd got left was that I had to go to work.", 50)) + AP(.6, T(860, 200, "He'd kept on telling them his name.", 52))


@still((39, 39), "in", "")
def look_at_the_boots_you_fools():
    b = labk(.12) + ST(monitor(560, 130, 800, 520, rect(0, 0, 1920, 1300, "#a5b58f") + at(960, 1060, 2.2, big(0, 0, 1, boot=True, sad=True)), 1)) + ST(olw(420, 1110, 1.2, tears=True)) + ST(finch(1500, 1110, 1.2, smile=True))
    return b + ST(B(110, 690 - 480, "He's got his boots!", 48)) + AP(.6, B(1200, 60, "Oh, well done.", 54)) if False else b + ST(T(110, 90, "It's got his boots.", 56)) + AP(.6, B(1420, 230, "Oh, well done.", 54))


# ---------------------------------------------------------------- It Took
@still((40, 40), "in", "")
def four_hundred_and_seventy_six():
    b = labk(.06) + ST(big(1150, 900, 1.45, tag_="476", shut=True)) + ST("".join(dart(q, p, .8, 160 - i * 20) for i, (q, p) in enumerate(((1430, 760), (1480, 900), (1420, 1000))))) + ST(ladder(560, 1100, 640, 1.1)) + ST(finch(520, 980, 1.1, side=1))
    return b + ST(T(110, 90, "They had to use forty of those darts.", 54)) + AP(.6, T(860, 200, "He looked at that notch for so long.", 54))


@still((41, 41), "in", "")
def hed_got_them_all_by_heart():
    b = workk(.1, False) + ST(line("M960 120 V1080", "#59656b", 40)) + ST(big(560, 900, 1.3, smooth=True, c="#5f8070")) + ST(big(1400, 900, 1.3, lace=True)) + ST(path("M60 120 H260 Q230 500 270 860 H40z", "#4a8a5f", E9) + "".join(line(f"M{100 + i * 50} 130 V850", "#33694a", 8) for i in range(3)))
    return b + ST(T(110, 90, "back to back, with the wall between", 54)) + AP(.6, T(860, 200, "by the green curtain, he'd go a bit green", 50))


@still((42, 42), "in", "")
def there_was_a_p():
    b = labk(.18) + ST(clip('<rect x="1080" y="300" width="720" height="700"/>', big(1440, 980, 1.25, smooth=True, sad=True))) + ST(pane(1080, 300, 720, 700)) + ST(olw(300, 1110, 1.05, side=1)) + ST(at(760, 720, 1, rect(-270, -300, 540, 620, "#fbf6e8", E9) + "".join(text(-230, -210 + i * 86, t_, 56, INK) + text(170, -210 + i * 86, "P", 62, RD, BD) for i, t_ in enumerate(("L  F  C", "L  M  C", "E  L  T", "L  F  H", "S  L  C", "L  F  C")))))
    return b + ST(T(110, 90, "It was only letters.", 56)) + AP(.6, T(860, 200, "At the end of every one there was a P.", 52))


@still((43, 43), "in", "")
def it_was_me():
    b = desk_(960, 460) + ST(sheetk(240, 200, ["PUGH, Gethin", "Blood group: O", "Next sample: Monday"], 1.1, -2, 860, "MEDICAL CARD", 58)) + ST(at(1430, 440, 1, circ(0, 0, 190, "#e6503c", E9) + text(-52, -14, "P", 150, "#fffaf0", BD) + text(-118, 76, "TOP UP", 66, "#fffaf0", BD), 8)) + ST(at(1330, 880, .8, tagk(0, 0, 1, "1974")))
    return b + ST(T(110, 90, "It was me. I was in all of them.", 56)) + AP(.6, T(860, 1030, "That P went back before I was born.", 52))


@still((44, 44), "in", "")
def the_box_that_was_in_the_mouse():
    mouse = path("M190 50 Q330 40 340 -110", "none", 'stroke="#14181c" stroke-width="24" stroke-linecap="round"') + path("M190 50 Q330 40 340 -110", "none", 'stroke="#c99a94" stroke-width="12" stroke-linecap="round"') + path("M-250 70 Q-210 -40 -70 -110 Q110 -190 220 -30 Q250 50 200 96 H-200z", "#8a9096", E9) + circ(-70, -120, 58, "#8a9096", E9) + circ(-70, -120, 34, "#e0a9a4") + circ(-150, -14, 13, INK) + circ(-250, 70, 16, "#c9706b", K) + "".join(line(f"M-220 {56 + i * 14} l-70 {-20 + i * 24}", INK, 5) for i in range(3))
    b = labk(.05) + ST(ctable(840)) + ST(at(430, 740, 1, rect(-170, -160, 340, 270, "#cfe6f0", 'fill-opacity=".5" stroke="#14181c" stroke-width="10"') + ell(0, 80, 100, 26, "#fffaf0", E9) + ell(0, 66, 70, 14, "#c9d9a5"))) + ST(at(1400, 746, 1, mouse + path("M-10 -80 L160 -100 L176 44 L10 60z", "#cfe6f0", 'fill-opacity=".45" stroke="#14181c" stroke-width="8"'))) + mv("drift:60,0", "".join(circ(690 + i * 70, 640 + (i % 3) * 34, 14, "#dfe6c9", 'opacity=".8"') for i in range(8)))
    return b + ST(T(110, 90, "across the room, with nothing in between", 52)) + AP(.6, T(860, 200, "It was only making more of itself.", 54))


@still((45, 45), "in", "")
def him_first():
    b = labk(.22) + ST(desk_h(0) if False else rect(-60, 860, 2040, 320, "#8a6236", E9)) + ST(finch(560, 1090, 1.3, side=1, over=at(150, -300, 1, receiver(0, 0, .7, 80)))) + ST(at(1300, 880, 1, rect(-280, -190, 560, 330, "#e6efe2", E9) + path("M-150 -20 Q-20 -130 110 -20 Q-20 90 -150 -20z M110 -20 L190 -80 V40z", "none", 'stroke="#33566b" stroke-width="11" stroke-linejoin="round"') + circ(-90, -34, 9, "#33566b"), -4))
    return b + ST(T(110, 90, "It would all have to be destroyed.", 54)) + AP(.6, B(960, 210, "Oh yes. Him first.", 60))


@still((46, 46), "in", "")
def about_once_in_a_minute():
    b = cold(.12, True) + ST(big(700, 910, 1.35, smooth=True, shut=True, ice=True)) + mv("pulse:.5,5", at(1360, 870, 1, path("M0 110 Q-150 0 -100 -90 Q-40 -140 0 -50 Q40 -140 100 -90 Q150 0 0 110z", "#a5404a", E9)))
    return b + ST(T(110, 90, "His heart went about once in a minute.", 52)) + AP(.6, B(1080, 600, "He couldn't not know.", 52))


# ---------------------------------------------------------------- The Button Tin
@still((47, 47), "in", "")
def youve_not_been_eating():
    b = cold(.08) + ST(big(560, 990, 1.3, smooth=True, ice=True)) + ST(rect(1040, 220, 700, 700, "#ffe9b5", E9)) + ST(clip('<rect x="1040" y="220" width="700" height="700"/>', gran(1390, 1010, 1.25, hat=True))) + ST(pane(1040, 220, 700, 700))
    return b + ST(T(110, 90, "She'd got her good hat on.", 56)) + AP(.6, B(110, 190, "Well, you've not been eating.", 54))


@still((48, 48), "in", "")
def i_came_in_on_the_low_part():
    b = cold(.04) + ST(rect(500, 160, 920, 780, "#ffe9b5", E9)) + ST(pane(500, 160, 920, 780)) + ST(clip('<rect x="500" y="160" width="920" height="780"/>', bhand(960, 740, 1.35, 0, "#6b7680"))) + ST(hand(960, 690, .72, 0, "#e6bfa0", "#8a5f7a")) + notesk(1230, 330, .6, 5, "#33566b")
    return b + ST(T(110, 90, "about the size of a tea tray", 54)) + AP(.6, T(860, 1030, "I always used to do the low part.", 54))


@still((49, 49), "in", "")
def and_on_the_front_it_had_nought():
    b = desk_(960, 460) + ST(tinb(420, 520, 1.1, True)) + ST("".join(button(q, p, .9, c) for q, p, c in ((260, 800, "#33566b"), (420, 880, "#c9402f"), (600, 780, "#4a6b4a"), (720, 920, "#d9a53a"), (180, 940, "#8a5f7a")))) + ST(tagk(1260, 560, 1.9, "0", nick=True))
    return b + ST(T(110, 90, "She tipped the tin out on the floor.", 54)) + AP(.6, B(760, 880, "That's what you had in when I found you.", 46))


@still((50, 50), "in", "")
def something_in_there_was_humming():
    b = wall("#59656b", .28) + rect(0, 820, 1920, 260, "#33383c", E9) + ST(rect(980, 780, 560, 60, "#6b4a30", E9)) + ST(tankk(1260, 680, 1.15)) + notesk(1000, 270, .7, 5) + ST(who(500, 1100, 1.2, "#e6bfa0", "#6b5a4f", "bun", "#7fa9c4", GOLD, 1, over=path("M-60 -206 L-20 60 M60 -206 L20 60", "none", E9))) + ST(line("M760 460 L690 1080", "#8a6038", 22) + path("M640 1060 h110 l20 90 h-150z", "#dfe0d8", E9))
    return b + ST(T(110, 90, "the second of November, 1974", 56)) + AP(.6, T(860, 1030, "a back room with no window", 54))


@still((51, 51), "in", "")
def she_learned_it_off_me():
    b = wall("#4a5560", .4) + ST(tankk(560, 820, 1.7)) + notesk(700, 330, 1.0, 5) + ST(gran(1480, 1110, 1.2, rim=GOLD, shut=True))
    return b + ST(T(110, 90, "It wasn't hers. It was me that was doing it.", 50)) + AP(.6, T(860, 1012, "to keep my spirits up", 58))


@still((52, 52), "in", "")
def out_past_the_gate_at_six():
    b = desk_(960, 460) + ST(sheetk(140, 210, ["Number 0", "Pattern: human only", "DISCARD"], .95, -3, 860, "", 60)) + ST(path("M700 440 l40 50 l90 -110", "none", f'stroke="{RD}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"')) + ST(sboxk(1320, 660, 1.3))
    return b + ST(T(110, 90, "She put me in the cardigan.", 56)) + AP(.6, T(860, 1012, "I sneezed when we got to the lamp.", 54))


@still((53, 53), "in", "")
def there_wasnt_ever_a_car():
    b = chapel(.06) + ST(gran(560, 1090, 1.25)) + ST("".join(at(1040 + i * 260, 880, 1, path("M-90 -40 H90 L80 30 H-80z", ("#f0c9a0", "#e6a5b0", "#d9b56a")[i], E9) + ell(0, -40, 90, 26, "#fffaf0", E9) + circ(0, -66, 16, "#c9402f", K)) for i in range(3))) + ST(at(1300, 500, 1, rect(-240, -140, 480, 260, "#fbf6e8", E9) + text(-200, -50, "1 MAY", 78, "#8a9299", BD) + line("M-210 -76 H60", RD, 12) + text(-200, 70, "2 NOV", 86, INK, BD)))
    return b + ST(T(110, 90, "Everybody came round with cakes.", 54)) + AP(.6, B(110, 210, "So I'm forty-four already.", 54))


@still((54, 54), "in", "")
def i_got_it_off_a_jar_of_honey():
    b = cold(.04) + ST(big(560, 990, 1.3, smooth=True, sad=True)) + ST(rect(1000, 200, 760, 740, "#ffe9b5", E9)) + ST(clip('<rect x="1000" y="200" width="760" height="740"/>', gran(1230, 1030, 1.15, hat=True, smile=True) + jar(1540, 860, 1.5, "#e6a53a", "GETHIN", False))) + ST(pane(1000, 200, 760, 740))
    return b + ST(T(110, 90, "You've left your bike in the lane.", 54)) + AP(.6, B(110, 210, "You're Gethin Pugh.", 60))


# ---------------------------------------------------------------- An Hour and a Half
@still((55, 55), "in", "")
def nine_miles_an_hour():
    b = tips(.08, "night", 700) + ST(tractor(560, 900, 1.15, 6)) + ST("".join(pony(1010 + i * 330, 770, .55, n="") for i in range(3)) + hare(1180, 770, .4) + hare(1560, 770, .4)) + ST(big(1740, 960, .8, lace=True)) + ST(clip('<rect x="656" y="550" width="118" height="122"/>', gran(715, 720, .3, hat=True)))
    return b + ST(T(110, 90, "There were eighty-eight in the pens.", 54)) + AP(.6, T(860, 200, "off up the hill at nine miles an hour", 52))


@still((56, 56), "in", "")
def they_ran_backward():
    b = rect(0, 0, 1920, 1080, "#8a7a5a") + ST(fan_(440, 560, 1.3)) + ST(rect(760, 460, 560, 220, "#8a9299", E9) + rect(730, 430, 60, 280, "#6b757c", E9)) + ST(gardens(1500, 860, .62)) + mv("pass:700,0,3", "".join(ell(680 + i * 90, 570 + (i % 3) * 30 - 30, 74, 36, "#c9a56a", 'opacity=".55"') for i in range(5)))
    return b + ST(T(110, 90, "One hour and thirty-two minutes.", 56)) + AP(.6, T(860, 200, "It went down the big pipe, into the Gardens.", 48))


@still((57, 57), "in", "")
def like_the_inside_of_a_hat():
    b = lawn(.02) + ST(line("M700 760 V880 M1660 760 V880", "#59402a", 16) + rect(700, 770, 960, 70, "#ffffff", 'fill-opacity=".6" stroke="#14181c" stroke-width="7"')) + ST(folk(3, 420, 1110, 1.15) + folk(0, 1240, 1110, 1.1, smile=True)) + mv("drift:-80,0", "".join(ell(100 + i * 250, 420 + (i % 3) * 90, 230, 60, "#c9b06a", 'opacity=".45" filter="url(#b16)"') for i in range(8))) + ST(circ(960, 560, 22, "#d9e64a", E9))
    return b + ST(T(110, 90, "Not one of them had owned a mask for years.", 50)) + AP(.6, T(860, 200, "They thought that they knew that tune.", 52))


@still((58, 58), "in", "")
def reading_his_own_letterbox():
    b = lawn(.12, "dusk") + ST(rect(980, 260, 640, 760, "#e6c9b5", E9) + rect(1090, 340, 420, 680, "#33566b", E9) + rect(1180, 640, 240, 60, BRASS, E9) + text(1196, 686, "THE LLOYDS", 36, INK, BD) + circ(1450, 700, 20, BRASS, K)) + ST(folk(1, 700, 1110, 1.25, eyes=True, side=1) + folk(4, 250, 1110, 1.0, eyes=True)) + notesk(140, 430, .8, 6, "#fff0b5")
    return b + ST(T(110, 90, "Their eyes went yellow, like a goat's.", 54)) + AP(.6, T(860, 200, "He could hear the names dropping off.", 52))


@still((59, 59), "in", "")
def whats_my_name():
    b = cold(.1) + ST(rect(560, 180, 800, 760, "#c9b98a", E9)) + ST(clip('<rect x="560" y="180" width="800" height="760"/>', finch(960, 1060, 1.5, eyes=True, side=1))) + ST(pane(560, 180, 800, 760))
    return b + ST(T(110, 90, "His hand went on, and it came off.", 54)) + AP(.6, B(1120, 200, "What's my name?", 60))


@still((60, 60), "in", "")
def its_on_your_pen():
    b = desk_(960, 460) + ST(hand(420, 760, 1.05, 60, "#e9c9b4", "#eef0ec")) + ST(at(920, 520, 1.1, rect(-260, -34, 520, 68, "#c93a2f", E9) + path("M260 -34 L340 0 L260 34z", "#c9d3d6", E9) + rect(-260, -34, 90, 68, "#33383c", E9) + text(-140, 20, "Dr. A. Finch", 50, "#fffaf0", BD), -12)) + ST(at(1480, 740, 1.3, ell(0, 0, 170, 110, "#eef0ec", E9) + ell(0, 0, 130, 80, "#dfe2dc", K) + text(-84, 20, "0311", 66, INK, BD)))
    return b + ST(B(110, 60, "It's Finch, you great lump.", 58)) + AP(.6, T(860, 1012, "I asked him where they kept the blank tags.", 48))


# ---------------------------------------------------------------- Two Hundred and Six
@still((61, 61), "in", "")
def he_didnt_do_ears():
    b = lawn(.03) + ST(geth(1300, 1100, 1.25, side=-1)) + ST(folk(2, 280, 1100, 1.15, name="NESTA") + folk(3, 700, 1110, 1.15, name="IVOR", eyes=True)) + ST(hammer(1660, 860, 1.1, 24)) + ST(at(1000, 1010, .42, tagk(0, 0, 1, "MEGAN" if False else "RHYS")))
    return b + ST(T(110, 90, "He read the post. He went to every house.", 52)) + AP(.6, T(860, 200, "He pinned it on their fronts.", 56))


@still((62, 62), "in", "")
def with_the_sandwiches():
    b = lawn(.05) + ST(finch(1420, 1100, 1.25, name=None) if False else finch(1420, 1100, 1.25, over=rect(-130, -100, 140, 60, BRASS, K) + text(-120, -60, "FINCH", 34, INK, BD))) + ST(geth(480, 1100, 1.25)) + ST(circ(960, 700, 66, "none", 'stroke="#14181c" stroke-width="30"') + circ(960, 700, 66, "none", 'stroke="#c9d3d6" stroke-width="16"') + tagk(960, 880, .75, "0", True, 90 if False else 0))
    return b + ST(T(110, 90, "You don't name it if you're going to eat it.", 50)) + AP(.6, B(110, 200, "She put me out with the sandwiches.", 50))


@still((63, 63), "in", "")
def how_does_it_end():
    b = farmk(.05) + ST(finch(560, 1070, 1.2, side=1, over=rect(-130, -100, 140, 60, BRASS, K) + text(-120, -60, "FINCH", 34, INK, BD))) + ST(gran(1420, 1070, 1.2)) + ST(ctable(920)) + ST(hare(980, 960, .42, True)) + ST(at(980, 420, 1, rect(-190, -90, 380, 190, "#fbf6e8", E9) + "".join(line(f"M-160 {-50 + i * 26} H160", INK, 4) for i in range(5)) + "".join(ell(-120 + i * 60, -10 + (i % 3) * 20, 15, 11, INK) for i in range(5)), -5))
    return b + ST(T(110, 90, "He'd made up a tune, on the bus.", 56)) + AP(.6, B(1080, 170, "How does it end?", 60))


@still((64, 64), "in", "")
def it_wanted_that():
    b = farmk(.12) + ST(rect(700, 560, 520, 420, "#59453a", E9) + path("M770 980 V760 Q960 640 1150 760 V980z", "#1f1512", E9)) + mv("flicker:.2", glow(960, 860, 620, 420, 1) + path("M870 970 Q840 860 910 800 Q930 860 970 780 Q1070 860 1040 970z", "#ff9a3a", K)) + ST(finch(430, 1110, 1.15, side=1, shut=True)) + ST(gran(1500, 1110, 1.2, smile=True, side=-1)) + notesk(560, 450, .8, 8)
    return b + ST(T(110, 90, "He'd never told anybody the last line.", 54)) + AP(.6, B(1080, 200, "Oh, that's better.", 58))


@still((65, 65), "in", "")
def right_to_the_end():
    b = lawn(0) + ST(at(1700, 1010, .62, who(0, 0, 1, "#d9a57c", "#33261d", "short", "#8a4a3a", GOLD, -1, over=path("M-150 -160 Q0 -60 150 -160 L190 200 H-190z", "#8a5a3f", E9)))) + ST(finch(300, 1110, 1.05, side=1, over=ell(0, -254, 22, 24, "#5a1a1a", E9)) + gran(1360, 1110, 1.05, over=ell(0, -254, 22, 24, "#5a1a1a", E9))) + ST(geth(640, 1110, 1.2, over=ell(0, -254, 24, 28, "#5a1a1a", E9)) + olw(1010, 1110, 1.1, over=ell(0, -254, 22, 24, "#5a1a1a", E9))) + notesk(560, 380, 1.0, 8, "#33566b")
    return b + ST(T(110, 90, "He'd got a voice like a gate.", 56)) + AP(.6, T(860, 200, "Asking who'd got his trousers.", 54))


# ---------------------------------------------------------------- Forty-One
@still((66, 66), "in", "")
def look_at_the_prints():
    b = tips(.0, "clear", 640) + ST(hare(1380, 800, .8, flip=True)) + ST("".join(at(300 + i * 150, 1000 - i * 26, .9, ell(0, 0, 26, 44, "#4a5a3a", 'opacity=".8"') + ell(-4, 30, 18, 20, "#4a5a3a", 'opacity=".8"') + "".join(circ(-22 + j * 12, -52 - (2 - abs(j - 1)) * 4, 8 - j, "#4a5a3a", 'opacity=".8"') for j in range(5)), 30 + (i % 2) * 14) for i in range(6)))
    return b + ST(T(110, 90, "It was in the paper as a boiler.", 56)) + AP(.6, T(860, 200, "You'll think that it was a hare.", 56))


@still((67, 67), "in", "")
def it_comes_back_on_you():
    b = chapel(.02) + ST("".join(folk(i, 160 + (i % 7) * 266, 860 + (i // 7) * 150, .62) for i in range(14)) + rect(-60, 1020, 2040, 160, "#7a4f35", E9)) + ST(at(300, 620, 1, rect(-190, -150, 380, 300, "#33261d", E9) + rect(-190, 40, 380, 40, "#fffaf0", E9)) if False else "") + ST(finch(1640, 1130, 1.0, old=True, over=rect(-130, -100, 140, 60, BRASS, K) + text(-120, -60, "FINCH", 34, INK, BD)))
    return b + ST(T(110, 90, "There were forty-one of them in the choir.", 52)) + AP(.6, T(860, 200, "They sang it through to the end.", 54))


@still((68, 68), "in", "")
def i_missed_the_end():
    b = chapel(.05) + ST("".join(folk(i, 160 + (i % 7) * 266, 720 + (i // 7) * 140, .55, choir=True) for i in range(14)) + rect(-60, 870, 2040, 300, "#7a4f35", E9)) + notesk(380, 330, 1.0, 7, "#33566b") + ST(host(960, 1160, 1.15))
    return b + ST(T(110, 90, "I noticed that my foot had got there first.", 50)) + AP(.6, T(860, 1030, "I sat on my hands.", 58))


@still((69, 69), "in", "")
def and_whats_your_name():
    b = tips(.0, "clear", 640) + ST(rect(1180, 180, 800, 900, "#e6dcc4", E9) + rect(1420, 420, 330, 660, "#8a4a35", E9)) + ST(geth(760, 1110, 1.35, old=True)) + ST(at(1180, 960, 1, rect(-150, -190, 300, 380, "#8a5f3a", E9) + rect(-126, -160, 252, 330, "#fffaf0", K) + "".join(line(f"M-100 {-110 + i * 50} H{90 - (i * 37) % 80}", "#59708a", 8) for i in range(5)), 6))
    return b + ST(T(110, 90, "I'd been a good way east of there.", 54)) + AP(.6, B(960, 200, "And what's your name?", 60))


@still((70, 70), "in", "")
def could_we_just_do_the_last_line_again():
    b = chapel(.03) + ST("".join(folk(i, 130 + (i % 8) * 240, 800, .55) for i in range(8)) + rect(-60, 900, 2040, 260, "#7a4f35", E9)) + ST(geth(620, 1120, 1.3, old=True)) + ST(host(1420, 1140, 1.3)) + ST(hand(1060, 960, .85, 76, "#ecc4a4", "#5f7f6a"))
    return b + ST(B(110, 60, "Could we just do the last line again, please?", 50)) + AP(.6, T(860, 260, "It's a perfectly ordinary thing to be asked.", 48))
