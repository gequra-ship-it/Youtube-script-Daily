# Scenes for forty-eight orchids: one picture per paragraph.

from math import sin as SIN

HH = ("#c79a80", "#4a5564")
YH = ("#b57f54", "#5f7a94")
YG = ("#b57f54", "#6b8a5f")
IH = ("#b57f54", "#8a6b45")
LH = ("#e0a98a", "#c9b58a")


def desk2(d=.04):
    return desk_(960, 420) + dim(d)


def show(k=1, **q):
    """Yati behind the end table, with the empty pot."""
    return ST(yati(1240, 930, 1.15, **q)) + ST(ftab(860)) + (ST(pott(760, 880, 1.0) + cardk(960, 880, ["HIGHLY", "COMMENDED"], .62, 2, 340, 46)) if k else "")


def tree1(x, y=1100, w=110, c="#7a8f7a"):
    return path(f"M{x} -20 Q{x + 26} 500 {x - 40} {y} H{x + w + 60} Q{x + w - 20} 500 {x + w} -20z", c, E9)


# ---------------------------------------------------------------- The Empty Pot
@still((1, 1), "in", "mist")
def as_tall_as_a_kitchen_table():
    b = cloudf(.1, "night") + ST(tentc(1500, 860, .95, True)) + ST(shor(760, 960, 1.15, "carry") + orch(790, 760, .7, 0)) + ST(rect(260, 760, 220, 20, "#8a5f3a", E9) + line("M280 780 V960 M460 780 V960", INK, 20))
    return b + ST(T(110, 90, "as tall as a kitchen table, for thirty-four nights", 54)) + AP(.6, T(860, 1012, "It ruined my map every night.", 56))


@still((2, 2), "in", "")
def a_flowerpot_with_nothing_in_it():
    b = hall9(.03) + ST(ftab(860)) + ST(pott(960, 880, 1.9)) + ST(cardk(1330, 880, ["HIGHLY", "COMMENDED"], .95, 3, 340, 48) + cardk(620, 880, ["Bark."], .8, -3, 260, 52))
    return b + ST(T(110, 90, "a sports hall, an orchid show, two pounds", 56)) + AP(.6, T(560, 1030, "It was just a pot of bark.", 54))


@still((3, 3), "in", "")
def thats_how_its_meant_to_be():
    b = hall9(.04) + show() + ST(at(1500, 880, 1, rect(-130, -56, 260, 56, "#5f8a94", E9) + ell(0, -56, 100, 26, "#fffdf5", E9)))
    return b + ST(T(110, 90, "Nurhayati, seventy-one, from Sumatra", 58)) + AP(.6, B(130, 330, "Then you'd better sit down.", 54))


@still((4, 4), "in", "")
def it_only_means_short_person():
    b = hall9(.06, False) + ST(yati(1440, 1080, 1.2)) + ST(shor(620, 1000, 1.25)) + ST(line("M300 440 H980", "#c93a2f", 11, 'stroke-dasharray="26 18"')) + ST(hand(1000, 430, .75, -88, *YH, True))
    return b + ST(T(110, 90, "It only means short person.", 60)) + AP(.6, T(860, 1030, "dark hair, very broad, and a face", 54))


@still((5, 5), "in", "mist")
def two_notes():
    b = cloudf(.02) + ST(shor(1240, 940, .8, fur=1)) + ST(fernk(1220, 960, 1.5) + fernk(1420, 980, 1.2)) + mv("sway:4,2,1000,960", fernk(1000, 960, 1.4)) + mv("rise:120,4", whis(720, 560, 1.3))
    return b + ST(T(110, 90, "a fern that's moving, when there isn't a wind", 56)) + AP(.6, T(560, 235, "one up and one down", 60))


@still((6, 6), "in", "")
def always_got_a_cloud_on():
    b = rect(0, 0, 1920, 1080, "#f4f1e6") + "".join(line(f"M0 {q} H1920", "#e3dfd0", 5) for q in range(80, 1080, 160)) + dim(.03) + ST("".join(at(960 + 420 * a_, 590 + 300 * c_, 1.4, rect(-26, -14, 52, 28, "#8a5f3a", K), i * 40) for i, (a_, c_) in enumerate(((0, -1), (.43, -.9), (.78, -.62), (.97, -.22), (.97, .22), (.78, .62), (.43, .9), (0, 1), (-.43, .9), (-.78, .62), (-.97, .22), (-.97, -.22), (-.78, -.62), (-.43, -.9))))) + ST(pott(230, 1010, 1.2)) + ST(hand(1500, 640, .95, -70, *YH, True))
    b += AP(.55, "".join(ell(q, p, 130, 70, "#ffffff", 'stroke="#a9b8c0" stroke-width="7"') for q, p in ((880, 610), (1040, 600), (960, 550))) + text(840, 610, "cloud", 66, "#59707a", IT))
    return b + ST(T(110, 90, "Fourteen people. They went round in a ring.", 56))


@still((7, 7), "in", "")
def small_hominids():
    b = rect(0, 0, 1920, 1080, "#59645f") + rect(160, 180, 1080, 720, "#d9cfa9", E9) + path("M260 760 Q420 380 700 420 T1140 300", "none", 'stroke="#a5b07a" stroke-width="60" stroke-linecap="round" opacity=".5"') + dim(.05) + ST("".join(line(f"M{700 + 260 * a_} {540 + 220 * c_} v-34", INK, 7) + circ(700 + 260 * a_, 500 + 220 * c_, 19, RD, K) for a_, c_ in ((0, -1), (.6, -.8), (.95, -.3), (.95, .3), (.6, .8), (0, 1), (-.6, .8), (-.95, .3), (-.95, -.3), (-.6, -.8)))) + ST(sheetk(1330, 150, ["SMALL HOMINIDS", "Budget: yes", "Room: 1", "Drain: yes"], .72, 4, 720, "PROGRAM", 54)) + ST(host(1560, 1120, 1.15))
    return b + ST(T(110, 90, "I'd seen that ring. It was on a wall at my old work.", 54)) + AP(.6, T(130, 1012, "She got as close as I am to you.", 54))


# ---------------------------------------------------------------- The Woman at the Stream
@still((8, 8), "in", "mist")
def eleven_kinds_of_hornbill():
    bird = lambda x, y, s: at(x, y, s, path("M-90 0 Q-20 -70 80 -20 L170 10 L70 30 Q-20 50 -90 0z", "#26282b", E9) + circ(-90, -20, 34, "#26282b", E9) + path("M-116 -34 Q-190 -50 -220 20 Q-170 0 -112 -4z", "#f0b83f", E9) + path("M-120 -44 Q-150 -80 -90 -62z", "#e0703a", K) + circ(-92, -26, 5, "#ffffff"))
    b = cloudf(.02) + mv("drift:-60,10", bird(1100, 300, 1.0) + bird(1420, 420, .7)) + ST(quill(520, 1110, 1.25, side=1)) + ST(yati(1240, 1110, 1.15, age=31)) + ST(line("M1520 1080 L1440 560 M1520 1080 L1560 560 M1500 580 L1660 1080", INK, 26) + line("M1520 1080 L1440 560 M1520 1080 L1560 560 M1500 580 L1660 1080", "#8a5f3a", 14))
    return b + ST(T(110, 90, "Dr. Hester Quill, 1979. She'd come out to count birds.", 52)) + AP(.6, T(860, 1012, "She never wanted to hear about it.", 54))


@still((9, 9), "in", "mist")
def they_looked_at_one_another():
    b = streamk(.02) + ST(shor(1380, 840, 1.0)) + ST(path("M1220 830 Q1380 790 1560 830 V880 Q1380 850 1220 880z", "#7ab0b5")) + ST(quill(420, 1080, 1.15, side=1)) + ST(path("M60 1100 Q200 960 420 980 Q700 980 800 1100z", "#8a8780", E9)) + ST(cup(720, 930, .7))
    return b + ST(T(110, 90, "It wasn't there, and then it was there.", 58)) + AP(.6, T(860, 1030, "up to its knees in the water", 54))


@still((10, 10), "in", "")
def it_patted_it():
    boot = path("M-60 -300 H70 L80 -120 Q200 -110 230 -40 V0 H-70z", "#8a5a38", E9) + path("M-74 0 H234 V24 H-74z", "#33302f", E9) + line("M70 -240 L20 -220 M74 -190 L24 -170 M80 -140 L34 -120", "#f0e4c4", 9)
    b = streamk(.06) + ST(at(520, 940, 1.35, boot)) + ST(path("M330 960 Q640 910 1160 960 Q1200 1040 1100 1100 H300z", "#8a8780", E9)) + ST(shor(1320, 1040, 1.45, "reach")) + ST(line("M630 720 Q800 760 910 640", INK, 15) + line("M630 720 Q800 760 910 640", "#f0e4c4", 8))
    return b + ST(T(110, 90, "the lace, trailing in the wet", 60)) + AP(.6, T(560, 235, "It put it up, dry, on the stone, and patted it.", 50))


@still((11, 11), "in", "")
def might_we_see_the_photograph():
    b = rect(0, 0, 1920, 1080, "#59463a") + rect(560, 120, 800, 420, "#e6e2d3", E9) + text(620, 260, "HEIGHT", 64, INK, BD) + text(620, 350, "HAIR", 64, INK, BD) + text(620, 440, "HANDS", 64, INK, BD) + rect(-20, 720, 1960, 380, "#3f3028", E9) + dim(.03) + ST(quill(1140, 900, 1.0)) + ST(rect(980, 760, 360, 340, "#8a5f3a", E9)) + ST("".join(folk(i, 160 + i * 280, 1180, .85, coat="#4a4a52") for i in range(4)))
    return b + ST(T(110, 90, "She'd done it very properly.", 60)) + AP(.6, B(80, 590, "Might we see the photograph?", 54))


@still((12, 12), "in", "")
def is_that_what_it_says():
    b = hall9(.08) + ST(yati(1440, 1080, 1.15)) + ST(sheetk(160, 240, ["Witness: sincere", "Physical evidence:", "none", "[x] No further action"], .95, -3, 900, "REPORT", 58)) + ST(pott(1140, 1030, .9))
    return b + ST(T(110, 90, "I said that it was a shame about the camera.", 56)) + AP(.6, B(560, 960, "Is that what it says, in your report?", 52))


# ---------------------------------------------------------------- The Chainman
@still((13, 13), "in", "mist")
def the_chainman_walks():
    b = cloudf(.02) + ST(idri(1180, 1110, 1.3)) + ST("".join(at(300 + i * 190, 1010 - i * 50, .3 - i * .03, pegb(0, 0)) for i in range(4))) + ST(at(330, 660, 1, line("M0 0 L-130 420 M0 0 L10 430 M0 0 L140 420", INK, 24) + line("M0 0 L-130 420 M0 0 L10 430 M0 0 L140 420", "#c9a04a", 12) + rect(-110, -70, 220, 70, "#59626b", E9) + rect(110, -56, 44, 44, "#33383f", E9)))
    return b + ST(T(110, 90, "The surveyor has clean shoes. The chainman walks.", 54)) + AP(.6, T(860, 235, "six hundred and forty to a kilometer", 52))


@still((14, 14), "in", "")
def the_width_of_your_hand():
    b = houseq(.1, "night") + ST(rect(-20, 760, 1960, 60, "#8a5f3a", E9) + rect(-20, 816, 1960, 300, "#6b4b30", E9)) + ST(clip('<rect x="0" y="0" width="1920" height="760"/>', idri(480, 900, 1.1, side=1, chain_=False) + kid(1480, 960, 1.1, "stand", hair="#1a1512", top="#d9943f", skin="#b57f54", girl=True))) + ST(lampk(1180, 770, .9)) + ST(mapw(800, 900, .55, 0, "true", "TALANG LEBAR 1958"))
    return b + ST(T(110, 90, "He drew the fair copy at our table, with a lamp.", 56)) + AP(.6, T(860, 235, "The company sent him a wristwatch.", 52))


@still((15, 15), "in", "")
def it_was_rubber():
    b = rubber(.02) + ST(at(860, 1060, 1.0, path("M-130 260 Q-150 -120 -60 -190 H60 Q150 -120 130 260z", "#f0ead8", E9) + rect(-26, -230, 52, 50, "#b57f54", K) + path("M-70 -270 Q-70 -380 0 -380 Q70 -380 70 -270 Q50 -210 0 -210 Q-50 -210 -70 -270z", "#26211e", E9))) + ST(at(1120, 1080, .8, path("M-120 260 Q-140 -120 -60 -190 H60 Q140 -120 120 260z", "#d9943f", E9) + rect(-26, -230, 52, 50, "#b57f54", K) + path("M-70 -270 Q-70 -380 0 -380 Q70 -380 70 -270 Q80 -120 40 -120 H-40 Q-80 -120 -70 -270z", "#1a1512", E9)))
    return b + ST(T(110, 90, "a whole day, to see the big trees", 58)) + AP(.6, T(1040, 235, "It was in lines.", 62))


@still((16, 16), "in", "")
def a_great_many_pictures_of_a_pig():
    pig = lambda i: at(0, 60, .9, path("M-150 0 Q-160 -130 0 -130 Q150 -140 160 -30 Q160 40 100 50 H-100 Q-150 40 -150 0z", "#59463a", E9) + path("M-120 -90 Q-210 -90 -230 -20 L-250 10 L-200 30 Q-150 30 -130 -10z", "#59463a", E9) + ell(-246, 6, 14, 22, "#8a6a5a", K) + circ(-176, -40, 6, "#ffffff") + path("M-150 -90 l10 -40 l30 30z", "#59463a", K) + "".join(rect(q, 40, 26, 60, "#3f3028", K) for q in (-90, -40, 50, 100)))
    b = desk2(.03) + "".join(ST(fphoto(q, p, 420, 300, rect(-210, -150, 420, 300, "#a5b094") + rect(-210, 90, 420, 100, "#6b7a4a") + pig(i), r_, 1, .3)) for i, (q, p, r_) in enumerate(((330, 380, -4), (850, 330, 3), (450, 780, 5), (980, 720, -3)))) + ST(loom(1560, 1110, 1.2))
    return b + ST(T(110, 90, "Mr. Loomis. He was an explorer. It said so on his card.", 50)) + AP(.6, T(860, 1018, "He never saw it once.", 58))


@still((17, 17), "in", "mist")
def from_the_hill_hed_just_left():
    b = rect(0, 0, 1920, 1080, "#1f2a38") + path("M-20 1100 V620 Q300 300 640 560 Q760 640 900 700 Q1200 340 1500 420 Q1760 480 1940 700 V1100z", "#26382f", E9) + dim(.02) + ST(fire5(960, 900, .8)) + ST(at(1300, 720, .62, loom(0, 0, 1))) + ST(path("M1100 720 Q1300 640 1560 740 V900 H1100z", "#26382f")) + mv("pulse:.8,3", whis(420, 420, 1.4))
    return b + ST(T(110, 90, "He'd run up there, and it'd come from the other hill.", 52)) + AP(.6, T(860, 1012, "You can't argue with a noise.", 58))


@still((18, 18), "in", "")
def theres_always_a_cloud():
    ph = rect(-520, -340, 1040, 680, "#8a9a78") + path("M-520 200 Q-260 120 -120 260 T260 200 T520 300", "none", 'stroke="#c9d3c4" stroke-width="30"') + "".join(path(f"M{q} {p} q70 -90 140 0 q-60 30 -140 0z", "#6b7a5a", K) for q, p in ((-460, -120), (-400, -240), (260, -220), (340, 60), (-440, 60))) + "".join(ell(q, p, 200, 110, "#ffffff") for q, p in ((-60, -60), (100, -30), (20, 30), (10, -110)))
    b = houseq(.06) + ST(fphoto(700, 640, 1040, 680, ph, -3, 1, .16)) + ST(loom(1560, 1110, 1.2, hatk=False))
    return b + ST(T(110, 90, "They've flown over that nine times.", 58)) + AP(.6, T(860, 1012, "There's always a cloud.", 60))


@still((19, 19), "in", "")
def one_flower_in_ten_thousand_trees():
    b = houseq(.05) + ST(yati(480, 1110, 1.2, age=36, side=1)) + ST(loom(1440, 1110, 1.2, hatk=False)) + ST(sheetk(780, 640, ["a roof", "a motorbike", "a doctor"], .66, 2, 520, "", 68))
    return b + ST(T(110, 90, "I said yes before he'd finished.", 58)) + AP(.6, B(560, 270, "If only she'd thought to bring a camera.", 50))


@still((20, 20), "in", "")
def very_hard_to_buy_it_shoes():
    b = houseq(.08) + ST(castf(560, 640, 1.35, -8)) + ST(fphoto(1300, 580, 680, 540, rect(-340, -270, 680, 540, "#8a6a4a") + rect(-340, 170, 680, 110, "#7ab0b5") + "".join(footk(-200 + i * 110 + i % 2 * 30, 90 - i * 76, .62, 28, "#4a3422") for i in range(5)), 4, 1, .1))
    return b + ST(T(110, 90, "The toes were all pointing back the way it had come.", 52)) + AP(.6, B(760, 930, "It must be very hard to buy it shoes.", 50))


# ---------------------------------------------------------------- Put Things Back
@still((21, 21), "in", "")
def who_made_this():
    b = villk(.02) + ST(saha(1280, 1110, 1.25)) + ST(yati(420, 1110, 1.15, age=36, side=1, hatk=True)) + ST(castf(860, 830, .62, 10))
    return b + ST(T(110, 90, "Talang Embun, the last village before the cloud", 54)) + AP(.6, B(420, 230, "Who goes round pouring plaster in footprints?", 48))


@still((22, 22), "in", "rain")
def they_were_carrying_things():
    b = rect(0, 0, 1920, 1080, "#6b7a80") + path("M-20 1100 V760 Q500 420 1000 520 T1940 640 V1100z", "#3f5a48", E9) + dim(.03) + ST("".join(shor(300 + i * 210, 830 - int(170 * SIN(i * .55 + .2)), .5, "carry", fur=i, flip=True) + (orch(300 + i * 210 - 6, 750 - int(170 * SIN(i * .55 + .2)), .3, i, 2)) for i in range(7)))
    return b + ST(T(110, 90, "all at once, in the rain, over the ridge", 58)) + AP(.6, T(560, 1012, "You don't look in people's bags.", 56))


@still((23, 23), "in", "")
def put_things_back():
    b = villk(.04) + ST(saha(560, 1110, 1.3, side=1)) + ST(at(1240, 1000, 1.2, path("M-150 0 Q-140 -110 0 -116 Q140 -110 150 0z", "#8a8780", E9))) + ST(at(1620, 1010, 1, line("M0 0 L90 -420", INK, 34) + line("M0 0 L90 -420", "#7a5a3c", 20) + path("M80 -380 Q170 -420 190 -500 Q90 -480 80 -380z", LEAF, K)))
    return b + ST(T(110, 90, "If you move a stone to sit on it, you put it back.", 54)) + AP(.6, B(760, 330, "Put things back.", 66))


@still((24, 24), "in", "mist")
def just_flowers_and_numbers():
    b = cloudf(.0) + ST(yati(360, 1110, 1.1, age=36, side=1, hatk=True)) + ST(orch(1200, 470, 1.1, 0, 3, 1) + orch(1560, 700, 1.0, 3, 3, 2)) + ST(eman(760, 1110, .95, side=1) + murn(1130, 1130, .95)) + fogk(980, .45)
    return b + ST(T(110, 90, "like walking into a wet sheet", 60)) + AP(.6, T(560, 1030, "forty-eight tags, from a dog license office", 50))


@still((25, 25), "in", "mist")
def the_frogs_had_stopped():
    b = cloudf(.14, "night") + ST(tentc(1640, 860, .7)) + ST(at(900, 850, 1, path("M-520 -120 H520 L640 200 H-640z", "#f4ecd2", E9) + "".join(circ(q, p, 27, "#ffffff", K) + text(q - 13, p + 13, str(i + 1), 36, INK, BD) for i, (q, p) in enumerate(((-380, 90), (-250, -10), (-90, 70), (60, -40), (220, 60), (380, -20)))) + line("M-380 90 L-250 -10 L-90 70 L60 -40 L220 60 L380 -20", "#4a6b8a", 8) + "".join(ell(q, p, 56, 34, "#8a8780", E9) for q, p in ((-490, -100), (490, -100), (-590, 170))))) + ST(lampk(1240, 760, .9)) + ST(at(1460, 960, 1, limb("M260 160 Q120 60 40 30", FUR, 90) + circ(30, 20, 46, "#8a7d72", E9) + ell(-10, 60, 60, 40, "#8a8780", E9)))
    return b + ST(T(110, 90, "I heard one of my stones get picked up.", 58)) + AP(.6, T(560, 235, "It got put down again, a bit straighter.", 54))


@still((26, 26), "in", "mist")
def it_had_moved_forty_steps():
    b = cloudf(.0) + ST(orch(1400, 640, 1.1, 0, 3, 3)) + ST(circ(300, 520, 90, "none", 'stroke="#c93a2f" stroke-width="10" stroke-dasharray="20 16"')) + ST(path("M1260 640 Q820 820 420 620 l50 -10 M420 620 l20 48", "none", 'stroke="#c93a2f" stroke-width="13" stroke-linecap="round"')) + ST(yati(760, 1120, 1.05, age=36, side=1, hatk=True) + eman(1080, 1120, 1.0))
    return b + ST(T(110, 90, "It was the same orchid, on the wrong tree.", 58)) + AP(.6, T(110, 235, "It had a leaf with a bite out.", 54))


# ---------------------------------------------------------------- Three, Nine and Fourteen
@still((27, 27), "in", "mist")
def packed_with_wet_moss():
    b = cloudf(.04) + ST(tree1(700, 1100, 420)) + ST(path("M730 720 Q900 640 1130 710 Q1160 800 1000 830 Q800 840 730 720z", "#6b9a45", E9) + "".join(circ(760 + i * 42, 740 + i % 3 * 22, 12, "#8ab55a") for i in range(9))) + ST(orch(930, 730, 1.45, 4, 4, 9, False)) + ST(path("M700 780 Q920 840 1150 770", "none", 'stroke="#14181c" stroke-width="30"') + path("M700 780 Q920 840 1150 770", "none", 'stroke="#a5793f" stroke-width="17"') + path("M900 800 q-50 60 -90 50 M930 804 q40 60 90 46", "none", 'stroke="#a5793f" stroke-width="15" stroke-linecap="round"'))
    return b + ST(T(110, 90, "Three, and nine, and fourteen. I lose one in five.", 54)) + AP(.6, T(860, 1012, "They'd carried plants before.", 56))


@still((28, 28), "in", "mist")
def looking_at_my_own_washing():
    b = cloudf(.0) + ST(tentc(1360, 800, .9)) + ST(line("M820 470 H1880", "#59402a", 8) + "".join(path(f"M{q} 470 h{w_} l10 {h_} h-{w_ + 20}z", c, E9) for q, w_, h_, c in ((900, 120, 130, "#d9943f"), (1100, 90, 170, "#7a9ab5"), (1560, 140, 120, "#f4efe0")))) + ST(yati(480, 1110, 1.1, age=36, side=1, hatk=True)) + ST("".join(footk(860 + i * 130, 1010 - i * 22 + i % 2 * 34, .5, 255, "#3f4a30") for i in range(7)))
    return b + ST(T(110, 90, "So you'd go the other way, if the feet are on backward.", 50)) + AP(.6, T(560, 235, "the back of our own tent", 58))


@still((29, 29), "in", "")
def any_whistling():
    b = cloudf(.1, "night") + ST(tentc(300, 840, .6, True)) + ST(rect(760, 860, 620, 40, "#8a5f3a", E9) + line("M800 900 V1080 M1340 900 V1080", INK, 24)) + ST(radiok(1060, 860, 1.15)) + ST(yati(480, 1110, 1.1, age=36, side=1)) + mv("pulse:.8,2", "".join(path(f"M{1330 + i * 50} {520 - i * 26} q50 70 0 {140 + i * 52}", "none", 'stroke="#f0c97a" stroke-width="11" stroke-linecap="round"') for i in range(3)))
    return b + ST(T(110, 90, "every Friday at six", 60)) + AP(.4, B(420, 230, "How's our map?", 54)) + AP(.7, B(1060, 330, "Any whistling?", 58))


@still((30, 30), "in", "mist")
def a_flash_on_it_like_a_soup_plate():
    b = cloudf(.18, "night") + ST(lampk(1340, 960, .9, True, True)) + ST(orch(1620, 640, 1.0, 2, 3, 20)) + ST(yati(560, 1110, 1.2, age=36, side=1)) + ST(bigcam(900, 960, .85)) + ST(line("M230 1090 L330 560", INK, 34) + line("M230 1090 L330 560", "#8a5f3a", 20))
    return b + ST(T(110, 90, "Thirty tags up, and I couldn't trust one of them.", 54)) + AP(.6, T(110, 235, "I think I was going to tell it off.", 54))


@still((31, 31), "in", "mist")
def it_undid_my_knot():
    b = cloudf(.14, "night") + ST(tree1(1200, 1100, 130, "#2a3a36")) + ST(line("M1290 500 Q1120 440 900 470", INK, 50) + line("M1290 500 Q1120 440 900 470", "#2a3a36", 34)) + ST(shor(960, 1030, 1.35, "up")) + ST(orch(960, 440, .78, 2, 3, None)) + ST(line("M880 640 Q920 670 980 646", "#e6d2a5", 7)) + mv("flicker:.15", glow(860, 760, 420, 380, .5, "warm"))
    return b + ST(T(110, 90, "as if it was coming home from work", 60)) + AP(.6, T(860, 1018, "It put my string in its mouth.", 56))


# ---------------------------------------------------------------- The Lamp Goes Out
@still((32, 32), "in", "")
def exactly_how_youd_hold_a_baby():
    b = hall9(.05) + ST(yati(1180, 950, 1.25)) + ST(ftab(890)) + ST(pott(1000, 840, .9, 1, True, "#f4f1e6")) + ST(hand(900, 680, .7, 60, *YH)) + ST(pott(560, 900, .9))
    return b + ST(T(110, 90, "with her hand behind the leaves", 60)) + AP(.6, B(560, 270, "I'd forgotten that I was holding it.", 52))


@still((33, 33), "in", "mist")
def id_dropped_the_matches():
    b = cloudf(.2, "night") + ST(yati(960, 1110, 1.2, age=36, wet=True)) + ST(at(1500, 940, 1, path("M-200 0 Q0 -40 200 0 Q0 50 -200 0z", "#4a6b7a", E9) + rect(-60, -30, 110, 46, "#c93a2f", E9) + text(-44, 6, "MATCH", 26, "#fff3cf", BD))) + ST(orch(360, 480, .9, 5, 3, 41))
    return b + ST(T(110, 90, "The seventeenth night, up on the top ridge", 56)) + AP(.6, T(560, 235, "I thought I'd got plenty of light.", 54))


@still((34, 34), "in", "")
def it_was_for_me():
    b = rect(0, 0, 1920, 1080, "#0c1114") + ST("".join(circ(q, 640, 13, "#f0e4b5") + circ(q, 640, 6, "#0c1114") for q in (930, 990))) + mv("pulse:.85,3.4", whis(880, 480, 1.3, "#a9b8b5")) + ST(footk(960, 960, .8, 180, "#1c2526"))
    return b + ST(T(110, 90, "You wouldn't know that you'd got a face.", 58)) + AP(.6, T(560, 235, "It wasn't calling to anybody. It was for me.", 52))


@still((35, 35), "in", "mist")
def it_would_take_a_step_and_wait():
    b = cloudf(.26, "night") + ST(yati(420, 1110, 1.1, age=36, side=1, wet=True)) + ST(hand(760, 900, .7, 78, *YG) + hand(780, 990, .7, 88, *YG)) + ST(shor(1260, 980, 1.1, "out")) + mv("pulse:.7,3", whis(1500, 500, 1.0)) + fogk(940, .3, "night")
    return b + ST(T(110, 90, "It'd take a step, and wait, and I would take a step.", 54)) + AP(.6, T(860, 1018, "It went on for hours.", 60))


@still((36, 36), "in", "mist")
def the_toes_were_pointing_at_me():
    b = rect(0, 0, 1920, 1080, "#8a8a68") + "".join(ell((i * 263) % 1900, 200 + (i * 151) % 860, 70, 16, "#777856") for i in range(24)) + dim(.03) + ST("".join(footk(980 + (i % 2) * 200 - 60, 330 + i * 130, 1.0 + i * .06, 180, "#4a4a30") for i in range(5))) + ST("".join(at(420 + i % 2 * 130 + (i * 37) % 60, 420 + i * 130, 1.1, path("M-34 60 Q-44 -40 0 -80 Q44 -40 34 60 Q0 80 -34 60z M-26 100 Q0 84 26 100 V130 Q0 146 -26 130z", "#4a4a30", K), (-1) ** i * (14 + i * 6)) for i in range(5)))
    return b + ST(T(110, 90, "mine, all over the place, like a drunk", 56)) + AP(.6, T(110, 235, "Every single one of them.", 58))


@still((37, 37), "in", "")
def she_goes_backward():
    b = hall9(.12, False) + ST(at(620, 1010, 1, circ(0, -470, 74, "#c9a07a", E9) + path("M-76 -480 Q-80 -570 0 -570 Q80 -570 76 -480 Q0 -530 -76 -480z", "#59402a", E9) + path("M-70 -390 Q0 -430 70 -390 L110 -120 H-120z", "#a5607a", E9) + limb("M60 -350 Q180 -330 270 -290", "#a5607a", 44) + circ(284, -286, 26, "#c9a07a", E9) + path("M-120 -130 Q-140 0 -60 0 H140 Q150 -60 60 -120z", "#4a5a6b", E9))) + ST(kid(1240, 1010, .9, "reach", smile=True, hair="#8a5a2a", top="#f0c94a", legs="#7a9ab5")) + ST(path("M560 1040 H330 l40 -26 M330 1040 l40 26", "none", 'stroke="#c93a2f" stroke-width="13" stroke-linecap="round"'))
    return b + ST(T(110, 90, "There wasn't anything wrong with its feet.", 58)) + AP(.6, T(420, 235, "so that it wouldn't take its eyes off me", 54))


@still((38, 38), "in", "")
def half_of_my_heel_in_the_mud():
    b = rect(0, 0, 1920, 1080, "#c9d6d0") + "".join(path(f"M{1100 + i * 120} {560 + i * 40} q90 -70 180 0 q-80 40 -180 0z", "#8aa58f") for i in range(6)) + path("M-20 420 Q500 380 960 430 Q1060 520 1000 700 Q940 900 1020 1100 H-20z", "#7a8a5a", E9) + path("M960 430 Q1060 520 1000 700 Q940 900 1020 1100 H1160 Q1080 900 1140 700 Q1160 540 960 430z", "#8a6a4a", E9) + dim(.02) + ST("".join(footk(q, p, .62, r_, "#4a4a30") for q, p, r_ in ((820, 980, 200), (700, 860, 220), (560, 760, 200), (470, 640, 180), (560, 530, 150), (700, 480, 120)))) + ST(path("M936 560 Q990 540 1010 580 Q1010 640 960 640 Q930 620 936 560z", "#4a3a26", K)) + ST(at(260, 930, .9, path("M-180 30 Q0 -90 200 -10 Q60 110 -180 30z", "#5f8a40", E9) + "".join(rect(q, p, 34, 30, "#ffffff", K) for q, p in ((-40, -10), (0, -20), (40, 0), (0, 14)))))
    return b + ST(T(110, 90, "You could have dropped a church down there.", 58)) + AP(.6, T(860, 235, "It hadn't taken it, but it had wiped the leaf.", 48))


# ---------------------------------------------------------------- Where the Numbers Go
@still((39, 39), "in", "")
def so_i_took_a_fresh_sheet():
    b = rect(0, 0, 1920, 1080, "#7a8a5a") + "".join(line(f"M{(i * 173) % 1920} {120 + (i * 97) % 980} q8 -50 {(-1) ** i * 18} -80", "#667548", 8) for i in range(50)) + dim(.03) + ST(mapw(520, 620, .82, -3, "true", "MINE")) + ST(mapw(1420, 640, .82, 3, "false", "THEIRS"))
    return b + ST(T(110, 90, "If you're so clever, you show me.", 58)) + AP(.6, T(560, 1018, "I walked them in their order, wherever they were.", 50))


@still((40, 40), "in", "")
def only_ever_a_bit():
    b = rect(0, 0, 1920, 1080, "#f4f1e6") + dim(.03) + ST(at(960, 590, 1, rect(-760, -360, 1520, 720, "#f0a5a0", E9) + "".join(circ(-760, q, 22, "#f4f1e6", K) + circ(760, q, 22, "#f4f1e6", K) for q in range(-300, 340, 100)) + line("M" + " L".join(f"{q * 1.4:.0f} {p * 1.2:.0f}" for q, p in TRUE), "#33566b", 13) + line("M" + " L".join(f"{q * 1.4 + 6:.0f} {p * 1.2 + 6:.0f}" for q, p in FALSE), RD, 13) + text(420, -290, "mine", 56, "#33566b", IT) + text(-640, -240, "theirs", 56, RD, IT)))
    return b + ST(T(110, 90, "on the back of a raffle ticket", 58)) + AP(.6, T(560, 1030, "You'd never have felt it.", 58))


@still((41, 41), "in", "")
def a_hole_in_the_middle():
    b = rect(0, 0, 1920, 1080, "#7a8a5a") + dim(.06) + ST(mapw(960, 600, 1.3, 0, "false")) + mv("pulse:.6,3", at(960, 600, 1.3, circ(180, -20, 170, "none", 'stroke="#c93a2f" stroke-width="13"') + text(96, 4, "3 km", 72, RD, IT))) + ST(hand(1420, 760, .9, -60, *YG, True))
    return b + ST(T(110, 90, "It wasn't spoiled. It was a very good map.", 58)) + AP(.6, T(130, 1030, "They knew what a number was for.", 54))


@still((42, 42), "in", "")
def thats_my_girl():
    b = riverm(.04) + ST(cagek(260, 1060, .9)) + ST(yati(1140, 1120, 1.15, age=36)) + ST(radiok(1580, 1080, .8))
    return b + ST(T(110, 90, "eleven machines, and a man with a cage", 58)) + AP(.6, B(1080, 330, "That's my girl.", 60))


@still((43, 43), "in", "")
def she_had_to_hold_on_to_something():
    b = valleyg() + mv("flicker:.12", glow(960, 260, 800, 420, .5, "warm")) + ST(path("M-20 -20 H260 Q180 400 300 720 Q220 900 260 1100 H-20z", "#59504a", E9)) + ST(yati(420, 1110, 1.1, age=36, side=1)) + ST(hand(170, 600, .7, -20, *YG))
    return b + ST(T(110, 90, "On the other side, the cloud was above you.", 58)) + AP(.6, T(860, 1030, "It was all gold.", 64))


@still((44, 44), "in", "")
def about_thirty_of_them_there():
    b = valleyg() + ST(tigero(1540, 1080, .62)) + ST(line("M180 440 Q600 400 1000 450", INK, 44) + line("M180 440 Q600 400 1000 450", "#a5743f", 28) + "".join(orch(300 + i * 170, 430, .62, i, 3, None) for i in range(4))) + ST(shor(1180, 820, .62, fur=1) + shor(420, 860, .8, "down", True, fur=0) + shor(760, 960, .92, "carry", fur=2, whis_=True)) + ST(at(790, 790, 1, path("M-60 0 Q0 -50 60 0 Q0 40 -60 0z", "#6b9a45", E9)))
    return b + ST(T(110, 90, "I never saw a collection like that one.", 58)) + AP(.6, T(110, 1030, "One had a little one on her hip.", 54))


@still((45, 45), "in", "")
def one_of_them_gave_it_to_me():
    b = valleyg(.06) + ST(shor(1380, 1080, 1.7, "reach", fur=1)) + ST(pegb(880, 560, .72, 14)) + ST(hand(640, 660, 1.0, 74, *YG))
    return b + ST(T(110, 90, "an I, and an S, and a number", 60)) + AP(.6, T(130, 1030, "I'd held that.", 64))


# ---------------------------------------------------------------- Forty-One Times
@still((46, 46), "in", "")
def and_then_the_noise_comes():
    b = rect(0, 0, 1920, 1080, "#33302c") + dim(.02)
    for i, (q, c) in enumerate(((340, "#a5b094"), (960, "#8a9a78"), (1580, "#c9a56b"))):
        b += ST(rect(q - 270, 200, 540, 720, c, E9) + clip(f'<rect x="{q - 264}" y="206" width="528" height="708"/>', (idri(q, 1000, 1.05), "".join(line(f"M{q - 200 + j * 130} 920 V{360 + j * 20}", "#59463a", 50) for j in range(4)) + atag(q, 620, 106, 1.0), digg(q + 60, 900, .9) + digg(q + 160, 660, .5))[i]))
    return b + ST(T(110, 90, "First a man who counts. Then nothing, for a year.", 54)) + AP(.6, T(860, 1030, "And then the noise comes.", 58))


@still((47, 47), "in", "")
def forty_one_times():
    b = desk2(.05) + ST(book(220, 190, ["pegs disturbed in night,", "corrected", "pegs disturbed in night,", "corrected", "pegs disturbed in night,", "corrected", "pegs disturbed in night,", "corrected"], 1.0, -2, "TALANG LEBAR", 960, 50)) + ST(at(1500, 560, 1, "".join(line(f"M{-230 + j * 62 + (j // 5) * 0} {-190 + r_ * 130} v90", INK, 11) for r_ in range(4) for j in range(8)) + "".join(line(f"M{-250 + 0} {-120 + r_ * 130} L{30} {-170 + r_ * 130}", INK, 11) for r_ in range(4))))
    return b + ST(T(110, 90, "in his little writing, at the side", 58)) + AP(.6, T(1100, 1018, "forty-one times", 64))


@still((48, 48), "in", "")
def he_was_that_good():
    b = houseq(.2, "night") + ST(lampk(1560, 800, .9)) + ST(idri(560, 1110, 1.3, side=1)) + ST("".join(at(980 + i * 150, 990, .34, pegb(0, 0)) for i in range(4))) + ST(hand(1130, 780, .8, 12, *IH))
    return b + ST(T(110, 90, "Every morning he had put them right again.", 58)) + AP(.6, T(420, 235, "If he'd been lazy, there'd be a forest there now.", 50))


@still((49, 49), "in", "")
def daughter_of_idris():
    b = houseq(.1, "night") + ST(mapw(860, 610, 1.35, -1, "false", "TALANG EMBUN", sign_="Nurhayati,|daughter of Idris")) + ST(penk_(1440, 740, .9, 150)) + ST(hand(1590, 850, .9, -52, *YG, True))
    return b + ST(T(110, 90, "I could have put a scribble. I wrote it out in full.", 54)) + AP(.6, T(130, 1030, "3.2 kilometers out", 54))


# ---------------------------------------------------------------- Checked and Found Correct
@still((50, 50), "in", "")
def and_its_a_swamp():
    b = riverm(.04, "day", 3) + ST(rect(860, 860, 1100, 260, "#7a8a5a", E9)) + ST(loom(480, 1110, 1.2, side=1)) + ST(rask(1500, 1090, 1.2)) + ST(at(1000, 860, .52, mapw(0, 0, 1, 0, "false")))
    return b + ST(T(110, 90, "He looked at it for a good ten minutes.", 58)) + AP(.6, B(420, 230, "Five weeks, and it's a swamp?", 54))


@still((51, 51), "in", "rain")
def theyre_bringing_him_home():
    b = villk(.08, "night", False) + ST(saha(1300, 1110, 1.2)) + ST(yati(520, 1110, 1.15, age=36, side=1)) + ST(path("M760 960 H1100 L1130 1040 H730z", "#d9c08a", E9) + "".join(circ(770 + (j * 47) % 320, 974 + (j * 29) % 52, 9, "#8a3f2a", K) for j in range(20))) + mv("pulse:.8,3", whis(1560, 400, 1.2))
    return b + ST(T(110, 90, "All of the frogs in the garden stopped at once.", 56)) + AP(.6, B(420, 250, "They're bringing him home.", 54))


@still((52, 52), "in", "")
def past_the_same_fig_tree_nine_times():
    b = villk(.14, "night", False) + ST(rask(960, 1110, 1.35, flow=True, wet=True)) + ST(loom(300, 1110, 1.1, side=1)) + ST(torch(560, 760, .9, 100)) + ST(folk(2, 1560, 1130, 1.0, coat="#59564f"))
    return b + ST(T(110, 90, "He'd got a flower in his hat. He didn't know.", 58)) + AP(.6, B(620, 190, "I've passed the same fig tree nine times.", 48))


@still((53, 53), "in", "")
def checked_and_found_correct():
    b = houseq(.1, "night") + ST(mapw(860, 600, 1.35, 1, "false", "TALANG EMBUN", sign_="Checked and|found correct")) + ST(penk_(1440, 700, .9, 150)) + ST(hand(1590, 810, .9, -52, "#e6bfa5", "#6b7a85", True))
    return b + ST(T(110, 90, "It's a swamp, Mr. Loomis.", 60)) + AP(.6, B(80, 950, "A very careful piece of work.", 46))


@still((54, 54), "in", "")
def keeps_ducks_in_it():
    b = riverm(.02, "day", 0) + mv("drift:120,-6", digg(1560, 640, .4, True) + digg(1720, 650, .4, True)) + ST(cagek(620, 1000, 1.5, True)) + ST(kid(1180, 1040, .95, "stand", smile=True, hair="#1a1512", top="#4a7a9a", skin="#b57f54")) + ST(sheetk(1360, 760, ["1 cage:", "lost in flood"], .7, 4, 640, "INVOICE", 58))
    return b + ST(T(110, 90, "So the machines went home.", 60)) + AP(.6, T(420, 235, "little footprints, always coming to meet him", 52))


# ---------------------------------------------------------------- Highly Commended
@still((55, 55), "in", "")
def in_a_frame_to_laugh_at():
    b = rect(0, 0, 1920, 1080, "#a9b5a5") + rect(-20, 800, 1960, 300, "#6b5a45", E9) + dim(.03) + ST(rect(480, 180, 960, 640, "#8a6540", E9) + mapw(960, 500, .82, 0, "false")) + ST("".join(folk(i, 230 + i * 480, 1180, .95, smile=True) for i in range(4)))
    return b + ST(T(110, 90, "If it's blank, they come back.", 60)) + AP(.6, T(420, 1030, "If it's finished, they go home.", 56))


@still((56, 56), "in", "")
def i_was_so_proud_of_that_map():
    b = houseq(.05) + ST(rect(-20, 860, 1960, 260, "#8a9ab5", E9) + rect(380, 700, 420, 200, "#ffffff", E9 + ' rx="50"')) + ST(idri(600, 1080, 1.2, side=1, sick=True)) + ST(rect(-20, 960, 1960, 160, "#7a5a8a", E9)) + ST(pegb(1040, 660, .62, 8)) + ST(hand(930, 760, .8, 30, "#b57f54", "#a5b0b5"))
    return b + ST(T(110, 90, "He'd known it wasn't pigs.", 60)) + AP(.6, B(760, 250, "How are they?", 60))


@still((57, 57), "in", "")
def thats_how_they_do_it():
    b = houseq(.06) + ST(rect(-20, 640, 1960, 480, "#7a5a8a", E9)) + ST(mapw(900, 740, 1.0, -3, "false", "", other=True)) + ST(at(1240, 560, 1, rect(-300, -24, 600, 48, "#e6c46b", E9) + "".join(line(f"M{-280 + i * 40} -24 V{0 if i % 5 else 10}", INK, 5) for i in range(15)), -24)) + ST(penk_(560, 640, .8, 60)) + ST(hand(420, 700, .85, 60, "#b57f54", "#a5b0b5")) + ST(yati(1620, 1110, 1.05, age=36))
    return b + ST(T(110, 90, "All to the left. That's how they do it, isn't it.", 54)) + AP(.6, T(560, 235, "the best map our family had ever done", 52))


@still((58, 58), "in", "")
def i_could_let_you_have_a_map():
    b = hall9(.06, False) + show() + ST(folk(0, 260, 1110, 1.0, side=1)) + ST(at(1580, 880, 1, "".join(rect(-120, -30 - i * 24, 240, 26, ("#f4ecd2", "#e6d9b0")[i % 2], E9) for i in range(5))))
    return b + ST(T(110, 90, "a gibbon, or a bear, or it's us", 60)) + AP(.6, B(760, 230, "I could let you have a map.", 56))


@still((59, 59), "in", "")
def it_had_a_film_in_it():
    b = desk2(.05) + ST(bigcam(560, 640, 1.9, -6)) + ST(sheetk(1040, 300, ["It was round my neck", "the entire time, Yati,", "and it had a film in it.", "", "H. Quill"], .9, 3, 920, "HAPPY NEW YEAR", 54))
    return b + ST(T(110, 90, "You never asked me about the camera.", 58)) + AP(.6, T(860, 1012, "So you can put that on your form.", 54))


@still((60, 60), "in", "")
def always_to_the_left():
    b = desk2(.1) + ST(lampo(1700, 930, .9)) + ST(atlas(880, 600, 1.15)) + ST(hand(640, 660, .9, 40, *HH)) + AP(.55, ST(line("M430 560 L540 640 M540 560 L430 640", RD, 20)))
    return b + ST(T(110, 90, "You end up standing in the sea.", 60)) + AP(.6, T(860, 1018, "It was always to the left.", 58))


@still((61, 61), "in", "")
def moved_along_by_one():
    b = hall9(.04, False, 560) + ST(rect(-20, 780, 1960, 60, "#ffffff", E9) + rect(-20, 836, 1960, 300, "#dfe3dc", E9) + "".join(pott(170 + i * 316, 790, 1.15, i) for i in range(6)) + "".join(cardk(250 + i * 316, 1000, [t_], .8, 0, 310, 40) for i, t_ in enumerate(("SLIPPER", "WHITE MOTH", "FERN", "TIGER", "SPIDER", "LADY")))) + ST(path("M190 560 q150 -60 280 0 l-40 -28 M470 560 l-46 20 M820 560 q150 -60 280 0 l-40 -28 M1100 560 l-46 20", "none", 'stroke="#c93a2f" stroke-width="0"'))
    return b + ST(T(110, 90, "He'd locked the hall himself.", 60)) + AP(.6, T(420, 235, "two hundred and twelve plants, all moved by one", 52))


@still((62, 62), "in", "")
def and_i_put_it_away():
    b = hall9(.22, False) + ST(rect(1240, 240, 460, 620, "#59626b", E9) + rect(1280, 280, 380, 580, "#26323f", E9) + "".join(line(f"M{1300 + i * 46} {320 + (i * 97) % 300} l-16 70", "#a9c9d6", 6) for i in range(8)) + rect(1260, 560, 420, 34, "#c3cbd1", E9)) + ST(ell(1360, 910, 320, 60, "#8ab0bd", E9)) + ST("".join(footk(520 + i * 150, 1010 - i * 24 + i % 2 * 36, .52, 268, "#6b8a94") for i in range(6))) + ST(pott(260, 900, 1.2)) + mv("pulse:.8,3.4", whis(1430, 480, 1.0, "#d9e6ea")) + ST(hand(820, 640, .9, 10, *HH) + at(810, 640, 1, rect(-70, -130, 140, 250, "#1c1e22", E9 + ' rx="20"') + rect(-58, -112, 116, 206, "#33485e")))
    return b + ST(T(110, 90, "The toes were pointing at us.", 60)) + AP(.6, T(420, 235, "one up, and one down", 62))
