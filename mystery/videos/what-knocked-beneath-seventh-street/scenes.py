# Chapter 1 -------------------------------------------------------------------
@still("dust mist")
def sealed():
    b = stone("#262d39", .45) + path("M560 1080 V420 Q960 120 1360 420 V1080z", "#030405") + path("M560 1080 V420 Q960 120 1360 420 V1080", "none", 'stroke="#59627a" stroke-width="26" filter="url(#torn)"')
    leaf = lambda x: rect(x, 330, 372, 750, "url(#bronzev)", 'stroke="#0a0805" stroke-width="8"') + "".join(circ(x + 40 + i * 58, 380, 9, "#c9a46a") + circ(x + 40 + i * 58, 1010, 9, "#c9a46a") for i in range(6)) + rect(x + 50, 440, 272, 500, "none", 'stroke="#c9a46a" stroke-width="7" opacity=".6"')
    b += mv("vanish:.3,.2", rect(860, 330, 200, 750, "#ffdc9a") + glow(960, 700, 420, 520, .8))
    b += mv("slide:90,0,.02,.42", leaf(498)) + mv("slide:-90,0,.02,.42", leaf(1050))
    b += mv("still", path("M0 0 H1920 V1080 H1360 V420 Q960 120 560 420 V1080 H0z", "#1a202a", 'opacity=".96" filter="url(#stone)"') + path("M560 1080 V420 Q960 120 1360 420 V1080", "none", 'stroke="#4a5265" stroke-width="22" filter="url(#torn)"'))
    return b + mv("vanish:.36,.25", line("M960 340 V1080", "#ffdc9a", 7) + glow(960, 700, 190, 520, .5)) + mv("appear:.4,.1; vanish:.55,.3", g(ell(960, 1030, 700, 90, "#8b97ad", 'opacity=".3"'), 'filter="url(#b30)"'))


def valley_(lit):
    b = rect(0, 0, 1920, 1080, "#0d1219") + glow(960, 200, 1200, 260, .25, "cold") + path("M0 250 L240 170 L470 240 L760 120 L1040 230 L1330 140 L1600 225 L1920 150 V330 H0z", "#151c27")
    b += "".join(rect(700 + i * 44, 268 - (i * 37) % 70, 34, 90 + (i * 37) % 70, "#1b2230") + (rect(708 + i * 44, 284 - (i * 37) % 60, 7, 9, "#e3b566") if i % 3 == 0 else "") for i in range(13))
    for i, (c, y) in enumerate((("#3a352c", 330), ("#333a47", 430), ("#2c3340", 560), ("#252b37", 720), ("#1d222c", 890))):
        b += path(f"M0 {y} Q480 {y + 34 - i * 14} 960 {y + 6} T1920 {y + 12} V1080 H0z", c, 'filter="url(#stone)"') + line(f"M0 {y} Q480 {y + 34 - i * 14} 960 {y + 6} T1920 {y + 12}", "#07090d", 5)
    return b


@still("")
def valley():
    b = valley_(0) + text(80, 90, "DEEP ACOUSTIC STATIONS  00:00 - 01:40", 30, "#c9a46a")
    for i, x in enumerate((230, 560, 960, 1370, 1690)):
        b += line(f"M{x} 336 V{640 + (i % 2) * 60}", "#c9a46a", 5) + rect(x - 13, 640 + (i % 2) * 60, 26, 44, "url(#bronze)") + mv(f"pulse:.9,2.2,{i}", glow(x, 662 + (i % 2) * 60, 110, 90, .8))
    for o in (0, .55, 1.1):
        b += mv(f"ripple:5,{o}", ell(960, 960, 980, 380, "none", 'stroke="#e3b566" stroke-width="7" opacity=".75"'))
    return b + mv("pulse:.7,1.7", glow(960, 960, 260, 130, .9))


@still("rain mist")
def vance_ladder():
    b = rect(0, 0, 1920, 1080, "#0c1118") + g(rect(300, 200, 1320, 880, "#39414f"), 'filter="url(#stone)"') + rect(300, 200, 1320, 880, "#07090d", 'opacity=".35"')
    b += rect(0, 0, 1920, 220, "#0a0e14") + "".join(at(x, 214, 1, rect(0, -150, 420, 150, "#05070a", 'rx="16"') + path("M420 -110 h70 l50 60 v50 h-120z", "#05070a") + rect(440, -96, 60, 40, "#1b2636") + circ(90, 0, 34, "#020304") + circ(430, 0, 34, "#020304"), 0, fl) for x, fl in ((330, False), (1640, True)))
    b += mv("flicker:.2", path("M868 176 L560 1080 H1050z M1072 176 L870 1080 H1370z", "url(#beam)", 'filter="url(#b16)"') + glow(868, 180, 150, 110, 1) + glow(1072, 180, 150, 110, 1))
    b += line("M880 200 L850 1000 M1040 200 L1070 1000", "#5a6272", 15) + "".join(line(f"M{878 - i * 2.8} {250 + i * 70} H{1042 + i * 2.8}", "#5a6272", 11) for i in range(11))
    b += mv("slide:-6,300,.05,.75; bob:7,1.3", vance(960, 640, 1.25))
    b += mv("still", floor(980, "#161b24", ((700, 160, "#e3b566", .3), (1100, 120, "#e3b566", .25))) + "".join(line(f"M{x} 1010 q60 -60 130 -10 t120 10", "#8a5a2e", 12) for x in (340, 1300)))
    return b + mv("bob:3,3.6", me(420, 1070, 1.55, "#a9bcd6"))


@still("rain")
def vance_face():
    b = stone("#39414f", .45) + "".join(line(f"M0 {y} H1920", "#0c1016", 7) for y in (260, 520, 780)) + mv("pulse:.6,3.4", line("M960 0 L940 160 L976 330 L946 520 L970 700 L952 900", "#e3b566", 34, 'opacity=".3" filter="url(#b16)"') + line("M960 0 L940 160 L976 330 L946 520 L970 700 L952 900", "#ffdc9a", 5, 'filter="url(#torn)"'))
    b += floor(900, "#1a202a", ((900, 120, "#e3b566", .35),))
    b += mv("bob:3,4.4", vance(600, 1150, 2.35, "#e3b566")) + mv("bob:3,3.7", me(1330, 1150, 2.2, "#e3b566", -1))
    return b + mv("bob:3,3.7", g(rect(900, 640, 190, 124, "#0a0d12", 'rx="12"') + rect(912, 652, 166, 100, "#3f4c5c") + text(926, 690, "GRANITE", 24) + text(926, 724, "40 m", 24), 'transform="rotate(-7 990 700)"') + glow(990, 700, 230, 180, .5, "cold"))


@still("dust")
def blueprint():
    b = g(rect(0, 0, 1920, 1080, "#3b2f20"), 'filter="url(#wood)"') + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".5"') + g(path("M270 120 L1660 90 L1700 950 L240 990z", "#c2b184"), 'filter="url(#rough)"')
    b += "".join(line(f"M{x} 108 L{x + 8} 976", "#8d7a4e", 2, 'opacity=".5"') for x in range(330, 1660, 90)) + "".join(line(f"M256 {y} L1690 {y - 20}", "#8d7a4e", 2, 'opacity=".5"') for y in range(190, 960, 90))
    for d in (0, 54):
        b += line(f"M280 {620 + d} H680 C{800 + d * .2} {620 + d} {800 - d * .3} {330 + d} {960} {330 + d} C{1120 + d * .3} {330 + d} {1120 - d * .2} {620 + d} 1240 {620 + d} H1680", "#2c4a66", 9)
    b += line("M700 647 H1220", "#2c4a66", 4, 'stroke-dasharray="20 18" opacity=".7"') + text(300, 180, "CITY DRAINAGE  /  SEVENTH ST  /  1887", 34, "#3a2d1a") + text(300, 940, "BEND 10 FT. NO REASON GIVEN.", 28, "#7a2a20")
    b += circ(960, 690, 118, "none", 'stroke="#5b3b22" stroke-width="5" stroke-dasharray="9 13"')
    b += mv("appear:.18,.2", circ(960, 690, 122, "#5b1f16", 'opacity=".25"') + circ(960, 690, 122, "none", 'stroke="#a5322a" stroke-width="13" filter="url(#torn)"')) + mv("pulse:.7,3", glow(960, 690, 260, 230, .45, "red"))
    return b + mv("still", rect(0, 0, 1920, 1080, "url(#vig)")) + mv("sway:3,6,960,-900", glow(960, 440, 900, 560, .35)) + mv("slide:-760,0,.62,1", g(path("M1980 -40 L2760 -40 V1120 H2030z", "#030405"), 'opacity=".9" filter="url(#b16)"'))


@still("rain mist")
def scanner():
    b = rect(0, 0, 1920, 700, "#10161f") + "".join(g(bricks(x, y, w, 640 - y, 44, 17, s, ("#1b212c", "#181d27", "#20262f"), 3), 'filter="url(#rough)"') for x, y, w, s in ((-20, 60, 520, 3), (520, 200, 420, 4), (960, 120, 440, 5), (1420, 40, 520, 6))) + rect(0, 640, 1920, 440, "#161b24", 'filter="url(#rough)"')
    b += mv("blink:1.1", glow(610, 560, 620, 380, .5, "red") + g(rect(420, 700, 330, 340, "#c8402f", 'opacity=".4"'), 'filter="url(#wet)"')) + mv("blink:1.37", glow(860, 560, 620, 380, .6, "cold") + g(rect(760, 700, 330, 340, "#7f9fd0", 'opacity=".35"'), 'filter="url(#wet)"'))
    b += mv("still", at(420, 800, 1.35, path("M0 -70 Q10 -120 90 -126 L150 -190 H330 L410 -126 Q500 -120 510 -66 V0 H0z", "#07090d", 'stroke="#3d4456" stroke-width="4"') + path("M112 -128 L160 -178 H238 V-128z M252 -128 V-178 H322 L380 -128z", "#1b2636") + circ(110, 0, 42, "#020304", 'stroke="#2b3040" stroke-width="7"') + circ(400, 0, 42, "#020304", 'stroke="#2b3040" stroke-width="7"') + rect(196, -210, 100, 20, "#2b3040")))
    b += mv("blink:1.1", rect(690, 520, 60, 24, "#ff6a55")) + mv("blink:1.37", rect(756, 520, 60, 24, "#9fc2ff"))
    b += "".join(line(f"M{x} 1000 L{x} 830", "url(#bronze)", 17) + mv(f"pulse:.8,{p}", glow(x, 830, 70, 70, .8)) for x, p in ((1290, 2.1), (1440, 2.6), (1590, 1.8), (1740, 2.9))) + line("M1290 870 Q1365 930 1440 870 T1590 870 T1740 870", "#8a5a2e", 9)
    return b + mv("bob:9,.9", person(1530, 1010, 1.2, "#e3b566", 1, arms="hold") + line("M1500 800 L1590 700", "#5a6272", 14) + rect(1560, 670, 74, 40, "#2b3040"))


@still("rain mist")
def alone():
    b = rect(0, 0, 1920, 1080, "#07090d")
    for i in range(9):
        k = .82 ** i
        x, y = 960 - 960 * k, 540 - 560 * k
        b += g(rect(f"{x:.0f}", f"{y:.0f}", f"{1920 * k:.0f}", f"{1120 * k:.0f}", ["#3b342a", "#2f2921"][i % 2], f'stroke="#07090d" stroke-width="{12 * k:.0f}"'), 'filter="url(#wood)"') + rect(f"{x:.0f}", f"{y:.0f}", f"{1920 * k:.0f}", f"{1120 * k:.0f}", "#000", f'opacity="{.08 + i * .045:.2f}"')
    b += g(rect(765, 425, 390, 232, "#2a313e"), 'filter="url(#stone)"') + mv("pulse:.5,4.5", glow(960, 540, 330, 230, .6))
    b += rings((900, 560, 90, 2.6, 0), (1050, 600, 70, 3.1, 1.2))
    top = ell(0, 0, 58, 46, "#e3b566", 'opacity=".35"') + ell(3, 3, 55, 43, "#0a0d12") + ell(0, 0, 36, 28, "#161c26", 'stroke="#c9a46a" stroke-width="3"') + path("M-70 -6 Q-90 40 -56 60 L-30 34z M70 -6 Q90 40 56 60 L30 34z", "#0a0d12")
    return b + mv("bob:3,4", at(960, 540, 1.1, top)) + "".join(mv(f"fall:{h},{p},{o}", ell(x, y, 3, 26, "#c9d8e6", 'opacity=".6"')) for x, y, h, p, o in ((820, 60, 420, 1.3, 0), (1080, 20, 480, 1.7, .5), (960, 0, 470, 2.1, 1.1))) + mv("vanish:.5,.4", glow(960, 80, 700, 260, .35))


@still("dust")
def speaking_tube():
    b = stone("#454c59", .3) + glow(900, 520, 900, 620, .5) + line("M0 760 Q600 700 960 740 T1920 690", "#07090d", 12, 'filter="url(#torn)"') + line("M0 768 Q600 708 960 748 T1920 698", "#6b7385", 3, 'filter="url(#torn)"')
    b += circ(980, 480, 236, "#cfcabb", 'opacity=".5" filter="url(#torn)"') + circ(984, 486, 190, "#0a0d12", 'opacity=".5" filter="url(#b16)"') + circ(980, 480, 172, "url(#bronze)", 'stroke="#1d170e" stroke-width="8"') + "".join(circ(980 + 140 * math.cos(i * math.pi / 3), 480 + 140 * math.sin(i * math.pi / 3), 13, "#c9a46a", 'stroke="#1d170e" stroke-width="4"') for i in range(6))
    b += circ(980, 480, 104, "url(#bronzev)", 'stroke="#d9b77a" stroke-width="9"') + circ(980, 480, 74, "#020304")
    b += mv("pulse:.8,4", circ(980, 480, 70, "url(#warm)"))
    for p, o in ((4.5, 0), (4.5, 1.5), (4.5, 3)):
        b += mv(f"ripple:{p},{o}", g(ell(900, 480, 420, 300, "#d5dbe4", 'opacity=".16"'), 'filter="url(#b30)"'))
    for i, a in enumerate((.55, .66, .77)):
        b += mv(f"appear:{a},.02; vanish:{a + .1},.12", "".join(circ(980, 480, r, "none", f'stroke="#ffdc9a" stroke-width="6" opacity="{.7 - j * .18}"') for j, r in enumerate((210 + i * 40, 262 + i * 40, 316 + i * 40))))
    return b + mv("bob:3,4.2", at(330, 1180, 3.4, ell(0, -291, 17, 21, "#05070a") + path("M-24 -301 Q-23 -331 0 -332 Q23 -331 24 -301z", "#05070a") + ell(0, -300, 31, 6, "#05070a") + path("M-13 -266 C-36 -262 -50 -252 -53 -228 L-60 -20 H60 L53 -228 C50 -252 36 -262 13 -266z", "#05070a") + line("M23 -312 Q24 -290 17 -276 M20 -262 Q46 -252 52 -226", "#e3b566", 2.5)))


# Chapter 2 -------------------------------------------------------------------
def tripod(x, y, s, p):
    b = line("M0 -210 L-86 0 M0 -210 L86 0 M0 -210 V-10", "#5a6272", 13) + rect(-38, -330, 76, 130, "#3d4456", 'rx="14" stroke="#0a0d12" stroke-width="5"') + rect(-26, -300, 52, 42, "#0a0d12") + circ(0, -226, 13, "url(#bronze)")
    return at(x, y, s, b) + mv(f"pulse:.7,{p}", at(x, y, s, rect(-22, -296, 44, 34, "#a9cbe6") + glow(0, -280, 150, 130, .7, "cold"))) + "".join(mv(f"ripple:2.4,{o}", at(x, y, s, circ(0, -280, 210, "none", 'stroke="#a9bcd6" stroke-width="4" opacity=".5"'))) for o in (0, 1.2))


@still("mist")
def anchors():
    b = stone("#39414f", .35) + rect(560, 170, 800, 780, "#030405") + mv("appear:.35,.3", glow(960, 560, 460, 460, .9) + rect(760, 400, 400, 550, "#e3b566", 'opacity=".3" filter="url(#b30)"'))
    slab = lambda x: g(rect(x, 160, 410, 800, "#596070"), 'filter="url(#stone)"') + rect(x, 160, 410, 800, "none", 'stroke="#0a0d12" stroke-width="9"')
    b += mv("slide:-330,0,.35,.85", slab(550) + path(arc(960, 560, 250, 90, 270), "none", 'stroke="url(#bronze)" stroke-width="28"')) + mv("slide:330,0,.35,.85", slab(960) + path(arc(960, 560, 250, -90, 90), "none", 'stroke="url(#bronze)" stroke-width="28"'))
    b += mv("still", path("M0 0 H1920 V1080 H1370 V160 H550 V1080 H0z", "#2a313d", 'filter="url(#stone)"') + rect(550, 160, 820, 800, "none", 'stroke="#0a0d12" stroke-width="16"') + floor(940, "#1a202a", ((760, 400, "#e3b566", .25),)))
    return b + tripod(380, 1040, 1.5, 1.4) + tripod(1540, 1040, 1.5, 1.7) + mv("bob:3,3.9", me(960, 1090, 1.35))


def funicular_():
    b = stone("#262d39", .4) + path("M360 1080 V430 Q960 40 1560 430 V1080z", "#07090d") + path("M360 1080 V430 Q960 40 1560 430 V1080", "none", 'stroke="#4a5265" stroke-width="24"')
    b += path("M820 700 L520 1080 H600 L850 700z M1100 700 L1400 1080 H1320 L1070 700z", "url(#bronzev)") + "".join(rect(840 - i * 52, 730 + i * 58, 240 + i * 104, 14 + i * 3, "#2a2218") for i in range(6))
    b += mv("flicker:.2", glow(960, 520, 620, 460, .8))
    b += path("M700 790 V400 Q960 240 1220 400 V790z", "url(#bronzev)", 'stroke="#d9b77a" stroke-width="6"') + path("M750 740 V450 Q960 330 1170 450 V740z", "#ffdc9a") + "".join(rect(x, 400, 12, 340, "#3a2d1a") for x in (846, 954, 1062)) + rect(750, 660, 420, 80, "#6e3f20") + rect(730, 620, 460, 14, "#8a6a3b")
    return b + mv("flicker:.45", "".join(ell(x, 470, 15, 24, "#fff0cf") + glow(x, 470, 150, 150, .9) for x in (690, 1230))) + steam(600, 1000, 90, 360, 6) + steam(1330, 1000, 90, 360, 7.3)


@still("dust mist")
def waiting_car():
    return funicular_()


@still("mist")
def crew():
    b = funicular_() + line("M850 330 C700 100 300 120 120 640 M1070 330 C1240 90 1640 140 1800 640", "#aeb8c8", 9) + line("M850 330 C700 100 300 120 120 640 M1070 330 C1240 90 1640 140 1800 640", "#fff", 2, 'opacity=".6"')
    return b + mv("bob:3,4.1", reyes(720, 1070, 1.62)) + mv("bob:3,3.5", ellis(1190, 1070, 1.55, "#ffdc9a", -1)) + mv("bob:2,3.8", me(965, 1080, 1.4)) + mv("still", tripod(150, 1080, 1.2, 1.6).split('<g data-anim')[0])


def cabin(outside, lamp=1.0, tilt=0):
    """Inside the bronze car, looking out through the curved front glass."""
    win = "M430 700 V330 Q960 90 1490 330 V700z"
    b = g(outside, 'clip-path="url(#win)"') if outside else ""
    b = f'<clipPath id="win"><path d="{win}"/></clipPath>' + rect(0, 0, 1920, 1080, "#030405") + b
    fr = path("M0 0 H1920 V1080 H0z " + win, "url(#bronzev)", 'fill-rule="evenodd"') + path("M0 0 H1920 V1080 H0z " + win, "#07090d", 'fill-rule="evenodd" opacity=".45"') + path(win, "none", 'stroke="#d9b77a" stroke-width="12"')
    fr += "".join(line(f"M{x} {y0} V700", "#4a3a22", 16) + line(f"M{x - 4} {y0} V700", "#c9a46a", 3) for x, y0 in ((785, 236), (1135, 236)))
    fr += rect(300, 742, 1320, 340, "#2a2013", 'rx="26" stroke="#8a6a3b" stroke-width="7"') + "".join(circ(330 + i * 63, 762, 6, "#c9a46a") for i in range(21))
    fr += rect(0, 820, 270, 260, "#4e2c18", 'rx="30"') + rect(1650, 820, 270, 260, "#4e2c18", 'rx="30"')
    return b, fr


@still("dust")
def lever():
    a, f = cabin(rect(400, 80, 1120, 640, "#0b0e13") + g(rect(400, 80, 1120, 640, "#2c333f"), 'filter="url(#stone)" opacity=".6"') + glow(960, 400, 480, 300, .3))
    b = a + mv("still", f + gauge(560, 900, 100, -150) + gauge(1360, 900, 100, -160))
    b += mv("sway:3,1.6,560,900", circ(560, 900, 6, "#14100a")) + mv("still", rect(900, 850, 120, 200, "#1d170e", 'rx="14"') + line("M960 860 V1030", "#000", 22))
    b += mv("sway:9,7,960,1040", line("M960 1020 L960 800", "#8a5a2e", 26) + line("M954 1020 L954 800", "#e0a56a", 6) + circ(960, 786, 40, "#7c4a26", 'stroke="#e0a56a" stroke-width="6"'))
    return b + mv("flicker:.4", "".join(glow(x, 200, 330, 300, .75) + ell(x, 190, 24, 36, "#fff0cf") for x in (230, 1690))) + mv("bob:3,3.8", reyes(300, 1330, 2.2, "#ffdc9a", 1, False)) + mv("bob:3,4.3", ellis(1620, 1330, 2.2, "#ffdc9a", -1))


@still("dust")
def descent():
    b = g(rect(0, 0, 1920, 1080, "#2f3745"), 'filter="url(#stone)"') + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".5"') + path("M180 -20 H760 L1760 1100 H1080z", "#040608") + line("M180 -20 L1080 1100 M760 -20 L1760 1100", "#59627a", 12, 'filter="url(#torn)"')
    b += line("M420 -20 L1330 1100", "url(#bronze)", 17) + line("M520 -20 L1440 1100", "#8a6a3b", 17) + "".join(line(f"M{430 + i * 84} {-10 + i * 103} l100 0", "#3a2d1a", 15) for i in range(11))
    b += mv("vanish:.45,.3", rect(250, -60, 420, 90, "#ffdc9a", 'filter="url(#b16)"') + glow(450, 0, 500, 260, .9)) + mv("slide:0,70,.2,.5", rect(150, -100, 660, 90, "#454c59", 'stroke="#0a0d12" stroke-width="8"'))
    car = at(0, 0, 1, rect(-130, -170, 260, 190, "url(#bronzev)", 'rx="26" stroke="#d9b77a" stroke-width="5"') + "".join(rect(-112 + i * 78, -136, 66, 84, "#ffdc9a", 'stroke="#2a2013" stroke-width="6"') for i in range(3)) + "".join(ell(-78 + i * 78, -78, 13, 30, "#1a120a") for i in range(3)) + circ(-80, 26, 22, "#0a0d12", 'stroke="#8a6a3b" stroke-width="6"') + circ(80, 26, 22, "#0a0d12", 'stroke="#8a6a3b" stroke-width="6"'), 50.8) + glow(20, 0, 250, 235, .8)
    return b + mv("drift:640,800", g(car, 'transform="translate(640 250)"')) + mv("vanish:.4,.05", line("M450 0 L640 250 M540 0 L700 250", "#aeb8c8", 6))


@still("")
def altimeter():
    b = g(rect(0, 0, 1920, 1080, "#4e2c18"), 'filter="url(#rough)"') + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".55"') + mv("flicker:.45", glow(960, 500, 900, 640, .7))
    b += circ(976, 560, 400, "#000", 'opacity=".5" filter="url(#b16)"') + gauge(960, 540, 390, -110, "sway:0,1,{x},{y}").rsplit('<g data-anim="sway', 1)[0] + "".join(text(960 + 235 * math.cos(math.radians(a)) - 24, 540 + 235 * math.sin(math.radians(a)) + 14, n, 44, "#2a2013") for a, n in ((-200, "10"), (-155, "20"), (-110, "30"), (-65, "40"), (-20, "50"), (24, "--")))
    for i in range(16):
        a = math.radians(-155 + i * 6.6)
        n = line(f"M{960 - 62 * math.cos(a):.0f} {540 - 62 * math.sin(a):.0f} L{960 + 250 * math.cos(a):.0f} {540 + 250 * math.sin(a):.0f}", "#14100a", 21) + circ(960, 540, 35, "#14100a")
        b += mv(f"appear:{i / 16 - .02:.3f},.01" + (f"; vanish:{(i + 1) / 16:.3f},.01" if i < 15 else "") + "; jitter:4", n)
    b += text(850, 700, "METERS", 36, "#2a2013") + mv("still", path("M640 330 Q800 190 1010 180 Q760 290 690 500z", "#fff", 'opacity=".13"'))
    return b + mv("bob:7,.35", path("M250 1080 C290 860 420 700 640 720 C760 740 740 830 660 850 C560 880 540 980 560 1080z M1670 1080 C1630 860 1500 700 1280 720 C1160 740 1180 830 1260 850 C1360 880 1380 980 1360 1080z", "#10151d", 'stroke="#e3b566" stroke-width="4"'))


@still("dust")
def cables():
    b = rect(0, 0, 1920, 1080, "#040608")
    for i in range(12):
        k = .8 ** i
        b += g(rect(f"{960 - 1000 * k:.0f}", f"{430 - 700 * k:.0f}", f"{2000 * k:.0f}", f"{1300 * k:.0f}", ["#39414f", "#2c333f"][i % 2], 'rx="40"'), 'filter="url(#stone)"') + rect(f"{960 - 1000 * k:.0f}", f"{430 - 700 * k:.0f}", f"{2000 * k:.0f}", f"{1300 * k:.0f}", "#000", f'rx="40" opacity="{min(.85, i * .09):.2f}"')
    b += mv("grow:1.6; vanish:.5,.3", glow(960, 420, 120, 90, 1))
    b += path("M260 1080 Q960 720 1660 1080z", "url(#bronze)", 'stroke="#d9b77a" stroke-width="7"') + "".join(circ(x, y, 34, "none", 'stroke="#c9a46a" stroke-width="15"') for x, y in ((700, 878), (1220, 878)))
    b += mv("vanish:.3,.02; jitter:18", line("M700 850 L930 440 M1220 850 L990 440", "#d5deea", 10))
    b += mv("appear:.31,.01; slide:0,-430,.31,.6; vanish:.5,.2", line("M700 850 C560 700 860 640 700 560 S900 500 930 440 M1220 850 C1400 700 1080 660 1230 560 S1010 500 990 440", "#d5deea", 10)) + mv("appear:.3,.01; vanish:.34,.12", "".join(line(f"M{x} 850 l{dx} {dy}", "#ffdc9a", 5) for x in (700, 1220) for dx, dy in ((-60, -50), (50, -70), (0, -90), (80, -20), (-90, -10))) + glow(700, 850, 200, 160, .8) + glow(1220, 850, 200, 160, .8))
    return b + mv("bob:9,.5", ellis(960, 1340, 1.75, "#ffdc9a", 1) + line("M930 880 L880 700", "#05070a", 44))


@still("dust")
def horn_voice():
    b = g(rect(0, 0, 1920, 1080, "#5b4426"), 'filter="url(#rough)"') + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".5"') + "".join(line(f"M{x} 0 V1080", "#1d170e", 9) for x in (300, 1620)) + mv("flicker:.4", glow(900, 420, 960, 620, .7))
    b += rect(520, 640, 880, 330, "#1d170e", 'rx="24" stroke="#c9a46a" stroke-width="8"') + "".join(circ(560 + i * 80, 668, 8, "#c9a46a") for i in range(11))
    wheel = lambda x, r: circ(x, 810, r, "#3d4456", 'stroke="#aeb8c8" stroke-width="7"') + "".join(circ(x, 810, r - 12 - i * 9, "none", 'stroke="#7b879b" stroke-width="3"') for i in range(6)) + circ(x, 810, 20, "url(#bronze)") + line(f"M{x} 790 V{810 - r + 10}", "#e8d9b8", 6)
    b += mv("sway:80,2.6,720,810", wheel(720, 116)) + mv("sway:80,2.6,1200,810", wheel(1200, 90)) + mv("still", line("M720 694 Q960 660 1200 720", "#d5deea", 3) + line("M960 676 L1010 560", "#c9a46a", 10) + path("M945 690 L975 690 L960 712z", "#e8d9b8"))
    b += mv("jitter:7", horn(700, 400, 2.05, -8)) + "".join(mv(f"ripple:2.1,{o}", ell(1250, 330, 520, 400, "none", 'stroke="#ffdc9a" stroke-width="6" opacity=".5"')) for o in (0, .7, 1.4))
    return b


def salt(dx=0):
    b = rect(0, 0, 1920, 1080, "#06080c")
    for x, w, h, c in ((60, 520, 760, "#8b93a3"), (620, 460, 560, "#6b7385"), (1120, 620, 840, "#969eae"), (1660, 420, 600, "#6b7385")):
        b += g(path(f"M{x} 1080 C{x + 20} {1080 - h} {x + w * .3:.0f} {1040 - h} {x + w * .5:.0f} {1030 - h} S{x + w - 20} {1100 - h} {x + w} 1080z", c), 'filter="url(#stone)"')
    b += "".join(line(d, "#1a1410", w) + line(d, "#4a3a2a", w * .3, 'transform="translate(-6 -5)"') for d, w in (("M-20 300 C300 220 420 420 700 330 S1100 200 1300 340 S1700 420 1960 260", 52), ("M-20 640 C260 560 500 760 760 620 S1200 700 1960 560", 40), ("M620 -20 C560 160 700 260 640 420", 34), ("M1180 -20 C1260 200 1120 300 1220 520 S1160 820 1240 1100", 30)))
    return b


@still("dust")
def salt_domes():
    a, f = cabin("")
    s = mv("grow:1.35", g(salt(), 'transform="translate(230 40) scale(.76)"')) + "".join(mv(f"pass:0,-900,1.1,{o}", rect(430, 700, 1060, 22, "#0a0805")) for o in (0, .37, .74))
    b = a + s + mv("pulse:.3,3", path("M700 720 L380 60 H1540 L1220 720z", "url(#warm)", 'opacity=".55" filter="url(#b30)"')) + mv("still", f + gauge(560, 900, 90, -60) + gauge(1360, 900, 90, -40))
    return b + mv("flicker:.4", "".join(glow(x, 200, 300, 270, .6) + ell(x, 190, 22, 34, "#fff0cf") for x in (230, 1690))) + mv("bob:4,2.2", me(960, 1420, 2.3, "#d5deea")) + mv("bob:4,2.6", ellis(620, 1430, 2.2, "#d5deea"))


@still("dust")
def fossil_roots():
    b = salt() + mv("slide:260,60,0,1", ell(760, 480, 620, 470, "url(#warm)", 'opacity=".85"') + ell(760, 480, 300, 230, "url(#cold)", 'opacity=".6"'))
    b += "".join(mv(f"pulse:.9,{2 + i * .4:.1f},{i}", path(f"M{x} {y - 14} L{x + 4} {y - 3} L{x + 15} {y} L{x + 4} {y + 3} L{x} {y + 14} L{x - 4} {y + 3} L{x - 15} {y} L{x - 4} {y - 3}z", "#fff")) for i, (x, y) in enumerate(((300, 420), (820, 640), (1420, 330), (1560, 700), (540, 760), (1010, 560))))
    b += mv("still", line("M-40 1000 L1960 860", "url(#bronze)", 26) + line("M-40 1090 L1960 950", "#8a6a3b", 26))
    return b


@still("dust")
def radio_dead():
    a, f = cabin(rect(400, 80, 1120, 640, "#020304"))
    b = a + mv("still", f + gauge(560, 900, 90, 20) + gauge(1360, 900, 90, 30)) + mv("flicker:.75", "".join(glow(x, 200, 330, 300, .7) + ell(x, 190, 22, 34, "#fff0cf") for x in (230, 1690)))
    b += mv("bob:3,4", reyes(960, 1500, 3.0, "#ffdc9a", 1, False)) + mv("still", rect(1060, 770, 74, 120, "#141a24", 'rx="10" stroke="#5a6272" stroke-width="5"') + line("M1118 770 V650", "#141a24", 14) + "".join(line(f"M1076 {y} h42", "#5a6272", 5) for y in (800, 816, 832)))
    return b + mv("blink:1.2", circ(1097, 866, 9, "#d2483a") + glow(1097, 866, 70, 70, .8, "red"))


@still("dust mist")
def dark_tunnel():
    b = rect(0, 0, 1920, 1080, "#020304")
    for i in range(10):
        k = .76 ** i
        b += g(path(f"M{960 - 1100 * k:.0f} {560 + 700 * k:.0f} V{560 - 150 * k:.0f} A{1100 * k:.0f} {620 * k:.0f} 0 0 1 {960 + 1100 * k:.0f} {560 - 150 * k:.0f} V{560 + 700 * k:.0f}z", ["#39414f", "#2f3744"][i % 2], f'stroke="#07090d" stroke-width="{12 * k:.0f}"'), 'filter="url(#stone)"') + path(f"M{960 - 1100 * k:.0f} {560 + 700 * k:.0f} V{560 - 150 * k:.0f} A{1100 * k:.0f} {620 * k:.0f} 0 0 1 {960 + 1100 * k:.0f} {560 - 150 * k:.0f} V{560 + 700 * k:.0f}z", "#000", f'opacity="{min(.9, .1 + i * .1):.2f}"')
    b += path("M880 600 L300 1080 H420 L910 600z M1040 600 L1620 1080 H1500 L1010 600z", "url(#bronzev)") + mv("grow:1.25; vanish:.55,.4", glow(960, 700, 900, 520, .6))
    return b + mv("appear:.6,.35", ell(960, 560, 26, 74, "#0b0d10") + circ(952, 512, 3, "#e8d9b8") + circ(968, 512, 3, "#e8d9b8")) + mv("still", path("M0 1080 Q960 900 1920 1080z", "url(#bronze)", 'opacity=".9"'))


def frosted(hand):
    b = rect(0, 0, 1920, 1080, "#0d141c") + glow(960, 540, 900, 640, .35, "cold") + g(rect(260, 60, 1400, 1080, "#7f93a8"), 'filter="url(#rough)" opacity=".5"')
    b += "".join(line(f"M{x0} {y0} l{dx} {dy} m{-dx * .5:.0f} {-dy * .5:.0f} l{dy * .4:.0f} {-dx * .4:.0f} m{-dy * .2:.0f} {dx * .2:.0f} l{dy * .3:.0f} {dx * .3:.0f}", "#dbe8f2", 4, 'opacity=".5"') for x0, y0, dx, dy in ((280, 90, 150, 110), (280, 420, 170, -40), (290, 860, 160, -120), (1640, 110, -170, 120), (1640, 520, -190, 30), (1630, 900, -160, -130), (700, 70, 60, 130), (1180, 70, -40, 150)))
    return b


def long_hand(c, w=1.0):
    d = [("M880 760 C860 640 800 500 740 330", 40), ("M930 740 C920 600 890 420 870 210", 42), ("M985 740 C990 590 1000 400 1010 180", 42), ("M1035 750 C1060 610 1100 440 1140 250", 40), ("M860 830 C780 800 690 740 610 640", 40)]
    return "".join(line(p, c, k * w) for p, k in d) + ell(950, 820, 110 * w, 130 * w, c)


@still("dust")
def handprint():
    b = frosted(1) + mv("appear:.42,.22", g(long_hand("#0a1118"), 'opacity=".78" filter="url(#b4)"') + g(long_hand("#e6f1f8", .3), 'opacity=".12" filter="url(#b8)"'))
    b += drips((742, 350, 500, 6, 2), (1012, 220, 600, 7.5, 1), (1138, 280, 560, 8.5, 4)) + mv("still", path("M0 0 H1920 V1080 H0z M260 1080 V60 H1660 V1080z", "url(#bronzev)", 'fill-rule="evenodd"') + rect(260, 60, 1400, 1100, "none", 'stroke="#d9b77a" stroke-width="12"') + "".join(circ(130, 100 + i * 120, 14, "#c9a46a") + circ(1790, 100 + i * 120, 14, "#c9a46a") for i in range(9)))
    return b + mv("flicker:.5", glow(130, 300, 420, 420, .5) + glow(1790, 300, 420, 420, .5)) + mv("bob:4,2.4", reyes(420, 1500, 2.9, "#dbe8f2", 1, False) + rifle(640, 900, 2.6, -14))


@still("dust")
def frost():
    b = frosted(0) + mv("grow:.72; appear:0,.6", g(ell(960, 560, 700, 430, "#cfe0ec", 'opacity=".2"'), 'filter="url(#b30)"')) + mv("still", path("M0 0 H1920 V1080 H0z M260 1080 V60 H1660 V1080z", "url(#bronzev)", 'fill-rule="evenodd"') + rect(260, 60, 1400, 1100, "none", 'stroke="#d9b77a" stroke-width="12"'))
    b += mv("flicker:.3", glow(130, 300, 420, 420, .5) + glow(1790, 300, 420, 420, .5)) + mv("bob:3,3", ellis(1240, 1500, 2.9, "#dbe8f2", -1))
    return b + mv("bob:3,3", line("M1080 900 L820 640", "#05070a", 66) + rect(700, 560, 150, 96, "#141a24", 'rx="12" stroke="#5a6272" stroke-width="6" transform="rotate(20 780 600)"')) + mv("blink:1.7", text(730, 640, "-20", 46, "#9fd0ee", 'transform="rotate(20 780 600)"')) + drips((600, 120, 860, 7, 0), (1500, 200, 760, 8, 3))


# Chapter 3 -------------------------------------------------------------------
def building(x, y, w, h, seed, c="#4a5463"):
    rnd = random.Random(seed)
    b = rect(x, y, w, h, c) + rect(x - 8, y - 14, w + 16, 20, "#5f6a7b") + rect(x, y + h * .3, w, 7, "#8a6a3b", 'opacity=".8"')
    b += path(f"M{x + w * .38:.0f} {y + h} V{y + h * .66:.0f} Q{x + w * .5:.0f} {y + h * .52:.0f} {x + w * .62:.0f} {y + h * .66:.0f} V{y + h}z", "#0a0e14")
    return b + "".join(line(f"M{x + w * k:.0f} {y + 8} V{y + h}", "#0c1118", 3, 'opacity=".5"') for k in (.2, .8)) + rect(x + w * rnd.uniform(.05, .6), y + h * .12, w * .3, 5, "#cfe6ee", 'opacity=".5"')


@still("mist")
def glass_opens():
    b = rect(0, 0, 1920, 1080, "#0d1520") + glow(960, 460, 900, 700, .9, "brine") + "".join(tube(420 + i * 60, 200 + i * 66, 1080 - i * 120, 20 - i * 2) for i in range(4)) + "".join(building(560 + i * 170, 520 + (i % 2) * 30, 140, 200, i, "#54606f") for i in range(5)) + path("M300 730 H1620 V1080 H300z", "#7f8c9c", 'filter="url(#stone)"')
    d = lambda x: g(rect(x, 40, 710, 1060, "#7f93a8"), 'filter="url(#rough)"') + rect(x, 40, 710, 1060, "none", 'stroke="#c9a46a" stroke-width="26"') + rect(x + (640 if x < 900 else 20), 500, 40, 130, "url(#bronzev)", 'rx="12"')
    b += mv("slide:-640,0,.2,.6", d(250)) + mv("slide:640,0,.2,.6", d(960))
    b += mv("still", rect(0, 0, 250, 1080, "url(#bronzev)") + rect(1670, 0, 250, 1080, "url(#bronzev)") + rect(0, 0, 1920, 46, "#4a3a22")) + mv("vanish:.45,.3", glow(960, 560, 760, 560, .25, "cold"))
    return b + mv("slide:120,-60,.55,1; bob:4,1.6", reyes(700, 1200, 2.0, "#cfe6ee")) + mv("bob:3,3.4", me(1240, 1240, 1.9, "#cfe6ee", -1))


def cavern_(near=True):
    b = rect(0, 0, 1920, 1080, "#0a1017") + g(path("M0 0 H1920 V360 Q1700 250 1500 330 Q1240 180 960 260 Q660 170 430 320 Q220 240 0 380z", "#2b3442"), 'filter="url(#stone)"') + glow(960, 520, 1200, 560, .75, "brine")
    for i in range(6):  # terraces far to near
        y, k = 430 + i * 72, .42 + i * .13
        c = ["#4c5a6b", "#465364", "#404c5c", "#384353", "#2f3947", "#262f3b"][i]
        b += path(f"M{960 - 1500 * k:.0f} {y + 26} Q960 {y - 34} {960 + 1500 * k:.0f} {y + 26} V1080 H{960 - 1500 * k:.0f}z", c, 'filter="url(#stone)"')
        n = 15 - i
        for j in range(n):
            if (j * 7 + i * 3) % 5 == 0 or abs(j - n / 2) < .9:
                continue
            w = 78 * k + 20
            b += building(960 - 1500 * k * .8 + j * 2400 * k / n, y - 50 * k - 28 + abs(j - n / 2) * 2, w, 74 * k + 30, i * 20 + j, c)
        b += path(f"M{960 - 26 * k:.0f} {y - 4} H{960 + 26 * k:.0f} L{960 + 44 * k:.0f} {y + 72} H{960 - 44 * k:.0f}z", "#8493a5", 'opacity=".55"') + line(f"M{960 - 1500 * k:.0f} {y + 26} Q960 {y - 34} {960 + 1500 * k:.0f} {y + 26}", "#a9c4d2", 3, 'opacity=".5"')
    for x0, y0, w in ((180, 150, 620), (900, 110, 700), (420, 250, 520), (1120, 230, 640), (740, 320, 420)):
        b += line(f"M{x0 + 40} 0 V{y0} M{x0 + w - 40} 0 V{y0}", "#5b4a30", 6) + tube(x0, y0, w, 20)
    return b + mv("pulse:.35,6", "".join(glow(x, y, 420, 130, .6, "brine") for x, y in ((490, 160), (1250, 120), (680, 260), (1440, 240))))


@still("mist")
def cavern():
    b = cavern_() + drips((600, 270, 700, 3.3, 0), (1300, 250, 760, 4.1, 1.7))
    b += mv("still", path("M0 1080 V950 Q960 900 1920 950 V1080z", "#10161f", 'filter="url(#stone)"') + rect(0, 900, 1920, 26, "#59677a") + "".join(rect(40 + i * 120, 924, 40, 70, "#3a4553") for i in range(16)))
    return b + mv("bob:2,3.5", me(860, 1075, .95, "#cfe6ee")) + mv("bob:2,3.9", reyes(1000, 1078, 1.0, "#cfe6ee")) + mv("bob:2,4.2", ellis(1130, 1075, .95, "#cfe6ee"))


@still("dust")
def slabs():
    b = stone("#5a6676", .3) + glow(960, 200, 1100, 420, .6, "brine") + floor(420, "#7a8796") + path("M560 560 H1360 L1500 900 H420z", "#030405")
    b += mv("slide:0,260,.02,.36; vanish:.3,.08", g(rect(700, 470, 520, 330, "url(#bronzev)", 'rx="60" stroke="#d9b77a" stroke-width="7"') + rect(750, 500, 420, 120, "#ffdc9a", 'rx="20"') + glow(960, 560, 380, 200, .8)))
    b += mv("still", path("M420 900 H1500 L1620 1080 H300z", "#66717f", 'filter="url(#stone)"') + "".join(line(f"M{440 + i * 75} 930 h50", "#07090d", 10) for i in range(14)))
    b += mv("slide:404,0,.36,.72", g(path("M150 560 H556 V900 H24z", "#8b98a8"), 'filter="url(#stone)"')) + mv("slide:-404,0,.36,.72", g(path("M1364 560 H1770 L1896 900 H1364z", "#8b98a8"), 'filter="url(#stone)"'))
    b += mv("still", path("M0 556 H556 L416 904 H0z M1364 556 H1920 V904 H1504z", "#5f6b7a", 'filter="url(#stone)"')) + "".join(steam(x, 950, 70, 230, p, .35) for x, p in ((520, 4), (900, 5.1), (1330, 4.6)))
    return b + mv("bob:3,3.2", me(360, 1090, 1.75, "#cfe6ee"))


@still("mist")
def avenue():
    b = rect(0, 0, 1920, 1080, "#0b121a") + glow(960, 430, 760, 520, 1, "brine") + path("M0 1080 L820 560 H1100 L1920 1080z", "#7a8796", 'filter="url(#stone)"')
    for m in (lambda x: x, lambda x: 1920 - x):
        for i in range(5, -1, -1):
            k = .66 ** i
            x0, x1 = 860 - 860 * k, 860 - 860 * k * .72
            y0, y1, h0, h1 = 540 - 560 * k, 540 - 560 * k * .72, 540 + 520 * k, 540 + 520 * k * .72
            b += path(f"M{m(x0):.0f} {y0:.0f} L{m(x1):.0f} {y1:.0f} V{h1:.0f} L{m(x0):.0f} {h0:.0f}z", ["#5a6778", "#4d5969"][i % 2], 'filter="url(#stone)"') + line(f"M{m(x0):.0f} {y0 + 90 * k:.0f} L{m(x1):.0f} {y1 + 65 * k:.0f}", "#b0813f", 13 * k)
            b += path(f"M{m(x0 + 90 * k):.0f} {h0 - 60 * k:.0f} V{540 + 40 * k:.0f} Q{m(x0 + 130 * k):.0f} {540 - 40 * k:.0f} {m(x0 + 170 * k):.0f} {540 + 30 * k:.0f} V{h0 - 108 * k:.0f}z", "#0a0f16")
            b += horn(m(x1 + 6 * k), y1 + 190 * k, .62 * k, 12 if m(0) == 0 else 168)
    b += "".join(tube(960 - 560 * k, 300 - 300 * k, 1120 * k, 24 * k) for k in (1, .62, .38, .23)) + mv("pulse:.4,5", glow(960, 60, 900, 230, .7, "brine"))
    for o in (0, 1, 2):
        b += mv(f"ripple:5,{o * .5}", ell(470, 330, 300, 240, "none", 'stroke="#ffdc9a" stroke-width="5" opacity=".5"')) + mv(f"ripple:5,{o * .5 + 1.4}", ell(1450, 330, 300, 240, "none", 'stroke="#ffdc9a" stroke-width="5" opacity=".5"'))
    return b + mv("slide:0,-60,0,1; bob:4,1.2", reyes(850, 1010, 1.05, "#cfe6ee") + me(970, 1040, 1.05, "#cfe6ee") + ellis(1095, 1030, 1.05, "#cfe6ee"))


def fly(x, y, s, wing, bob):
    w = "M0 0 C-60 -110 -230 -170 -300 -120 C-320 -70 -180 -10 0 0z M0 6 C-70 40 -220 70 -270 30 C-250 -10 -110 -20 0 6z"
    wings = g(path(w, "#7fb0c8", 'opacity=".35" stroke="#c9a46a" stroke-width="5"') + line("M0 0 L-250 -120 M0 4 L-230 30", "#c9a46a", 3)) + g(path(w, "#7fb0c8", 'opacity=".35" stroke="#c9a46a" stroke-width="5"') + line("M0 0 L-250 -120 M0 4 L-230 30", "#c9a46a", 3), 'transform="scale(-1 1)"')
    body = path("M-20 -40 Q0 -64 20 -40 L26 40 L10 250 H-10 L-26 40z", "url(#bronzev)", 'stroke="#1d170e" stroke-width="5"') + "".join(line(f"M{-22 + i} {60 + i * 28} H{22 - i}", "#1d170e", 5) for i in range(7)) + circ(0, -66, 40, "url(#bronze)", 'stroke="#1d170e" stroke-width="5"') + circ(0, -66, 24, "#0a0d12", 'stroke="#d9b77a" stroke-width="5"')
    body += line("M-14 0 q-60 40 -40 90 M14 0 q60 40 40 90 M-18 20 q-80 60 -50 130 M18 20 q80 60 50 130", "#8a6a3b", 6)
    return mv(f"jitter:9; pulse:.6,.21; bob:{bob},{x % 7}", at(x, y, s, wings)) + mv(f"bob:{bob},{x % 7}", at(x, y, s, body)) + mv(f"bob:{bob},{x % 7}; blink:{wing}", at(x, y, s, circ(0, -66, 13, "#dff3ff") + glow(0, -66, 120, 120, .9, "cold")))


@still("dust")
def skimmers():
    b = g(cavern_().split('<g data-anim')[0], 'filter="url(#b8)" opacity=".8"') + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".35"')
    return b + fly(1010, 470, 1.65, 1.9, "14,2.3") + fly(420, 330, .72, 2.4, "10,1.9") + fly(1560, 300, .6, 1.6, "10,2.7") + mv("bob:3,3.8", ellis(330, 1420, 2.4, "#cfe6ee"))


@still("mist")
def fountain():
    b = rect(0, 0, 1920, 1080, "#101822") + glow(960, 260, 1100, 460, .8, "brine")
    b += "".join(path(f"M{i * 240 - 20} 700 V250 Q{i * 240 + 100} 110 {i * 240 + 220} 250 V700z", "#0a1018") + rect(i * 240 - 32, 200, 26, 500, "#69778a") for i in range(9)) + path("M0 120 H1920 V206 H0z", "#5f6c7e", 'filter="url(#stone)"') + floor(690, "#6b7888", ((760, 400, "#cfe6ee", .25),))
    b += ell(960, 960, 560, 92, "#8b98a8", 'stroke="#2b3442" stroke-width="7"') + ell(960, 940, 505, 72, "#d8cfb0") + mv("pulse:.5,3", ell(960, 940, 380, 48, "#efe6c8"))
    b += rect(915, 520, 90, 410, "url(#bronzev)") + "".join(path(f"M{960 - r} {y} Q960 {y + d} {960 + r} {y} L{960 + r * .3:.0f} {y + d * .9:.0f} H{960 - r * .3:.0f}z", "url(#bronzev)", 'stroke="#d9b77a" stroke-width="5"') for r, y, d in ((270, 690, 130), (160, 500, 90))) + horn(960, 470, .55, -90)
    for x, y0, y1, w in ((700, 700, 930, 34), (1220, 700, 930, 34), (806, 510, 690, 24), (1114, 510, 690, 24)):
        b += line(f"M{x} {y0} V{y1}", "#e3d9b8", w) + "".join(mv(f"pass:0,{y1 - y0 - 50},.9,{o}", ell(x, y0 + 20, w * .36, 22, "#fff8e0", 'opacity=".8"')) for o in (0, .45))
    b += rings((960, 945, 300, 3, 0), (960, 945, 300, 3, 1.5)) + steam(760, 880, 90, 380, 5.5, .22) + steam(1120, 880, 90, 380, 6.4, .22)
    return b + mv("bob:3,3.6", me(420, 1090, 1.7, "#cfe6ee"))


def alcove_row(lit=1.0):
    b = stone("#66737f", .35) + glow(960, 60, 1300, 380, .7, "brine") + tube(120, 60, 1680, 26) + floor(900, "#5a6675", ((300, 1300, "#cfe6ee", .16),))
    for i in range(5):
        x = 200 + i * 380
        b += path(f"M{x - 140} 900 V360 Q{x} 170 {x + 140} 360 V900z", "#0c121a", 'stroke="#8a97a6" stroke-width="13"') + rect(x - 128, 690, 256, 210, "#4c5866", 'filter="url(#stone)"')
    return b


@still("dust")
def alcoves():
    b = alcove_row() + mv("sway:7,8,960,1300", ell(960, 560, 300, 380, "url(#warm)", 'opacity=".55"'))
    b += "".join(mv(f"bob:2.5,{5 + i * .6:.1f}", citizen(200 + i * 380, 690, .98, .95)) for i in range(5))
    return b + mv("bob:3,3.4", reyes(1180, 1330, 2.0, "#cfe6ee") + "") + mv("bob:3,3.9", me(720, 1330, 1.9, "#cfe6ee"))


@still("dust")
def citizen_close():
    b = rect(0, 0, 1920, 1080, "#0a0f15") + path("M420 1080 V430 Q960 -160 1500 430 V1080z", "#131b25", 'stroke="#8a97a6" stroke-width="34" filter="url(#stone)"') + glow(960, 420, 760, 620, .5, "brine")
    b += mv("bob:4,6", citizen(960, 1150, 3.15))
    for i, (x0, y0, dy) in enumerate(((880, 620, 210), (1015, 610, 230), (925, 700, 180), (985, 690, 200))):
        b += mv(f"pass:{(-1) ** i * 22},{dy},3.4,{i * .8}", ell(x0, y0, 10, 15, "#bfeaf7", 'opacity=".85"') + glow(x0, y0, 46, 46, .8, "brine"))
    b += mv("pulse:.8,2.3", ell(960, 424, 26, 6, "#1d2422")) + mv("jitter:4", "".join(circ(x, 337, 6, "#f4fbff") for x in (922, 998)))
    return b + mv("still", text(330, 1010, "", 10)) + mv("pulse:.6,4.7", glow(960, 60, 900, 260, .5, "brine"))


@still("dust")
def counting():
    b = rect(0, 0, 1920, 1080, "#0c131c") + glow(960, 470, 560, 460, .9, "brine") + path("M0 1080 L860 560 H1060 L1920 1080z", "#55616f", 'filter="url(#stone)"')
    for sx in (0, 1):
        for i in range(6, -1, -1):
            k = .72 ** i
            x = 960 + (1 if sx else -1) * (60 + 860 * k)
            b += path(f"M{x - 130 * k:.0f} {540 + 420 * k:.0f} V{540 - 160 * k:.0f} Q{x:.0f} {540 - 380 * k:.0f} {x + 130 * k:.0f} {540 - 160 * k:.0f} V{540 + 420 * k:.0f}z", "#0a0f15", f'stroke="#7f8c9c" stroke-width="{12 * k:.0f}"') + rect(f"{x - 120 * k:.0f}", f"{540 + 190 * k:.0f}", f"{240 * k:.0f}", f"{230 * k:.0f}", "#414c5a")
            c = citizen(round(x), round(540 + 190 * k), round(1.0 * k, 3), .55 + .45 * k)
            b += mv(f"bob:2,{4.3 + i * .4 + sx * .3:.1f}", c)
    for i, (x, y, s) in enumerate(((700, 330, "14,209"), (1120, 260, "BASIN 4"), (860, 200, "1,206"), (1190, 400, "14,210"), (640, 190, "1,207"))):
        b += mv(f"pulse:1,{4 + i * .7:.1f},{i}; drift:0,-46", text(x, y, s, 40, "#bfe0ee"))
    return b + mv("bob:3,2.4", ellis(960, 1090, 1.3, "#cfe6ee"))


@still("mist")
def ramp():
    b = cavern_() + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".25"')
    b += mv("still", path("M0 0 H700 L560 1080 H0z", "#5a6676", 'filter="url(#stone)"') + line("M700 0 L560 1080", "#a9c4d2", 5, 'opacity=".6"') + path("M560 1080 L640 760 L1920 900 V1080z", "#6b7888", 'filter="url(#stone)"') + horn(640, 250, .9, 8))
    b += mv("appear:.45,.25", g(at(0, 0, .52, long_hand("#c3dbe6")), 'transform="translate(-180 330)" opacity=".4" filter="url(#b4)"'))
    b += fly(1400, 330, .55, 1.7, "9,2.1") + fly(1690, 470, .42, 2.3, "9,2.8")
    return b + mv("slide:260,40,0,1; bob:4,1.3", me(860, 1040, 1.25, "#cfe6ee") + reyes(1130, 1050, 1.25, "#cfe6ee"))


@still("mist")
def plaza():
    b = rect(0, 0, 1920, 1080, "#0c141d") + glow(960, 330, 1000, 520, 1, "brine") + "".join(building(x, y, w, h, i, c) for i, (x, y, w, h, c) in enumerate(((-30, 160, 330, 460, "#3d4958"), (330, 260, 240, 340, "#4c5969"), (1350, 260, 240, 340, "#4c5969"), (1620, 160, 330, 460, "#3d4958"), (620, 340, 180, 250, "#5c6a7b"), (1120, 340, 180, 250, "#5c6a7b"))))
    b += floor(600, "#8492a2") + "".join(line(d, "#33404e", 5) for d in ("M960 600 V1080", "M700 600 L0 1000", "M1220 600 L1920 1000", "M0 720 H1920", "M0 880 H1920"))
    b += path("M640 800 L760 740 H1160 L1280 800 L1160 880 H760z", "#a3b1bf", 'stroke="#2b3846" stroke-width="6"') + path("M700 800 L790 758 H1130 L1220 800 L1130 850 H790z", "#0c1a24") + mv("pulse:.6,4", path("M700 800 L790 758 H1130 L1220 800 L1130 850 H790z", "#9fd6ea", 'opacity=".55"'))
    b += path("M905 800 L925 520 H995 L1015 800z", "#8492a2", 'filter="url(#stone)"') + ell(960, 516, 90, 20, "url(#bronze)") + drips((930, 530, 260, 1.4, 0), (990, 530, 260, 1.7, .7)) + rings((960, 805, 190, 2.6, 0), (960, 805, 190, 2.6, 1.3))
    b += line("M1180 930 L1330 900", "#2f6db0", 13) + line("M1330 900 l22 -14", "#d5deea", 13) + mv("pulse:.6,2.2", glow(1260, 916, 160, 60, .9))
    return b + mv("bob:3,3.3", ellis(500, 1080, 1.4, "#cfe6ee")) + mv("sway:3,6,520,860", path("M540 850 L1380 830 L1370 980z", "url(#warm)", 'opacity=".5" filter="url(#b8)"'))


@still("dust")
def prybar():
    b = g(rect(0, 0, 1920, 1080, "#8492a2"), 'filter="url(#stone)"') + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".32"') + "".join(line(d, "#2b3846", 8) for d in ("M0 240 L1920 160", "M640 0 L560 1080", "M1500 0 L1560 1080")) + mv("sway:3,7,300,-300", glow(960, 560, 900, 620, .7))
    b += line("M396 846 L1480 420", "#000", 74, 'opacity=".5" filter="url(#b8)"') + line("M380 820 L1470 396", "#1d4a7c", 66) + line("M372 802 L1462 378", "#5b95d0", 12) + line("M1470 396 L1590 330 L1640 250", "#aeb8c8", 58) + line("M1462 380 L1580 316 L1624 244", "#eef3f9", 9) + line("M380 820 L640 719", "#14181f", 80)
    b += "".join(line(f"M{420 + i * 34} {768 - i * 13} l24 62", "#2b3040", 7) for i in range(7)) + "".join(ell(x, y, rx, 10, "#aeb8c8", f'transform="rotate(-21 {x} {y})"') for x, y, rx in ((900, 610, 28), (1130, 540, 18), (1300, 456, 34)))
    b += "".join(mv(f"bob:14,{p}; pulse:.7,{p}", path(f"M{x} {y} q-40 -70 0 -130 q40 -60 0 -130", "none", 'stroke="#ffdc9a" stroke-width="22" opacity=".16" filter="url(#b8)"')) for x, y, p in ((800, 600, 3.4), (1080, 500, 4.1), (1330, 400, 3.7)))
    return b + mv("slide:-190,0,.45,.8", g(path("M1130 1300 L1130 1120 C1110 960 1080 880 1010 800 C980 760 1000 730 1040 750 L1110 800 C1080 740 1050 690 1070 660 C1090 640 1120 660 1140 700 L1180 770 C1170 710 1160 660 1190 650 C1220 645 1230 680 1240 730 L1260 790 C1270 750 1290 730 1310 745 C1340 770 1330 900 1350 1120 V1300z", "#10151d", 'stroke="#e3b566" stroke-width="5"'), 'transform="translate(0 -130)"'))


@still("dust")
def needle():
    b = rect(0, 0, 1920, 1080, "#0a0f15") + glow(960, 540, 1000, 700, .5, "brine") + g(path("M-60 760 L1980 420 V820 L-60 1180z", "#20262f"), 'filter="url(#rough)"') + "".join(line(f"M{60 + i * 170} {750 - i * 28} l70 330", "#0a0d12", 20) + line(f"M{74 + i * 170} {748 - i * 28} l70 330", "#4a5265", 5) for i in range(12))
    b += mv("pulse:.35,3.6", ell(930, 690, 150, 84, "url(#amber)", 'opacity=".9"') + ell(890, 660, 46, 17, "#fff3d6", 'opacity=".8"') + glow(930, 690, 330, 230, .6))
    b += mv("sway:1.6,4,930,690", line("M930 690 C1060 540 1190 400 1390 260", "#0c1c10", 34) + line("M930 690 C1060 540 1190 400 1390 260", "#4f9a4a", 24) + line("M926 680 C1056 530 1186 390 1384 252", "#b6e79a", 6) + path("M1378 248 L1424 224 L1398 272z", "#4f9a4a"))
    return b + mv("bob:5,5; pulse:.5,3", glow(1240, 400, 420, 330, .35, "cold")) + "".join(mv(f"pass:{dx},-330,{p},{o}", circ(x, 640, 4, "#d6f3c8", 'opacity=".7"')) for x, dx, p, o in ((1000, 60, 6, 0), (1160, -40, 7, 2), (820, 80, 8, 4)))


# Chapter 4 -------------------------------------------------------------------
@still("mist")
def dome():
    b = rect(0, 0, 1920, 1080, "#0c141d") + glow(960, 300, 1000, 460, .9, "brine") + path("M420 520 A540 400 0 0 1 1500 520z", "#5c6a7b", 'filter="url(#stone)"') + "".join(line(f"M960 120 Q{960 + dx * .8:.0f} 220 {960 + dx} 520", "#2b3846", 6) for dx in (-480, -300, -110, 110, 300, 480)) + rect(360, 510, 1200, 60, "#8492a2") + rect(400, 570, 1120, 300, "#4a5767", 'filter="url(#stone)"')
    b += "".join(rect(430 + i * 150, 570, 54, 300, "#8b98a8", 'filter="url(#stone)"') for i in range(8)) + path("M810 870 V680 Q960 560 1110 680 V870z", "#0a0f16") + mv("flicker:.3", path("M810 870 V680 Q960 560 1110 680 V870z", "url(#warm)", 'opacity=".8"') + glow(960, 780, 320, 230, .6))
    b += "".join(line(f"M{900 + i * 24} 548 q-6 -20 0 -30 M{900 + i * 24} 540 l-8 -8 M{900 + i * 24} 540 l8 -8", "#e3b566", 4) for i in range(6)) + "".join(rect(620 - i * 62, 870 + i * 36, 680 + i * 124, 38, ["#8492a2", "#6b7888"][i % 2], 'stroke="#2b3846" stroke-width="3"') for i in range(6))
    b += "".join(line(d, "#4f8fd8", 13, 'filter="url(#torn)"') for d in ("M700 1000 l90 -14", "M880 930 l70 -12", "M940 886 l50 -8"))
    return b + mv("slide:30,-60,0,1; bob:4,1.2", me(1160, 1060, 1.15, "#cfe6ee", -1) + reyes(1330, 1070, 1.15, "#cfe6ee", -1)) + "".join(mv(f"fall:900,{p},{o}", circ(x, 40, 4, "#fff", 'opacity=".5"')) for x, p, o in ((500, 9, 0), (1450, 11, 4)))


@still("")
def lanterns():
    b = g(rect(0, 0, 1920, 1080, "#7a6c50"), 'filter="url(#rough)"') + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".5"') + rect(300, 90, 1320, 660, "#e8d3a0") + glow(960, 420, 900, 520, .8)
    b += "".join(line(f"M{x} 750 V{y} m0 60 l-50 -60 m50 100 l60 -70 m-60 140 l-70 -50", "#1a140c", 13) for x, y in ((420, 420), (1500, 380), (1330, 480))) + mv("pulse:.25,5", circ(960, 250, 92, "#0c0906") + circ(960, 250, 108, "none", 'stroke="#0c0906" stroke-width="5" stroke-dasharray="14 18"'))
    b += "".join(mv(f"pass:-60,560,{p},{o}", circ(x, 110, r, "#1a140c", 'opacity=".7"')) for x, r, p, o in [(R.randint(380, 1600), R.randint(3, 7), R.uniform(7, 11), R.uniform(0, 9)) for _ in range(20)])
    fam = "".join(at(x, 744, s, path("M-13 -266 C-36 -262 -50 -252 -53 -228 L-60 0 H60 L53 -228 C50 -252 36 -262 13 -266z", "#1a140c") + ell(0, -291, 20, 23, "#1a140c")) for x, s in ((800, .72), (880, .7), (930, .4), (985, .34), (1080, .68)))
    b += mv("appear:.3,.2; bob:3,2.2", fam) + mv("jitter:9; flicker:.18", rect(300, 90, 1320, 660, "#fff0c8", 'opacity=".22"'))
    b += mv("still", path("M0 0 H1920 V1080 H0z M300 90 H1620 V750 H300z", "#1c1812", 'fill-rule="evenodd" opacity=".88"') + rect(290, 80, 1340, 680, "none", 'stroke="#8a6a3b" stroke-width="13"'))
    b += mv("still", rect(840, 850, 240, 190, "url(#bronzev)", 'rx="20" stroke="#d9b77a" stroke-width="5"') + circ(960, 850, 60, "url(#bronze)")) + mv("flicker:.4", glow(960, 850, 230, 190, 1) + path("M930 840 L300 750 H1620 L990 840z", "url(#warm)", 'opacity=".28"')) + mv("sway:70,3,700,930", circ(700, 930, 74, "#3d4456", 'stroke="#c9a46a" stroke-width="7"') + line("M700 930 V870", "#e8d9b8", 6))
    return b + mv("bob:3,3.7", me(430, 1230, 2.0, "#ffdc9a")) + mv("bob:3,4.1", reyes(1500, 1240, 2.05, "#ffdc9a", -1))


@still("mist")
def spiral():
    b = rect(0, 0, 1920, 1080, "#07090d") + g(circ(960, 540, 1100, "#4a5461"), 'filter="url(#stone)"')
    for i in range(30):
        a, r = math.radians(i * 24 - 90), 620 * .925 ** i
        a2 = a + math.radians(25)
        k = max(.12, 1 - i * .035)
        c = "#%02x%02x%02x" % (int(150 * k), int(116 * k), int(66 * k))
        b += path(f"M960 540 L{960 + r * math.cos(a):.0f} {540 + r * math.sin(a) * .86:.0f} L{960 + r * math.cos(a2):.0f} {540 + r * math.sin(a2) * .86:.0f}z", c, 'stroke="#07090d" stroke-width="5"')
    b += circ(960, 540, 74, "#030405") + mv("pulse:.6,4", glow(960, 540, 260, 230, 1)) + steam(930, 640, 130, 420, 5, .22) + steam(1040, 700, 130, 460, 6.3, .2)
    top = lambda x, y, s: at(x, y, s, ell(0, 0, 58, 46, "#e3b566", 'opacity=".5"') + ell(3, 3, 55, 43, "#0a0d12") + ell(0, 0, 32, 27, "#161c26", 'stroke="#c9a46a" stroke-width="3"'))
    b += mv("sway:10,14,960,540", top(1270, 600, 1.05)) + mv("sway:10,14,960,540", top(1160, 330, 1.25))
    fold = "".join(path(f"M{x} -20 Q{x + 34} 540 {x - 6} 1100 H{x + 60} Q{x + 80} 540 {x + 66} -20z", c) for x, c in zip(range(-20, 380, 62), ["#7c4a26", "#5a3318"] * 4))
    return b + mv("slide:-240,0,0,.3", fold) + mv("slide:240,0,0,.3", g(fold, 'transform="translate(1920 0) scale(-1 1)"'))


def body_float(x, y, s, vest=False, eyes=False):
    b = path("M-30 -196 C-66 -186 -78 -140 -96 -70 L-128 10 L-108 22 L-60 -60 M30 -196 C66 -186 78 -140 96 -70 L128 10 L108 22 L60 -60", "url(#wax)") + path("M-34 -198 Q0 -212 34 -198 L48 -60 L40 20 H-40 L-48 -60z", "url(#wax)")
    b += path("M-40 14 L-52 150 L-44 270 L-60 292 H-24 L-14 150 L-2 40 L14 150 L24 292 H60 L44 270 L52 150 L40 14z", "url(#wax)" if not vest else "#1b2331")
    if vest:
        b += path("M-46 -198 Q0 -206 46 -198 L54 -20 H-54z", "#e07a28", 'stroke="#7c3a10" stroke-width="3"') + rect(-52, -96, 104, 17, "#f2ead0") + rect(-30, -198, 13, 178, "#f2ead0") + rect(17, -198, 13, 178, "#f2ead0") + path("M-66 262 H-20 V300 H-76z M66 262 H20 V300 H76z", "#0f1319")
    else:
        b += "".join(line(f"M0 {-170 + i * 26} q{sx * 30} 4 {sx * 40} 22", "#7fb0c8", 3, 'opacity=".7"') for i in range(4) for sx in (-1, 1))
    b += path("M-28 -250 C-30 -292 30 -292 28 -250 C27 -226 13 -204 0 -203 C-13 -204 -27 -226 -28 -250z", "url(#wax)")
    if vest:
        b += path("M-30 -256 C-36 -300 36 -304 31 -252 C20 -276 -10 -280 -30 -256z", "#2a1c10") + line("M-6 -218 H7", "#5b4a40", 3)
    if eyes:
        b += line("M-17 -246 H-6 M6 -246 H17", "#3a332c", 4)
    return at(x, y, s, b)


def vat(x, y, w, h, s, p, body=True):
    b = rect(x - w / 2, y - h, w, h, "url(#amber)", f'rx="{w * .16:.0f}" opacity=".85"')
    b += (mv(f"bob:{10 * s:.0f},{p}; sway:2,{p * 1.3:.1f}", body_float(x, y - h * .42, s)) if body else "")
    fr = rect(x - w / 2, y - h, w, h, "none", f'rx="{w * .16:.0f}" stroke="#ffe2a8" stroke-width="4" opacity=".6"') + line(f"M{x - w * .38:.0f} {y - h * .9:.0f} V{y - h * .12:.0f}", "#fff6e0", w * .045, 'opacity=".35"') + rect(x - w * .58, y - h - w * .1, w * 1.16, w * .2, "url(#bronzev)", 'rx="8" stroke="#1d170e" stroke-width="4"') + rect(x - w * .6, y - w * .1, w * 1.2, w * .26, "url(#bronzev)", 'rx="8" stroke="#1d170e" stroke-width="4"')
    return b, fr


@still("dust")
def gallery():
    b = rect(0, 0, 1920, 1080, "#0a0806") + glow(960, 470, 700, 460, .8) + path("M0 1080 L840 600 H1080 L1920 1080z", "#3a3226", 'filter="url(#rough)"') + line("M0 40 L850 420 M1920 40 L1070 420", "#1d170e", 50) + line("M0 30 L850 414 M1920 30 L1070 414", "#b0813f", 30)
    for i in range(6, -1, -1):
        k = .7 ** i
        for sx in (-1, 1):
            x = 960 + sx * (90 + 760 * k)
            a, f = vat(round(x), round(560 + 440 * k), round(270 * k), round(760 * k), round(1.05 * k, 3), 4.2 + i * .5 + sx * .3)
            b += a + mv("still", f + rect(f"{x - 170 * k:.0f}", f"{560 - 400 * k:.0f}", f"{340 * k:.0f}", f"{880 * k:.0f}", "#0a0806", f'opacity="{min(.7, i * .12):.2f}"'))
    return b + steam(700, 1040, 120, 420, 6, .16) + steam(1230, 1040, 120, 420, 7.1, .16) + mv("slide:0,-40,0,1; bob:3,1.5", me(960, 1060, 1.15, "#ffdc9a"))


@still("dust")
def vat_close():
    a, f = vat(1080, 1060, 760, 1000, 1.62, 5.6)
    b = rect(0, 0, 1920, 1080, "#0a0806") + g(rect(0, 0, 1920, 1080, "#3a3226"), 'filter="url(#stone)" opacity=".6"') + glow(1080, 560, 800, 640, .6) + a
    b += "".join(mv(f"pass:{(-1) ** i * 18},-820,{4 + i * .9:.1f},{i * 1.3:.1f}", circ(800 + i * 88, 960, 8 + i % 3 * 4, "none", 'stroke="#fff0cf" stroke-width="3" opacity=".7"')) for i in range(7))
    b += line("M1080 700 C1010 820 980 900 1000 1000 M1080 700 C1150 820 1190 900 1160 1000", "#3a2d1a", 0) + mv("still", f)
    return b + mv("bob:3,3.4", me(330, 1420, 2.6, "#ffdc9a")) + mv("sway:3,5,420,700", path("M430 690 L1420 330 L1420 820z", "url(#warm)", 'opacity=".45" filter="url(#b16)"'))


@still("dust")
def filters():
    b = rect(0, 0, 1920, 1080, "#0a0806") + g(rect(0, 0, 1920, 1080, "#332c22"), 'filter="url(#stone)" opacity=".7"')
    for i in range(6):
        x = 190 + i * 308
        a, f = vat(x, 900, 230, 640, .9, 4 + i * .5)
        b += a + f'<g data-anim="still">{f}</g>' + pipe(x, 250, x, 90, 26) + pipe(x, 940, x, 1060, 26)
    b += mv("still", pipe(-20, 90, 1940, 90, 54) + pipe(-20, 1050, 1940, 1050, 44)) + "".join(mv(f"pass:1900,0,7,{o}", glow(140, 90, 130, 60, 1, "brine")) for o in (0, 2.3, 4.6)) + "".join(mv(f"pass:0,-150,2.2,{i * .37:.2f}", glow(190 + i * 308, 240, 40, 46, .9, "brine")) for i in range(6))
    return b + mv("pulse:.5,4", glow(960, 560, 1100, 420, .35))


@still("dust")
def hard_hat():
    b = g(rect(0, 0, 1920, 1080, "#39352c"), 'filter="url(#stone)"') + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".4"') + glow(900, 620, 820, 520, .75) + "".join(pipe(-20, y, 1940, y, w) for y, w in ((120, 70), (260, 44))) + pipe(1560, -20, 1560, 1100, 80)
    b += rect(0, 800, 1920, 280, "#1d1a15") + "".join(line(f"M{i * 90} 800 V1080", "#5b4a30", 8) for i in range(22)) + "".join(line(f"M0 {y} H1920", "#8a6a3b", 9) for y in (806, 900, 1000))
    b += ell(880, 800, 380, 40, "#000", 'opacity=".6" filter="url(#b8)"') + path("M570 780 C560 520 720 400 880 400 C1050 400 1190 520 1190 780z", "#d9a520") + path("M570 780 C560 520 720 400 880 400 C800 440 700 560 690 780z", "#f4cf5e", 'opacity=".7"') + path("M840 404 h80 v376 h-80z", "#b8860f", 'opacity=".55"') + path("M520 776 H1240 Q1290 780 1280 812 H500 Q480 784 520 776z", "#c08f16", 'stroke="#5b430a" stroke-width="4"') + "".join(line(d, "#6b5210", 4) for d in ("M1040 520 l40 60", "M1010 640 l60 24", "M680 600 l20 70"))
    b += line("M560 806 C520 900 640 930 700 880", "#1a1612", 15) + rect(1300, 690, 90, 130, "#20262f", 'rx="10" stroke="#5a6272" stroke-width="5"') + line("M1372 690 V560", "#20262f", 13) + line("M1310 720 L1350 760 L1330 800", "#8b93a3", 4) + "".join(line(f"M1318 {y} h54", "#5a6272", 5) for y in (715, 732))
    return b + mv("blink:2.3", circ(1345, 790, 8, "#d2483a") + glow(1345, 790, 60, 60, .7, "red")) + drips((1470, 300, 520, 2.3, 0), (420, 290, 520, 3.1, 1)) + mv("sway:4,6,300,-400", glow(880, 560, 520, 420, .4)) + steam(1480, 820, 90, 320, 5, .2)


@still("dust")
def plates():
    b = g(rect(0, 0, 1920, 1080, "#5d574a"), 'filter="url(#stone)"') + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".42"') + rect(180, 120, 1560, 840, "url(#bronzev)", 'rx="60" stroke="#1d170e" stroke-width="12"') + "".join(circ(x, y, 34, "#8b93a3", 'stroke="#20262f" stroke-width="8"') + path(f"M{x - 17} {y} l9 -15 h17 l9 15 l-9 15 h-17z", "#4a5265") for x in (270, 1650) for y in (210, 540, 870))
    b += path("M200 960 Q500 900 760 966 T1300 950 T1730 960 V1010 H190z", "#8b8f94", 'filter="url(#torn)"')
    pl = lambda x, yr, code: rect(x, 330, 560, 380, "#d9b77a", 'rx="14" stroke="#4a3a22" stroke-width="8"') + "".join(circ(cx, cy, 12, "#6b5230") for cx in (x + 34, x + 526) for cy in (364, 676)) + text(x + 170, 500, yr, 92, "#2a2013") + text(x + 74, 610, code, 45, "#2a2013") + line(f"M{x + 60} 540 H{x + 500}", "#6b5230", 5)
    b += pl(350, "1974", "SS-114-CI-04") + pl(1000, "1998", "SS-114-CI-09")
    b += mv("slide:640,0,.1,.5; vanish:.52,.1", path("M340 320 C500 300 760 330 930 320 V720 C760 730 520 700 340 716z", "#8d8672", 'opacity=".55" filter="url(#torn)"'))
    b += mv("slide:640,0,.1,.5", path("M330 1100 C330 930 300 820 340 740 C400 690 460 730 480 790 C540 740 600 780 610 850 C660 830 700 880 700 940 L710 1100z", "#10151d", 'stroke="#e3b566" stroke-width="5"'))
    return b + mv("sway:4,6,960,-300", glow(960, 520, 760, 420, .55))


@still("dust")
def siphon():
    b = valley_(0) + text(80, 90, "SUB-SITE 114  /  COOLING LOOP", 30, "#c9a46a")
    b += path("M300 330 H760 V520 H300z", "#1b212c", 'stroke="#8b98a8" stroke-width="7"') + "".join(rect(330 + i * 70, 360, 48, 130, "#0a0d12", 'stroke="#4a5265" stroke-width="3"') + mv(f"blink:{1.1 + i * .23:.2f}", rect(342 + i * 70, 376, 9, 9, "#9fd6ea")) for i in range(6))
    b += path("M900 1080 V860 Q1350 700 1840 860 V1080z", "#070a0e", 'stroke="#8b98a8" stroke-width="8"') + glow(1370, 960, 480, 170, .9, "brine") + "".join(building(960 + i * 104, 950 + (i % 2) * 20, 78, 130, i, "#5c6a7b") for i in range(8))
    b += pipe(500, 520, 500, 900, 30) + pipe(500, 900, 960, 900, 30) + pipe(640, 520, 640, 800, 30) + pipe(640, 800, 1060, 800, 30)
    b += "".join(mv(f"pass:0,-370,2.6,{o}", glow(500, 890, 44, 60, 1, "brine")) + mv(f"pass:-420,0,2.6,{o}", glow(930, 900, 60, 44, 1, "brine")) for o in (0, .87, 1.73)) + "".join(mv(f"pass:0,260,2.6,{o}", glow(640, 530, 44, 60, 1, "red")) + mv(f"pass:380,0,2.6,{o}", glow(660, 800, 60, 44, 1, "red")) for o in (0, .87, 1.73))
    return b


@still("dust")
def logbook():
    b = g(rect(0, 0, 1920, 1080, "#2a2520"), 'filter="url(#stone)"') + mv("sway:3,6,960,-500", glow(960, 500, 980, 640, .7)) + path("M280 190 L950 150 V950 L250 1000z", "#c9bd98", 'filter="url(#rough)"') + path("M970 150 L1640 190 L1670 1000 L970 950z", "#d3c7a2", 'filter="url(#rough)"') + line("M960 146 V956", "#3a2d1a", 20)
    b += "".join(line(f"M{330 - i * 2} {260 + i * 62} L910 {232 + i * 63}", "#7d8aa0", 2) + line(f"M1010 {232 + i * 63} L{1600 + i * 2} {260 + i * 62}", "#7d8aa0", 2) for i in range(11))
    rows = [("1984", "bleed 4.1", "-2.0C"), ("1989", "bleed 4.4", "-2.6C"), ("1993", "spike", ""), ("1998", "bleed 5.0", "-3.1C"), ("2006", "bleed 5.7", "-3.8C"), ("2011", "spike", ""), ("2019", "bleed 6.6", "-4.9C")]
    b += "".join(text(350, 290 + i * 88, y, 34, "#3a3f52") + text(480, 286 + i * 88, a_, 34, "#3a3f52") + text(730, 280 + i * 88, c, 34, "#3a3f52") for i, (y, a_, c) in enumerate(rows))
    for i, y in enumerate((330, 520, 710)):
        b += mv(f"wipe:{.15 + i * .2:.2f},{.3 + i * .2:.2f}", text(1050, y, "PACIFICATION", 62, "#8c2a20") + line(f"M1050 {y + 18} q120 14 240 0 t210 4", "#8c2a20", 6))
    b += "".join(line(f"M{x} {y} q14 40 -6 80", "#2a2520", 14) for x, y in ((230, 880), (1690, 880)))
    return b + mv("bob:4,3", path("M120 1100 C140 960 200 880 330 850 C390 850 380 910 330 930 L280 1100z M1800 1100 C1780 960 1720 880 1590 850 C1530 850 1540 910 1590 930 L1640 1100z", "#10151d", 'stroke="#e3b566" stroke-width="5"')) + drips((1200, 60, 960, 4.3, 0), (560, 40, 960, 5.7, 2))


@still("rain")
def vance_above():
    b = rect(0, 0, 1920, 1080, "#05070a")
    for i in range(8):
        k = .8 ** i
        b += g(ell(960, 470, round(1250 * k), round(960 * k), ["#454d5a", "#39414e"][i % 2], 'stroke="#07090d" stroke-width="7"'), 'filter="url(#stone)"') + ell(960, 470, round(1250 * k), round(960 * k), "#000", f'opacity="{.55 - i * .06:.2f}"')
    b += circ(960, 470, 210, "#8b97ad") + glow(960, 470, 420, 380, .9, "cold")
    b += mv("bob:3,5", at(960, 660, .98, path("M-120 0 C-124 -110 -100 -170 -44 -190 C-52 -262 -30 -300 0 -300 C30 -300 52 -262 44 -190 C100 -170 124 -110 120 0z", "#04060a") + path("M-50 -200 Q-54 -312 0 -318 Q54 -312 50 -200 Q0 -180 -50 -200z", "#04060a")))
    b += mv("slide:0,150,.45,1", g(rect(720, 60, 480, 200, "#262d38", 'stroke="#0a0d12" stroke-width="9"'), 'opacity=".97"')) + mv("still", path("M0 0 H1920 V1080 H0z M960 260 a210 210 0 1 0 .1 0z", "#1b212b", 'fill-rule="evenodd" opacity=".9" filter="url(#stone)"') + circ(960, 470, 212, "none", 'stroke="#59627a" stroke-width="12"'))
    return b + mv("bob:3,3.6", me(700, 1130, 1.25, "#a9bcd6")) + mv("bob:3,4", reyes(960, 1140, 1.3, "#a9bcd6")) + mv("bob:3,3.3", ellis(1220, 1130, 1.25, "#a9bcd6", -1))


@still("dust")
def big_vat():
    b = rect(0, 0, 1920, 1080, "#0a0806") + g(rect(0, 0, 1920, 1080, "#332c22"), 'filter="url(#stone)" opacity=".6"')
    for x in (150, 420, 1500, 1770):
        a, f = vat(x, 860, 190, 520, .7, 5)
        b += a.split('<g data-anim')[0] + body_float(x, 640, .7) + f + rect(x - 120, 300, 240, 600, "#0a0806", 'opacity=".5"')
    a, f = vat(960, 1000, 560, 860, 1.15, 5, False)
    b += a + mv("pulse:.45,3.5", glow(960, 940, 520, 330, .9)) + mv("bob:12,6", g(body_float(960, 690, 1.05, True), 'opacity=".45" filter="url(#b8)"')) + mv("still", f + glow(960, 420, 240, 180, .4))
    b += mv("vanish:.35,.4", rect(690, 160, 540, 810, "#ffe9bf", 'rx="70" opacity=".35" filter="url(#b8)"'))
    return b + mv("slide:60,0,0,.8; bob:3,1.8", me(600, 1090, 1.5, "#ffdc9a"))


@still("dust")
def callum():
    b = rect(0, 0, 1920, 1080, "url(#amber)") + glow(960, 1080, 1200, 520, .9) + rect(0, 0, 1920, 1080, "#2a1804", 'opacity=".35"')
    b += mv("bob:12,7,0", body_float(960, 820, 2.35, True, True))
    b += mv("appear:.3,.08; bob:12,7,0", "".join(ell(x, 243, 17, 11, "#f3efe2", 'stroke="#2b241c" stroke-width="3"') for x in (933, 987)))
    b += mv("appear:.32,.08; slide:-7,-2,.55,.75; bob:12,7,0", "".join(circ(x, 242, 8, "#1c1208") for x in (934, 988)))
    b += "".join(mv(f"pass:{(-1) ** i * 24},-900,{5 + i * .8:.1f},{i * 1.1:.1f}", circ(330 + i * 150, 1000, 7 + i % 4 * 4, "none", 'stroke="#fff0cf" stroke-width="3" opacity=".65"')) for i in range(9))
    return b + mv("still", line("M260 60 V1020", "#fff6e0", 40, 'opacity=".12"') + rect(0, 0, 70, 1080, "url(#bronzev)") + rect(1850, 0, 70, 1080, "url(#bronzev)")) + mv("slide:240,0,.3,.7", g(at(180, 1500, 3.2, ell(0, -291, 17, 21, "#000") + path("M-24 -301 Q-23 -331 0 -332 Q23 -331 24 -301z", "#000") + ell(0, -300, 31, 6, "#000") + path("M-13 -266 C-36 -262 -50 -252 -53 -228 L-60 -20 H60 L53 -228 C50 -252 36 -262 13 -266z", "#000")), 'opacity=".4" filter="url(#b16)"'))


# Chapter 5 -------------------------------------------------------------------
def vathouse(c="#332c22"):
    b = rect(0, 0, 1920, 1080, "#0a0806") + g(rect(0, 0, 1920, 1080, c), 'filter="url(#stone)" opacity=".7"')
    for x in (130, 400, 670, 1250, 1520, 1790):
        a, f = vat(x, 900, 190, 520, .7, 5)
        b += a.split('<g data-anim')[0] + body_float(x, 680, .7) + f
    return b + pipe(-20, 90, 1940, 90, 50) + pipe(-20, 200, 1940, 200, 26)


@still("dust")
def chime():
    b = vathouse() + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".3"') + rect(0, 920, 1920, 160, "#14110c") + "".join(line(f"M{i * 90} 920 V1080", "#5b4a30", 6) for i in range(22))
    b += horn(960, 80, 1.15, 90) + "".join(mv(f"ripple:3.6,{o}", ell(960, 390, 620, 300, "none", 'stroke="#ffdc9a" stroke-width="6" opacity=".55"')) for o in (0, .5, 1))
    b += mv("appear:.3,.1; pulse:.75,1.4", rect(0, 0, 1920, 1080, "#c9701c", 'opacity=".3"') + glow(960, 420, 1000, 560, .7))
    return b + mv("slide:-70,0,0,.2; bob:3,2", me(700, 1090, 1.65, "#ffb45a"))


@still("mist")
def catwalk():
    b = vathouse() + rect(0, 0, 1920, 1080, "#c9701c", 'opacity=".1"') + mv("pulse:.7,1.4", glow(960, 260, 1100, 460, .55))
    b += rect(0, 520, 1920, 34, "url(#bronzev)") + "".join(line(f"M{i * 120 + 30} 520 V400", "#1d170e", 9) for i in range(17)) + line("M0 400 H1920", "#8a6a3b", 12) + line("M1290 520 V1080 M1400 520 V1080", "#1d170e", 16) + "".join(line(f"M1290 {y} H1400", "#8a6a3b", 11) for y in range(570, 1080, 62))
    b += mv("slide:0,170,.05,.8; bob:5,1.1", warden(1345, 760, .95)) + mv("slide:-330,0,.1,.9; bob:6,1.2", warden(1040, 520, .95))
    return b + mv("bob:3,2.1", reyes(420, 1160, 2.0, "#ffb45a")) + mv("bob:3,2.5", me(180, 1170, 1.9, "#ffb45a"))


@still("dust")
def warden_face():
    b = rect(0, 0, 1920, 1080, "#120d08") + mv("pulse:.6,1.4", glow(960, 420, 1000, 640, .8)) + "".join(pipe(x, -20, x, 1100, 40) for x in (160, 330, 1610, 1780))
    b += mv("grow:.9; bob:5,1.8,0", warden(960, 1500, 3.1)) + mv("grow:.9; pulse:.7,.9", glow(960, 452, 170, 170, .7, "red"))
    return b + "".join(mv(f"ripple:1.6,{o}", ell(960, 460, 760, 620, "none", 'stroke="#ffdc9a" stroke-width="7" opacity=".4"')) for o in (0, .53, 1.06))


@still("mist")
def water_jet():
    b = vathouse() + mv("pulse:.7,1.4", rect(0, 0, 1920, 1080, "#c9701c", 'opacity=".2"')) + path("M0 1080 V940 H1920 V1080z", "#1a150e", 'filter="url(#wet)"')
    b += path("M1500 1080 V330 Q1710 150 1920 330 V1080z", "#05070a", 'stroke="#8a7a5c" stroke-width="22"')
    b += mv("bob:4,1.4,0", warden(330, 1010, 1.25)) + mv("bob:4,1.4,0; flicker:.35", path("M446 838 L1500 446 L1500 486 L446 862z", "#dff0fa", 'opacity=".85"') + line("M446 850 L1500 466", "#ffffff", 9) + glow(980, 660, 640, 190, .35, "cold"))
    b += "".join(mv(f"pass:{dx},{dy},.7,{o}", circ(1480, 460, r, "#dff0fa", 'opacity=".9"')) for dx, dy, r, o in ((-150, -160, 8, 0), (-210, -40, 6, .15), (-120, 170, 9, .3), (-60, -220, 6, .4), (40, 210, 7, .55), (-240, 90, 5, .5)))
    b += line("M1500 460 l60 -80 M1500 470 l80 30 M1500 480 l40 110", "#0a0d12", 9, 'filter="url(#torn)"')
    return b + mv("slide:190,0,0,.8; bob:9,.55", ellis(1230, 1050, 1.4, "#ffb45a"))


@still("dust")
def grate():
    b = rect(0, 0, 1920, 1080, "#0b0906") + g(rect(0, 0, 1920, 1080, "#4a4232"), 'filter="url(#stone)"') + mv("pulse:.6,1.4", glow(960, 100, 1200, 520, .7)) + "".join(line(f"M0 {y} H1920", "#1a150e", 8) for y in (190, 420, 700, 960))
    b += path("M560 420 H1360 L1480 900 H440z", "#030405", 'stroke="#8a6a3b" stroke-width="18"') + mv("pulse:.4,3", ell(960, 800, 330, 62, "#4f8fa0", 'opacity=".55"') + glow(960, 780, 360, 160, .6, "brine")) + rings((960, 800, 300, 2.4, 0), (960, 800, 300, 2.4, 1.2))
    b += "".join(line(f"M{700 + i * 0} {560 + i * 70} H{1220}", "#5b4a30", 10) for i in range(3))
    lid = "".join(line(f"M{470 + i * 82} 60 L{430 + i * 90} 420", "#8a6a3b", 13) for i in range(12)) + "".join(line(f"M{460 - i * 10} {y} H{1390 + i * 10}", "#b0813f", 14) for i, y in enumerate((60, 180, 300, 420)))
    b += mv("slide:0,-60,.0,.25; slide:0,60,.8,1", g(lid, 'transform="translate(30 0)"')) + mv("slide:0,330,.35,.6", me(860, 1080, 1.5, "#9fd6ea")) + mv("slide:0,300,.5,.75", ellis(1100, 1090, 1.5, "#9fd6ea"))
    return b + mv("still", path("M440 900 H1480 L1520 1080 H400z", "#40392b", 'filter="url(#stone)"') + line("M430 900 H1490", "#8a6a3b", 18)) + mv("bob:3,2", reyes(1650, 1120, 2.0, "#ffb45a", -1, False))


def culvert_(c="#46525c", light="brine", wet=True):
    b = rect(0, 0, 1920, 1080, "#07090d")
    for i in range(9):
        k = .78 ** i
        r = 900 * k
        b += g(circ(960, 520, round(r), ["%s" % c, "#38434d"][i % 2], f'stroke="#07090d" stroke-width="{max(3, 12 * k):.0f}"'), 'filter="url(#stone)"') + circ(960, 520, round(r), "#000", f'opacity="{min(.6, .08 + i * .06):.2f}"')
    b += glow(960, 520, 330, 280, .8, light)
    if wet:
        b += path("M0 1080 V960 L880 610 H1040 L1920 960 V1080z", "#203038", 'filter="url(#wet)" opacity=".9"') + mv("pulse:.5,2.4", path("M820 1080 L940 612 H980 L1100 1080z", "#9fd6ea", 'opacity=".22"'))
    return b


@still("mist")
def conduit():
    b = culvert_("#51493a", "warm") + "".join(line(f"M0 {y0} L890 {y1} M1920 {y0} L1030 {y1}", "#b0813f", w) for y0, y1, w in ((250, 480, 26), (360, 498, 16)))
    b += "".join(mv(f"ripple:1.9,{o}", ell(x, y, 130, 24, "none", 'stroke="#c9d3e2" stroke-width="5" opacity=".6"')) for x, y, o in ((800, 1000, 0), (960, 960, .6), (1130, 1010, 1.2)))
    b += mv("slide:0,-60,0,1; bob:8,.6", ellis(960, 960, .95, "#ffdc9a") + reyes(820, 1010, 1.15, "#ffdc9a") + me(1130, 1010, 1.15, "#ffdc9a"))
    return b + mv("jitter:7", "".join(line(f"M{x} 0 v{h}", "#07090d", 13) for x, h in ((520, 90), (960, 50), (1400, 90)))) + drips((620, 60, 920, 1.3, 0), (1300, 60, 920, 1.7, .6), (980, 40, 900, 2.1, 1))


@still("mist")
def slab_drop():
    b = stone("#4a5560", .4) + path("M0 1080 V900 H1920 V1080z", "#203038", 'filter="url(#wet)"') + "".join(path(f"M{x - 250} 900 V420 Q{x} 160 {x + 250} 420 V900z", "#04060a", 'stroke="#7f8c9c" stroke-width="18"') for x in (560, 1360)) + glow(1360, 650, 240, 260, .7, "brine")
    b += mv("slide:0,700,.12,.3", g(rect(322, -470, 476, 660, "#a3b1bf", 'stroke="#2b3846" stroke-width="9"'), 'filter="url(#stone)"')) if False else mv("appear:.12,.02; slide:0,360,.12,.28", g(rect(322, 170, 476, 380, "#a3b1bf", 'stroke="#2b3846" stroke-width="9"'), 'filter="url(#stone)"'))
    b += mv("still", rect(290, 120, 540, 90, "#5f6c7e", 'filter="url(#stone)" stroke="#07090d" stroke-width="7"') + path("M310 210 V420 Q560 160 810 420 V210z", "#46515c", 'filter="url(#stone)"') + path("M1110 210 V420 Q1360 160 1610 420 V210z", "#46515c", 'filter="url(#stone)"'))
    b += "".join(mv(f"appear:.27,.03; vanish:.45,.3; bob:20,3", ell(x, 900, 130, 50, "#8b98a8", 'opacity=".5" filter="url(#b16)"')) for x in (380, 560, 740))
    return b + rings((560, 960, 260, 2.2, 0), (1300, 990, 260, 2.6, .8)) + mv("slide:260,0,.35,.9; bob:5,.9", me(760, 1080, 1.45, "#cfe6ee") + ellis(980, 1090, 1.4, "#cfe6ee"))


@still("mist")
def gate_slide():
    b = culvert_() + mv("slide:760,0,.12,.4", g(rect(60, 130, 640, 760, "url(#bronzev)", 'stroke="#1d170e" stroke-width="14"') + "".join(rect(100, 180 + i * 175, 560, 28, "#d9b77a", 'opacity=".5"') + "".join(circ(130 + j * 125, 260 + i * 175, 13, "#2a2013") for j in range(5)) for i in range(4))))
    b += mv("still", path("M0 0 H820 Q560 200 540 540 Q560 880 820 1080 H0z M1920 0 H1100 Q1360 200 1380 540 Q1360 880 1100 1080 H1920z", "#3a4550", 'filter="url(#stone)"')) + steam(800, 860, 90, 420, 3, .35) + steam(1120, 860, 90, 420, 3.7, .35)
    b += "".join(mv(f"pass:0,190,1.5,{o}", ell(x, 850, 80, 9, "#c9d3e2", 'opacity=".6"')) for x, o in ((860, 0), (1000, .5), (1090, 1)))
    return b + mv("slide:0,-40,0,.3; bob:4,1.2", me(700, 1100, 1.6, "#cfe6ee")) + mv("bob:4,1.4", reyes(1240, 1110, 1.65, "#cfe6ee", -1))


@still("dust")
def herded():
    b = rect(0, 0, 1920, 1080, "#0b1118") + g(rect(0, 0, 1920, 1080, "#2b3541"), 'filter="url(#stone)" opacity=".7"')
    seg = ["M180 150 H620", "M620 150 V330 H980", "M980 330 V520 H640", "M640 520 V720 H1120", "M1120 720 V900 H1560"]
    b += "".join(line(d, "#05080c", 86) + line(d, "#3d5260", 62) for d in seg) + "".join(line(d, "#05080c", 86) + line(d, "#2a3740", 62) for d in ("M620 150 H1100", "M980 330 H1460", "M640 520 H240", "M1120 720 H1700")) + circ(1600, 900, 112, "#05080c", 'stroke="#8a6a3b" stroke-width="13"') + mv("pulse:.5,2", glow(1600, 900, 210, 210, .9, "red"))
    for i, (x, y, w, h) in enumerate(((760, 105, 26, 90), (1120, 285, 26, 90), (500, 475, 26, 90), (1290, 675, 26, 90))):
        b += mv(f"appear:{.1 + i * .2:.2f},.03", rect(x, y, w, h, "url(#bronzev)", 'stroke="#ffdc9a" stroke-width="4"') + glow(x + 13, y + 45, 90, 90, .6))
    path_ = "M180 150 H620 V330 H980 V520 H640 V720 H1120 V900 H1560"
    b += line(path_, "#9fd6ea", 7, 'stroke-dasharray="6 24" opacity=".8"')
    pts = ((400, 150, 220, 0, 0, .12), )
    b += mv("slide:440,0,0,.12; slide:0,180,.12,.2; slide:360,0,.2,.32; slide:0,190,.32,.4; slide:-340,0,.4,.52; slide:0,200,.52,.6; slide:480,0,.6,.74; slide:0,180,.74,.82; slide:400,0,.82,.98", glow(180, 150, 110, 110, 1) + "".join(circ(x, y, 13, "#fff0cf") for x, y in ((160, 145), (192, 138), (184, 168))))
    return b


@still("dust")
def alcove_rest():
    b = stone("#46525c", .4) + path("M330 1080 V360 Q960 -60 1590 360 V1080z", "#0c1218", 'stroke="#7f8c9c" stroke-width="22"') + "".join(pipe(x, -20, x, 1100, 56) for x in (150, 1770)) + mv("pulse:.4,4", tube(700, 210, 520, 30) + ell(960, 420, 720, 460, "url(#brine)", 'opacity=".7"')) + rect(330, 900, 1260, 180, "#1b232b", 'filter="url(#rough)"')
    b += mv("bob:7,1.5", me(660, 1080, 1.75, "#a8d8c8")) + mv("bob:7,1.7", ellis(960, 1090, 1.7, "#a8d8c8")) + mv("bob:4,2.6", reyes(1280, 1080, 1.8, "#a8d8c8"))
    return b + drips((150, 300, 700, 2.1, 0), (1770, 200, 800, 2.7, 1), (1500, 380, 560, 3.3, .7))


@still("dust")
def jammed():
    b = stone("#3a454e", .5) + glow(960, 540, 900, 620, .5, "brine") + mv("sway:3,4,960,1500", g(rect(610, 170, 700, 760, "#14181f", 'rx="50" stroke="#5a6272" stroke-width="12"') + rect(680, 250, 560, 440, "#0a1210", 'rx="14" stroke="#2b3040" stroke-width="8"') + line("M1190 170 V20", "#20262f", 26) + "".join(circ(760 + i * 135, 800, 38, "#2b3040", 'stroke="#5a6272" stroke-width="5"') for i in range(4))) + "".join(text(720, 330 + i * 0, "SUB-SITE 114", 38, "#7fae9a") for i in range(1)) + text(720, 640, "NO CARRIER", 44, "#b8584c"))
    b += mv("jitter:16; flicker:.6", "".join(rect(690 + R.randint(0, 490), 370 + R.randint(0, 200), R.randint(10, 60), 5, "#9aa6ae", f'opacity="{R.uniform(.2, .8):.2f}"') for _ in range(110)))
    return b + mv("bob:5,3", path("M430 1080 C420 860 470 720 610 640 L660 700 C600 780 610 900 680 1080z M1490 1080 C1500 860 1450 720 1310 640 L1260 700 C1320 780 1310 900 1240 1080z", "#0c1016", 'stroke="#a8d8c8" stroke-width="5"')) + mv("blink:1.7", circ(1240, 210, 12, "#d2483a") + glow(1240, 210, 80, 80, .7, "red"))




@still("dust")
def reyes_alcove():
    b = culvert_() + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".25"') + mv("sway:4,6,1300,500", path("M1330 610 L560 380 L520 640z", "url(#warm)", 'opacity=".4" filter="url(#b16)"'))
    return b + mv("bob:4,3.2", reyes(1340, 1500, 3.1, "#a8d8c8", -1)) + drips((420, 120, 900, 2.3, 0), (760, 60, 840, 3.1, 1.1))


@still("dust")
def gauges():
    b = stone("#4a5560", .4) + glow(960, 420, 1000, 560, .6, "brine") + path("M0 800 L1920 700 V1080 H0z", "#1c2b33", 'filter="url(#wet)"') + mv("pulse:.6,2.2", path("M0 870 L1920 770 V820 L0 930z", "#9fd6ea", 'opacity=".3"'))
    b += pipe(-20, 330, 1940, 230, 46) + "".join(gauge(x, y, r, -130, "sway:%d,%s,{x},{y}" % (d, p)) for x, y, r, d, p in ((330, 520, 150, 55, 4.4), (780, 480, 170, 62, 4.4), (1250, 440, 150, 48, 4.4), (1660, 410, 130, 58, 4.4)))
    return b + "".join(mv(f"pass:{1500},-78,3.2,{o}", ell(200, 890, 130, 12, "#c9d3e2", 'opacity=".5"')) for o in (0, .8, 1.6, 2.4)) + steam(1000, 780, 120, 380, 5, .22)


@still("mist")
def valve_city():
    b = rect(0, 0, 1920, 1080, "#0a1017") + glow(960, 540, 1000, 700, .5, "brine")
    for i, r in enumerate((500, 400, 300, 200)):
        b += ell(960, 560, r * 1.75, r, ["#3a4756", "#435161", "#4d5c6d", "#586879"][i], 'stroke="#07090d" stroke-width="7" filter="url(#stone)"') + ell(960, 560, r * 1.75 - 40, r - 23, "none", 'stroke="#8a6a3b" stroke-width="9"')
        for j in range(22 - i * 4):
            a = math.tau * j / (22 - i * 4) + i * .2
            b += rect(f"{960 + (r - 52) * 1.75 * math.cos(a) - 24:.0f}", f"{560 + (r - 52) * math.sin(a) - 26:.0f}", 48, 36, "#6f7f90", 'stroke="#141b24" stroke-width="4"')
    b += "".join(line(f"M{960 + 860 * math.cos(a):.0f} {560 + 490 * math.sin(a):.0f} L{960 + 120 * math.cos(a):.0f} {560 + 70 * math.sin(a):.0f}", "#b0813f", 15) for a in [i * math.tau / 8 + .2 for i in range(8)])
    for i in range(8):
        a = i * math.tau / 8 + .2
        b += "".join(mv(f"pass:{-740 * math.cos(a):.0f},{-420 * math.sin(a):.0f},4,{o}", glow(round(960 + 830 * math.cos(a)), round(560 + 470 * math.sin(a)), 34, 28, 1, "brine")) for o in (0, 2))
    b += ell(960, 560, 150, 86, "#030507", 'stroke="#d9b77a" stroke-width="13"') + mv("pulse:.6,2.6", glow(960, 560, 230, 150, .9, "red"))
    return b + "".join(mv(f"ripple:4,{o}", ell(960, 560, 800, 460, "none", 'stroke="#cfe6ee" stroke-width="5" opacity=".35"')) for o in (0, 1.33, 2.66))


@still("mist")
def spoke_door():
    b = culvert_("#51606c") + mv("still", circ(960, 520, 400, "url(#bronzev)", 'stroke="#1d170e" stroke-width="20"') + circ(960, 520, 330, "none", 'stroke="#d9b77a" stroke-width="9"') + "".join(circ(960 + 365 * math.cos(i * math.pi / 6), 520 + 365 * math.sin(i * math.pi / 6), 17, "#2a2013") for i in range(12)))
    b += mv("sway:34,9,960,520", "".join(line(f"M960 520 L{960 + 225 * math.cos(i * math.pi / 3):.0f} {520 + 225 * math.sin(i * math.pi / 3):.0f}", "#6b4a34", 26) for i in range(6)) + circ(960, 520, 225, "none", 'stroke="#7c5538" stroke-width="32"') + circ(960, 520, 225, "none", 'stroke="#c9a46a" stroke-width="7"') + circ(960, 520, 56, "url(#bronze)", 'stroke="#1d170e" stroke-width="6"') + "".join(ell(960 + 225 * math.cos(a), 520 + 225 * math.sin(a), 22, 13, "#d8d6cc") for a in (.4, 1.9, 3.3, 5.1)))
    return b + mv("bob:7,1.2", ellis(620, 1080, 1.85, "#cfe6ee")) + mv("bob:7,1.35", me(1310, 1080, 1.85, "#cfe6ee", -1))


@still("mist")
def wardens_tunnel():
    b = culvert_("#44584f") + mv("pulse:.4,3", glow(960, 420, 620, 480, .7, "brine"))
    b += mv("grow:.55; bob:7,1.1", warden(700, 830, .85)) + mv("grow:.55; bob:7,1.1", warden(1220, 830, .85)) + mv("grow:.5; bob:8,1.1", warden(960, 960, 1.25))
    return b + rings((960, 980, 330, 1.6, 0), (960, 980, 330, 1.6, .8)) + mv("bob:5,1.3", reyes(330, 1330, 2.5, "#a8d8c8"))


@still("dust")
def shut_out():
    b = rect(0, 0, 1920, 1080, "#07090d") + g(rect(0, 0, 1920, 1080, "#2c343c"), 'filter="url(#stone)"') + circ(1060, 540, 410, "#0c1716", 'stroke="#8a6a3b" stroke-width="34"') + glow(1060, 480, 420, 380, 1, "brine") + mv("bob:3,2.4", g(warden(860, 830, .62) + warden(1290, 830, .62), 'opacity=".7" filter="url(#b4)"')) + mv("bob:3,2.8", reyes(1070, 900, 1.6, "#a8d8c8", -1, False))
    door = circ(1060, 540, 395, "url(#bronzev)", 'stroke="#1d170e" stroke-width="16"') + circ(1060, 540, 320, "none", 'stroke="#d9b77a" stroke-width="8"') + "".join(circ(1060 + 357 * math.cos(i * math.pi / 6), 540 + 357 * math.sin(i * math.pi / 6), 16, "#2a2013") for i in range(12))
    b += mv("slide:-0,0,0,1; appear:.0,.01", rect(0, 0, 2, 2, "#000"))
    # the door swings in as a widening ellipse
    b += "".join(mv(f"appear:{.34 + i * .035:.3f},.01" + (f"; vanish:{.34 + (i + 1) * .035:.3f},.01" if i < 7 else ""), g(door, f'transform="translate({1060 - 1060 * (.16 + i * .12) + (1 - (.16 + i * .12)) * 395:.0f} 0) scale({.16 + i * .12:.2f} 1)"')) for i in range(8))
    return b + mv("slide:-40,0,.5,.6; bob:4,1.7", me(420, 1240, 2.3, "#a8d8c8"))


@still("dust")
def listening():
    b = rect(0, 0, 1920, 1080, "#07090d") + g(rect(0, 0, 1920, 1080, "#333b42"), 'filter="url(#stone)"') + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".45"') + circ(1180, 520, 470, "url(#bronzev)", 'stroke="#1d170e" stroke-width="22"') + circ(1180, 520, 390, "none", 'stroke="#d9b77a" stroke-width="9" opacity=".6"') + "".join(circ(1180 + 430 * math.cos(i * math.pi / 7), 520 + 430 * math.sin(i * math.pi / 7), 18, "#2a2013") for i in range(14)) + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".3"')
    b += "".join(mv(f"vanish:.45,.2; ripple:2.4,{o}", circ(1180, 520, 360, "none", 'stroke="#ffdc9a" stroke-width="7" opacity=".5"')) for o in (0, .8, 1.6)) + mv("sway:2,7,700,900", glow(860, 520, 520, 420, .4))
    return b + mv("bob:4,4", me(790, 1290, 2.7, "#e3b566")) + mv("bob:5,3", ellis(330, 1330, 2.4, "#c9a46a"))


@still("mist")
def dragged():
    b = culvert_("#3c4c48") + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".3"')
    b += mv("slide:0,-190,.05,1; vanish:.6,.4", g(warden(850, 900, .72) + warden(1090, 900, .72) + at(970, 910, .8, path("M-40 0 L-52 -120 Q0 -160 52 -120 L40 0z", "#05070a") + ell(0, -150, 27, 27, "#05070a")) + line("M850 760 L950 800 M1090 760 L990 800", "#5b4a30", 13), 'opacity=".85"'))
    b += mv("still", line("M930 1070 Q955 960 962 880 M1000 1070 Q985 960 978 880", "#0a0f14", 11, 'opacity=".8"') + at(1290, 990, 1.5, "") + rifle(1330, 960, 1.7, 14))
    return b + drips((760, 90, 880, 3.7, 0), (1180, 60, 900, 4.9, 2)) + rings((960, 960, 300, 4.2, 0))


# Chapter 6 -------------------------------------------------------------------
@still("mist")
def sluice():
    b = culvert_("#3f4a55") + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".2"') + mv("still", g(rect(380, 60, 1160, 620, "#59636f", 'stroke="#0a0d12" stroke-width="16"'), 'filter="url(#stone)"') + "".join(rect(380, y, 1160, 34, "#3a4450") for y in (180, 380, 580)) + "".join(circ(440 + i * 208, y, 15, "#232b35") for i in range(6) for y in (197, 397, 597)) + rect(380, 664, 1160, 26, "#8a6a3b"))
    legs = lambda x: path(f"M{x - 60} 690 L{x - 72} 880 Q{x - 84} 908 {x - 40} 906 H{x + 26} L{x + 14} 690z", "url(#ceram)", 'stroke="#0a0b0d" stroke-width="6"') + rect(x - 66, 770, 84, 20, "#8a6a3b")
    b += mv("slide:70,0,.1,.35; bob:3,1.2", legs(780) + legs(900)) + mv("slide:-70,0,.2,.5; bob:3,1.3", legs(1160) + legs(1280))
    b += mv("sway:3,3,500,980", path("M470 1000 L1500 700 L1500 900z", "url(#warm)", 'opacity=".4" filter="url(#b16)"')) + rings((840, 910, 190, 1.7, 0), (1220, 910, 190, 1.7, .8))
    return b + mv("bob:4,2", ellis(330, 1180, 2.0, "#c9a46a")) + mv("slide:0,150,.55,.7; vanish:.68,.05", at(560, 880, 1.6, line("M-60 0 H50", "#8b93a3", 13) + path("M50 -18 L78 -22 L66 0 L78 22 L50 18z", "#8b93a3"), 24))


@still("mist")
def captured():
    b = culvert_("#3f4a55") + glow(960, 640, 700, 500, .5, "brine") + mv("slide:120,0,0,.55; bob:3,1.6", warden(360, 1060, 1.9)) + mv("slide:-120,0,0,.55; bob:3,1.7", warden(1560, 1060, 1.9))
    b += mv("bob:4,1.4", me(960, 1240, 1.95, "#cfe6ee")) + mv("sway:3,3,960,900", glow(960, 820, 240, 190, .6)) + mv("slide:-230,40,.5,.75", g(line("M1500 770 L1290 860", "#e0ddd2", 60) + line("M1500 770 L1290 860", "#8a6a3b", 13) + "".join(line(f"M1290 {850 + i * 14} l-90 {i * 12 - 10}", "#c9a46a", 15) for i in range(4))))
    return b + path("M0 1080 V990 Q480 960 960 990 T1920 990 V1080z", "#1c2b33", 'opacity=".95"') + rings((960, 1010, 420, 2.6, 0), (960, 1010, 420, 2.6, 1.3))


@still("mist")
def marched():
    b = cavern_() + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".45"') + "".join(path(f"M{x} 1080 V260 Q{x + 190} 30 {x + 380} 260 V1080 h70 V0 h-520 V1080z", "#4d5a69", 'filter="url(#stone)" stroke="#0a0f16" stroke-width="6"') for x in (90, 620, 1150, 1680))
    b += path("M0 830 L1920 960 V1080 H0z", "#7a8796", 'filter="url(#stone)"')
    return b + mv("slide:420,34,0,1; bob:5,1.1", warden(500, 890, .95) + me(670, 905, 1.02, "#cfe6ee") + warden(840, 912, .95))


def parliament_():
    b = rect(0, 0, 1920, 1080, "#0b1118") + glow(960, 330, 1000, 560, .8, "brine")
    for i in range(6):
        r = 1180 - i * 150
        b += path(f"M{960 - r} {180 + i * 90} Q960 {420 + i * 118} {960 + r} {180 + i * 90} V1080 H{960 - r}z", ["#5a6778", "#4a5666"][i % 2], 'filter="url(#stone)"') + line(f"M{960 - r} {180 + i * 90} Q960 {420 + i * 118} {960 + r} {180 + i * 90}", "#a9c4d2", 4, 'opacity=".45"')
    return b + ell(960, 940, 640, 110, "#6b7888", 'stroke="#2b3846" stroke-width="7"') + "".join(pipe(960 + sx * x, -20, 960 + sx * (x - 60), 800 - x * .5, 34) for x in (620, 800) for sx in (1, -1))


def machine_(x, y, s):
    b = rect(-250, -640, 500, 640, "#2a2013", 'stroke="#d9b77a" stroke-width="13" rx="16"') + rect(-300, -40, 600, 60, "url(#bronzev)", 'rx="10"')
    b += "".join(rect(-205 + i * 90, -430, 50, 380, "#101820", 'rx="25" stroke="#cfe6ee" stroke-width="5"') + rect(-197 + i * 90, -250 - (i * 47) % 110, 34, 192 + (i * 47) % 110, "#b9c3cf", 'rx="16"') for i in range(5))
    b += "".join(horn(-200 + i * 80, -640, .5 - abs(i - 2.5) * .03, -90) + rect(-212 + i * 80, -720 - (3 - abs(i - 2.5)) * 40, 24, 100 + (3 - abs(i - 2.5)) * 40, "url(#bronzev)") for i in range(6))
    b += "".join(circ(cx, -540, r, "url(#ceram)", 'stroke="#d9b77a" stroke-width="9"') for cx, r in ((-150, 52), (0, 70), (150, 52)))
    return at(x, y, s, b)


@still("mist")
def parliament():
    b = parliament_() + machine_(960, 900, 1.0) + mv("pulse:.5,4.5", glow(960, 360, 380, 260, .6, "cold"))
    return b + mv("bob:2,4", warden(820, 1030, .62)) + mv("bob:2,4.4", warden(1100, 1030, .62)) + mv("bob:3,3.6", at(960, 1050, .72, path("M-62 0 L-70 -60 L-56 -190 Q0 -230 56 -190 L70 -60 L62 0z", "#05070a", 'stroke="#cfe6ee" stroke-width="4"') + ell(0, -232, 28, 30, "#05070a") + path("M-40 -244 Q0 -300 40 -244z", "#05070a")))


@still("dust")
def intake():
    b = stone("#46525c", .45) + glow(960, 600, 900, 520, .5, "brine") + "".join(rect(x, 0, 90, 520, "#101820", 'rx="40" stroke="#cfe6ee" stroke-width="6"') + rect(x + 14, 170 + (x * 7) % 90, 62, 330, "#b9c3cf", 'rx="26"') for x in (330, 560, 1270, 1500))
    b += ell(960, 720, 560, 150, "#8a5630", 'stroke="#d99a62" stroke-width="16"') + ell(960, 730, 470, 108, "#3a2414") + ell(960, 750, 110, 32, "#050302") + mv("pulse:.4,1.8", ell(960, 740, 340, 72, "#93a0ad", 'opacity=".55"'))
    b += mv("slide:180,90,.35,.75; vanish:.7,.15", g(rect(700, 560, 90, 150, "#20262f", 'rx="10" stroke="#8b93a3" stroke-width="6"') + line("M770 560 V440", "#8b93a3", 11) + line("M712 600 l40 40 l-22 50", "#c5ced9", 4), 'transform="rotate(-18 745 640)"')) + mv("slide:-190,80,.4,.8; vanish:.75,.15", g(rect(1090, 590, 130, 90, "#d8dee6", 'rx="16" stroke="#20262f" stroke-width="6"') + circ(1130, 635, 14, "#d2483a"), 'transform="rotate(12 1150 640)"'))
    b += mv("appear:.3,.05; flicker:.3", path("M420 380 Q700 480 940 730 L980 720 Q740 440 440 330z", "#aab6c2", 'opacity=".7" filter="url(#torn)"'))
    return b + rings((960, 740, 420, 1.8, 0), (960, 740, 420, 1.8, .9)) + mv("bob:5,2.5", path("M1660 1080 C1640 880 1500 760 1330 700 L1360 640 C1560 680 1760 800 1820 1080z", "url(#ceram)", 'stroke="#0a0b0d" stroke-width="7"'))


@still("dust")
def organ():
    b = rect(0, 0, 1920, 1080, "#0c0a08") + glow(960, 700, 1100, 620, .55)
    for i in range(15):
        x, h = 90 + i * 124, 420 + 330 * abs(math.sin(i * .46 + .35))
        b += rect(x - 42, 960 - h, 84, h + 20, "url(#bronzev)", 'stroke="#120d06" stroke-width="7"') + path(f"M{x - 30} {960 - h * .28:.0f} Q{x} {960 - h * .28 - 62:.0f} {x + 30} {960 - h * .28:.0f} z", "#070503") + ell(x, 960 - h, 42, 13, "#070503", 'stroke="#d9b77a" stroke-width="5"')
        b += mv(f"bob:20,{3 + i % 4 * .5}; pulse:.85,{2.6 + i % 5 * .4:.1f}", glow(x, round(960 - h - 50), 70, 110, .55, "brine"))
    b += rect(0, 950, 1920, 130, "#2a2013") + line("M0 954 H1920", "#d9b77a", 9)
    return b + "".join(mv(f"ripple:5,{o}", ell(960, 500, 1000, 520, "none", 'stroke="#ffdc9a" stroke-width="5" opacity=".3"')) for o in (0, 1.25, 2.5, 3.75)) + mv("bob:3,4", me(960, 1200, 1.4, "#ffdc9a"))


def tape_(y, h=250, c="#8f98a3"):
    return g(rect(0, y, 1920, h, c), 'filter="url(#rough)"') + rect(0, y, 1920, 13, "#c5ced9", 'opacity=".5"') + rect(0, y + h - 13, 1920, 13, "#30363f", 'opacity=".7"') + "".join(circ(60 + i * 100, y + 34, 10, "#14181f") + circ(60 + i * 100, y + h - 34, 10, "#14181f") for i in range(19))


def punch(x, y, s, size=58):
    return text(x + 3, y + 3, s, size, "#e0e6ec", 'opacity=".6"') + text(x, y, s, size, "#262c35")


@still("dust")
def lead_tape():
    b = stone("#3a342a", .5) + rect(0, 60, 1920, 300, "url(#bronzev)") + circ(330, 210, 118, "url(#ceram)", 'stroke="#d9b77a" stroke-width="13"') + mv("pulse:.5,3", glow(330, 210, 170, 170, .8, "cold")) + rect(560, 250, 1200, 40, "#070503", 'rx="12"') + glow(960, 560, 900, 420, .5)
    b += tape_(400, 260) + mv("wipe:.08,.55", punch(130, 520, "BADGE  7-1140-B", 64)) + mv("wipe:.4,.85", punch(130, 602, "MUNI RADIO  C-0932", 64)) + mv("appear:.6,.2", punch(1080, 560, "SURFACE ANOMALY", 72))
    return b + mv("bob:3,4", path("M0 1080 V850 Q200 780 420 850 L520 1080z M1920 1080 V850 Q1720 780 1500 850 L1400 1080z", "url(#ceram)", 'stroke="#0a0b0d" stroke-width="7"')) + mv("bob:3,3.4", me(960, 1290, 2.0, "#ffdc9a"))


@still("dust")
def ash_sun():
    b = rect(0, 0, 1920, 1080, "#221c18") + glow(960, 300, 900, 480, .6) + mv("pulse:.35,4", circ(960, 300, 150, "#0a0705") + circ(960, 300, 172, "none", 'stroke="#ffb45a" stroke-width="9" opacity=".7"') + glow(960, 300, 330, 330, .4, "red"))
    b += path("M0 640 L300 560 L620 620 L980 540 L1340 610 L1660 550 L1920 620 V1080 H0z", "#2f2a26", 'filter="url(#stone)"') + path("M0 780 Q960 700 1920 790 V1080 H0z", "#1c1917", 'filter="url(#stone)"')
    b += "".join(line(f"M{x} {y} V{y - 170} m0 50 l-44 -50 m44 90 l52 -62", "#0a0908", 11) for x, y in ((180, 800), (420, 770), (1500, 770), (1760, 810)))
    b += "".join(line(f"M{x} {y} v-70 q10 -30 20 0 v70", "#e8d9b8", 0) for x, y in ((0, 0),)) + path("M800 1080 V880 Q960 760 1120 880 V1080z", "#040304", 'stroke="#8a7a5c" stroke-width="16"') + glow(960, 1010, 130, 120, .8, "brine")
    b += mv("slide:0,-40,0,1; bob:2,1.2", "".join(at(x, y, s, path("M-30 0 L-40 -110 Q0 -150 40 -110 L30 0z", "#070605") + ell(0, -146, 19, 22, "#070605")) for x, y, s in ((700, 1040, 1), (780, 1010, .85), (1150, 1010, .85), (1230, 1040, 1), (610, 1075, 1.1), (1330, 1075, 1.1))))
    return b + "".join(mv(f"pass:-160,900,{p:.1f},{o:.1f}", circ(x, 60, r, "#8d857c", 'opacity=".75"')) for x, r, p, o in [(R.randint(160, 1900), R.randint(3, 7), R.uniform(7, 12), R.uniform(0, 12)) for _ in range(34)])




@still("dust")
def bowing():
    b = tape_(120, 840, "#7d8792") + mv("sway:4,7,960,-300", glow(960, 460, 900, 520, .5))
    b += "".join(circ(x, 350, 104, "#59626d", 'stroke="#262c35" stroke-width="13"') + circ(x + 5, 355, 104, "none", 'stroke="#e0e6ec" stroke-width="4" opacity=".5"') for x in (440, 960, 1480))
    fig = lambda x, y, s: at(x, y, s, path("M-90 0 L-80 -46 Q-20 -112 50 -72 L70 -16 L88 0z", "#262c35") + ell(82, -44, 26, 24, "#262c35") + line("M60 -24 L128 -2", "#262c35", 13) + line("M-84 -46 Q-20 -112 50 -76", "#e0e6ec", 4, 'opacity=".5"'))
    b += "".join(mv(f"appear:{.05 + i * .07:.2f},.1", fig(250 + (i % 6) * 280, 640 + (i // 6) * 190, 1.15)) for i in range(12))
    return b + mv("appear:.6,.2; bob:3,4", at(960, 640, 1.5, ""))


@still("dust")
def strata():
    b = rect(0, 0, 1920, 1080, "#12161c") + g(rect(620, 20, 680, 1040, "#7d7360", 'rx="60"'), 'filter="url(#stone)"') + rect(620, 20, 680, 1040, "url(#down)", 'opacity=".2" rx="60"')
    for y, h, c in ((60, 130, "#8f8266"), (210, 90, "#6d6350"), (320, 150, "#978a6c"), (560, 120, "#665d4c"), (720, 170, "#8a7e64"), (910, 110, "#5b5344")):
        b += path(f"M620 {y} Q800 {y - 20} 960 {y + 6} T1300 {y} V{y + h} Q1120 {y + h + 18} 960 {y + h - 6} T620 {y + h}z", c, 'opacity=".75"')
    b += path("M620 478 Q800 456 960 484 T1300 478 V548 Q1120 566 960 542 T620 548z", "#070605", 'filter="url(#rough)"') + mv("pulse:.6,3", glow(960, 514, 520, 110, .45, "red"))
    b += "".join(line(f"M1330 {60 + i * 60} h{44 if i % 5 == 0 else 22}", "#c5ced9", 4) for i in range(17)) + mv("appear:.25,.15", text(1410, 526, "CHARCOAL", 50, "#e8d9b8") + line("M1310 512 H1396", "#e8d9b8", 5))
    return b + mv("sway:5,6,300,200", glow(760, 420, 460, 420, .4)) + mv("bob:4,3.4", me(320, 1300, 2.3, "#e3b566"))


@still("dust")
def mercury():
    b = rect(0, 0, 1920, 1080, "#0c0a08") + g(rect(0, 0, 1920, 1080, "#4a3a22"), 'filter="url(#rough)"') + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".4"') + circ(960, 540, 470, "#b9c3cf", 'stroke="#d9b77a" stroke-width="40"') + circ(960, 540, 450, "url(#ceram)") + circ(960, 540, 450, "url(#vig)", 'opacity=".7"')
    b += "".join(mv(f"ripple:{1.5 + i * .23:.2f},{i * .4:.1f}; jitter:12", ell(960 + dx, 540 + dy, r, r * .8, "none", 'stroke="#f4f8fc" stroke-width="13" opacity=".7"')) for i, (dx, dy, r) in enumerate(((-160, -90, 180), (150, 60, 220), (-60, 170, 170), (120, -190, 150), (0, 0, 380))))
    b += "".join(mv(f"bob:22,{.7 + i * .13:.2f}; pulse:.6,{.9 + i * .1:.1f}", ell(960 + dx, 540 + dy, 58, 44, "#eef3f8", 'opacity=".75"') + ell(960 + dx + 8, 540 + dy + 10, 42, 28, "#5a6674", 'opacity=".7"')) for i, (dx, dy) in enumerate(((-230, 40), (-90, -200), (80, 210), (240, -60), (20, 10), (-150, 190), (190, 150))))
    b += mv("appear:.35,.2; flicker:.5", "".join(text(x, y, s, 34, "#20262f") for x, y, s in ((700, 420, "162.550"), (1060, 390, "CELL PING 88,214"), (640, 700, "46.36 MHz"), (1080, 720, "PSI 91.4"))))
    return b + "".join(line(f"M{960 + 520 * math.cos(a):.0f} {540 + 520 * math.sin(a):.0f} L{960 + 1050 * math.cos(a):.0f} {540 + 1050 * math.sin(a):.0f}", "#8a6a3b", 24) for a in (.4, 1.2, 2.0, 2.8, 3.6, 4.4, 5.2, 6.0))


@still("dust")
def crowd():
    b = rect(0, 0, 1920, 1080, "#0c1016") + "".join(rect(x, 420 - h, w, h + 60, "#1b2331") + "".join(rect(x + 13 + i * 26, 420 - h + 18 + j * 34, 11, 15, "#e3b566", f'opacity="{R.uniform(.15, .9):.2f}"') for i in range(int((w - 20) // 26)) for j in range(int(h // 34))) for x, w, h in ((30, 150, 230), (200, 120, 330), (340, 180, 190), (540, 130, 390), (690, 170, 270), (880, 140, 350), (1040, 190, 220), (1250, 130, 400), (1400, 170, 280), (1590, 140, 340), (1750, 150, 210)))
    b += "".join(ell(x, 450 + y, 6, 8, "#8b97ad") + rect(x - 7, 458 + y, 14, 22, "#8b97ad", 'rx="6"') for x, y in [(R.randint(20, 1900), R.randint(0, 16)) for _ in range(150)]) + rect(0, 482, 1920, 26, "#2b3040")
    b += path("M0 508 H1920 V1080 H0z", "#2b3038", 'filter="url(#stone)"') + "".join(line(d, "#07090d", 15) + line(d, "#59627a", 5) for d in ("M260 508 V760", "M700 508 V840", "M1200 508 V790", "M1620 508 V850"))
    b += "".join(mv(f"pass:0,300,{p},{o}", glow(x, 530, 40, 60, .9, "red")) for x, p, o in ((260, 1.7, 0), (260, 1.7, .8), (700, 1.9, .3), (700, 1.9, 1.2), (1200, 1.6, .5), (1200, 1.6, 1.3), (1620, 1.8, .1), (1620, 1.8, 1)))
    b += path("M0 1080 V940 Q960 790 1920 940 V1080z", "#0a0f16", 'stroke="#c9a46a" stroke-width="13"') + mv("pulse:.7,1.1", glow(960, 990, 900, 160, .8, "red"))
    return b + mv("jitter:6", "".join(line(f"M{x} {y} q30 -14 60 0 t60 0", "#d2483a", 5, 'opacity=".6"') for x, y in ((200, 800), (640, 880), (1140, 830), (1560, 890))))


@still("dust")
def punched():
    b = stone("#2e2018", .4) + mv("pulse:.7,1", rect(0, 0, 1920, 1080, "#a5281c", 'opacity=".25"') + glow(960, 540, 1000, 560, .6, "red")) + tape_(130, 230) + tape_(430, 230) + tape_(730, 230)
    b += mv("wipe:.04,.25", punch(130, 268, "PROTECT SEALED REMNANT", 88)) + mv("wipe:.3,.5", punch(130, 568, "PRESERVE LIFE FROM ASH", 88)) + mv("wipe:.6,.78; jitter:9", punch(130, 868, "QUARANTINE SURFACE", 104))
    return b + mv("bob:26,.5", rect(1500, 60, 230, 90, "url(#bronzev)", 'rx="16" stroke="#120d06" stroke-width="8"') + rect(1580, 150, 70, 90, "#5a6272"))


@still("mist")
def army():
    b = rect(0, 0, 1920, 1080, "#0a1017") + glow(960, 380, 900, 460, .9, "brine")
    for r in range(4):
        k, y = .34 + r * .2, 560 + r * 145
        b += "".join(path(f"M{960 + (j - 4) * 480 * k - 150 * k:.0f} {y} V{y - 420 * k:.0f} Q{960 + (j - 4) * 480 * k:.0f} {y - 640 * k:.0f} {960 + (j - 4) * 480 * k + 150 * k:.0f} {y - 420 * k:.0f} V{y}z", "#070a0f", f'stroke="#6b7888" stroke-width="{13 * k:.0f}"') for j in range(9)) if r == 0 else ""
        n = [11, 9, 7, 5][r]
        b += rect(0, 0, 1, 1, "none") + mv(f"slide:0,-26,0,1; bob:{3 + r * 2},1.1,{r}", "".join(warden(round(960 + (j - (n - 1) / 2) * 420 * k), y, round(k, 2)) for j in range(n)) + rect(0, y - 460 * k, 1920, 480 * k, "#0a1017", f'opacity="0"'))
        b += rect(0, y - 30, 1920, 60, "#26303b", 'opacity=".55" filter="url(#b16)"')
    return b + steam(300, 700, 160, 500, 5, .25) + steam(1600, 720, 160, 500, 6, .25) + mv("bob:3,3", me(960, 1290, 1.7, "#cfe6ee"))


@still("dust")
def mains():
    b = rect(0, 0, 1920, 1080, "#0c1016") + rect(0, 150, 1920, 60, "#39414e") + "".join(rect(x, y, w, 160 - y, "#1b2331") + "".join(rect(x + 18 + i * 34, y + 18, 13, 15, "#e3b566") for i in range(int((w - 20) // 34))) for x, y, w in ((60, 40, 260), (420, 60, 190), (760, 20, 300), (1200, 50, 220), (1560, 30, 280)))
    b += path("M0 210 H1920 V1080 H0z", "#3a352c", 'filter="url(#stone)"')
    for x in (330, 960, 1590):
        b += rect(x - 120, 210, 240, 870, "#0a0f14") + rect(x - 120, 210, 26, 870, "#59627a") + rect(x + 94, 210, 26, 870, "#59627a") + rect(x - 94, 210, 188, 870, "#203038", 'opacity=".8"') + "".join(rect(x - 134, y, 268, 34, "#39414e", 'stroke="#0a0d12" stroke-width="5"') for y in (330, 640, 950))
        b += mv(f"pass:0,-330,7,{x % 5}", g("".join(at(x + (-1) ** i * 22, 560 + i * 170, .4, "") for i in range(1)))) if False else "".join(mv(f"slide:0,-190,0,1; bob:7,{.9 + i * .07:.2f}", warden(x + (-1) ** i * 24, 640 + i * 210, .5)) for i in range(3))
    b += "".join(mv(f"pass:0,-560,1.8,{o}", ell(x, 1040, 60, 9, "#9fd6ea", 'opacity=".5"')) for x in (330, 960, 1590) for o in (0, .6, 1.2))
    return b + mv("still", rect(0, 150, 1920, 62, "#39414e") + "".join(rect(40 + i * 130, 177, 60, 7, "#e8d9b8", 'opacity=".6"') for i in range(15)))


@still("mist")
def witness():
    b = parliament_() + machine_(960, 800, .95) + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".2"') + mv("pulse:.8,.9", glow(960, 330, 700, 460, .7, "red"))
    return b + mv("bob:3,.9", warden(560, 1240, 1.7)) + mv("bob:3,.9", warden(1360, 1240, 1.7)) + mv("bob:4,2.2", me(960, 1310, 1.75, "#d2806a")) + mv("jitter:8", rect(0, 0, 1, 1, "none"))


@still("dust")
def city_map():
    b = rect(0, 0, 1920, 1080, "#0c0a08") + g(rect(0, 0, 1920, 1080, "#3a2e1c"), 'filter="url(#rough)"') + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".45"') + ell(960, 540, 830, 480, "#121a22", 'stroke="#d9b77a" stroke-width="30"') + glow(960, 540, 780, 440, .6, "cold")
    lines_ = "".join(f"M{x} {540 - y} V{540 + y} " for x, y in ((360, 300), (520, 370), (680, 420), (840, 440), (1000, 445), (1160, 430), (1320, 395), (1480, 335))) + "".join(f"M{960 - x} {y} H{960 + x} " for x, y in ((560, 210), (700, 320), (770, 430), (795, 540), (770, 650), (700, 760), (560, 870)))
    b += mv("appear:.05,.25", line(lines_, "#a9c9dc", 5, 'opacity=".7"') + line("M330 760 Q620 690 760 560 T1180 420 T1600 330", "#7fc0dc", 36, 'opacity=".6"') + line("M420 300 L1500 800", "#cfe0f2", 13))
    nodes = [(520, 430, "SCHOOL"), (840, 320, "HOSPITAL"), (1160, 650, "RAIL YARD"), (680, 760, ""), (1320, 430, "SCHOOL"), (1000, 540, "7TH ST"), (1480, 650, ""), (1000, 870, "HOSPITAL"), (360, 540, ""), (1160, 210, ""), (680, 540, "")]
    for i, (x, y, s) in enumerate(nodes):
        b += mv(f"appear:{.25 + i * .05:.2f},.03; pulse:.5,1.6", glow(x, y, 76, 76, 1, "red") + circ(x, y, 17, "#e0503f") + circ(x, y, 32, "none", 'stroke="#e0503f" stroke-width="5"')) + (mv(f"appear:{.3 + i * .05:.2f},.05", text(x + 44, y - 20, s, 30, "#f0c9c0")) if s else "")
    return b


# Chapter 7 -------------------------------------------------------------------
@still("dust")
def breach():
    b = rect(0, 0, 1920, 1080, "#07090d") + "".join(g(rect(960 - w, 0, 2 * w, 1080, c), 'filter="url(#stone)"') for w, c in ((960, "#2c333f"), (520, "#39414f"), (330, "#151a22"))) + path("M630 0 H1290 L1200 330 H720z", "#cfd9e6", 'opacity=".5" filter="url(#b16)"') + glow(960, 60, 520, 420, .9, "cold")
    b += "".join(line(d, "#07090d", 13, 'filter="url(#torn)"') for d in ("M630 260 L430 380 L300 330", "M1290 200 L1480 330 L1690 300", "M630 640 L480 720", "M1290 700 L1500 760"))
    for i, (x, y) in enumerate(((800, 330), (1100, 440), (930, 620))):
        b += line(f"M{x} 0 V{y - 200}", "#8b97ad", 5) + mv(f"slide:0,130,0,1; bob:4,{1.6 + i * .3}", line(f"M{x} {y - 330} V{y - 190}", "#8b97ad", 5) + reyes(x, y, .75, "#cfe0f2") + mv("x", "").replace('<g data-anim="x"></g>', "")) + mv(f"slide:0,130,0,1; blink:{.31 + i * .17:.2f}", glow(x + 90, y - 60, 100, 80, 1) + path(f"M{x + 70} {y - 70} l70 34 l-54 6 l30 44 l-50 -36z", "#fff0cf"))
    return b + "".join(mv(f"fall:900,{p},{o}", path(f"M{x} 60 l26 -14 l18 24 l-24 20z", "#59627a")) for x, p, o in ((680, 1.7, 0), (1230, 2.1, .9), (1010, 2.6, 1.5), (860, 1.9, .4))) + mv("jitter:14; pulse:.6,2", path("M630 1080 Q960 900 1290 1080z", "#8b97ad", 'opacity=".25" filter="url(#b16)"'))


@still("mist")
def slack():
    b = parliament_() + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".3"') + mv("jitter:12", machine_(960, 760, .8)) + mv("pulse:.7,1.3", glow(960, 330, 700, 400, .5))
    b += mv("sway:3,3,520,1100", warden(520, 1150, 1.75)) + mv("sway:3,3.4,1400,1100", warden(1400, 1150, 1.75))
    b += mv("vanish:.55,.1; slide:0,120,.4,.6; bob:4,1.4", me(960, 1180, 1.75, "#cfe6ee")) + mv("appear:.55,.05; slide:0,40,.6,.8", at(960, 1040, 1.6, path("M-90 0 Q-70 -50 -20 -44 Q10 -80 60 -40 Q100 -30 96 0z", "#151b25", 'stroke="#cfe6ee" stroke-width="4"')))
    return b + mv("still", rect(760, 1036, 400, 44, "#0a0d12", 'stroke="#8a6a3b" stroke-width="8"')) + steam(700, 1060, 90, 260, 3, .3) + steam(1230, 1060, 90, 260, 3.6, .3)


@still("mist")
def iron_stair():
    b = rect(0, 0, 1920, 1080, "#07090d") + g(rect(0, 0, 1920, 1080, "#2b3036"), 'filter="url(#stone)"') + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".45"') + line("M960 -20 V1100", "#3a3f48", 46) + line("M952 -20 V1100", "#7d8594", 7)
    for i in range(15):
        a = i * .62
        x, y = 960 + 430 * math.cos(a), 40 + i * 74
        b += path(f"M960 {y} L{x:.0f} {y + 26 * math.sin(a):.0f} l{90 * math.sin(a) + 20:.0f} 34 L960 {y + 26}z", "#4a505c" if math.sin(a) > 0 else "#2f343d", 'stroke="#07090d" stroke-width="5"') + line(f"M{x:.0f} {y + 26 * math.sin(a):.0f} v-120", "#59606d", 7)
    b += glow(960, 1010, 620, 260, .6, "warm") + mv("slide:0,60,0,1; bob:6,.8", me(1130, 640, .95, "#e3b566")) + mv("slide:0,60,0,1; sway:6,3,1130,440", path("M1130 440 L880 1010 L1330 1010z", "url(#warm)", 'opacity=".35" filter="url(#b16)"'))
    return b + drips((600, 40, 960, 2.2, 0), (1420, 40, 960, 2.9, 1.2))


def lock_():
    b = rect(0, 0, 1920, 1080, "#0a0c0f") + g(rect(0, 0, 1920, 1080, "#4a4d52"), 'filter="url(#stone)"') + "".join(line(f"M{R.randint(0, 1900)} {R.randint(0, 760)} l{R.randint(18, 46)} {R.randint(24, 60)}", "#1a1c20", 6, 'opacity=".7"') for _ in range(130)) + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".42"') + path("M0 820 H1920 V1080 H0z", "#1c2126", 'filter="url(#wet)"')
    return b


@still("mist")
def granite_lock():
    b = lock_() + glow(960, 480, 900, 480, .5) + "".join(rect(x - 56, 330, 112, 500, "url(#bronzev)", 'rx="14" stroke="#120d06" stroke-width="7"') + rect(x - 24, 190, 48, 150, "#8b93a3") + circ(x, 640, 46, "#7d8792", 'stroke="#120d06" stroke-width="7"') + circ(x, 640, 14, "#120d06") for x in range(260, 1500, 170))
    b += pipe(1690, -20, 1690, 1100, 120) + mv("sway:4,5,960,1100", path("M900 1000 L300 200 H1500z", "url(#warm)", 'opacity=".28" filter="url(#b16)"'))
    return b + mv("slide:120,0,0,1; bob:4,1.5", me(800, 1090, 1.6, "#e3b566")) + drips((500, 30, 940, 3, 0), (1240, 30, 940, 4.1, 2))


@still("dust")
def pistons():
    b = lock_() + mv("sway:3,5,960,-300", glow(960, 460, 820, 520, .6))
    for i, x in enumerate((240, 600, 960, 1320, 1680)):
        b += rect(x - 105, 250, 210, 600, "url(#bronzev)", 'rx="22" stroke="#120d06" stroke-width="10"') + circ(x, 660, 80, "#7d8792", 'stroke="#120d06" stroke-width="9"') + circ(x, 660, 24, "#120d06") + rect(x - 74, 330, 148, 76, "#d9b77a", 'rx="6"') + text(x - 60, 384, ("11 MI", "19 MI", "0 MI", "34 MI", "60 MI")[i], 38, "#2a2013")
        rod = rect(x - 38, 90, 76, 190, "#aeb8c8", 'stroke="#20262f" stroke-width="7"')
        b += mv("bob:34,1.1", rod) if i == 2 else rod
    b += path("M760 930 H1160 L1220 1010 H700z", "#8a5630", 'stroke="#d99a62" stroke-width="8"') + mv("sway:7,2.6,620,960", line("M620 960 Q760 900 860 950", "#e0935a", 11)) + mv("sway:7,3,1330,960", line("M1330 960 Q1180 880 1080 940", "#e0935a", 11))
    return b + mv("pulse:.6,1.6", glow(960, 960, 330, 130, .7))


@still("dust")
def telegraph():
    b = valley_(0)
    pts = [(210, 700), (560, 860), (930, 680), (1290, 880), (1660, 720)]
    b += "".join(line(f"M{a[0]} {a[1]} L{c[0]} {c[1]}", "#e3b566", 5, 'stroke-dasharray="4 22" opacity=".8"') for a, c in zip(pts, pts[1:]))
    for i, (x, y) in enumerate(pts):
        b += path(f"M{x - 130} {y + 70} V{y} Q{x} {y - 120} {x + 130} {y} V{y + 70}z", "#070a0e", 'stroke="#a9b4c4" stroke-width="7"') + "".join(rect(x - 90 + j * 48, y + 14 - (j % 2) * 16, 36, 54 + (j % 2) * 16, "#5c6a7b") for j in range(4)) + glow(x, y + 20, 130, 80, .6, "brine")
        b += "".join(mv(f"ripple:4.5,{i * .9 + o:.1f}", circ(x, y, 250, "none", 'stroke="#ffdc9a" stroke-width="7" opacity=".6"')) for o in (0, .4, .8))
    return b + "".join(mv(f"pass:{c[0] - a[0]},{c[1] - a[1]},2.4,{i * .5}", glow(a[0], a[1], 40, 40, 1)) for i, (a, c) in enumerate(zip(pts, pts[1:])))


@still("dust")
def gauge_rise():
    b = lock_() + mv("pulse:.7,1.2", glow(960, 520, 900, 620, .7, "red")) + pipe(960, -20, 960, 1100, 90) + gauge(960, 540, 380, -190, "slide:0,0,0,1; sway:0,1,{x},{y}")
    b = b.rsplit('<g data-anim="slide:0,0', 1)[0] + "</g>" * 0
    for i in range(12):
        a = math.radians(-190 + i * 15)
        n = line(f"M{960 - 60 * math.cos(a):.0f} {540 - 60 * math.sin(a):.0f} L{960 + 245 * math.cos(a):.0f} {540 + 245 * math.sin(a):.0f}", "#14100a", 21) + circ(960, 540, 34, "#14100a")
        b += mv(f"appear:{i / 12.5:.3f},.02" + (f"; vanish:{(i + 1) / 12.5:.3f},.02" if i < 11 else "") + "; jitter:3", n)
    b += mv("pulse:.5,1", circ(1238, 540, 20, "#d2483a") + glow(1238, 540, 90, 90, .8, "red"))
    return b + mv("bob:4,2", me(330, 1290, 2.3, "#d2806a")) + steam(1500, 1000, 130, 560, 4, .25)


def bleed_(ang=0):
    return circ(1060, 520, 300, "none", 'stroke="#3a2a22" stroke-width="66"') + circ(1060, 520, 300, "none", 'stroke="#8a4a34" stroke-width="44"') + circ(1056, 512, 300, "none", 'stroke="#c98a6a" stroke-width="8" opacity=".6"') + "".join(line(f"M1060 520 L{1060 + 290 * math.cos(ang + i * math.tau / 5):.0f} {520 + 290 * math.sin(ang + i * math.tau / 5):.0f}", "#7a4230", 40) for i in range(5)) + circ(1060, 520, 74, "#5b3226", 'stroke="#c98a6a" stroke-width="7"')


@still("dust")
def bleed_valve():
    b = lock_() + mv("pulse:.6,1.3", glow(1060, 520, 700, 520, .55, "red")) + pipe(1060, -20, 1060, 1100, 150) + mv("sway:14,7,1060,520", bleed_(.3))
    b += mv("vanish:.4,.04", line("M800 420 Q1060 640 1320 400", "#aeb8c8", 26, 'stroke-dasharray="26 20"') + rect(1010, 540, 110, 120, "url(#bronze)", 'rx="12" stroke="#120d06" stroke-width="7"')) + mv("appear:.42,.02; slide:-40,260,.42,.6; vanish:.6,.05", line("M800 520 l120 50", "#aeb8c8", 26, 'stroke-dasharray="26 20"')) + mv("appear:.42,.02; slide:50,280,.42,.58; vanish:.58,.05", line("M1200 540 l130 -60", "#aeb8c8", 26, 'stroke-dasharray="26 20"'))
    return b + mv("slide:40,20,.3,.45; bob:8,1.1", me(520, 1250, 2.35, "#d2806a") + line("M640 900 L960 610", "#8b93a3", 30) + line("M634 892 L954 602", "#dfe7f0", 6))


@still("mist")
def blast():
    b = lock_() + pipe(420, -20, 420, 1100, 150) + ell(520, 520, 70, 110, "#050608", 'stroke="#8b93a3" stroke-width="22"')
    b += mv("flicker:.15", path("M520 440 C900 200 1500 40 1920 -40 V1080 C1500 980 900 780 520 600z", "#e6edf3", 'opacity=".8" filter="url(#b16)"') + glow(1100, 500, 900, 560, .7, "cold"))
    b += "".join(mv(f"pass:{dx},{dy},{p},{o}", ell(620, 520, 130, 100, "#ffffff", 'opacity=".6" filter="url(#b16)"')) for dx, dy, p, o in ((1100, -340, .9, 0), (1200, 60, .8, .2), (1050, 330, 1, .5), (1200, -120, .85, .6), (1150, 200, .95, .75)))
    return b + mv("slide:200,-20,0,.12; jitter:6", at(1500, 900, 1.6, path("M-60 60 L-120 -20 L-40 -90 L30 -190 Q70 -210 96 -170 L60 -60 L130 40 L80 66 L10 -10 L-20 60z", "#05070a", 'stroke="#ffffff" stroke-width="4"') + ell(96, -206, 30, 32, "#05070a")))




@still("dust")
def half_deaf():
    b = rect(0, 0, 1920, 1080, "#0a0c10") + g(rect(0, 0, 1920, 1080, "#3a3d42"), 'filter="url(#stone)" opacity=".6"') + rect(0, 0, 960, 1080, "#000", 'opacity=".62"') + glow(1300, 560, 620, 520, .5, "cold")
    b += mv("bob:3,4,0", me(960, 1420, 3.0, "#cfe0f2")) + mv("bob:3,4,0; pulse:.5,1.3", glow(856, 610, 90, 80, .9, "red") + line("M858 640 Q842 700 854 770", "#a5281c", 9))
    b += "".join(mv(f"pass:360,0,2.2,{o}", line(f"M{1120} 500 q30 -90 60 0 t60 0 t60 0 t60 0 t60 0", "#c9d3e2", 7, 'opacity=".6"')) for o in (0, 1.1))
    return b + line("M60 560 H740", "#c9d3e2", 6, 'opacity=".75"')


@still("mist")
def gauge_fall():
    b = lock_() + mv("vanish:.3,.4", glow(960, 520, 900, 620, .6, "red")) + mv("appear:.4,.4", glow(960, 520, 900, 620, .5, "cold")) + pipe(960, -20, 960, 1100, 90)
    q = gauge(960, 500, 350, -190, "sway:0,1,{x},{y}")
    b += q.rsplit('<g data-anim="sway', 1)[0]
    for i in range(12):
        a = math.radians(-24 - i * 14.5)
        n = line(f"M{960 - 56 * math.cos(a):.0f} {500 - 56 * math.sin(a):.0f} L{960 + 225 * math.cos(a):.0f} {500 + 225 * math.sin(a):.0f}", "#14100a", 19) + circ(960, 500, 31, "#14100a")
        b += mv(f"appear:{i / 14:.3f},.02" + (f"; vanish:{(i + 1) / 14:.3f},.02" if i < 11 else ""), n)
    return b + steam(330, 1060, 170, 760, 5, .4) + steam(1500, 1060, 170, 760, 6.2, .4) + mv("bob:4,3.4", me(1560, 1300, 2.2, "#cfe0f2", -1)) + drips((620, 40, 960, 2.7, 0))


@still("rain")
def winch():
    b = rect(0, 0, 1920, 1080, "#07090d") + g(rect(420, 0, 1080, 1080, "#2c333f"), 'filter="url(#stone)"') + rect(420, 0, 1080, 1080, "#07090d", 'opacity=".4"') + "".join(rect(x, 0, 26, 1080, "#4a5265") for x in (520, 1374)) + glow(960, 60, 520, 380, .9)
    b += mv("still", glow(960, 1060, 620, 260, .9, "red") + glow(960, 1080, 430, 170, .9)) + "".join(mv(f"bob:30,{p}; pulse:.5,{p}", ell(x, 1010, 210, 90, "#59554e", 'opacity=".7" filter="url(#b16)"')) for x, p in ((640, 1.7), (960, 2.2), (1290, 1.9)))
    b += "".join(line(f"M{x} -10 V700", "#8b97ad", 7) for x in (760, 1160)) + mv("slide:0,-190,0,1; jitter:8", rect(640, 760, 640, 46, "#c9a227", 'stroke="#14181f" stroke-width="7"') + "".join(path(f"M{650 + i * 80} 804 l40 -42 h34 l-40 42z", "#14181f") for i in range(8)) + line("M760 700 V760 M1160 700 V760", "#8b97ad", 7) + person(790, 762, 1.15, "#ffdc9a", hat=False) + person(1130, 762, 1.15, "#ffdc9a", -1, hat=False) + rect(764, 456, 52, 24, "#59627a", 'rx="9"') + rect(1104, 456, 52, 24, "#59627a", 'rx="9"') + at(960, 762, 1.05, path("M-80 0 L-70 -70 L-40 -150 Q0 -180 40 -150 L64 -70 L90 0z", "#05070a", 'stroke="#ffdc9a" stroke-width="4"') + ell(8, -186, 28, 30, "#05070a")))
    return b + "".join(mv(f"fall:1000,{p},{o}", path(f"M{x} 30 l34 -18 l22 30 l-30 26z", "#59627a")) for x, p, o in ((570, 1.6, 0), (1320, 1.9, .7), (900, 2.4, 1.3)))


@still("dust")
def briefing():
    b = rect(0, 0, 1920, 1080, "#39424c") + rect(0, 0, 1920, 1080, "url(#down)", 'opacity=".25"') + rect(0, 660, 1920, 420, "#262d35") + rect(1500, 170, 250, 490, "#2b333c", 'stroke="#59646f" stroke-width="9"') + circ(1720, 430, 11, "#aeb8c8")
    b += mv("flicker:.35", rect(560, 60, 800, 34, "#f4f8f2", 'rx="8"') + glow(960, 110, 900, 420, .7, "cold")) + path("M300 700 H1620 L1800 940 H120z", "#7d8792", 'stroke="#1b2129" stroke-width="7"') + path("M120 940 H1800 V990 H120z", "#4a535d")
    b += mv("bob:3,4.4", vance(960, 830, 1.65, "#dfe9ee")) + mv("still", path("M300 760 H1620 L1800 940 H120z", "#7d8792") + path("M120 940 H1800 V990 H120z", "#4a535d")) + mv("slide:0,60,.15,.5", path("M860 790 H1070 L1090 870 H840z", "#eef1ea", 'stroke="#59646f" stroke-width="4"') + "".join(line(f"M{872 - i * 2} {804 + i * 13} H{1056 + i * 2}", "#8b93a3", 3) for i in range(4)))
    return b + mv("bob:3,3.8", person(960, 1400, 2.15, "#dfe9ee", hat=False) + rect(868, 800, 26, 30, "#f4f8f2", 'rx="8"'))


@still("dust")
def signature():
    b = g(rect(0, 0, 1920, 1080, "#6a747f"), 'filter="url(#rough)"') + mv("flicker:.2", glow(960, 200, 1100, 620, .5, "cold")) + path("M420 90 L1510 60 L1560 1080 H380z", "#eceee6", 'stroke="#4a535d" stroke-width="5"') + text(520, 190, "INCIDENT REPORT 114-7", 50, "#262c35") + text(520, 260, "CAUSE: ROUTINE SINKHOLE", 38, "#262c35")
    b += "".join(rect(520, 310 + i * 62, w, 26, "#14181f") if i % 2 else line(f"M520 {326 + i * 62} H{520 + w}", "#8b93a3", 7) for i, w in enumerate((860, 620, 900, 480, 840))) + line("M560 860 H1330", "#262c35", 5) + text(500, 862, "X", 50, "#262c35") + rect(1330, 940, 120, 60, "none", 'stroke="#a5281c" stroke-width="7"') + text(1346, 984, "114", 44, "#a5281c")
    b += mv("wipe:.2,.75", line("M590 840 C640 740 680 760 660 840 C700 780 740 780 750 836 C800 770 830 790 840 836 C900 740 940 800 930 840 C990 790 1040 800 1060 836 Q1130 800 1230 822", "#1b2a5a", 8))
    return b + mv("slide:620,0,.2,.75; bob:5,.7", g(line("M610 830 L850 560", "#14181f", 26) + line("M610 830 L632 804", "#c9a46a", 13) + path("M700 1080 C660 900 690 760 760 700 C800 670 850 690 830 740 L790 800 C870 770 930 800 900 850 C960 860 990 910 960 1080z", "#10151d", 'stroke="#dfe9ee" stroke-width="5"')))


@still("rain")
def night_bus():
    b = rect(0, 0, 1920, 1080, "#0a0d13") + path("M0 620 L380 540 L800 600 L1240 520 L1920 610 V1080 H0z", "#121822") + rect(0, 800, 1920, 280, "#171c25", 'filter="url(#wet)"') + "".join(mv(f"pass:-1000,0,{p},{o}", rect(1500, 870, 260, 11, "#e8d9b8", 'opacity=".6"')) for p, o in ((1.4, 0), (1.4, .7)))
    b += "".join(mv(f"pass:-1800,0,2.8,{o}", line("M1880 330 V800 M1880 330 h-90", "#2b3040", 13) + glow(1790, 350, 120, 90, .9)) for o in (0, 1.4))
    bus = rect(330, 360, 1240, 470, "#39465a", 'rx="50" stroke="#07090d" stroke-width="9"') + rect(330, 680, 1240, 34, "#a5583a") + "".join(rect(390 + i * 190, 420, 160, 180, "#e3c98a" if i != 3 else "#f0dca8", 'rx="14" stroke="#07090d" stroke-width="8"') for i in range(6)) + at(1040, 602, .56, ell(0, -230, 30, 34, "#07090d") + path("M-66 0 L-60 -140 Q0 -210 60 -140 L66 0z", "#07090d")) + "".join(circ(x, 830, 74, "#07090d") + circ(x, 830, 34, "#59627a") for x in (580, 1330))
    return b + mv("bob:5,.8", bus + glow(1590, 730, 130, 80, 1)) + mv("bob:5,.8", path("M1560 720 L1920 660 V860z", "url(#warm)", 'opacity=".6"'))


@still("rain")
def motel():
    b = rect(0, 0, 1920, 1080, "#0a0d14") + glow(1500, 330, 520, 360, .4, "red") + path("M200 480 H1280 V850 H200z", "#2b3040", 'filter="url(#rough)"') + path("M160 480 L230 410 H1260 L1330 480z", "#171c26") + rect(0, 850, 1920, 230, "#12161e", 'filter="url(#wet)"')
    b += "".join(rect(270 + i * 250, 590, 96, 260, "#1b2130", 'stroke="#07090d" stroke-width="6"') + rect(386 + i * 250, 610, 90, 110, "#e3b566" if i == 2 else "#141a24", 'stroke="#07090d" stroke-width="6"') for i in range(4)) + mv("flicker:.25", glow(930, 665, 190, 150, .8))
    b += rect(1480, 420, 26, 430, "#3a3f4b") + rect(1370, 230, 330, 190, "#141017", 'rx="16" stroke="#59627a" stroke-width="7"') + mv("flicker:.55", text(1408, 348, "MOTEL", 80, "#ff7a66") + glow(1535, 325, 260, 160, .6, "red")) + mv("blink:3.1", text(1440, 398, "VACANCY", 32, "#9fd6ea"))
    return b + mv("pass:1900,0,6,1", glow(130, 930, 125, 60, 1) + glow(190, 930, 70, 36, 1))


@still("dust")
def glass_floor():
    b = rect(0, 0, 1920, 1080, "#12100e") + rect(0, 0, 1920, 620, "#2a2622") + rect(0, 560, 1920, 62, "#3a332b") + path("M0 622 H1920 V1080 H0z", "#55585c", 'filter="url(#stone)"') + path("M0 622 H640 Q700 760 560 880 Q430 980 480 1080 H0z", "#4a2f2a", 'filter="url(#rough)" stroke="#1d120f" stroke-width="9"') + path("M640 622 Q760 700 700 800 Q640 860 560 880 Q700 760 640 622z", "#6b4a40") + glow(1500, 260, 520, 420, .6) + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".22"')
    b += "".join(mv(f"ripple:3.6,{o}", ell(1130, 860, 520, 150, "none", 'stroke="#ffdc9a" stroke-width="8" opacity=".6"')) for o in (0, .45, .9))
    b += path("M1040 660 L1070 860 Q1130 880 1190 860 L1220 660z", "#cfe0f2", 'opacity=".28" stroke="#eef5fb" stroke-width="6"') + ell(1130, 660, 90, 20, "#cfe0f2", 'opacity=".5" stroke="#ffffff" stroke-width="5"') + line("M1066 690 L1090 840", "#fff", 9, 'opacity=".6"')
    # lying listener: head on the glass, body along the floor
    return b + mv("bob:3,4.6", path("M1130 660 C1040 640 1040 520 1140 500 C1240 490 1290 570 1250 640 C1300 660 1330 650 1380 610 C1500 560 1700 600 1920 700 V1000 C1700 960 1500 900 1360 860 L1250 1000 L1190 960 L1270 800 C1240 740 1230 690 1220 660z", "#07090d", 'stroke="#ffb45a" stroke-width="5"'))


# Extra angles ----------------------------------------------------------------
@still("mist")
def parapet():
    b = g(cavern_().split('<g data-anim')[0], 'filter="url(#b4)"') + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".2"')
    b += mv("sway:9,8,1420,560", path("M1420 560 L300 760 L420 980z", "url(#warm)", 'opacity=".4" filter="url(#b16)"')) + mv("bob:4,3.6,0", reyes(1330, 1330, 2.7, "#cfe6ee", -1))
    return b + mv("still", rect(0, 880, 1920, 40, "#7a8796", 'filter="url(#stone)"') + rect(0, 916, 1920, 170, "#3d4856", 'filter="url(#stone)"') + "".join(rect(60 + i * 160, 950, 60, 130, "#1a222c", 'rx="26"') for i in range(12)))


@still("dust")
def dead_beacon():
    b = vathouse() + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".45"') + glow(960, 700, 900, 460, .6)
    b += mv("bob:4,2.4,0", ellis(620, 1330, 2.5, "#ffb45a")) + mv("bob:4,3.4,0", reyes(1420, 1350, 2.6, "#ffb45a", -1))
    b += mv("bob:9,.9,1", path("M770 860 C900 880 960 920 1000 960 L1010 1030 C930 1040 820 1050 760 1030z", "#05070a", 'stroke="#ffb45a" stroke-width="4"'))
    return b + mv("bob:9,.9,1", rect(930, 800, 130, 190, "#14181f", 'rx="16" stroke="#8b93a3" stroke-width="7"') + rect(950, 826, 90, 80, "#07100c", 'rx="6"') + line("M1040 800 V690", "#8b93a3", 9)) + mv("blink:4.3", circ(995, 950, 9, "#d2483a") + glow(995, 950, 60, 60, .6, "red"))


# The one with the long hands (10-2C hook thread) --------------------------------
def pale_fingers(x, y, s, rot=0, n=5, flip=False, c="url(#wax)"):
    """Overlong fingers coming over an edge; knuckles at (x, y)."""
    b = ""
    for i in range(n):
        fx, ln = (i - (n - 1) / 2) * 34, (150, 205, 220, 196, 150)[i % 5]
        d = f"M{fx * .8:.0f} -30 L{fx:.0f} {ln * .34:.0f} L{fx * 1.12:.0f} {ln * .68:.0f} L{fx * 1.05:.0f} {ln}"
        b += line(d, "#1a2024", 31) + line(d, "#a9b0a6", 23) + line(d, "#d5d6cb", 7, 'transform="translate(-5 0)" opacity=".7"') + "".join(line(f"M{fx - 8:.0f} {ln * k:.0f} h16", "#5f6a68", 4) for k in (.34, .68))
    return at(x, y, s, b, rot, flip)


@still("static:0,0,1920,1080")
def shoulder_hand():
    b = rect(0, 0, 1920, 1080, "#1c222b", 'filter="url(#stone)"') + glow(960, 480, 760, 560, .7) + path("M470 1080 V260 Q960 40 1450 260 V1080", "none", 'stroke="#59627a" stroke-width="24" filter="url(#torn)"') + rect(1240, 230, 180, 850, "url(#bronzev)") + rect(500, 230, 180, 850, "url(#bronzev)") + path("M680 230 H1240 V1080 H680z", "#090c10", 'opacity=".72"')
    b += mv("bob:3,4", ell(960, 330, 150, 170, "#8f9a94", 'opacity=".10"') + path("M620 1080 C640 820 700 720 800 690 L1050 690 C1120 760 1130 900 1130 1080z", "#05070a", 'opacity=".9"'))
    b += mv("bob:4,3.4", at(960, 1130, 2.35, person(0, 0, 1, "#ffdc9a", 1, hat=False) + path("M-34 -290 Q-36 -340 0 -342 Q36 -340 34 -290z", "#c9a13a", 'stroke="#2a2013" stroke-width="3"') + path("M-52 -226 L-20 -262 L-14 -90 H-54z M52 -226 L20 -262 L14 -90 H54z", "#b5642a", 'opacity=".8"')))
    b += mv("appear:.12,.2; bob:4,3.4", pale_fingers(1064, 560, 1.05, 8))
    return b + mv("still", text(90, 110, "HELMET CAM 04   REPLAY", 32) + text(1560, 110, "02:57:39", 32) + "".join(line(d, "#e8d9b8", 5) for d in ("M900 500 h-50 v50", "M1230 500 h50 v50", "M900 830 h-50 v-50", "M1230 830 h50 v-50"))) + mv("blink:1.4", rect(1500, 84, 9, 28, "#e8d9b8") + rect(1516, 84, 9, 28, "#e8d9b8"))


def bare_foot(x, y, s, rot=0, flip=False, o=.95):
    b = path("M-24 90 C-40 40 -34 0 -38 -50 C-40 -96 40 -100 38 -48 C38 0 22 40 26 88 C24 124 -20 126 -24 90z", "#06080b") + "".join(ell(-32 + i * 17, -112 - (2 - abs(i - 1.6)) * 9, 8.5 - i * .6, 17, "#06080b") for i in range(5)) + line("M-32 60 C-44 20 -38 0 -44 -50", "#8fa3b8", 4, 'opacity=".5"')
    return g(at(x, y, s, b, rot, flip), f'opacity="{o}"')


@still("rain")
def bare_prints():
    b = rect(0, 0, 1920, 1080, "#3a3029", 'filter="url(#rough)"') + glow(980, 560, 900, 560, .6) + g(rect(0, 0, 1920, 250, "#2a313e"), 'filter="url(#stone)"') + line("M0 252 H1920", "#07090d", 12) + path("M930 0 V250", "none", 'stroke="#8fb4c6" stroke-width="7" filter="url(#torn)"') + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".28"')
    boot = lambda x, y, f: at(x, y, .95, path("M-40 -110 Q0 -150 40 -110 L34 10 H-34z M-30 34 H30 L32 96 Q0 122 -32 96z", "#0b0907") + "".join(rect(-28, -96 + k * 26, 56, 9, "#3a3029") for k in range(4)), 0, f)
    b += "".join(boot(480 + (i % 2) * 120, 980 - i * 170, i % 2) for i in range(4))
    steps = [(980, 340, 4), (1080, 460, 0), (990, 600, -6), (1100, 730, -14), (980, 880, -30)]
    b += "".join(mv(f"appear:{.1 + i * .13:.2f},.06", bare_foot(x, y, .8, 180 + r, i % 2)) for i, (x, y, r) in enumerate(steps))
    b += mv("sway:7,7,960,1400", ell(960, 620, 620, 420, "url(#warm)", 'opacity=".4"'))
    return b + rings((1400, 860, 150, 3, 0), (620, 330, 110, 3.6, 1.4))


@still("dust")
def scratched():
    b = rect(0, 0, 1920, 1080, "url(#bronze)", 'filter="url(#rough)"') + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".45"') + gauge(560, 500, 380, 20, "sway:14,2.6,{x},{y}")
    b += rect(1060, 330, 700, 330, "#6b5230", 'rx="14" stroke="#1d170e" stroke-width="9" filter="url(#rough)"') + "".join(circ(x, y, 13, "#e8d9b8", 'stroke="#1d170e" stroke-width="4"') for x in (1094, 1726) for y in (364, 626))
    words = "".join(g(text(x + dx, y + dx, s, 92, c, 'letter-spacing="9" font-style="italic"'), 'filter="url(#torn)"') for dx, c in ((4, "#1d170e"), (0, "#f0e2c2")) for x, y, s in ((1130, 466, "DO NOT"), (1130, 580, "COUNT ALOUD")) for s in (s,))
    b += g(words, 'transform="translate(1060 0) scale(.82 1) translate(-1060 0)"')
    return b + mv("jitter:5; flicker:.2", glow(1400, 470, 560, 340, .5)) + mv("sway:9,3,1400,-200", ell(1380, 500, 300, 420, "#000", 'opacity=".25" filter="url(#b30)"')) + drips((1760, 660, 380, 5, 1))


@still("dust")
def empty_alcove():
    b = alcove_row() + mv("bob:2.5,5", citizen(200, 690, .98, .9)) + mv("bob:2.5,5.6", citizen(580, 690, .98, .9)) + mv("bob:2.5,6.1", citizen(1340, 690, .98, .9)) + mv("bob:2.5,5.3", citizen(1720, 690, .98, .9))
    b += rect(832, 690, 256, 40, "#2a3742") + ell(960, 700, 96, 14, "#9fd0e4", 'opacity=".55"') + "".join(line(f"M{x} 712 v{h}", "#9fd0e4", 6, 'opacity=".6"') for x, h in ((900, 60), (950, 96), (1010, 74))) + mv("sway:6,7,960,1200", glow(960, 640, 330, 380, .6))
    b += "".join(mv(f"appear:{.2 + i * .1:.2f},.05", at(x, y, 1, ell(0, 0, 26, 11, "#9fd0e4", 'opacity=".55"') + "".join(circ(20 + (k % 2) * 6, -9 + k * 5, 3.6, "#9fd0e4", 'opacity=".55"') for k in range(5)))) for i, (x, y) in enumerate(((960, 940), (1040, 960), (1110, 990), (1200, 1012), (1290, 1046))))
    return b + drips((900, 780, 120, 2.2, 0), (1010, 790, 110, 3, 1)) + mv("bob:4,3.4", me(420, 1330, 2.0, "#cfe6ee"))


@still("dust")
def counter():
    b = stone("#33291c", .3) + glow(960, 900, 900, 420, .7) + rect(520, 700, 880, 500, "url(#amber)", 'rx="60" opacity=".7"') + mv("bob:9,5", ell(960, 1000, 130, 150, "#d5d6cb", 'opacity=".5" filter="url(#b8)"')) + rect(470, 610, 980, 120, "url(#bronzev)", 'rx="14" stroke="#1d170e" stroke-width="7"')
    b += rect(400, 200, 1120, 330, "url(#bronze)", 'rx="26" stroke="#1d170e" stroke-width="12"') + rect(446, 246, 1028, 238, "#0b0906", 'rx="12"') + line("M960 530 V610", "#8a6a3b", 34)
    digit = lambda i, d, extra="": rect(470 + i * 200, 262, 180, 206, "#e0d6bb", 'rx="10"') + text(502 + i * 200, 428, d, 190, "#1d170e", 'font-weight="700"') + rect(470 + i * 200, 360, 180, 5, "#1d170e", 'opacity=".5"')
    b += "".join(digit(i, d) for i, d in enumerate("142")) + mv("vanish:.5,.01", digit(3, "0") + digit(4, "9")) + mv("appear:.5,.01", digit(3, "1") + digit(4, "0"))
    b += mv("still", rect(446, 246, 1028, 60, "#000", 'opacity=".45" filter="url(#b8)"') + rect(400, 200, 1120, 26, "#f0e2c2", 'rx="13" opacity=".25"'))
    return b + mv("appear:.5,.01; vanish:.56,.1", glow(1360, 360, 330, 220, .8)) + steam(330, 760, 100, 420, 6) + steam(1600, 760, 100, 420, 7)


@still("mist")
def watcher():
    b = rect(0, 0, 1920, 1080, "#0a0f15") + "".join(path(f"M-20 {300 + i * 170} Q960 {420 + i * 190} 1940 {300 + i * 170} V{400 + i * 170} Q960 {520 + i * 190} -20 {400 + i * 170}z", ["#26313d", "#2c3846", "#334151", "#3a495a"][i], 'filter="url(#stone)"') + path(f"M-20 {300 + i * 170} Q960 {420 + i * 190} 1940 {300 + i * 170}", "none", 'stroke="#7f93a6" stroke-width="5" opacity=".6"') for i in range(4)) + glow(960, 1060, 1100, 420, .5, "brine")
    fig = citizen(0, 0, 1.0, 1) + pale_fingers(-30, 20, .5, 20) + pale_fingers(30, 20, .5, -20)
    b += mv("pulse:.35,5", glow(1240, 330, 200, 240, .55, "brine")) + mv("bob:1.5,6", g(fig, 'transform="translate(1240 398) scale(.62)"')) + mv("still", path("M1100 412 Q1240 404 1400 388 V470 Q1240 490 1100 494z", "#26313d", 'filter="url(#stone)"'))
    return b + mv("bob:3,3.4", me(620, 1330, 2.5, "#cfe6ee", 1))


@still("mist")
def grate_fingers():
    b = rect(0, 0, 1920, 1080, "#323f4d", 'filter="url(#stone)"') + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".35"') + path("M560 420 H1360 L1500 860 H420z", "#020304", 'stroke="#8a6a3b" stroke-width="14"') + glow(960, 700, 420, 220, .35, "brine")
    b += mv("slide:0,-90,.1,.5; jitter:2", path("M540 330 H1380 L1440 470 H480z", "url(#bronzev)", 'stroke="#1d170e" stroke-width="9"') + "".join(path(f"M{590 + i * 130} 352 h70 l8 90 h-86z", "#05070a") for i in range(6)) + pale_fingers(700, 440, .95, 0) + pale_fingers(1220, 440, .95, 0, flip=True))
    b += mv("jitter:7", path("M-40 1080 L60 640 Q200 560 330 640 L420 1080z", "url(#ceram)", 'stroke="#0a0b0d" stroke-width="9"') + path("M1960 1080 L1860 640 Q1720 560 1590 640 L1500 1080z", "url(#ceram)", 'stroke="#0a0b0d" stroke-width="9"'))
    return b + rings((960, 960, 260, 3, 0)) + steam(480, 900, 90, 320, 4) + steam(1460, 900, 90, 320, 5)


@still("dust")
def the_guide():
    b = rect(0, 0, 1920, 1080, "#080c11") + rect(0, 150, 1920, 930, "#1c262f", 'filter="url(#stone)"') + rect(0, 0, 1920, 170, "#2a3742") + "".join(path(f"M{200 + i * 260} 170 l60 0 l-30 900 l-160 0z", "url(#cold)", 'opacity=".12"') for i in range(6)) + "".join(rect(180 + i * 250, 60, 150, 60, "#0a0d12") for i in range(7)) + glow(960, 460, 700, 600, .5, "brine")
    b += mv("bob:3,5", citizen(960, 1000, 2.7))
    f = line("M1240 1080 L1130 880 L1010 760 L972 640 L962 500", "#1a2024", 46) + line("M1240 1080 L1130 880 L1010 760 L972 640 L962 500", "#a9b0a6", 36) + line("M990 700 h24 M960 600 h22", "#5f6a68", 5) + path("M1180 1330 L1090 860 L1190 800 L1330 1330z", "#8f978f", 'stroke="#1a2024" stroke-width="6"') + line("M1120 850 L1100 760 L1130 700 M1160 830 L1160 740 L1190 690", "#a9b0a6", 34)
    b += mv("slide:0,-120,.15,.45; bob:2,5", g(f, 'transform="translate(0 -10)"'))
    return b + drips((420, 170, 860, 3.4, 0), (1500, 170, 860, 4.3, 2)) + mv("flicker:.3", glow(960, 60, 900, 200, .3))


@still("rain")
def needle_rungs():
    b = rect(0, 0, 1920, 1080, "#23282f", 'filter="url(#stone)"') + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".4"') + glow(960, 40, 800, 420, .8) + rect(560, -20, 50, 1120, "url(#bronzev)") + rect(1310, -20, 50, 1120, "url(#bronzev)")
    for i, y in enumerate((130, 370, 610, 850)):
        b += rect(590, y, 740, 46, "url(#steel)" if False else "#59627a", 'rx="20" stroke="#0a0d12" stroke-width="6"') + line(f"M610 {y + 10} H1310", "#a9bcd6", 5, 'opacity=".6"') + "".join(at(690 + (k * 173 + i * 90) % 560, y + 8 + (k * 7) % 16, 1.3, line("M-44 0 Q0 -9 44 3", "#0d1f12", 11) + line("M-44 0 Q0 -9 44 3", "#5fa05a", 6) + line("M-20 -4 Q10 -9 36 0", "#a7d68f", 2), (k * 47 + i * 30) % 60 - 30) for k in range(4))
    b += mv("bob:7,1.2", line("M700 1100 L770 940 L800 860", "#151b25", 90) + "".join(line(f"M{770 + k * 34} {884 - k * 3} q6 -46 4 -52", "#a88a72", 28) for k in range(4)))
    return b + drips((760, 180, 820, 1.8, 0), (1180, 420, 640, 2.3, .8), (1000, 660, 400, 1.6, .4))


@still("dust")
def needle_sill():
    b = rect(0, 0, 1920, 1080, "#1d1a1c") + rect(360, 60, 1200, 700, "#0b1220", 'stroke="#3a332b" stroke-width="34"') + mv("flicker:.5", glow(1280, 320, 330, 240, .5, "red")) + rect(944, 60, 32, 700, "#3a332b") + mv("pass:1500,0,7,1", glow(300, 640, 130, 60, .8))
    b += "".join(line(f"M{430 + (i * 97) % 1080} {110 + (i * 53) % 420} v{24 + (i * 11) % 50}", "#cfe0ec", 5, 'opacity=".45"') for i in range(22)) + mv("still", rect(280, 760, 1360, 90, "#6b5f50", 'filter="url(#wood)" stroke="#14100a" stroke-width="6"') + rect(280, 850, 1360, 40, "#2a241f") + rect(0, 890, 1920, 190, "#2a2622"))
    b += mv("flicker:.12", glow(960, 800, 420, 130, .7)) + mv("still", at(980, 800, 2.6, line("M-62 2 Q0 -9 62 3", "#0d1f12", 5) + line("M-62 0 Q0 -11 62 1", "#5fa05a", 2.6) + line("M-62 0 Q0 -3 58 12", "#4a8a4a", 2.4) + rect(-68, -3, 10, 7, "#6b4a2a", 'rx="2"'), -8))
    return b + mv("appear:.6,.25", g(at(560, 420, 1.5, "".join(ell(-60 + i * 30, -90 - (2 - abs(i - 2)) * 22, 9, 46, "#cfe0ec") for i in range(5)) + ell(0, 0, 50, 58, "#cfe0ec")), 'opacity=".22" filter="url(#b4)"')) + mv("bob:4,4", me(1500, 1330, 2.4, "#ff9a7a", -1))
