# Chapter 1: The File --------------------------------------------------------------------
@still((1, 1), "in", "mist|")
def boots_on_the_wrong_feet():
    b = out(.05, "moon", 700, (960, .72)) + ST(hut(1330, 800, .95)) + ST(track(420, 640, 1130, 830, 9, .12, .26, "#4a62a0", "#33467a", 150)) + ST(bootx(480, 1010, 1.25))
    return b + ST(T(110, 90, "34 people, one door", 54)) + AP(.55, T(1200, 960, "boots on the wrong feet", 48))


@still((2, 2), "in", "dust|")
def other_people_being_sure():
    b = desk_(800, 400) + ST(book(230, 170, ("eight feet tall", "walks like you or me", "smells of goat", "*eats people"), 1.25, -3, "SIGHTINGS", 830, 50)) + ST(at(1500, 760, 1.35, rect(-130, -300, 260, 330, "#cfe0dc", 'rx="26" opacity=".85" stroke="#14181c" stroke-width="9"') + rect(-140, -340, 280, 56, "#8a7a5c", E9) + "".join(ell(q, r_, 46, 30, "#59442f", K) for q, r_ in ((-60, 0), (20, 4), (76, -10), (-20, -40), (50, -48)))))
    return b + mv("sway:6,2,1520,640", at(1520, 640, 1.3, path("M-40 20 q20 -60 40 -10 t44 -14", "none", 'stroke="#14181c" stroke-width="24" stroke-linecap="round"') + path("M-40 20 q20 -60 40 -10 t44 -14", "none", 'stroke="#d98a9a" stroke-width="13" stroke-linecap="round"'))) + AP(.5, T(1240, 250, "something living in it", 48))


@still((3, 3), "in", "")
def the_photograph():
    b = desk_() + ST(at(960, 540, 1, rect(-700, -420, 1400, 860, "#fffdf5", E9) + rect(-650, -370, 1300, 700, "#dfe9f0", K) + fprint(-60, 30, 1.6, 6) + iceaxe(330, 0, 1.15, 8) + path("M-250 -196 q50 -44 92 -6 q44 -38 94 6 q-50 32 -94 8 q-46 26 -92 -8z", "#14181c")))
    return b + AP(.45, stampk(1150, 740, "HOAX", 1.2, -12)) + AP(.65, T(330, 960, "wooden feet, local sense of humor", 46))


@still((4, 4), "in", "dust|")
def nyima_lhamo():
    b = lodge(.04, 1000) + mv("still", nyima(1420, 1080, 1.4)) + ltable(900) + ST(potatoes(1010, 960, 1)) + ST(knife(760, 960, .9, -8)) + ST(line("M560 330 H1330", "#33281f", 6) + "".join(at(q, 330, 1, path("M-24 0 V96 Q-24 140 -70 146 Q-76 180 -30 180 Q24 180 24 120 V0z", "#a5b0b8", E9)) for q in (700, 830)))
    return b + ST(T(560, 180, "six days' walk, one bad knee", 48)) + AP(.6, B(560, 600, "Take off those socks.", 50))


@still((5, 5), "in", "rain|")
def she_put_up_four_walls():
    b = out(.05, "day", 700, (520, .9)) + ST(at(1330, 850, 1, rect(-330, -170, 660, 170, "#8a8078", E9) + "".join(rect(-322 + i * 93, -164 + j * 56, 84, 48, ("#9a9088", "#7f756e")[(i + j) % 2], 'rx="12" stroke="#59504a" stroke-width="4"') for j in range(3) for i in range(7)) + rect(-60, -172, 130, 172, "#f2f6f9", E9))) + ST(donkey(720, 900, .95))
    b += ST(figure(1190, 970, 1.15, "#4a3a5a", "#33281f", "#b57f5a", "#8f8a86") + rect(1140, 740, 100, 60, "#9a9088", 'rx="14" stroke="#14181c" stroke-width="8"')) + ST(figure(380, 950, .95, "#3f6b5a", "#33281f", "#d19c78", "#1c1714"))
    return b + ST(T(110, 90, "1948, a donkey, four walls", 50)) + AP(.6, T(1130, 1000, "everybody thought she'd gone cracked", 42))


@still((6, 6), "in", "dust|")
def lay_three_beds():
    b = lodge(.05, 1240, post=True) + ST(bedk(560, 900, 380, "#8f3a4a")) + ST(bedk(620, 1010, 400, "#3f7a8f")) + ST(bedk(1390, 1010, 860, "#c9584a", True))
    return b + ST(T(560, 180, "yourself, the guest, and one more", 46)) + AP(.55, B(620, 560, "For whoever is out there.", 50))


@still((7, 7), "in", "")
def nine_marks():
    b = wall("#59493d", .05) + rect(560, 0, 520, 1080, "#4a3222", E9) + "".join(line(f"M{q} 0 V1080", "#33200f", 8) for q in (640, 760, 900, 1000)) + "".join(line(f"M580 {1010 - i * 112} h130", "#f0d9a8", 15) for i in range(9)) + "".join(line(f"M900 {930 - i * 62} h90", "#e69a4a", 12) for i in range(7)) + text(1004, 580, "N", 74, "#e69a4a", BD)
    b += mv("still", nyima(1520, 1100, 1.35))
    return b + ST(B(100, 200, "It was a yak calf.", 50)) + AP(.6, B(70, 420, "A very tall calf.", 48))


# Chapter 2: The Tooth -------------------------------------------------------------------
@still((8, 8), "in", "dust|")
def a_fool_about_that_mountain():
    b = lodge(.04, None, win=False) + rect(1080, 200, 700, 480, SKY["day"], E9) + ST(cut_view()) + rect(1050, 676, 760, 36, "#59402a", E9) + mv("still", dorje(700, 1110, 1.4)) + ST(kid(1060, 1070, 1.05, "stand", hair="#1c1714", top="#8f3a4a", legs="#4a2f3a", skin=NS, girl=True))
    return b + ST(T(560, 180, "they call it the Tooth", 48)) + ST(at(1380, 900, 1, notebook(0, 0, .9, -4))) + AP(.6, T(1160, 800, "all worked out in a notebook", 44))


@still((9, 9), "in", "rain|")
def mind_your_mother():
    b = out(.03, "day", 720, (1450, .8)) + mv("still", dorje(1120, 1110, 1.45, side=-1)) + ST(kid(640, 1090, 1.25, "stand", hair="#1c1714", top="#8f3a4a", legs="#4a2f3a", skin=NS, girl=True)) + ST(hand(690, 530, .85, 238, NS, RD))
    return b + ST(T(110, 90, "October 1964", 52)) + ST(B(1180, 150, "Mind your mother for me.", 48)) + AP(.6, B(110, 330, "It's you that wants minding.", 40))


@still((10, 10), "in", "dust|")
def if_you_see_a_red_jacket():
    b = lodge(.04, None) + ST(small(1, 900, 900, 1.25, blush=True)) + ST(small(3, 1130, 900, 1.25, blush=True)) + ST(small(2, 1350, 900, 1.25, blush=True)) + ltable(850) + "".join(ST(at(q, 900, .9, cup(0, 0, .9))) for q in (900, 1130, 1350)) + mv("still", mama(560, 1110, 1.35))
    return b + ST(B(640, 170, "If you see a red jacket.", 50)) + AP(.6, T(1230, 1010, "as far as the ridge", 48))


@still((11, 11), "in", "rain|")
def up_there_on_his_own():
    b = out(.04, "dusk", 740, (1330, 1)) + ST(circ(1500, 420, 9, RD, K)) + ST(hut(330, 900, .9)) + ST(figure(700, 990, 1.35, "#3f6b5a", "#33281f", "#d19c78", "#1c1714", back=True)) + ST(at(806, 806, 1, path("M-24 0 h56 l10 110 l-70 6z", "#f4efe0", K)))
    return b + ST(T(110, 90, "ten years, not one yard to the side", 46)) + AP(.6, B(760, 200, "He's up there on his own, Nyima.", 44)) + AP(.3, ell(1500, 420, 40, 40, "none", 'stroke="#c93a2f" stroke-width="8"'))


@still((12, 12), "in", "dust|")
def it_all_went_in_the_stove():
    b = wall("#4a3f38", .05) + rect(0, 900, 1920, 180, "#59402a", E9) + rect(560, 120, 860, 800, "#3f464b", 'rx="40" stroke="#14181c" stroke-width="14"') + rect(680, 240, 620, 500, "#ff8a2a", 'rx="30" stroke="#14181c" stroke-width="14"') + glow(990, 560, 700, 520, .7) + path("M720 730 Q740 420 840 560 Q900 300 1000 520 Q1080 340 1140 540 Q1220 440 1260 730z", "#ffd25a")
    b += ST(path("M800 700 Q700 620 800 560 T900 440 Q960 360 1040 420", "none", 'stroke="#14181c" stroke-width="36" stroke-linecap="round"') + path("M800 700 Q700 620 800 560 T900 440 Q960 360 1040 420", "none", 'stroke="#c9a05a" stroke-width="22" stroke-dasharray="20 7"')) + ST(path("M1060 720 L1090 640 L1150 610 L1210 660 L1220 720z", "#6f7f94", E9))
    b += ST(hand(420, 760, 1.35, 70, NS, "#8f3a4a"))
    return b + ST(T(110, 90, "she was thirteen", 52)) + AP(.5, T(1380, 1000, "all but the notebook", 48)) + mv("flicker:.4", glow(990, 700, 900, 420, .5))


@still((13, 13), "in", "rain|")
def one_more_than_last_year():
    b = out(.04, "dawn", 640, (400, .7)) + ST(hut(1180, 860, 1.5, False, False)) + ST(logs(1140, 1010, 14, 1.35, 7))
    return b + ST(T(110, 90, "not a mark in the snow", 50)) + ST(B(90, 330, "Who's it from?", 50)) + AP(.6, B(90, 480, "The neighbor.", 50))


@still((14, 14), "in", "dust|")
def ive_given_it_one():
    b = lodge(.04, None) + mv("still", nyima(1400, 1110, 1.4, young=True)) + mv("still", mama(740, 1110, 1.4, old=True)) + ST(book(980, 800, ("left at the big crack",), .55, 4, "THE TOOTH", 860, 52)) + ST(hand(1010, 960, .8, 60, "#d19c78", "#3f6b5a"))
    return b + ST(T(560, 180, "October 1974, twenty-two", 48)) + AP(.55, B(850, 260, "I've given it one.", 50))


# Chapter 3: Behind the Packs ------------------------------------------------------------
@still((15, 15), "in", "rain|")
def the_three_of_us():
    b = out(.04, "day", 740, (980, .9)) + mv("still", gernot(420, 1110, 1.3)) + mv("still", nyima(960, 1110, 1.25, young=True)) + mv("still", norbu(1490, 1110, 1.3))
    return b + ST(T(110, 90, "money and a very small beard", 46)) + ST(T(300, 1010, "Gernot", 48)) + ST(T(1400, 1010, "Norbu", 48)) + AP(.6, B(1000, 130, "I'm not having you look silly on your own.", 38))


@still((16, 16), "in", "rain|rain|")
def eleven_hours():
    b = rect(0, 0, 1920, 1080, "#7f8c98") + "".join(ell(q, 200 + i % 4 * 190, 520, 100, "#94a1ac" if i % 2 else "#6b7884", 'opacity=".6" filter="url(#b18)"') for i, q in enumerate(range(0, 2200, 200))) + path("M0 880 L1500 850 L1640 1080 H0z", "#dfe6ea", E9)
    b += ST(small(1, 700, 930, 1.35)) + ST(small(6, 1060, 930, 1.35) + at(1060, 930, 1.35, wool("#3fa59a"))) + ST(nsm(880, 940, 1.3)) + "".join(ST(pack(q, 990, 1.05, c)) for q, c in ((620, "#c93a2f"), (850, "#3f7a5a"), (1080, "#d98a3a")))
    b += "".join(mv(f"pass:-900,120,{p},{f}", line(f"M{q} {r_} l-190 26", "#f4f9fb", 9, 'opacity=".8"')) for q, r_, p, f in ((400, 200, 2.4, 0), (1100, 330, 2.1, .7), (1700, 500, 2.6, 1.2), (900, 640, 2.2, 1.6), (1500, 760, 2.5, .4), (300, 560, 2.3, 1.1)))
    return b + ST(T(110, 90, "like a lorry", 50)) + ST(B(1230, 420, "What time is it?", 48)) + AP(.55, B(1300, 580, "Tuesday.", 50))


@still((17, 17), "in", "")
def good_view_tell_n():
    b = slope(.03, "day") + ST(book(860, 90, ("turn left at the big crack", "mind the blue ice", "*good view, tell N."), .95, 3, "", 1020, 52)) + ST(nsm(480, 760, 1.05)) + ST(pack(480, 690, .55, "#d98a3a"))
    return b + ST(T(110, 90, "breathing through a sock", 48)) + AP(.6, T(1180, 960, "it was always a rock", 48)) + AP(.4, path("M1370 760 l40 -60 l60 10 l30 54z", "#a5402f", E9))


@still((18, 18), "in", "")
def i_got_him_round_the_neck():
    b = slope(.03, "day") + ST(at(1050, 760, 1.25, figure(0, 0, 1, "#3a6b9a", "#33281f", "#b57f5a", "#1c1714") + wool("#3fa59a"), -56)) + ST(at(820, 560, 1.2, figure(0, 0, 1, "#8f3a4a", "#4a2f3a", NS, "#1c1714"), -48)) + ST(line("M590 560 Q500 460 430 330", "#e6b83a", 12))
    return b + ST(T(1000, 90, "and then it was air", 50)) + AP(.55, B(1210, 420, "You've got very heavy.", 48))


@still((19, 19), "in", "")
def she_didnt_say():
    b = rect(0, 0, 1920, 1080, "#dfe9ef") + path("M0 760 Q700 700 1920 780 V1080 H0z", "#f6fafc", E9) + ST(at(900, 880, 2.7, path("M-60 0 V-240 H60 V-110 Q190 -100 200 -20 L60 -14z", "#6b4a2f", E9) + path("M-64 -4 L70 -6 L196 40 L190 66 L-64 24z", "#23180f", E9) + path("M66 -14 L200 -20 L194 36 L70 -4z", "#c98f66", K) + "".join(line(f"M6 {-200 + i * 34} l58 10", "#e9dcb0", 9) for i in range(3)) + "".join(line(f"M{q} -106 L{q + 14} 40", "#f4e6b8", 11) for q in (74, 108)))) + ST(hand(1640, 640, 1.2, 252, NS, "#8f3a4a"))
    return b + ST(T(110, 90, "you could've put a letter in it", 48)) + AP(.6, T(110, 1000, "after an hour it stopped hurting", 48))


@still((20, 20), "in", "")
def theres_a_man():
    b = rect(0, 0, 1920, 1080, SKY["storm"]) + path("M0 1080 L420 640 L760 420 L1040 330 L1300 250 L1920 90 V1080z", "#dfe6ea", E9) + path("M760 1080 L1040 700 L1240 600 L1500 760 L1920 560 V1080z", "#c9d6de", 'opacity=".8"') + ST(at(1290, 262, .2, yeti(0, 0, 1))) + "".join(ST(z) for z in (small(1, 330, 930, .9), small(6, 480, 900, .9), nsm(190, 960, .9)))
    b += "".join(mv(f"drift:{dx},0", ell(q, r_, 460, 80, "#aab6be", 'opacity=".6" filter="url(#b18)"')) for q, r_, dx in ((900, 380, 60), (1500, 480, -70)))
    return b + ST(B(560, 180, "There's a man.", 50)) + AP(.6, B(560, 720, "I wish that I didn't.", 48))


@still((21, 21), "in", "")
def he_was_only_bigger():
    b = rect(0, 0, 1920, 1080, SKY["storm"]) + path("M0 1080 L300 800 L900 560 L1300 420 L1920 330 V1080z", "#dfe6ea", E9) + ST(at(1330, 440, .44, yeti(0, 0, 1))) + mv("still", nyima(500, 1130, 1.4, young=True))
    b += "".join(mv(f"drift:{dx},0", ell(q, r_, 480, 70, "#aab6be", 'opacity=".55" filter="url(#b18)"')) for q, r_, dx in ((1100, 480, 70), (1700, 260, -60)))
    return b + ST(T(110, 90, "I thought, he's waited for me", 48)) + AP(.6, T(1100, 900, "he was only bigger", 50))


@still((22, 22), "in", "")
def watching_where_it_trod():
    b = rect(0, 0, 1920, 1080, "#a9c0d0") + path("M0 860 Q900 780 1920 860 V1080 H0z", "#eef4f8", E9) + ST(yeti(1180, 960, 1.12, face=yhead(sad=True))) + ST(line("M1040 330 v50 M1330 420 v60 M1100 560 v50 M1270 640 v50", "#e6f2f8", 14)) + ST(at(480, 1000, 1.3, kid(0, 0, .95, "sit", hair="#d9a95a", top="#3f7a5a", legs="#2f3f4a", skin="#efc9b0")))
    return b + ST(T(110, 90, "he sat down like a baby does", 46)) + AP(.55, T(1420, 90, "it wasn't a man", 50)) + AP(.75, T(1420, 1010, "watching where it trod", 44))


@still((23, 23), "in", "")
def i_felt_it_in_my_teeth():
    b = rect(0, 0, 1920, 1080, "#6b7f92") + path("M0 900 Q900 820 1920 900 V1080 H0z", "#eef4f8", E9) + mv("jitter:4", yeti(1080, 1240, 1.45, pose="arms", face=yhead(roar=True))) + ST(nsm(330, 1010, 1.15, back=True)) + ST(at(560, 800, 1, path("M0 0 q60 -30 130 10 l-10 60 q-60 -30 -120 -14z", "#8f3a4a", E9)))
    b += "".join(mv(f"ripple:{p}", ell(1080, 420, 520, 380, "none", 'stroke="#fff" stroke-width="10" opacity=".5"')) for p in (2.4,))
    return b + ST(T(110, 90, "I'd only got the one foot", 48)) + AP(.6, T(110, 230, "so I stood there", 48))


# Chapter 4: Seven Hats ------------------------------------------------------------------
@still((24, 24), "in", "")
def seven_in_a_row():
    b = cavek(.05) + ST(seven())
    return b + ST(T(110, 90, "so it's true, this is the larder", 48)) + AP(.6, T(1330, 90, "a red jacket", 54)) + AP(.7, ell(1345, 700, 150, 230, "none", 'stroke="#c93a2f" stroke-width="10"'))


@still((25, 25), "in", "")
def hats_grass_and_boots():
    b = cavek(.05) + ST(sitter(560, 900, 1.9, *SEAT[1], frost=.2)) + ST(sitter(1080, 900, 1.9, *SEAT[4], frost=.2)) + ST(logs(1590, 990, 14, .95, 5))
    return b + ST(T(110, 90, "hats, back to front", 50)) + AP(.4, T(1000, 90, "grass from the river", 48)) + AP(.6, T(620, 1040, "toes out, like ducks", 46)) + AP(.8, T(1420, 700, "never lit", 48))


@still((26, 26), "in", "")
def i_was_telling_it_off():
    b = cavek(.08, sun=False) + mv("still", at(1390, 700, 2.3, shag(0, 330, 260, 280, FUR, 26, .08, 5) + yhead(sad=True))) + mv("still", nyima(480, 1110, 1.35, young=True)) + ST(hand(760, 880, .8, 40, NS, "#8f3a4a")) + ST(knife(810, 770, .6, -46))
    return b + ST(B(100, 130, "That's my father.", 50)) + ST(B(100, 270, "He's got a house, there's a bed made up.", 38)) + AP(.6, B(110, 960, "I'll be back for him.", 50))


@still((27, 27), "in", "rain|")
def in_over_the_step():
    b = out(.05, "night", 640, None) + rect(720, 0, 1200, 1080, "#8a8078", E9) + rect(980, 120, 560, 800, "#ffcf7a", E9) + rect(940, 910, 640, 60, "#a59a8f", E9) + mv("still", mama(1290, 1010, 1.2)) + rect(940, 910, 640, 60, "#a59a8f", E9) + ST(at(560, 1000, 1.3, figure(0, 0, 1, "#8f3a4a", "#4a2f3a", NS, "#1c1714"), 66)) + ST(bootx(1720, 1050, .6))
    return b + ST(T(110, 90, "three days on, a bump at the door", 46)) + AP(.6, B(100, 480, "You've even got these on", 44)) + AP(.6, B(100, 590, "the wrong feet.", 44))


@still((28, 28), "in", "")
def where_is_norbu():
    b = slope(.05, "day") + ST(hatb(1370, 590, .7, "#3fa59a", 24)) + ST(line("M1290 380 Q1330 440 1350 500", "#fff", 10, 'stroke-dasharray="18 14"')) + mv("still", nyima(440, 1110, 1.35))
    return b + ST(T(110, 90, "the same place, the very same", 48)) + AP(.6, B(780, 170, "I'd had him round the neck.", 50))


@still((29, 29), "in", "dust|")
def it_was_the_ice():
    b = desk_() + ST(typing(280, 130, 860, ("DECEASED: Norbu, of Serku", "WITNESSES: two", "", "CAUSE:"), 50, -2, 700)) + ST(at(980, 640, 1, path("M-160 60 L-120 -90 L-40 -140 L60 -110 L130 60z M-30 -140 L20 40", "none", 'stroke="#3a4048" stroke-width="9" stroke-linejoin="round"'))) + ST(pencil(1330, 850, 1.3, -30))
    return b + AP(.35, text(560, 446, "the ice", 72, "#c93a2f", IT)) + ST(T(1240, 250, "or fifty men with guns", 46)) + AP(.65, B(1220, 480, "Was it quick?", 52))


# Chapter 5: The Swept Cave --------------------------------------------------------------
@still((30, 30), "in", "dust|")
def two_naturalists():
    b = lodge(.04, None) + mv("still", harrow(760, 1080, 1.35, side=1)) + mv("still", colborne(1420, 1080, 1.35, side=-1)) + ltable(900) + ST(at(760, 985, .8, cup(0, 0, 1))) + ST(casek(1400, 990, .95))
    return b + ST(T(560, 180, "a room called after him, at work", 46)) + AP(.6, B(480, 260, "They said they were naturalists.", 42))


@still((31, 31), "in", "")
def there_wasnt_a_bone():
    b = cavek(.06) + ST(small(4, 960, 930, 1.35) + lampo(1160, 950, 1)) + ST(small(0, 1470, 960, 1.2)) + ST(small(2, 1640, 980, 1.2))
    return b + ST(T(110, 90, "April, May, and the autumn", 48)) + AP(.55, B(1130, 200, "Are you quite sure, miss?", 48))


@still((32, 32), "in", "dust|")
def clean_as_this_floor():
    b = cavek(.08) + ST("".join(ell(420 + i * 185, 770, 78, 120, "#5f6f7e", 'opacity=".75"') + ell(420 + i * 185, 862, 90, 24, "#bccbd6", K) for i in range(7))) + ST(at(1345, 890, .95, kid(0, 0, 1, "sit", hair="#1c1714", top="#8f3a4a", legs="#4a2f3a", skin=NS)))
    return b + ST(T(110, 90, "it had been swept", 52)) + AP(.6, T(700, 1010, "the last place but one", 48))


@still((33, 33), "in", "dust|")
def mother_in_the_third_bed():
    b = lodge(.05, 760) + ST(rect(1474, 290, 292, 206, "#f2f6f9", K)) + ST(bedk(1330, 1000, 860, "#c9584a", True, "", 1, at(-340, -110, 1.1, circ(0, 0, 54, "#d19c78", E9) + path("M-56 -10 Q-60 -64 0 -64 Q60 -64 56 -10 Q30 -34 0 -34 Q-30 -34 -56 -10z", "#8f8a86", K) + circ(-18, 4, 6, "#14181c") + circ(18, 4, 6, "#14181c")))) + ST(nsm(560, 1010, 1.35))
    return b + ST(T(560, 180, "I burned all twenty-five", 48)) + AP(.6, B(880, 600, "He never would wear it for me.", 44))


@still((34, 34), "in", "dust|")
def i_had_a_brother_once():
    b = lodge(.12, None, win=False, post=False) + ST(lampo(330, 830, 1.1)) + mv("still", mama(1120, 1120, 1.6, old=True, smile=True)) + ltable(1010)
    return b + ST(B(110, 170, "I had a brother once.", 50)) + ST(B(110, 310, "He ate all the potatoes.", 48)) + AP(.6, T(1180, 170, "I wasn't listening", 50))


@still((35, 35), "in", "dust|")
def ive_looked():
    b = lodge(.1, None, post=False) + ST(bedk(960, 1010, 1300, "#c9584a", True)) + ST(hand(760, 640, 1.25, 84, "#d19c78", "#3f6b5a")) + ST(hand(1010, 660, 1.2, 262, NS, "#8f3a4a"))
    return b + ST(B(110, 160, "Keep them close to the stove.", 48)) + AP(.55, B(110, 300, "There isn't anything else, I've looked.", 42))


# Chapter 6: The Bump --------------------------------------------------------------------
@still((36, 36), "in", "rain|rain|")
def youre_late():
    b = out(.05, "night", 560, None) + rect(0, 0, 420, 1080, "#33281f", E9) + rect(1500, 0, 420, 1080, "#33281f", E9) + rect(360, 900, 1200, 180, "#a59a8f", E9) + glow(960, 1000, 900, 500, .5)
    b += ST(at(960, 930, 1.75, path("M-100 0 Q-116 -210 -50 -246 H50 Q116 -210 100 0z", RD, E9) + line("M0 -236 V-10", "#7a1f1a", 9) + circ(0, -300, 60, "#1c1714", E9) + path("M-64 -300 Q-66 -376 0 -378 Q66 -376 64 -300 Q0 -326 -64 -300z", "#e6c060", K) + rect(-42, -332, 84, 24, "#fffaf0", 'rx="5" stroke="#14181c" stroke-width="5"') + circ(0, -388, 16, "#fffaf0", K)))
    return b + ST(T(110, 90, "a bump, low down", 50)) + AP(.6, B(1240, 300, "You're late.", 56))


@still((37, 37), "in", "dust|")
def side_by_side():
    b = lodge(.12, None, win=False, post=False) + ST(at(480, 960, 1.2, bedk(0, 0, 640, "#8f3a4a", False, "", 1, at(-230, -110, 1.1, circ(0, 0, 54, "#d19c78", E9) + path("M-56 -10 Q-60 -64 0 -64 Q60 -64 56 -10 Q30 -34 0 -34 Q-30 -34 -56 -10z", "#8f8a86", K) + line("M-30 6 q11 9 22 0 M10 6 q11 9 22 0", "#14181c", 6))))) + ST(at(1440, 960, 1.2, bedk(0, 0, 640, "#c9584a", True, "", 1, at(-230, -110, 1.1, circ(0, 0, 54, NS, E9) + path("M-56 -10 Q-60 -64 0 -64 Q60 -64 56 -10 Q30 -34 0 -34 Q-30 -34 -56 -10z", "#1c1714", K) + line("M-30 6 q11 9 22 0 M10 6 q11 9 22 0", "#14181c", 6) + line("M-84 -16 L-34 -44", "#e6b83a", 12)))))
    b += ST(nsm(950, 940, 1.35)) + ST(lampo(330, 520, .8)) + ST(line("M250 526 H410 M1500 650 H1820", "#59402a", 26))
    return b + ST(T(110, 90, "he wasn't any older", 50)) + AP(.55, T(1150, 90, "eleven knots", 54)) + AP(.65, bootx(1660, 640, .6))


@still((38, 38), "in", "rain|")
def one_a_night():
    b = out(.05, "night", 640, None) + rect(120, 780, 1680, 60, "#a59a8f", E9) + glow(960, 800, 1000, 400, .4) + "".join(ST(sitter(280 + i * 195, 790, .92, *SEAT[i], grass=False, frost=.25)) for i in range(7)) + ST(sitter(1645, 790, .92, "#3a6b9a", "#3fa59a", True, False, .1)) + ST(at(1500, 890, 1.2, path("M0 0 q60 -30 150 10 l-10 66 q-60 -30 -140 -14z", "#8f3a4a", E9)))
    return b + ST(T(110, 90, "one a night, for seven nights", 48)) + AP(.55, T(1390, 300, "Norbu", 54)) + AP(.75, T(1090, 1010, "my sleeve", 48))


@still((39, 39), "in", "rain|")
def waiting_for_them_to_wake_up():
    b = cavek(.04) + ST("".join(sitter(480 + i * 230, 860, 1, *SEAT[i]) for i in range(3))) + ST(yeti(1370, 960, 1.02, pose="hold", face=yhead(sad=True))) + ST(hatb(1370, 640, .55, "#5f8f6b"))
    return b + ST(T(110, 90, "He gave them hats. He gave them grass.", 44)) + AP(.55, B(110, 200, "I told it.", 54)) + AP(.75, T(700, 1020, "waiting for them to wake up", 46))


@still((40, 40), "in", "rain|")
def with_breakfast():
    b = lodge(.04, 1010, open_=True) + ST(at(560, 960, 1.35, figure(0, 0, 1, "#59708a", "#33281f", "#efc9b0", "#a5764a") + path("M-40 -336 Q0 -240 40 -336 L30 -262 l-12 28 l-8 -24 l-12 34 l-14 -34z", "#eef6fa", K), -14)) + ST(small(3, 1440, 930, 1.15)) + ST(small(1, 1610, 930, 1.15)) + mv("still", nyima(1190, 1130, 1.2, young=True))
    return b + ST(T(560, 180, "and after that they weren't dead", 46)) + AP(.6, B(1000, 260, "It's four hundred rupees with breakfast.", 38))


@still((41, 41), "in", "rain|rain|")
def he_kept_on_apologizing():
    b = out(.04, "storm", 780, None) + ST(carry(880, 1010, 1.1, "#e6a83a", "#7a4a2a", "#f0c9b5")) + ST(T(110, 90, "Alan Pickles, dentist, Leeds", 46))
    return b + ST(B(1270, 220, "I'm so sorry.", 50)) + AP(.4, B(1310, 370, "I'm so sorry.", 46)) + AP(.6, T(150, 620, "pat, pat, pat", 54)) + AP(.75, B(110, 960, "Thank you.", 52))


@still((42, 42), "in", "dust|")
def one_coil_of_hair():
    b = desk_(960, 480) + ST(at(900, 560, 1.6, rect(-300, -190, 600, 400, "#c9a24a", 'rx="50" stroke="#14181c" stroke-width="9"') + rect(-262, -154, 524, 326, "#59442f", 'rx="36" stroke="#14181c" stroke-width="6"') + "".join(ell(0, 6, 60 + i * 17, 38 + i * 13, "none", f'stroke="{("#a5502c", "#c96a3a", "#7a3820")[i % 3]}" stroke-width="13"') for i in range(8)) + rect(-14, 90, 28, 74, "#fffaf0", K))) + ST(hand(1560, 780, 1.2, 250, NS, "#6b2f3f"))
    return b + ST(T(110, 90, "wet goat, and juniper smoke", 48)) + AP(.6, T(110, 1010, "hair, one sample, goat", 48))


# Chapter 7: Deep and Shallow ------------------------------------------------------------
@still((43, 43), "in", "")
def he_never_leaves_a_mark():
    b = out(.04, "moon", 640, (1500, .7)) + path("M600 640 Q760 800 560 900 T700 1080 H1080 Q960 920 1080 820 T760 640z", "#2f5a8f", E9) + "".join(line(f"M{q} {r_} q50 -16 100 0", "#8fb0d9", 7) for q, r_ in ((690, 720), (700, 860), (760, 980), (840, 900), (640, 960))) + ST(yeti(860, 1000, .82)) + "".join(ell(q, r_, 90, 40, "#59687c", E9) for q, r_ in ((360, 900), (1260, 960), (1480, 860)))
    return b + ST(T(110, 90, "on the rocks, or down the stream", 48)) + AP(.6, T(980, 1030, "unless he had somebody on his back", 42))


@still((44, 44), "in", "")
def deep_and_shallow():
    def hole(x, h):
        return path(f"M{x - 170} 420 V{420 + h} Q{x} {470 + h} {x + 170} {420 + h} V420z", "#33507a", E9) + ell(x, 420, 170, 34, "#59779a", E9)
    b = rect(0, 0, 1920, 1080, "#a9cfe6") + rect(0, 420, 1920, 660, "#eef4f8", E9) + "".join(line(f"M0 {520 + i * 90} H1920", "#d3dfe8", 6) for i in range(6)) + hole(560, 430) + hole(1400, 150)
    b += ST(line("M560 860 V160", "#14181c", 92) + line("M560 860 V160", NS, 76) + line("M560 330 V60", "#6b2f3f", 100)) + ST(line("M1400 590 V160", "#14181c", 92) + line("M1400 590 V160", NS, 76) + line("M1400 330 V60", "#6b2f3f", 100))
    return b + ST(T(660, 200, "coming in", 52)) + ST(T(1500, 200, "going away", 52)) + AP(.6, T(660, 1000, "he'd put something down", 50))


@still((45, 45), "in", "rain|")
def that_was_your_photograph():
    b = out(.03, "dawn", 560, (1500, .6)) + ST(hut(300, 640, .7)) + ST(track(520, 640, 1050, 900, 5, .2, .5, rot=170)) + ST(fprint(1130, 900, .85, 6)) + ST(iceaxe(1330, 820, .8, 6)) + ST(small(1, 1640, 1030, 1.4)) + ST(camera_(1590, 780, .7)) + ST(nsm(700, 830, 1.05)) + ST(line("M790 640 L850 850", "#a5764a", 14) + path("M820 840 L880 830 L910 900 L820 910z", "#d9b85a", K))
    return b + ST(T(110, 90, "1994, a Dutchman with a good camera", 46)) + AP(.6, T(110, 1010, "it hadn't melted", 50)) + AP(.4, glow(1590, 770, 260, 200, .9))


@still((46, 46), "in", "rain|")
def like_a_bus():
    b = out(.04, "day", 560, (500, .7)) + ST(hut(1500, 700, .85)) + "".join(ST(track(x0, 620, 1340, 760, 7, .07, .15, rot=140)) for x0 in (180, 620, 980)) + ST(track(1880, 640, 1690, 760, 4, .08, .14)) + ST(carry(480, 1010, .82, "#5a8a8a", "#a57a3a", "#efc9b0", face=yhead(sad=True))) + "".join(ST(small(i, 900 + i * 125, 1040, .85) + camera_(900 + i * 125, 870, .26)) for i in (1, 3, 2))
    return b + ST(T(110, 90, "one a year, now one a month", 48)) + AP(.6, B(1130, 300, "Harrow's back. With a ruler.", 46))


@still((47, 47), "in", "")
def we_only_had_to_lose_somebody():
    b = lodge(.05, None, post=False, win=False) + ST(at(200, 190, 1, rect(0, 0, 900, 620, "#fffaf0", E9) + track(170, 90, 170, 470, 4, .32, .32, "#a9c0d4", "#7f9cb8") + track(600, 90, 600, 470, 4, .32, .32, "#3f5a80", "#23385a") + text(250, 330, "230 kg", 54, INK, BD) + text(680, 330, "300 kg", 54, "#c93a2f", BD) + text(70, 580, "out", 54, INK, IT) + text(560, 580, "in", 54, "#c93a2f", IT))) + mv("still", harrow(1500, 1110, 1.4, old=True))
    return b + ST(T(110, 90, "It's quite a simple thing, madam", 48)) + AP(.6, B(1030, 200, "We only had to lose somebody.", 46))


@still((48, 48), "in", "rain|")
def nyima_we_know():
    b = out(.05, "night", 600, None) + rect(960, 0, 960, 1080, "#7f756e", E9) + rect(1170, 170, 520, 910, "#ffcf7a", E9) + mv("still", pasang(1430, 1130, 1.4, side=-1)) + mv("still", nyima(520, 1130, 1.4, side=1))
    return b + ST(T(110, 90, "Serku, four hours in the dark", 48)) + AP(.45, B(1190, 210, "Nyima, we know.", 54)) + AP(.7, B(250, 340, "With his hat on.", 50))


# Chapter 8: Bait ------------------------------------------------------------------------
@still((49, 49), "in", "")
def about_as_long_as_a_man():
    b = out(.03, "moon", 520, (1380, .72)) + ST(at(1230, 720, 1, path("M-120 0 Q-100 -34 60 -30 L130 -10 L120 12 Q0 26 -120 0z", "#14181c") + circ(-140, -8, 24, "#14181c"))) + path("M0 1080 V520 Q180 430 420 560 Q560 660 600 1080z", "#33425f", E9) + ST(nsm(700, 1040, 1, False)) + ST(small(0, 830, 1050, 1)) + ST(small(2, 960, 1060, 1)) + ST(line("M720 850 Q770 900 820 860 Q890 910 950 870", "#e6b83a", 9))
    return b + ST(T(110, 90, "me and Pasang and her eldest", 48)) + AP(.6, T(1190, 850, "with a rifle underneath him", 46))


@still((50, 50), "in", "")
def he_knew_what_it_was():
    b = out(.03, "moon", 700, (420, .7)) + ST(yeti(1130, 1010, 1.2, True, "kneel", face=yhead(old=True, sad=True))) + ST(rifle(900, 850, 1.3, -14)) + ST(at(620, 1010, 1.4, path("M-150 0 Q-130 -60 60 -56 L170 -20 L160 4z", "#7a7448", E9) + circ(-176, -26, 46, "#c98f6b", E9) + path("M-220 -40 Q-216 -86 -170 -84 Q-130 -80 -134 -40z", "#59552f", K)))
    return b + ST(T(110, 90, "he looked at both ends of it", 48)) + AP(.6, T(1160, 200, "he looked at us", 52))


@still((51, 51), "in", "")
def so_hed_have_both_his_hands():
    b = out(.03, "moon", 760, (1530, .8)) + ST(carry(960, 1030, 1.2, "#7a7448", "#59552f", "#c98f6b", True, gun=True)) + path("M0 1080 V760 Q160 640 330 800 Q420 900 430 1080z", "#33425f", E9)
    return b + ST(T(110, 90, "He hung it round his neck", 50)) + AP(.55, T(1260, 960, "patting him", 54))


@still((52, 52), "in", "rain|")
def like_somebody_shutting_a_book():
    b = out(.05, "night", 620, None) + rect(1180, 0, 740, 1080, "#7f756e", E9) + rect(1560, 160, 260, 220, "#ffd98a", E9) + glow(1500, 600, 800, 600, .5) + rect(1040, 860, 880, 220, "#a59a8f", E9) + ST(at(1480, 880, 1.6, path("M-100 0 Q-116 -210 -50 -246 H50 Q116 -210 100 0z", "#7a7448", E9) + circ(0, -300, 60, "#c98f6b", E9) + path("M-64 -300 Q-66 -376 0 -378 Q66 -376 64 -300 Q0 -326 -64 -300z", "#59552f", K) + circ(-18, -292, 8, "#a9d5e6", K) + circ(18, -292, 8, "#a9d5e6", K))) + ST(at(1330, 1000, 1, bootx(0, 0, .62, "#6b4a2f", True, False)))
    b += ST(yeti(700, 1010, 1.12, True, "kneel", flip=True)) + ST(rifle(860, 700, .95, 68))
    return b + ST(T(110, 90, "with his tongue out, doing the laces", 44)) + AP(.6, T(110, 230, "It was quite a small noise.", 50)) + mv("appear:.6,.1", mv("flicker:.6", glow(980, 960, 220, 160, .9)))


@still((53, 53), "in", "rain|")
def till_it_broke():
    b = out(.04, "moon", 640, (420, .7)) + ST(hut(1500, 760, 1.15)) + mv("still", colborne(1180, 1110, 1.3, side=-1)) + ST(ladle(930, 660, 1.2, 72, True)) + ST(hand(700, 700, .9, 84, NS, "#6b2f3f")) + ST("".join(ell(900 - i * 90, 880 + i * 22, 14 + i % 3 * 6, 7, "#b52a22") for i in range(9)))
    return b + ST(T(110, 90, "Nobody had ever tied his shoes", 50)) + AP(.6, T(110, 1020, "with the left foot dragging", 46))


@still((54, 54), "in", "dust|")
def he_didnt_even_look():
    b = lodge(.05, None, open_=True) + ST(ybed(1350, 1000, 1)) + ST(nsm(560, 990, 1.25, False)) + ST(lampo(690, 880, .7))
    return b + ST(T(560, 180, "head down, and to the left", 50)) + AP(.6, T(1090, 640, "It came just to his chin.", 48))


@still((55, 55), "in", "rain|")
def somebody_elses_child():
    b = out(.04, "day", 700, (1400, .85)) + ST(at(620, 1010, 1.5, figure(0, 0, 1, "#4a3a5a", "#33281f", "#b57f5a", "#e6e2da") + path("M-50 -352 Q-56 -420 0 -422 Q56 -420 50 -352 Q0 -384 -50 -352z", "#d98a3a", K))) + ST(calf(780, 830, 1.05, True)) + ST(line("M520 610 Q640 700 760 700", "#59402a", 16))
    b += ST(rect(1370, 330, 170, 750, "#4a3222", E9) + "".join(line(f"M1380 {1030 - i * 78} h70", "#f0d9a8", 12) for i in range(9)))
    return b + ST(T(110, 90, "somebody else's child", 50)) + AP(.6, B(960, 180, "I had a brother once.", 50))


@still((56, 56), "in", "dust|")
def being_told_off():
    b = lodge(.06, None, post=False, win=False) + mv("still", at(1330, 640, 2, shag(0, 270, 300, 200, "#c9584a", 8, .02, 2) + yhead(True, True))) + mv("still", pasang(440, 1110, 1.45)) + ST(hand(1010, 600, .85, 84, "#b5794f", "#5a4a8f"))
    return b + ST(B(70, 160, "You silly old man.", 52)) + AP(.6, T(760, 1010, "he seemed to like being told off", 46))


# Chapter 9: Local Sense of Humor --------------------------------------------------------
@still((57, 57), "in", "dust|")
def they_can_see_the_tracks():
    b = lodge(.05, None) + "".join(ST(small(i, 560 + i * 150, 900 - (i % 2) * 24, .95)) for i in range(6)) + ST(ybed(760, 1050, .7, w=900)) + mv("still", harrow(1560, 1110, 1.35, old=True)) + ST(radio_(1270, 1010, .95))
    return b + ST(T(560, 180, "forty-one of us, trying not to tread on him", 40)) + AP(.55, B(1060, 280, "They can see the tracks.", 48))


@still((58, 58), "in", "rain|")
def what_if_there_were_a_hundred():
    b = out(.05, "moon", 640, None) + mv("still", tashi(520, 1110, 1.35, side=1)) + mv("still", colborne(1540, 1110, 1.35, side=-1, hat=False, shut=False)) + ST(wfoot(1070, 800, 1, 10, False)) + ST(hand(1190, 960, .75, 262, "#c98f6b", "#7a7448")) + ST(logs(880, 1040, 6, .9, 4)) + ST(ell(1665, 655, 26, 40, "#d9584a", K))
    return b + ST(B(110, 130, "What if there were a hundred?", 48)) + AP(.6, T(1190, 200, "twenty-six pairs", 52))


@still((59, 59), "in", "")
def we_walked():
    b = out(.03, "moon", 540, (330, .6)) + ST(hut(1000, 740, 1.1)) + ST("".join(fprint(740 + i * 60, 400 - (i % 2) * 20, .13, 90, "#4a62a0", "#33467a") for i in range(9))) + "".join(ST(track(x0, y0, x1, 1040, 9, .1, .3, "#4a62a0", "#33467a", r_)) for x0, y0, x1, r_ in ((200, 620, 120, 180), (460, 600, 560, 170), (1500, 600, 1240, 200), (1800, 620, 1800, 180)))
    b += "".join(ST(small(i, x, y, s) + at(x - 30 * s, y + 6, .28 * s, wfoot(0, 0, 1, 90)) + at(x + 40 * s, y + 6, .28 * s, wfoot(0, 0, 1, 90))) for i, x, y, s in ((0, 360, 900, 1), (5, 700, 990, 1.1), (3, 1420, 960, 1.1), (6, 1650, 860, .95))) + ST(at(1330, 420, .8, small(2, 0, 0, 1), 24))
    return b + ST(T(110, 90, "up one side of the roof and down the other", 42)) + AP(.6, T(1530, 330, "that was Tashi", 50))


@still((60, 60), "in", "rain|")
def its_a_hoax():
    b = out(.04, "dawn", 640, None) + ST(heli(1500, 220, 1.1)) + "".join(ST(track(x0, 640, x1, 1060, 7, .1, .26)) for x0, x1 in ((150, 60), (1180, 1240), (1780, 1860))) + mv("still", harrow(620, 1110, 1.4, old=True, side=1)) + ST(radio_(930, 900, .9)) + "".join(ST(wfoot(1160 + i * 150, 930, .62, 0, True, i % 2 == 0)) for i in range(5))
    return b + ST(B(100, 130, "I'm afraid that it's a hoax.", 48)) + AP(.6, B(780, 420, "It's a local sense of humor.", 48))


@still((61, 61), "in", "dust|")
def there_will_be_a_bed_ready():
    b = lodge(.05, 1130) + ST(calf(1480, 980, 1.25)) + ST(at(620, 1000, 1.45, figure(0, 0, 1, "#4a3a5a", "#33281f", "#b57f5a", "#e6e2da") + path("M-50 -352 Q-56 -420 0 -422 Q56 -420 50 -352 Q0 -384 -50 -352z", "#d98a3a", K))) + ST(potatoes(900, 1010, .8, 5))
    return b + ST(T(560, 180, "So he thinks that's what you do.", 48)) + AP(.65, B(560, 240, "I wish I'd listened.", 48))


# Chapter 10: Sixty-Eight ----------------------------------------------------------------
@still((62, 62), "in", "dust|")
def every_november():
    b = lodge(.04, None, open_=True) + mv("still", gernot(860, 1110, 1.3, old=True)) + mv("still", colborne(1450, 1110, 1.4, side=-1, old=True)) + ST(line("M1110 420 H1300", "#59402a", 22) + ladle(1160, 700, .9, 0)) + ST(bedk(560, 1040, 300, "#c9584a", True))
    return b + ST(T(560, 180, "he ate all of the potatoes", 50)) + AP(.6, T(1060, 300, "a new ladle on the hook", 46))


@still((63, 63), "in", "dust|")
def most_likely_a_dentist():
    b = lodge(.04, None, post=False, win=False) + ST(at(130, 180, 1, rect(0, 0, 620, 700, "#a5764a", E9) + "".join(text(50, 90 + i * 84, n, 50, "#fff3d6", BD) for i, n in enumerate(("1  NYIMA", "2  Gernot", "3  Lyon", "4  Lyon", "5  Pickles", "..", "34"))))) + mv("still", pickles(1450, 1110, 1.4)) + ST(wfoot(1010, 760, 1.3, 14))
    return b + ST(T(110, 90, "thirty-four names", 50)) + AP(.55, B(860, 180, "Leave it. It's traditional.", 48))


@still((64, 64), "in", "")
def which_way_the_toes_were_pointing():
    b = out(.03, "moon", 480, (1430, .6)) + ST(track(1350, 500, 560, 860, 9, .16, .4, "#4a62a0", "#33467a", 215, True)) + ST(hut(300, 900, .95)) + path("M1240 1080 Q1300 760 1560 760 Q1840 780 1920 1000 V1080z", "#33425f", E9) + ST(hand(1010, 960, 1.05, 250, HOST[0], HOST[1]))
    return b + ST(T(110, 90, "only to the wrist", 50)) + AP(.6, T(1090, 640, "and there wasn't any other line", 44))


@still((65, 65), "in", "dust|")
def one_finger():
    b = lodge(.08, None) + ST(ybed(1370, 1000, 1)) + ST(at(520, 1040, 1.1, logs(0, 0, 24, .8, 6) + axek(-160, -170, .72, 4))) + ST(nsm(1330, 850, 1.05, False)) + mv("rise:60,4", at(1010, 740, .8, text(0, 0, "z", 60, CREAM, IT)))
    return b + ST(T(560, 180, "sixty-eight", 58)) + AP(.6, T(560, 330, "some of the quilt left over now", 46))


@still((66, 66), "in", "rain|")
def it_should_be_kept_up():
    b = lodge(.06, None, win=False) + ST(at(1000, 160, 1, line("M-120 0 H120", "#59402a", 26) + shag(0, 330, 190, 330, FUR, 30, .09, 5) + limb("M-130 170 Q-210 330 -180 520 M130 170 Q210 330 180 520", FUR, 66))) + ST(book(1290, 300, ("Oct  G. + C.", "Dec  Lyon", "*Mar  me"), .82, 3, "ROTA", 640, 60)) + ST(bootx(620, 1030, .95))
    return b + ST(T(560, 90, "we take it in turns to wear it", 46)) + AP(.6, T(1090, 1010, "and we do know about your boots", 46))
