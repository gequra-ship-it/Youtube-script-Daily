# Shorts thumbnails (guideline 16-9, style B) for carnian-pluvial-rain-short1..5. Run: python3 videos/carnian-pluvial-rain/thumb/make_shorts.py
# Writes videos/carnian-pluvial-rain-shortN/thumb/A.html (+ common.css, Fredoka) ; render: SLUG=carnian-pluvial-rain-shortN python3 tools/build/thumb_shot.py
# Long thumbnails used: lamppost dinosaur (A), red desert / gray swamp + mud-stuck predator (B), erupting ocean volcano cone (C) -> not repeated.
# 1 THE OCEAN KETTLE      short1 S07 "Picture the whole ocean as one enormous kettle that had just been switched on. More vapor rose, more cloud formed"
#                         -> night sea, glowing lava fissure line (flood basalt, S04) under a towering steam/cloud column; frog with thermometer (S06 warming).
# 2 CLUES IN AMBER        short2 S03 gray band inside red rock, S08 "some of the oldest amber known to hold trapped tiny animals ... Dolomites"
#                         -> cliff of red rock with a gray band; a glowing amber drop with a tiny insect in the gray band; geologist frog with lens.
# 3 THEIR FOOD SHRANK     short3 S01 "their food began to disappear", S04 "low-growing scrub ... began to shrink", S05 rhynchosaurs
#                         -> beaked rhynchosaur staring at one small glowing scrub plant under tall conifers in the rain; frog with an empty basket.
# 4 LEGS, LUNGS, LUCK?    short4 S04 upright legs, S05 one-way breathing (debated), S09 "Scientists suspect it was a lucky combination of traits"
#                         -> fox-sized early dinosaur running at night, legs glowing under the body, glowing lungs/air sacs and breath; jogging frog.
# 5 OVER 90% DINO TRACKS  short5 S01/S02 "more than ninety percent are dinosaur" (tracks, one Southern Alps study)
#                         -> stone slab: dim five-toed crocodile-line prints overtaken by glowing three-toed dinosaur trails; frog with a brush.
import os, sys, math, random, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, HERE); sys.path.insert(0, REPO + '/tools')
from ckit import *
from thumb_lib import vpage, vsvg, lin, rad, spark, fireflies, halo, darkband

W, H = 1080, 1920
VIG = rad('vig', 540, 960, 1250, [(0, '#000', 0), (.55, '#000', 0), (1, '#000', .72)])


def puffs(rnd, n, cx, cy, sx, sy, col, o0, o1, r0, r1, f=''):
    o = ''
    for _ in range(n):
        o += (f'<circle cx="{cx + rnd.uniform(-sx, sx):.0f}" cy="{cy + rnd.uniform(-sy, sy):.0f}" r="{rnd.uniform(r0, r1):.0f}" fill="{col}" '
              f'opacity="{rnd.uniform(o0, o1):.2f}"{f}/>')
    return o


def rock(x, y, rx, ry, col='#26303a', rim='#5a6a78'):
    return (f'<path d="M{x - rx} {y} Q{x - rx * .9} {y - ry} {x - rx * .2} {y - ry * 1.05} Q{x + rx * .6} {y - ry * 1.1} {x + rx} {y} Z" fill="{col}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M{x - rx * .7} {y - ry * .6} Q{x - rx * .3} {y - ry * 1.0} {x + rx * .3} {y - ry * .98}" fill="none" stroke="{rim}" stroke-width="5" opacity=".7" stroke-linecap="round"/>')


def out(slug, defs, body, lines, bg, outline='#050b18', top=880):
    d = f'{REPO}/videos/{slug}/thumb'; os.makedirs(d, exist_ok=True)
    for f in os.listdir(f'{REPO}/tools/assets/thumb_v'):
        shutil.copy(f'{REPO}/tools/assets/thumb_v/{f}', d)
    open(d + '/A.html', 'w').write(vpage(bg, vsvg(defs, body), lines, outline=outline, top=top))
    print('wrote', d + '/A.html')


# ====================================== 1: the ocean kettle ======================================
def make_1():
    rnd = random.Random(31); HZ = 780
    d = FILTERS + VIG
    d += lin('sky1', [(0, '#04060e'), (.5, '#140c18'), (.85, '#3a1810'), (1, '#6a2a10')])
    d += lin('sea1', [(0, '#3a1a10'), (.08, '#141a22'), (1, '#03070c')])
    d += halo('h1', 540, 700, 620, inner='#fff0c0', outer='#ff7a2a')
    d += rad('cl1', 540, 760, 900, [(0, '#ffb070', 1), (.35, '#a0503a', 1), (.7, '#3a2a3a', 1), (1, '#1a1826', 1)])
    b = f'<rect width="{W}" height="{HZ + 10}" fill="url(#sky1)"/>'
    for _ in range(70):
        b += f'<circle cx="{rnd.randint(0, W)}" cy="{rnd.randint(150, 600)}" r="{rnd.choice([1.2, 1.8, 2.4])}" fill="#ffeedd" opacity="{rnd.uniform(.2, .7):.2f}"/>'
    # far desert coast on the right getting rain curtains (rain reaching inland)
    b += f'<path d="M640 {HZ} Q760 {HZ - 34} 860 {HZ - 20} Q960 {HZ - 46} 1090 {HZ - 26} L1090 {HZ} Z" fill="#4a1c12"/>'
    b += f'<path d="M-10 {HZ} Q90 {HZ - 26} 200 {HZ - 14} Q300 {HZ - 30} 380 {HZ} Z" fill="#3a160e"/>'
    for k in range(26):
        x = 700 + k * 15 + rnd.randint(-6, 6)
        b += f'<path d="M{x} {300 + rnd.randint(0, 60)} l-60 {HZ - 330}" stroke="#a8b4c8" stroke-width="{rnd.choice([3, 5, 7])}" opacity="{rnd.uniform(.05, .14):.2f}"/>'
    for k in range(18):
        x = 60 + k * 16 + rnd.randint(-6, 6)
        b += f'<path d="M{x} {320 + rnd.randint(0, 60)} l-50 {HZ - 340}" stroke="#a8b4c8" stroke-width="{rnd.choice([3, 5, 7])}" opacity="{rnd.uniform(.04, .1):.2f}"/>'
    # cloud anvil + column (dark, underlit orange)
    b += f'<ellipse cx="540" cy="640" rx="760" ry="640" fill="url(#h1)" opacity=".75"/>'
    anv = ''
    anv += puffs(rnd, 34, 540, 260, 520, 70, '#2a2434', .9, 1, 70, 130)
    anv += puffs(rnd, 26, 540, 330, 430, 60, '#3a2c3a', .9, 1, 60, 110)
    for k in range(9):
        y = 700 - k * 50; sp = 120 + k * 22
        anv += puffs(rnd, 6, 540, y, sp, 20, '#4a3038', .9, 1, 60, 100)
    b += f'<g filter="url(#b3)">{anv}</g>'
    # underlight on the column and anvil belly
    lit = ''
    for k in range(9):
        y = 720 - k * 52; sp = 110 + k * 22
        lit += puffs(rnd, 5, 540, y + 20, sp, 16, '#ff9a4a', .25, .5 - k * .03, 40, 80)
    lit += puffs(rnd, 20, 540, 360, 420, 30, '#e07a4a', .15, .3, 50, 90)
    b += f'<g filter="url(#b12)">{lit}</g>'
    # top rim light
    b += puffs(rnd, 20, 540, 210, 470, 30, '#8a90b8', .1, .25, 40, 80, ' filter="url(#b12)"')
    # lightning in the anvil
    b += '<path d="M330 300 L372 360 L350 368 L398 440 L380 446 L420 520" fill="none" stroke="#fff6d0" stroke-width="12" opacity=".35" filter="url(#b6)"/>'
    b += '<path d="M330 300 L372 360 L350 368 L398 440 L380 446 L420 520" fill="none" stroke="#fffbea" stroke-width="4" stroke-linejoin="round"/>'
    b += '<path d="M770 260 L742 320 L764 324 L736 384" fill="none" stroke="#fffbea" stroke-width="3" opacity=".8" stroke-linejoin="round"/>'
    # steam plumes rising from the sea (the kettle)
    st = ''
    for x0 in (330, 420, 500, 580, 660, 750):
        for j in range(7):
            st += f'<circle cx="{x0 + rnd.randint(-30, 30) + j * 4}" cy="{HZ - 20 - j * 40}" r="{34 + j * 9}" fill="#ffe2c0" opacity="{.55 - j * .06:.2f}"/>'
    b += f'<g filter="url(#b6)">{st}</g>'
    # sea
    b += f'<rect y="{HZ}" width="{W}" height="{H - HZ}" fill="url(#sea1)"/>'
    # glowing lava fissure along the sea line + low fountains (flood basalt)
    fis = f'M200 {HZ + 18} Q300 {HZ + 6} 400 {HZ + 16} Q520 {HZ + 2} 640 {HZ + 14} Q760 {HZ + 4} 880 {HZ + 18}'
    b += f'<path d="{fis}" fill="none" stroke="#ff7a1a" stroke-width="44" opacity=".6" filter="url(#b12)"/>'
    b += f'<path d="{fis}" fill="none" stroke="#ffb040" stroke-width="12"/><path d="{fis}" fill="none" stroke="#fff3c0" stroke-width="4"/>'
    for k in range(16):
        x = 230 + k * 40 + rnd.randint(-10, 10); h = rnd.randint(20, 70)
        b += f'<path d="M{x - 10} {HZ + 14} Q{x} {HZ + 10 - h} {x + 10} {HZ + 14}Z" fill="#ffc050" opacity=".9"/>'
        b += f'<path d="M{x - 4} {HZ + 14} Q{x} {HZ + 14 - h * .7:.0f} {x + 4} {HZ + 14}Z" fill="#fff6d0"/>'
    # reflection streaks
    for _ in range(70):
        y = rnd.randint(HZ + 30, 1500); x = 540 + rnd.gauss(0, 120 + (y - HZ) * .25); w = rnd.randint(20, 60 + (y - HZ) // 10)
        b += f'<path d="M{x:.0f} {y} l{w} 0" stroke="{rnd.choice(["#ffb050", "#ff8a30", "#ffd890"])}" stroke-width="{2 + (y - HZ) / 300:.1f}" opacity="{rnd.uniform(.2, .55) * max(.2, 1 - (y - HZ) / 900):.2f}" stroke-linecap="round"/>'
    for _ in range(30):
        y = rnd.randint(HZ + 60, 1880); b += f'<path d="M{rnd.randint(-40, 1080)} {y} l{rnd.randint(30, 90)} 0" stroke="#6a8aa8" stroke-width="2" opacity=".18"/>'
    # embers
    b += fireflies(40, 300, 1800, col='#ffb060', core='#fff0c0', seed=3)
    for sx, sy, ss in ((150, 420, 22), (930, 520, 20), (860, 180, 16), (200, 640, 16)):
        b += spark(sx, sy, ss, col='#fff1d0')
    b += darkband(860, 1250, .45)
    # frog on a rock with a thermometer (warming)
    b += rock(290, 1760, 250, 120)
    b += '<ellipse cx="290" cy="1590" rx="230" ry="190" fill="#ffb060" opacity=".14" filter="url(#b24)"/>'
    therm = ('<g transform="translate(70 -54) rotate(14)"><rect x="-9" y="-78" width="18" height="78" rx="9" fill="#f4f6f8" stroke-width="3.2"/>'
             '<rect x="-3.5" y="-56" width="7" height="60" rx="3" fill="#e0453a" stroke="none"/><circle cx="0" cy="6" r="13" fill="#e0453a" stroke-width="3.2"/>'
             '<path d="M9 -60 h6 M9 -46 h6 M9 -32 h6 M9 -18 h6" stroke-width="2.4"/></g>')
    sweat = '<path d="M-44 -78 q-8 12 0 16 q8 -4 0 -16z" fill="#bfe6ff" stroke-width="2.4"/><path d="M50 -96 q-7 10 0 14 q7 -4 0 -14z" fill="#bfe6ff" stroke-width="2.2"/>'
    b += frog(290, 1660, 3.3, look=(3, -5), back=therm, front=sweat, armR='M38 -24 q20 -10 30 -36', armL='M-34 -22 q-14 6 -16 22')
    b += f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    out('carnian-pluvial-rain-short1', d, b, [('THE OCEAN', 150, 'w'), ('KETTLE', 230, 'y')], '#03070c', outline='#1a0804', top=880)


# ====================================== 2: clues in amber ======================================
def amber_drop(cx, cy, r, rnd):
    d = lin('am2', [(0, '#ffe07a'), (.45, '#f2a422'), (1, '#a8480c')])
    d += rad('amg', cx - r * .25, cy - r * .1, r * 1.3, [(0, '#fff4c0', .9), (.4, '#ffc040', .35), (1, '#ffc040', 0)])
    shape = (f'M{cx} {cy - r * 1.45:.0f} C{cx + r * .35:.0f} {cy - r * .9:.0f} {cx + r:.0f} {cy - r * .35:.0f} {cx + r:.0f} {cy + r * .2:.0f} '
             f'C{cx + r:.0f} {cy + r * .8:.0f} {cx + r * .5:.0f} {cy + r:.0f} {cx} {cy + r} C{cx - r * .5:.0f} {cy + r} {cx - r:.0f} {cy + r * .8:.0f} {cx - r:.0f} {cy + r * .2:.0f} '
             f'C{cx - r:.0f} {cy - r * .35:.0f} {cx - r * .35:.0f} {cy - r * .9:.0f} {cx} {cy - r * 1.45:.0f}Z')
    d += f'<clipPath id="amc"><path d="{shape}"/></clipPath>'
    o = f'<path d="{shape}" fill="url(#am2)" stroke="#3a1606" stroke-width="7"/>'
    o += f'<g clip-path="url(#amc)"><rect x="{cx - r * 2}" y="{cy - r * 2}" width="{r * 4}" height="{r * 4}" fill="url(#amg)"/>'
    # tiny bubbles
    for _ in range(14):
        o += f'<circle cx="{cx + rnd.uniform(-r * .8, r * .8):.0f}" cy="{cy + rnd.uniform(-r * .9, r * .8):.0f}" r="{rnd.choice([3, 4, 6])}" fill="none" stroke="#fff6d0" stroke-width="2" opacity=".55"/>'
    # tiny insect (small fly), slightly soft
    fx, fy = cx + 6, cy + 16
    fl = f'<g transform="translate({fx} {fy}) rotate(-18)" stroke="#2a1204" stroke-linecap="round">'
    fl += '<ellipse cx="-30" cy="-26" rx="44" ry="17" transform="rotate(-28 -30 -26)" fill="#fff8e0" fill-opacity=".45" stroke-width="2.4"/>'
    fl += '<ellipse cx="22" cy="-30" rx="44" ry="17" transform="rotate(30 22 -30)" fill="#fff8e0" fill-opacity=".45" stroke-width="2.4"/>'
    fl += '<path d="M-28 -32 q-14 -8 -40 -14 M22 -36 q16 -6 40 -12" stroke-width="1.6" fill="none" opacity=".7"/>'
    for sgn in (-1, 1):
        for k, (lx, ly) in enumerate(((22, 34), (30, 18), (26, 4))):
            fl += f'<path d="M{sgn * 6} {4 - k * 9} q{sgn * lx * .6:.0f} {ly * .2:.0f} {sgn * lx} {ly}" stroke-width="3" fill="none"/>'
    fl += '<ellipse cx="0" cy="18" rx="10" ry="26" fill="#3a1a08" stroke-width="2"/>'
    for k in range(4):
        fl += f'<path d="M-9 {10 + k * 9} q9 3 18 0" stroke="#7a3a10" stroke-width="2" fill="none"/>'
    fl += '<ellipse cx="0" cy="-6" rx="11" ry="12" fill="#4a2208" stroke-width="2"/>'
    fl += '<circle cx="0" cy="-22" r="9" fill="#4a2208" stroke-width="2"/><circle cx="-6" cy="-25" r="4.5" fill="#a02a10" stroke="none"/><circle cx="6" cy="-25" r="4.5" fill="#a02a10" stroke="none"/>'
    fl += '<path d="M-3 -30 q-8 -14 -16 -18 M3 -30 q8 -14 16 -18" stroke-width="2" fill="none"/></g>'
    o += f'<g opacity=".9">{fl}</g>'
    # glossy highlights
    o += f'<path d="M{cx - r * .62:.0f} {cy - r * .1:.0f} Q{cx - r * .55:.0f} {cy - r * .7:.0f} {cx - r * .12:.0f} {cy - r * 1.12:.0f}" stroke="#fffbea" stroke-width="16" fill="none" stroke-linecap="round" opacity=".75"/>'
    o += f'<ellipse cx="{cx + r * .45:.0f}" cy="{cy + r * .5:.0f}" rx="{r * .18:.0f}" ry="{r * .1:.0f}" fill="#fffbea" opacity=".45" transform="rotate(-40 {cx + r * .45:.0f} {cy + r * .5:.0f})"/>'
    o += '</g>'
    return d, o


def make_2():
    rnd = random.Random(42)
    G0, G1 = 400, 770          # gray band
    d = FILTERS + VIG
    d += lin('red2', [(0, '#7a2a18'), (1, '#4a160c')])
    d += lin('gry2', [(0, '#5a6268'), (.5, '#454c52'), (1, '#33393e')])
    d += rad('lit2', 540, 560, 760, [(0, '#ffcf70', .55), (.4, '#e09040', .2), (1, '#e09040', 0)])
    d += halo('h2', 540, 560, 420, inner='#fff3b0', outer='#ffb040')
    b = f'<rect width="{W}" height="{H}" fill="url(#red2)"/>'
    # red rock strata with cross-bedding
    y = 0; k = 0
    while y < H:
        h = rnd.randint(70, 150); col = rnd.choice(['#8a3420', '#7a2c1a', '#6a2414', '#9a4026', '#5e2012'])
        b += f'<path d="M-10 {y} Q300 {y + rnd.randint(-10, 10)} 540 {y + rnd.randint(-8, 8)} Q800 {y + rnd.randint(-10, 10)} 1090 {y} V{y + h} H-10Z" fill="{col}"/>'
        for j in range(4):
            x0 = rnd.randint(-100, 1000); b += f'<path d="M{x0} {y + h - 6} q{rnd.randint(80, 140)} {-h * .6:.0f} {rnd.randint(200, 320)} {-h + 10}" stroke="#3a0e06" stroke-width="2.4" fill="none" opacity=".35"/>'
        b += f'<path d="M-10 {y} Q540 {y + 6} 1090 {y}" stroke="#c86a44" stroke-width="3" opacity=".35" fill="none"/>'
        y += h; k += 1
    # gray band (wet layer)
    gb = f'M-10 {G0} Q260 {G0 - 18} 540 {G0 - 6} Q820 {G0 + 8} 1090 {G0 - 10} L1090 {G1 + 10} Q800 {G1 - 8} 540 {G1 + 6} Q260 {G1 + 16} -10 {G1}Z'
    b += f'<path d="{gb}" fill="url(#gry2)" stroke="#1a1e22" stroke-width="6"/>'
    d += f'<clipPath id="gbc"><path d="{gb}"/></clipPath>'
    g = ''
    for j in range(16):
        yy = G0 + 14 + j * 22 + rnd.randint(-4, 4)
        g += f'<path d="M-10 {yy} Q300 {yy + rnd.randint(-8, 8)} 540 {yy} T1090 {yy + rnd.randint(-6, 6)}" stroke="{rnd.choice(["#2a3034", "#6a7278"])}" stroke-width="{rnd.choice([2, 3, 4])}" fill="none" opacity=".55"/>'
    # river gravel
    for _ in range(40):
        gx, gy = rnd.randint(0, W), rnd.randint(G1 - 110, G1 - 10); r = rnd.randint(6, 16)
        g += f'<ellipse cx="{gx}" cy="{gy}" rx="{r}" ry="{r * .7:.0f}" fill="{rnd.choice(["#7a8288", "#8a8070", "#5a6066"])}" stroke="#1a1e22" stroke-width="2.4"/>'
    # dark plant fossils (fern pinnae + twigs)
    for (px, py, rot) in ((120, 470, -20), (900, 500, 25), (230, 650, 10), (830, 670, -15), (60, 600, 40)):
        g += f'<g transform="translate({px} {py}) rotate({rot})" opacity=".75"><path d="M-60 0 L60 0" stroke="#15191c" stroke-width="4"/>'
        for t in range(-5, 6):
            g += f'<ellipse cx="{t * 10}" cy="-9" rx="4" ry="9" fill="#15191c" transform="rotate(20 {t * 10} -9)"/><ellipse cx="{t * 10}" cy="9" rx="4" ry="9" fill="#15191c" transform="rotate(-20 {t * 10} 9)"/>'
        g += '</g>'
    # other small amber drops
    for (ax, ay, ar) in ((180, 560, 16), (950, 610, 12), (700, 720, 10), (360, 440, 9)):
        g += f'<ellipse cx="{ax}" cy="{ay}" rx="{ar}" ry="{ar * 1.2:.0f}" fill="#f2a422" stroke="#3a1606" stroke-width="3"/><ellipse cx="{ax}" cy="{ay}" rx="{ar * 2.5:.0f}" ry="{ar * 2.5:.0f}" fill="#ffc040" opacity=".25" filter="url(#b6)"/>'
    b += f'<g clip-path="url(#gbc)">{g}</g>'
    b += f'<path d="M-10 {G0} Q260 {G0 - 18} 540 {G0 - 6} Q820 {G0 + 8} 1090 {G0 - 10}" stroke="#c8d4dc" stroke-width="4" opacity=".55" fill="none"/>'
    # cracks in the cliff
    for _ in range(9):
        x = rnd.randint(0, W); y = rnd.randint(100, 1850)
        b += f'<path d="M{x} {y} l{rnd.randint(-20, 20)} {rnd.randint(30, 60)} l{rnd.randint(-20, 20)} {rnd.randint(30, 60)} l{rnd.randint(-20, 20)} {rnd.randint(20, 50)}" stroke="#2a0a04" stroke-width="3" fill="none" opacity=".6"/>'
    # amber light on the rock
    b += f'<rect width="{W}" height="{H}" fill="url(#lit2)"/>'
    b += f'<ellipse cx="540" cy="560" rx="440" ry="440" fill="url(#h2)"/>'
    # socket in the gray rock around the big drop
    b += '<ellipse cx="540" cy="600" rx="230" ry="240" fill="#1e2226" opacity=".55" filter="url(#b12)"/>'
    dd, drop = amber_drop(540, 600, 160, rnd); d += dd; b += drop
    for sx, sy, ss in ((330, 380, 26), (770, 420, 22), (760, 760, 18), (300, 740, 16), (560, 300, 18)):
        b += spark(sx, sy, ss, col='#fff6d0')
    b += fireflies(45, 260, 1820, col='#ffd070', core='#fff6d0', seed=8)
    b += darkband(860, 1250, .5)
    # geologist frog with a magnifying lens + hammer on a ledge
    b += '<path d="M560 1800 Q600 1700 760 1690 Q960 1684 1100 1700 L1100 1920 L560 1920Z" fill="#3a120a" stroke="#1a0604" stroke-width="5"/>'
    b += '<path d="M600 1760 Q640 1710 780 1702 Q960 1696 1100 1710" fill="none" stroke="#b05a3a" stroke-width="5" opacity=".6"/>'
    b += '<ellipse cx="830" cy="1560" rx="230" ry="190" fill="#ffc060" opacity=".13" filter="url(#b24)"/>'
    lens = ('<g transform="translate(-52 -64) rotate(-30)"><rect x="-5" y="0" width="10" height="44" rx="4" fill="#8a5a2e" stroke-width="3"/>'
            '<circle cx="0" cy="-20" r="22" fill="#cfefff" fill-opacity=".35" stroke-width="5"/><circle cx="0" cy="-20" r="22" fill="none" stroke="#e8c060" stroke-width="2.4"/>'
            '<path d="M-10 -30 q6 -6 14 -6" stroke="#fff" stroke-width="3" fill="none"/></g>')
    hat = ('<path d="M-30 -86 q34 -46 72 0z" fill="#e8b93a" stroke-width="3.4"/><path d="M-42 -84 q50 -14 96 0 q-50 10 -96 0z" fill="#d9a62a" stroke-width="3.4"/>'
           '<rect x="0" y="-112" width="12" height="10" rx="3" fill="#fff6d0" stroke-width="2"/>')
    hammer = '<g transform="translate(46 -8) rotate(20)"><rect x="-3" y="-4" width="7" height="40" rx="3" fill="#8a5a2e" stroke-width="2.6"/><rect x="-12" y="34" width="26" height="10" rx="3" fill="#8a96a0" stroke-width="2.6"/></g>'
    b += frog(830, 1700, 3.2, look=(-4, -5), back=hammer, front=lens, head=hat, armL='M-34 -24 q-14 -14 -16 -38', armR='M38 -22 q12 6 12 24')
    b += f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    out('carnian-pluvial-rain-short2', d, b, [('CLUES IN', 150, 'w'), ('AMBER', 240, 'y')], '#3a120a', outline='#1a0804', top=875)


# ====================================== 3: their food shrank ======================================
def rhyncho_head(x, y, ang, s, skin, dark, belly):
    g = f'<g transform="translate({x} {y}) rotate({ang}) scale({s})" stroke="{INK}" stroke-linejoin="round" stroke-linecap="round" stroke-width="{5 / s:.2f}">'
    # lower jaw
    g += f'<path d="M-6 26 C30 44 80 52 128 44 C136 46 138 54 130 58 C88 72 34 66 -4 52Z" fill="{belly}"/>'
    # skull: very wide at the back, short snout, hooked beak
    g += (f'<path d="M-14 -62 C20 -84 70 -80 104 -56 C126 -40 140 -12 150 18 C156 36 158 54 150 72 C146 80 138 78 136 68 C134 54 132 46 124 42 '
          f'C90 40 40 36 -8 30 C-26 10 -26 -38 -14 -62Z" fill="{skin}"/>')
    g += f'<path d="M150 18 C156 36 158 54 150 72 C146 80 138 78 136 68 C134 54 132 46 124 42 C134 34 144 26 150 18Z" fill="#e8dcb8"/>'
    g += f'<path d="M-6 -58 C30 -76 76 -70 104 -50" fill="none" stroke="#e6f0d0" stroke-width="{4 / s:.2f}" opacity=".6"/>'
    g += f'<path d="M20 -10 C50 -2 80 2 110 0" fill="none" stroke="{dark}" stroke-width="{3 / s:.2f}" opacity=".7"/>'
    g += f'<ellipse cx="112" cy="-8" rx="4" ry="3" fill="{INK}" stroke="none"/>'
    # sad eye with heavy brow
    g += f'<ellipse cx="54" cy="-30" rx="14" ry="13" fill="#f4e7b0" stroke-width="{3 / s:.2f}"/>'
    g += f'<circle cx="60" cy="-25" r="6.5" fill="{INK}" stroke="none"/><circle cx="62" cy="-27" r="2.2" fill="#fff" stroke="none"/>'
    g += f'<path d="M38 -44 C50 -48 62 -44 74 -36" fill="none" stroke-width="{6 / s:.2f}"/>'
    rnd = random.Random(2)
    for _ in range(18):
        g += f'<circle cx="{rnd.uniform(-10, 100):.0f}" cy="{rnd.uniform(-60, 20):.0f}" r="{rnd.uniform(1.5, 3):.1f}" fill="#000" opacity=".15" stroke="none"/>'
    return g + '</g>'


def make_3():
    rnd = random.Random(53); GY = 820
    d = FILTERS + VIG
    d += lin('sky3', [(0, '#060a12'), (.6, '#12222a'), (1, '#1e3a3a')])
    d += lin('gnd3', [(0, '#24302a'), (1, '#070c0a')])
    d += halo('h3', 860, 760, 300, inner='#fff3b0', outer='#9ff07a')
    d += rad('moon3', 300, 260, 600, [(0, '#e0f4ff', .6), (.3, '#9fc8e0', .2), (1, '#9fc8e0', 0)])
    b = f'<rect width="{W}" height="{H}" fill="url(#sky3)"/>'
    b += f'<rect width="{W}" height="{H}" fill="url(#moon3)"/><circle cx="300" cy="260" r="62" fill="#eef8ff" opacity=".85"/>'
    for _ in range(14):
        b += f'<ellipse cx="{rnd.randint(-60, 1140)}" cy="{rnd.randint(140, 360)}" rx="{rnd.randint(120, 240)}" ry="{rnd.randint(40, 80)}" fill="#0a1418" opacity="{rnd.uniform(.4, .8):.2f}"/>'
    # tall conifers (growing, crowding in)
    for k in range(9):
        x = -40 + k * 145 + rnd.randint(-30, 30)
        b += conifer(x, GY - 30, rnd.randint(420, 560), '#16302c', op=.8)
    b += f'<rect x="0" y="{GY - 200}" width="{W}" height="200" fill="#1e3a3a" opacity=".35" filter="url(#b24)"/>'
    for x, h in ((70, 780), (1010, 820), (250, 640), (700, 660)):
        b += conifer(x, GY + 20, h, '#0e2420', line='#06120e', lw=3, rim='#7ac0a8')
    b += f'<path d="M0 {GY} Q300 {GY - 16} 540 {GY - 4} Q800 {GY + 8} 1080 {GY - 6} V{H} H0Z" fill="url(#gnd3)"/>'
    for (cx, cy, rx, ry) in ((300, GY + 600, 260, 30), (820, GY + 520, 200, 22), (560, GY + 820, 300, 34)):
        b += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#2a4448" opacity=".7"/><ellipse cx="{cx}" cy="{cy - 3}" rx="{rx * .9:.0f}" ry="{ry * .5:.0f}" fill="none" stroke="#bfe6e0" stroke-width="2" opacity=".35"/>'
    # dead scrub stubs
    for (fx, fy, fs) in ((120, GY + 30, .9), (980, GY + 360, .8), (60, GY + 420, .7)):
        b += fern(fx, fy, fs, '#5a4a2a', dead=True)
    # the last small scrub plant, glowing
    b += f'<ellipse cx="860" cy="760" rx="300" ry="300" fill="url(#h3)"/>'
    b += '<ellipse cx="860" cy="826" rx="90" ry="12" fill="#000" opacity=".35" filter="url(#b6)"/>'
    b += fern(860, 822, .95, '#8ad06a', n=7, rim='#eaffc0')
    b += fern(860, 822, .6, '#b4e88a', n=5, rot=6)
    # rhynchosaur
    skin, dark, belly = '#8a8a5a', '#5e6040', '#cfc89a'
    spine = [(90, 700), (170, 708), (260, 698), (350, 668), (450, 640), (550, 632), (630, 640), (680, 652)]
    ws = [6, 28, 64, 140, 190, 184, 140, 108]
    A_, B_ = sides(spine, ws)
    r = ''
    r += tube([(560, 690), (600, 760), (586, 812)], [64, 46, 40], dark, lw=5)
    r += tube([(330, 690), (300, 760), (322, 812)], [74, 52, 44], dark, lw=5)
    r += tube(spine, ws, skin, lw=6)
    r += line_along(B_, 3, 7, belly, 22, .5)
    r += line_along(A_, 1, 8, '#e6f0d0', 7, .7)
    for _ in range(90):
        i = rnd.randint(2, 6); t = rnd.random()
        x = spine[i][0] + (spine[i + 1][0] - spine[i][0]) * t + rnd.randint(-30, 30); y = spine[i][1] + (spine[i + 1][1] - spine[i][1]) * t + rnd.randint(-40, 40)
        r += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.choice([3, 4, 5])}" fill="#2a2a18" opacity=".2"/>'
    for k in range(7):
        x = 300 + k * 50; r += f'<path d="M{x} {612 + abs(k - 3) * 6} q8 34 4 64" stroke="{dark}" stroke-width="7" fill="none" opacity=".5" stroke-linecap="round"/>'
    r += rhyncho_head(668, 640, 26, 1.25, skin, dark, belly)
    r += tube([(600, 690), (640, 760), (628, 818)], [74, 52, 44], skin, lw=6)
    r += tube([(370, 690), (340, 762), (360, 818)], [86, 60, 50], skin, lw=6)
    for fx in (628, 360):
        for k in range(4):
            r += f'<path d="M{fx - 18 + k * 12} 818 l{6 + k * 2} 10" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    r += '<path d="M600 670 q30 -18 60 -4 M352 668 q30 -20 64 -6" fill="none" stroke="#e6f0d0" stroke-width="6" opacity=".55" stroke-linecap="round"/>'
    b += '<ellipse cx="440" cy="828" rx="300" ry="26" fill="#000" opacity=".35" filter="url(#b6)"/>'
    b += r
    # rain
    b += rain(rnd, 260, 0, 1120, 120, 1880, ang=10, lmin=40, lmax=90, col='#cfe6f0', omin=.1, omax=.35)
    b += splashes(rnd, 20, 40, 1040, GY + 20, 1860)
    b += fireflies(26, 300, 1800, col='#d8ffb0', core='#f4ffe0', seed=5)
    for sx, sy, ss in ((900, 640, 20), (760, 700, 14), (980, 760, 16)):
        b += spark(sx, sy, ss, col='#f4ffe0')
    b += darkband(860, 1250, .5)
    # frog with an empty basket
    b += '<ellipse cx="800" cy="1764" rx="170" ry="22" fill="#000" opacity=".35" filter="url(#b6)"/>'
    leaf = '<g transform="translate(-6 -96) scale(.7)"><path d="M0 0 C-50 -40 -80 -10 -90 20 C-50 8 -20 10 0 0Z M0 0 C50 -40 80 -10 90 20 C50 8 20 10 0 0Z" fill="#4f8a3e" stroke-width="3"/><path d="M0 0 L0 30" stroke-width="3"/></g>'
    basket = ('<g transform="translate(4 16) scale(.8)"><path d="M-46 -30 L46 -30 L36 6 L-36 6Z" fill="#c89048" stroke-width="3.2"/>'
              '<path d="M-42 -18 L42 -18 M-38 -6 L38 -6 M-20 -30 L-18 6 M0 -30 L0 6 M20 -30 L18 6" stroke="#7a5020" stroke-width="2.2"/>'
              '<path d="M-40 -30 Q0 -76 40 -30" fill="none" stroke-width="5"/><path d="M-40 -30 Q0 -76 40 -30" fill="none" stroke="#c89048" stroke-width="2.4"/></g>')
    sweat = '<path d="M-44 -76 q-8 12 0 16 q8 -4 0 -16z" fill="#bfe6ff" stroke-width="2.4"/>'
    b += frog(800, 1760, 3.2, look=(-5, -3), mouth='o', head=leaf, front=basket + sweat, armL='M-34 -22 q-4 10 4 22', armR='M38 -22 q4 10 -4 22')
    b += f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    out('carnian-pluvial-rain-short3', d, b, [('THEIR FOOD', 150, 'w'), ('SHRANK', 230, 'y')], '#060a12', top=880)


# ====================================== 4: legs, lungs, luck? ======================================
def make_4():
    rnd = random.Random(64); GY = 820
    d = FILTERS + VIG
    d += lin('sky4', [(0, '#050818'), (.6, '#0e1a3a'), (1, '#1a3050')])
    d += lin('gnd4', [(0, '#1a2a2e'), (1, '#05090c')])
    d += halo('h4', 540, 560, 560, inner='#fff3b0', outer='#7ff5d8')
    d += rad('moon4', 880, 230, 500, [(0, '#e8f4ff', .6), (.3, '#a8c8ff', .2), (1, '#a8c8ff', 0)])
    b = f'<rect width="{W}" height="{H}" fill="url(#sky4)"/>'
    for _ in range(80):
        b += f'<circle cx="{rnd.randint(0, W)}" cy="{rnd.randint(140, 700)}" r="{rnd.choice([1.2, 1.8, 2.4])}" fill="#eaf4ff" opacity="{rnd.uniform(.2, .8):.2f}"/>'
    b += f'<rect width="{W}" height="{H}" fill="url(#moon4)"/><circle cx="880" cy="230" r="58" fill="#f4faff" opacity=".9"/>'
    for k in range(10):
        b += conifer(-20 + k * 120 + rnd.randint(-30, 30), GY - 40, rnd.randint(220, 320), '#122436', op=.85)
    b += f'<rect x="0" y="{GY - 140}" width="{W}" height="150" fill="#1a3050" opacity=".4" filter="url(#b24)"/>'
    b += f'<path d="M0 {GY} Q300 {GY - 14} 540 {GY - 2} Q800 {GY + 10} 1080 {GY - 4} V{H} H0Z" fill="url(#gnd4)"/>'
    # river on the floodplain with moon glint
    b += f'<path d="M-10 {GY + 360} Q300 {GY + 300} 600 {GY + 380} Q860 {GY + 440} 1090 {GY + 400} L1090 {GY + 520} Q820 {GY + 560} 560 {GY + 500} Q260 {GY + 430} -10 {GY + 500}Z" fill="#20405a" opacity=".85"/>'
    for _ in range(26):
        y = rnd.randint(GY + 340, GY + 520); b += f'<path d="M{rnd.randint(0, 1000)} {y} l{rnd.randint(30, 80)} 0" stroke="#bfe0ff" stroke-width="2" opacity=".3"/>'
    for (fx, fy, fs) in ((90, GY + 40, 1.0), (1010, GY + 30, .9), (980, GY + 640, .9)):
        b += fern(fx, fy, fs, '#2e5a3a', rim='#9fe0b0')
    b += rain(rnd, 180, 0, 1120, 120, 1880, ang=12, lmin=40, lmax=90, col='#cfe0ff', omin=.08, omax=.28)
    # halo + dinosaur (Eoraptor-like, fox-sized) built in long-B coordinates then scaled
    b += f'<ellipse cx="540" cy="580" rx="600" ry="520" fill="url(#h4)"/>'
    k_, X0 = 1.75, 1330
    tr = f'translate({110 - X0 * k_:.0f} {826 - 822 * k_:.0f}) scale({k_})'   # tail tip -> x 110, feet (y 822) -> ground 826
    s = 2.3
    spine = [(1330, 612), (1400, 640), (1470, 660), (1540, 668), (1600, 660), (1648, 640), (1680, 606), (1700, 572), (1716, 548)]
    ws = [3, 18, 36, 64, 86, 80, 52, 38, 33]
    far_leg = ((1545, 680), (1508, 742), (1488, 800), (1462, 818), 1)
    near_leg = ((1565, 676), (1622, 742), (1600, 812), (1628, 820), 1)
    far_arm = ((1652, 660), (1690, 680), (1726, 668))
    near_arm = ((1660, 668), (1704, 694), (1744, 680))
    # glow behind the upright legs
    gl = ''
    for (h, kn, a, f, _) in (far_leg, near_leg):
        gl += f'<path d="M{h[0]} {h[1]} L{kn[0]} {kn[1]} L{a[0]} {a[1]} L{f[0]} {f[1]}" fill="none" stroke="#ffd860" stroke-width="40" stroke-linejoin="round" stroke-linecap="round" opacity=".55" filter="url(#b12)"/>'
    dd, body = dino(spine, ws, None, (far_leg, near_leg), (far_arm, near_arm), s, mouth='open', idp='d4', head_ang=-14, head_s=2.2,
                    skin='#e08a3a', dark='#a85e26', rim='#fff0c0')
    d += dd
    # legs drawn bright on top: a gold neon line along the bones
    neon = ''
    for (h, kn, a, f, _) in (near_leg,):
        pth = f'M{h[0]} {h[1]} L{kn[0]} {kn[1]} L{a[0]} {a[1]} L{f[0]} {f[1]}'
        neon += f'<path d="{pth}" fill="none" stroke="#fff3b0" stroke-width="5" stroke-linejoin="round" stroke-linecap="round" opacity=".9"/>'
        neon += f'<circle cx="{h[0]}" cy="{h[1]}" r="9" fill="#fff8d0" stroke="#ffb030" stroke-width="3"/>'
    # lungs + air sacs (one-way airflow, x-ray glow)
    lu = '<g opacity=".95">'
    lu += '<ellipse cx="1606" cy="650" rx="40" ry="20" fill="#7ff5d8" opacity=".35" filter="url(#b6)"/>'
    lu += '<ellipse cx="1610" cy="648" rx="26" ry="12" fill="#bffff0" opacity=".85" stroke="#2a8a7a" stroke-width="2"/>'
    for (ax, ay, rx, ry) in ((1570, 662, 14, 9), (1648, 642, 10, 8), (1548, 668, 9, 6)):
        lu += f'<ellipse cx="{ax}" cy="{ay}" rx="{rx}" ry="{ry}" fill="#9ff0ff" opacity=".7" stroke="#2a8a7a" stroke-width="1.6"/>'
    lu += '<path d="M1584 652 q26 -14 44 -4" fill="none" stroke="#ffffff" stroke-width="2.6" stroke-linecap="round"/><path d="M1624 644 l6 4 l-7 3" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/>'
    lu += '<path d="M1700 584 C1680 610 1660 630 1640 640" fill="none" stroke="#bffff0" stroke-width="3" opacity=".8" stroke-dasharray="6 5"/></g>'
    # breath puff from the mouth
    br = ''
    for j, (bx, by, br_) in enumerate(((1800, 545, 10), (1822, 538, 14), (1848, 530, 18), (1876, 524, 22))):
        br += f'<circle cx="{bx}" cy="{by}" r="{br_}" fill="#bffff0" opacity="{.5 - j * .08:.2f}" filter="url(#b3)"/>'
    b += f'<g transform="{tr}">{gl}{body}{lu}{neon}{br}</g>'
    # footfall splashes
    b += splashes(rnd, 5, 430, 600, 806, 830, col='#ffffff', op=.9)
    b += '<ellipse cx="520" cy="826" rx="170" ry="18" fill="#000" opacity=".35" filter="url(#b6)"/>'
    for sx, sy, ss in ((130, 420, 22), (960, 560, 18), (520, 340, 16), (820, 420, 14), (270, 740, 16)):
        b += spark(sx, sy, ss, col='#fffbe0')
    b += fireflies(40, 300, 1820, seed=12)
    b += darkband(860, 1250, .5)
    # jogging frog with a headband and stopwatch
    b += '<ellipse cx="290" cy="1760" rx="170" ry="22" fill="#000" opacity=".35" filter="url(#b6)"/>'
    b += '<ellipse cx="290" cy="1590" rx="220" ry="190" fill="#7ff5d8" opacity=".12" filter="url(#b24)"/>'
    band = '<path d="M-30 -80 Q6 -92 44 -78 L44 -68 Q6 -82 -30 -70Z" fill="#e0453a" stroke-width="3"/><path d="M-30 -76 q-14 4 -22 18 M-30 -74 q-16 -2 -26 6" stroke="#e0453a" stroke-width="5" fill="none"/>'
    watch = ('<g transform="translate(64 -66)"><circle cx="0" cy="0" r="16" fill="#f4f6f8" stroke-width="3.2"/><rect x="-4" y="-24" width="8" height="7" rx="2" fill="#c0c8d0" stroke-width="2.4"/>'
             '<path d="M0 0 L0 -10 M0 0 L7 4" stroke-width="2.6"/></g>')
    b += frog(290, 1756, 3.2, look=(4, -4), legs=((-20, -6, -34, 2, -20), (20, -6, 30, 0, 10)), front=watch, head=band,
              armR='M38 -26 q18 -10 26 -30', armL='M-34 -22 q-16 -4 -22 -24')
    b += f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    out('carnian-pluvial-rain-short4', d, b, [('LEGS, LUNGS,', 125, 'w'), ('LUCK?', 250, 'y')], '#050818', top=885)


# ====================================== 5: over 90% dino tracks ======================================
def print3(x, y, s, ang, glow=True):
    """three-toed dinosaur footprint (toes up when ang=0), (x, y) heel-centre"""
    g = f'<g transform="translate({x:.0f} {y:.0f}) rotate({ang}) scale({s:.3f} {s * .55:.3f})">'
    toes = 'M0 0 C-14 -10 -40 -40 -58 -76 C-62 -86 -52 -92 -44 -84 C-28 -64 -14 -44 -4 -30 L-6 -96 C-8 -110 8 -110 6 -96 L4 -30 C14 -44 28 -64 44 -84 C52 -92 62 -86 58 -76 C40 -40 14 -10 0 0Z'
    pad = '<ellipse cx="0" cy="-14" rx="20" ry="20"/>'
    if glow:
        g += f'<path d="{toes}" fill="#ffd060" opacity=".6" filter="url(#b12)" transform="scale(1.15)"/>'
        g += f'<path d="{toes}" fill="#3a2a10" stroke="#ffd860" stroke-width="7"/><ellipse cx="0" cy="-14" rx="20" ry="20" fill="#3a2a10" stroke="#ffd860" stroke-width="7"/>'
        g += f'<path d="{toes}" fill="#ffcf50" opacity=".55"/><ellipse cx="0" cy="-14" rx="18" ry="18" fill="#ffcf50" opacity=".55"/>'
        g += '<path d="M-2 -20 L-2 -86 M-6 -30 L-44 -78 M2 -30 L42 -78" stroke="#fff6d0" stroke-width="5" stroke-linecap="round" opacity=".85"/>'
    else:
        g += f'<path d="{toes}" fill="#1e2226" opacity=".7"/>' + pad.replace('/>', ' fill="#1e2226" opacity=".7"/>')
    return g + '</g>'


def print5(x, y, s, ang):
    """five-toed crocodile-line track (Chirotherium-like 'hand' print), dim"""
    g = f'<g transform="translate({x:.0f} {y:.0f}) rotate({ang}) scale({s:.3f} {s * .55:.3f})" fill="#2a1e1a" stroke="#7a5a4a" stroke-width="4" opacity=".85">'
    g += '<path d="M-30 0 C-40 -30 -30 -56 0 -60 C30 -58 40 -30 30 0 C20 14 -20 14 -30 0Z"/>'
    for (tx, ty, a, L) in ((-34, -50, -40, 38), (-16, -66, -14, 50), (2, -70, 0, 56), (20, -64, 14, 48), (40, -24, 70, 40)):
        g += f'<ellipse cx="{tx}" cy="{ty - L * .4:.0f}" rx="9" ry="{L * .55:.0f}" transform="rotate({a} {tx} {ty})"/>'
    return g + '</g>'


def make_5():
    rnd = random.Random(75); HZ = 300
    d = FILTERS + VIG
    d += lin('sky5', [(0, '#040710'), (1, '#16202e')])
    d += lin('slab5', [(0, '#3a3e44'), (.4, '#4a4e54'), (1, '#24272b')])
    d += halo('h5', 540, 600, 520, inner='#fff3b0', outer='#ffb040')
    b = f'<rect width="{W}" height="{H}" fill="url(#sky5)"/>'
    for _ in range(60):
        b += f'<circle cx="{rnd.randint(0, W)}" cy="{rnd.randint(140, HZ)}" r="{rnd.choice([1.2, 1.8])}" fill="#eaf4ff" opacity="{rnd.uniform(.3, .8):.2f}"/>'
    # Alpine peaks
    b += f'<path d="M-10 {HZ + 20} L90 {HZ - 120} L170 {HZ - 40} L280 {HZ - 190} L380 {HZ - 60} L470 {HZ - 140} L590 {HZ - 20} L700 {HZ - 170} L820 {HZ - 50} L940 {HZ - 150} L1090 {HZ - 10} L1090 {HZ + 40} L-10 {HZ + 40}Z" fill="#141c28"/>'
    b += f'<path d="M280 {HZ - 190} L310 {HZ - 150} L296 {HZ - 140} L270 {HZ - 160}Z M700 {HZ - 170} L730 {HZ - 130} L700 {HZ - 128} L684 {HZ - 140}Z M940 {HZ - 150} L966 {HZ - 116} L944 {HZ - 112}Z" fill="#c8d8e8" opacity=".6"/>'
    # tilted bedding-plane slab
    slab = f'M-10 {HZ + 30} L1090 {HZ + 10} L1090 {H} L-10 {H}Z'
    b += f'<path d="{slab}" fill="url(#slab5)" stroke="#0e1014" stroke-width="5"/>'
    b += f'<path d="M-10 {HZ + 30} L1090 {HZ + 10}" stroke="#a8b4c0" stroke-width="5" opacity=".6"/>'
    # ripple marks and cracks
    for k in range(26):
        y = HZ + 60 + k * (k + 8) * 1.9
        if y > H: break
        b += f'<path d="M-10 {y:.0f} Q270 {y - 8:.0f} 540 {y:.0f} T1090 {y:.0f}" stroke="#1c1f23" stroke-width="{1.5 + k * .15:.1f}" fill="none" opacity=".45"/>'
    for _ in range(14):
        x = rnd.randint(0, W); y = rnd.randint(HZ + 60, H)
        b += f'<path d="M{x} {y} l{rnd.randint(-40, 40)} {rnd.randint(20, 50)} l{rnd.randint(-40, 40)} {rnd.randint(20, 60)}" stroke="#14171a" stroke-width="3" fill="none" opacity=".55"/>'
    sc = lambda y: .35 + (y - HZ) / 1400 * 1.3      # perspective scale
    # older five-toed trail coming up from the lower left and fading out
    for j, (x, y) in enumerate(((150, 1840), (250, 1700), (190, 1560), (300, 1430), (250, 1300), (340, 1180), (300, 1060), (380, 950), (350, 860), (420, 770))):
        if 860 <= y <= 1250: continue
        b += f'<g opacity="{max(.25, 1 - j * .07):.2f}">{print5(x, y, sc(y) * 1.05, 8)}</g>'
    for (x, y) in ((880, 1820), (940, 1640), (760, 1500), (980, 1340), (120, 640), (880, 470)):
        if 860 <= y <= 1250: continue
        b += f'<g opacity=".7">{print5(x, y, sc(y) * .95, rnd.randint(-20, 20))}</g>'
    # glowing three-toed trails overtaking (upper half = the later layer)
    b += f'<ellipse cx="540" cy="600" rx="620" ry="420" fill="url(#h5)" opacity=".85"/>'
    for (x0, y0, x1, y1, n) in ((250, 800, 560, 400, 5), (640, 810, 900, 400, 5)):
        for j in range(n):
            t = j / (n - 1); x = x0 + (x1 - x0) * t + (18 if j % 2 else -18); y = y0 + (y1 - y0) * t
            ang = math.degrees(math.atan2(x1 - x0, y0 - y1))
            b += print3(x, y, sc(y) * 1.9, ang)
    # a couple lower-half glowing prints (they keep coming)
    for (x, y) in ((470, 1400), (560, 1600)):
        b += print3(x, y, sc(y) * 1.3, 6)
    for sx, sy, ss in ((180, 480, 22), (900, 560, 20), (700, 330, 16), (420, 700, 14)):
        b += spark(sx, sy, ss, col='#fff6d0')
    b += fireflies(40, 320, 1820, col='#ffd070', core='#fff6d0', seed=21)
    b += darkband(840, 1270, .55)
    # frog paleontologist with a brush, kneeling bottom-right
    b += '<ellipse cx="840" cy="1768" rx="170" ry="22" fill="#000" opacity=".4" filter="url(#b6)"/>'
    b += '<ellipse cx="840" cy="1600" rx="220" ry="190" fill="#ffc060" opacity=".12" filter="url(#b24)"/>'
    hat = ('<ellipse cx="6" cy="-88" rx="58" ry="12" fill="#d8c08a" stroke-width="3.4"/><path d="M-30 -90 Q-28 -126 6 -128 Q40 -126 42 -90Z" fill="#e8d4a0" stroke-width="3.4"/>'
           '<path d="M-30 -96 L42 -96 L42 -90 L-30 -90Z" fill="#7a5a3a" stroke-width="2.2"/>')
    brush = ('<g transform="translate(-60 -10) rotate(-50)"><rect x="-4" y="-34" width="8" height="34" rx="3" fill="#a8743a" stroke-width="2.6"/>'
             '<path d="M-8 0 L8 0 L10 18 L-10 18Z" fill="#e8d8b0" stroke-width="2.6"/></g>')
    b += frog(840, 1764, 3.2, look=(-5, -3), head=hat, front=brush, armL='M-34 -20 q-16 2 -24 12', armR='M38 -22 q14 6 16 22')
    b += f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    out('carnian-pluvial-rain-short5', d, b, [('OVER', 110, 'w'), ('90%', 220, 'y'), ('DINO TRACKS', 120, 'w')], '#040710', top=855)


if __name__ == '__main__':
    for f in (make_1, make_2, make_3, make_4, make_5):
        f()
