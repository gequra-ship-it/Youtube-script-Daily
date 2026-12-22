# Chapter 1: Cell 4B and the Frozen Ridge -----------------------------------------
@still((1, 1), "in", "dust")
def cracked_glass():
    b = rect(0, 0, 1920, 1080, "#39444c", 'filter="url(#rough)"') + rect(160, 90, 1600, 760, "#6f8288") + glow(960, 160, 1000, 380, .8, "white") + rect(160, 90, 1600, 760, "none", 'stroke="#1b2229" stroke-width="30"') + guard(1500, 900, 1.5, "#fff", -1) + guard(1280, 880, 1.4, "#fff", -1) + mv("bob:3,2,0", person(1010, 930, 1.55, "#fff", 1, fill="#33505a", hat=False))
    rays = [(math.cos(a), math.sin(a)) for a in [k * .52 for k in range(12)]]
    b += mv("appear:.12,.05", line("".join(f"M640 420 L{640 + 480 * c:.0f} {420 + 340 * s:.0f}" for c, s in rays), "#eef6fb", 6) + "".join(line("M" + " L".join(f"{640 + q * c:.0f} {420 + q * .7 * s:.0f}" for c, s in rays) + "z", "#eef6fb", 4) for q in (90, 190, 310)) + path("M600 380 Q650 360 690 410 Q700 470 640 480 Q590 460 600 380z", "#1a0c10") + line("M640 470 V640 M610 460 V560 M668 460 V600", "#1a0c10", 13))
    return b + mv("bob:4,3,0", me(420, 1160, 2.1, "#fff", 1) + rect(470, 720, 80, 110, "#e9eef0", 'rx="8"') + rect(484, 736, 52, 44, "#8fa0a8") + path("M466 712 h90 l-8 30 h-60z", "#1a0c10", 'opacity=".85"'))


@still((2, 2), "in", "mist")
def the_steel_mirror():
    b = stone("#4a4f56", .35) + rect(460, 60, 1000, 900, "url(#steel)", 'rx="20" stroke="#0a0d12" stroke-width="16"') + "".join(circ(x, y, 17, "#1a202a") for x in (500, 1420) for y in (100, 920)) + blur(rect(560, 100, 200, 820, "#fff", 'opacity=".10" transform="skewX(-10)"'), 16)
    b += bust(960, 960, 1.75, "#ffcf7a", 1, coat="#c3cdd4", face="#6b5a50") + "".join(mv("appear:.3,.3; pulse:.25,3", path(f"M{x - 34} 372 Q{x} 344 {x + 34} 372 Q{x} 396 {x - 34} 372z", "#e9f0f4") + ell(x, 371, 17, 20, AMBER) + ell(x, 371, 5, 19, "#0a0806") + glow(x, 371, 90, 60, .9) + line(f"M{x - 30} 372 l14 -8 M{x + 30} 372 l-14 8", "#c9d3e2", 3)) for x in (912, 1010))
    return b + steam(700, 40, 200, -20, 5, .3) + mv("bob:9,3.2,0", blur(ell(960, 520, 230, 90, "#eef6fb", 'opacity=".35"'), 16)) + mv("flicker:.3", glow(960, 0, 1000, 330, .8))


@still((3, 3), "down", "mist")
def palms_on_the_door():
    b = cell(.15) + celldoor(960, 1010, 1.55) + mv("bob:3,3,0", hand(700, 520, 1.2, 10, sleeve="#c3cdd4") + hand(1220, 520, 1.2, -10, sleeve="#c3cdd4", flip=True)) + mv("appear:.2,.4", "".join(path(f"M{x} {y} l16 -54 l18 54z", PLATE, 'stroke="#39424e" stroke-width="4"') for x, y in ((650, 930), (690, 950), (730, 930), (1160, 930), (1200, 950), (1240, 930))))
    return b + snowfall(16, 7, .5, 40) + steam(300, 300, 120, 260, 6, .25)


@still((4, 4), "left", "")
def waist_deep_snow():
    b = snowland(620, 18, 5) + mv("bob:5,1.6,0; slide:-90,0,0,1", person(620, 930, 1.35, ICE, -1, fill="#2b2420") + child(800, 950, .78, ICE, -1) + "".join(person(x, 940 - i * 14, 1.2 - i * .06, ICE, -1, fill="#1d2329") for i, x in enumerate((1060, 1230, 1390))) + line("M1390 800 L1560 880", "#1a1310", 8))
    b += mv("slide:-90,0,0,1", at(1640, 900, 1, path("M-120 20 Q-150 20 -160 -10 M-120 20 H120", "none", 'stroke="#6b5230" stroke-width="13"') + rect(-100, -60, 200, 70, "#5a4a34", 'rx="16"') + line("M-60 -60 V10 M30 -60 V10", "#1a1310", 6)))
    b += mv("still", path("M0 860 Q480 800 960 870 T1920 850 V1080 H0z", "#a3b3c2", 'filter="url(#rough)"') + dim(.12)) + glow(170, 560, 240, 110, .6)
    return b + snowfall(44, 2, 1.3, -700)


@still((5, 5), "right", "")
def green_flare():
    b = snowland(690, 20, 8) + mv("vanish:.75,.2", rect(0, 0, 1920, 1080, "#2f8f5f", 'opacity=".22"') + glow(1420, 170, 620, 420, 1, "brine")) + mv("slide:-60,120,0,.9; vanish:.75,.2", circ(1420, 150, 15, "#eafff2") + glow(1420, 150, 190, 170, 1, "white") + line("M1420 150 Q1500 400 1700 700", "#9fd0b0", 6, 'opacity=".5"'))
    b += "".join(path(f"M{x} 900 q60 -46 150 -30 q60 6 90 30z", "#1d2329", 'stroke="#9fd0b0" stroke-width="4"') for x in (380, 620, 840)) + person(1180, 930, 1.2, "#9fd0b0", -1, fill="#2b2420") + child(1080, 930, .76, "#9fd0b0", 1) + path("M1450 860 L1920 800 V1080 H1520z", "#141d27", 'filter="url(#rough)"')
    b += mv("slide:300,190,.3,.7", at(1420, 860, 1, line("M-90 20 H90", "#6b5230", 13) + rect(-80, -50, 160, 60, "#5a4a34", 'rx="14"'), 24))
    return b + snowfall(40, 3, 1.4, -800)


@still((6, 6), "in", "dust")
def four_silver_slugs():
    b = rect(0, 0, 1920, 1080, "#33261c", 'filter="url(#wood)"') + "".join(line(f"M{x} 0 V800", "#1a130d", 9) for x in range(80, 1920, 170)) + dim(.35) + rect(0, 780, 1920, 300, "#4a3826", 'filter="url(#wood)"') + line("M960 40 V210", "#1a130d", 9) + mv("sway:3,5,960,40", rect(910, 210, 100, 140, "#ffdc9a", 'rx="16" stroke="#1a130d" stroke-width="10"') + glow(960, 280, 700, 460, 1))
    b += line("M1180 800 V470", "#59627a", 22) + mv("sway:3,3,1180,470", line("M960 470 H1400", "#8b929c", 15) + "".join(line(f"M{x} 470 L{x - 80} 640 M{x} 470 L{x + 80} 640", "#8b929c", 4) + path(f"M{x - 96} 640 H{x + 96} Q{x + 60} 690 {x} 690 Q{x - 60} 690 {x - 96} 640z", "url(#steel)", 'stroke="#05070a" stroke-width="5"') for x in (960, 1400)) + "".join(ell(925 + i * 24, 632, 20, 12, "#e4eaf0", 'stroke="#59627a" stroke-width="3"') for i in range(4)))
    b += mv("bob:3,4,0", bust(520, 960, 1.35, "#ffcf7a", 1, coat="#4a3f30", hat=True, face="#4d3a2e") + path("M450 610 Q520 720 592 610 Q584 690 520 706 Q456 690 450 610z", "#a9a69c")) + mv("bob:4,2.4,0", hand(860, 760, .8, 40, "#8f6f58", "#4a3f30"))
    return b + person(1700, 1120, 1.8, "#ffcf7a", -1, fill="#2b2420") + child(1540, 1120, 1.1, "#ffcf7a", -1)


@still((7, 7), "in", "")
def the_oak_bar():
    b = snowland(560, 12, 9) + g(rect(560, 330, 820, 540, "#4a4642") + "".join(line(f"M560 {330 + k * 90} H1380", "#2a2725", 6) for k in range(1, 6)) + "".join(line(f"M{600 + (k * 137) % 760} {330 + (k % 6) * 90} v90", "#2a2725", 6) for k in range(18)), 'filter="url(#stone)"') + path("M520 340 L970 190 L1420 340z", "#8496a8", 'stroke="#141a20" stroke-width="6"') + rect(850, 500, 260, 370, "#4a3626", 'filter="url(#wood)" stroke="#120d0a" stroke-width="9"')
    b += mv("slide:0,250,.35,.5", rect(800, 440, 360, 46, "#6b5230", 'filter="url(#wood)" stroke="#1a130d" stroke-width="6"')) + mv("still", rect(810, 670, 30, 90, "#59627a") + rect(1120, 670, 30, 90, "#59627a")) + mv("bob:3,3,0; slide:260,40,.6,1", person(1290, 950, 1.35, "#ffcf7a", 1, fill="#4a3f30") + rect(1330, 760, 40, 56, "#ffdc9a", 'rx="8"') + glow(1350, 790, 260, 200, 1))
    return b + snowfall(38, 4, 1.1)


@still((8, 8), "in", "dust")
def one_two_three_hold():
    b = smokehouse(.55) + mv("pulse:.3,4", glow(960, 560, 620, 460, .45, "cold")) + mv("bob:4,4,0", bust(760, 1010, 1.7, ICE, 1, coat="#3a2f2a", face="#5b4b44") + path("M610 420 Q600 200 760 190 Q920 200 912 420 Q940 640 900 760 Q880 520 850 400 Q760 330 672 400 Q640 520 620 760 Q580 640 610 420z", "#1d1614")) + mv("bob:4,4,0", bust(1240, 1060, 1.15, ICE, -1, coat="#4a3a30", face="#6b5a50"))
    return b + path("M900 860 Q1000 800 1120 850 L1100 960 Q1000 1000 890 950z", "#7a3f3a", 'filter="url(#wood)" stroke="#2a1210" stroke-width="5"') + mv("pulse:.7,4", glow(1010, 900, 220, 120, .7, "white")) + mv("bob:20,4,0", blur(ell(1010, 640, 120, 40, "#eef6fb", 'opacity=".4"'), 16))


@still((9, 9), "left", "")
def light_under_the_door():
    b = smokehouse(.5) + "".join(person(x, 960, 1.55, ICE, 1, fill="#1d2329", hat=False) for x in (420, 640, 860)) + person(1080, 970, 1.5, ICE, 1, fill="#2b2420", hat=False)
    b += mv("appear:.15,.1; flicker:.2", path("M1400 850 H1740 L1500 1080 H500z", "#f4f8fb", 'opacity=".5" filter="url(#b16)"') + rect(1400, 846, 340, 16, "#fff") + "".join(rect(1465 + i * 68, 250, 5, 600, "#fff", 'opacity=".8"') for i in range(4)) + glow(1570, 860, 420, 130, 1, "white"))
    return b + "".join(mv(f"blink:{1.1 + i * .3:.1f}", ell(1450 + i * 90, 862, 36, 13, "#05070a")) for i in range(3)) + child(1170, 990, .95, ICE, 1)


@still((10, 10), "down", "dust")
def into_the_ash_pit():
    b = rect(0, 0, 1920, 1080, "#0b0a0a") + path("M0 0 H1920 V1080 H0z M430 130 V840 H1490 V130z", "#2a2422", 'fill-rule="evenodd" filter="url(#stone)"') + mv("flicker:.2", glow(960, 330, 700, 420, .7, "cold")) + mv("bob:4,3,0", bust(960, 700, 1.25, ICE, 1, coat="#3a2f2a", face="#5b4b44") + path("M850 270 Q844 110 960 102 Q1076 110 1070 270 Q1090 420 1064 520 Q1050 340 1020 258 Q960 220 900 258 Q870 340 856 520 Q830 420 850 270z", "#1d1614"))
    b += mv("still", hand(1130, 640, 1.0, 196, "#a88a72", "#3a2f2a")) + mv("slide:0,60,.1,.5", token(960, 800, .62)) + mv("bob:4,3,0", hand(900, 860, 1.15, 12, "#a88a72", "#4a3a30"))
    return b + mv("slide:-1060,0,.7,.95", rect(1490, 120, 1070, 730, "#15110f", 'opacity=".96"') + "".join(rect(1530 + i * 130, 160, 60, 650, "#4a4e55", 'stroke="#05070a" stroke-width="6"') for i in range(8)))


# Chapter 2: What Shed Its Skin in the Snow ---------------------------------------
def grate(o=1):
    """The iron grate over our head."""
    return mv("still", "".join(rect(x, -20, 74, 1120, "#121110", 'stroke="#59504a" stroke-width="4"') for x in range(-10, 1920, 214)) + rect(0, 0, 1920, 60, "#121110") + rect(0, 1010, 1920, 80, "#121110") + rect(0, 500, 1920, 46, "#121110", 'stroke="#59504a" stroke-width="3"'))


@still((11, 11), "right", "dust")
def boots_and_calipers():
    b = rect(0, 0, 1920, 1080, "#2a2422", 'filter="url(#wood)"') + mv("flicker:.15", glow(1500, 200, 900, 520, .9, "white"))
    b += "".join(mv(f"bob:6,{1 + i * .2:.1f},0", at(x, 940, 1.5, path("M-60 0 H110 Q120 -50 60 -66 L56 -420 H-60z", "#14171b", 'stroke="#8fa3b8" stroke-width="5"') + path("M-60 -420 H56 L70 -760 H-76z", "#59606a", 'stroke="#8fa3b8" stroke-width="4"') + ell(20, -20, 110, 24, "#eef4f8", 'opacity=".8"'))) for i, x in enumerate((330, 760, 1480)))
    b += mv("bob:5,2,0", at(1160, 360, 1, rect(-190, -190, 380, 380, "#59606a", 'rx="30" stroke="#8fa3b8" stroke-width="6"') + circ(0, 0, 140, "#2b3138", 'stroke="#c9d3e2" stroke-width="7"') + path("M-70 80 V-40 Q-70 -96 0 -96 Q70 -96 70 -40 V80", "none", 'stroke="#c9d3e2" stroke-width="22"') + pine(0, 90, 160, "#e4eaf0", False)))
    return b + mv("jitter:7", rect(500, 640, 200, 130, "#8a6a3b", 'rx="14" stroke="#1d170e" stroke-width="7"') + "".join(line(f"M{520 + i * 24} 660 v90", "#1d170e", 8) for i in range(7))) + mv("ripple:1,0", circ(600, 720, 300, "none", 'stroke="#ffcf7a" stroke-width="6" opacity=".7"')) + grate()


@still((12, 12), "in", "dust")
def the_crooked_finger():
    b = rect(0, 0, 1920, 1080, "#2a2422", 'filter="url(#wood)"') + mv("flicker:.2", glow(500, 160, 900, 620, 1)) + bust(1320, 1000, 1.6, "#ffcf7a", -1, coat="#59606a", face="#2a2322") + at(1320, 1000, 1.6, path("M-100 -388 Q-96 -470 0 -484 Q96 -470 100 -388 Q0 -420 -100 -388z", "#39424e", 'stroke="#c9d3e2" stroke-width="4"'))
    b += mv("jitter:6", bust(760, 1020, 1.45, "#ffcf7a", 1, coat="#8a7a5c", face="#4d3a2e") + rect(640, 500, 240, 70, "#2f8f5f", 'rx="26" stroke="#0a1c12" stroke-width="7"') + glow(760, 535, 260, 130, 1, "brine") + path("M690 640 Q760 730 832 640 Q820 710 760 724 Q700 710 690 640z", "#a9a69c"))
    return b + mv("slide:0,130,.3,.55", at(560, 620, 1.3, path("M-60 -240 H50 L40 -10 Q0 26 -50 -4z", "#8a7a5c", 'stroke="#1d170e" stroke-width="6"') + path("M-42 -10 Q-46 60 -20 74 L-14 190 Q0 210 14 190 L16 74 Q44 60 36 -10z", "#8f6f58", 'stroke="#2a1f18" stroke-width="6"'))) + grate()


@still((13, 13), "in", "")
def the_shift():
    b = smokehouse(.3) + path("M1240 120 L1920 40 V1080 H1180 L1290 760 L1200 520 L1310 330z", "#1b2735", 'filter="url(#torn)"') + "".join(pine(x, 820, 330) for x in (1500, 1700, 1860)) + "".join(mv(f"flicker:.9; blink:{.3 + i * .13:.2f}", glow(1560 + i * 110, 640 + (i % 2) * 60, 130, 90, 1)) for i in range(4))
    b += "".join(mv(f"grow:.72; slide:{70 + i * 20},0,.3,1; jitter:4", shifted(x, y, s, "#fff", 1)) for i, (x, y, s) in enumerate(((300, 980, 1.2), (620, 1010, 1.35), (960, 1030, 1.5), (1300, 1000, 1.4)))) + "".join(steam(x, 480, 90, 480, 2.6 + i * .3, .55) for i, x in enumerate((300, 620, 960, 1300)))
    return b + "".join(mv(f"slide:{dx},{dy},.1,.6; vanish:.5,.2", rect(1240, 500 + i * 40, 120, 18, "#4a3626", f'transform="rotate({i * 31} 1300 {509 + i * 40})"')) for i, (dx, dy) in enumerate(((400, -200), (520, 60), (330, 240), (460, -60), (260, 330))))


@still((14, 14), "up", "")
def open_to_the_snow():
    b = smokehouse(.45) + path("M420 -20 H1500 L1380 210 L1210 160 L1040 300 L860 190 L700 280 L560 170z", "#26374a", 'filter="url(#torn)"') + glow(960, 60, 620, 260, .5, "cold") + "".join(blur(path(f"M{x} -10 L{x - 100} 900 H{x + 160}z", "#cfe0ec", 'opacity=".10"'), 16) for x in (760, 1100))
    b += path("M560 900 H1360 L1460 1080 H460z", "#0a0908") + "".join(rect(600 + i * 110, 892, 40, 120, "#3a3e45") for i in range(7)) + mv("bob:3,4,0", at(960, 1080, 1.0, path("M-150 0 Q-150 -150 -20 -170 Q130 -160 150 0z", "#2a2320", f'stroke="{ICE}" stroke-width="4"') + ell(-40, -190, 52, 56, "#2a2320", f'stroke="{ICE}" stroke-width="4"')) + token(1040, 1000, .3)) + mv("pulse:.6,4", glow(1040, 1000, 120, 100, .8))
    return b + snowfall(40, 6, .8, -120)


@still((15, 15), "left", "")
def white_parkas():
    b = snowland(560, 14, 12, "url(#night)") + glow(1500, 480, 700, 260, .8) + "".join(path(f"M{300 + i * 170} 1080 Q{420 + i * 130} 800 {760 + i * 60} 640 L{800 + i * 60} 650 Q{480 + i * 130} 830 {390 + i * 170} 1080z", "#39485a", 'opacity=".8"') for i in range(4)) + "".join(rect(120 + i * 130, 700 + (i * 53) % 130, 190, 24, "#4a3626", f'transform="rotate({i * 37 % 80 - 30} {200 + i * 130} 712)"') for i in range(7)) + "".join(steam(500 + i * 160, 800, 60, 240, 5, .25) for i in range(3))
    b += mv("bob:5,1.5,0; slide:110,30,0,1", person(1080, 960, 1.45, "#fff", 1, fill="#aab6c0", hat=False) + person(1380, 970, 1.45, "#fff", 1, fill="#aab6c0", hat=False) + path("M1090 700 Q1230 640 1370 710 L1360 790 Q1230 760 1100 790z", "#dfe9ef", 'stroke="#8fa3b8" stroke-width="5"') + ell(1120, 700, 34, 32, "#6b5a50") + line("M1160 700 l40 60 l40 -64 l40 70 l40 -50", "#8fa3b8", 4))
    return b + snowfall(26, 8, .7) + mv("still", rect(1660, 640, 240, 200, "#c3cdd4", 'rx="10" stroke="#39424e" stroke-width="6"') + glow(1660, 780, 160, 100, .9))


@still((16, 16), "in", "dust")
def the_crate():
    b = rect(0, 0, 1920, 1080, "#59656a", 'filter="url(#rough)"') + "".join(line(f"M{x} 0 V800", "#39444a", 13) for x in range(120, 1920, 260)) + dim(.35) + rect(0, 800, 1920, 280, "#2b3338", 'filter="url(#rough)"') + hang(960, 130, .8, 700, .45)
    b += rect(960, 520, 700, 380, "url(#steel)", 'rx="16" stroke="#05070a" stroke-width="10"') + "".join(line(f"M{980 + i * 80} 540 V880", "#59627a", 5, 'opacity=".5"') for i in range(9)) + text(1060, 740, "SITE-68", 120, "#c9d3e2", 'font-weight="700" letter-spacing="8"') + mv("slide:360,0,.1,.7", blur(ell(1280, 700, 330, 120, "#0a0d12", 'opacity=".85"'), 16)) + rect(1560, 600, 60, 90, RED)
    b += mv("slide:300,0,.1,.7", hand(1150, 640, 1.0, -30, "#dfe5e8", "#aab6c0")) + mv("bob:3,3,0", child(520, 1080, 1.35, "#ffcf7a", 1) + path("M380 700 Q520 640 660 700 L690 1000 H350z", "#cfd9e0", 'opacity=".9" stroke="#8fa3b8" stroke-width="5"')) + rect(630, 760, 70, 80, "#f4efe2", 'rx="8"') + steam(665, 756, 34, 160, 4, .4)
    return b


@still((17, 17), "in", "dust")
def every_morning_at_seven():
    b = lab(.2) + circ(1500, 220, 90, "#e9eef0", 'stroke="#2a3338" stroke-width="12"') + line("M1500 220 L1470 280 M1500 220 V150", "#14181c", 9) + mv("bob:3,3,0", person(620, 1080, 1.9, "#fff", 1, fill="#8fa0a8", hat=False)) + mv("bob:3,4,0", child(1080, 1080, 1.55, "#fff", -1))
    b += mv("still", line("M1030 830 L820 760", "#a88a72", 46) + line("M700 700 L800 740", "#8fa0a8", 40)) + mv("slide:24,8,.1,.4", at(830, 700, 1, rect(-90, -16, 130, 32, "#dfeaea", 'rx="6" stroke="#39424e" stroke-width="5"') + rect(-60, -10, 90, 20, "#7fb8ff") + line("M40 0 H100", "#c9d3e2", 6) + rect(-120, -26, 20, 52, "#39424e"), 40))
    return b + mv("appear:.45,.4", rect(1500, 420, 260, 330, "url(#steel)", 'stroke="#05070a" stroke-width="7"') + bust(1630, 740, .72, "#fff", -1, coat="#4a5a62", face="#8f7868"))


def hollis(x, y, s, rim="#ffdc9a", side=1):
    """Director Martin Hollis: neat suit, silver hair, kind face."""
    return bust(x, y, s, rim, side, None, "#4a4038", face="#6b574a") + at(x, y, s, path("M-80 -356 Q-84 -470 0 -476 Q84 -470 80 -356 Q66 -410 0 -414 Q-66 -410 -80 -356z", "#c9ccd0") + path("M-18 -196 L0 -170 L18 -196 L10 -60 L0 -40 L-10 -60z", "#7a2f2a"))


@still((18, 18), "in", "dust")
def a_white_badge():
    b = rect(0, 0, 1920, 1080, "#4a3f34", 'filter="url(#wood)"') + rect(120, 80, 1680, 560, "#8fa3b2", 'stroke="#2a2018" stroke-width="22"') + glow(1300, 260, 900, 420, .7) + "".join(pine(200 + i * 130, 640, 190 + (i * 71) % 130, "#2b3a40") for i in range(13)) + "".join(rect(x, 80, 16, 560, "#2a2018") for x in (680, 1240)) + dim(.15)
    b += mv("bob:3,5,0", hollis(960, 800, 1.35)) + rect(0, 780, 1920, 300, "#5b4330", 'filter="url(#wood)"') + rect(560, 830, 800, 210, "#26332c", 'rx="8"') + mv("slide:0,70,.15,.5", at(960, 880, 1, rect(-130, -70, 260, 160, "#f4f6f7", 'rx="14" stroke="#8fa3b8" stroke-width="5"') + rect(-108, -46, 80, 104, "#8fa0a8") + ell(-68, -8, 18, 22, "#39424e") + rect(-6, -40, 110, 20, "#2f6fa5") + rect(-6, -2, 90, 12, "#59627a") + rect(-6, 24, 70, 12, "#59627a")))
    return b + mv("slide:0,70,.15,.5", hand(1130, 800, .85, 210, "#b59a84", "#4a4038")) + mv("bob:3,4,0", me(300, 1180, 1.9, "#ffdc9a", 1))


@still((19, 19), "right", "mist")
def the_heavy_hatch():
    b = corridor("#4b5a60", 5, "#dfeaea", .2, "#0a0d12") + rect(700, 250, 520, 560, "url(#steel)", 'stroke="#05070a" stroke-width="14"') + circ(960, 470, 100, "none", 'stroke="#93a0b2" stroke-width="22"') + line("M960 370 V570 M860 470 H1060", "#93a0b2", 16) + text(800, 330, "WING C", 86, "#c9d3e2", 'font-weight="700"') + rect(840, 650, 240, 60, "#05070a", 'stroke="#93a0b2" stroke-width="8"') + mv("pulse:.4,3", glow(960, 680, 200, 90, .8, "cold"))
    b += guard(560, 960, 1.45, "#dfeaea", 1) + guard(1380, 960, 1.45, "#dfeaea", -1) + mv("slide:0,-60,0,.7", rect(780, 880, 360, 24, "#c9d3da") + rect(780, 990, 360, 18, "#8b9ab0") + line("M790 880 V1050 M1130 880 V1050", "#8b9ab0", 12) + "".join(rect(810 + i * 62, 820, 34, 60, "#7fb8ff", 'opacity=".8" rx="6" stroke="#dfeaea" stroke-width="3"') for i in range(5)))
    return b + mv("bob:4,1.8,0; slide:0,-40,0,.7", me(960, 1220, 1.6, "#dfeaea", 1))


@still((20, 20), "down", "dust")
def the_spill():
    b = lab(.35) + ell(960, 960, 420, 80, "#9fd0cc", 'opacity=".5"') + ell(960, 960, 120, 34, "#0a0d12", 'stroke="#93a0b2" stroke-width="10"') + "".join(line(f"M{880 + i * 32} {940 + (i % 2) * 4} v36", "#93a0b2", 9) for i in range(6)) + at(1270, 900, 1, path("M-50 -30 L60 10 L46 60 L-66 16z", "#dfeaea", 'opacity=".6" stroke="#fff" stroke-width="4"'))
    b += mv("bob:3,3,0", at(660, 1070, 1.75, path("M-130 0 C-120 -130 -80 -200 0 -206 L70 -170 L110 -70 L170 0z", "#dfe5e8", 'stroke="#fff" stroke-width="4"') + ell(-6, -242, 38, 44, "#2c211b") + path("M-48 -250 Q-44 -296 -4 -294 Q38 -290 36 -240 Q0 -264 -48 -250z", "#0c0d11"))) + mv("bob:7,1.2,1", hand(900, 860, .85, 62, "#7fb0c8", "#dfe5e8"))
    return b + mv("jitter:9", rect(1500, 420, 260, 140, "#8b9ab0", 'rx="30" stroke="#2a3338" stroke-width="6"') + circ(1540, 490, 13, "#ff6a55")) + mv("pulse:.7,1.6", glow(700, 760, 130, 100, .6, "cold"))


@still((21, 21), "in", "dust")
def fourteen_cycles():
    b = rect(0, 0, 1920, 1080, "#59686e", 'filter="url(#rough)"') + "".join(line(f"M{x} 0 V1080", "#3f4c52", 6) for x in range(60, 1920, 300)) + "".join(line(f"M0 {y} H1920", "#3f4c52", 6) for y in range(60, 1080, 300)) + dim(.3) + circ(960, 560, 330, "url(#steel)", 'stroke="#05070a" stroke-width="12"') + circ(960, 560, 280, "#05080a")
    b += mv("pulse:.6,.9", glow(960, 560, 330, 300, 1, "cold")) + mv("still", "".join(rect(960 - 270 + i * 90, 560 - (270 ** 2 - (i * 90 - 270 + 15) ** 2) ** .5, 34, 2 * (270 ** 2 - (i * 90 - 270 + 15) ** 2) ** .5, "#93a0b2", 'stroke="#05070a" stroke-width="5"') for i in range(1, 6))) + "".join(mv(f"ripple:1.4,{o:.2f}", circ(960, 560, 900, "none", f'stroke="{ICE}" stroke-width="7" opacity=".7"')) for o in (0, .35, .7, 1.05))
    return b + mv("jitter:3; bob:3,.7,0", hand(1200, 640, 1.35, -40, "#7fb0c8", "#dfe5e8"))


# Chapter 3: The Ledger Beneath Wing C ---------------------------------------------
@still((22, 22), "down", "dust")
def down_the_pipe():
    b = rect(0, 0, 1920, 1080, "#12171b") + path("M620 0 Q560 600 700 1080 H1220 Q1360 600 1300 0z", "#2f3a40", 'filter="url(#stone)"') + pipe(760, -20, 800, 1100, 60, STEEL) + pipe(1180, -20, 1130, 1100, 44) + "".join(path(f"M{700 + k * 9} {120 + k * 230} q80 40 150 0 v70 q-70 40 -150 0z", "#8f8a78", 'opacity=".7" filter="url(#torn)"') for k in range(4))
    b += mv("slide:0,420,0,1; sway:2,3,960,-400", line("M960 -900 V330", "#0a0d10", 24) + line("M954 -900 V330", "#59627a", 5) + circ(960, 350, 30, "#0a0d10", 'stroke="#93a0b2" stroke-width="6"') + circ(960, 360, 13, "#fff") + glow(960, 370, 330, 260, 1, "white")) + steam(1130, 700, 100, 420, 4, .35)
    return b + mv("still", tablet_(1420, 640, 420, 300)) + mv("pulse:.4,2", glow(1630, 790, 240, 180, .7, "cold"))


@still((23, 23), "in", "mist")
def the_hidden_hall():
    b = corridor("#3d5160", 5, "#7fb8ff", .25, "#05080c")
    for i in range(4):
        k = .66 ** i
        for sx in (-1, 1):
            x0, x1 = 960 + sx * 860 * k, 960 + sx * 620 * k
            b += path(f"M{x0:.0f} {500 - 330 * k:.0f} L{x1:.0f} {500 - 250 * k:.0f} V{500 + 290 * k:.0f} L{x0:.0f} {500 + 430 * k:.0f}z", "#8fa3b0", f'stroke="#e4eef4" stroke-width="{7 * k:.1f}" filter="url(#stone)"') + mv(f"blink:{.5 + i * .02:.2f}", circ((x0 + x1) / 2, 500 - 330 * k, 20 * k, "#cfe6ff") + glow((x0 + x1) / 2, 500 - 330 * k, 150 * k, 110 * k, 1, "cold"))
    wire = "".join(line(f"M{x} 0 L{x + 1080} 1080 M{x} 0 L{x - 1080} 1080", "#c9d3e2", 3, 'opacity=".16"') for x in range(-900, 2900, 120))
    return b + mv("still", wire + path("M0 0 H1920 V1080 H0z M960 -160 a1060 700 0 1 0 1 0z", "#030405", 'fill-rule="evenodd" filter="url(#b8)"')) + mv("bob:26,7,1", blur(ell(960, 900, 800, 90, "#cfe0ec", 'opacity=".35"'), 30))


@still((24, 24), "in", "dust")
def the_orange_card():
    b = lab(.35) + path("M980 0 H1920 V1080 H980z", "#33404a") + "".join(line(f"M{x} 0 V1080", "#8b9ab0", 6) for x in range(1000, 1920, 60)) + "".join(line(f"M980 {y} H1920", "#8b9ab0", 5) for y in range(60, 1080, 120)) + rect(1140, 330, 560, 520, "url(#steel)", 'stroke="#05070a" stroke-width="12"') + "".join(rect(1170, 360 + i * 160, 500, 140, "#59627a", 'stroke="#1a202a" stroke-width="7"') + rect(1380, 440 + i * 160, 90, 20, "#c9d3e2") for i in range(3)) + rect(1010, 480, 100, 180, "url(#bronze)", 'rx="10" stroke="#1d170e" stroke-width="6"')
    b += mv("slide:0,110,.15,.45", at(1060, 440, 1, rect(-80, -56, 160, 110, "#d9803a", 'rx="12" stroke="#3a1c08" stroke-width="5"') + rect(-60, -36, 46, 60, "#f4e0c8")) + hand(940, 420, .9, 60, "#c49a7a", "#dfe5e8")) + mv("appear:.45,.03", circ(1060, 510, 13, "#7fe0a8") + glow(1060, 510, 120, 100, 1, "brine")) + mv("slide:0,46,.5,.7", rect(1170, 680, 500, 160, "#6f7a90", 'stroke="#1a202a" stroke-width="7"') + rect(1380, 770, 90, 20, "#c9d3e2"))
    return b + mv("bob:3,3,0", bust(640, 1030, 1.4, "#fff", 1, coat="#dfe5e8", face="#8a6552") + path("M520 520 Q510 370 640 364 Q770 370 762 520 Q800 660 770 760 Q750 600 720 500 Q640 440 566 500 Q530 600 512 760 Q480 660 520 520z", "#15100e")) + me(240, 1160, 2.0, "#fff", 1)


@still((25, 25), "in", "dust")
def two_tokens():
    b = rect(0, 0, 1920, 1080, "#4a525c", 'filter="url(#stone)"') + dim(.35) + rect(300, 160, 1320, 800, "#59606a", 'rx="24" stroke="#15181d" stroke-width="16"') + rect(350, 210, 1220, 700, "#2b3036", 'rx="12"') + sheet(420, 260, 560, 620, -3, 11, 4, "#d9c79a") + rect(460, 300, 330, 60, RED, 'opacity=".8" transform="rotate(-3 600 330)"') + text(480, 346, "ASSET 09-B", 46, "#f4e6cc", 'font-weight="700" transform="rotate(-3 600 330)"')
    return b + mv("bob:3,4,0", hand(960, 760, 1.2, -20, sleeve="#dfe5e8")) + mv("slide:0,-20,.1,.6", token(1290, 520, 1.25, "09-A", 8)) + mv("pulse:.4,3", glow(1290, 520, 330, 280, .7)) + mv("still", hang(760, 90, .8, 600, .35))


@still((26, 26), "in", "dust")
def the_boy_was_me():
    b = rect(0, 0, 1920, 1080, "#4a525c", 'filter="url(#stone)"') + dim(.45) + sheet(1060, 170, 600, 780, 4, 12, 6, "#d9c79a") + "".join(line(f"M{1130 + i * 60} 640 v60 M{1106 + i * 60} 660 h48", RED, 9) for i in range(4)) + circ(1430, 668, 40, "none", f'stroke="{RED}" stroke-width="9"')
    ph = rect(-300, -380, 600, 760, "#f4efe2") + rect(-262, -340, 524, 620, "#6b7a84") + g(bust(0, 280, 1.05, "#fff", 1, coat="#4a3a30", face="#a88f7e"), "") + "".join(ell(x, y, q, q * .7, "#1a0c10", 'opacity=".85"') for x, y, q in ((-90, 170, 40), (60, 210, 54), (110, 130, 24))) + "".join(line(f"M-262 {y} h40", "#fff", 4) for y in range(-300, 280, 60))
    return b + mv("grow:.93", g(ph, 'transform="translate(640 540) rotate(-5)"')) + mv("still", at(640, 170, 1, path("M-20 -60 V60 Q0 90 20 60 V-40 Q10 -56 0 -40 V40", "none", 'stroke="#c9d3e2" stroke-width="9"'))) + mv("bob:4,3,0", hand(980, 780, 1.15, -30, sleeve="#dfe5e8")) + mv("pulse:.3,4", glow(640, 480, 420, 420, .5, "white"))


@still((27, 27), "in", "dust")
def pencil_rubbing():
    b = desk(80, "#4a3826") + dim(.3) + sheet(420, 220, 800, 700, -4, 0, 1, "#dfe4da") + g("".join(line(f"M{x} 0 V700", "#7fa39a", 2, 'opacity=".5"') for x in range(0, 800, 40)) + "".join(line(f"M0 {y} H800", "#7fa39a", 2, 'opacity=".5"') for y in range(0, 700, 40)), 'transform="translate(420 220) rotate(-4)"')
    rub = g(circ(0, 0, 230, "#59606a", 'opacity=".55" filter="url(#wood)"') + circ(0, 0, 172, "none", 'stroke="#2b3036" stroke-width="7"') + path("M-160 -160 L-60 -120 L-60 -60 L-120 -60z", "#dfe4da") + path("M-24 60 L40 -50 L104 60 L40 26z M10 90 H70", "none", 'stroke="#14181d" stroke-width="13"'), 'transform="translate(820 560)"')
    b += mv("wipe:.05,.75", rub) + mv("slide:300,60,.05,.75; bob:26,.5,0", line("M640 520 L820 240", "#e3b13a", 24) + path("M628 508 L652 530 L618 552z", "#2b2320") + hand(850, 250, 1.1, -26, sleeve="#1b222d"))
    return b + token(1480, 640, .9) + hang(1500, 180, .8, 560, .5)


@still((28, 28), "in", "dust")
def dry_snap():
    b = rect(0, 0, 1920, 1080, "#59686e", 'filter="url(#rough)"') + "".join(line(f"M{x} 0 V1080", "#46545a", 5) for x in range(0, 1920, 120)) + "".join(line(f"M0 {y} H1920", "#46545a", 5) for y in range(0, 1080, 120)) + dim(.35) + rect(420, 60, 1080, 780, "#26333a", 'stroke="#8b9ab0" stroke-width="16" rx="14"')
    b += mv("bob:5,2.4,0", bust(960, 860, 1.7, ICE, 1, coat="#a88a72", face="#8a7062")) + mv("appear:.35,.05; jitter:8", path("M700 590 L800 540 L880 560 L860 600 L790 584 L720 626z", PLATE, 'stroke="#39424e" stroke-width="7"') + line("M800 540 L812 500 M850 552 L872 512 M750 566 L742 526", "#fff", 7)) + mv("appear:.35,.03; vanish:.55,.2", rings((790, 580, 420, 1.4, 0), c="#fff", flat=.8))
    return b + mv("pulse:.5,3", glow(790, 580, 240, 180, .9, "cold")) + mv("still", path("M200 900 H1720 L1640 1080 H280z", "#dfe5e8", 'filter="url(#stone)"') + ell(960, 960, 480, 60, "#8fa0a8")) + drips((960, 860, 90, 2, 0)) + "".join(rect(1560, 700 - i * 46, 150, 36, "#7fb8ff", 'opacity=".6" rx="6"') for i in range(3))


@still((29, 29), "in", "dust")
def scanner_red():
    b = corridor("#4b5a60", 5, "#ff8a7a", .3, "#0a0d12") + mv("slide:0,330,.35,.6", rect(560, -330, 800, 600, "url(#steel)", 'stroke="#05070a" stroke-width="12"') + "".join(path(f"M{560 + i * 160} 270 h80 l-50 -60 h-80z", "#e3b13a") for i in range(5))) + mv("still", rect(470, 0, 90, 860, "#39444a", 'stroke="#05070a" stroke-width="7"') + rect(1360, 0, 90, 860, "#39444a", 'stroke="#05070a" stroke-width="7"'))
    b += mv("appear:.2,.03; blink:.9", path("M880 20 H1040 L1290 1080 H630z", "#ff6a55", 'opacity=".22" filter="url(#b8)"') + rect(880, 0, 160, 40, "#ff6a55") + glow(960, 20, 420, 200, 1, "red")) + mv("still", rect(1500, 330, 340, 230, "#1a0c10", 'rx="12" stroke="#93a0b2" stroke-width="8"')) + mv("wipe:.2,.7", wave(1520, 445, 300, 70, 7, "#ff8a7a", 7))
    return b + mv("bob:4,1.6,0", me(960, 1060, 1.9, "#ff8a7a", 1)) + mv("appear:.25,.05", "".join(glow(x, 494, 40, 26, 1) for x in (948, 976)))


@still((30, 30), "right", "dust")
def five_seconds():
    b = corridor("#4b5a60", 5, "#ff8a7a", .3) + "".join(mv(f"bob:6,1.{i},0; slide:-60,0,0,.5", guard(x, 1000 - (i % 2) * 30, 1.6, "#ff8a7a", -1) + line(f"M{x - 60} 740 L{x - 170} 640", "#05070a", 26) + line(f"M{x - 90} 712 L{x - 170} 640", "#7fb8ff", 9)) for i, x in enumerate((1230, 1420, 1610, 1790)))
    b += "".join(mv(f"blink:.{3 + i}", glow(x - 172, 634, 70, 60, 1, "cold")) for i, x in enumerate((1230, 1420, 1610))) + mv("slide:0,40,.6,.75", person(860, 1010, 1.65, "#fff", 1, fill="#dfe5e8", hat=False) + path("M824 510 Q818 456 860 452 Q904 456 900 510 L912 590 Q860 560 812 590z", "#15100e") + line("M900 720 L1010 640 M826 720 L740 640", "#dfe5e8", 34) + line("M1010 640 l14 -24 M740 640 l-14 -24", "#c49a7a", 26))
    return b + mv("bob:5,1.4,0", me(480, 1050, 1.75, "#ff8a7a", 1)) + mv("slide:260,60,0,.3; vanish:.32,.05", rect(560, 760, 60, 30, "#c8372d", 'rx="6"') + rect(616, 766, 20, 18, "#c9d3e2")) + mv("sway:170,2,960,20", path("M960 20 L560 620 H800z", "#ff6a55", 'opacity=".25" filter="url(#b16)"'))


@still((31, 31), "in", "mist")
def the_strobe():
    b = cell(.35) + celldoor(1330, 820, 1.0) + mv("bob:3,4,0", at(520, 960, 1.7, path("M-140 0 C-130 -110 -100 -190 -20 -200 Q60 -196 80 -110 L170 -30 L176 0z", "#c3cdd4", 'stroke="#fff" stroke-width="4"') + ell(10, -226, 38, 44, "#2c211b") + path("M-32 -232 Q-30 -280 10 -278 Q50 -274 50 -226 Q10 -250 -32 -232z", "#0c0d11") + "".join(path(f"M{60 + i * 26} {-70 + i * 12} l10 -40 l14 44z", PLATE, 'stroke="#39424e" stroke-width="3"') for i in range(4))))
    b += mv("appear:.35,.03; sway:170,1.8,1330,120", path("M1330 120 L700 700 H1000z", "#ffb050", 'opacity=".32" filter="url(#b16)"')) + mv("appear:.35,.03; pulse:.5,.9", circ(1330, 120, 30, "#ffb050") + glow(1330, 120, 420, 260, 1)) + "".join(line(f"M{1290 + i * 20} 80 V160", "#15181d", 5) for i in range(5))
    return b + "".join(mv(f"fall:500,{1.2 + i * .2:.1f},{i * .23:.2f}", circ(300 + i * 160, 170, 5, "#8b929c")) for i in range(9))


@still((32, 32), "in", "mist")
def the_white_hot_lance():
    b = cell(.45) + mv("vanish:.62,.05", celldoor(960, 960, 1.4)) + mv("appear:.62,.04", rect(690, 110, 540, 850, "#c3cdd4", 'filter="url(#b8)"') + glow(960, 540, 620, 620, 1, "white") + path("M430 1000 L700 860 L760 960 L520 1080z", "url(#steel)", 'stroke="#05070a" stroke-width="9"'))
    b += mv("vanish:.6,.03; flicker:.4", circ(1140, 540, 22, "#fff") + glow(1140, 540, 330, 260, 1) + glow(1140, 540, 90, 80, 1, "white")) + "".join(mv(f"fall:380,{.7 + i * .09:.2f},{i * .1:.2f}; vanish:.6,.03", circ(1110 + i * 8, 560, 6, "#ffdc9a")) for i in range(9))
    return b + mv("appear:.66,.04; bob:5,1.4,0", sable(960, 1010, 1.75, "#fff", 1, True)) + "".join(steam(x, 960, 200, 760, 3 + i * .4, .4) for i, x in enumerate((640, 960, 1280))) + mv("bob:4,2,0", me(330, 1130, 1.9, "#ffdc9a", 1))


@still((33, 33), "in", "dust")
def the_empty_lanyard():
    b = lab(.45) + path("M0 0 H1920 V1080 H0z M260 130 L420 240 L560 160 L760 300 L1010 140 L1180 280 L1420 120 L1660 260 L1600 520 L1710 760 L1400 820 L1150 900 L900 800 L620 910 L420 800 L230 840 L330 560z", "#33404a", 'fill-rule="evenodd" stroke="#eef6fb" stroke-width="7"') + steam(1630, 420, 110, 420, 3.6, .5) + mv("flicker:.6", glow(1630, 480, 260, 190, .9))
    b += rect(960, -20, 26, 330, "#93a0b2", 'transform="rotate(12 973 140)"') + mv("sway:9,3,930,300", line("M930 300 L880 560 M930 300 L980 560", "#d9803a", 13) + rect(840, 560, 190, 270, "#f4f6f7", 'rx="14" stroke="#59627a" stroke-width="5"') + rect(866, 596, 76, 96, "#8fa0a8") + ell(904, 634, 20, 24, "#4a3a32") + rect(866, 716, 130, 14, "#59627a") + rect(866, 746, 100, 14, "#59627a") + rect(954, 596, 56, 70, "#d9803a") + "".join(ell(x, y, q, q * .8, "#5a1a1c", 'opacity=".9"') for x, y, q in ((980, 780, 30), (1002, 740, 14), (940, 800, 12))))
    return b + mv("bob:4,2,0", hand(1180, 760, 1.2, -50, sleeve="#c3cdd4")) + mv("blink:1.2", glow(200, 60, 420, 260, .7, "red"))


# Chapter 4: The Sunlit Vault Beyond Sector Four ----------------------------------
@still((34, 34), "left", "dust")
def rusted_hatch():
    b = corridor("#4a4246", 5, "#ff8a7a", .35) + rect(240, 420, 380, 470, "#7a4a34", 'filter="url(#stone)" stroke="#15110f" stroke-width="12"') + mv("sway:-26,30,250,650", rect(250, 440, 340, 430, "#8a5a3c", 'filter="url(#stone)" stroke="#15110f" stroke-width="9"') + circ(420, 650, 54, "none", 'stroke="#c9a46a" stroke-width="15"')) + mv("bob:7,1,0; slide:-150,0,0,.8", sable(790, 1010, 1.6, "#ff8a7a", -1, True) + me(980, 1010, 1.6, "#ff8a7a", -1) + line("M830 740 L930 730", "#05070a", 34))
    b += "".join(mv(f"bob:6,.9,{i % 2}; slide:-60,0,0,1", guard(1420 + i * 150, 900 + i * 30, 1.2 + i * .06, "#ff8a7a", -1)) for i in range(3)) + mv("appear:.75,.02; vanish:.85,.1", glow(1300, 760, 700, 520, 1, "white") + circ(1300, 780, 40, "#fff"))
    return b + mv("sway:170,1.8,1100,20", path("M1100 20 L700 620 H940z", "#ff6a55", 'opacity=".28" filter="url(#b16)"')) + glow(1100, 20, 320, 160, 1, "red")


@still((35, 35), "in", "mist")
def cutting_the_wall():
    b = bricks(0, 0, 1920, 1080, 150, 56, 9, ("#33383d", "#2b3035", "#3a4045", "#30353a"), 7) + path("M0 0 H1920 V200 Q960 -120 0 200z", "#14181c", 'filter="url(#stone)"') + dim(.35) + mv("grow:.8; appear:.25,.15", gate(1040, 900, 1.25)) + mv("pulse:.3,1.6", glow(1040, 560, 460, 520, .8, "violet"))
    b += path("M0 860 H1920 V1080 H0z", "#1d2c30", 'opacity=".95"') + mv("bob:18,2,1", "".join(line(f"M-60 {890 + i * 50} q240 -30 480 0 t480 0 t480 0 t580 0", "#8fa3b8", 5, 'opacity=".45"') for i in range(4)))
    return b + mv("bob:5,1.2,0", sable(700, 1080, 1.65, "#cbb4ee", 1) + line("M760 790 L900 640", "#05070a", 32) + path("M890 660 L1010 520 L920 650z", "#f4f6f7")) + mv("bob:5,1.4,0", me(420, 1100, 1.65, "#cbb4ee", 1)) + "".join(mv(f"blink:{.4 + i * .17:.2f}", glow(130 + i * 170, 200 + (i % 2) * 70, 50, 40, 1) + line(f"M{130 + i * 170} {200 + (i % 2) * 70} l40 30", "#ffdc9a", 5)) for i in range(4))


@still((36, 36), "up", "dust")
def the_white_sun():
    b = cavern(720) + astrolabe(330, 330, 170, 50) + astrolabe(1560, 300, 200, 44) + astrolabe(1080, 400, 100, 36) + "".join(rect(x, 420, 60, 310, "#a8967a", 'filter="url(#stone)"') + ell(x + 30, 410, 80, 50, "#5b6b45") for x in (60, 640, 1240, 1800))
    b += "".join(mv(f"bob:3,{3 + i * .4:.1f},0; slide:{(-1) ** i * 60},0,0,1", person(x, y, s, "#fff6dc", (-1) ** i, fill=c, hat=False) + rect(x + 26 * s, y - 210 * s, 70 * s, 26 * s, "#f4efe2", 'rx="8"')) for i, (x, y, s, c) in enumerate(((420, 850, .85, "#5a6a72"), (760, 830, .8, "#6b5a48"), (1240, 840, .82, "#59505e"), (1530, 870, .9, "#4a5a50"))))
    return b + mv("bob:4,4,0", me(960, 1130, 1.75, "#fff6dc", 1))


def vesper(x, y, s, side=1):
    return bust(x, y, s, "#fff6dc", side, coat="#6b5a48", face="#8a7a6a") + at(x, y, s, path("M-80 -350 Q-86 -474 0 -480 Q86 -474 80 -350 Q70 -400 0 -408 Q-70 -400 -80 -350z", "#e4e0d4") + path("M-52 -296 Q0 -250 52 -296 Q50 -190 0 -160 Q-50 -190 -52 -296z", "#e4e0d4"))


@still((37, 37), "in", "dust")
def six_fingers():
    b = cavern(640, .1) + "".join(line(f"M{x} 90 V760", "#6b4a30", 34) for x in (260, 1660)) + line("M160 100 H1760", "#6b4a30", 44) + "".join(line(f"M{x} 70 V130", "#59402a", 18) for x in range(220, 1720, 90)) + "".join(blur(ell(x, 130, 130, 50, "#5b6b45"), 4) for x in (330, 760, 1180, 1600)) + mv("bob:3,5,0", vesper(960, 960, 1.55))
    for q, x in ((1, 560), (-1, 1360)):
        b += mv("bob:5,4,0", at(x, 760, 1.25, line("".join(f"M{-60 + i * 25} 40 q{-8 + i * 3} -60 {-14 + i * 6} -{104 + (18 if i in (2, 3) else 0)}" for i in range(6)), "#2a1f18", 27) + line("".join(f"M{-60 + i * 25} 40 q{-8 + i * 3} -60 {-14 + i * 6} -{104 + (18 if i in (2, 3) else 0)}" for i in range(6)), "#a3917e", 20) + path("M-76 30 Q0 -4 78 30 L66 160 H-60z", "#a3917e", 'stroke="#2a1f18" stroke-width="5"') + "".join(line(f"M{-66 + i * 26} -20 h16", "#6b5a4a", 4) for i in range(6)) + path("M-70 150 H76 L90 300 H-84z", "#6b5a48", 'stroke="#2a1f18" stroke-width="5"'), 0, q < 0))
    return b + mv("bob:3,4,0", me(200, 1190, 1.9, "#fff6dc", 1)) + sable(1750, 1190, 1.85, "#fff6dc", -1)


@still((38, 38), "right", "dust")
def the_cold_seam():
    """What Vesper tells: a wall painting of the bloodline, and the wire that took it."""
    b = rect(0, 0, 1920, 1080, "#a8916c", 'filter="url(#stone)"') + dim(.15) + path("M80 240 Q960 60 1840 240 V900 H80z", "#c4ad84", 'stroke="#6b5636" stroke-width="13" filter="url(#rough)"')
    ink = "#3a2a1c"
    b += "".join(pine(200 + i * 60, 860, 200 + (i * 53) % 90, "#5b4a34", False) for i in range(5)) + at(560, 860, 1.25, person(0, 0, 1, ink, 1, fill=ink, hat=False)) + mv("appear:.2,.2", g(shifted(860, 860, 1.05, ink, 1), 'opacity=".92"')) + line("M660 640 q50 -30 90 0", ink, 9) + path("M740 610 l30 30 l-36 20z", ink)
    b += mv("appear:.55,.25", "".join(line(f"M1120 {500 + i * 90} q40 -30 80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0", "#3a1c18", 8) for i in range(4)) + line("M1120 420 V880 M1440 420 V880 M1770 420 V880", "#3a1c18", 18) + "".join(person(1180 + i * 95, 870, .85, ink, 1, fill=ink, hat=False) for i in range(6)))
    return b + mv("bob:4,4,0", at(420, 1000, 1, hand(0, -180, 1.1, 24, "#a3917e", "#6b5a48"))) + mv("bob:3,5,0", rect(1500, 960, 80, 90, "#8a5a3c", 'rx="14"') + rect(1620, 960, 80, 90, "#8a5a3c", 'rx="14"'))


@still((39, 39), "in", "dust")
def side_by_side():
    b = rect(0, 0, 1920, 1080, "#c4b08c", 'filter="url(#stone)"') + "".join(circ((i * 197) % 1920, (i * 131) % 1080, 9 + i % 13, "#8f7d5e", 'opacity=".5"') for i in range(60)) + dim(.12) + glow(1100, 120, 1100, 620, .9, "white") + mv("still", ell(700, 600, 220, 60, "#6b5a3e", 'opacity=".5" filter="url(#b16)"') + ell(1220, 600, 220, 60, "#6b5a3e", 'opacity=".5" filter="url(#b16)"')) + token(700, 520, 1.35) + mv("slide:90,0,.1,.5", token(1130, 520, 1.35, "11-C") + "")
    return b + mv("slide:90,0,.1,.5", hand(1290, 640, 1.2, -36, "#a3917e", "#6b5a48")) + mv("appear:.6,.15", line("M700 300 V240 H1220 V300", RED, 13)) + mv("bob:3,4,0", hand(500, 720, 1.2, 34, sleeve="#c3cdd4"))


@still((40, 40), "out", "dust")
def my_own_prisoners():
    b = cavern(560, .12) + "".join(mv(f"bob:2,{4 + i % 3},0", person(x, y, s, "#fff6dc", 1 if x < 960 else -1, fill=("#5a6a72", "#6b5a48", "#59505e", "#4a5a50")[i % 4], hat=False)) for i, (x, y, s) in enumerate(((120, 760, .9), (300, 740, .85), (480, 730, .8), (660, 722, .76), (1260, 722, .76), (1440, 730, .8), (1620, 740, .85), (1800, 760, .9))))
    b += mv("bob:3,4,0", bust(1220, 1020, 1.45, "#fff6dc", -1, coat="#4a6a70", face="#9fb0a8") + "".join(line(f"M{1150 + k * 14} {680 + k * 8} q22 14 40 0", "#e4f0ec", 6) for k in range(4)) + rect(1306, 520, 66, 44, "#7f9088", 'rx="6"') + text(1312, 552, "212", 30, "#3a1c18", 'font-weight="700"')) + mv("bob:3,4.6,0", bust(640, 1030, 1.45, "#fff6dc", 1, coat="#c3cdd4", face="#8a7062"))
    return b + mv("still", at(930, 860, 1, path("M-120 0 Q-110 80 0 86 Q110 80 120 0z", "#8a5a3c", 'stroke="#3a2418" stroke-width="6"') + ell(0, 0, 120, 26, "#c99a5a"))) + steam(930, 850, 70, 260, 4, .4) + mv("pulse:.3,5", glow(1340, 540, 120, 90, .8))


@still((41, 41), "in", "")
def sterilization_burn():
    b = rect(0, 0, 1920, 1080, "#150c0a") + path("M0 0 H1920 L1230 380 H690z M0 1080 H1920 L1230 640 H690z", "#3a2420", 'filter="url(#stone)"') + "".join(path(f"M{960 + sx * 940 * k:.0f} {510 - 400 * k:.0f} L{960 + sx * 690 * k:.0f} {510 - 290 * k:.0f} V{510 + 280 * k:.0f} L{960 + sx * 940 * k:.0f} {510 + 390 * k:.0f}z", "#59403a", 'stroke="#ff9a55" stroke-width="5"') for k in (1, .7, .49) for sx in (-1, 1))
    b += mv("flicker:.4", glow(960, 510, 1100, 640, 1) + glow(960, 510, 420, 280, 1, "white")) + "".join(mv(f"sway:{6 + i % 4},{.8 + i * .07:.2f},{x},1080; bob:30,{.7 + i * .05:.2f},0", path(f"M{x - 110} 1100 Q{x - 90} {760 + (i % 3) * 60} {x} {560 + (i % 3) * 90} Q{x + 100} {760 + (i % 3) * 60} {x + 110} 1100z", ("#ff9a55", "#ffcf7a", "#ff6a3a")[i % 3], 'opacity=".75" filter="url(#b16)"')) for i, x in enumerate(range(60, 1920, 200)))
    return b + "".join(mv(f"fall:-700,{2 + i * .2:.1f},{i * .3:.1f}", circ(200 + i * 150, 1000, 6, "#ffe3ae")) for i in range(11)) + mv("vanish:.75,.2", text(800, 330, "WING C", 90, "#ffe3ae", 'font-weight="700" opacity=".8"'))


@still((42, 42), "in", "dust")
def the_buzzing_pocket():
    b = cavern(700, .4) + mv("bob:5,2.6,0", bust(960, 1080, 1.9, "#fff6dc", 1, coat="#c3cdd4", face="#8a7062")) + mv("bob:5,2.6,0", hand(700, 760, 1.15, 62, "#a88a72", "#c3cdd4") + hand(1220, 760, 1.15, -62, "#a88a72", "#c3cdd4", True))
    b += mv("pulse:.4,3", "".join(line(f"M{960 + q * 40} {420 + k * 30} Q{960 + q * (110 + k * 20)} {380 + k * 60} {960 + q * (150 + k * 30)} {520 + k * 80}", "#eef6fb", 6, 'opacity=".75"') for q in (-1, 1) for k in range(3))) + mv("jitter:7", g(token(1230, 980, .5), 'opacity=".85"')) + "".join(mv(f"ripple:1.1,{o:.2f}", circ(1230, 980, 260, "none", 'stroke="#ffcf7a" stroke-width="6" opacity=".8"')) for o in (0, .36, .72))
    return b + mv("pulse:.6,3", glow(960, 760, 260, 200, .8, "cold"))


@still((43, 43), "left", "mist")
def the_sealed_slate():
    b = cavern(620, .45) + rect(0, 0, 1920, 1080, "#5a4568", 'opacity=".25"') + astrolabe(1500, 260, 170, 50) + rect(280, 760, 1360, 80, "#a8967a", 'filter="url(#stone)" stroke="#5e5142" stroke-width="7"') + rect(360, 840, 120, 240, "#8f7d62") + rect(1440, 840, 120, 240, "#8f7d62") + mv("bob:3,5,0", vesper(1240, 780, 1.15, -1)) + mv("bob:3,4.4,0", bust(520, 780, 1.1, "#fff6dc", 1, coat="#c3cdd4", face="#8a7062"))
    slate = rect(-150, -34, 300, 60, "#26333a", 'rx="12" stroke="#7fe0c8" stroke-width="5"') + line("M-110 -10 L-60 6 L-20 -14 L40 4 L110 -8", "#7fe0c8", 5)
    return b + token(820, 742, .22) + token(890, 742, .22, "11-C") + mv("slide:-230,0,.15,.6", at(1010, 740, 1, slate)) + mv("still", sable(1730, 1120, 1.8, "#cbb4ee", -1))


# Chapter 5: Marrow Purge at Cape Spindle -----------------------------------------
@still((44, 44), "down", "")
def the_broken_rung():
    b = storm(760, .15, 6) + rect(1080, -20, 840, 1120, "#59667a", 'filter="url(#stone)"') + "".join(line(f"M1080 {y} H1920", "#39424e", 6) for y in range(80, 1080, 130)) + line("M930 -20 V700 M1040 -20 V1080", "#7a4a34", 22) + "".join(line(f"M930 {y} H1040", "#7a4a34", 16) for y in range(60, 620, 90)) + mv("slide:-60,420,.05,.4", line("M930 660 L1010 690", "#7a4a34", 16))
    b += mv("sway:5,2,1090,200", at(900, 760, 1.35, person(0, 0, 1, ICE, 1, fill="#c3cdd4", hat=False), -16) + line("M940 460 L1050 250", "#c3cdd4", 40) + line("M1040 262 L1060 220", "#a88a72", 30)) + mv("bob:4,2,0", bust(1350, 400, .95, ICE, -1, coat="#4a4038", face="#5a5048") + line("M1230 240 L1090 230", "#4a4038", 60) + "".join(line(f"M{1120 + i * 22} {214 + (i % 2) * 20} l-14 18", "#9aa0a6", 6) for i in range(7)))
    return b + rainfall(34) + "".join(mv(f"slide:{(-1) ** i * 120},-260,{.1 + i * .06:.2f},{.4 + i * .06:.2f}; vanish:{.35 + i * .06:.2f},.1", circ(700 + i * 50, 960, 12, "#dfe9ef", 'opacity=".8"')) for i in range(8))


def lantern(d=.3):
    """Shattered lantern room at the top of Cape Spindle."""
    b = storm(700, .2, 8, False) + "".join(rect(x, 0, 22, 760, "#1b232d") for x in (180, 560, 960, 1360, 1740)) + "".join(path(f"M{x} 0 l60 0 l-30 130z M{x + 200} 760 l90 0 l-20 -150z", "#bcd6d6", 'opacity=".4"') for x in (200, 580, 1380)) + rect(0, 740, 1920, 340, "#2b2622", 'filter="url(#wood)"') + rect(0, 730, 1920, 26, "#59627a")
    return b + dim(d)


def orin(x, y, s, rim=ICE, side=1):
    """Orin: broad, grey-furred forearms, goggles on the brow."""
    return bust(x, y, s * 1.08, rim, side, coat="#4a4038", face="#5a5048") + at(x, y, s, path("M-50 -300 Q0 -236 50 -300 Q56 -210 0 -190 Q-56 -210 -50 -300z", "#8b8f94") + "".join(circ(q * 34, -424, 27, "#3a4452", 'stroke="#c9a46a" stroke-width="7"') for q in (-1, 1)))


def maren(x, y, s, rim=ICE, side=1):
    """Maren: blind scout, wrapped hood, pale eyes."""
    return bust(x, y, s, rim, side, coat="#3d4c50", face="#7a6558") + at(x, y, s, path("M-96 -300 Q-110 -480 0 -492 Q110 -480 96 -300 L112 -180 Q60 -230 64 -340 Q50 -410 0 -412 Q-50 -410 -64 -340 Q-60 -230 -112 -180z", "#4a5c60", 'stroke="#1b2527" stroke-width="5"') + "".join(ell(q * 28, -336, 12, 6, "#e4eaf0") for q in (-1, 1)))


@still((45, 45), "in", "")
def leather_cuffs():
    b = lantern(.35) + mv("sway:3,3,960,0", line("M960 0 V120", "#0a0d12", 8) + rect(920, 120, 80, 90, "#ffdc9a", 'rx="12"') + glow(960, 170, 700, 460, .8)) + orin(560, 860, 1.35, "#ffdc9a", 1) + maren(1330, 860, 1.25, "#ffdc9a", -1)
    b += rect(300, 830, 1320, 60, "#8a7a5c", 'filter="url(#wood)" stroke="#2a2013" stroke-width="7"') + mv("jitter:9", path("M420 830 Q520 730 760 740 Q1100 740 1400 800 L1480 830z", "#c3cdd4", 'stroke="#fff" stroke-width="4"') + ell(470, 760, 70, 60, "#8a7062") + path("M400 750 Q404 690 470 690 Q536 694 540 744 Q470 716 400 750z", "#0c0d11")) + "".join(rect(x, 736, 40, 110, "#6b4a30", 'stroke="#1a130d" stroke-width="5"') for x in (820, 1130))
    b += rect(1560, 560, 280, 330, "#8a5a3c", 'rx="20" stroke="#2a1810" stroke-width="8"') + "".join(circ(1630 + i * 70, 640, 26, "#c98a5a", 'stroke="#2a1810" stroke-width="5"') for i in range(3)) + mv("wipe:.2,.7", line("M1560 760 Q1300 700 1000 780 M1560 800 Q1300 760 1010 800", "#7fb8ff", 11))
    return b + rainfall(16, 9) + mv("pulse:.5,1.4", glow(1700, 640, 220, 120, .7, "cold"))


@still((46, 46), "in", "")
def obsidian_ridges():
    b = rect(0, 0, 1920, 1080, "#1a2027") + glow(960, 120, 900, 460, .5) + path("M-20 470 Q500 430 1100 500 L1940 460 V820 L1100 760 Q500 800 -20 780z", "#a88a72", 'stroke="#2a1f18" stroke-width="9"') + path("M-20 660 Q500 700 1100 650 L1940 690 V820 L1100 760 Q500 800 -20 780z", "#000", 'opacity=".22"') + rect(340, 420, 130, 400, "#6b4a30", 'stroke="#1a130d" stroke-width="8" filter="url(#wood)"')
    b += mv("pulse:.5,1.2", line("M1940 560 Q1500 520 1120 580 Q800 600 560 560", AMBER, 15) + g(line("M1940 560 Q1500 520 1120 580 Q800 600 560 560", AMBER, 44), 'filter="url(#b16)" opacity=".7"')) + "".join(mv(f"appear:{.2 + i * .06:.2f},.08; slide:0,{-26},{.2 + i * .06:.2f},{.4 + i * .06:.2f}", path(f"M{600 + i * 150} {520 + (i % 2) * 20} l50 -{120 + (i * 37) % 60} l60 {120 + (i * 37) % 60} q-50 26 -110 0z", PLATE, 'stroke="#39424e" stroke-width="7"') + line(f"M{640 + i * 150} {500 + (i % 2) * 20} l14 -80", "#8b97a3", 6)) for i in range(7))
    return b + "".join(steam(700 + i * 260, 430, 80, 400, 3 + i * .3, .45) for i in range(4)) + mv("still", at(1560, 220, 1, rect(-230, -150, 460, 300, "#0a0d12", 'rx="20" stroke="#59627a" stroke-width="7"') + path("M-170 0 Q0 -130 170 0 Q0 130 -170 0z", "#e9f0f4") + circ(0, 0, 80, AMBER))) + mv("grow:.6", ell(1560, 220, 15, 74, "#0a0806")) + mv("still", glow(1560, 220, 330, 230, .6))


@still((47, 47), "in", "")
def diesel_on_her_sleeve():
    b = lantern(.35) + mv("sway:2,5,420,0", line("M420 0 V120", "#0a0d12", 8) + rect(380, 120, 80, 90, "#ffdc9a", 'rx="12"') + glow(420, 170, 700, 460, .8)) + mv("bob:3,4,0", bust(620, 1040, 1.5, "#ffdc9a", 1, coat="#c3cdd4", face="#8a7062")) + mv("bob:3,4.6,0", maren(1330, 1040, 1.5, "#ffdc9a", -1))
    return b + mv("bob:3,4,0", path("M1240 760 L900 700 L880 780 L1200 900z", "#3d4c50", 'stroke="#ffdc9a" stroke-width="4"') + "".join(ell(x, y, q, q * .6, "#0a0806", 'opacity=".9"') for x, y, q in ((1010, 770, 44), (1080, 800, 60), (960, 744, 24), (1130, 830, 30))) + hand(800, 650, .85, 268, "#a88a72", "#3d4c50") + rect(770, 640, 90, 100, "#93a0b2", 'rx="8" stroke="#39424e" stroke-width="5"')) + mv("pulse:.5,4", glow(1050, 790, 180, 100, .6)) + drips((1040, 830, 220, 2.2, 0)) + rainfall(14, 5)


@still((48, 48), "in", "dust")
def silver_coil():
    b = desk(60, "#3a2f28") + dim(.3) + mv("jitter:9", token(900, 600, 2.1)) + mv("appear:.45,.2; jitter:9", path("M640 520 Q900 380 1160 540 Q1180 620 1100 700 Q900 800 700 700 Q620 620 640 520z", "#120e0a", 'stroke="#e8d9b8" stroke-width="6" filter="url(#torn)"') + "".join(ell(900, 600, 40 + i * 32, 26 + i * 19, "none", 'stroke="#e9f0f4" stroke-width="8"') for i in range(6)) + glow(900, 600, 330, 260, .9, "white"))
    b += "".join(mv(f"ripple:1.2,{o:.1f}", circ(900, 600, 760, "none", f'stroke="{ICE}" stroke-width="7" opacity=".7"')) for o in (0, .3, .6, .9))
    return b + mv("bob:9,.6,1", line("M1240 660 L1800 420", "#59627a", 44) + line("M1240 660 L1800 420", "#93a0b2", 26, 'stroke-dasharray="6 8"') + hand(1700, 380, 1.1, -70, "#7a756e", "#4a4038")) + mv("still", line("M300 1080 L660 760 M420 1080 L700 790", "#93a0b2", 26))


@still((49, 49), "out", "")
def it_was_calling():
    b = storm(800, .1, 11) + lighthouse(960, 860, .85, True) + "".join(mv(f"ripple:3,{o}", circ(960, 330, 1500, "none", f'stroke="{c}" stroke-width="12" opacity=".7"')) for o, c in ((0, "#ff8a7a"), (.75, "#fff"), (1.5, "#ff8a7a"), (2.25, "#fff"))) + mv("blink:1.5", glow(960, 330, 420, 300, 1, "red"))
    return b + "".join(mv(f"appear:{.4 + i * .08:.2f},.05; slide:{(960 - x) * .2:.0f},60,.4,1", circ(x, y, 7, "#ff6a55") + glow(x, y, 60, 50, 1, "red") + ell(x, y - 20, 60, 6, "#8fa3b8", 'opacity=".5"')) for i, (x, y) in enumerate(((180, 200), (420, 130), (1500, 140), (1760, 210)))) + rainfall(26, 12)


@still((50, 50), "in", "")
def storm_petrels():
    b = lantern(.3) + line("M0 700 H1920", "#59627a", 30) + line("M0 690 H1920", "#a9bcd6", 5)
    bird = path("M-90 20 Q-60 -60 10 -60 Q50 -110 96 -84 L130 -76 L100 -60 Q96 10 20 40 L-130 60z", "#1d242c", 'stroke="#8fa3b8" stroke-width="4"') + circ(82, -78, 6, "#fff") + path("M-60 -10 Q-10 -30 40 0 Q-10 30 -110 40z", "#39444e") + line("M-6 40 v40 M20 36 v44", "#c98a5a", 6)
    b += "".join(mv(f"bob:7,{1 + i * .3:.1f},0", at(x, 620, s, bird, 0, i == 2)) for i, (x, s) in enumerate(((420, 1.2), (690, 1.05), (1010, 1.15)))) + mv("bob:7,1,0", rect(470, 700, 260, 80, "url(#bronze)", 'rx="30" stroke="#1d170e" stroke-width="7"') + rect(700, 690, 50, 100, "#6b5230", 'rx="8"') + "".join(circ(500 + i * 40, 720 + (i % 2) * 30, 6, "#eef4f8") for i in range(5)))
    return b + mv("bob:3,3,0", maren(1500, 1060, 1.6, ICE, -1)) + mv("slide:-90,-10,.2,.6", hand(1130, 780, 1.1, -70, "#a88a72", "#3d4c50")) + rainfall(24, 3)


@still((51, 51), "in", "dust")
def the_manifest():
    b = rect(0, 0, 1920, 1080, "#2a1210", 'filter="url(#wood)"') + sheet(420, 60, 1080, 1000, -2, 0, 1, "#c9b48a")
    b += g("".join(rect(60, 90 + i * 62, 150, 22, "#3a2a20") + rect(250, 90 + i * 62, 300 - (i * 47) % 120, 22, "#3a2a20", 'opacity=".7"') + rect(600, 90 + i * 62, 130, 22, RED, 'opacity=".85"') + "".join(circ(790 + k * 34, 101 + i * 62, 12, RED if k <= i % 5 else "none", f'stroke="{RED}" stroke-width="4"') for k in range(5)) for i in range(14)), 'transform="translate(420 60) rotate(-2)"') + "".join(ell(x, y, q, q * .7, "#14100c", 'opacity=".85" filter="url(#torn)"') for x, y, q in ((1440, 260, 130), (1480, 560, 170), (1420, 880, 150), (500, 980, 120)))
    b += mv("flicker:.12", glow(960, 160, 1200, 760, .9, "red")) + mv("slide:0,520,.05,.95", rect(440, 190, 960, 56, "#ffe3ae", 'opacity=".28"'))
    return b + mv("bob:3,3,0", hand(1500, 760, 1.2, -36, "#a88a72", "#c3cdd4") + "".join(path(f"M{1490 + i * 40} {1000 + i * 14} l14 -50 l22 50z", PLATE, 'stroke="#39424e" stroke-width="4"') for i in range(3)))


@still((52, 52), "in", "dust")
def two_letters():
    b = rect(0, 0, 1920, 1080, "#c9b48a", 'filter="url(#stone)"') + dim(.25) + "".join(rect(120, y, 700 + (y * 7) % 500, 24, "#3a2a20", 'opacity=".6"') for y in (90, 160, 230)) + rect(420, 380, 1080, 380, "none", 'stroke="#14100c" stroke-width="26" transform="rotate(-4 960 570)"') + text(600, 650, "B", 260, "#14100c", 'font-weight="700" transform="rotate(-4 960 570)"') + text(1240, 650, "T", 260, "#14100c", 'font-weight="700" transform="rotate(-4 960 570)"')
    b += mv("bob:7,4,1", "".join(ell(x, y, q, q * .7, "#8fa6a6", 'opacity=".75" filter="url(#torn)"') for x, y, q in ((930, 560, 150), (1080, 610, 130), (780, 640, 80), (1460, 700, 150), (420, 420, 110)))) + "".join(circ(820 + (i * 83) % 460, 460 + (i * 59) % 240, 6 + i % 7, "#fff", 'opacity=".7"') for i in range(24))
    return b + mv("flicker:.15", glow(960, 560, 1100, 620, .8, "red")) + mv("jitter:8", token(1660, 900, .75)) + "".join(mv(f"ripple:1.2,{o}", circ(1660, 900, 330, "none", 'stroke="#fff" stroke-width="6" opacity=".7"')) for o in (0, .4, .8))


@still((53, 53), "in", "static:560,120,800,800")
def six_gunships():
    b = rect(0, 0, 1920, 1080, "#141d22", 'filter="url(#rough)"') + circ(960, 520, 440, "#0a2417", 'stroke="#59627a" stroke-width="34"') + "".join(circ(960, 520, r, "none", 'stroke="#2f8f5f" stroke-width="4"') for r in (140, 270, 400)) + line("M520 520 H1400 M960 80 V960", "#2f8f5f", 3) + mv("sway:178,3,960,520", path("M960 520 L960 100 A420 420 0 0 1 1160 150z", "#7fe0a8", 'opacity=".45"'))
    b += "".join(mv(f"slide:{(960 - x) * .3:.0f},{(520 - y) * .3:.0f},0,1; blink:1.5", path(f"M{x} {y - 22} L{x + 18} {y + 18} H{x - 18}z", "#eafff2") + glow(x, y, 70, 60, 1, "brine")) for x, y in ((700, 260), (800, 190), (900, 160), (1040, 170), (1140, 210), (1230, 290)))
    return b + mv("bob:4,1.4,0", sable(330, 1180, 2.1, "#7fe0a8", 1) + line("M400 820 L540 720", "#05070a", 46)) + mv("pulse:.3,1.5", glow(960, 520, 720, 560, .5, "brine")) + mv("bob:4,2,0", me(1720, 1200, 2.1, "#7fe0a8", -1))


# Chapter 6: Iron Bones on Platform Boreas ----------------------------------------
def skiff(x, y, s=1):
    return at(x, y, s, path("M-300 -40 H240 Q320 -50 360 -100 Q340 20 260 60 H-260z", "#2b3440", 'stroke="#a9bcd6" stroke-width="5"') + line("M-290 -30 H230", "#59627a", 9))


@still((54, 54), "right", "")
def ramming_boreas():
    b = storm(720, .15, 14) + platform(1330, 760, 1.35) + "".join(mv(f"sway:{16 + i * 6},{4 + i},{x},300", path(f"M{x} 300 L{x - 560} 1000 H{x - 280}z", "#eef4f8", 'opacity=".22" filter="url(#b16)"') + circ(x, 300, 13, "#fff")) for i, x in enumerate((960, 1500))) + "".join(mv(f"blink:{.25 + i * .11:.2f}", line(f"M{1010 + i * 90} {470 + i * 13} l-120 230", "#ffdc9a", 5) + glow(900 + i * 90, 700, 50, 40, 1)) for i in range(4))
    b += mv("bob:22,2.2,0; slide:140,0,0,.5", skiff(560, 900, 1.0) + sable(520, 880, .95, ICE, 1) + me(400, 880, .95, ICE, 1) + person(660, 880, 1.02, ICE, 1, fill="#4a4038", hat=False) + line("M550 690 L620 650", "#05070a", 20)) + mv("wipe:.45,.6", line("M700 690 Q900 420 1060 330", "#c9d3e2", 5))
    return b + mv("still", path("M0 1010 Q480 950 960 1010 T1920 1000 V1080 H0z", "#12212c")) + rainfall(40, 6)


@still((55, 55), "right", "dust")
def four_rows():
    b = hold(.2) + "".join(cradle(180 + i * 230, 760, .62) for i in range(8)) + "".join(cradle(120 + i * 300, 900, .85) for i in range(7)) + mv("flicker:.2", glow(960, 700, 1000, 220, .4, "brine"))
    b += mv("still", rect(1120, 780, 700, 60, "#59627a") + rect(1160, 700, 620, 330, "#4a3222", 'rx="12" stroke="#c9a46a" stroke-width="13"') + sheet(1190, 726, 270, 280, 0, 0, 1, "#d9c79a") + sheet(1480, 726, 270, 280, 0, 8, 3, "#d9c79a") + text(1206, 806, "09-B", 60, "#3a1c18", 'font-weight="700"') + text(1206, 900, "09-A", 60, "#3a1c18", 'font-weight="700"') + rect(1366, 780, 76, 16, "#3a1c18")) + mv("wipe:.45,.7", line("M1360 890 H1446 M1200 926 H1440", RED, 11))
    return b + mv("bob:4,2,0", me(620, 1150, 1.95, ICE, 1)) + mv("bob:4,2.4,0", sable(300, 1150, 1.95, ICE, 1))


@still((56, 56), "left", "mist")
def awake_in_the_glass():
    b = hold(.3) + "".join(cradle(900 + i * 260, 780, .75, False) for i in range(5)) + mv("grow:.9", gate(330, 940, 1.25)) + mv("pulse:.3,1.6", glow(330, 620, 420, 480, .8, "violet"))
    b += "".join(mv(f"bob:5,{1.4 + i * .17:.2f},0; slide:-130,0,0,1", person(x, y, s, "#cbb4ee", -1, fill="#5b6b76", hat=False)) for i, (x, y, s) in enumerate(((560, 960, 1.2), (690, 990, 1.3), (830, 960, 1.15), (960, 1000, 1.3), (1110, 970, 1.2), (1250, 1010, 1.3)))) + mv("bob:4,1.6,0", person(1440, 1050, 1.75, ICE, -1, fill="#4a4038", hat=False) + line("M1400 800 L1290 780", "#8b8f94", 34)) + sable(110, 1070, 1.6, "#cbb4ee", 1)
    return b + mv("appear:.02,.02; flicker:.8", glow(1760, 420, 260, 220, 1)) + rect(1690, 300, 180, 280, "#59627a", 'stroke="#05070a" stroke-width="8"') + "".join(mv(f"fall:380,{.7 + i * .1:.1f},{i * .12:.2f}", circ(1740 + i * 14, 440, 6, "#ffe3ae")) for i in range(7)) + mv("blink:1.1", rect(0, 0, 1920, 1080, "#c8372d", 'opacity=".10"'))


@still((57, 57), "in", "mist")
def marshal_brandt():
    b = hold(.4) + path("M560 60 H1360 V860 H560z", "#0a0d12") + path("M560 60 L700 200 L640 420 L760 620 L700 860 H560z M1360 60 L1220 180 L1290 400 L1170 640 L1240 860 H1360z", "url(#steel)", 'stroke="#05070a" stroke-width="8"') + mv("flicker:.2", glow(960, 420, 620, 520, 1, "white"))
    b += guard(700, 960, 1.4, "#fff", 1) + guard(1230, 960, 1.4, "#fff", -1) + "".join(steam(500 + i * 230, 960, 200, 760, 3 + i * .4, .45) for i in range(5)) + mv("grow:.86", brandt(960, 1120, 1.85))
    return b + mv("grow:.86", at(960, 990, 1.3, rect(-330, -40, 620, 56, "#0a0d12", 'rx="10" stroke="#8fa3b8" stroke-width="5"') + rect(-60, 10, 70, 110, "#0a0d12", 'stroke="#8fa3b8" stroke-width="5"') + rect(-420, -26, 110, 24, "#0a0d12", 'stroke="#8fa3b8" stroke-width="4"'), -10) + hand(800, 940, .8, 60, "#1b1f26", "#0f1217"))


@still((58, 58), "in", "")
def the_machine_inside():
    b = hold(.55) + mv("flicker:.4", glow(1300, 260, 700, 460, 1, "white")) + brandt(960, 1150, 2.15, True) + mv("vanish:.3,.2; jitter:14", line("M1920 60 L1560 210 L1620 270 L1240 380 L1290 430 L1030 520", "#eef6ff", 15) + g(line("M1920 60 L1560 210 L1620 270 L1240 380 L1290 430 L1030 520", "#8fc0f0", 60), 'filter="url(#b16)"'))
    return b + "".join(mv(f"bob:12,.6,{i % 2}", at(x, 960, 1, rect(-22, -70, 44, 90, "#93a0b2", 'stroke="#05070a" stroke-width="5"') + rect(-34, -84, 68, 24, "#59627a"))) for i, x in enumerate((740, 800, 1120, 1180))) + "".join(mv(f"fall:330,{.8 + i * .1:.1f},{i * .13:.2f}", circ(1040 + (i * 37) % 160, 500, 6, "#ffe3ae")) for i in range(9)) + steam(1010, 800, 120, 500, 2.6, .4)


@still((59, 59), "in", "")
def the_needle():
    b = hold(.5) + path("M900 700 L1920 560 V700 L960 860z", "#59627a", 'stroke="#05070a" stroke-width="8"') + "".join(line(f"M{960 + i * 90} {700 - i * 12} l14 120", "#1b232b", 8) for i in range(11)) + path("M1180 900 Q1300 830 1500 850 Q1600 850 1640 900z", "#4a4038", f'stroke="{ICE}" stroke-width="4"') + ell(1170, 880, 36, 34, "#5a5048") + mv("pulse:.3,1.5", glow(150, 620, 300, 480, .8, "violet"))
    b += mv("bob:5,1.2,0", bust(640, 1120, 1.95, "#ff9a8a", 1, coat="#c3cdd4", face="#8a7062")) + mv("slide:-60,20,.2,.45", at(860, 640, 1.25, rect(-40, -26, 260, 52, "#dfeaea", 'rx="10" stroke="#39424e" stroke-width="7"') + rect(-30, -18, 170, 36, AMBER) + line("M-40 0 H-130", "#e9f0f4", 9) + rect(218, -40, 26, 80, "#39424e") + line("M150 0 H220", "#39424e", 13), -14) + hand(1030, 640, 1.05, -66, "#a88a72", "#c3cdd4"))
    return b + mv("appear:.45,.15; pulse:.5,1.1", line("M690 670 Q640 720 650 820 M690 670 Q620 640 600 560 M690 670 Q730 760 720 860", AMBER, 9) + glow(690, 680, 240, 200, 1)) + mv("blink:1", rect(0, 0, 1920, 1080, "#c8372d", 'opacity=".10"'))


@still((60, 60), "up", "")
def taller_than_any_man():
    b = hold(.5) + mv("pulse:.3,2", glow(960, 460, 820, 620, .9, "white")) + mv("grow:.62; jitter:3", shifted(960, 1090, 2.05, "#fff", 1)) + steam(740, 330, 130, 620, 2.4, .6) + steam(1180, 330, 130, 620, 2.7, .6)
    return b + rainfall(26, 15) + "".join(mv(f"slide:{dx},{dy},0,.5; vanish:.4,.2", path(f"M960 640 l40 -20 l16 44 l-44 14z", "#c3cdd4")) for dx, dy in ((-520, -200), (480, -260), (-420, 220), (560, 140), (-200, -420), (260, -400)))


@still((61, 61), "in", "")
def the_core():
    b = hold(.5) + brandt(1330, 1130, 1.75, True) + mv("bob:4,1.2,0", shifted(520, 1130, 1.75, "#fff", 1)) + mv("slide:-210,-90,.3,.6", at(1230, 960, 1, rect(-60, -110, 120, 210, "#ff8a5a", 'rx="40" stroke="#dff0ee" stroke-width="9"') + rect(-70, -130, 140, 34, "#59627a") + rect(-70, 90, 140, 34, "#59627a")) + glow(1230, 960, 330, 330, 1, "red") + "".join(path(f"M{1130 + i * 40} {870 + i * 40} L{1210 + i * 12} {900 + i * 30} L{1140 + i * 36} {900 + i * 40}z", PLATE, 'stroke="#39424e" stroke-width="5"') for i in range(3)))
    b += mv("appear:.45,.05", "".join(line(f"M{1250 + i * 26} 960 q-60 60 -40 {130 + i * 10}", "#ffb58a", 9) for i in range(5))) + "".join(mv(f"appear:.4,.05; pulse:.4,.6", steam(1330 + i * 60, 900, 140, 760, 1.6 + i * .3, .6)) for i in range(3))
    return b + mv("still", rect(840, 1010, 300, 40, "#59627a", 'rx="10" transform="rotate(18 980 1030)"')) + rainfall(20, 16)


@still((62, 62), "in", "")
def the_boy_counts():
    b = hold(.45) + mv("sway:2,4,960,540", line("M0 760 H1920", "#59627a", 9)) + mv("pulse:.3,1.6", gate(1650, 900, 1.1) + glow(1650, 600, 380, 460, .8, "violet")) + mv("bob:4,3,0", shifted(640, 1060, 1.7, "#fff", 1)) + line("M560 420 L620 500 L590 560", "#0a0d12", 8)
    b += mv("bob:3,4,0", child(1060, 1060, 1.55, "#cbb4ee", -1) + path("M930 700 Q1060 640 1190 710 L1240 1020 Q1060 980 900 1030z", "#8b929c", 'stroke="#e4eaf0" stroke-width="4" filter="url(#wood)"') + rect(960, 930, 190, 60, "none", 'stroke="#a5322a" stroke-width="7" transform="rotate(4 1050 960)"') + text(976, 978, "SITE-68", 42, RED, 'font-weight="700" transform="rotate(4 1050 960)"')) + mv("slide:-70,0,.1,.4", line("M960 760 L880 720", "#a88f7e", 34))
    return b + "".join(mv(f"appear:{.35 + i * .12:.2f},.04; vanish:.9,.08", circ(980 + i * 60, 440, 15, "#fff") + glow(980 + i * 60, 440, 70, 60, 1, "white")) for i in range(3)) + rainfall(22, 17)


@still((63, 63), "left", "")
def clean_up_choppers():
    b = storm(760, .15, 19) + platform(1360, 800, 1.2) + mv("flicker:.5", glow(1300, 420, 420, 260, .9)) + steam(1250, 400, 170, 560, 4, .5)
    heli = path("M-120 0 Q-110 -50 -20 -54 H60 L200 -34 L210 -70 L226 -70 L222 -14 L60 14 Q-60 40 -120 0z", "#10161d", 'stroke="#8fa3b8" stroke-width="4"') + path("M-108 -6 Q-96 -40 -40 -42 L-46 -4z", "#7fb0c8", 'opacity=".8"') + line("M20 -54 V-80 M-170 -82 H210", "#8fa3b8", 7) + line("M-70 34 H60", "#8fa3b8", 7)
    b += "".join(mv(f"bob:9,{2 + i * .3:.1f},0; slide:170,30,0,1", at(x, y, s, heli, 0, True) + path(f"M{x + 60 * s} {y + 20 * s} L{x + 260} {y + 640} H{x + 520}z", "#eef4f8", 'opacity=".2" filter="url(#b16)"')) for i, (x, y, s) in enumerate(((230, 240, 1.2), (560, 150, .9), (780, 290, .75))))
    return b + mv("bob:50,8,1", blur(ell(200, 560, 700, 130, "#8b9db3", 'opacity=".45"'), 30)) + rainfall(34, 18)


@still((64, 64), "down", "")
def boreas_goes_down():
    b = storm(620, .15, 21) + mv("slide:-40,330,.05,1; sway:5,9,1200,900", at(1200, 760, 1, platform(0, 0, 1.25), 9)) + mv("flicker:.5; slide:-40,300,.05,1", glow(1150, 420, 520, 330, 1)) + mv("still", path("M0 860 Q480 800 960 870 T1920 850 V1080 H0z", "#12212c") + line("M0 860 Q480 800 960 870 T1920 850", "#b9cbd8", 7, 'opacity=".6"')) + "".join(mv(f"bob:20,{.8 + i * .1:.1f},0", ell(860 + i * 110, 860, 80, 34, "#dfe9ef", 'opacity=".6" filter="url(#b8)"')) for i in range(8))
    b += mv("grow:1; pulse:.3,1.4", gate(400, 760, 1.05) + glow(400, 480, 330, 420, .8, "violet")) + mv("slide:-190,-20,.2,.6; vanish:.6,.06", at(700, 700, .85, shifted(0, 0, 1, "#cbb4ee", -1), -14)) + mv("still", sable(230, 800, 1.0, "#cbb4ee", 1) + line("M264 640 L360 610", "#05070a", 24))
    return b + rainfall(40, 22)


# Chapter 7: Walking Under Open Streetlights --------------------------------------
@still((65, 65), "in", "mist")
def the_dockyard():
    b = rect(0, 0, 1920, 1080, "url(#night)") + crane(1450, 720, 1.05) + floor(720, "#232a32", [(1000, 200, "#cfe0ec", .25)]) + truck(330, 830, 1.0, "#33404f", True) + "".join(mv(f"bob:4,{1.7 + i * .2:.1f},0; slide:-120,0,0,1", person(760 + i * 95, 880 + (i % 2) * 20, .95, ICE, -1, fill="#5b6b76", hat=False)) for i in range(5))
    b += mv("bob:5,2,0", at(1340, 1040, 1.6, path("M-140 0 C-130 -110 -100 -180 -10 -190 Q70 -180 90 -90 L150 0z", "#c3cdd4", 'stroke="#fff" stroke-width="4"') + ell(-40, -210, 38, 42, "#2c211b") + path("M-82 -216 Q-80 -262 -40 -260 Q0 -256 0 -210 Q-40 -234 -82 -216z", "#0c0d11"))) + mv("bob:4,2.4,0", sable(1590, 1060, 1.65, ICE, -1)) + "".join(mv(f"slide:{dx},60,.1,.6; vanish:.5,.3", path(f"M{1260 + i * 60} 960 l40 -30 l24 40 l-40 20z", PLATE, 'stroke="#39424e" stroke-width="4"')) for i, dx in enumerate((-90, -30, 40, 100)))
    return b + mv("blink:.9", glow(120, 640, 330, 130, .9, "red")) + mv("blink:1.3", glow(260, 650, 260, 110, .9, "cold")) + steam(1340, 860, 130, 480, 4, .4)


@still((66, 66), "right", "mist")
def every_bridge():
    b = rect(0, 0, 1920, 1080, "#3d4a58") + rect(0, 0, 1920, 1080, "url(#night)", 'opacity=".6"') + sea(620, "#1f2d3a") + path("M0 560 H1920 V660 H0z", "#59667a", 'filter="url(#stone)"') + "".join(path(f"M{x} 560 V180 h34 V560z", "#59667a") + line(f"M{x + 17} 190 Q{x + 330} 560 {x + 640} 550 M{x + 17} 190 Q{x - 300} 560 {x - 620} 550", "#8b9ab0", 6) for x in (520, 1360)) + path("M0 1080 L760 600 H1100 L1920 1080z", "#262d35", 'filter="url(#rough)"')
    b += rect(420, 700, 1080, 30, "#c8372d") + "".join(path(f"M{440 + i * 120} 700 h60 l-30 30 h-60z", "#f4f6f7") for i in range(9)) + truck(1500, 830, .95, "#c3cdd4", True, flip=True) + "".join(mv(f"bob:3,{3 + i * .4:.1f},0", guard(x, 900, 1.25, "#fff", (-1) ** i)) for i, x in enumerate((520, 900, 1200))) + mv("sway:10,3,1180,560", path("M1180 560 L700 900 H1000z", "#ff8a7a", 'opacity=".32" filter="url(#b8)"'))
    return b + "".join(mv(f"slide:0,-26,0,1", at(x, y, s, rect(-90, -110, 180, 100, "#2b3440", 'rx="16" stroke="#8fa3b8" stroke-width="4"') + rect(-70, -170, 140, 66, "#1b232d", 'rx="12"') + rect(-84, -40, 34, 18, "#c8372d") + rect(50, -40, 34, 18, "#c8372d") + glow(-66, -30, 50, 30, .9, "red") + glow(66, -30, 50, 30, .9, "red"))) for x, y, s in ((820, 940, .9), (760, 1070, 1.3)))


@still((67, 67), "in", "dust")
def the_plain_envelope():
    b = laundry(.3) + hang(1000, 170, .9, 640, .5) + mv("bob:3,4,0", maren(1380, 900, 1.35, "#ffdc9a", -1)) + rect(160, 780, 1600, 60, "#6b4a30", 'filter="url(#wood)" stroke="#1a130d" stroke-width="7"') + at(1620, 780, 1, path("M-80 0 Q-90 -110 0 -116 Q90 -110 80 0z", "#93a0b2", 'stroke="#39424e" stroke-width="6"') + path("M80 -60 L130 -100", "none", 'stroke="#93a0b2" stroke-width="18"') + path("M-60 -110 Q0 -190 60 -110", "none", 'stroke="#39424e" stroke-width="11"')) + steam(1750, 670, 70, 340, 3.4, .5)
    b += mv("still", at(760, 700, 1, rect(-250, -130, 440, 240, "#d9c79a", 'stroke="#8a7a58" stroke-width="5" transform="rotate(-6)"') + path("M-262 -104 L-20 40 L176 -150", "none", 'stroke="#8a7a58" stroke-width="6"') + rect(60, 30, 150, 60, "#a5322a", 'rx="12" stroke="#2a0c0a" stroke-width="5"') + rect(206, 42, 44, 36, "#c9d3e2") + path("M-220 60 Q-170 30 -120 60 Q-110 100 -170 104 Q-226 100 -220 60z", "#8fc0f0", 'filter="url(#torn)"'))) + mv("pulse:.4,3", glow(590, 790, 160, 100, .8, "cold"))
    return b + "".join(circ(1130 + i * 34, 772, 11, "#93a0b2", 'stroke="#2a3338" stroke-width="4"') for i in range(6)) + mv("bob:3,3,0", me(300, 1190, 2.0, "#ffdc9a", 1))


@still((68, 68), "in", "dust")
def the_molar_ratios():
    b = desk(40, "#4a3222") + dim(.25) + rect(300, 130, 1300, 860, "#2b3440", 'rx="16" stroke="#0a0d12" stroke-width="10"') + sheet(340, 170, 590, 780, 0, 12, 7) + sheet(970, 170, 590, 780, 0, 10, 8) + "".join(circ(950, 250 + i * 200, 17, "#c9d3e2") for i in range(4)) + "".join(rect(1560, 230 + i * 150, 60, 110, c) for i, c in enumerate(("#8a6a3b", "#59627a", "#a5322a", "#5b6b45")))
    note = "".join(line(f"M0 {i * 74} q24 -30 46 0 t46 0 M{110} {i * 74 - 10} h30 M{110} {i * 74 + 6} h30 M160 {i * 74} q20 -34 44 0 t40 0", "#2f6fa5", 7) for i in range(8))
    b += mv("wipe:.1,.9", g(note, 'transform="translate(1290 330)"') + g(note, 'transform="translate(660 360)"')) + mv("bob:3,3,0", hand(1180, 740, 1.2, -20, "#cfc6b6", "#1b222d"))
    return b + hang(960, 110, .8, 760, .45) + rect(120, 640, 130, 140, "#8a5a3c", 'rx="14"') + steam(185, 636, 40, 200, 4, .35)


@still((69, 69), "in", "dust")
def the_private_deal():
    b = snowland(700, 14, 25) + g(rect(1180, 420, 420, 330, "#4a4642") + path("M1150 430 L1390 330 L1630 430z", "#8496a8"), 'filter="url(#stone)"') + mv("flicker:.6", glow(1390, 600, 420, 260, 1)) + dim(.25) + "".join(mv(f"sway:8,{.9 + i * .2:.1f},{1300 + i * 80},750", path(f"M{1260 + i * 80} 750 Q{1270 + i * 80} 620 {1310 + i * 80} 540 Q{1360 + i * 80} 640 {1350 + i * 80} 750z", "#ff9a55", 'opacity=".8" filter="url(#b8)"')) for i in range(3))
    b += mv("bob:3,4,0", hollis(520, 1080, 1.6, "#ffcf7a", 1)) + mv("bob:3,4.4,0", brandt(1290, 1090, 1.6)) + mv("bob:7,1.8,0", line("M700 900 L900 860", "#4a4038", 66) + line("M1110 900 L930 860", "#0f1217", 66) + ell(915, 862, 60, 44, "#b59a84", 'stroke="#2a1f18" stroke-width="6"') + ell(950, 866, 46, 40, "#1b1f26", 'stroke="#59627a" stroke-width="4"'))
    return b + snowfall(36, 26, .8)


@still((70, 70), "right", "dust")
def the_tap():
    b = rect(0, 0, 1920, 1080, "#33404a", 'filter="url(#rough)"') + dim(.3) + rect(120, 240, 560, 520, "#4b5a60", 'stroke="#c9d3da" stroke-width="9"') + rect(150, 270, 500, 460, "#5b6b72") + path("M330 620 v-150 l-60 -70 v-60 h220 v60 l-60 70 v150z", "#bcd6d6", 'opacity=".55" stroke="#e4eeec" stroke-width="5"') + mv("pulse:.3,2", path("M340 610 v-110 h80 v110z", "#7fb8ff")) + mv("bob:3,3,0", me(220, 960, 1.4, "#fff", 1))
    b += pipe(680, 500, 960, 500, 46, STEEL) + at(980, 470, 1, circ(0, 0, 70, "none", 'stroke="#c8372d" stroke-width="20"') + line("M-66 0 H66 M0 -66 V66", "#c8372d", 13)) + pipe(980, 540, 980, 600, 40, STEEL) + pipe(980, 500, 1240, 500, 46, STEEL) + "".join(cradle(1330 + (i % 2) * 330, 330 + (i // 2) * 210, .82) for i in range(6))
    return b + "".join(mv(f"slide:{560},0,{(i * .16):.2f},{(i * .16) + .35:.2f}; vanish:{i * .16 + .3:.2f},.05", circ(690, 500, 15, "#7fb8ff") + glow(690, 500, 60, 50, 1, "cold")) for i in range(5)) + mv("sway:14,3,980,470", line("M980 470 L1036 430", "#fff", 7)) + sheet(700, 760, 560, 300, -3, 5, 6, "#d9c79a") + rect(1000, 960, 200, 40, RED, 'opacity=".8" transform="rotate(-3 1100 980)"')


@still((71, 71), "in", "dust")
def donor_09a():
    b = laundry(.5) + sheet(180, 120, 640, 860, -4, 0, 1, "#d9c79a") + g(text(60, 130, "DONOR 09-A", 70, "#3a1c18", 'font-weight="700"') + "".join(rect(60, 190 + i * 60, 440 - (i * 71) % 180, 20, "#4b4232", 'opacity=".7"') for i in range(4)) + "".join(line("".join(f"M{60 + (k * 100) + j * 18} {470 + row * 100} v60 " for j in range(4)) + f"M{50 + k * 100} {520 + row * 100} l84 -40", "#3a1c18", 6) for row in range(3) for k in range(5) if row * 5 + k < 13), 'transform="translate(180 120) rotate(-4)"')
    b += mv("appear:.25,.35", g(rect(960, 160, 820, 640, "#2b3640", 'rx="20"') + "".join(cradle(1130 + i * 240, 780, .8) for i in range(3)) + bust(1300, 640, 1.0, "#fff", 1, coat="#5b6b76", face="#8a7466") + path("M1210 300 Q1200 180 1300 172 Q1400 180 1392 300 Q1420 420 1396 500 Q1380 360 1350 290 Q1300 250 1250 290 Q1220 360 1204 500 Q1180 420 1210 300z", "#1d1614") + "".join(child(1080 + i * 220, 800, .75, "#fff", 1) for i in range(3)), 'opacity=".85"') + glow(1330, 420, 620, 420, .6, "white"))
    return b + "".join(mv(f"appear:{.55 + i * .1:.2f},.04", circ(1230 + i * 70, 230 - 60, 13, "#fff") + glow(1230 + i * 70, 170, 60, 50, 1, "white")) for i in range(3)) + mv("bob:3,3,0", hand(700, 760, 1.1, -30, "#cfc6b6", "#1b222d")) + drips((1840, 130, 600, 2.4, 0))


@still((72, 72), "right", "mist")
def under_streetlights():
    b = rect(0, 0, 1920, 1080, "url(#night)") + "".join(rect(x, 200 + (i * 73) % 160, 300, 620, c, 'filter="url(#stone)"') + "".join(rect(x + 40 + k * 80, 270 + (i * 73) % 160 + r_ * 110, 44, 64, "#e3b566" if (i * 3 + k + r_) % 5 == 0 else "#10151c") for k in range(3) for r_ in range(4)) for i, (x, c) in enumerate(((-40, "#33302f"), (270, "#3a3330"), (580, "#2f3338"), (890, "#3d3532"), (1200, "#33302f"), (1510, "#38343a"), (1800, "#2f3338")))) + floor(800, "#262b31", [(300, 160, "#ffcf7a", .5), (900, 160, "#ffcf7a", .5), (1500, 160, "#ffcf7a", .5)])
    b += rect(1300, 520, 200, 290, "#5a3a30", 'stroke="#14100e" stroke-width="9"') + rect(1520, 470, 300, 330, "#4a4440", 'stroke="#14100e" stroke-width="9"') + "".join(line(f"M1520 {500 + i * 40} H1820", "#2a2624", 8) for i in range(8)) + "".join(lamp_post(x, 860, 520, .9) for x in (280, 880, 1480)) + mv("bob:5,1.4,0; slide:200,0,0,1", person(760, 1000, 1.5, "#ffcf7a", 1, fill="#14181f", hat=False) + line("M744 556 h38", "#ffb63d", 9))
    return b + rainfall(26, 27)


@still((73, 73), "in", "dust")
def the_flour_room():
    b = bricks(0, 0, 1920, 760, 130, 50, 12, ("#5a4a40", "#504238", "#63524a", "#4a3d36"), 6) + floor(760, "#3a322c") + dim(.3) + mv("flicker:.15", glow(960, 820, 900, 460, .9)) + "".join(path(f"M{x} {y} q-16 -100 30 -120 h130 q46 20 30 120z", "#d9ceaf", 'stroke="#59504a" stroke-width="5" filter="url(#rough)"') for x, y in ((60, 780), (260, 790), (150, 680), (1500, 780), (1690, 790), (1600, 680)))
    b += "".join(mv(f"bob:2,{4 + i * .3:.1f},0", person(x, y, s, "#ffdc9a", (-1) ** i, fill=("#5b6b76", "#6b5a48", "#4a5a50")[i % 3], hat=False)) for i, (x, y, s) in enumerate(((500, 830, .85), (620, 840, .9), (740, 826, .84), (1210, 830, .86), (1340, 842, .92), (1460, 828, .85)))) + mv("bob:3,4,0", child(860, 960, 1.05, "#ffdc9a", 1) + path("M800 740 Q860 710 924 742 L940 930 H786z", "#8b929c", 'filter="url(#wood)"'))
    b += mv("bob:3,3.6,0", orin(1130, 1120, 1.25, "#ffdc9a", -1) + path("M1010 960 L1180 900 L1200 950 L1040 1020z", "#e9e4d4", 'stroke="#8a7a58" stroke-width="5"')) + sheet(620, 960, 340, 200, -4, 0, 1, "#cfd9b8") + line("M650 1060 Q760 990 930 1050", RED, 7) + rect(420, 900, 130, 150, "#a5322a", 'rx="12" stroke="#14100e" stroke-width="6"') + mv("flicker:.3", rect(440, 930, 90, 80, "#ffb050"))
    return b + sable(1720, 1120, 1.8, "#ffdc9a", -1)


@still((74, 74), "in", "dust")
def one_small_click():
    b = rect(0, 0, 1920, 1080, "#12161c") + rect(560, 40, 800, 520, "#1a2738", 'stroke="#3a332b" stroke-width="28"') + window_rain(580, 60, 760, 460, 9, 26) + mv("still", rect(946, 40, 28, 520, "#3a332b")) + mv("still", path("M0 700 L160 640 H1760 L1920 700 V1080 H0z", "#4a3626", 'filter="url(#wood)"') + line("M160 640 H1760", "#a07a45", 4, 'opacity=".5"')) + mv("still", token(960, 830, 1.0, "09-B", 6, True))
    b += mv("still", hand(1390, 780, 1.15, -62, "#a88a72", "#1b222d")) + mv("pulse:.25,4", glow(960, 800, 420, 260, .7)) + "".join(mv(f"appear:{.52 + i * .09:.2f},.03; vanish:.82,.05", circ(890 + i * 70, 610, 11, "#fff") + glow(890 + i * 70, 610, 60, 50, 1, "white")) for i in range(3))
    return b + mv("appear:.86,.02", rings((960, 830, 520, 1.6, 0), (960, 830, 520, 1.6, .5), c="#ffcf7a", flat=.5) + glow(960, 830, 260, 200, 1, "white"))
