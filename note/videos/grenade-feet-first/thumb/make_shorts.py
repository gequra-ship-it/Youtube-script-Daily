# Shorts thumbnails (guideline 16-9, style B) for grenade-feet-first-short1..5 -> videos/<slug>-shortN/thumb/A.html.
# Reuses frog / helmet / grenade / shard from the long-form make.py in this folder (its source is run without the A/B/C writer at the end).
# 1 BOTH MARINES LIVED  - dusk rooftop, empty olive helmet + glowing ribbon medal (S01 "both of them lived", S05 Medal of Honor). Symbol only.
# 2 NO FIREBALL         - movie fireball (faded film frame) vs the real thing: sharp flash, small grey puff, steel shards (S01, S02, S08).
# 3 FEET FIRST          - grenade on flat ground, dashed fragment cone rising, a pair of sneakers with soles toward it (S01, S03, S04).
# 4 ONLY 26% FARTHER    - charge vs a charge twice as big, ripple domes only slightly bigger (S04 "about twenty-six percent").
# 5 GRENADE = POMEGRANATE - a cut-open pomegranate beside a pineapple grenade (S01, S02, S04).
# usage: python3 videos/grenade-feet-first/thumb/make_shorts.py ; then SLUG=grenade-feet-first-shortN python3 tools/build/thumb_shot.py
import os, sys, math, random, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(REPO, 'tools'))
from thumb_lib import vpage, vsvg, lin, rad, spark, fireflies, halo, darkband

_src = open(os.path.join(HERE, 'make.py'), encoding='utf-8').read()
_src = _src[:_src.index("\nfor n, f in (('A', thumb_a)")]
_ns = {'__file__': os.path.join(HERE, 'make.py')}
exec(compile(_src, 'grenade-feet-first/thumb/make.py', 'exec'), _ns)
frog, helmet, grenade, shard, FILTERS, INK, GREEN = (_ns[k] for k in ('frog', 'helmet', 'grenade', 'shard', 'FILTERS', 'INK', 'GREEN'))

VIG = '<rect width="1080" height="1920" fill="none" stroke="#000" stroke-width="220" opacity=".5" filter="url(#b50)"/>'


def stars(rng, n, y1, col='#e8f0ff'):
    return ''.join(f'<circle cx="{rng.randint(0, 1080)}" cy="{rng.randint(40, y1)}" r="{rng.choice([1.3, 2, 2.6])}" fill="{col}" opacity="{rng.uniform(.2, .8):.2f}"/>' for _ in range(n))


# ---------------------------------------------------------------- 1: BOTH MARINES LIVED
def medal(x, y, s):
    """ribbon medal: light-blue neck ribbon with white stars, gold five-point star with a green wreath. centre of the star at (x, y)."""
    o = f'<g transform="translate({x} {y}) scale({s})" stroke="#2a1a04" stroke-linejoin="round">'
    o += '<path d="M-70 -260 L-26 -40 L26 -40 L70 -260" fill="none" stroke="#2a3a5a" stroke-width="44"/><path d="M-70 -260 L-26 -40 L26 -40 L70 -260" fill="none" stroke="#7ab8ff" stroke-width="36"/>'
    o += '<rect x="-46" y="-78" width="92" height="40" rx="6" fill="#7ab8ff" stroke-width="4"/>'
    for (sx, sy) in ((-26, -64), (0, -52), (26, -64), (-14, -50), (14, -50)):
        o += spark(sx, sy, 6, '#ffffff', 1)
    o += '<rect x="-16" y="-40" width="32" height="18" rx="3" fill="#e0b040" stroke-width="3"/>'
    pts = ' '.join(f'{math.cos(math.radians(-90 + k * 36)) * (88 if k % 2 == 0 else 38):.1f},{40 + math.sin(math.radians(-90 + k * 36)) * (88 if k % 2 == 0 else 38):.1f}' for k in range(10))
    o += f'<polygon points="{pts}" fill="#f2c44a" stroke-width="5"/>'
    for k in range(5):
        a = math.radians(-90 + k * 72)
        o += f'<path d="M0 40 L{math.cos(a) * 80:.1f} {40 + math.sin(a) * 80:.1f}" stroke="#fff2b0" stroke-width="5" opacity=".75"/>'
    o += '<circle cx="0" cy="40" r="30" fill="#5a8a3a" stroke-width="4"/><circle cx="0" cy="40" r="18" fill="#f2c44a" stroke-width="3"/>'
    return o + '</g>'


def short1():
    rng = random.Random(11)
    defs = FILTERS + (lin('sky', [(0, '#050a1c'), (.35, '#14204a'), (.62, '#5a3a5a'), (.78, '#d0703a'), (.86, '#f0a050'), (1, '#2a1a10')]) +
                      halo('h', 610, 490, 360, inner='#fff8d8', outer='#ffc860') +
                      lin('roof', [(0, '#7a5a3a'), (.2, '#4a3624'), (1, '#120c08')]) +
                      lin('wall', [(0, '#5a4028'), (1, '#24180e')]))
    b = '<rect width="1080" height="1920" fill="url(#sky)"/>' + stars(rng, 120, 620)
    # far rooftops (silhouettes) against the dusk glow
    b += '<path d="M-20 1010 L-20 930 L120 930 L120 900 L260 900 L260 950 L420 950 L420 915 L560 915 L560 960 L700 960 L700 905 L860 905 L860 940 L1100 940 L1100 1010z" fill="#1c1418" opacity=".9"/>'
    b += '<rect x="0" y="990" width="1080" height="930" fill="url(#roof)"/>'
    # parapet (low rooftop wall) in front, with mud-brick lines
    b += '<path d="M-20 820 L1100 820 L1100 1000 L-20 1000z" fill="url(#wall)" stroke="#120a04" stroke-width="5"/>'
    b += '<rect x="-20" y="808" width="1120" height="22" fill="#b08458" stroke="#120a04" stroke-width="4"/>'
    for row in range(3):
        y = 840 + row * 54
        for i in range(-1, 9):
            x = i * 140 + (70 if row % 2 else 0)
            b += f'<rect x="{x}" y="{y}" width="134" height="48" rx="5" fill="none" stroke="#2a1c10" stroke-width="3" opacity=".6"/>'
    b += '<path d="M-20 812 L1100 812" stroke="#ffb060" stroke-width="4" opacity=".6"/>'
    # halo + medal glowing above the helmet
    b += '<ellipse cx="610" cy="490" rx="380" ry="380" fill="url(#h)" opacity=".8"/>'
    for k in range(16):
        a = math.radians(k * 22.5); L = 330 if k % 2 == 0 else 220
        b += f'<path d="M610 490 L{610 + math.cos(a - .03) * L:.0f} {490 + math.sin(a - .03) * L:.0f} L{610 + math.cos(a + .03) * L:.0f} {490 + math.sin(a + .03) * L:.0f}Z" fill="#fff4c8" opacity=".22"/>'
    b += medal(610, 450, 1.55)
    # empty olive helmet resting on the parapet (upside up), warm rim light
    hx, hy = 290, 810
    b += f'<ellipse cx="{hx + 10}" cy="{hy + 2}" rx="150" ry="14" fill="#000" opacity=".5" filter="url(#b6)"/>'
    b += f'<g transform="translate({hx} {hy + 2}) scale(3.4)" stroke="{INK}" stroke-linejoin="round" stroke-linecap="round">{helmet(cx=0, by=0, w=46, strap=True)}</g>'
    b += f'<path d="M{hx + 90} {hy - 110} q40 40 40 100" fill="none" stroke="#ffc070" stroke-width="7" opacity=".6" filter="url(#b3)"/>'
    b += spark(830, 250, 22) + spark(400, 230, 16) + spark(900, 600, 14) + spark(170, 520, 12, '#fff6d6', .7)
    b += fireflies(22, 160, 780, col='#ffd890', core='#fff6dc', seed=4)
    # frog bottom-right, helmet on, looking up at the medal
    b += '<ellipse cx="860" cy="1584" rx="120" ry="20" fill="#000" opacity=".5"/>'
    b += frog(860, 1580, 2.7, look=(-3, -4), mouth='o', arms='down', head=helmet(), flip=True)
    b += darkband(850, 1250, .55) + VIG
    return vpage('#050a1c', vsvg(defs, b), [('BOTH MARINES', 122, 'w'), ('LIVED', 230, 'y')], outline='#0a0c14', top=876)


# ---------------------------------------------------------------- 2: NO FIREBALL
def short2():
    rng = random.Random(22)
    BX, BY = 560, 640
    defs = FILTERS + (lin('sky', [(0, '#05070c'), (.4, '#10151c'), (.7, '#1e2228'), (1, '#07080a')]) +
                      rad('flash', BX, BY, 520, [(0, '#ffffff', 1), (.07, '#fff4d8', .95), (.2, '#ffd8a0', .45), (.5, '#a06030', .12), (1, '#000', 0)]) +
                      rad('fb', 0, 0, 120, [(0, '#fff2b0', 1), (.35, '#ffb040', 1), (.75, '#e05a1a', 1), (1, '#7a1a08', 1)]) +
                      rad('smk', BX - 10, BY - 70, 150, [(0, '#d0d2cf', .95), (.6, '#8e9290', .9), (1, '#5a5e5e', 0)]) +
                      lin('gnd', [(0, '#3a3624'), (.3, '#221f14'), (1, '#0a0906')]))
    b = '<rect width="1080" height="1920" fill="url(#sky)"/>' + stars(rng, 60, 500, '#c8d0e0')
    # the movie version, top-left: a faded film frame with the big orange fireball
    fx, fy, fw, fh = 70, 300, 330, 250
    b += f'<g opacity=".72" transform="rotate(-6 {fx + fw / 2} {fy + fh / 2})">'
    b += f'<rect x="{fx - 30}" y="{fy - 34}" width="{fw + 60}" height="{fh + 68}" rx="8" fill="#141414" stroke="#3a3a3a" stroke-width="4"/>'
    for i in range(7):
        sx = fx - 18 + i * (fw + 36) / 6.6
        b += f'<rect x="{sx:.0f}" y="{fy - 26}" width="22" height="14" rx="3" fill="#6a6a6a"/><rect x="{sx:.0f}" y="{fy + fh + 12}" width="22" height="14" rx="3" fill="#6a6a6a"/>'
    b += f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" fill="#2a1a10"/>'
    b += f'<rect x="{fx}" y="{fy + fh - 50}" width="{fw}" height="50" fill="#1a120a"/>'
    for (dx, dy, r) in ((0, 0, 92), (-62, 30, 60), (64, 26, 64), (-30, -50, 56), (40, -48, 58), (0, 50, 66)):
        b += f'<circle cx="{dx}" cy="{dy}" r="{r}" transform="translate({fx + fw / 2} {fy + fh / 2 - 6})" fill="url(#fb)" stroke="#6a1a08" stroke-width="3"/>'
    b += f'<ellipse cx="{fx + fw / 2}" cy="{fy + fh / 2}" rx="160" ry="110" fill="#ff8a30" opacity=".35" filter="url(#b14)"/>'
    b += '</g>'
    # ground
    b += '<path d="M-20 700 Q300 680 560 690 T1100 684 L1100 1940 L-20 1940Z" fill="url(#gnd)"/>'
    b += f'<ellipse cx="{BX}" cy="{BY + 60}" rx="620" ry="120" fill="#ffb060" opacity=".22" filter="url(#b30)"/>'
    b += '<rect width="1080" height="1920" fill="url(#flash)"/>'
    # small grey puff
    for k in range(11):
        a = rng.uniform(math.pi, 2 * math.pi); r = rng.uniform(8, 70)
        cx, cy = BX + math.cos(a) * r, BY - 24 + math.sin(a) * r * .9; rr = rng.randint(40, 70)
        b += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{rr}" fill="#6f7472" opacity=".95" stroke="#4a4e4e" stroke-width="3"/><circle cx="{cx - rr * .25:.0f}" cy="{cy - rr * .3:.0f}" r="{rr * .7:.0f}" fill="#b2b4ae" opacity=".55"/>'
    b += f'<ellipse cx="{BX - 10}" cy="{BY - 50}" rx="120" ry="100" fill="url(#smk)" opacity=".5"/>'
    # sharp flash star
    for k in range(18):
        a = math.radians(k * 20 + rng.uniform(-5, 5)); L = rng.uniform(170, 260) if k % 2 == 0 else rng.uniform(70, 120)
        if math.sin(a) > .2: L *= .3
        w = math.radians(1.6)
        b += f'<path d="M{BX} {BY} L{BX + math.cos(a - w) * L:.0f} {BY + math.sin(a - w) * L:.0f} L{BX + math.cos(a) * L * 1.04:.0f} {BY + math.sin(a) * L * 1.04:.0f} L{BX + math.cos(a + w) * L:.0f} {BY + math.sin(a + w) * L:.0f}Z" fill="#fff8e6" opacity=".85"/>'
    b += f'<circle cx="{BX}" cy="{BY}" r="64" fill="#fff6dc" filter="url(#b14)"/><circle cx="{BX}" cy="{BY}" r="30" fill="#ffffff"/>'
    # steel shards spraying outward and upward (keep the film frame and the text zone clear)
    for k in range(260):
        a = math.radians(rng.uniform(-178, -2))
        d = 80 + rng.random() ** .8 * 560
        x, y = BX + math.cos(a) * d * 1.05, BY + math.sin(a) * d * .9
        if x < 450 and y < 600: continue
        if y < 230 or y > 830: continue
        b += shard(x, y, rng.uniform(4, 8) + d / 560 * 6, a, d < 220 or rng.random() < .15, rng)
    b += fireflies(14, 240, 820, col='#ffd8a0', core='#fff6e0', seed=6)
    b += spark(860, 300, 20) + spark(980, 520, 14)
    # frog bottom-left with helmet, covering its ears (hands up), worried
    b += '<ellipse cx="220" cy="1584" rx="120" ry="20" fill="#000" opacity=".5"/>'
    b += frog(220, 1580, 2.7, look=(4, -3), mouth='worry', arms='up', head=helmet())
    b += darkband(850, 1250, .55) + VIG
    return vpage('#05070c', vsvg(defs, b), [('NO', 170, 'w'), ('FIREBALL', 190, 'y')], outline='#0a0b0c', top=880)


# ---------------------------------------------------------------- 3: FEET FIRST
def sneaker(x, y, s):
    """low-top sneaker, side view, sole on the ground at y, heel at the left, toe pointing right (toward +x) at about x + 120*s."""
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="#14140f" stroke-linejoin="round" stroke-linecap="round">'
            f'<path d="M-6 -12 L-8 -52 q0 -10 12 -12 l30 -4 q14 18 40 22 q40 6 52 30 q4 10 0 16z" fill="#f2f2ec" stroke-width="4"/>'
            f'<path d="M-6 -48 q14 -6 28 -14" fill="none" stroke="#d84a3a" stroke-width="7"/>'
            f'<path d="M10 -30 q40 -8 70 10" fill="none" stroke="#d84a3a" stroke-width="9"/>'
            f'<path d="M34 -60 l-6 14 M46 -54 l-6 14 M58 -50 l-6 14" stroke="#14140f" stroke-width="3"/>'
            f'<path d="M96 -30 q22 8 26 18" fill="none" stroke="#c8c8c0" stroke-width="4"/>'
            f'<path d="M-10 -14 L130 -14 q6 0 6 6 q0 10 -10 10 L-4 2 q-8 0 -8 -8z" fill="#c4823a" stroke-width="4"/>'
            f'<path d="M4 -4 l0 -6 M24 -4 l0 -6 M44 -4 l0 -6 M64 -4 l0 -6 M84 -4 l0 -6 M104 -4 l0 -6" stroke="#6a3a10" stroke-width="3"/></g>')


def short3():
    rng = random.Random(33)
    GX, GY = 800, 760
    defs = FILTERS + (lin('sky', [(0, '#03060e'), (.4, '#0a1424'), (.62, '#1a2a3a'), (1, '#0a0c10')]) +
                      halo('h', GX, GY - 120, 420, inner='#ffe6b0', outer='#ff9a4a') +
                      lin('gnd', [(0, '#3e3a26'), (.25, '#24221a'), (1, '#08080a')]))
    b = '<rect width="1080" height="1920" fill="url(#sky)"/>' + stars(rng, 140, 640)
    b += '<path d="M-20 700 q300 -30 560 -6 q300 -24 560 -4 L1100 790 L-20 790z" fill="#141a20"/>'
    b += '<rect x="-20" y="784" width="1120" height="1150" fill="url(#gnd)"/>'
    b += '<path d="M-20 786 L1100 786" stroke="#ffd8a0" stroke-width="3" opacity=".5"/>'
    b += f'<ellipse cx="{GX}" cy="{GY - 120}" rx="460" ry="460" fill="url(#h)" opacity=".55"/>'
    # the dashed fragment cone: rays rising outward and upward from the grenade, none going down into the ground
    for k in range(15):
        a = math.radians(-172 + k * (164 / 14))
        L = 900
        x2, y2 = GX + math.cos(a) * L, GY - 80 + math.sin(a) * L
        b += f'<path d="M{GX} {GY - 80} L{x2:.0f} {y2:.0f}" stroke="#ffb060" stroke-width="10" opacity=".25" filter="url(#b6)"/>'
        b += f'<path d="M{GX} {GY - 80} L{x2:.0f} {y2:.0f}" stroke="#ffe2b0" stroke-width="5" stroke-dasharray="26 20" opacity=".9"/>'
    for k in range(70):
        a = math.radians(rng.uniform(-170, -10)); d = rng.uniform(120, 620)
        x, y = GX + math.cos(a) * d, GY - 80 + math.sin(a) * d
        if y < 240 or (x < 520 and y > 600): continue
        b += shard(x, y, rng.uniform(4, 8), a, rng.random() < .3, rng)
    # thin safe layer hugging the ground (fewer fragments there)
    b += '<rect x="-20" y="712" width="1120" height="70" fill="#7ff5d8" opacity=".12" filter="url(#b6)"/>'
    b += '<path d="M-20 712 L1100 712" stroke="#9ff8e4" stroke-width="3" stroke-dasharray="14 12" opacity=".55"/>'
    b += f'<ellipse cx="{GX}" cy="{GY + 20}" rx="190" ry="30" fill="#ffb060" opacity=".35" filter="url(#b14)"/>'
    b += grenade(GX, GY + 26, 2.0, lever=True, glow='#ffc070')
    # pair of sneakers lying flat, soles pointing at the grenade
    b += '<ellipse cx="330" cy="800" rx="230" ry="18" fill="#000" opacity=".55" filter="url(#b6)"/>'
    b += sneaker(150, 776, 2.1) + sneaker(210, 800, 2.1)
    b += '<path d="M540 720 q60 -10 100 6" fill="none" stroke="#fff6d6" stroke-width="6" stroke-linecap="round" opacity=".85"/><path d="M630 712 l18 14 l-22 8" fill="none" stroke="#fff6d6" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" opacity=".85"/>'
    b += spark(GX - 40, GY - 260, 22) + spark(200, 380, 14) + spark(960, 330, 16)
    b += fireflies(16, 200, 700, col='#ffd8a0', core='#fff6e0', seed=8)
    # frog bottom-left, helmet, curious face looking up-right
    b += '<ellipse cx="200" cy="1584" rx="120" ry="20" fill="#000" opacity=".5"/>'
    b += frog(200, 1580, 2.7, look=(4, -3), mouth='o', arms='down', head=helmet())
    b += darkband(850, 1250, .55) + VIG
    return vpage('#03060e', vsvg(defs, b), [('FEET', 190, 'y'), ('FIRST', 190, 'w')], outline='#0a0b0e', top=870)


# ---------------------------------------------------------------- 4: ONLY 26% FARTHER
def charge(x, y, n, s=1.0):
    """n stacked explosive blocks (olive, wrapped band), base centre at (x, y)."""
    o = f'<g transform="translate({x} {y}) scale({s})" stroke="#14170f" stroke-linejoin="round">'
    o += '<ellipse cx="0" cy="4" rx="70" ry="10" fill="#000" opacity=".5" stroke="none"/>'
    for i in range(n):
        yy = -46 * (i + 1)
        o += (f'<rect x="-56" y="{yy}" width="112" height="44" rx="6" fill="#6a7048" stroke-width="4"/>'
              f'<rect x="-50" y="{yy + 4}" width="60" height="8" rx="3" fill="#a8ae80" stroke="none" opacity=".7"/>'
              f'<rect x="-8" y="{yy}" width="16" height="44" fill="#2a2a22" stroke-width="3"/>')
    top = -46 * n
    o += f'<path d="M0 {top} q10 -30 34 -36" fill="none" stroke="#2a2a22" stroke-width="5"/><circle cx="34" cy="{top - 36}" r="6" fill="#ffd27a" stroke="none"/>'
    return o + '</g>'


def short4():
    rng = random.Random(44)
    GY = 790
    L, R = (270, 200), (800, 252)      # (centre x, danger radius): 252 / 200 = 1.26
    defs = FILTERS + (lin('sky', [(0, '#030712'), (.45, '#0a1628'), (1, '#06080e')]) +
                      halo('hl', L[0], GY - 60, 260, inner='#dffcff', outer='#3ad8ff') +
                      halo('hr', R[0], GY - 60, 320, inner='#fff0c8', outer='#ffb040') +
                      lin('gnd', [(0, '#22303a'), (.3, '#141c22'), (1, '#05070a')]))
    b = '<rect width="1080" height="1920" fill="url(#sky)"/>' + stars(rng, 150, 700)
    b += f'<rect x="-20" y="{GY}" width="1120" height="1150" fill="url(#gnd)"/>'
    b += f'<path d="M-20 {GY} L1100 {GY}" stroke="#9fe0ff" stroke-width="3" opacity=".45"/>'
    for (cx, r), hid, col in ((L, 'hl', '#7fe8ff'), (R, 'hr', '#ffc860')):
        b += f'<ellipse cx="{cx}" cy="{GY - 40}" rx="{r * 1.2:.0f}" ry="{r * 1.2:.0f}" fill="url(#{hid})" opacity=".6"/>'
        for f, op in ((.4, .35), (.7, .55)):
            b += f'<path d="M{cx - r * f:.0f} {GY} A{r * f:.0f} {r * f:.0f} 0 0 1 {cx + r * f:.0f} {GY}" fill="none" stroke="{col}" stroke-width="4" opacity="{op}"/>'
        # the danger-zone edge: thick glowing dome
        b += f'<path d="M{cx - r} {GY} A{r} {r} 0 0 1 {cx + r} {GY}" fill="{col}" fill-opacity=".08" stroke="{col}" stroke-width="16" opacity=".5" filter="url(#b6)"/>'
        b += f'<path d="M{cx - r} {GY} A{r} {r} 0 0 1 {cx + r} {GY}" fill="none" stroke="#ffffff" stroke-width="5"/>'
        b += f'<ellipse cx="{cx}" cy="{GY}" rx="{r}" ry="{r * .12:.0f}" fill="none" stroke="{col}" stroke-width="4" opacity=".6"/>'
    b += charge(L[0], GY, 1, 1.0) + charge(R[0], GY, 2, 1.0)
    # size labels (charge mass) and a radius comparison bar under the domes
    b += (f'<text x="{L[0]}" y="{GY - 230}" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="72" fill="#dffcff" stroke="#05070a" stroke-width="10" paint-order="stroke">1x</text>'
          f'<text x="{R[0]}" y="{GY - 282}" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="72" fill="#fff0c8" stroke="#05070a" stroke-width="10" paint-order="stroke">2x</text>')
    for (cx, r), col in ((L, '#7fe8ff'), (R, '#ffc860')):
        b += f'<path d="M{cx} {GY + 40} L{cx + r} {GY + 40}" stroke="{col}" stroke-width="8" stroke-linecap="round"/><path d="M{cx} {GY + 28} l0 24 M{cx + r} {GY + 28} l0 24" stroke="{col}" stroke-width="6" stroke-linecap="round"/>'
    b += spark(540, 300, 20) + spark(150, 420, 14) + spark(960, 380, 16)
    b += fireflies(18, 200, 740, col='#bfefff', core='#f4feff', seed=9)
    # frog bottom-right, helmet, curious, looking up-left at the domes
    b += '<ellipse cx="870" cy="1584" rx="120" ry="20" fill="#000" opacity=".5"/>'
    b += frog(870, 1580, 2.7, look=(-4, -3), mouth='o', arms='down', head=helmet(), flip=True)
    b += darkband(850, 1250, .55) + VIG
    return vpage('#030712', vsvg(defs, b), [('ONLY', 104, 'w'), ('26%', 170, 'y'), ('FARTHER', 112, 'w')], outline='#05070c', top=866)


# ---------------------------------------------------------------- 5: GRENADE = POMEGRANATE
def pom_half(x, y, r, rng):
    """pomegranate cut open (cross-section facing the viewer), centre (x, y)"""
    o = f'<g stroke="#2a0a0e" stroke-linejoin="round">'
    o += f'<circle cx="{x}" cy="{y}" r="{r * 1.3:.0f}" fill="#ff5a5a" opacity=".3" stroke="none" filter="url(#b30)"/>'
    o += f'<path d="M{x - r * .22:.0f} {y - r * .96:.0f} l{-r * .08:.0f} {-r * .3:.0f} l{r * .12:.0f} {r * .1:.0f} l{r * .1:.0f} {-r * .22:.0f} l{r * .1:.0f} {r * .22:.0f} l{r * .12:.0f} {-r * .1:.0f} l{-r * .08:.0f} {r * .3:.0f}z" fill="#9a2a30" stroke-width="5"/>'
    o += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#b0202e" stroke-width="7"/>'
    o += f'<circle cx="{x}" cy="{y}" r="{r * .9:.0f}" fill="#f4e0c4" stroke-width="3"/>'
    # pith walls dividing the seed chambers
    for k in range(6):
        a = math.radians(k * 60 + 15)
        o += f'<path d="M{x} {y} L{x + math.cos(a) * r * .88:.0f} {y + math.sin(a) * r * .88:.0f}" stroke="#e8cfa8" stroke-width="{r * .07:.0f}"/>'
    for k in range(260):
        a = rng.uniform(0, 2 * math.pi); d = r * .82 * math.sqrt(rng.random())
        if d < r * .1: continue
        if min(abs(((math.degrees(a) - 15) % 60) - 0), abs(((math.degrees(a) - 15) % 60) - 60)) * math.pi / 180 * d < r * .05: continue
        sx, sy = x + math.cos(a) * d, y + math.sin(a) * d
        o += f'<ellipse cx="{sx:.0f}" cy="{sy:.0f}" rx="{r * .055:.1f}" ry="{r * .045:.1f}" fill="#e0203e" stroke="#6a0c18" stroke-width="1.6" transform="rotate({math.degrees(a):.0f} {sx:.0f} {sy:.0f})"/>'
        o += f'<circle cx="{sx - r * .015:.0f}" cy="{sy - r * .015:.0f}" r="{r * .015:.1f}" fill="#ffd8dc" stroke="none"/>'
    o += f'<path d="M{x - r * .7:.0f} {y - r * .55:.0f} q{r * .3:.0f} {-r * .35:.0f} {r * .7:.0f} {-r * .4:.0f}" fill="none" stroke="#ffffff" stroke-width="{r * .04:.0f}" opacity=".45"/>'
    return o + '</g>'


def short5():
    rng = random.Random(55)
    defs = FILTERS + (lin('sky', [(0, '#08040a'), (.45, '#1a0a16'), (.8, '#140a0e'), (1, '#060306')]) +
                      halo('h', 540, 560, 520, inner='#fff0d8', outer='#ff6a5a') +
                      lin('tab', [(0, '#5a3a24'), (.3, '#3a2416'), (1, '#0c0806')]))
    b = '<rect width="1080" height="1920" fill="url(#sky)"/>' + stars(rng, 90, 600, '#ffe8e8')
    b += '<ellipse cx="540" cy="560" rx="560" ry="560" fill="url(#h)" opacity=".55"/>'
    b += '<rect x="-20" y="790" width="1120" height="1140" fill="url(#tab)"/><path d="M-20 790 L1100 790" stroke="#ffc8a0" stroke-width="4" opacity=".55"/>'
    b += '<ellipse cx="300" cy="804" rx="230" ry="22" fill="#000" opacity=".5" filter="url(#b6)"/><ellipse cx="790" cy="804" rx="160" ry="22" fill="#000" opacity=".5" filter="url(#b6)"/>'
    b += pom_half(300, 560, 220, rng)
    b += f'<ellipse cx="790" cy="560" rx="200" ry="240" fill="#ffc070" opacity=".22" filter="url(#b30)"/>'
    b += grenade(790, 800, 2.35, lever=True, glow='#ff9a70')
    # a few loose seeds on the table
    for (sx, sy) in ((520, 780), (556, 772), (140, 784), (600, 786)):
        b += f'<ellipse cx="{sx}" cy="{sy}" rx="11" ry="9" fill="#e0203e" stroke="#6a0c18" stroke-width="2"/><circle cx="{sx - 3}" cy="{sy - 3}" r="2.5" fill="#ffd8dc"/>'
    b += spark(560, 300, 22, '#fff0e0') + spark(960, 280, 16) + spark(110, 300, 14) + spark(640, 560, 12, '#ffffff', .8)
    b += fireflies(20, 200, 760, col='#ffb0a0', core='#fff0ea', seed=10)
    # frog bottom-left, curious, looking up at the pair
    b += '<ellipse cx="210" cy="1584" rx="120" ry="20" fill="#000" opacity=".5"/>'
    b += frog(210, 1580, 2.7, look=(4, -3), mouth='o', arms='down', head=helmet())
    b += darkband(850, 1250, .55) + VIG
    return vpage('#08040a', vsvg(defs, b), [('GRENADE =', 128, 'w'), ('POMEGRANATE', 140, 'y')], outline='#0c0608', top=914)


SRC = os.path.join(REPO, 'tools', 'assets', 'thumb_v')
for n, f in enumerate((short1, short2, short3, short4, short5), 1):
    d = os.path.join(REPO, 'videos', f'grenade-feet-first-short{n}', 'thumb'); os.makedirs(d, exist_ok=True)
    for fn in os.listdir(SRC): shutil.copy(os.path.join(SRC, fn), d)
    open(os.path.join(d, 'A.html'), 'w', encoding='utf-8').write(f())
print('wrote short1..5 A.html')
