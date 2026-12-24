# Scenes for only the one side: one picture per paragraph.

HH = ("#c79a80", "#4a5564")
DH = ("#e8c4a6", "#c9943f")
KH = ("#7a4f36", "#f0ead8")


def desk2(d=.04):
    return desk_(960, 420) + dim(d)


def order(x, y, rows, s=1, rot=0, head="", w=760, size=50):
    """A page out of the order book."""
    return book(x, y, rows, s, rot, head, w, size)


def ten(y=900, s=1.0, x0=190, dx=170, flat=True):
    return "".join(gman(i, x0 + i * dx, y + i % 2 * 14, s, flat) for i in range(10))


# ---------------------------------------------------------------- Eleven Pounds
@still((1, 1), "in", "")
def there_was_only_some_grass():
    b = plain(.02) + ST(rex(980, 960, .88)) + ST(grass_(990, 90))
    return b + ST(T(110, 90, "alive, forty feet long, and no left back foot", 56)) + AP(.6, T(1100, 235, "There was only some grass.", 50))


@still((2, 2), "in", "")
def a_lamp_with_a_book_under_it():
    b = photor(.05, False) + ST(lamps(460, 980, 1.15, 7, False)) + ST(order(560, 560, ["6 doz. pier, glossy", "1 cabbage, large", "smells of vinegar"], .8, -5, "ORDERS", 700, 50)) + ST(hand(620, 880, .8, 40, *HH))
    return b + ST(T(110, 90, "I took the book out, and the lamp leaned over.", 56)) + AP(.6, T(860, 1018, "the second basement, for a new pass", 50))


@still((3, 3), "in", "")
def dot_did_those():
    b = shopq(.05) + ST(dot(1420, 1110, 1.25)) + ST(postc(620, 600, 1.05, -4))
    return b + ST(T(110, 90, "Quaife's Novelty Views, Marlsea, 1933", 56)) + AP(.6, T(130, 1012, "a man with a cabbage, all to itself", 52))


@still((4, 4), "in", "")
def nobody_can_stick_down_a_foot():
    b = desk2() + ST(order(170, 210, ["Same light on both.", "Rub down the edge.", "Hide the feet!"], 1.0, -3, "RULES, FOR THE BOY", 820, 58)) + ST(tuft(1020, 660, 1.0) + path("M930 540 Q800 620 720 560", "none", 'stroke="#c93a2f" stroke-width="11" stroke-linecap="round"')) + ST(scis(1460, 520, 1.4, 24))
    return b + ST(T(110, 90, "You cut round it, and you stick it on another one.", 54)) + AP(.6, T(900, 1012, "It's feet that'll give you away.", 56))


@still((5, 5), "in", "")
def he_looks_exactly_like_himself():
    b = shopq(.03) + ST(capt(1120, 1010, .92, block("box"), edge=False)) + ST(dot(330, 1110, 1.15, side=1))
    return b + ST(T(110, 90, "Captain Stroud, the best shot in England", 56)) + AP(.6, T(1260, 1012, "I kept the cabbage.", 50))


@still((6, 6), "in", "")
def more_of_a_forecast():
    b = shopq(.06) + ST(capt(560, 1040, .94, block("box"), edge=False)) + ST(rect(980, 760, 960, 60, "#8a6540", E9) + rect(980, 816, 960, 300, "#6b4b30", E9)) + ST("".join(rect(1160 + i * 34, 640 + i * 16, 330, 130, "#f4f1e2", E9) for i in range(3)) + text(1270, 742, "FIVE", 60, INK, BD) + circ(1650, 730, 32, "#e0b23a", E9))
    return b + ST(T(110, 90, "a lizard as high as a house, eating a rhinoceros", 54)) + AP(.6, B(980, 300, "It'd be more of a forecast.", 54))


@still((7, 7), "in", "")
def his_name_was_gerald():
    b = rect(0, 0, 1920, 1080, "#7a9a7f") + "".join(rect(q, 60, 260, 480, "#c9e0d9", E9) for q in range(-60, 1920, 290)) + rect(-20, 740, 1960, 360, "#8a6540", E9) + dim(.03) + ST(gerald(900, 700, 1.4, foot=False)) + ST(radiator(1110, 744, .62)) + ST(dot(1650, 1120, 1.0)) + ST(hand(360, 520, .7, 84, *DH)) + ST(ell(370, 470, 32, 42, "#fffaf0", E9))
    return b + ST(T(110, 90, "Gerald, a monitor, four feet long", 58)) + AP(.6, T(130, 1012, "His left back foot was behind the radiator.", 52))


@still((8, 8), "in", "")
def lizard_on_a_table():
    b = desk2(.05) + ST(fphoto(960, 560, 1080, 640, rect(-540, -320, 1080, 640, "#d9d6c6") + rect(-540, 150, 1080, 200, "#8a8778") + at(60, 130, .92, gerald(0, 0, 1, foot=False)) + rhin(-290, -60, .7, 20), -2)) + ST(hand(1500, 720, 1.0, -74, *HH, True))
    return b + ST(T(110, 90, "a lizard, with some paper in his mouth", 56)) + AP(.6, T(130, 1018, "I didn't like having my thumb so near.", 52))


@still((9, 9), "in", "")
def three_things_wrong_with_it():
    b = desk2() + ST(thefake(620, 600, 1.0, -2)) + ST(order(1230, 330, ["Shadow, wrong way", "No foot", "White hair, neck"], .84, 3, "WRONG WITH HIM", 740, 52))
    return b + ST(T(110, 90, "I ought to do him again. But it's only the Courant.", 54)) + AP(.5, ST(circ(712, 852, 82, "none", f'stroke="{RD}" stroke-width="10"') + circ(705, 366, 66, "none", f'stroke="{RD}" stroke-width="10"')))


@still((10, 10), "in", "")
def tears_in_his_eyes():
    b = shopq(.1) + ST(capt(1360, 1040, .95, block("box"), edge=False)) + ST(rect(-20, 880, 1100, 240, "#17161c", E9) + thefake(540, 700, .72, -3)) + mv("drift:0,16", ST(path("M1318 322 q-12 26 0 36 q14 -8 0 -36z M1362 322 q-12 26 0 36 q14 -8 0 -36z", "#a5d9f0", K)))
    return b + ST(T(110, 90, "Miss Pell, you've got him to the life.", 58)) + AP(.6, T(110, 1012, "There were tears in his eyes.", 54))


@still((11, 11), "in", "")
def right_across_the_front_page():
    b = desk2(.05) + ST(newsp(500, 170, .94, -2, "THE DAILY COURANT", "MONSTER OF THE KASAI", at(80, 220, .54, rex(0, 0)), 980, 1040)) + ST(sheetk(1480, 560, ["400,000", "copies"], .8, 4, 420, "", 72))
    return b + ST(T(110, 90, "Nobody's ever cried at the cabbage.", 56)) + AP(.6, T(1000, 1018, "They wanted a photographer to go.", 50))


# ---------------------------------------------------------------- Not Our Reeds
@still((12, 12), "in", "")
def with_his_boot_on_a_coil_of_rope():
    b = deckk(.03) + ST(capt(1240, 1000, .9, block("rope"), edge=False)) + ST(dot(440, 1120, 1.15, side=1, hatk=True, wet=True))
    return b + ST(T(110, 90, "three weeks on the sea, and sick for two", 56)) + AP(.6, T(560, 1018, "I never saw him go down to a meal.", 54))


@still((13, 13), "in", "rain")
def not_got_a_mark_on_him():
    b = riverf(.08) + rect(-20, 780, 1960, 320, "#6b4a30", E9) + ST(capt(1560, 1010, .92, block("rock"), edge=False)) + ST(dot(400, 1110, 1.15, side=1, hatk=True, wet=True)) + ST(trunk(800, 1010, 1.1))
    return b + ST(T(110, 90, "Eleven days on foot. The ink's all run down.", 56)) + AP(.6, T(110, 215, "The Captain hasn't got a mark on him.", 54))


@still((14, 14), "in", "")
def kalala_and_son():
    b = landing(.02) + ST(kal(640, 1110, 1.3, side=1, hatk=True)) + ST(camk(1240, 790, .8))
    return b + ST(T(110, 90, "Mr. Joseph Kalala, twenty-six years in the trade", 54)) + AP(.6, T(860, 1012, "Only the one man worth asking for.", 54))


@still((15, 15), "in", "")
def everything_but_the_shadow():
    b = studio(.06, "night") + ST(kal(1300, 1110, 1.3, spec=True)) + ST(thefake(560, 720, .62, 3)) + ST(hand(900, 720, .8, -76, *KH, True))
    return b + ST(T(110, 90, "He'd put on his other glasses.", 58)) + AP(.6, B(560, 300, "Congratulations. On all but the shadow.", 48))


@still((16, 16), "in", "")
def those_are_not_our_reeds():
    b = studio(.05, "night") + ST(kal(1280, 1110, 1.3, spec=True, smile=True)) + ST(dot(540, 1110, 1.25, side=1, over=path("M-56 -300 q20 -14 36 0 M22 -300 q18 -14 36 0", "none", 'stroke="#d9604a" stroke-width="20" stroke-linecap="round" opacity=".6"')))
    return b + ST(T(110, 90, "And if you'll forgive me, those are not our reeds.", 54)) + AP(.6, B(560, 270, "Well, then we'll be quite safe.", 54))


@still((17, 17), "in", "")
def come_back_on_the_tuesday():
    b = photor(.05) + ST(youn(1540, 1110, 1.2)) + ST(host(860, 1110, 1.15)) + ST(order(560, 850, ["not our reeds"], .8, -4, "", 620, 54))
    return b + ST(T(110, 90, "They'd got one of me on file that would do.", 56)) + AP(.6, B(1080, 330, "Just look at the wall.", 54))


@still((18, 18), "in", "")
def we_were_lying_in_a_road():
    b = campn(.05) + ST(hip(1500, 800, .8)) + ST(tentk(560, 900, 1.0) + tentk(1080, 860, .8)) + ST(hip(1560, 1030, 1.15)) + ST(hip(280, 1040, 1.0, True))
    return b + ST(T(110, 90, "Somebody breathing, and it wasn't one of us.", 56)) + AP(.6, T(560, 215, "We were lying in a road.", 58))


@still((19, 19), "in", "")
def he_never_moved():
    b = rect(0, 0, 1920, 1080, "#8a7f62") + path("M-20 -20 H960 L-20 900z M1940 -20 H960 L1940 900z", "#a59a7a", E9) + rect(-20, 960, 1960, 140, "#59503a", E9) + glow(700, 500, 600, 480, .5, "warm") + dim(.05)
    b += ST(capt(560, 1040, 1.05, block("box"), edge=False, hatk=False)) + ST(at(1460, 700, 1.35, hip(0, 0, 1, close=True))) + ST(at(330, 330, .9, path("M-150 0 Q-20 -50 140 10 Q120 30 60 10 Q-40 -20 -110 20z M-84 -6 Q-90 -110 0 -110 Q90 -100 74 8 Q0 -30 -84 -6z", "#cdb98a", E9), -24))
    return b + ST(T(110, 90, "It leaned in, and laid its whiskers on his cheek.", 54)) + AP(.6, T(860, 1018, "He didn't so much as blink.", 58))


# ---------------------------------------------------------------- What Chases an Elephant
@still((20, 20), "in", "")
def they_all_put_their_heads_up():
    b = plain(.02) + ST("".join(buf(900 + i * 190, 800 + i % 3 * 60, .8 + i % 3 * .12) for i in range(6))) + ST(capt(330, 1000, .7, "", edge=False, flip=True)) + ST(grass_(930, 90))
    return b + ST(T(110, 90, "The eighth of May. The sun was high up on the right.", 54)) + AP(.6, B(560, 270, "Not so near, Captain, please.", 52))


@still((21, 21), "in", "")
def dragging_a_piano_across_a_church():
    b = plain(.04, "haze") + ST("".join(buf(1180 + i * 170, 780 + i % 2 * 50, .66, flip=True) for i in range(5))) + ST(kal(560, 1120, 1.25, side=1, hatk=True)) + ST(hand(420, 700, .75, 24, *KH)) + ST(grass_(1000, 70))
    b += "".join(mv(f"pulse:.7,{2 + i * .4}", path(f"M{860 + i * 70} {480 - i * 30} Q{920 + i * 80} 560 {860 + i * 70} {640 + i * 30}", "none", f'stroke="{RD}" stroke-width="12" stroke-linecap="round"')) for i in range(3))
    return b + ST(T(110, 90, "like somebody dragging a piano across a church", 54)) + AP(.6, B(760, 230, "I don't know that one.", 56))


@still((22, 22), "in", "")
def everybody_had_got_up_and_left():
    b = plain(.03, "haze") + ST(at(620, 900, 1.3, ell(0, 0, 330, 80, "#a5853a", E9) + ell(0, -20, 150, 46, "#8a6236", E9) + "".join(ell(-60 + i * 60, -40, 26, 34, "#e6f0ea", K) for i in range(3)))) + ST(ilu(1440, 1110, 1.25)) + ST(grass_(1010, 60))
    return b + ST(T(110, 90, "The grass was all pressed down, and still warm.", 56)) + AP(.6, B(1000, 330, "Let's go home.", 60))


@still((23, 23), "in", "")
def two_elephants_out_of_the_haze():
    b = plain(.02, "haze") + mv("bob:10,1", eleph(1420, 900, .95)) + mv("bob:12,1.2", eleph(720, 990, 1.2, True)) + ST(grass_(1000, 80))
    return b + ST(T(110, 90, "as big as chapels, and running like rabbits", 56)) + AP(.6, T(860, 215, "They weren't charging.", 58))


@still((24, 24), "in", "")
def what_is_it_that_chases_an_elephant():
    b = plain(.04, "haze") + mv("drift:-30,0", ST(eleph(420, 760, .7, True))) + ST(capt(1660, 1060, .92, "", edge=False)) + ST(kal(840, 1110, 1.2, hatk=True)) + ST(line("M1520 730 L1010 1000", INK, 34) + line("M1520 730 L1010 1000", "#59402a", 18)) + ST(hand(1130, 800, .7, 40, *KH)) + ST(grass_(1010, 70))
    return b + ST(T(110, 90, "I have never seen a grown bull run from anything.", 54)) + AP(.6, B(330, 230, "What is it that chases an elephant?", 52))


# ---------------------------------------------------------------- Lit from the Left
@still((25, 25), "in", "")
def the_sun_on_his_other_side():
    b = plain(.01) + mv("bob:12,1.6", rex(940, 960, .92)) + ST(grass_(1010, 80))
    return b + ST(T(110, 90, "Everything on that plain was lit from the right.", 56)) + AP(.6, T(1180, 230, "He wasn't.", 66))


@still((26, 26), "in", "")
def madame_is_that_your_shadow():
    b = plain(.03) + ST(rex(1500, 900, .74)) + ST(kal(860, 1120, 1.15, hatk=True, side=1) + dot(360, 1120, 1.15, side=1, hatk=True)) + ST(grass_(1010, 70))
    return b + ST(T(110, 90, "That's where I was hurrying.", 58)) + AP(.6, B(110, 250, "Madame, is that your shadow?", 52))


@still((27, 27), "in", "")
def a_bit_of_sky_in_it():
    b = plain(.02) + ST(rex(1340, 960, .9, hole=True)) + ST(capt(480, 1010, .78, block("stump"), edge=False, flip=True)) + ST(line("M330 580 L700 500", INK, 26) + line("M330 580 L700 500", "#59402a", 13)) + ST(grass_(1010, 70))
    return b + ST(T(110, 90, "He'd put his boot on a stump first.", 58)) + AP(.6, T(860, 1018, "You could see through it.", 58))


@still((28, 28), "in", "")
def he_is_still_wet():
    b = rect(0, 0, 1920, 1080, "#b5943f") + "".join(line(f"M{(i * 173) % 1920} {120 + (i * 97) % 980} q8 -60 {(-1) ** i * 20} -110", "#8a6f2a", 9) for i in range(60)) + dim(.04) + ST(boxf(980, 700, 1.5)) + ST(hand(1130, 640, 1.0, -62, *KH, True)) + ST(passk(360, 800, .75, -8))
    return b + ST(T(110, 90, "It was vinegar. It's what you rinse the prints in.", 54)) + AP(.6, T(860, 235, "He's still wet.", 66))


@still((29, 29), "in", "")
def it_has_come_by_post():
    b = plain(.05, "haze") + ST(kal(480, 1110, 1.25, side=1)) + ST(capt(1660, 1040, .95, block("stump"), edge=False)) + ST(grass_(1020, 60))
    return b + ST(T(110, 90, "It isn't ours. It has come by post.", 60)) + AP(.6, B(620, 270, "Nobody has got one!", 58))


@still((30, 30), "in", "")
def three_deep_ones_and_a_gap():
    b = rect(0, 0, 1920, 1080, "#a58a5a") + "".join(ell((i * 263) % 1900, 200 + (i * 151) % 860, 60, 14, "#8f7548") for i in range(24)) + dim(.03) + ST("".join(ell(260 + i * 420, 420 + i % 2 * 60, 150, 96, "#7a6238", E9) for i in range(4)))
    b += ST("".join(at(200 + i * 250, 840 - i * 26, .95, path("M-40 50 Q-60 -20 0 -30 Q60 -20 40 50z", "#4a3a20", E9) + "".join(path(f"M{q} -20 L{q * 1.8} -96 L{q + 22} -30z", "#4a3a20", E9) for q in (-34, -4, 26))) for i in (0, 1, 2, 4, 5, 6))) + ST("".join(ell(340 + i * 260, 960 - i * 22, 20, 14, "#8a9094", K) for i in range(6)))
    return b + ST(T(110, 90, "It smelled like a chip shop.", 60)) + AP(.6, ST(T(1080, 1012, "It must have hurt him.", 58)))


@still((31, 31), "in", "")
def and_he_was_eating():
    b = riverf(.12) + ST(at(1060, 960, 1.0, path("M-420 0 Q-460 -170 -200 -230 Q120 -260 330 -140 Q420 -40 380 0z", "#8f8c88", E9) + path("M-420 -20 Q-520 -60 -560 -150 Q-520 -190 -420 -150z", "#716e6b", E9) + path("M-450 -40 Q-560 0 -640 -60 Q-560 -90 -470 -100z", "#f4ecd2", E9))) + ST(rex(1120, 800, .74, stripes=True, shadow=False)) + ST(reedk(1080, 1300, 1940, 330) + reedk(1080, -20, 420, 300))
    return b + ST(T(110, 90, "You could hear the bones.", 60)) + AP(.6, T(560, 1018, "I didn't put any stripes on him.", 56))


@still((32, 32), "in", "")
def none_of_it_was_touching_the_sides():
    b = riverf(.14) + ST(at(1420, 1800, 1.8, rex(0, 0, 1, stripes=True, shadow=False)))
    return b + ST(T(110, 90, "It was paper, it was out of a book.", 58)) + AP(.6, T(860, 1012, "He was starving, wrote Dot.", 60))


@still((33, 33), "in", "")
def there_isnt_one():
    b = desk2(.05) + ST(order(150, 190, [], .001)) + ST(at(960, 600, 1, circ(0, 0, 420, "#cdb25f", E9) + ell(0, 0, 330, 330, "none", 'stroke="#8a6a2a" stroke-width="13" stroke-dasharray="30 22"') + rex(20, 210, .5) + "".join(at(400 * a_, 380 * c_, .5, path("M-60 40 Q-60 -40 0 -44 Q60 -40 60 40z", "#c9943f", E9) + circ(0, -84, 42, "#8a5230", E9)) for a_, c_ in ((-1, 0), (0, 1), (1, 0), (0, -1)))))
    b += ST(T(110, 330, "left", 60) + T(1500, 330, "left", 60) + T(110, 860, "left", 60) + T(1500, 860, "left", 60))
    return b + ST(T(110, 90, "She'd gone the entire way round him.", 58)) + AP(.6, T(560, 1018, "I never did the other one. There isn't one.", 52))


@still((34, 34), "in", "")
def oh_you_poor_old_thing():
    b = riverf(.08) + ST(rex(1520, 1000, .92, stripes=True, shadow=False)) + ST(path("M80 1100 Q160 760 300 740 Q440 760 500 1100z", "#a5653f", E9)) + ST(dot(560, 1110, 1.05, side=1, hatk=True)) + ST(camk(760, 1050, .5, False))
    return b + ST(T(110, 90, "She touched up that eye with a brush with three hairs.", 52)) + AP(.5, B(130, 300, "Oh, you poor old thing.", 54)) + AP(.75, T(560, 1018, "Madame, now we run.", 60))


# ---------------------------------------------------------------- Ten Men
@still((35, 35), "in", "")
def a_lot_of_believing():
    b = campn(.05) + ST(tentk(1560, 900, 1.0, True)) + mv("flicker:.25", glow(960, 860, 420, 300, .9, "warm")) + ST(fire(960, 1010) if "fire" in globals() else path("M900 1000 Q880 880 960 800 Q1040 880 1020 1000z", "#f0903f", E9)) + ST(kal(480, 1110, 1.2, side=1) + dot(1420, 1110, 1.15))
    return b + ST(T(110, 90, "400,000 people, on the same morning", 58)) + AP(.6, B(420, 250, "It has got to go somewhere, Madame.", 52))


@still((36, 36), "in", "")
def he_named_it_after_himself():
    b = desk2(.05) + ST(newsp(200, 180, .92, -3, "THE DAILY COURANT", "KASAI REX STROUDI", at(80, 220, .54, rex(0, 0)), 960, 1040)) + ST(sheetk(1200, 360, ["Head: 16 feet", "Length: 40 feet", "Faster than a horse"], .82, 3, 760, "INTERVIEW", 52)) + ST(sheetk(1330, 760, ["600,000"], .9, -3, 440, "", 84))
    return b + ST(T(110, 90, "But the Captain had found the telegraph.", 56))


@still((37, 37), "in", "")
def the_same_as_you():
    b = veranda(.03) + ST(capt(1600, 1010, .96, block("step"), edge=False)) + mv("pulse:.8,4", glow(1600, 520, 420, 460, .5, "warm")) + ST(dot(460, 1110, 1.2, side=1)) + ST(cup(740, 960, .8))
    return b + ST(T(110, 90, "Captain, which side did you see?", 60)) + AP(.6, B(180, 260, "Why, Miss Pell, the same as you.", 52))


@still((38, 38), "in", "")
def in_two_boats_with_a_gramophone():
    b = riverf(.02, "dusk") + ST("".join(at(q, p, 1, "".join(clip('<rect x="-900" y="-900" width="1800" height="880"/>', gman(i + j * 5, -260 + i * 130, 30, .72, False)) for i in range(5)) + path("M-420 -90 H420 L350 60 H-350z", "#6b4b30", E9)) for j, (q, p) in enumerate(((1380, 720), (560, 930))))) + ST(gramo(1010, 850, .8))
    return b + ST(T(110, 90, "a firm in Antwerp who'd pay by the foot", 56)) + AP(.6, T(860, 1012, "They weren't fools.", 60))


@still((39, 39), "in", "")
def grinning_for_a_souvenir():
    b = landing(.02) + ST(ten(960, .78, 200, 122, False)) + ST(camk(1580, 700, 1.0, cloth=True)) + ST(kal(1760, 1120, 1.0))
    return b + ST(T(110, 90, "No animals on that plain at all, and hadn't they noticed?", 48)) + AP(.6, T(130, 1020, "One of them slapped him on the back.", 50))


@still((40, 40), "in", "")
def made_it_with_nail_scissors():
    b = landing(.03) + ST("".join(gman(i, 1040 + i * 180, 1010 + i % 2 * 20, .95, False, False) for i in range(5))) + ST(dot(480, 1110, 1.3, side=1, hatk=True)) + ST(scis(790, 760, .7, 18))
    return b + ST(T(110, 90, "She told them it was her fault.", 58)) + AP(.6, T(560, 1018, "They gave her a cigar.", 60))


@still((41, 41), "in", "")
def be_sure_that_they_can_leave():
    b = studio(.04) + ST(folk(0, 980, 1110, 1.1, smile=True) + folk(1, 1260, 1110, 1.15, coat="#33383f", smile=True)) + ST(camk(560, 700, 1.0)) + ST(kal(330, 1130, 1.1, side=1)) + ST(sheetk(1500, 760, ["Dear Sirs,", "Have you any", "word of my", "husband?"], .6, 5, 520, "", 60))
    return b + ST(T(110, 90, "He would never let them stand square on.", 56)) + AP(.6, B(420, 330, "You've got to be sure they can leave.", 48))


@still((42, 42), "in", "")
def as_flat_as_a_plate():
    b = plain(.05, "haze") + ST(ilu(620, 1110, 1.25, side=1)) + ST(gramo(1020, 900, 1.5, True)) + ST(hand(1060, 760, .8, -70, "#6b4430", "#8a8a5f", True)) + ST(serg(1560, 1110, 1.15)) + ST(grass_(1010, 70))
    return b + ST(T(110, 90, "The gramophone horn was lying in the path.", 56)) + AP(.6, T(560, 235, "Edge on, you could hardly see it.", 56))


@still((43, 43), "in", "")
def all_the_edges_were_clean():
    b = rect(0, 0, 1920, 1080, "#c9a94f") + "".join(line(f"M{(i * 173) % 1920} {120 + (i * 97) % 980} q8 -60 {(-1) ** i * 20} -110", "#a5853a", 9) for i in range(60)) + dim(.03) + ST(ketf(560, 620, 1.9, -8)) + ST(path("M1060 860 L1260 420 L1460 860z M1210 860 L1260 520 L1310 860z", "#b5ab90", E9) + path("M1500 560 H1820 L1790 600 H1530z M1550 600 L1530 780 M1770 600 L1790 780", "#9a8a68", E9))
    return b + ST(T(110, 90, "When you tread on a thing it spreads.", 58)) + AP(.6, T(560, 1012, "I didn't want to go round behind the wagon.", 54))


# ---------------------------------------------------------------- Clean Edges
@still((44, 44), "in", "")
def they_were_all_smiling():
    b = plain(.1, "haze", False) + ST(ten(960, 1.0)) + ST(grass_(1000, 60))
    return b + ST(T(110, 90, "Quite flat, and there wasn't a mark on them.", 56)) + AP(.6, T(560, 235, "There wasn't anything on the back.", 58))


@still((45, 45), "in", "")
def what_there_was_a_picture_of():
    b = desk2(.1) + ST(newsp(260, 190, .9, -3, "THE DAILY COURANT", "TEN BOLD MEN", at(0, 230, 1, "".join(gman(i, -380 + i * 84, 0, .62) for i in range(10))), 1000, 1000)) + ST(sheetk(1240, 480, ["He could only take", "what there was", "a picture of."], .86, 4, 720, "", 60))
    return b + ST(T(110, 90, "Mr. Kalala had posted it himself.", 60)) + AP(.6, T(860, 1012, "He'd eaten all the rest of them.", 56))


@still((46, 46), "in", "")
def attacked_by_a_crocodile():
    b = studio(.06) + ST(offi(1440, 1110, 1.2)) + ST(sheetk(200, 330, ["Shells fired: 200", "Found dead: nothing", "Cause: crocodile,", "presumed large", ""], .9, -2, 900, "INQUIRY", 58, stamp="CLOSED"))
    return b + ST(T(110, 90, "He asked which were which.", 60)) + AP(.6, T(860, 1018, "There isn't a reason given.", 56))


@still((47, 47), "in", "")
def lets_have_a_look_at_him_then():
    b = studio(.08, "night") + ST(rect(900, 780, 940, 50, "#8a5f3a", E9) + "".join(at(1060 + i % 3 * 200, 770 - i * 22, .9, rect(-150, -20, 300, 24, ("#d9d0b5", "#c9b58a", "#e6dcc0")[i % 3], E9), (-1) ** i * 2) for i in range(9))) + ST(kal(330, 1110, 1.15, side=1) + dot(760, 1110, 1.15, side=1))
    return b + ST(T(110, 90, "The man's been famous for twenty years.", 58)) + AP(.6, B(640, 280, "Let's have a look at him, then.", 54))


@still((48, 48), "in", "")
def that_is_always_the_same_boot():
    b = rect(0, 0, 1920, 1080, "#59402c") + "".join(line(f"M0 {q} H1920", "#4a3422", 9) for q in range(80, 1080, 150)) + dim(.05)
    for i, (q, r_, c, k_) in enumerate(((300, -4, "#a9b8b5", "rock"), (740, 3, "#c9b58a", "step"), (1180, -2, "#9ab0a0", "stump"), (1620, 5, "#b5a59a", "box"))):
        b += ST(fphoto(q, 560, 370, 560, rect(-185, -280, 370, 560, c) + rect(-185, 190, 370, 100, "#8a8778") + capt(50, 236, .5, block(k_), gray=True), r_, 1.0, .1))
    b += AP(.5, ST("".join(circ(q, p, 58, "none", f'stroke="{RD}" stroke-width="10"') for q, p in ((230, 734), (690, 732), (1120, 736), (1550, 726)))))
    return b + ST(T(110, 90, "He was in all of them.", 60)) + AP(.6, T(560, 1012, "Madame, that is always the same boot.", 56))


@still((49, 49), "in", "")
def and_he_is_a_cabbage():
    lm = at(-280, 230, .9, line("M-60 0 V-130 M40 0 V-130", INK, 24) + path("M-110 -130 Q-40 -220 80 -190 Q110 -150 70 -110 H-90z", "#bfb8a8", E9) + limb("M-90 -170 Q-120 -260 -110 -320", "#bfb8a8", 34) + ell(-130, -330, 44, 26, "#bfb8a8", E9) + path("M-108 -350 l4 -40 l18 34z", "#bfb8a8", K) + path("M-120 0 Q-300 0 -400 20 Q-280 40 -80 14z", INK, 'opacity=".45"'))
    b = room9(.06) + ST(fphoto(800, 580, 1080, 700, rect(-540, -350, 1080, 700, "#c9c6b8") + path("M-540 40 L-280 -220 L-60 20 L200 -260 L540 60 V200 H-540z", "#a5a294", E9) + rect(-540, 190, 1080, 170, "#8f8c7c", E9) + lm + capt(190, 310, .74, block("rock"), gray=True, shad="M-20 -8 Q300 -20 560 20 Q300 50 0 30z"), -2, 1.0, .08))
    b += AP(.5, ST(circ(1200, 890, 100, "none", f'stroke="{RD}" stroke-width="11"') + circ(1050, 380, 74, "none", f'stroke="{RD}" stroke-width="11"')))
    return b + ST(T(110, 90, "I know that edge. That's nail scissors.", 58)) + AP(.6, T(1180, 1018, "He's a cabbage.", 64))


@still((50, 50), "in", "")
def out_of_a_tailors_catalog():
    b = desk2(.05) + ST(at(480, 600, 1, rect(-330, -400, 660, 800, "#f4efdc", E9) + text(-290, -320, "GENTS' OUTDOOR SUIT", 48, INK, BD) + capt(70, 320, .66, block("box"), edge=False, gray=True) + path("M-240 340 H250 V-300 H-240z", "none", 'stroke="#c93a2f" stroke-width="7" stroke-dasharray="22 14"'), -3)) + ST(at(1400, 600, 1, rect(-330, -400, 660, 800, "#e6dfc8", E9) + text(-290, -320, "CORSETS  4/11", 54, INK, BD) + "".join(path(f"M{q} -230 Q{q + 40} -190 {q + 140} -230 Q{q + 110} -130 {q + 150} 0 H{q - 10} Q{q + 30} -130 {q} -230z", "#d9a5a5", E9) for q in (-270, -80)) + capt(170, 330, .66, block("box"), .38, gray=True), 3)) + ST(scis(940, 560, .9, 150))
    return b + ST(T(110, 90, "1911. A paper wanted an explorer, and hadn't got one.", 52)) + AP(.6, T(1000, 1018, "You could see the wall through his arm.", 50))


# ---------------------------------------------------------------- A Good Back
@still((51, 51), "in", "")
def id_really_rather_not():
    b = veranda(.05, "eve") + ST(capt(1580, 1010, .95, block("step"))) + ST(dot(480, 1110, 1.2, side=1)) + mv("sway:3,5,960,900", ST(path("M860 1000 Q1340 1100 1820 960 l-40 -20 M1820 960 l-20 44", "none", 'stroke="#ffffff" stroke-width="12" stroke-linecap="round" stroke-dasharray="30 22"')))
    return b + ST(T(110, 90, "Would you turn round for me, Captain?", 60)) + AP(.6, B(110, 270, "I'd really rather not, Miss Pell.", 54))


@still((52, 52), "in", "")
def he_had_never_had_a_dog():
    b = veranda(.1, "eve") + ST(rect(1160, 440, 380, 560, "#7a5638", E9)) + ST(capt(1380, 1040, 1.0, "", sit=True, shut=True)) + ST("".join(fphoto(230 + i % 5 * 172, 420 + i // 5 * 300, 130, 220, rect(-70, -110, 140, 220, "#c9c6b8") + gman(i, 0, 100, .36), (-1) ** i * 3, 1, .05) for i in range(10)))
    return b + ST(T(110, 90, "He wasn't a bad man.", 60)) + AP(.6, T(560, 1018, "He'd wanted there to be two of them.", 56))


@still((53, 53), "in", "")
def could_you_do_me_a_back():
    b = veranda(.08, "eve") + ST(rect(1360, 440, 380, 560, "#7a5638", E9)) + ST(capt(1580, 1040, 1.0, "", sit=True, hatk=False)) + ST(dot(520, 1110, 1.25, side=1)) + ST(path("M700 900 Q960 840 1240 900", "none", 'stroke="#14181c" stroke-width="34" stroke-linecap="round"') + path("M700 900 Q960 840 1240 900", "none", 'stroke="#f0c94a" stroke-width="22" stroke-linecap="round"') + path("M720 894 Q960 844 1230 896", "none", 'stroke="#14181c" stroke-width="10" stroke-dasharray="4 20"'))
    return b + ST(T(110, 90, "He couldn't ever go anywhere. He could only arrive.", 54)) + AP(.6, B(380, 250, "Could you do me a back?", 60))


@still((54, 54), "in", "")
def i_had_never_seen_so_many_backs():
    b = statb(.05) + ST("".join(at(q, p, s_, path("M-130 260 Q-150 -120 -60 -190 H60 Q150 -120 130 260z", c, E9) + rect(-26, -230, 52, 50, "#c79a80", K) + path("M-70 -270 Q-70 -380 0 -380 Q70 -380 70 -270 Q50 -210 0 -210 Q-50 -210 -70 -270z", h, E9) + x_) for q, p, s_, c, h, x_ in ((240, 860, 1.1, "#59626b", "#33302f", ""), (620, 840, 1.0, "#7a5a45", "#8a5a2a", rect(-90, -130, 180, 230, "#4a6b4a", E9 + ' rx="40"')), (1020, 860, 1.15, "#33485e", "#1a1818", circ(0, -110, 66, "#e6bf9c", E9) + circ(-22, -116, 7, INK) + circ(22, -116, 7, INK) + path("M-60 -130 Q0 -210 60 -130 Q0 -150 -60 -130z", "#f0c94a", K) + rect(-70, -60, 140, 170, "#d9943f", E9 + ' rx="50"')), (1420, 850, 1.0, "#8a3f45", "#c9a05f", ""), (1740, 870, 1.1, "#59564f", "#6b6862", ""))))
    return b + ST(T(110, 90, "They were all going off down the platform.", 56)) + AP(.6, T(560, 1018, "He looked at the picture, and never at me.", 52))


@still((55, 55), "in", "")
def that_somethings_leaving():
    b = studio(.12, "night") + ST(rect(-20, 860, 1960, 260, "#59402c", E9) + "".join(ell(700 + i * 24, 850 - i * 20, 130, 26, "#e6ecea", E9) for i in range(5))) + ST(dot(420, 1080, 1.2, side=1) + kal(1440, 1090, 1.25))
    return b + ST(T(110, 90, "They'd say, that's a fake. Nobody wants him dead.", 54)) + AP(.6, B(420, 250, "But they'll believe that something's leaving.", 48))


@still((56, 56), "in", "")
def a_very_good_left_back_foot():
    b = landing(.03, False) + ST(rect(-20, 700, 1960, 400, "#a5784f", E9)) + ST(gerald(760, 930, 1.35, foot=True, egg=False)) + ST(camk(1600, 760, .9)) + AP(.5, ST(circ(898, 994, 90, "none", f'stroke="{RD}" stroke-width="11"')))
    return b + ST(T(110, 90, "He lived under the water tank, and he put it down flat.", 52)) + AP(.6, T(1040, 235, "five toes on it", 60))


@still((57, 57), "in", "")
def the_same_side():
    b = velv(.04) + ST(fphoto(700, 590, 760, 640, rect(-380, -320, 760, 640, "#d9d6c6") + rect(-380, 60, 760, 270, "#a5a08a", E9) + "".join(path(f"M{q} 90 L{q + 8} {-60 - i % 4 * 24} L{q + 18} 90z", "#6b6a59") for i, q in enumerate(range(-380, 0, 26))) + cback(170, 280, .5), -2, 1.0, .12)) + ST(scis(1360, 420, 1.0, 30)) + ST(at(1420, 760, 1, cback(0, 160, .42))) + ST(hand(1180, 820, .8, 50, *DH))
    return b + ST(T(110, 90, "For the Captain she had used Mr. Kalala.", 58)) + AP(.6, B(1130, 930, "Those are our reeds.", 54))


@still((58, 58), "in", "")
def over_his_shoulder():
    b = plain(.02, "dawn") + ST(rex(1080, 960, .92, foot=True, rh=False, edge=False, mouth=False, shadow=False)) + ST(cback(620, 1010, .86, True)) + ST(grass_(1010, 60, "#a5a07a"))
    return b + ST(T(110, 90, "Captain Stroud Finds the Beast", 60)) + AP(.6, T(860, 1018, "She'd never seen anyone so pleased.", 54))


@still((59, 59), "in", "")
def it_was_the_swallowing():
    b = riverf(.02) + rect(-20, 820, 1960, 280, "#7a5f40", E9) + ST(rex(1200, 1000, .92, foot=True, rh=False, edge=False)) + mv("fall:260,3", at(700, 170, 1, path("M-70 0 Q0 -46 60 0 L100 -30 V30 L60 0 Q0 46 -70 0z", "#a9c4cf", E9) + circ(-40, -6, 6, INK))) + ST(at(420, 1000, 1, path("M-120 0 Q-140 -170 -60 -190 H60 Q140 -170 120 0z", "#c9a570", E9) + "".join(path(f"M{q} -180 q20 -70 50 -10z", "#a9c4cf", K) for q in (-60, -10, 40))))
    return b + ST(T(110, 90, "And the beast had put his foot down.", 60)) + AP(.6, T(560, 1012, "You could see them go all the way down.", 54))


@still((60, 60), "in", "")
def there_is_only_the_two_backs():
    b = room9(.05) + ST(fphoto(500, 600, 700, 520, rect(-350, -260, 700, 520, "#d9c9a5") + rect(-350, 40, 700, 230, "#a5945f", E9) + rexback(-60, 170, .46) + cback(150, 180, .22) + path("M-60 170 Q-240 180 -340 230 Q-200 220 -20 184z M150 180 Q50 190 -20 216 Q60 212 164 188z", INK, 'opacity=".4"'), -3, 1.0, .1)) + ST(fphoto(1280, 640, 700, 520, rect(-350, -260, 700, 520, "#d9cdb5") + rect(-350, 20, 700, 250, "#b5a570", E9) + rexback(-20, 90, .2) + cback(70, 92, .1), 3, 1.0, .1))
    return b + ST(T(110, 90, "They've got long shadows, going the right way.", 56)) + AP(.6, T(860, 1018, "And nobody wrote in.", 60))


@still((61, 61), "in", "mist")
def without_turning_round():
    b = plain(.03, "dawn", True) + mv("drift:0,-14", ST(rexback(1180, 690, .24) + cback(1290, 692, .13, True))) + ST(folk(0, 330, 1110, 1.1) + folk(3, 640, 1120, 1.05) + kid(940, 1080, .8, "up", shut=False, smile=True, hair="#1a1512", top="#d9a53f", legs="#4a5a6b", skin="#7a4f36")) + ST(grass_(1040, 40, "#a5a07a"))
    return b + ST(T(110, 90, "He took off his hat, and he waved it.", 60)) + AP(.6, T(860, 235, "without turning round", 60))


# ---------------------------------------------------------------- Both Sides
@still((62, 62), "in", "")
def as_if_it_was_the_queen():
    b = plain(.02) + ST(ell(1240, 960, 480, 90, "#8ab5c4", E9)) + ST(egret(1220, 960, 1.25)) + ST(kal(640, 1120, 1.15, side=1) + dot(280, 1120, 1.1, side=1, hatk=True))
    return b + ST(T(110, 90, "On the way back there was an egret.", 60)) + AP(.6, T(860, 235, "They looked at it as if it was the Queen.", 50))


@still((63, 63), "in", "")
def all_four_of_his_feet():
    b = desk2(.04) + ST(fphoto(1240, 600, 880, 600, rect(-440, -300, 880, 600, "#a9d3e0") + rect(-440, -40, 880, 350, "#7fb054", E9) + circ(300, -190, 50, "#fff3c4") + gerald(40, 170, .82, foot=True, up=False), 2, 1.0, .04)) + ST(sheetk(140, 380, ["SHADOWS EXCELLENT", "", "DOT"], .84, -3, 680, "TELEGRAM", 58, "#f0e0a5"))
    return b + ST(T(110, 90, "He'd send her weddings, for thirty years.", 58)) + AP(.6, T(130, 1012, "Every Sunday, with an egg.", 56))


@still((64, 64), "in", "")
def turn_round_for_me_would_you_dear():
    b = pshop(.03) + ST(dot(480, 1110, 1.25, side=1, age=68, coat="#7a5a8a")) + ST(at(1060, 980, 1.25, path("M-130 260 Q-150 -120 -60 -190 H60 Q150 -120 130 260z", "#59626b", E9) + rect(-26, -230, 52, 50, "#c79a80", K) + path("M-70 -270 Q-70 -380 0 -380 Q70 -380 70 -270 Q50 -210 0 -210 Q-50 -210 -70 -270z", "#6b4a2a", E9))) + ST(camk(1640, 640, 1.1))
    return b + ST(T(110, 90, "a plain gray sheet, and a light on both sides", 56)) + AP(.6, B(640, 260, "Turn round for me, would you, dear?", 52))


@still((65, 65), "in", "")
def i_went_all_the_way_round():
    b = photor(.05) + ST(at(1340, 860, 1.2, path("M-130 260 Q-150 -120 -60 -190 H60 Q150 -120 130 260z", "#4a5564", E9) + line("M-120 -90 L-300 -60 M120 -90 L300 -60", INK, 76) + line("M-120 -90 L-300 -60 M120 -90 L300 -60", "#4a5564", 60) + rect(-26, -230, 52, 50, "#2f3136", K) + path("M-70 -270 Q-70 -380 0 -380 Q70 -380 70 -270 Q50 -210 0 -210 Q-50 -210 -70 -270z", "#4a3322", E9))) + ST(youn(760, 1110, 1.15, side=1))
    return b + ST(T(110, 90, "Would you mind if I turned round first?", 58)) + AP(.6, B(420, 290, "People don't, as a rule.", 54))


@still((66, 66), "in", "")
def dont_you_remember():
    b = desk2(.12) + glow(960, 560, 760, 480, .5, "warm") + ST(passk(960, 600, 1.75, -3)) + ST(hand(300, 700, 1.0, 62, *HH))
    b += AP(.45, ST(circ(790, 690, 96, "none", f'stroke="{RD}" stroke-width="11"')))
    return b + ST(T(110, 90, "It's got a shadow going to the left.", 58)) + AP(.6, T(860, 1018, "He said, don't you remember?", 58))
