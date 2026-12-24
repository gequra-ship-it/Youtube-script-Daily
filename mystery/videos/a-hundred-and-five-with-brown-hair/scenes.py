# Scenes for a hundred and five with brown hair: one picture per paragraph.

VH = ("#e8c0a0", "#8f999e")
VW = ("#e8c0a0", "#5f7a8a")
HH = ("#c79a80", "#4a5564")


# ---------------------------------------------------------------- Born in 1965
@still((1, 1), "in", "")
def it_was_2001_over_the_wall():
    b = lane(.02) + ST(rect(-60, 700, 1160, 460, "#e6dfcc", E9)) + ST(vla(560, 1010, 1.2, mask=False)) + ST(rect(-60, 900, 1160, 260, "#e6dfcc", E9) + "".join(line(f"M{i * 150} 900 V1130", "#c9c0a8", 6) for i in range(8)))
    return b + ST(T(110, 90, "born in 1965, and a hundred and five years old", 48)) + AP(.6, T(860, 1012, "She looked over a wall, and it was 2001.", 50))


@still((2, 2), "in", "")
def what_was_your_kitchen_like():
    b = buffet(.02) + ST(vla(620, 1080, 1.25, old=True)) + ST(tab()) + ST(bisc(1180, 960, 1.0) + cup(880, 960, 1.0) + cup(1500, 970, 1.0))
    return b + ST(T(110, 90, "a station buffet, May 2019", 54)) + AP(.6, B(860, 170, "What was your kitchen like, when you were five?", 42))


@still((3, 3), "in", "")
def in_the_photograph_she_was_masked():
    b = desk_(960, 460) + ST(rect(380, 210, 1160, 700, "#dfe6d9", E9) + rect(430, 330, 400, 500, "#a5b5b9", E9) + clip('<rect x="436" y="336" width="388" height="488"/>', vla(630, 830, .95, mask=True) + rect(500, 700, 260, 80, "#fbf6e8", E9) + text(524, 756, "HORNIK", 52, INK, BD)) + text(880, 300, "IDENTITY CARD", 58, INK, BD) + text(880, 430, "Vlasta Hornik", 52, INK, IT) + text(880, 540, "BORN 4 APR 1965", 50, INK, BD) + text(880, 640, "ISSUED 2069", 50, INK, BD) + circ(1360, 780, 90, "none", f'stroke="{RD}" stroke-width="10" opacity=".7"') + text(1290, 796, "VELIN", 44, RD, BD))
    return b + ST(T(110, 90, "a proper one, with a stamp and a photograph", 50)) + AP(.6, T(860, 1012, "They all were, she said.", 56))


@still((4, 4), "in", "")
def we_used_to_boo_the_pipe():
    pr = lambda x, h, pipe: who(x, 200, .85, "#c9c9c4", h, "part", "#59595c", ICE, 1 if x < 0 else -1, glasses="#14181c", over=collar("#e6e6e2", "#33333a") + (line("M20 -266 L90 -250", "#33261d", 18) + rect(80, -290, 44, 50, "#33261d", K) + "".join(ell(110 + i * 14, -330 - i * 40, 24, 16, "#f0f0ec", 'opacity=".7"') for i in range(3)) if pipe else ""))
    b = wall("#59503f", .15) + ST(tvv(960, 560, 1.25, pr(-190, "#8a8a86", False) + pr(170, "#59595a", True) + rect(-380, 130, 760, 120, "#7a7a76", E9) + path("M-40 130 V60 Q-10 40 30 60 V130z", "#e6eef0", E9)))
    return b + ST(T(110, 90, "every year the same film, from 1961", 52)) + AP(.6, T(860, 1030, "We used to boo the pipe.", 58))


@still((5, 5), "in", "")
def next_door_to_the_filters():
    b = velin(.12, "#b5c4c4") + ST(tins(100, 1820, 900, 26))
    return b + ST(T(110, 90, "Velin: one street, one church, and the Works", 50)) + AP(.6, T(860, 200, "You'd want to be next door to the filters.", 48))


@still((6, 6), "in", "")
def he_was_telling_the_pump():
    b = velin(.4, "#a5a59f", False) + ST(at(1180, 1010, 1.3, rect(-40, -330, 80, 330, "#4a6b5f", E9) + circ(0, -350, 50, "#4a6b5f", E9) + path("M-40 -250 Q-110 -250 -110 -190", "none", 'stroke="#4a6b5f" stroke-width="26"') + line("M40 -300 Q140 -290 150 -160", "#33483f", 20))) + ST(folk(1, 640, 1110, 1.25, mask=False))
    return b + ST(T(110, 90, "October of 1961", 56)) + AP(.6, B(110, 210, "And the day before that, I had an egg.", 48))


@still((7, 7), "in", "")
def every_day_youd_ever_had():
    b = rect(0, 0, 1920, 1080, "#8f9499") + ST(folk(1, 960, 1130, 1.35, mask=False)) + ST("".join(at(150 + (i % 7) * 270, 260 + (i // 7) * 250 + (i % 2) * 40, .8, rect(-90, -70, 180, 140, "#fbf6e8", K) + (circ(0, 0, 34, ("#c94a35", "#4f7fae", "#e6c04a", "#4f9a6b")[i % 4], K) if i % 3 else path("M-50 40 L0 -40 L50 40z", "#a5806a", K)), (i * 7) % 15 - 7) for i in range(14) if i not in (3, 9, 10, 11))) + mv("bob:14,6", fog(700, 280, .5, "#d9dde0"))
    return b + ST(T(110, 90, "every button", 56)) + AP(.6, T(860, 1012, "He lasted four days.", 62))


@still((8, 8), "in", "")
def it_makes_a_little_click():
    b = backk(.04) + ST(gasm(1052, 440, .9) + gasm(1052, 690, .6)) + ST(vla(330, 1110, 1.2, side=1)) + ST(rect(560, 900, 560, 260, "#a5744a", E9)) + ST(sugar(840, 910, 1.4))
    return b + ST(T(110, 90, "twenty minutes, twice a day, to eat and to wash", 48)) + AP(.6, T(860, 1012, "Like that. It makes a little click.", 54))


@still((9, 9), "in", "")
def new_filter_new_year():
    b = velin(.2, "#b5b59f") + ST(gate("2066", 960, 900, .85)) + ST(benda(960, 820, .62) + rect(840, 800, 240, 140, "#a5744a", E9)) + ST("".join(folk(i, 120 + i * 240, 1130 + (i % 2) * 20, .72) for i in range(8)))
    return b + ST(T(110, 90, "New filter, new year.", 60)) + AP(.6, T(860, 200, "Everybody clapped.", 58))


# ---------------------------------------------------------------- Three Hundred and Twelve Grams
@still((10, 10), "in", "")
def she_had_the_fourth_stool():
    b = works(.04) + ST(vla(560, 1060, 1.2, mask=True)) + ST(bench()) + ST(scalek(1200, 960, 1.15)) + ST(lampo(1640, 900, .9, .5))
    return b + ST(T(110, 90, "four hundred in a shift, for eighty-one years", 50)) + AP(.6, T(860, 1030, "three hundred and twelve grams", 56))


@still((11, 11), "in", "")
def going_to_sweep_the_sky_clean():
    b = velin(.1, "#a5a98f", False) + ST("".join(swp(560 + i * 460, 960, 1.05) for i in range(3))) + ST(rect(160, 660, 260, 330, "#fbf6e8", E9) + path("M190 900 A100 100 0 0 1 390 900z", "#dfe6e2", E9) + line("M290 900 L350 820", RD, 12) + text(196, 730, "TODAY", 56, INK, BD))
    return b + ST(T(110, 90, "They called them the Sweepers.", 56)) + AP(.6, T(860, 1012, "paid for out of the town's wages", 52))


@still((12, 12), "in", "")
def it_was_only_her_handwriting():
    b = works(.1) + ST(vla(420, 1080, 1.15, mask=True)) + ST(bench()) + ST(at(860, 940, 1, path("M-110 0 Q-140 -160 -60 -210 H60 Q140 -160 110 0z", "#a59a80", E9) + line("M-60 -206 Q0 -180 60 -206", INK, 9))) + ST(sheetk(1100, 330, ["Bag 1   11 kg", "Bag 2   11 kg", "Bag 3   11 kg"], 1.0, 3, 660, "GRAY TAKEN OUT", 54))
    return b + ST(T(110, 90, "They all weighed the same as an empty bag.", 50)) + AP(.6, T(860, 1030, "It was only her handwriting.", 56))


@still((13, 13), "in", "")
def they_were_all_so_brown():
    b = mine(.02) + ST(who(420, 1120, 1.15, "#b5774a", "#33261d", "part", "#dfe6e2", GOLD, 1, over=collar("#fffaf0", "#33566b"), smile=True) + who(1480, 1120, 1.15, "#bd8050", "#c98a3a", "curly", "#c9587a", GOLD, -1, over=path("M-54 -210 Q0 -150 54 -210", "none", E9), smile=True)) + ST(vla(960, 1130, 1.0, mask=True))
    return b + ST(T(110, 90, "Lower Velin, with streets and electric light", 50)) + AP(.6, T(860, 200, "I thought it was the lamps.", 56))


@still((14, 14), "in", "")
def straight_out_of_the_back():
    b = buffet(.03) + ST(tab()) + ST(at(900, 640, 1.2, tin_())) + ST(mv("drift:40,0", "".join(ell(420 + i * 90, 590 + (i % 2) * 24, 80, 30, "#f0f2f2", 'opacity=".65"') for i in range(4)) + "".join(ell(1060 + i * 100, 590 + (i % 2) * 24, 90, 34, "#f0f2f2", 'opacity=".65"') for i in range(5)))) + ST(hand(880, 660, .9, -20, *VH))
    return b + ST(T(110, 90, "They were the cheap ones.", 56)) + AP(.6, T(860, 1012, "And there was a siren at six.", 56))


@still((15, 15), "in", "snow|")
def a_winter_once_in_eight_years():
    b = velin(.08, "#a5b0b9", True, 0, True) + ST("".join(folk(i, 260 + i * 460, 1120, 1.0) for i in range(4))) + ST(circ(490, 850, 40, "#ffffff", E9) + circ(950, 840, 40, "#ffffff", E9))
    return b + ST(T(110, 90, "They'd run out in their masks and try to eat it.", 48)) + AP(.6, T(860, 200, "about once in eight years", 56))


@still((16, 16), "in", "")
def have_we_just_done_this():
    b = works(.06) + ST(dusek(1300, 1060, 1.25)) + ST(vla(480, 1080, 1.15, mask=True)) + ST(bench(900)) + ST(at(1620, 960, 1, line("M0 -560 V60", "#8a6038", 26) + path("M-90 40 H90 L120 160 H-120z", "#d9b56a", E9)))
    return b + ST(B(860, 180, "Is it me, or have we just done this?", 48)) + AP(.6, T(110, 90, "2068", 70))


@still((17, 17), "in", "")
def seven_grams_of_a_brick():
    b = works(.06) + ST(bench()) + ST(scalek(760, 990, 1.5, "319 g", "OLD")) + ST(at(1420, 980, 1, rect(-240, -200, 480, 210, "#a5744a", E9) + "".join(at(-170 + (i % 5) * 85, -200 - (i // 5) * 60, .62, tin_()) for i in range(10)) + rect(-240, -130, 480, 140, "#b58450", E9)))
    return b + ST(T(110, 90, "That's the poison, I thought.", 54)) + AP(.6, T(860, 200, "But I'd blown smoke through those.", 52))


@still((18, 18), "in", "")
def the_light_one_was_a_baby():
    b = works(.06) + ST(bench()) + ST(scalek(560, 980, 1.35, "314 g", "BABY")) + ST(scalek(1340, 980, 1.35, "330 g", "KRAL"))
    return b + ST(T(110, 90, "the same air, for the same number of days", 50)) + AP(.6, T(860, 200, "I didn't know what I was writing.", 54))


@still((19, 19), "in", "")
def all_of_it_was_on_her_side():
    b = desk_(960, 460) + ST(turned(960, 480, 1.35)) + ST(hand(460, 830, .75, 60, *VH))
    return b + ST(T(110, 90, "If there's dirt in the air, where will it be?", 50)) + AP(.6, T(860, 1012, "It was on the side next to her mouth.", 52))


# ---------------------------------------------------------------- The Wrong Way Round
@still((20, 20), "in", "")
def it_was_a_size_two():
    b = backk(.06) + ST(gasm(1052, 420, .95)) + ST(gasm(1052, 680, .62)) + ST(vla(420, 1110, 1.25))
    return b + ST(T(110, 90, "There was a lower hook.", 58)) + AP(.6, T(860, 1012, "It'd fit a child.", 62))


@still((21, 21), "in", "")
def you_dont_chew_a_sample():
    b = desk_(960, 460) + ST(gasm(900, 640, 2.2)) + ST(path("M1060 356 q30 -26 56 6 q30 -26 56 4", "none", f'stroke="{RD}" stroke-width="12" stroke-linecap="round"')) + ST(hand(1420, 760, .95, -60, *VW))
    return b + ST(T(110, 90, "The strap was worn through.", 56)) + AP(.6, T(860, 1012, "You don't chew a sample.", 60))


@still((22, 22), "in", "")
def she_put_it_on_backward():
    b = rect(0, 0, 1920, 1080, "#a5b9b0") + "".join(line(f"M0 {i * 120} H1920", "#8fa59b", 6) for i in range(7)) + "".join(line(f"M{i * 120} 0 V760", "#8fa59b", 6) for i in range(17)) + rect(0, 760, 1920, 320, "#7a8a82", E9) + ST(rect(1360, 160, 380, 700, "#8a6a4a", E9) + rect(1390, 470, 60, 40, "#c9d3d6", K)) + ST(vla(720, 1110, 1.35, mask=True)) + ST(at(1180, 1000, 1.2, tin_(tape="KRAL")))
    return b + ST(T(110, 90, "the only door that locked", 56)) + AP(.6, T(860, 1030, "She wanted to see how it would come off.", 50))


@still((23, 23), "in", "")
def this_animal_was_a_gymnast():
    b = rect(0, 0, 1920, 1080, "#f0d49a") + glow(960, 420, 1100, 700, .7) + ST(rect(180, 160, 340, 420, "#a9d4e8", E9) + line("M350 160 V580", "#fbf6e8", 16)) + ST(who(1240, 980, 1.25, "#e3b08c", "#6b4a2c", "part", "#f4f1ea", GOLD, -1, beard="moustache", smile=True, over=path("M-54 -210 L0 -140 L54 -210", "none", E9) + line("M-60 -200 L-80 200 M60 -200 L80 200", "#7a4a26", 18))) + ST(rect(-60, 860, 2040, 300, "#fbf6e8", E9)) + ST(goose(660, 940, 1.15))
    return b + ST(B(110, 200 - 140, "Don't laugh, Marta. This animal was a gymnast.", 48)) + AP(.6, T(860, 1030, "I'd never seen that man in my life.", 52))


@still((24, 24), "in", "")
def whose():
    b = rect(0, 0, 1920, 1080, "#c4d0cc") + rect(0, 800, 1920, 280, "#8a9a94", E9) + ST(line("M0 230 Q960 300 1920 230", INK, 9) + "".join(rect(120 + i * 260, 250 + abs(i - 3) * -8, 190, 260, ("#ffffff", "#e6eef4", "#f4e6d9")[i % 3], E9) for i in range(7))) + ST(vla(480, 1110, 1.2, mask=True)) + ST(kral(1380, 1110, 1.25, mask=True))
    return b + ST(T(110, 90, "Vlasta asked about her husband.", 54)) + AP(.6, B(1240, 352, "Whose?", 64))


@still((25, 25), "in", "")
def what_was_in_your_own_head():
    b = desk_(960, 460) + ST(vla(520, 1110, 1.35, side=1)) + ST(turned(1360, 560, .95, True, False, False)) + ST(mv("drift:50,0", "".join(ell(760 + i * 70, 640 - (i % 2) * 20, 60, 22, "#e6eaec", 'opacity=".6"') for i in range(4))))
    return b + ST(T(110, 90, "a charcoal that would soak up remembering", 50)) + AP(.6, T(860, 1012, "It caught what was in your own head.", 52))


@still((26, 26), "in", "")
def four_new_years_and_the_same_baby():
    b = desk_(960, 460) + ST("".join(at(330 + i * 400, 460, 1, rect(-170, -220, 340, 400, "#fbf6e8", E9) + rect(-150, -200, 300, 270, "#a9b5a5", K) + path("M-90 40 Q-90 -40 0 -40 H90 V-60 H110 V20 Q80 60 -60 50z", "#33566b", E9) + circ(-50, 66, 20, "#33383c", K) + circ(50, 66, 20, "#33383c", K) + circ(20, -60, 30, "#efcbb0", E9) + text(-90, 146, str(2041 + i), 64, INK, BD), (-3, 2, -2, 4)[i]) for i in range(4))) + ST(at(560, 900, 1.2, tin_()) + path("M760 940 Q900 840 1060 940z", "#d9b56a", E9))
    return b + ST(T(110, 90, "and I put in sawdust", 58)) + AP(.6, T(1000, 1012, "It can come and get me.", 56))


# ---------------------------------------------------------------- New People
@still((27, 27), "in", "")
def they_will_breathe_for_us():
    b = wall("#a59a80", .06) + ST(rect(560, 130, 800, 830, "#f0e2bd", E9) + rect(600, 170, 720, 560, "#a9d4e8", E9) + clip('<rect x="606" y="176" width="708" height="548"/>', path("M600 600 Q960 520 1320 600 V740 H600z", "#7ab565") + at(960, 780, .95, "") + who(960, 760, .95, "#efcbb0", "#e0b04a", "long", "#c94a35", GOLD, 1) + ell(960, 482, 24, 30, "#7a2f2a", K)) + text(630, 850, "THEY WILL BREATHE", 66, INK, BD) + text(790, 930, "FOR US", 74, RD, BD))
    return b + ST(T(60, 90, "They were going to mend people.", 48)) + AP(.6, T(1400, 1030, "By 2080, it said.", 48))


@still((28, 28), "in", "")
def pigeons_fat_as_butter():
    pg = lambda x, y, s, f=1: at(x, y, s, f'<g transform="scale({f} 1)">' + path("M-150 0 Q-170 -160 0 -170 Q120 -170 230 -60 L130 -10 Q0 40 -150 0z", "#8a94a5", E9) + circ(-120, -190, 56, "#5f7a8a", E9) + path("M-170 -190 l-40 14 l40 12z", "#e6a53a", K) + circ(-132, -200, 9, "#c94a35", K) + path("M-20 -120 Q80 -130 150 -60 Q60 -20 -20 -60z", "#6b7588", E9) + line("M-30 10 V50 M20 10 V50", "#c9674a", 11) + "</g>")
    b = velin(.25, "#a59a80", False) + ST(pg(420, 980, 1.3)) + ST(at(1040, 1010, 1.2, path("M-170 0 Q-170 -130 0 -130 Q160 -130 170 0z", "#4a4038", E9) + circ(-166, -20, 18, "#e6a5a0", K) + line("M-120 0 l-30 30 M-90 4 l-14 34", "#e6a5a0", 14))) + ST(at(1560, 1010, 1.2, path("M-150 0 Q-150 -140 20 -150 Q170 -140 170 0z", "#7a5a40", E9) + "".join(line(f"M{-60 + i * 24} {-120 - abs(4 - i) * -6} l{-10 + i * 4} -50", "#33261d", 10) for i in range(9)) + path("M-150 -10 Q-200 -50 -210 -10 Q-190 20 -140 0z", "#c9a585", E9) + circ(-210, -12, 11, INK) + circ(-150, -44, 8, INK)))
    return b + ST(T(110, 90, "Some things had lived through it.", 54)) + AP(.6, T(860, 200, "fights about who'd be a pigeon", 54))


@still((29, 29), "in", "")
def a_specimen_had_got_out():
    b = velin(.3, "#8a8070") + ST(truck(1320, 980, 1.2, "#59633f", False)) + ST(serg(480, 1110, 1.25, mask=True)) + ST(sheetk(700, 560, ["Female.", "About so high.", "Barefoot."], .82, -4, 560, "SPECIMEN", 56))
    return b + ST(T(110, 90, "A boiler had gone up in the garden.", 54)) + AP(.6, T(860, 200, "the most important thing in the valley", 52))


@still((30, 30), "in", "")
def will_we_get_a_biscuit_after():
    b = rect(0, 0, 1920, 1080, "#59633f") + "".join(rect(i * 320, 0, 26, 760, "#4a5438") for i in range(7)) + rect(0, 760, 1920, 320, "#3f4732", E9) + ST(mil(0, 260, 1110, 1.05) + mil(1, 1660, 1110, 1.05)) + ST(tomas(1180, 1110, 1.2, mask=True)) + ST(vla(700, 1110, 1.2, mask=True)) + ST(rect(560, 980, 300, 160, "#a5744a", E9)) + ST(gasm(860, 960, .5))
    return b + ST(B(1000, 210, "Will we get a biscuit after?", 50)) + AP(.6, T(110, 90, "twenty of us, for a girl with no shoes on", 50))


@still((31, 31), "in", "")
def leave_your_masks_on_the_bench():
    b = rect(0, 0, 1920, 1080, "#c9c4b5") + rect(0, 800, 1920, 280, "#a59f90", E9) + ST(rect(240, 160, 420, 660, "#7a8288", E9) + "".join(circ(270 + (i % 2) * 360, 200 + (i // 2) * 190, 14, "#59636b", K) for i in range(8)) + circ(450, 480, 50, "none", 'stroke="#33383c" stroke-width="18"')) + ST(who(960, 1040, 1.25, "#e8c0a0", "#59504a", "part", "#f4f6f4", GOLD, 1, over=collar("#dfe8ee", "#33566b") + ell(20, -252, 9, 6, "#ffd34f"))) + ST(rect(1260, 760, 720, 60, "#8a6038", E9) + rect(1300, 820, 40, 300, "#6b4a2c", E9)) + ST("".join(gasm(1370 + i * 210, 680, .72) for i in range(3)))
    return b + ST(B(740, 180, "You won't need them in here.", 52)) + AP(.6, T(110, 90, "Nobody moved.", 60))


@still((32, 32), "in", "")
def the_best_ceiling():
    b = garden(0) + ST(vla(960, 1110, 1.3, smile=False)) + ST(mil(0, 330, 1130, 1.0, mask=False) + mil(1, 1600, 1130, 1.0, mask=False))
    return b + ST(T(110, 90, "It was only the wind.", 58)) + AP(.6, T(860, 200, "It was blue. It went all the way over.", 52))


@still((33, 33), "in", "")
def nobody_is_to_touch_the_face():
    b = garden(.02) + ST(benda(620, 1110, 1.35, side=1)) + ST(rect(1240, 420, 520, 380, "#4a4f55", E9) + rect(1280, 460, 440, 340, "#23282c", E9) + birch(1330, 460, 800, 30) + birch(1600, 460, 800, 36))
    return b + ST(B(110, 60, "I want her alive. Or I'd want all of her.", 48)) + AP(.6, T(860, 1012, "And he looked at his shoes.", 56))


# ---------------------------------------------------------------- Somebody Else's Sky
@still((34, 34), "in", "")
def there_isnt_a_roof():
    b = garden(0) + ST(line("M300 420 L1300 270", "#ffffff", 16) + at(1340, 262, .6, path("M-90 10 Q0 -30 90 -10 L110 -50 L130 -12 Q100 20 -90 20z", "#ffffff", K))) + ST(cam3(1330, 1000, 1.25)) + ST(lesk(1640, 1110, 1.1, side=-1)) + ST(vla(480, 1110, 1.25))
    return b + ST(T(110, 90, "How do they do that?", 56)) + AP(.6, B(960, 470 - 340 + 60, "Miss Hornik, there isn't a roof.", 50))


@still((35, 35), "in", "")
def all_day():
    b = lane(0) + ST(tract(1000, 880, 1.15)) + ST(rect(-60, 950, 2040, 200, "#e6dfcc", E9) + "".join(line(f"M{i * 150} 950 V1100", "#c9c0a8", 6) for i in range(14)))
    return b + ST(T(110, 90, "She asked him what year it was.", 54)) + AP(.6, B(960, 200, "2001. All day.", 64))


@still((36, 36), "in", "")
def unsafe_ground():
    b = lane(.02, False) + ST(pavol(480, 1110, 1.25, side=1)) + ST(rect(1000, 330, 640, 420, "#ffe06a", E9) + line("M1080 750 V1010 M1560 750 V1010", "#59503f", 26) + circ(1320, 450, 62, "#fbf6e8", E9) + circ(1298, 446, 15, INK) + circ(1342, 446, 15, INK) + rect(1290, 500, 60, 34, "#fbf6e8", K) + text(1036, 610, "FORMER CHEMICAL", 56, INK, BD) + text(1036, 690, "WORKS. KEEP OUT", 56, INK, BD))
    return b + ST(T(110, 90, "half a cheese sandwich", 56)) + AP(.6, T(860, 200, "You'd hear a brass band, some nights.", 52))


@still((37, 37), "in", "")
def thirty_six_winters():
    b = desk_(960, 460) + ST("".join(at(260 + (i % 12) * 128, 330 + (i // 12) * 170, .62, circ(0, 30, 62, "#ffffff", E9) + circ(0, -58, 42, "#ffffff", E9) + circ(-13, -66, 6, INK) + circ(13, -66, 6, INK) if i < 13 else circ(0, 30, 62, "none", 'stroke="#c9b08a" stroke-width="7" stroke-dasharray="14 12"') + circ(0, -58, 42, "none", 'stroke="#c9b08a" stroke-width="7" stroke-dasharray="14 12"')) for i in range(36)))
    return b + ST(T(110, 90, "I could count thirteen.", 58)) + AP(.6, T(860, 1012, "You've seen thirty-six.", 60))


@still((38, 38), "in", "")
def nobody_else_is_there():
    b = desk_(960, 460) + ST(sheetk(420, 190, ["1961 to 1976   once a year", "1977 to 1986   twice", "from 1987      four times", "by the end     eight", "", "1961 + 109 = 2070"], 1.05, -1, 1080, "", 60))
    return b + ST(T(110, 90, "It's quite correct.", 58)) + AP(.6, T(860, 1012, "It's only that nobody else is there.", 54))


@still((39, 39), "in", "")
def she_got_down_off_the_bucket():
    b = garden(.02) + ST(at(480, 980, 1.6, path("M-100 -160 H100 L76 0 H-76z", "#8a949a", E9) + ell(0, 0, 76, 14, "#6b757c", E9))) + ST(vla(1000, 1110, 1.25)) + ST(at(1440, 1080, 1, rect(-150, -220, 300, 230, "#a5744a", E9) + "".join(at(-90 + i * 60, -220, .6, tin_()) for i in range(4)) + rect(-150, -150, 300, 160, "#b58450", E9)))
    return b + ST(T(110, 90, "Why didn't she just climb over?", 54)) + AP(.6, T(860, 200, "They were only boys.", 58))


# ---------------------------------------------------------------- The Wood
@still((40, 40), "in", "")
def they_were_blowing_it_down():
    b = wood(.02, .35, True) + mv("bob:16,5", "".join(ell(470 + i * 520, 420, 130, 80, "#c4c9cc", 'opacity=".6" filter="url(#b16)"') for i in range(3))) + ST("".join(mil(i, 260 + i * 460, 1130, .95, rim=ICE) for i in range(4)))
    return b + ST(T(110, 90, "They weren't sucking anything up.", 54)) + AP(.6, T(860, 200, "They were blowing it down.", 58))


@still((41, 41), "in", "")
def it_crunched_like_snow():
    b = wood(.02, .55) + ST(tins(-40, 1960, 700, 70, 9)) + ST(hand(960, 760, .95, 190, "#e8c0a0", "#5f7a8a"))
    return b + ST(T(110, 90, "They'd never burned the old ones.", 54)) + AP(.6, T(860, 1012, "It crunched like snow.", 60))


@still((42, 42), "in", "")
def no_hang_on():
    b = wood(.04, .75) + ST(tomas(560, 1110, 1.2, mask=True, rim=ICE)) + ST(mil(0, 180, 1130, .9, rim=ICE)) + mv("bob:12,7", big(1480, 1080, .82, .55))
    return b + ST(B(110, 180, "There's a lady here. No, hang on.", 50)) + AP(.6, T(860, 90, "It's bigger than that.", 60))


@still((43, 43), "in", "")
def as_if_it_had_a_child_on_it():
    b = wood(.02, .4) + mv("bob:12,7", big(960, 1040, .88, .95)) + ST("".join(mil(i, 200 + i * 230 + (i > 1) * 820, 1120, .72, rim=ICE, shut=True) for i in range(4)))
    return b + ST(T(110, 90, "It didn't have any edges.", 56)) + AP(.6, T(1100, 90, "It had got shoulders.", 50))


@still((44, 44), "in", "")
def it_said_marta():
    b = wood(.02, .4) + mv("bob:12,7", at(1300, 1060, 1, f'<g transform="rotate(-10)">{big(0, 0, .9, .95, False)}</g>')) + mv("pulse:.3,4", circ(1250, 560, 60, "#3f454a", 'filter="url(#b8)"')) + ST("".join(mil(i, 220 + i * 260, 1120, .8, rim=ICE) for i in range(3)))
    return b + ST(T(110, 90, "And then it filled in, from the ground.", 52)) + AP(.6, B(110, 210, "Marta? Where's my Peter?", 60))


@still((45, 45), "in", "")
def thats_karel_asking_for_his_boots():
    b = rect(0, 0, 1920, 1080, "#33383f") + ST("".join(rect(120 + i * 440, 200, 400, 300, "#14181c", E9) + rect(140 + i * 440, 220, 360, 260, "#7a8a8a", K) for i in range(4)) + clip('<rect x="140" y="220" width="360" height="260"/>', big(320, 520, .3, .95, False)) + clip('<rect x="1020" y="220" width="360" height="260"/>', at(1200, 460, .4, kid(0, 0, 1, "stand", hair="#6b4426", top="#e6ece8", legs="#e8c0a0", girl=True))) + "".join(birch(600 + i * 80, 222, 478, 14) for i in range(4)) + "".join(birch(1480 + i * 90, 222, 478, 14) for i in range(3))) + ST(benda(620, 1110, 1.3, side=1, tears=True)) + ST(lesk(1400, 1110, 1.15, side=-1))
    return b + ST(T(110, 90, "He looked like a man in church.", 54)) + AP(.6, B(1200, 50, "That's my Karel.", 56))


@still((46, 46), "in", "")
def wheres_my_peter():
    b = velin(0, "#2b3a5f", False) + rect(0, 0, 1920, 1080, "#1a2440", 'opacity=".3"') + ST("".join(line(f"M{i * 480} 300 Q{i * 480 + 240} 400 {i * 480 + 480} 300", INK, 7) + "".join(circ(i * 480 + 80 + j * 110, 330 + (j in (1, 2)) * 18, 20, ("#ffd34f", "#e0705a", "#7ac4a5", "#a5c4e6")[j], K) for j in range(4)) for i in range(4))) + ST("".join(folk(i, 180 + i * 310, 1120 + (i % 2) * 20, .95, mask=False) for i in range(6)))
    return b + ST(T(110, 90, "1981. They all took their masks off.", 54)) + AP(.6, B(960, 190, "Where's my Peter?", 60))


@still((47, 47), "in", "")
def it_had_stood_up():
    b = velin(.3, "#a59a80") + mv("bob:12,8", big(1560, 900, .62, .8)) + ST("".join(folk(i, 160 + i * 230, 1130 - i * 14, .85 - i * .03, mask=False, shut=i % 2 == 0) for i in range(6))) + ST("".join(at(160 + i * 230, 1130 - i * 10, .85, tin_()) for i in range(6)))
    return b + ST(T(110, 90, "They wanted new ones, please.", 56)) + AP(.6, T(860, 200, "everyone they'd forgotten to miss", 54))


@still((48, 48), "in", "")
def if_youd_had_a_bad_week():
    b = room9(.05) + ST(rect(1410, 330, 270, 200, "#fbf6e8", E9) + "".join(line(f"M1436 {380 + i * 36} H1650", "#59636b", 7) for i in range(4)))
    return b + ST(T(110, 90, "I'd have got in that line.", 56)) + AP(.6, T(860, 1012, "ten minutes, with the lights down", 54))


@still((49, 49), "in", "")
def she_was_saying_yes_yes():
    b = wood(.02, .45) + ST(vla(700, 1110, 1.35, mask=True, crack=True, rim=ICE)) + ST(at(1300, 960, 1.3, rect(-90, -160, 180, 260, "#59633f", 'rx="16" stroke="#14181c" stroke-width="10"') + line("M60 -160 V-330", INK, 14) + "".join(line(f"M-56 {-116 + i * 26} H56", INK, 8) for i in range(4)) + path("M-20 -160 L10 -60 L-14 0 L30 100", "none", 'stroke="#14181c" stroke-width="9"') + circ(0, 50, 28, "#c94a35", K)))
    return b + ST(T(110, 90, "He asked eleven times.", 58)) + AP(.6, B(1160, 330, "Is there anybody left?", 52))


@still((50, 50), "in", "")
def she_kept_looking_at_me():
    b = wood(.02, .3) + ST(anka(860, 1110, 1.35, side=-1)) + ST(gasm(1360, 700, .8, rot=12)) + ST(hand(1340, 760, .8, 200 - 260, "#efcbb0", "#e6ece8"))
    return b + ST(T(110, 90, "two bare feet, and they were black", 52)) + AP(.6, T(860, 1012, "She never said a word.", 60))


@still((51, 51), "in", "")
def and_whats_your_name():
    b = lane(0, False) + ST(rect(-60, 480, 420, 460, "#e6dfcc", E9) + path("M360 480 L300 560 L370 640 L310 740 L380 940 H200 V480z", "#7ab565")) + ST(vla(620, 1110, 1.25)) + ST(anka(1340, 1110, 1.2, side=-1)) + ST("".join(path(f"M{40 + i * 90} 1100 l{-10 + (i % 3) * 12} -{70 + (i * 37) % 60}", "none", 'stroke="#4a8a45" stroke-width="12"') for i in range(22)))
    return b + ST(B(110, 180, "Thank you, miss. And what's your name?", 50)) + AP(.6, T(860, 90, "And the girl took her hand away.", 54))


@still((52, 52), "in", "")
def what_a_nice_girl():
    b = lane(.03, False) + ST(tract(1180, 900, 1.0)) + ST(at(1640, 690, .55, kid(0, 0, 1, "sit", hair="#6b4426", top="#e6ece8", legs="#e8c0a0", girl=True))) + ST(vla(480, 1110, 1.2)) + ST(hand(760, 720, .7, 10, *VW)) + ST(gasm(800, 1000, .45))
    return b + ST(T(110, 90, "I waved. I thought, what a nice girl.", 54)) + AP(.6, T(860, 1012, "My hip hurt. I couldn't think why.", 54))


# ---------------------------------------------------------------- Size Two
@still((53, 53), "in", "")
def a_girl_called_anka():
    b = garden(.03, True, True) + ST(benda(1440, 1110, 1.15, tears=True)) + ST(ank8(620, 1040, 1.5, smile=True))
    return b + ST(T(110, 90, "She'd push it up on her forehead.", 54)) + AP(.6, T(860, 200, "So she'd never lost anything.", 56))


@still((54, 54), "in", "")
def eleven_in_the_playground():
    b = velin(.2, "#b5a98a", False) + ST("".join(at(180 + i * 280, 1000 + (i % 2) * 40, .85, kid(0, 0, 1, ("stand", "up")[i % 2], hair=("#6b4426", "#33261d", "#c98a3a")[i % 3], top=("#c9584a", "#4f7fae", "#5f8a5f", "#d9a53a")[i % 4], girl=i % 2 == 0) + gasm(0, -492, .5, strap=False)) for i in range(7)))
    return b + ST(T(110, 90, "They'd all asked for people who were dead.", 50)) + AP(.6, T(860, 200, "They put her behind the wall.", 56))


@still((55, 55), "in", "")
def who_put_a_hook_there():
    b = works(.08) + ST(vla(960, 1080, 1.25, mask=True)) + ST(folk(0, 420, 1080, 1.0) + folk(2, 1500, 1080, 1.0)) + ST(bench(880)) + ST("".join(at(300 + i * 220, 960, .7, tin_()) for i in range(7)))
    return b + ST(T(110, 90, "He said that she was mine.", 56)) + AP(.6, B(1100, 220, "Who put a hook there?", 54))


@still((56, 56), "in", "")
def as_much_as_a_letter():
    b = backk(.22, True, True) + ST(folk(2, 420, 1110, 1.2, mask=False)) + ST(rect(700, 900, 1300, 260, "#a5744a", E9)) + ST(scalek(1040, 960, 1.0, "341 g", "3") + at(1420, 960, 1.0, tin_(tape="1")) + at(1620, 960, 1.0, tin_(tape="2")))
    return b + ST(T(110, 90, "She used up three.", 60)) + AP(.6, T(860, 1030, "There were eight years in there.", 56))


@still((57, 57), "in", "")
def yes_thats_us():
    b = velin(.06, "#a5b9c4") + mv("bob:10,7", big(1120, 980, .66, .85)) + ST(folk(2, 330, 1110, 1.15, mask=False) + folk(1, 1660, 1110, 1.05, mask=False))
    return b + ST(B(110, 180, "Yes. That's us.", 60)) + AP(.6, T(860, 90, "It was a bit smaller when it went on.", 52))


@still((58, 58), "in", "")
def the_best_of_the_old_ones_by_the_gram():
    m = lambda x, s_, i: who(x, 1110, 1.2, ("#e3b591", "#d9a98a")[i], ("#33261d", "#8a8480")[i], "part", "#c9a578", GOLD, s_, hat=("cap", "#4a4038"), over=collar("#fffaf0", "#33383c") + path("M-60 -206 L-10 -60 L-40 200 M60 -206 L10 -60 L40 200", "none", E9))
    b = works(.14) + ST(m(420, 1, 0) + m(1500, -1, 1)) + ST(bench(900)) + ST(sheetk(620, 420, ["Heavy ones, by the gram.", "Paid in full."], .85, -2, 860, "LEDGER 1982", 46)) + ST("".join(at(720 + i * 130, 1010, .9, tin_()) for i in range(5)))
    return b + ST(T(110, 90, "in good overcoats", 58)) + AP(.6, T(860, 200, "I wish I hadn't asked it so quickly.", 52))


@still((59, 59), "in", "")
def it_was_room_nine_wasnt_it():
    b = buffet(.12) + ST(vla(960, 1080, 1.4, old=True)) + ST(tab()) + ST(sugar(1560, 960, 1.1) + bisc(420, 960, .9, True))
    return b + ST(T(110, 90, "for the relief of personnel, in rest rooms", 50)) + AP(.6, B(1040, 200, "It was Room Nine, wasn't it?", 50))


@still((60, 60), "in", "")
def somebody_had_been_nice_to_me():
    b = room9(.1, False) + ST(host(620, 1110, 1.3) + gasm(620, 696, 1.3)) + ST(sheetk(1080, 760, ["six times, with the date"], .8, 2, 860, "ROOM NINE", 46))
    return b + ST(T(110, 90, "I'd like to tell you that I was surprised.", 50)) + AP(.6, T(860, 200, "It smelled a bit of coal.", 56))


@still((61, 61), "in", "")
def i_was_number_twenty_three():
    b = desk_(960, 460) + ST(bisc(520, 880, 1.6, True)) + ST("".join(sheetk(900 + i * 60, 190 + i * 200, [r_], .85, (-3, 2, -1, 3)[i], 760, h_, 50) for i, (h_, r_) in enumerate((("No. 1", "Oslo"), ("No. 9", "Lyon"), ("No. 16", "a lighthouse"), ("No. 23", "you")))))
    return b + ST(T(110, 90, "a couple of hundred, in a very neat hand", 50)) + AP(.6, T(110, 1012, "because I'd moved", 56))


@still((62, 62), "in", "")
def he_cried_like_a_tap():
    b = desk_(960, 460) + ST(sheetk(220, 220, ["a lady in Bergen:", "the day she was born"], 1.0, -3, 820, "No. 4", 54)) + ST(sheetk(960, 560, ["a policeman:", "her first shoes"], 1.0, 2, 780, "No. 11", 54)) + ST(at(1500, 420, 1.3, "".join(path(f"M{q} 0 Q{q - 10} -60 {q + 34} -64 Q{q + 60} -20 {q + 110} -20 Q{q + 126} 0 {q + 110} 10 H{q}z", "#c94a35", E9) for q in (-130, 20))))
    return b + ST(T(110, 90, "I've got nineteen.", 60)) + AP(.6, T(110, 1012, "in writing, that I was there", 54))


# ---------------------------------------------------------------- What We Did With the Snow
@still((63, 63), "in", "")
def until_i_knew_who_she_was():
    b = rect(0, 0, 1920, 1080, "#e6e0d2") + rect(0, 800, 1920, 280, "#a5744a", E9) + ST(rect(960, 90, 640, 760, "#7a4a35", E9) + rect(1000, 130, 560, 720, "#f4ecd9", E9)) + ST(anka(1280, 1110, 1.25, age=34)) + ST(vla(460, 1110, 1.2, old=True)) + ST(cup(930, 960, .8))
    return b + ST(T(110, 90, "She's thirty-four. She fits kitchens.", 54)) + AP(.6, T(110, 1030, "I'd called her miss.", 58))


@still((64, 64), "in", "")
def what_did_we_do_with_the_snow():
    ck = lambda x, y, c: at(x, y, 1, ell(0, 30, 120, 26, "#fbfcfa", E9) + path("M-90 20 L90 20 L70 -60 L-70 -70z", c, E9) + path("M-70 -70 L70 -60 L60 -90 L-60 -96z", "#fffaf0", E9) + circ(0, -110, 18, "#c94a35", K))
    b = rect(0, 0, 1920, 1080, "#e6b5b0") + "".join(rect(i * 240, 0, 120, 700, "#ecc4bd") for i in range(9)) + ST(vla(480, 1080, 1.2, old=True) + anka(1440, 1080, 1.2, age=34)) + ST(tab(870, "#fbf6e8")) + ST(ck(760, 980, "#a5653f") + ck(1160, 980, "#e6c04a") + bisc(960, 990, .55))
    return b + ST(T(110, 90, "once a year, in a cake shop", 56)) + AP(.6, B(960, 190, "What did we do with the snow?", 52))


@still((65, 65), "in", "")
def a_big_green_stove():
    b = stovek(False, .02)
    return b + ST(T(110, 90, "We never had a stove. We'd got a radiator.", 50)) + AP(.6, B(960, 860, "There's a soup plate.", 58))


@still((66, 66), "in", "")
def it_has_got_to_be_kept():
    b = stovek(False, .02) + ST(rect(860, 200, 250, 640, "#7a5230", E9)) + ST(ank8(980, 1040, 1.45, "stand", smile=True)) + ST(circ(980, 750, 64, "#ffffff", E9) + "".join(ell(q, 780, 26, 32, "#c94a35", E9) for q in (926, 1034))) + ST(platek(1520, 960, .85, 0))
    return b + ST(T(110, 90, "with her mask pushed up like a hat", 54)) + AP(.6, B(1160, 200, "It's got to be kept.", 54))


@still((67, 67), "in", "snow|")
def im_making_it_the_same_size():
    b = rect(0, 0, 1920, 1080, "#1f2a4a") + stars(60, 420, 4) + path("M-60 700 Q960 620 1980 700 V1160 H-60z", "#c9d9ee", E9) + ST(rect(-60, 0, 520, 900, "#59483f", E9) + rect(60, 160, 320, 740, "#ffd98a", E9)) + ST(platek(960, 900, 1.35, .7)) + ST(hand(620, 800, .95, 62, "#e8c0a0", "#c9a5b5")) + ST(hand(1310, 800, .95, -62, "#e8c0a0", "#c9a5b5", True))
    return b + ST(T(110, 90, "I'm in slippers. I'm being so careful.", 54)) + AP(.6, T(860, 200, "I'm making it the same size.", 58))


@still((68, 68), "in", "")
def it_isnt_even_smaller():
    b = desk_(960, 460) + ST("".join(platek(300 + (i % 6) * 264, 400 + (i // 6) * 330, .44, .98) for i in range(11))) + ST(hand(1640, 860, .7, -50, *VH))
    return b + ST(T(110, 90, "Every night. It was eleven nights.", 56)) + AP(.6, B(110, 860, "Look, Mama. It isn't even smaller.", 54))


@still((69, 69), "in", "")
def card_number_twenty():
    b = desk_(960, 460) + ST(sheetk(380, 200, ["Green stove, white tile (right).", "Red mittens on a string.", "Soup plate, bottom shelf.", "Slippers. Eleven nights."], 1.08, -1, 1180, "No. 20", 54)) + ST(hand(1560, 860, .9, -60, *VH) + penk_(1400, 740, .8, 130))
    return b + ST(T(110, 90, "who'd gone out in their slippers", 54)) + AP(.6, T(860, 1012, "I corrected the tile.", 60))


@still((70, 70), "in", "")
def its_a_big_enough_kitchen():
    b = buffet(.05) + ST(host(520, 1080, 1.25, side=1)) + ST(vla(1320, 1080, 1.3, old=True, smile=True, side=-1)) + ST(tab(900)) + ST(cup(760, 990, .9))
    return b + ST(T(110, 90, "You've kept it very nice.", 58)) + AP(.6, B(960, 160, "It's a big enough kitchen.", 54))


@still((71, 71), "in", "")
def she_did_a_little_click():
    b = buffet(.03, False) + ST(at(690, 1090, 1, f'<g transform="rotate(7)">{host(0, 0, 1.3, side=1)}</g>')) + ST(at(1130, 1090, 1, f'<g transform="rotate(-7)">{vla(0, 0, 1.3, old=True, side=-1, shut=True)}</g>')) + ST(tab(900))
    return b + ST(T(110, 90, "She put her forehead against mine.", 54)) + AP(.6, T(860, 1030, "She did a little click.", 60))


@still((72, 72), "in", "")
def it_was_quite_a_new_one():
    b = rect(0, 0, 1920, 1080, "#e6eaec") + ST("".join(rect(-20 + i * 330, 560, 320, 260, "#fbfcfc", E9) + line(f"M{90 + i * 330} 600 H{190 + i * 330}", "#8a949a", 12) for i in range(6)) + "".join(rect(-20 + i * 330, 60, 320, 250, "#fbfcfc", E9) for i in (0, 1, 4, 5)) + rect(-60, 520, 2040, 50, "#a5b0b5", E9)) + ST(rect(690, 90, 600, 380, "#a9cfe6", E9) + clip('<rect x="696" y="96" width="588" height="368"/>', path("M690 380 Q980 320 1290 390 V470 H690z", "#ffffff")) + line("M990 90 V470", "#fbfcfc", 16)) + ST(cup(400, 500, .7) + cup(560, 500, .7, "#e0705a")) + ST(rect(-60, 860, 2040, 300, "#d9b58a", E9)) + ST(platek(960, 930, 1.05))
    return b + ST(T(110, 90, "a card from Linz, the next January", 54)) + AP(.6, T(1240, 1030, "Somebody had patted it.", 54))
