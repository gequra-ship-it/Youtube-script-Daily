# Thumbnails A-C for spider-tomb (guideline 16-6, brief tools/briefs/thumb_art.md). Run: python3 videos/spider-tomb/thumb/make.py
# Title "The Spider That Built Its Own Tomb": the texts below use none of its words.
# A  WHO'S IN CONTROL?   film homage: The Godfather poster (a hand holding marionette strings on black). Here a pale wasp larva grips the
#                        puppet control and silk strings move the spider. S10 "The wasp larva has taken over the part of the spider that decides what to build".
# B  ONE NIGHT LEFT      painting homage: The Starry Night (van Gogh 1889, public domain): swirling sky, crescent moon, flame cypress, small village;
#                        the spider builds a few thick non-sticky lines with the larva on its back. S01 "On its last night alive", S11 "a few lines of thick, non-sticky silk".
# C  A CRADLE FOR A KILLER  intuitive: a tired spider rocks a silk hammock with a sleeping larva in it at dusk.
#                        S01 "It is building a cradle for the wasp larva ... by morning that larva will have eaten it", S17 "kills the spider".
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '../../../tools'))
from thumb_lib import page, svg, lin, rad, spark
from spider_lib import *


def wave_path(x0, x1, y, amp, wl, ph, step=20):
    pts = [(x, y + amp * math.sin((x / wl) * 2 * math.pi + ph)) for x in range(x0, x1 + step, step)]
    return 'M' + ' L'.join(f'{a:.0f},{b:.0f}' for a, b in pts)


def legtips(cx, cy, s, legs):
    R = [(cx + s * l[-1][0], cy + s * l[-1][1]) for l in legs]
    L = [(cx - s * l[-1][0], cy + s * l[-1][1]) for l in legs]
    return R, L


# ======================= A: The Godfather =======================
def thumb_A():
    random.seed(7)
    defs = FILTERS
    defs += rad('spotA', 1340, 120, 900, [(0, '#fff6e0', .5), (.4, '#d8c8a8', .14), (1, '#000', 0)])
    defs += rad('vigA', 960, 540, 1150, [(0, '#000', 0), (.55, '#000', 0), (1, '#000', .85)])
    b = '<rect width="1920" height="1080" fill="#060504"/>'
    b += '<path d="M1180,0 L1500,0 L1820,1080 L860,1080Z" fill="url(#spotA)"/>'
    b += '<rect width="1920" height="1080" fill="url(#spotA)" opacity=".6"/>'
    b += motes(160, 900, 0, 1800, 1000, col='#fff4dc', omax=.45, rmax=2.4)
    # faint old orb web far behind (torn)
    for r in (120, 200, 280, 360):
        b += f'<circle cx="1340" cy="660" r="{r}" fill="none" stroke="#8a8270" stroke-width="1.6" opacity=".22" stroke-dasharray="{r // 3} {r // 5}"/>'
    for k in range(12):
        a = k * math.pi / 6
        b += f'<path d="M1340,660 L{1340 + 420 * math.cos(a):.0f},{660 + 420 * math.sin(a):.0f}" stroke="#8a8270" stroke-width="1.4" opacity=".2"/>'
    # puppet control (wooden cross)
    cx, cy = 1340, 210
    S = 1.26; sx, sy = 1340, 650
    legs = [[(22, -26), (100, -110), (150, -185), (176, -250)],
            [(32, -10), (150, -66), (238, -64), (292, -26)],
            [(32, 10), (122, 62), (176, 140), (186, 206)],
            [(22, 28), (84, 124), (96, 222), (86, 290)]]
    R, L = legtips(sx, sy, S, legs)
    bar_l, bar_r = (1120, cy + 6), (1560, cy - 6)
    strings = [(bar_l, L[0]), (bar_r, R[0]), ((1170, cy + 5), L[1]), ((1510, cy - 5), R[1]), ((cx, 318), (sx, sy - 70 * S)), ((1250, cy + 3), (sx - 40, sy + 120)), ((1430, cy - 3), (sx + 40, sy + 120))]
    for (x1, y1), (x2, y2) in strings:
        b += f'<path d="M{x1:.0f},{y1:.0f} L{x2:.0f},{y2:.0f}" stroke="#fff" stroke-width="7" opacity=".25" filter="url(#b4)"/>'
        b += f'<path d="M{x1:.0f},{y1:.0f} L{x2:.0f},{y2:.0f}" stroke="#f4f0e4" stroke-width="2.6" opacity=".95"/>'
    b += spider(sx, sy, S, legs=legs, look=(-2, -5), face='o', rim='#fff4dc', glow='#fff0d0')
    # control bars
    b += f'<path d="M{bar_l[0]},{bar_l[1]} L{bar_r[0]},{bar_r[1]}" stroke="#120a06" stroke-width="34" stroke-linecap="round"/><path d="M{bar_l[0]},{bar_l[1]} L{bar_r[0]},{bar_r[1]}" stroke="#8a5a32" stroke-width="24" stroke-linecap="round"/>'
    b += f'<path d="M{bar_l[0]},{bar_l[1] - 6} L{bar_r[0]},{bar_r[1] - 6}" stroke="#d8a46a" stroke-width="5" stroke-linecap="round" opacity=".8"/>'
    b += f'<path d="M{cx},96 L{cx},318" stroke="#120a06" stroke-width="34" stroke-linecap="round"/><path d="M{cx},96 L{cx},318" stroke="#9a6638" stroke-width="24" stroke-linecap="round"/>'
    b += f'<path d="M{cx - 6},100 L{cx - 6},314" stroke="#d8a46a" stroke-width="5" stroke-linecap="round" opacity=".8"/>'
    for px, py in (bar_l, bar_r, (1170, cy + 5), (1510, cy - 5), (1250, cy + 3), (1430, cy - 3), (cx, 318)):
        b += f'<circle cx="{px}" cy="{py}" r="6" fill="#f4f0e4" stroke="#120a06" stroke-width="2.5"/>'
    # the larva is the puppeteer, coiled over the control
    b += larva(1352, 150, 1.25, rot=-20, face='smile', glow='#fffbe8', arc=(215, -60))
    for x, y, r in ((1120, 110, 22), (1600, 140, 26), (1660, 520, 18), (1010, 460, 16), (1470, 960, 18)):
        b += spark(x, y, r, col='#fff8e6')
    # frog in a fedora, dark suit, red rose
    hat = ('<path d="M-30 -92 q2 -30 36 -32 q34 2 36 32z" fill="#1a1818" stroke-width="3.4"/><path d="M-30 -96 q36 8 72 0 l0 6 q-36 8 -72 0z" fill="#6a1a1a" stroke-width="2.6"/>'
           '<path d="M-52 -88 q58 -16 116 0 q-58 14 -116 0z" fill="#262424" stroke-width="3.4"/><path d="M-8 -122 q14 8 28 0" fill="none" stroke="#3a3636" stroke-width="3"/>')
    suit = ('<path d="M-36 -4 q-2 -24 4 -30 q36 -8 74 0 q6 8 4 30 q-40 10 -82 0z" fill="#161616" stroke-width="3.4"/><path d="M-6 -34 l6 18 l6 -18" fill="#f4f0e4" stroke-width="2.6"/>'
            '<path d="M0 -26 l-6 -6 l12 0z" fill="#1a1a1a" stroke-width="2"/><circle cx="26" cy="-22" r="6" fill="#d02a2a" stroke-width="2.4"/><path d="M26 -16 l-2 10" stroke="#3a7a3a" stroke-width="3"/>')
    b += '<ellipse cx="420" cy="1046" rx="190" ry="24" fill="#000" opacity=".6" filter="url(#b12)"/>'
    b += '<ellipse cx="420" cy="880" rx="300" ry="230" fill="#ffe8c0" opacity=".22" filter="url(#b50)"/>'
    b += frog(420, 1040, 2.6, mouth='O', arms=('q-18 -4 -14 -30', 'q20 -10 18 -34'), look=(5, -4), torso=suit, head=hat)
    b += '<rect width="1920" height="1080" fill="url(#vigA)"/>'
    lines = [("WHO'S IN", 150, 'w'), ('CONTROL?', 196, 'y')]
    return page('#060504', svg(defs, b), lines, outline='#000000', left=70, top=50)


# ======================= B: The Starry Night =======================
def thumb_B():
    random.seed(11)
    defs = FILTERS
    defs += lin('skyB', [(0, '#0c1f4e'), (.5, '#1d4486'), (1, '#2c5c9a')])
    defs += rad('moonB', 1700, 150, 300, [(0, '#fff2a0', .9), (.35, '#f2c64a', .45), (1, '#f2c64a', 0)])
    defs += rad('spB', 1180, 600, 420, [(0, '#fff6c8', .55), (.5, '#cfe4ff', .18), (1, '#cfe4ff', 0)])
    defs += rad('vigB', 960, 540, 1200, [(0, '#000', 0), (.6, '#000', 0), (1, '#020818', .7)])
    b = '<rect width="1920" height="1080" fill="url(#skyB)"/>'
    # brush-stroke sky bands
    cols = ['#2a5aa8', '#16336e', '#3a6cb8', '#1e4282', '#4a7ac0', '#6a94c8']
    for i in range(26):
        y = -10 + i * 34
        b += f'<path d="{wave_path(-40, 1960, y, 18 + i % 3 * 6, 480 + i * 17, i * 1.1)}" fill="none" stroke="{cols[i % len(cols)]}" stroke-width="22" stroke-linecap="round" opacity=".75"/>'
    # the big swirl (double curl) across the middle sky
    for k in range(9):
        r = 40 + k * 26
        b += f'<path d="M{1090 - r},{330} a{r},{r * .7:.0f} 0 1 1 {r * 1.6:.0f},{-r * .3:.0f}" fill="none" stroke="{["#cfe0f0", "#8ab0e0", "#f2e6a0", "#5a88c8"][k % 4]}" stroke-width="13" opacity=".6" stroke-linecap="round"/>'
    for k in range(7):
        r = 30 + k * 24
        b += f'<path d="M{1460 + r},{430} a{r},{r * .7:.0f} 0 1 1 {-r * 1.6:.0f},{r * .3:.0f}" fill="none" stroke="{["#a8c8ea", "#f2e6a0", "#6a98d0"][k % 3]}" stroke-width="11" opacity=".5" stroke-linecap="round"/>'
    # stars with concentric halos
    for x, y, r in ((1240, 110, 26), (1500, 80, 20), (960, 520, 18), (1580, 330, 22), (1850, 420, 18), (1080, 120, 16), (1380, 240, 14)):
        for k in range(4, 0, -1):
            b += f'<circle cx="{x}" cy="{y}" r="{r * k * .9:.0f}" fill="none" stroke="{["#fff6c0", "#f2d27a", "#d8e8a0", "#a8c8e8"][k - 1]}" stroke-width="{r * .32:.0f}" opacity="{.55 - k * .1:.2f}"/>'
        b += f'<circle cx="{x}" cy="{y}" r="{r * .7:.0f}" fill="#fff8d0"/>'
    # crescent moon
    b += '<circle cx="1700" cy="150" r="300" fill="url(#moonB)"/>'
    for k in range(3):
        b += f'<circle cx="1700" cy="150" r="{100 + k * 26}" fill="none" stroke="#f2d27a" stroke-width="12" opacity="{.5 - k * .14:.2f}"/>'
    b += '<path d="M1660,80 A80,80 0 1 0 1770,200 A68,68 0 1 1 1660,80Z" fill="#ffd84a" stroke="#c88a1a" stroke-width="4"/>'
    # hills + village
    b += '<path d="M0,860 C220,820 420,850 640,820 C900,790 1200,840 1500,810 C1700,790 1820,820 1920,810 L1920,1080 L0,1080Z" fill="#14305a"/>'
    for i in range(6):
        b += f'<path d="{wave_path(0, 1920, 840 + i * 24, 10, 600 + i * 60, i)}" fill="none" stroke="{["#2a4e7a", "#1a3a5a", "#365a6a"][i % 3]}" stroke-width="14" opacity=".8"/>'
    houses = [(880, 900), (930, 910), (990, 896), (1050, 906), (1110, 900), (1180, 910), (1240, 898), (1320, 908), (1390, 902)]
    for hx, hy in houses:
        b += f'<path d="M{hx - 22},{hy} l0,-26 l22,-18 l22,18 l0,26z" fill="#2a3a50" stroke="#0a1426" stroke-width="3"/><rect x="{hx - 7}" y="{hy - 20}" width="12" height="10" fill="#f2d27a"/>'
        b += f'<circle cx="{hx - 1}" cy="{hy - 15}" r="14" fill="#f2d27a" opacity=".25" filter="url(#b6)"/>'
    b += '<path d="M1150,880 l0,-60 l10,-60 l10,60 l0,60z" fill="#2a3a50" stroke="#0a1426" stroke-width="3"/>'
    b += '<path d="M0,960 C300,930 700,970 1100,950 C1400,936 1700,960 1920,950 L1920,1080 L0,1080Z" fill="#0c1a30"/>'
    # flame cypress (left, below the text)
    cyp = 'M700,1080 C640,960 660,840 700,720 C720,640 760,560 790,470 C810,560 850,660 870,760 C900,880 900,980 860,1080Z'
    b += f'<path d="{cyp}" fill="#0e2216" stroke="#050c08" stroke-width="5"/>'
    for i in range(16):
        y = 520 + i * 36; w = 40 + min(i, 8) * 9
        b += f'<path d="M{790 - w},{y + 30} C{770 - w // 2},{y - 10} {800 + w // 3},{y + 10} {790 + w // 2},{y - 26}" fill="none" stroke="{["#2a4a2a", "#3a6a3a", "#1a3a20"][i % 3]}" stroke-width="9" stroke-linecap="round"/>'
    # twig hanging from the top right
    b += twig('M1760,-20 C1720,120 1660,220 1600,280', w=18, col='#1e2a2a', hi='#4a6a7a', ink='#050a10')
    b += twig('M1680,160 C1640,170 1610,200 1590,230', w=10, col='#1e2a2a', hi='#4a6a7a', ink='#050a10')
    b += leaf(1600, 280, .6, rot=120, col='#1e4a3a', dark='#081a12', hi='#4a8a6a', vein='#6aaa8a')
    # glow behind the spider
    b += '<rect width="1920" height="1080" fill="url(#spB)"/>'
    # torn sticky web remnants (faint)
    for r, a0, a1 in ((150, .3, 1.4), (210, 2.0, 2.9), (260, 3.6, 4.4), (190, 4.8, 5.6)):
        x0, y0, x1, y1 = 1180 + r * math.cos(a0), 600 + r * math.sin(a0), 1180 + r * math.cos(a1), 600 + r * math.sin(a1)
        b += f'<path d="M{x0:.0f},{y0:.0f} A{r},{r} 0 0 1 {x1:.0f},{y1:.0f}" fill="none" stroke="#cfe0f0" stroke-width="2" opacity=".35" stroke-dasharray="3 9"/>'
    b += '<path d="M1300,700 q10 60 -6 110 M1080,690 q-14 50 6 96" fill="none" stroke="#cfe0f0" stroke-width="2" opacity=".35"/>'
    # the few thick non-sticky lines
    hub = (1180, 600)
    for p in ((800, 540), (1605, 282), (1430, 800), (870, 860), (1190, 210)):
        b += glowline([p, hub], w=9, col='#ffffff', glow='#fff2b0', gw=30)
    b += glowline([(800, 540), (1190, 210)], w=6, col='#f4f8ff', glow='#fff2b0', gw=22, curve=40)
    b += glowline([(1605, 282), (1430, 800)], w=6, col='#f4f8ff', glow='#fff2b0', gw=22, curve=-30)
    b += spider(1180, 600, .92, look=(-4, 3), face='o', rim='#fff6c8', glow='#fff6c8', sweat=True, rot=-8)
    b += larva(1262, 690, .62, rot=-130, face='smile', glow='#fffbe0', arc=(200, 20))
    # frog in a nightcap with a lantern
    cap = ('<path d="M-32 -86 q30 -46 76 -6 q10 10 30 6 q4 14 -10 20 q-40 -12 -96 -20z" fill="#3a5ab0" stroke-width="3.4"/><circle cx="76" cy="-66" r="9" fill="#f2d27a" stroke-width="3"/>'
           '<path d="M-34 -88 q40 -10 80 0 l0 10 q-40 -10 -80 0z" fill="#e8e0c8" stroke-width="3"/>')
    lantern = ('<g transform="translate(64 -48)"><path d="M0,-30 L0,-14" stroke-width="3"/><ellipse cx="0" cy="8" rx="34" ry="34" fill="#ffe08a" opacity=".45" stroke="none" filter="url(#b10)"/>'
               '<path d="M-14,-14 h28 l4 8 v26 l-4 8 h-28 l-4 -8 v-26z" fill="#ffe7a0" stroke-width="3"/><path d="M-18,-6 h36 M-18,20 h36" stroke-width="3"/><path d="M0,-2 q5 8 0 14 q-5 -6 0 -14z" fill="#ff9a3a" stroke="none"/></g>')
    b += '<ellipse cx="380" cy="1040" rx="420" ry="180" fill="#ffe08a" opacity=".16" filter="url(#b50)"/>'
    b += leaf(150, 1050, 1.25, rot=-12, col='#1e4a3a', dark='#081a12', hi='#4a8a6a', vein='#6aaa8a')
    b += frog(380, 1030, 2.5, mouth='O', arms=('q-16 4 -18 22', 'q16 -6 26 -40'), look=(5, -4), head=cap, front=lantern)
    b += '<rect width="1920" height="1080" fill="url(#vigB)"/>'
    lines = [('ONE', 250, 'y'), ('NIGHT LEFT', 150, 'w')]
    return page('#0c1f4e', svg(defs, b), lines, outline='#030a1c', left=70, top=40)


# ======================= C: the cradle =======================
def thumb_C():
    random.seed(17)
    defs = FILTERS
    defs += lin('skyC', [(0, '#2a1a44'), (.35, '#7a3460'), (.7, '#e0704a'), (1, '#ffc27a')])
    defs += rad('sunC', 1280, 640, 640, [(0, '#fff2c0', .95), (.3, '#ffc070', .5), (1, '#ff8a4a', 0)])
    defs += rad('vigC', 960, 540, 1200, [(0, '#000', 0), (.6, '#000', 0), (1, '#1a0614', .7)])
    defs += lin('hamC', [(0, '#fff4dc'), (1, '#c8a47a')])
    b = '<rect width="1920" height="1080" fill="url(#skyC)"/>'
    b += '<circle cx="1280" cy="640" r="640" fill="url(#sunC)"/>'
    b += '<circle cx="1280" cy="700" r="120" fill="#fff4cc" opacity=".9" filter="url(#b24)"/>'
    # far forest silhouettes
    b += '<path d="M0,820 ' + ' '.join(f'L{x},{820 - (40 + (x * 37) % 90)} L{x + 30},{820 - (10 + (x * 13) % 30)}' for x in range(0, 1960, 60)) + ' L1920,1080 L0,1080Z" fill="#5a2a44" opacity=".8"/>'
    b += '<path d="M0,900 ' + ' '.join(f'L{x},{900 - (50 + (x * 29) % 110)} L{x + 40},{900 - (10 + (x * 17) % 40)}' for x in range(0, 1960, 80)) + ' L1920,1080 L0,1080Z" fill="#3a1a30"/>'
    b += '<path d="M0,990 C400,960 900,1000 1400,975 C1650,965 1800,980 1920,975 L1920,1080 L0,1080Z" fill="#220e1e"/>'
    # branch across the top
    b += twig('M900,-30 C1000,60 1200,100 1400,90 C1560,82 1700,40 1960,60', w=34, col='#3a2028', hi='#a86a5a', ink='#12060a')
    b += twig('M1520,80 C1580,130 1620,170 1700,190', w=14, col='#3a2028', hi='#a86a5a', ink='#12060a')
    for lx, ly, lr, ls in ((1000, 60, 60, .55), (1440, 92, 100, .5), (1700, 190, 30, .5), (1860, 56, 70, .45)):
        b += leaf(lx, ly, ls, rot=lr, col='#4a3a3a', dark='#1a0c10', hi='#a87a6a', vein='#c89a8a')
    # hammock cradle of thick silk
    A1, A2 = (1100, 112), (1440, 92)
    L, Rr = (1090, 470), (1460, 450)
    for p, q in ((A1, L), (A2, Rr), ((1260, 100), L), ((1260, 100), Rr)):
        b += glowline([p, q], w=7, col='#fffaf0', glow='#fff2c0', gw=24)
    back = f'M{L[0]},{L[1]} C1160,560 1390,560 {Rr[0]},{Rr[1]} C1430,720 1130,730 {L[0]},{L[1]}Z'
    b += f'<path d="{back}" fill="#a88a66" stroke="#4a2e22" stroke-width="5"/>'
    # sleeping larva lying in the cradle
    b += larva(1280, 470, 1.0, rot=-4, face='sleep', glow='#fff6d0', arc=(192, 350), R=104, w=74)
    front = f'M{L[0]},{L[1]} C1140,560 1190,592 1275,594 C1360,592 1410,556 {Rr[0]},{Rr[1]} C1440,720 1120,730 {L[0]},{L[1]}Z'
    defs += f'<clipPath id="hamclip"><path d="{front}"/></clipPath>'
    b += f'<path d="{front}" fill="url(#hamC)" stroke="#4a2e22" stroke-width="6"/>'
    mesh = ''.join(f'<path d="M{x},540 l140,200 M{x},540 l-140,200" stroke="#b8946a" stroke-width="3"/>' for x in range(980, 1620, 44))
    b += f'<g clip-path="url(#hamclip)" opacity=".75">{mesh}<path d="M1060,700 C1200,690 1360,690 1480,680 L1480,760 L1060,760Z" fill="#8a6a4a" opacity=".35"/></g>'
    b += f'<path d="M{L[0]},{L[1]} C1140,560 1190,592 1275,594 C1360,592 1410,556 {Rr[0]},{Rr[1]}" fill="none" stroke="#fffaf0" stroke-width="7"/>'
    # tired spider hanging on its thread, pushing the cradle with a front leg
    legs = [[(22, -26), (90, -110), (120, -190), (128, -250)],
            [(32, -10), (140, -70), (220, -80), (262, -50)],
            [(32, 10), (130, 50), (196, 110), (214, 164)],
            [(22, 28), (96, 120), (120, 220), (130, 276)]]
    legsL = [[(-22, -26), (-90, -100), (-150, -80), (-210, -20)],
             [(-32, -10), (-140, -70), (-222, -86), (-262, -56)],
             [(-32, 10), (-130, 50), (-196, 110), (-214, 164)],
             [(-22, 28), (-96, 120), (-120, 220), (-130, 276)]]
    b += glowline([(1666, 190), (1666, 330)], w=4, col='#fffaf0', glow='#fff2c0', gw=14)
    b += spider(1660, 430, .84, rot=8, legs=legs, legsL=legsL, look=(-5, 3), face='tired', rim='#ffe6b0', glow='#ffd8a0', sweat=True, lids=True)
    for x, y, r in ((1060, 340, 20), (1500, 330, 16), (1240, 380, 22), (1560, 640, 14), (980, 560, 14)):
        b += spark(x, y, r, col='#fff6dc')
    b += ''.join(f'<circle cx="{random.randint(950, 1800)}" cy="{random.randint(260, 860)}" r="{random.choice([2, 3, 4])}" fill="#fff4c0" opacity="{random.uniform(.4, .9):.2f}"/>' for _ in range(40))
    # frog peeking up from behind a leaf, with a little torch
    b += '<ellipse cx="560" cy="1046" rx="200" ry="24" fill="#000" opacity=".45" filter="url(#b12)"/>'
    b += '<ellipse cx="560" cy="900" rx="300" ry="200" fill="#ffc080" opacity=".25" filter="url(#b50)"/>'
    b += frog(560, 1010, 2.8, mouth='O', arms=('q-16 -6 -10 -34', 'q18 -6 12 -34'), look=(6, -3))
    b += leaf(180, 1090, 1.3, rot=-20, col='#4a2a3a', dark='#12060a', hi='#a86a7a', vein='#c88a9a')
    b += leaf(860, 1100, 1.0, rot=-160, col='#4a2a3a', dark='#12060a', hi='#a86a7a', vein='#c88a9a')
    b += '<rect width="1920" height="1080" fill="url(#vigC)"/>'
    lines = [('A CRADLE', 150, 'w'), ('FOR A', 104, 'w'), ('KILLER', 236, 'y')]
    return page('#2a1a44', svg(defs, b), lines, outline='#160818', left=70, top=44)


if __name__ == '__main__':
    for n, f in (('A', thumb_A), ('B', thumb_B), ('C', thumb_C)):
        open(os.path.join(HERE, f'{n}.html'), 'w').write(f())
    print('ok')
