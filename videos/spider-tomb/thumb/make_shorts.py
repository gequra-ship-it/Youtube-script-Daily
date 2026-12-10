# Shorts thumbnails (guideline 16-9, style B) for spider-tomb-short1..5. Run: python3 videos/spider-tomb/thumb/make_shorts.py
# writes videos/spider-tomb-shortN/thumb/A.html (+ common.css, Fredoka-700.woff2 from tools/assets/thumb_v)
# 1 ONE STING, ONE EGG     wasp stings the spider at the hub, one glowing egg on its abdomen (short1 S06 "One wasp, one sting, one egg")
# 2 TWO ANIMALS, ONE BODY  close-up: the pale larva riding on the spider's abdomen (short2 S02 "two animals share one body")
# 3 NO STICKY SILK         first light: the old beaded spiral falls away, a few thick plain lines hold the spider (short3 S03 "thick, non-sticky silk")
# 4 NOBODY KNOWS HOW       neon nerves of the spider, chemical chains from the larva fading out before the brain (short4 S01 "The part nobody has solved is how")
# 5 TWO MORE HIJACKERS     Gibellula-covered spider under a leaf shedding spores + a mermithid worm in a pool (short5 S01 "not the only mind hijacker", worm + fungus)
import os, sys, math, random, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '../../..'))
sys.path.insert(0, HERE); sys.path.insert(0, REPO + '/tools')
from thumb_lib import vpage, vsvg, lin, rad, spark, fireflies, halo, darkband
from spider_lib import *
W, H = 1080, 1920
VIG = rad('vig', 540, 960, 1250, [(0, '#000', 0), (.55, '#000', 0), (1, '#000', .72)])


def write(n, defs, body, lines, bg, outline='#04101a', top=880):
    d = f'{REPO}/videos/spider-tomb-short{n}/thumb'; os.makedirs(d, exist_ok=True)
    for f in ('common.css', 'Fredoka-700.woff2'):
        shutil.copy(f'{REPO}/tools/assets/thumb_v/{f}', d)
    open(f'{d}/A.html', 'w').write(vpage(bg, vsvg(defs, body), lines, outline=outline, top=top))
    print('short', n, 'ok')


def orbweb(cx, cy, R, col='#dff6ff', op=.6, beads=True, n=16, turns=11, seed=1):
    rng = random.Random(seed)
    o = ''
    for k in range(n):
        a = k * 2 * math.pi / n
        o += f'<path d="M{cx},{cy} L{cx + R * math.cos(a):.0f},{cy + R * math.sin(a):.0f}" stroke="{col}" stroke-width="2.4" opacity="{op}"/>'
    pts = []
    for i in range(turns * n):
        a = i * 2 * math.pi / n; r = 40 + (R - 40) * i / (turns * n)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    o += '<path d="M' + ' L'.join(f'{a:.0f},{b:.0f}' for a, b in pts) + f'" fill="none" stroke="{col}" stroke-width="1.8" opacity="{op * .9:.2f}"/>'
    if beads:
        for (a, b) in pts[::3]:
            o += f'<circle cx="{a:.0f}" cy="{b:.0f}" r="{rng.choice([2, 2.5, 3])}" fill="#fff" opacity="{op}"/>'
    return o


def forest_floor(y, col1, col2, seed=3):
    rng = random.Random(seed)
    o = f'<path d="M0,{y} C300,{y - 40} 700,{y + 30} 1080,{y - 20} L1080,1920 L0,1920Z" fill="{col1}"/>'
    for _ in range(14):
        o += leaf(rng.randint(-80, 1000), rng.randint(y + 20, 1900), rng.uniform(.6, 1.1), rot=rng.randint(-170, 10), col=col2, dark='#06120a', hi='#3a6a4a', vein='#4a8a5a')
    return o


# ---------------- 1: one sting, one egg ----------------
def short1():
    random.seed(1)
    defs = FILTERS + VIG + lin('sky1', [(0, '#03100e'), (.5, '#0a2a26'), (1, '#04120e')])
    defs += halo('h1', 560, 600, 520, inner='#fff3c0', outer='#5ff0c8')
    b = f'<rect width="{W}" height="{H}" fill="url(#sky1)"/>'
    for x in (60, 190, 900, 1010):   # dark trunks
        b += f'<rect x="{x}" y="0" width="{random.randint(50, 90)}" height="{H}" fill="#020a08" opacity=".9"/>'
    b += f'<ellipse cx="560" cy="600" rx="560" ry="560" fill="url(#h1)"/>'
    b += orbweb(560, 600, 470, col='#e0fff4', op=.55, seed=2)
    for p in ((560, 130), (100, 600), (1020, 600), (560, 1080)):
        b += glowline([p, (560, 600)], w=3, col='#e8fff8', glow='#9ff5dc', gw=10, op=.6)
    b += spider(560, 640, 1.05, look=(-5, -5), face='o', rim='#cffff0', glow='#9ff5dc')
    # the egg on the abdomen
    b += '<ellipse cx="600" cy="760" rx="70" ry="70" fill="#fff3a8" opacity=".6" filter="url(#b12)"/>'
    b += '<ellipse cx="600" cy="760" rx="28" ry="18" fill="#fff6c0" stroke="#7a5a2a" stroke-width="4" transform="rotate(-30 600 760)"/><ellipse cx="592" cy="754" rx="9" ry="5" fill="#fff" transform="rotate(-30 592 754)"/>'
    # the wasp: head away, ovipositor touching the spider
    b += wasp(230, 300, 1.4, rot=10, wing=6)
    b += '<circle cx="555" cy="572" r="40" fill="#fff3a8" opacity=".55" filter="url(#b10)"/>'
    for x, y, r in ((860, 250, 26), (150, 820, 20), (900, 820, 22), (420, 160, 16)):
        b += spark(x, y, r, col='#fffbe0')
    b += fireflies(40, 120, 1850, col='#c8ffe0', core='#f4fff8', seed=4)
    b += forest_floor(1450, '#06180f', '#123a24')
    b += darkband(860, 1250, .55)
    hat = '<path d="M-30 -86 q34 -40 72 0z" fill="#c8a868" stroke-width="3.4"/><path d="M-48 -84 q54 -16 108 0 q-54 12 -108 0z" fill="#b89858" stroke-width="3.4"/><path d="M-28 -90 q34 -8 68 0" stroke="#6a4a2a" stroke-width="4" fill="none"/>'
    b += '<ellipse cx="250" cy="1730" rx="170" ry="22" fill="#000" opacity=".5" filter="url(#b12)"/>'
    b += frog(250, 1720, 3.0, mouth='O', arms=('q-18 -4 -14 -30', 'q18 -4 14 -30'), look=(5, -5), head=hat)
    b += f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    write(1, defs, b, [('ONE STING,', 150, 'w'), ('ONE EGG', 210, 'y')], '#03100e', outline='#020a08', top=890)


# ---------------- 2: two animals, one body ----------------
def short2():
    random.seed(2)
    defs = FILTERS + VIG + lin('bg2', [(0, '#020c10'), (.5, '#06303a'), (1, '#020a0c')])
    defs += halo('h2', 540, 560, 560, inner='#f4fff0', outer='#3ad8e0')
    b = f'<rect width="{W}" height="{H}" fill="url(#bg2)"/>'
    b += '<ellipse cx="540" cy="560" rx="600" ry="600" fill="url(#h2)"/>'
    for k in range(6):   # silk lines it rests on
        a = k * math.pi / 3 + .3
        b += glowline([(540, 520), (540 + 700 * math.cos(a), 520 + 700 * math.sin(a))], w=3, col='#e8ffff', glow='#7ff0f0', gw=10, op=.5)
    legs = [[(22, -26), (95, -120), (128, -205), (138, -262)], [(32, -10), (140, -80), (222, -96), (266, -66)],
            [(32, 10), (132, 46), (208, 90), (236, 130)], [(22, 28), (90, 110), (110, 190), (118, 236)]]
    DK = dict(SP, ab_hi='#b8a888', ab_mid='#6a5a46', ab_lo='#2e241a', folium='#1e160e', spot='#c89a4a')
    b += spider(540, 470, 1.32, legs=legs, P=DK, look=(5, 6), face='o', rim='#d8ffff', glow='#bff8f0', abd=1.05)
    # the larva riding on the abdomen (outside the body)
    b += larva(566, 616, 1.12, rot=-15, face='smile', glow='#fffbe0', arc=(210, -40))
    for x, y, r in ((200, 300, 24), (880, 260, 22), (900, 700, 18), (160, 720, 16), (700, 160, 14)):
        b += spark(x, y, r, col='#f4ffff')
    b += fireflies(50, 120, 1850, col='#bff8ff', core='#f4ffff', seed=5)
    b += forest_floor(1460, '#04161a', '#0e3a3a', seed=8)
    b += darkband(860, 1250, .55)
    glass = ('<g transform="translate(-58 -40)"><path d="M0,0 l-30 44" stroke-width="10"/><path d="M0,0 l-30 44" stroke="#8a5a2e" stroke-width="5"/>'
             '<circle cx="10" cy="-16" r="26" fill="#dff8ff" fill-opacity=".3" stroke-width="5"/><circle cx="10" cy="-16" r="21" fill="none" stroke="#c8a040" stroke-width="3"/></g>')
    b += '<ellipse cx="830" cy="1730" rx="170" ry="22" fill="#000" opacity=".5" filter="url(#b12)"/>'
    b += frog(830, 1720, 3.0, mouth='O', arms=('q-22 -14 -26 -40', 'q16 4 18 22'), look=(-5, -5), front=glass)
    b += f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    write(2, defs, b, [('TWO ANIMALS,', 116, 'w'), ('ONE BODY', 200, 'y')], '#020c10', outline='#020a0c', top=900)


# ---------------- 3: no sticky silk ----------------
def short3():
    random.seed(3)
    defs = FILTERS + VIG + lin('sky3', [(0, '#081028'), (.35, '#1a2a5a'), (.62, '#7a4a6a'), (.8, '#f0a060'), (1, '#ffd890')])
    defs += halo('h3', 540, 560, 520, inner='#fff8d8', outer='#ffc070')
    b = f'<rect width="{W}" height="{H}" fill="url(#sky3)"/>'
    b += ''.join(f'<circle cx="{random.randint(0, W)}" cy="{random.randint(0, 600)}" r="{random.choice([1.4, 2, 2.6])}" fill="#fff" opacity="{random.uniform(.3, .9):.2f}"/>' for _ in range(80))
    b += '<ellipse cx="540" cy="560" rx="560" ry="560" fill="url(#h3)"/>'
    # twigs as anchors
    b += twig('M-20,180 C120,220 220,260 300,330', w=22, col='#2a1a20', hi='#8a5a5a', ink='#0a0408')
    b += twig('M1100,140 C980,200 880,240 800,300', w=22, col='#2a1a20', hi='#8a5a5a', ink='#0a0408')
    b += twig('M-20,900 C100,860 200,830 280,800', w=20, col='#2a1a20', hi='#8a5a5a', ink='#0a0408')
    b += leaf(300, 330, .5, rot=40, col='#2a3a2a', dark='#081008', hi='#5a7a5a', vein='#7a9a7a')
    b += leaf(800, 300, .5, rot=150, col='#2a3a2a', dark='#081008', hi='#5a7a5a', vein='#7a9a7a')
    # the old sticky spiral falling away (beaded fragments)
    for k, (x0, y0, r, a0, a1, rot) in enumerate(((150, 560, 120, .2, 2.4, 20), (900, 720, 140, 3.4, 5.6, -30), (820, 470, 90, 1, 3, 10), (230, 700, 80, 4, 6, -10))):
        pts = [(x0 + r * math.cos(a0 + (a1 - a0) * t / 20), y0 + r * math.sin(a0 + (a1 - a0) * t / 20)) for t in range(21)]
        b += '<path d="M' + ' L'.join(f'{a:.0f},{c:.0f}' for a, c in pts) + '" fill="none" stroke="#e8d8ff" stroke-width="2" opacity=".5"/>'
        b += ''.join(f'<circle cx="{a:.0f}" cy="{c:.0f}" r="3" fill="#fff" opacity=".6"/>' for a, c in pts[::2])
    # few thick plain lines
    hub = (540, 560)
    for p in ((300, 330), (800, 300), (280, 800), (540, 80), (880, 860)):
        b += glowline([p, hub], w=11, col='#ffffff', glow='#ffe6a0', gw=34)
    b += glowline([(300, 330), (800, 300)], w=7, col='#fffaf0', glow='#ffe6a0', gw=24, curve=40)
    b += spider(540, 560, 1.05, look=(0, 4), face='tired', rim='#fff0c8', glow='#ffe8b0', lids=True, rot=4)
    b += larva(568, 676, .5, rot=-100, face='smile', glow='#fffbe0', arc=(200, 20))
    for x, y, r in ((170, 420, 20), (900, 560, 24), (700, 200, 18), (380, 860, 16)):
        b += spark(x, y, r, col='#fffbe8')
    b += fireflies(30, 120, 1850, col='#ffe8b0', core='#fffbe8', seed=6)
    b += '<path d="M0,1400 C200,1340 380,1380 560,1350 C760,1320 920,1370 1080,1340 L1080,1920 L0,1920Z" fill="#2a1a2a"/>'
    b += forest_floor(1500, '#140a14', '#3a2a2a', seed=9)
    b += darkband(860, 1250, .55)
    helmet = ('<path d="M-32 -82 q36 -48 76 0z" fill="#f2c040" stroke-width="3.4"/><path d="M-42 -82 q50 -10 96 0 l0 8 q-48 -8 -96 0z" fill="#e0a830" stroke-width="3"/>'
              '<path d="M6 -124 l0 40" stroke="#c88a1a" stroke-width="5"/>')
    b += '<ellipse cx="250" cy="1730" rx="170" ry="22" fill="#000" opacity=".5" filter="url(#b12)"/>'
    b += frog(250, 1720, 3.0, mouth='O', arms=('q-18 -4 -14 -30', 'q18 -4 14 -30'), look=(5, -5), head=helmet)
    b += f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    write(3, defs, b, [('NO STICKY', 170, 'w'), ('SILK', 250, 'y')], '#081028', outline='#0a0614', top=880)


# ---------------- 4: nobody knows how ----------------
def short4():
    random.seed(4)
    defs = FILTERS + VIG + lin('bg4', [(0, '#08021a'), (.5, '#1e0a3a'), (1, '#06020e')])
    defs += halo('h4', 540, 520, 520, inner='#f0d8ff', outer='#a040ff')
    b = f'<rect width="{W}" height="{H}" fill="url(#bg4)"/>'
    b += ''.join(f'<path d="M0,{y} L1080,{y}" stroke="#3a1a6a" stroke-width="1.5" opacity=".5"/>' for y in range(0, 1920, 60))
    b += ''.join(f'<path d="M{x},0 L{x},1920" stroke="#3a1a6a" stroke-width="1.5" opacity=".5"/>' for x in range(0, 1080, 60))
    b += '<ellipse cx="540" cy="520" rx="560" ry="560" fill="url(#h4)" opacity=".7"/>'
    DARK = dict(SP, leg='#2a1a40', leg_hi='#6a4a9a', band='#140a24', ceph='#2a1a44', ceph_hi='#5a3a8a', ab_hi='#5a4a7a', ab_mid='#3a2a5a', ab_lo='#1a1030', folium='#120a20', spot='#8a5ad0')
    S = 1.25; cx, cy = 540, 430
    b += spider(cx, cy, S, P=DARK, look=(0, -4), face='o', rim='#d8a8ff')
    # neon nervous system: brain (ganglion) + nerves into each leg
    nerve = ''
    for l in LEGS:
        for sg in (1, -1):
            d = 'M' + ' L'.join(f'{cx + sg * S * a:.0f},{cy + S * b_:.0f}' for a, b_ in [(0, 0)] + l)
            nerve += f'<path d="{d}" fill="none" stroke="#5ff0ff" stroke-width="14" opacity=".35" filter="url(#b6)"/><path d="{d}" fill="none" stroke="#bffaff" stroke-width="3.2"/>'
    b += nerve
    b += f'<path d="M{cx},{cy} L{cx},{cy + 160 * S:.0f}" stroke="#5ff0ff" stroke-width="14" opacity=".35" filter="url(#b6)"/><path d="M{cx},{cy} L{cx},{cy + 160 * S:.0f}" stroke="#bffaff" stroke-width="3.2"/>'
    b += f'<ellipse cx="{cx}" cy="{cy - 6}" rx="44" ry="36" fill="#5ff0ff" opacity=".6" filter="url(#b12)"/><ellipse cx="{cx}" cy="{cy - 6}" rx="26" ry="20" fill="#e8ffff" stroke="#5ff0ff" stroke-width="3"/>'
    # larva on the abdomen sending chemical chains (that stop short of the brain)
    lx, ly = 560, 640
    b += larva(lx, ly, .8, rot=-15, face='o', glow='#ff8af0', arc=(210, -40))
    for k, (ex, ey) in enumerate(((330, 300), (760, 290), (540, 220))):
        for t in range(1, 6):
            px = lx + (ex - lx) * t / 6 + 30 * math.sin(t * 1.4 + k); py = ly - 40 + (ey - ly + 40) * t / 6
            op = 1 - t * .15
            hexp = ' '.join(f'{px + 16 * math.cos(a * math.pi / 3):.0f},{py + 16 * math.sin(a * math.pi / 3):.0f}' for a in range(6))
            b += f'<polygon points="{hexp}" fill="#ff8af0" fill-opacity="{op * .25:.2f}" stroke="#ffc8f8" stroke-width="3.5" opacity="{op:.2f}"/>'
            b += f'<circle cx="{px:.0f}" cy="{py:.0f}" r="26" fill="#ff8af0" opacity="{op * .25:.2f}" filter="url(#b10)"/>'
    for x, y, r in ((160, 240, 20), (920, 300, 22), (900, 760, 18), (170, 760, 16)):
        b += spark(x, y, r, col='#f4e0ff')
    b += fireflies(40, 120, 1850, col='#e0b0ff', core='#fbf0ff', seed=7)
    b += darkband(860, 1250, .6)
    # lab bench + frog in goggles and lab coat
    b += '<rect x="0" y="1560" width="1080" height="360" fill="#1a0e2a"/><rect x="0" y="1560" width="1080" height="14" fill="#5a3a8a"/>'
    b += '<g transform="translate(220 1560)"><path d="M-30,0 l0,-60 l-40,-110 l0,-20 l140,0 l0,20 l-40,110 l0,60z" fill="#3a1a5a" opacity=".6" stroke="#c8a8ff" stroke-width="5"/><path d="M-60,-40 l120,0 l14,40 l-148,0z" fill="#ff8af0" opacity=".6"/></g>'
    coat = '<path d="M-36 -4 q-2 -24 4 -30 q36 -8 74 0 q6 8 4 30 q-40 10 -82 0z" fill="#f4f0fa" stroke-width="3.4"/><path d="M0 -34 l4 30" stroke-width="2.6"/>'
    gog = '<path d="M-28 -84 q36 -10 70 0" fill="none" stroke="#5a3a8a" stroke-width="6"/><circle cx="-14" cy="-90" r="10" fill="#8ae0ff" stroke-width="3"/><circle cx="26" cy="-90" r="10" fill="#8ae0ff" stroke-width="3"/>'
    b += frog(830, 1720, 3.0, mouth='O', arms=('q-18 -4 -14 -30', 'q20 -10 18 -34'), look=(-5, -5), torso=coat, head=gog)
    b += f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    write(4, defs, b, [('NOBODY KNOWS', 124, 'w'), ('HOW', 280, 'y')], '#08021a', outline='#06020e', top=880)


# ---------------- 5: two more hijackers ----------------
def short5():
    random.seed(5)
    defs = FILTERS + VIG + lin('bg5', [(0, '#020a06'), (.5, '#0a2a1a'), (1, '#020806')])
    defs += halo('h5', 540, 480, 520, inner='#ffffff', outer='#7ff5b8')
    defs += lin('pool5', [(0, '#1a8a8a'), (1, '#04201e')])
    b = f'<rect width="{W}" height="{H}" fill="url(#bg5)"/>'
    b += '<ellipse cx="540" cy="460" rx="560" ry="520" fill="url(#h5)" opacity=".85"/>'
    # leaf from below, filling the top
    b += '<path d="M-60,120 C200,-40 880,-40 1140,140 C900,300 200,300 -60,120Z" fill="#2a6a3a" stroke="#08200e" stroke-width="7"/>'
    b += '<path d="M-60,120 C300,160 800,160 1140,140" stroke="#8ad89a" stroke-width="6" fill="none" opacity=".8"/>'
    b += ''.join(f'<path d="M{x},150 q40 50 110 70 M{x},150 q40 -50 110 -80" stroke="#6ab87a" stroke-width="3" fill="none" opacity=".6"/>' for x in range(40, 1000, 140))
    # fungus-covered spider clamped under the leaf
    FUZ = dict(SP, leg='#e8f0e8', leg_hi='#ffffff', band='#c8d8c8', ceph='#dce8dc', ceph_hi='#ffffff', ab_hi='#ffffff', ab_mid='#e4eee4', ab_lo='#a8bca8', folium='#c8d8c8', spot='#ffffff')
    legs = [[(22, -26), (90, -120), (150, -170), (210, -200)], [(32, -10), (150, -90), (240, -120), (300, -140)],
            [(32, 10), (150, -20), (250, -50), (320, -80)], [(22, 28), (120, 60), (220, 40), (300, 0)]]
    sp = spider(540, 470, 1.05, rot=180, legs=legs, P=FUZ, face=None, rim='#ffffff', lids=True)
    b += f'<g filter="url(#b2)">{sp}</g>'
    rng = random.Random(9)
    fuzz = ''.join(f'<circle cx="{540 + rng.gauss(0, 60):.0f}" cy="{430 + rng.gauss(0, 80):.0f}" r="{rng.choice([8, 12, 16])}" fill="#ffffff" opacity=".7"/>' for _ in range(90))
    b += f'<g filter="url(#b3)">{fuzz}</g>'
    for k in range(9):   # powdery stalks hanging down
        x = 440 + k * 26 + rng.randint(-10, 10); L = rng.randint(80, 200)
        b += f'<path d="M{x},440 q{rng.randint(-20, 20)} {L / 2:.0f} {rng.randint(-30, 30)} {L}" stroke="#ffffff" stroke-width="7" fill="none" stroke-linecap="round"/>'
        b += f'<circle cx="{x}" cy="{440 + L}" r="11" fill="#ffffff"/><circle cx="{x}" cy="{440 + L}" r="26" fill="#d8ffe8" opacity=".5" filter="url(#b10)"/>'
    # falling spores
    for _ in range(60):
        x, y = rng.randint(300, 780), rng.randint(560, 840)
        b += f'<circle cx="{x}" cy="{y}" r="{rng.choice([3, 4, 5])}" fill="#f4fff8" opacity="{rng.uniform(.5, 1):.2f}"/>'
    b += fireflies(30, 120, 1850, col='#c8ffd8', core='#f4fff8', seed=10)
    # pool with a mermithid worm
    b += '<ellipse cx="500" cy="1430" rx="560" ry="150" fill="url(#pool5)" stroke="#9ff5e0" stroke-width="4"/>'
    b += '<ellipse cx="500" cy="1430" rx="440" ry="120" fill="#7ff5e0" opacity=".25" filter="url(#b24)"/>'
    worm = 'M150,1440 C220,1370 300,1500 380,1430 C460,1360 520,1490 600,1420 C680,1360 740,1480 820,1410 C860,1380 900,1400 910,1420'
    b += f'<path d="{worm}" fill="none" stroke="#ffd0a0" stroke-width="30" opacity=".35" filter="url(#b10)"/>'
    b += f'<path d="{worm}" fill="none" stroke="#3a1a10" stroke-width="16" stroke-linecap="round"/><path d="{worm}" fill="none" stroke="#f2c8a0" stroke-width="10" stroke-linecap="round"/>'
    b += f'<path d="{worm}" fill="none" stroke="#fff4e0" stroke-width="3" stroke-linecap="round" transform="translate(-2 -3)"/>'
    for r in (40, 80):
        b += f'<ellipse cx="910" cy="1424" rx="{r}" ry="{r * .3:.0f}" fill="none" stroke="#e8fff8" stroke-width="3" opacity=".6"/>'
    b += forest_floor(1580, '#04140a', '#123a20', seed=11)
    b += darkband(860, 1250, .55)
    hood = ('<path d="M-30 -86 q36 -44 74 0z" fill="#e8b830" stroke-width="3.4"/><path d="M-52 -84 q20 -8 58 -8 q38 0 58 8 q10 10 -6 16 q-52 -12 -104 0 q-14 -6 -6 -16z" fill="#f2c840" stroke-width="3.4"/>')
    coat = '<path d="M-36 -4 q-2 -24 4 -30 q36 -8 74 0 q6 8 4 30 q-40 10 -82 0z" fill="#e8b830" stroke-width="3.4"/>'
    b += '<ellipse cx="830" cy="1760" rx="170" ry="22" fill="#000" opacity=".5" filter="url(#b12)"/>'
    b += frog(830, 1750, 3.0, mouth='O', arms=('q-18 -4 -14 -30', 'q20 -4 14 -30'), look=(-5, -5), torso=coat, head=hood)
    b += f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    write(5, defs, b, [('TWO MORE', 160, 'w'), ('HIJACKERS', 170, 'y')], '#020a06', outline='#020806', top=890)


if __name__ == '__main__':
    for f in (short1, short2, short3, short4, short5):
        f()
