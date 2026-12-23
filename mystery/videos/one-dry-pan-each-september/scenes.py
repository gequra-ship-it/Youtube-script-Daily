# Chapter 1: The Receipt -----------------------------------------------------------------
@still((1, 1), "in", "")
def one_shoe_in_the_middle_of_it():
    b = panclose(.02, "haze") + mv("still", shoe(960, 800, 2.4)) + mv("still", woman(260, 1110, 1.1, 0) + woman(1660, 1110, 1.1, 1, side=-1))
    return b + mv("still", tag(110, 90, "bone dry by morning", 50)) + mv("appear:.55,.1", tag(1290, 90, "\"a receipt\"", 54))


@still((2, 2), "in", "")
def those_will_do():
    b = flat_() + mv("still", agata(960, 1110, 1.35, old=True)) + mv("still", at(430, 1010, 1, shoes(0, 0, 1.5, "#33404a", "#c9d3da")))
    return b + mv("still", tag(110, 90, "Agata Licata, 88", 50)) + mv("appear:.4,.1", bub(1130, 90, "Good. Those will do.", 52)) + mv("still", tag(1300, 960, "last night of August", 44))


@still((3, 3), "in", "")
def the_bath_was_full():
    b = bathr() + mv("still", pot(1190, 470, .72)) + mv("still", tub(1120, 900, 1.15)) + mv("still", "".join(at(250 + i * 150, 1010 - i * 14, 1, path("M-90 40 L-70 -120 H70 L90 40z", "#e9e4d4", E9) + text(-52, -40, "SALE", 44, "#33506b", BD), -8 + i * 9) for i in range(3)))
    return b + mv("fall:380,6", petal(1130, 420, 1.0)) + mv("fall:420,7,3", petal(1260, 400, .9, 60)) + mv("still", tag(110, 90, "40 kilos of sea salt", 50)) + mv("appear:.6,.1", bub(110, 560, "Are you a good sleeper?", 46))


@still((4, 4), "in", "")
def twenty_eight_pans():
    b = oil() + mv("wipe:.05,.6", at(960, 470, 1, "".join(rect(-630 + i * 180, -300 + j * 150, 166, 136, "#dff0f4", 'opacity=".55" stroke="#fbf6e9" stroke-width="8"') for i in range(7) for j in range(4)))) + mv("still", hand(1500, 800, 1.3, 222, *OLD))
    return b + mv("still", tag(110, 90, "Santa Berta: 40 houses", 48)) + mv("appear:.6,.1", tag(110, 960, "28 pans, knee deep", 48))


@still((5, 5), "in", "")
def they_forgot_to_put_the_sails_up():
    b = seaside(.04, "dusk") + mv("bob:7,5", boat(1420, 640, .75, None, at(-90, -60, .6, fisher(0, 0, 1, 0)) + at(120, -60, .6, fisher(0, 0, 1, 2))) + boat(420, 600, .6, None, at(0, -60, .6, fisher(0, 0, 1, 3)))) + path("M0 860 Q900 800 1920 880 V1080 H0z", "#a58a6b", E9)
    b += mv("still", turi(960, 1130, 1.4, WARM))
    return b + mv("still", tag(110, 90, "September 1945", 50)) + mv("appear:.6,.1", bub(1130, 110, "It's back.", 70))


@still((6, 6), "in", "")
def it_had_something_inside_it():
    b = seaside(.04, "storm", 1) + mv("sway:2,5,1100,900", at(1100, 760, 1, path("M-260 -760 Q-90 -500 -80 -200 Q-70 -60 -190 20 H190 Q70 -60 80 -200 Q90 -500 300 -760z", "#a5b5bd", 'opacity=".62" stroke="#dfe9ec" stroke-width="7"') + "".join(path(f"M{-150 + i * 12} {-640 + i * 90} q140 50 {250 - i * 24} -10", "none", 'stroke="#eef4f4" stroke-width="9" opacity=".7"') for i in range(7)) + at(0, 0, .8, neck("M-20 40 Q-80 -200 20 -400 Q60 -520 0 -640", 80, "#2b5f69") + dhead(0, -650, .7, 6, "wide", "#2b5f69"))))
    b += mv("bob:12,4", boat(380, 860, .8, None, at(0, -60, .7, turi(0, 0, 1))))
    return b + mv("still", tag(110, 90, "like a worm in a bottle", 48))


@still((7, 7), "in", "")
def theyd_run_out_of_wall():
    b = nave(.05, True) + mv("still", woman(250, 1110, 1.2, 0, shut=True)) + mv("still", agata(1660, 1110, 1.3, side=-1))
    return b + mv("still", tag(110, 90, "she was 19", 50)) + mv("appear:.6,.1", tag(1280, 960, "no more room", 50))


@still((8, 8), "in", "")
def nine_big_lads_with_tuna_spears():
    b = seaside(.04, "storm", 1) + mv("bob:9,5", serp(1300, 720, .95, look="soft")) + mv("bob:11,4", boat(430, 900, 1.05, None, "".join(at(-190 + i * 130, -60, .62, fisher(0, 0, 1, i)) for i in range(4)) + "".join(line(f"M{-150 + i * 130} -60 L{-90 + i * 130} -420", "#c9a878", 11) + path(f"M{-100 + i * 130} -410 l14 -60 l22 52z", "#c9d3da", K) for i in range(4))))
    return b + mv("still", tag(110, 90, "a Mass said for the spears", 46)) + mv("appear:.65,.1", tag(110, 220, "it looked at them", 48))


# Chapter 2: The Friar -------------------------------------------------------------------
@still((9, 9), "in", "")
def nobody_wants_your_bad_luck():
    b = square(.03) + mv("still", woman(1500, 1110, 1.35, 1, side=-1)) + mv("still", at(1130, 660, 1, bucket(0, 0, 1.6)) ) + mv("still", at(960, 700, 1, path("M130 -60 Q-40 -120 -240 60 Q-60 20 120 0z", "#7fc0c9", E9))) + mv("still", figure(300, 1030, 1.15, "#59707a", "#3a3a3f", "#c9936c", "#23180f", hat="#4a4a42") + figure(520, 1030, 1.05, "#7a4a5a", "#7a4a5a", "#c9936c", "#2a1a14", dress=True) + figure(670, 1030, .7, "#a5603a", "#59524a", "#c9936c", "#23180f"))
    return b + mv("still", tag(110, 90, "one family tried it", 48)) + mv("appear:.6,.1", tag(110, 220, "back in a week", 48))


@still((10, 10), "in", "")
def his_third_time_round_the_island():
    b = pansv(.02, "day") + mv("still", friar(1240, 1110, 1.5, side=-1)) + mv("still", agata(520, 1110, 1.35)) + mv("still", cup(860, 1000, 1.1, tea="#b5803a"))
    return b + mv("still", tag(110, 90, "a walking friar", 50)) + mv("appear:.6,.1", tag(1240, 90, "third time round", 48))


@still((11, 11), "in", "")
def hats_in_their_hands():
    b = hutk(.08) + mv("still", friar(960, 1000, 1.45)) + mv("still", "".join(at(q, 1110, 1.1, fisher(0, 0, 1, i, GOLD, sd, hat=None)) for i, (q, sd) in enumerate(((230, 1), (520, 1), (1420, -1), (1710, -1))))) + mv("still", at(960, 960, 1, path("M-96 0 Q-90 -76 0 -80 Q90 -76 96 0z", "#4a5a6b", E9) + path("M-100 0 Q0 -24 100 0 Q60 26 0 26 Q-60 26 -100 0z", "#4a5a6b", E9)))
    return b + mv("still", tag(110, 90, "nine days of asking", 48)) + mv("appear:.6,.1", tag(1210, 90, "her boy's cap", 50))


@still((12, 12), "in", "")
def to_be_looked_at_one_time():
    b = rect(0, 0, 1920, 1080, "#12303d") + glow(960, 0, 900, 520, .8, "cold") + rect(0, 0, 1920, 150, "#7fc0c9", 'opacity=".5"') + mv("rise:60,9", serp(960, 960, 1.05, look="soft", c="#2f7f8a")) + mv("rise:300,8", "".join(circ(300 + i * 220, 800 - (i % 3) * 130, 13, "none", 'stroke="#a5dbe0" stroke-width="5"') for i in range(7)))
    return b + mv("still", tag(110, 90, "1,000 years", 58)) + mv("appear:.65,.1", bub(50, 940, "\"What a horrible monster.\"", 38))


@still((13, 13), "in", "")
def one_every_year_and_willingly():
    b = hutk(.12) + mv("still", friar(960, 1110, 1.5, shut=True)) + mv("still", turi(330, 1110, 1.25, GOLD) + woman(1590, 1110, 1.25, 1, GOLD, -1)) + mv("still", lampo(1310, 1010, 1.0))
    return b + mv("still", bub(110, 90, "Wouldn't you be angry?", 48)) + mv("appear:.45,.1", bub(1080, 90, "One of you. Willingly.", 50)) + mv("appear:.75,.08", bub(1080, 230, "And...", 56))


@still((14, 14), "in", "")
def folded_small_behind_the_salt_jar():
    b = hutk(.05) + mv("still", at(780, 210, 1, rect(-60, -70, 130, 92, "#f6eed2", K) + line("M5 -70 V22 M-60 -24 H70", "#b5a57a", 6), 6)) + mv("still", papa(960, 1110, 1.45)) + mv("still", friar(1560, 1110, 1.3, side=-1)) + mv("still", agata(420, 1110, 1.2))
    return b + mv("still", bub(1010, 90, "They didn't let me finish.", 44)) + mv("appear:.6,.1", tag(110, 90, "neither could read", 48))


@still((15, 15), "in", "")
def they_left_the_chairs_out():
    b = rect(0, 0, 1920, 1080, "#8a7a62", 'filter="url(#rough)"') + rect(0, 760, 1920, 320, "#59483a") + mv("still", "".join(fchair(q, 960, 1.05) for q in (330, 1590)) + "".join(fchair(q, 860, .8) for q in (700, 1220))) + mv("still", path("M560 700 H1360 L1450 830 H470z", "#7a5236", E9) + rect(520, 830, 40, 200, "#59391f", K) + rect(1360, 830, 40, 200, "#59391f", K)) + mv("still", cards(960, 740, .8, ("J", "4", "A"))) + lampo(960, 330, 1.1)
    return b + mv("still", tag(110, 90, "14 men that winter", 50)) + mv("appear:.6,.1", tag(1300, 90, "one a year, or 11?", 48))


# Chapter 3: Rosaria ---------------------------------------------------------------------
@still((16, 16), "in", "")
def dont_bother_with_straws():
    b = square(.03, "dusk") + mv("still", rosaria(960, 1110, 1.5, dress=False)) + mv("still", woman(260, 1110, 1.0, 1) + agata(560, 1110, 1.1) + carmela(1400, 1110, 1.1) + woman(1690, 1110, 1.0, 0, side=-1)) + mv("still", at(1200, 780, 1, "".join(line(f"M{i * 24} 0 l{i * 6 - 12} {-90 - i * 12}", "#e6c96a", 11) for i in range(5))))
    return b + mv("still", tag(110, 90, "Rosaria Mule", 50)) + mv("appear:.5,.1", bub(930, 90, "Don't bother with straws.", 52))


@still((17, 17), "in", "")
def the_churchs_white_dress():
    b = seaside(.06, "night", .6) + mv("bob:9,5", boat(980, 820, 1.3, None, at(130, -40, .85, rosaria(0, 0, 1)) + at(-190, -40, .8, turi(0, 0, 1)) + line("M-292 -100 V-190", "#f4f1ea", 15) + circ(-292, -208, 11, "#ffcf5a"))) + mv("still", glow(600, 540, 260, 200, .8))
    return b + mv("still", tag(110, 90, "August 31, 1946", 50)) + mv("appear:.6,.1", bub(830, 60, "I've a few things to say to it.", 46))


@still((18, 18), "in", "")
def she_looked_it_right_in_the_eye():
    b = seaside(.06, "night", .3) + mv("bob:7,6", serp(1300, 800, 1.2, down=True)) + mv("still", boat(330, 900, 1.0, None, at(-120, -50, .75, turi(0, 0, 1, shut=False)) + line("M-250 -90 V-170", "#f4f1ea", 13) + circ(-250, -186, 10, "#ffcf5a"))) + mv("slide:70,20,.4,.9", whitegirl(640, 850, .95))
    return b + mv("still", tag(110, 90, "like getting off a bus", 48)) + mv("appear:.7,.1", tag(110, 220, "no splash", 52))


@still((19, 19), "in", "")
def nobody_asked_about_the_other_foot():
    b = pansv(.0, "haze", 7) + mv("still", shoe(1500, 480, .5)) + mv("still", "".join(figure(170 + i * 190, 1040, .95, "#23252d", "#23252d", "#c9936c", "#23180f", dress=i % 2 == 0, hat=None if i % 2 == 0 else "#23252d", back=True) for i in range(9)))
    return b + mv("still", tag(700, 90, "six weeks to dry a pan", 46)) + mv("appear:.5,.1", bub(700, 220, "It's accepted.", 52))


@still((20, 20), "in", "")
def two_red_petals_on_my_plate():
    b = oil() + mv("still", place(960, 560, 3.0, False)) + mv("still", petal(860, 520, 2.2, -20) + petal(1010, 530, 2.2, 14)) + mv("still", hand(1280, 660, 1.4, 226, *OLD)) + mv("fall:200,3", "".join(circ(1400 + i * 60, 640 + i * 20, 9, "#cfe6f4") for i in range(3)))
    return b + mv("still", tag(110, 90, "always after a storm", 50)) + mv("appear:.6,.1", tag(110, 960, "a dry pan, and a boot", 50))


@still((21, 21), "in", "")
def nobody_could_eat():
    b = rect(0, 0, 1920, 1080, "#c9a37a", 'filter="url(#rough)"') + rect(180, 140, 460, 340, "#7fc8d4", 'stroke="#6b4a32" stroke-width="22"') + "".join(path(f"M{230 + i * 130} {330 + (i % 2) * 60} q50 -40 90 0 l30 -24 v48 l-30 -24 q-40 40 -90 0z", "#33506b", K) for i in range(3)) + mv("still", woman(520, 1000, 1.25, 0) + fisher(1000, 1000, 1.25, 2, GOLD) + woman(1480, 1000, 1.25, 1, side=-1)) + mv("still", rect(0, 880, 1920, 200, "#7a5236", E9) + place(520, 960, 1.1, True) + place(1000, 960, 1.1, True) + place(1480, 960, 1.1, True))
    return b + mv("still", tag(760, 90, "the best year they ever had", 48)) + mv("appear:.65,.1", tag(1280, 220, "Papa was whistling", 46))


# Chapter 4: The Mayor's Daughter --------------------------------------------------------
@still((22, 22), "in", "")
def it_was_nearly_september():
    b = nave(.05) + mv("still", vincenzo(960, 1000, 1.5)) + mv("still", "".join(at(q, 1080, 1, ell(0, 30, 96, 116, c, E9)) for q, c in ((160, "#23252d"), (420, "#4a5a6b"), (1500, "#59402c"), (1760, "#23252d"))))
    return b + mv("still", tag(110, 90, "August 25, 1947", 50)) + mv("appear:.6,.1", tag(1130, 90, "Vincenzo Abate, mayor", 46))


@still((23, 23), "in", "")
def i_dont_know_what_to_do():
    b = nave(.1) + mv("still", vincenzo(1420, 960, 1.15, side=-1)) + mv("still", woman(330, 1110, 1.35, 0) + fisher(700, 1110, 1.2, 0, GOLD)) + mv("still", rect(1200, 1020, 460, 60, "#8a7a62"))
    return b + mv("still", bub(110, 90, "Sit here and eat fish?", 50)) + mv("appear:.3,.1", bub(110, 230, "Who are you murdering this time?", 46)) + mv("appear:.65,.1", bub(1100, 90, "I don't know what to do.", 44))


@still((24, 24), "in", "")
def let_me_be_the_last_one_please():
    b = nave(.05) + mv("still", carmela(960, 1110, 1.6)) + mv("still", woman(250, 1110, 1.1, 1) + agata(1640, 1110, 1.2, side=-1))
    return b + mv("still", tag(110, 90, "Carmela Abate", 52)) + mv("appear:.4,.1", bub(110, 230, "Put me down.", 58)) + mv("appear:.7,.1", bub(1000, 90, "And let me be the last one, please.", 42))


@still((25, 25), "in", "")
def he_went_heavier_and_heavier():
    b = nave(.14) + mv("sway:1.5,5,760,1080", vincenzo(760, 1150, 1.45, shut=True)) + mv("still", carmela(1130, 1090, 1.45)) + mv("still", hand(900, 900, .95, 262, "#d0a07c", "#8a5a3a"))
    return b + mv("still", tag(110, 90, "he'd never lifted a finger to her", 44)) + mv("appear:.6,.1", bub(1000, 90, "Somebody get him a drink.", 48))


@still((26, 26), "in", "")
def which_of_these_looks_more_expensive():
    b = rect(0, 0, 1920, 1080, "#c98f8a", 'filter="url(#rough)"') + mv("still", ell(1240, 480, 360, 430, "#c9a05a", E9) + ell(1240, 480, 310, 380, "#dfeaec", K) + clip(ell(1240, 480, 306, 376, "#000"), carmela(1240, 900, 1.35, side=1))) + mv("still", agata(420, 1110, 1.4)) + mv("still", lampo(780, 1000, 1.0))
    return b + mv("still", bub(110, 90, "Which looks more expensive?", 46)) + mv("appear:.55,.1", bub(110, 230, "The red ones.", 52))


@still((27, 27), "in", "")
def a_man_the_size_of_a_door():
    b = rect(0, 0, 1920, 1080, "#16203a") + stars(130, 700, 8) + circ(1560, 190, 74, "#fbf3da") + glow(1560, 190, 420, 320, .7) + rect(0, 860, 1920, 220, "#a5845a", 'filter="url(#stone)"') + "".join(rect(60 + i * 330, 740, 190, 130, "#c9a878", E9) for i in range(6))
    b += mv("still", at(1330, 700, 1, path("M-30 380 V-260 L0 -420 L40 -260 V380z", "#c9d3da", E9) + rect(-26, 200, 62, 180, "#59402c", K), 16)) + mv("still", nino(1140, 1110, 1.6, side=-1)) + mv("still", carmela(470, 1110, 1.3, c="#8a5a3a"))
    return b + mv("still", bub(110, 90, "I walked eleven miles to look at you.", 46))


@still((28, 28), "in", "")
def can_i_help_you():
    b = rect(0, 0, 1920, 1080, "#16203a") + stars(130, 700, 9) + rect(0, 900, 1920, 180, "#a5845a", 'filter="url(#stone)"') + mv("still", nino(620, 1210, 1.45)) + mv("still", carmela(1290, 1080, 1.5))
    return b + mv("still", tag(110, 90, "Nino Scalia", 50)) + mv("still", bub(1130, 90, "Can I help you?", 54)) + mv("appear:.6,.1", tag(110, 220, "he told her something", 46))


# Chapter 5: Pan Number Eleven -----------------------------------------------------------
@still((29, 29), "in", "rain")
def the_boat_went_down_so_far():
    b = seaside(.05, "storm", 1) + mv("bob:12,4", boat(1130, 860, 1.25, None, at(120, -30, 1.0, nino(0, 0, 1, dress=True)) + at(-190, -40, .75, turi(0, 0, 1)), 5)) + mv("still", agata(300, 1130, 1.3))
    b += mv("bob:12,4", at(1300, 480, 1.12, path("M-130 110 Q-150 -120 0 -140 Q150 -120 130 110 Q0 150 -130 110z", "#fbfaf4", 'stroke="#c9d3da" stroke-width="6"')))
    return b + mv("still", tag(110, 90, "she didn't say a word", 48)) + mv("appear:.6,.1", tag(110, 220, "Turi nearly fell out", 46))


@still((30, 30), "in", "")
def take_my_boots():
    b = hutk(.12) + mv("still", armchair(1130, 1130, 1.3, "#6b5a42")) + mv("still", papa(1130, 1090, 1.35)) + mv("still", agata(430, 1110, 1.35)) + mv("still", boots(770, 1040, 1.2, "#4a3a2c") + at(1620, 1030, 1, bucket(0, 0, 2.2) + glow(0, -190, 200, 130, .9)))
    return b + mv("still", bub(110, 90, "Don't you shut your eyes.", 48)) + mv("appear:.6,.1", bub(1010, 90, "And don't scream.", 54))


@still((31, 31), "in", "")
def it_got_up_on_its_end():
    b = pansv(.04, "night", 11, house=False) + mv("rise:20,7", serp(960, 800, 1.0, (1, 1, 0), "soft")) + mv("still", at(1650, 1010, 1, cage(0, 0, 1.0, True) + bucket(120, 0, 1.0) + glow(120, -80, 160, 110, .9)))
    return b + mv("still", tag(110, 90, "2 in the morning", 50)) + mv("appear:.5,.1", tag(1400, 90, "No. 11", 60))


@still((32, 32), "in", "")
def like_a_child_in_from_the_rain():
    b = panclose(.06, "night") + mv("bob:6,7", serp(1150, 620, 1.15, (1, 1, 0), "shut", down=True)) + mv("still", at(800, 860, 1, path("M-260 20 Q-240 -70 -80 -80 H160 Q300 -70 290 20z", "#f4f1ea", E9) + path("M-350 14 Q-340 -80 -240 -76 Q-170 -70 -180 20z", "#fbfaf4", E9) + shoe(330, 26, .6)))
    return b + mv("still", tag(110, 90, "it was so careful", 54))


@still((33, 33), "in", "")
def and_it_had_a_beard():
    b = panclose(.1, "night") + mv("still", nino(1000, 1110, 1.7, dress=True, shut=True)) + mv("still", agata(330, 1110, 1.25))
    return b + mv("still", bub(110, 90, "\"Lend me the frock.\"", 52)) + mv("appear:.5,.1", bub(1190, 90, "\"And stay in bed.\"", 50))


@still((34, 34), "in", "")
def that_was_when_i_should_have_said_it():
    b = pansv(.05, "night", 11, house=False) + mv("still", rect(1260, 90, 520, 430, "#a5906b", E9) + rect(1360, 170, 320, 300, "#ffdf90", 'stroke="#6b4a32" stroke-width="20"') + clip(rect(1370, 180, 300, 280, "#000"), at(1520, 640, .85, papa(0, 0, 1))) + line("M1520 470 V370", "#b98058", 24)) + mv("still", nino(640, 1110, 1.4, dress=True)) + mv("still", agata(1160, 1110, 1.2, side=-1))
    return b + mv("still", bub(110, 90, "I must have swum.", 52)) + mv("appear:.6,.1", bub(110, 230, "Yes. You must have.", 50))


# Chapter 6: The Cupboard ----------------------------------------------------------------
@still((35, 35), "in", "")
def it_was_all_shoes():
    b = hutk(.03, True) + mv("still", papa(420, 1110, 1.4, side=1)) + mv("still", at(760, 960, 1, path("M-120 -60 H120 Q110 60 0 64 Q-110 60 -120 -60z", "#c9703a", E9) + ell(0, -60, 120, 26, "#e6b05a", K)) + steam(760, 860))
    return b + mv("still", tag(110, 90, "one of each", 54)) + mv("still", at(800, 262, 1, rect(-10, -76, 190, 90, "#f0d9a5", K) + text(8, -22, "TRENO", 44, INK, BD)))


@still((36, 36), "in", "")
def ive_not_lost_one_yet():
    b = hutk(.06, True) + mv("still", papa(860, 1110, 1.5)) + mv("still", agata(330, 1110, 1.3))
    return b + mv("still", tag(110, 120, "31", 90)) + mv("appear:.4,.1", bub(360, 100, "I've not lost one yet.", 54)) + mv("appear:.7,.1", tag(110, 940, "the first was the baker", 46))


@still((37, 37), "in", "rain")
def it_was_picking_them_up():
    b = seaside(.03, "storm", 1) + mv("bob:9,5", serp(700, 890, 1.0, look="soft", carry=at(-190, -40, .62, figure(0, 0, 1, "#59707a", "#3a3a3f", "#c9936c", "#23180f"), 70))) + mv("bob:12,4", boat(1530, 900, .85, None, "".join(at(-130 + i * 130, -60, .6, fisher(0, 0, 1, i)) for i in range(3)))) + mv("still", at(1720, 330, 1, circ(0, 0, 15, "#ffe9a0") + glow(0, 0, 160, 120, .9)))
    return b + mv("still", bub(1040, 90, "\"Look! It's come for him!\"", 50)) + mv("appear:.6,.1", tag(110, 90, "well, it had", 54))


@still((38, 38), "in", "")
def asking_for_his_dinner():
    b = hutk(.12) + mv("still", fisher(960, 1000, 1.45, 3, GOLD, hat=None, beard="stubble")) + mv("still", "".join(circ(q, r_, 6, "#fff") for q, r_ in ((915, 500), (933, 498), (985, 498), (1005, 500), (900, 560), (1020, 560)))) + mv("still", rect(0, 930, 1920, 150, "#7a5236", E9) + place(960, 990, 1.2, False)) + mv("still", woman(300, 1110, 1.2, 0) + fisher(1600, 1110, 1.2, 0, GOLD, -1))
    return b + mv("still", tag(110, 90, "salt in his eyelashes", 48)) + mv("appear:.6,.1", tag(1170, 90, "they tied a stone on", 48))


@still((39, 39), "in", "")
def with_the_rope_chewed_through():
    b = oil() + mv("still", shoe(760, 620, 3.0, "#7a4a2c")) + mv("still", at(1370, 430, 1, rect(-260, -170, 520, 340, "#f4ead0", E9) + rect(-236, -146, 472, 230, "#7fb5d4", K) + rect(-140, -50, 280, 100, "#d9b03a", K) + "".join(rect(-120 + i * 66, -36, 50, 40, "#dfeaf0", K) for i in range(4)) + circ(-80, 60, 20, "#23262b") + circ(80, 60, 20, "#23262b") + text(-210, 140, "MARSEILLE", 50, INK, BD), 7)) + mv("still", hand(380, 900, 1.2, 40, *HOST))
    return b + mv("still", tag(110, 90, "a new heel", 50)) + mv("appear:.6,.1", tag(1090, 860, "pushed down in the toe", 46))


@still((40, 40), "in", "")
def mama_and_papa_are_here():
    b = rect(0, 0, 1920, 1080, "#e6b5b0") + "".join(rect(q, 160, 330, 400, "#dfeaec", 'stroke="#c9a05a" stroke-width="17"') for q in (260, 1330)) + mv("still", rosaria(960, 1110, 1.45, GOLD, dress=False, smile=True)) + mv("still", woman(1500, 1110, 1.15, 0, side=-1).replace("#23252d", "#d97a8a")) + mv("still", fisher(400, 1110, 1.2, 3, GOLD, hat=None))
    return b + mv("still", tag(110, 90, "Marseilles", 52)) + mv("still", bub(620, 90, "Mama and Papa are here. I'm getting fat.", 46)) + mv("still", at(1240, 760, 1, line("M-40 -50 L40 50 M40 -50 L-40 50", "#c9d3da", 13) + circ(-50, 64, 20, "none", 'stroke="#c9d3da" stroke-width="11"') + circ(50, 64, 20, "none", 'stroke="#c9d3da" stroke-width="11"')))


# Chapter 7: White for Alive -------------------------------------------------------------
@still((41, 41), "in", "")
def a_free_ride_and_a_bowl_of_soup():
    b = square(.02) + "".join(line(f"M0 {130 + i * 30} Q960 {300 + i * 30} 1920 {120 + i * 30}", "#59402c", 5) + "".join(path(f"M{100 + j * 170} {190 + i * 30 + 90 * math.sin(j / 11 * 3.14):.0f} l30 0 l-15 40z", ("#d9302a", "#3f8a4a", "#f0c040")[j % 3], K) for j in range(11)) for i in (0,)) + mv("sway:2,2,1150,1080", carmela(1150, 1110, 1.5, smile=True)) + mv("still", agata(500, 1110, 1.35, smile=True))
    return b + mv("still", bub(560, 330, "I'd have got a free ride and soup?", 46)) + mv("appear:.6,.1", tag(110, 960, "she believed every word", 46))


@still((42, 42), "in", "")
def id_like_that_one_please():
    b = square(.02) + mv("still", nino(1180, 1110, 1.5)) + mv("still", carmela(660, 1110, 1.4, side=1, smile=True)) + mv("still", at(1690, 1110, 1.1, who(0, 0, 1, "#d9ab8a", "#a5a096", "bald", "#23252d", GOLD, -1, glasses=True, over=rect(-30, -206, 60, 22, "#fbfaf4", K)))) + mv("still", agata(230, 1110, 1.15))
    return b + mv("still", bub(110, 90, "I'd like that one, please, if he isn't taken.", 46))


@still((43, 43), "in", "")
def try_the_white():
    b = seaside(.02, "day") + mv("still", at(520, 560, .72, boat(0, 0, 1, "#fbfaf4")) + at(1400, 560, .72, boat(0, 0, 1, "#d9302a"))) + mv("still", nino(1220, 1160, 1.25, side=-1) + carmela(700, 1160, 1.25, side=1))
    return b + mv("still", tag(110, 90, "100 days", 60)) + mv("still", tag(420, 640, "alive", 46)) + mv("still", tag(1470, 640, "dead", 46)) + mv("appear:.65,.1", bub(720, 30, "I've a terrible memory. Try the white.", 42))


@still((44, 44), "in", "")
def twenty_eight_squares_of_stars():
    b = pansv(.0, "night", house=False) + mv("still", tower(1660, 420, .62, True) + glow(1660, 230, 180, 130, .8)) + mv("still", cage(560, 1030, 1.5, True) + line("M640 640 L700 480", "#c9936c", 30)) + mv("still", lampo(712, 480, .9))
    return b + mv("still", bub(110, 90, "Go away!", 60)) + mv("appear:.6,.1", tag(1110, 960, "she was learning to type", 46))


@still((45, 45), "in", "")
def that_was_my_doing():
    b = hutk(.06) + mv("still", papa(1500, 1000, 1.3, shut=True)) + mv("still", carmela(960, 1000, 1.4, smile=True)) + mv("still", agata(400, 1000, 1.3)) + mv("still", rect(0, 900, 1920, 180, "#7a5236", E9) + place(400, 980, 1.0) + place(960, 980, 1.0) + place(1500, 980, 1.0))
    return b + mv("still", bub(110, 90, "It'll bring him back, won't it?", 48)) + mv("appear:.45,.1", bub(110, 230, "That's right.", 52)) + mv("appear:.75,.08", tag(1180, 90, "\"that was my doing\"", 46))


@still((46, 46), "in", "")
def tell_it_that_it_is_beautiful():
    b = rect(0, 0, 1920, 1080, "#7a5236", 'filter="url(#wood)"') + glow(960, 500, 1000, 600, .6) + mv("still", page(420, 90, 1080, 880, "".join(text(80, 130 + i * 92, t, 47, "#5a3a20", IT) for i, t in enumerate(("They wouldn't let me finish.", "She must go out to it willingly,", "and not be afraid, and tell it", "that it is beautiful.", "That is all it's waiting for.", "Nobody has to die.", "", "I should think it's very tired."))), -2, "#f6eed2")) + mv("still", jar(210, 960, .9, "#f4f1ea", "SALE", False))
    return b + mv("wipe:.45,.7", line("M500 512 L1030 494", RED, 11)) + mv("still", tag(110, 84, "day 97", 54)) + mv("still", hand(1640, 860, 1.2, 230, *YOUNG))


@still((47, 47), "in", "")
def i_went_round_in_circles():
    b = seaside(.0, "haze", .6) + mv("bob:9,4", boat(960, 800, 1.2, None, at(0, -50, 1.0, agata(0, 0, 1)) + line("M-200 -120 L-420 90 M200 -120 L420 90", "#a5835a", 20))) + mv("ripple:6", ell(960, 830, 700, 130, "none", 'stroke="#fff" stroke-width="9"'))
    return b + mv("still", bub(110, 90, "You're beautiful!", 58)) + mv("appear:.35,.1", bub(1130, 230, "You're beautiful!", 58)) + mv("appear:.75,.1", tag(1090, 960, "the coast guard was flattered", 44))


# Chapter 8: The Hundredth Day -----------------------------------------------------------
@still((48, 48), "in", "rain")
def it_was_holding_him_out():
    b = seaside(.05, "storm", 1) + mv("bob:9,5", serp(1290, 830, 1.25, (1, 1, 0), "soft", down=True, carry=at(-560, -30, .75, figure(0, 0, 1, "#a5603a", "#59524a", "#c9936c", "#23180f"), 82), bleed=False)) + mv("bob:9,5,1", boat(330, 940, 1.1, None, at(0, -40, .95, nino(0, 0, 1))))
    return b + mv("still", tag(110, 90, "day 99", 54)) + mv("appear:.6,.1", bub(1190, 90, "Stop! Stop!", 60))


@still((49, 49), "in", "")
def and_it_went_up_the_mast():
    b = seaside(.12, "storm", .6) + mv("bob:7,5", boat(1080, 900, 1.35, "#fbfaf4")) + mv("wipe:.15,.75", at(1080, 900, 1.35, path("M-230 -326 L190 -586 Q230 -330 170 -110 Q-40 -150 -230 -326z", "#c9282a", E9)))
    b += mv("bob:7,5", at(1080, 900, 1.35, clip(rect(-600, -900, 1200, 838, "#000"), at(-120, 60, .8, nino(0, 0, 1, shut=True)))))
    b += mv("still", at(300, 960, 1.0, dhead(0, 0, .7, 8, "soft") + dhead(280, 60, .6, -6, "soft")))
    return b + mv("still", tag(110, 90, "he didn't look up", 54))


@still((50, 50), "in", "")
def it_was_red():
    b = seaside(.0, "haze") + circ(1000, 380, 70, "#fff6d0") + mv("slide:-60,26,0,1", at(1000, 470, .34, boat(0, 0, 1, "#d9201f"))) + mv("still", tower(300, 1090, 1.2)) + mv("still", at(330, 392, .8, figure(0, 0, 1, "#8a5a3a", "#8a5a3a", "#d0a07c", "#2a1712", dress=True, back=True))) + mv("slide:-160,0,0,1", cage(1300, 1040, 1.2, True))
    return b + mv("still", tag(1330, 90, "December 9", 50)) + mv("appear:.6,.1", bub(1240, 380, "Carmela, wait!", 58))


@still((51, 51), "in", "")
def you_put_the_soup_on():
    b = rect(0, 0, 1920, 1080, "#ecdcc0") + glow(1200, 500, 900, 500, .8) + rect(0, 860, 1920, 220, "#c9a878", 'filter="url(#stone)"') + mv("still", carmela(900, 1110, 1.7, smile=True)) + mv("still", at(1330, 720, 1, hand(0, -70, 1.05, 6, "#d0a07c", "#8a5a3a"))) + mv("sway:3,4,1700,900", petal(1650, 480, 1.4))
    return b + mv("still", bub(110, 90, "He's only fallen in. I'll go and get him.", 46)) + mv("appear:.6,.1", bub(110, 230, "You put the soup on.", 54))


@still((52, 52), "in", "")
def twenty_eight_and_all_of_them_full():
    b = pansv(.03, "night", house=False) + mv("still", lampo(420, 980, 1.1)) + mv("still", cage(620, 1020, 1.2, True)) + mv("still", at(960, 1020, 1, armchair(0, 0, .62, "#6b5a42") + ell(0, -300, 44, 52, "#d9d4c6", E9))) + mv("still", "".join(figure(1250 + i * 170, 1030, 1.0, "#23252d", "#23252d", "#c9936c", "#23180f", dress=i % 2 == 0, back=True) for i in range(4)))
    return b + mv("still", tag(110, 90, "2 a.m.", 54)) + mv("appear:.6,.1", tag(1280, 90, "all 28 full", 56))


@still((53, 53), "in", "")
def it_was_the_left_one():
    b = seaside(.1, "dusk") + path("M0 760 Q900 700 1920 780 V1080 H0z", "#a58a6b", E9) + mv("still", nino(960, 1130, 1.5, WARM, shut=True)) + mv("still", shoe(960, 1010, 1.15, "#59311a")) + mv("still", at(1350, 900, 1, circ(0, 0, 40, "none", 'stroke="#d9b03a" stroke-width="17"')))
    return b + mv("still", tag(110, 90, "he dived for 11 days", 48)) + mv("appear:.6,.1", tag(1370, 90, "the left one", 48))


# Chapter 9: A Hundred Days --------------------------------------------------------------
@still((54, 54), "in", "")
def turi_didnt_untie_it():
    b = seaside(.04, "night") + mv("bob:5,6", boat(960, 860, 1.35, None, at(-130, -40, .9, vincenzo(0, 0, 1, ICE)) + at(150, -40, .85, turi(0, 0, 1, side=-1)))) + path("M0 960 Q500 900 860 1000 L900 1080 H0z", "#59483a", E9) + mv("still", rope("M640 900 Q520 960 400 930", 13) + rect(370, 860, 50, 110, "#6b4a32", E9))
    return b + mv("still", tag(110, 90, "his Sunday suit", 48)) + mv("appear:.6,.1", tag(1150, 90, "after that, they drowned", 46))


@still((55, 55), "in", "")
def there_was_something_red():
    b = panclose(.0, "day") + mv("sway:3,5,960,820", flower(960, 580, 1.0)) + mv("still", agata(330, 1130, 1.3)) + mv("still", at(1560, 980, 1, path("M-160 -90 H120 L80 20 H-110z", "#7a8a8f", E9) + circ(-120, 40, 40, "#3a2a20", K) + line("M100 -70 L250 -110 M60 20 L100 70", "#6b4a32", 17)))
    return b + mv("still", tag(110, 90, "salt since the Romans", 48)) + mv("appear:.6,.1", tag(1210, 90, "nothing grows there", 46))


@still((56, 56), "in", "")
def it_comes_to_a_hundred():
    b = oil() + mv("still", at(620, 520, 1, rect(-420, -260, 840, 520, "#f6eed2", E9) + "".join(text(-360, -170 + i * 78, t, 56, INK, IT) + text(170 + (34 if n_ == "8" else 0), -170 + i * 78, n_, 56, INK, IT) for i, (t, n_) in enumerate((("May 24-31", "8"), ("June", "30"), ("July", "31"), ("August", "31")))) + line("M-360 130 H320", INK, 7) + text(130, 214, "100", 84, "#d9302a", BD), -3)) + mv("still", flower(1480, 420, 1.6))
    return b + mv("still", hand(1080, 860, 1.2, 0, *HOST))


@still((57, 57), "in", "")
def in_case_there_was_anything_left():
    b = pansv(.0, "night", house=False) + mv("still", at(420, 700, 1, rect(-170, -260, 340, 270, "#a5603a", E9) + "".join(line(f"M-170 {-210 + i * 50} H170", "#7a4028", 7) for i in range(5)) + path("M-210 -250 L0 -370 L210 -250z", "#efe6d0", E9) + rect(-50, -170, 100, 180, "#3a2418", K))) + mv("still", nino(1100, 1110, 1.35)) + mv("still", lampo(1480, 1010, 1.2)) + mv("still", flower(760, 830, .5))
    return b + mv("still", tag(110, 90, "11 years of nights", 50)) + mv("appear:.6,.1", bub(830, 90, "It was holding that boy out to me.", 46))


@still((58, 58), "in", "")
def no_wider_than_my_hand():
    b = panclose(.02, "haze") + mv("wipe:.05,.6", path("M560 1000 Q760 860 900 760 Q1010 650 1330 560", "none", 'stroke="#7a4a30" stroke-width="44" stroke-linecap="round"')) + mv("still", boots(1510, 520, 1.0, "#4a3a2c", False) + lampo(1720, 520, .8)) + mv("still", hand(420, 900, 1.2, 40, *YOUNG))
    return b + mv("still", tag(110, 90, "September 1, 1958", 50)) + mv("appear:.65,.1", tag(110, 220, "it might only be small", 48))


@still((59, 59), "in", "")
def the_clay_was_wet():
    b = rect(0, 0, 1920, 1080, "#e6c98f", 'filter="url(#rough)"') + rect(180, 100, 560, 520, "#1c2440", 'stroke="#fbf6e9" stroke-width="26"') + rect(300, 290, 300, 320, "#dfe6ea", K) + "".join(rect(320 + i * 66, 310 + j * 60, 44, 36, "#ffdf90", 'stroke="#14181c" stroke-width="3"') for i in range(4) for j in range(4)) + text(340, 270, "HOTEL", 60, "#ff8a7a", BD) + rect(0, 800, 1920, 280, "#b57a52", E9) + mv("still", pot(1240, 830, 1.35, 3)) + mv("fall:380,5", petal(1160, 460, 1.2)) + mv("fall:420,6,2", petal(1380, 440, 1.1, 40))
    b += mv("fall:150,3", "".join(circ(1180 + i * 60, 870, 9, "#a5d4e6") for i in range(3)))
    return b + mv("still", tag(110, 960, "I hadn't watered it.", 48)) + mv("appear:.6,.1", bub(755, 60, "I've waited 67 years for that to be salt.", 42))


@still((60, 60), "in", "")
def she_told_me_to_pinch_her():
    b = bathr(.06) + mv("still", tub(1230, 900, 1.1)) + mv("still", agata(420, 1080, 1.4, old=True)) + mv("still", at(1660, 330, 1, rect(-90, -110, 180, 220, "#f6eed2", K) + "".join(line(f"M-64 {-70 + i * 30} H64", "#8a6a4a", 6) for i in range(6)), 4)) + mv("still", pot(1190, 470, .6))
    return b + mv("still", tag(110, 90, "window open, light on", 46)) + mv("appear:.6,.1", bub(610, 200, "Pinch me.", 56))


# Chapter 10 -----------------------------------------------------------------------------
@still((61, 61), "in", "")
def im_not_asleep():
    b = rect(0, 0, 1920, 1080, "#e3e6e4") + mv("still", ell(960, 560, 900, 470, "#fbfaf4", E9) + ell(960, 560, 820, 400, "#7fc0c9", E9)) + mv("still", ell(960, 560, 850, 424, "none", 'stroke="#a5b5b5" stroke-width="13"')) + mv("ripple:7", ell(960, 560, 520, 240, "none", 'stroke="#fff" stroke-width="11"')) + mv("still", circ(960, 570, 34, "#59636b", K))
    b += mv("sway:40,8,960,560", petal(620, 480, 1.6) + petal(1270, 660, 1.5, 60) + petal(1130, 380, 1.4, 120) + petal(760, 710, 1.4, 200))
    return b + mv("still", tag(110, 90, "past half past two", 50)) + mv("appear:.4,.1", tag(1290, 90, "two fingers lower", 48)) + mv("appear:.75,.08", bub(1190, 930, "I'm not asleep.", 54))


@still((62, 62), "in", "")
def the_water_stood_up():
    b = bathr(.12) + mv("rise:20,6", small_(1080, 740, 1.15, at(-250, -290, .66, figure(0, 0, 1, "#8a5a3a", "#8a5a3a", "#d0a07c", "#2a1712", dress=True), 80), "soft", "#4f9aa5")) + mv("still", tub(1100, 980, 1.1, False)) + mv("still", agata(330, 1110, 1.2, old=True)) + mv("still", at(1700, 1000, 1, path("M-120 -200 H120 L96 30 H-96z", "#d9b87a", E9) + "".join(line(f"M-112 {-160 + i * 44} H112", "#a5835a", 7) for i in range(4))))
    return b + mv("still", tag(110, 90, "it was shaking with the weight", 46))


@still((63, 63), "in", "")
def oh_look_at_you():
    b = bathr(.05) + mv("bob:5,6", small_(1240, 810, 1.2, "", "soft", "#4f9aa5")) + mv("still", agata(600, 1110, 1.35, old=True, smile=True)) + mv("still", tub(1330, 1010, .95, False))
    return b + mv("still", bub(110, 90, "Oh, look at you.", 60)) + mv("appear:.35,.1", bub(110, 240, "You're beautiful.", 60)) + mv("appear:.7,.1", bub(110, 930, "Give her here, my darling.", 50))


@still((64, 64), "in", "")
def it_went_up():
    b = rect(0, 0, 1920, 1080, "#16203a") + stars(220, 760, 14) + "".join(rect(q, 1080 - h_, w, h_, c, E9) + "".join(rect(q + 30 + i * 70, 1110 - h_, 36, 46, "#ffdf90" if (i + q) % 3 else "#33405a", K) for i in range(int((w - 50) // 70))) for q, w, h_, c in ((-20, 380, 300, "#4a5575"), (350, 330, 220, "#59506b"), (1230, 360, 260, "#4a5575"), (1580, 380, 340, "#59506b"))) + glow(960, 460, 620, 700, .8)
    b += mv("grow:.8", at(960, 900, 1, neck("M0 120 Q-220 -60 40 -220 Q260 -360 40 -520 Q-120 -620 0 -740", 54, "#a5dbe0") + dhead(-10, -750, .72, 20, "shut", "#a5dbe0")))
    return b + mv("rise:200,6", "".join(circ(700 + i * 90, 700 - (i % 3) * 160, 8, "#fff6d0") for i in range(7))) + mv("still", tag(80, 90, "it's finished with the sea", 40))


@still((65, 65), "in", "")
def did_you_put_the_soup_on():
    b = bathr(.0) + mv("still", carmela(1130, 960, 1.4, wet=True)) + mv("still", at(1130, 990, 1.15, path("M-470 -190 H470 Q480 90 330 100 H-330 Q-480 90 -470 -190z", "#fbfaf4", E9) + ell(0, -190, 470, 20, "#e3e6e4", E9))) + mv("still", agata(380, 1110, 1.35, old=True)) + mv("still", shoe(1640, 760, .8, "#59311a", -40) + "".join(circ(1590 - i * 6, 800 + i * 34, 9, "#a5d4e6") for i in range(4)))
    return b + mv("still", bub(110, 90, "Well, don't just stand there.", 48)) + mv("appear:.6,.1", bub(110, 230, "Did you put the soup on?", 52))


@still((66, 66), "in", "")
def it_was_salt():
    b = rect(0, 0, 1920, 1080, "#1c2440") + "".join(rect(q, 60, 440, 620, c, E9) + "".join(rect(q + 60 + i * 180, 130 + j * 200, 110, 130, "#ffdf90" if (i + j + q) % 3 == 0 else "#2a3454", K) for i in range(2) for j in range(2)) for q, c in ((-60, "#59506b"), (420, "#4a5575"), (900, "#6b5a6b"), (1390, "#4a5575"))) + rect(0, 680, 1920, 400, "#59606a", 'filter="url(#rough)"') + glow(960, 300, 700, 500, .5)
    b += mv("still", "".join(at(q, 940, 1.15, path("M-300 -60 L-290 -130 H-170 L-110 -220 H100 L180 -130 H290 L304 -60z", "#f4f1ea", E9) + path("M-140 -132 L-96 -198 H-10 V-132z M10 -132 V-198 H90 L146 -132z", "#33445a", K) + "".join(circ(w, -50, 50, "#23262b", K) + circ(w, -50, 22, "#c9d3da", K) for w in (-180, 180))) for q in (420, 1300))) + mv("still", hand(980, 760, 1.2, 14, *HOST))
    return b + mv("still", tag(110, 90, "all the cars were white", 50)) + mv("appear:.7,.1", tag(1430, 90, "salt", 70))
