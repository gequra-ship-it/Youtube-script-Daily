# Shorts thumbnail (guideline 16-9 style B) for grenade-feet-first-short1.
# Scene (symbol only, no people): a mud-brick rooftop at dusk, an empty olive helmet on the parapet, and above it a big glowing
# ribbon medal (light-blue ribbon with white stars, gold star). Text BOTH MARINES / LIVED (S01 "...beside two young Marines, and both of them lived.").
# usage: python3 make.py ; then SLUG=grenade-feet-first-short1 python3 tools/build/thumb_shot.py
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'tools'))
from thumb_lib import vpage, vsvg, lin, rad, spark, fireflies, halo, darkband

# frog() / helmet() / FILTERS from the long-form thumbnail script (everything before its write loop)
LONG = os.path.abspath(os.path.join(HERE, '..', '..', 'grenade-feet-first', 'thumb', 'make.py'))
_g = {'__file__': LONG, '__name__': 'grenade_long'}
exec(open(LONG, encoding='utf-8').read().split('\nfor n, f in ')[0], _g)
frog, helmet, FILTERS = _g['frog'], _g['helmet'], _g['FILTERS']


def star5(cx, cy, r, ri=None, rot=-90):
    ri = ri or r * .42
    pts = []
    for k in range(10):
        a = math.radians(rot + k * 36); rr = r if k % 2 == 0 else ri
        pts.append(f'{cx + math.cos(a) * rr:.1f},{cy + math.sin(a) * rr:.1f}')
    return ' '.join(pts)


def medal(cx, top):
    """ribbon (light blue pad with white stars) hanging from the top, gold five-point star pendant below. returns svg, star centre y"""
    o = ''
    # neck ribbon going up out of the glow
    o += (f'<path d="M{cx - 70} {top - 170} L{cx - 46} {top} L{cx + 46} {top} L{cx + 70} {top - 170}z" fill="url(#rib)" stroke="#0c2440" stroke-width="5"/>'
          f'<path d="M{cx - 52} {top - 160} L{cx - 34} {top - 4}" stroke="#d8f0ff" stroke-width="5" opacity=".5"/>')
    # the pad (octagon-ish) with 13 white stars
    pw, ph = 150, 96; py = top
    o += (f'<path d="M{cx - pw / 2} {py} L{cx + pw / 2} {py} L{cx + pw / 2 + 10} {py + ph * .5} L{cx + pw / 2} {py + ph} L{cx - pw / 2} {py + ph} L{cx - pw / 2 - 10} {py + ph * .5}z" '
          f'fill="url(#rib)" stroke="#0c2440" stroke-width="5"/>')
    for (dx, dy) in ((-46, 22), (-15, 22), (15, 22), (46, 22), (-30, 48), (0, 48), (30, 48), (-46, 74), (-15, 74), (15, 74), (46, 74), (-60, 48), (60, 48)):
        o += f'<polygon points="{star5(cx + dx, py + dy, 9)}" fill="#ffffff"/>'
    # connector bar + eagle-ish bar (simple gold bar) + ring
    by = py + ph + 18
    o += (f'<path d="M{cx} {py + ph} L{cx} {by}" stroke="#c89a30" stroke-width="8"/>'
          f'<rect x="{cx - 70}" y="{by}" width="140" height="30" rx="12" fill="url(#gold)" stroke="#5a3e08" stroke-width="4"/>'
          f'<path d="M{cx - 58} {by + 10} l116 0" stroke="#fff2b0" stroke-width="4" opacity=".7"/>'
          f'<circle cx="{cx}" cy="{by + 46}" r="14" fill="none" stroke="#e0b040" stroke-width="8"/>')
    # the star pendant with a green laurel wreath ring
    sy = by + 46 + 150
    o += f'<circle cx="{cx}" cy="{sy}" r="190" fill="#ffd56a" opacity=".35" filter="url(#b30)"/>'
    o += f'<polygon points="{star5(cx, sy, 150, 66)}" fill="url(#gold)" stroke="#5a3e08" stroke-width="6" stroke-linejoin="round"/>'
    # bevel: lines from the centre to the tips
    for k in range(5):
        a = math.radians(-90 + k * 72)
        o += f'<path d="M{cx} {sy} L{cx + math.cos(a) * 146:.0f} {sy + math.sin(a) * 146:.0f}" stroke="#fff4c0" stroke-width="4" opacity=".75"/>'
    o += f'<circle cx="{cx}" cy="{sy}" r="58" fill="none" stroke="#3f7a3a" stroke-width="16"/>'
    o += f'<circle cx="{cx}" cy="{sy}" r="58" fill="none" stroke="#86c070" stroke-width="5" stroke-dasharray="10 8"/>'
    o += f'<circle cx="{cx}" cy="{sy}" r="40" fill="url(#gold)" stroke="#5a3e08" stroke-width="4"/>'
    o += f'<circle cx="{cx - 12}" cy="{sy - 12}" r="14" fill="#fff8d8" opacity=".7"/>'
    return o, sy


def make():
    rng = random.Random(11); random.seed(11)
    CX = 540; MT = 410
    defs = FILTERS + (
        lin('sky', [(0, '#07081a'), (.25, '#1a1440'), (.45, '#4a2050'), (.6, '#a8443e'), (.7, '#e88a48'), (.74, '#ffc070'), (1, '#2a1410')]) +
        halo('h', CX, 720, 520, inner='#fff3c0', outer='#ffb84a') +
        lin('rib', [(0, '#4aa0e8'), (.5, '#8ad0ff'), (1, '#2a70b8')], x2=1, y2=0) +
        lin('gold', [(0, '#fff2a8'), (.35, '#f2c84a'), (.75, '#c08a20'), (1, '#7a520c')], x2=1, y2=1) +
        lin('wall', [(0, '#6a4a34'), (.2, '#4a3222'), (1, '#160c06')]) +
        lin('roof', [(0, '#3a2818'), (1, '#0e0804')]) +
        rad('hel', 0, -40, 90, [(0, '#a8b27a', 1), (.5, '#5f6b3e', 1), (1, '#2a3018', 1)]))
    b = '<rect width="1080" height="1920" fill="url(#sky)"/>'
    for _ in range(90):
        b += f'<circle cx="{rng.randint(0, 1080)}" cy="{rng.randint(40, 700)}" r="{rng.choice([1.4, 2, 2.6])}" fill="#fff4e0" opacity="{rng.uniform(.2, .8):.2f}"/>'
    # far hills + a distant village line on the horizon
    HY = 1400
    b += f'<path d="M-20 {HY} L-20 1340 q200 -50 420 -20 q240 -40 460 -10 q120 -20 240 0 L1100 {HY}z" fill="#3a1e20"/>'
    for k in range(18):
        x = rng.randint(0, 1060); w = rng.randint(30, 80); h = rng.randint(20, 50)
        b += f'<rect x="{x}" y="{HY - h}" width="{w}" height="{h}" fill="#2a1416"/>'
    b += f'<ellipse cx="{CX}" cy="{HY - 20}" rx="620" ry="80" fill="#ffb060" opacity=".35" filter="url(#b30)"/>'
    # halo + rays behind the medal
    b += f'<ellipse cx="{CX}" cy="720" rx="520" ry="520" fill="url(#h)" opacity=".75"/>'
    for k in range(16):
        a = math.radians(k * 22.5 + 6)
        b += (f'<path d="M{CX} 720 L{CX + math.cos(a - .05) * 560:.0f} {720 + math.sin(a - .05) * 560:.0f} '
              f'L{CX + math.cos(a + .05) * 560:.0f} {720 + math.sin(a + .05) * 560:.0f}z" fill="#ffe6a0" opacity=".10"/>')
    m, sy = medal(CX, MT)
    b += m
    for (x, y, s) in [(CX + 175, sy - 120, 26), (CX - 190, sy + 40, 18), (CX + 130, sy + 140, 14), (CX - 120, MT - 60, 16), (860, 520, 12), (210, 470, 12)]:
        b += spark(x, y, s, '#fffbe0', .95)
    b += fireflies(26, 330, 820, col='#ffd890', core='#fff8e0', seed=4)
    # rooftop: flat mud-brick roof with a low parapet, seen from the roof itself
    RY = 1450
    b += f'<path d="M-20 {RY} L1100 {RY - 30} L1100 1940 L-20 1940z" fill="url(#roof)"/>'
    b += f'<path d="M-20 {RY - 46} L1100 {RY - 76} L1100 {RY - 30} L-20 {RY}z" fill="url(#wall)" stroke="#120804" stroke-width="4"/>'
    b += f'<path d="M-20 {RY - 46} L1100 {RY - 76}" stroke="#ffb070" stroke-width="5" opacity=".7"/>'
    for k in range(40):
        x = rng.randint(0, 1080); y = RY + 20 + rng.random() ** .8 * 300
        b += f'<ellipse cx="{x}" cy="{y:.0f}" rx="{rng.randint(10, 40)}" ry="{rng.randint(3, 8)}" fill="#5a3a24" opacity="{rng.uniform(.15, .35):.2f}"/>'
    # empty olive helmet on the roof, rim-lit by the dusk sky
    hx, hy = 720, 1560
    b += f'<ellipse cx="{hx + 10}" cy="{hy + 8}" rx="170" ry="22" fill="#000" opacity=".55" filter="url(#b6)"/>'
    b += f'<ellipse cx="{hx}" cy="{hy - 70}" rx="200" ry="110" fill="#ffb060" opacity=".18" filter="url(#b30)"/>'
    b += (f'<g transform="translate({hx} {hy}) scale(2.6)" stroke="#14170f" stroke-linejoin="round" stroke-linecap="round">'
          f'<path d="M-58 -4 q2 -62 58 -64 q58 2 58 64z" fill="url(#hel)" stroke-width="3.2"/>'
          f'<path d="M-44 -22 q8 -36 40 -40" fill="none" stroke="#c8d098" stroke-width="5" opacity=".75"/>'
          f'<path d="M50 -36 q8 14 8 30" fill="none" stroke="#ffb070" stroke-width="4" opacity=".8"/>'
          f'<path d="M-40 -30 l80 0 M-30 -46 l60 0 M-14 -6 l6 -52 M18 -6 l-4 -52" stroke="#3a4226" stroke-width="1.6" opacity=".6"/>'
          f'<ellipse cx="0" cy="-2" rx="66" ry="10" fill="#4c5632" stroke-width="3"/>'
          f'<path d="M-50 2 q-20 16 -40 12 M50 2 q24 8 34 -2" fill="none" stroke="#3b3524" stroke-width="3"/></g>')
    b += spark(hx + 120, hy - 150, 14, '#ffe2b0', .8)
    # the frog (small, bottom left, looking up at the medal, quiet)
    b += '<ellipse cx="230" cy="1634" rx="90" ry="14" fill="#000" opacity=".5"/>'
    b += frog(230, 1630, 2.1, look=(2, -5), mouth='worry', arms='down', head=helmet(cx=6, by=-80, w=46, strap=True))
    b += darkband(830, 1260, .55)
    b += '<rect width="1080" height="1920" fill="none" stroke="#000" stroke-width="220" opacity=".45" filter="url(#b50)"/>'
    return vpage('#07081a', vsvg(defs, b), [('BOTH MARINES', 128, 'w'), ('LIVED', 230, 'y')], top=880)


open(os.path.join(HERE, 'A.html'), 'w', encoding='utf-8').write(make())
print('wrote A')
