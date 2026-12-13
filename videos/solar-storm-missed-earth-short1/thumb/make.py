# Shorts thumbnail (guideline 16-9 style B) for solar-storm-missed-earth-short1.
# Scene: 1859 telegraph line under a red-green aurora, the wires glowing with storm current; the frog operator holds the
# unplugged battery cable. Text POWER FROM / THE SKY (S01 "The power was coming from the sky.", S05/S06 batteries, wires).
# usage: python3 make.py ; then SLUG=solar-storm-missed-earth-short1 python3 tools/build/thumb_shot.py
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'tools'))
from thumb_lib import vpage, vsvg, lin, rad, spark, fireflies, halo, darkband

INK = '#1d2b1c'; GREEN = '#6aa55a'
FILTERS = ''.join(f'<filter id="b{n}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{n}"/></filter>' for n in (3, 6, 14, 30, 50))


def frog(x, y, s, look=(0, 0), mouth='o', flip=False, arms='down', back='', head='', front=''):
    """the notebook frog (tools/assets/frog.svg), feet at (x, y), height ~82*s. look = pupil offset (clamped inside the eye white)."""
    lx, ly = look; d = math.hypot(lx, ly)
    if d > 5: lx, ly = lx * 5 / d, ly * 5 / d
    sx = -s if flip else s
    arm = {'down': ('M-34 -22 q-14 6 -16 22', 'M38 -22 q14 6 16 22'), 'up': ('M-34 -24 q-20 -8 -24 -36', 'M38 -24 q20 -8 24 -36'),
           'lup': ('M-34 -24 q-20 -8 -24 -36', 'M38 -22 q14 6 16 22'), 'fwd': ('M-34 -22 q-18 0 -26 -10', 'M38 -22 q20 0 28 -10')}[arms]
    def a(p): return f'<path d="{p}" fill="none" stroke-width="7.5"/><path d="{p}" fill="none" stroke="{GREEN}" stroke-width="3.4"/>'
    mouths = {'o': '<ellipse cx="6" cy="-43" rx="6" ry="7.5" fill="#5a2324" stroke-width="3"/><ellipse cx="6" cy="-40" rx="3.5" ry="3" fill="#d9707a" stroke="none"/>',
              'smile': '<path d="M-8 -44 q14 12 28 0" fill="none" stroke-width="3.4"/>'}
    return (f'<g transform="translate({x} {y}) scale({sx} {s})" stroke="{INK}" stroke-linejoin="round" stroke-linecap="round">{back}'
            f'<ellipse cx="-22" cy="4" rx="16" ry="9" fill="#4d8a4a" stroke-width="3.2"/><ellipse cx="22" cy="4" rx="16" ry="9" fill="#4d8a4a" stroke-width="3.2"/>'
            f'<path d="M-34 0 q-6 -64 34 -70 q40 -2 42 62 q0 10 -6 12 q-36 6 -70 -4z" fill="{GREEN}" stroke-width="4"/>'
            f'<ellipse cx="2" cy="-12" rx="22" ry="20" fill="#9cc98a" stroke="none" opacity=".7"/>'
            f'<circle cx="-10" cy="-66" r="13.5" fill="#f4f5ea" stroke-width="3.2"/><circle cx="{-10 + lx:.1f}" cy="{-66 + ly:.1f}" r="5.5" fill="{INK}" stroke="none"/>'
            f'<circle cx="22" cy="-66" r="13.5" fill="#f4f5ea" stroke-width="3.2"/><circle cx="{22 + lx:.1f}" cy="{-66 + ly:.1f}" r="5.5" fill="{INK}" stroke="none"/>'
            f'<circle cx="{-10 + lx - 2:.1f}" cy="{-66 + ly - 2:.1f}" r="1.6" fill="#fff" stroke="none"/><circle cx="{22 + lx - 2:.1f}" cy="{-66 + ly - 2:.1f}" r="1.6" fill="#fff" stroke="none"/>'
            f'<ellipse cx="-24" cy="-48" rx="6" ry="3.5" fill="#e88a8a" stroke="none" opacity=".55"/><ellipse cx="34" cy="-48" rx="6" ry="3.5" fill="#e88a8a" stroke="none" opacity=".55"/>'
            f'{mouths[mouth]}{head}{a(arm[0])}{a(arm[1])}{front}</g>')


def bolt(x1, y1, x2, y2, n, amp, rng):
    pts = [(x1, y1)]
    for k in range(1, n):
        t = k / n; pts.append((x1 + (x2 - x1) * t + rng.uniform(-amp, amp), y1 + (y2 - y1) * t + rng.uniform(-amp, amp)))
    pts.append((x2, y2)); d = 'M' + ' L'.join(f'{x:.0f} {y:.0f}' for x, y in pts)
    return (f'<path d="{d}" fill="none" stroke="#9ffff0" stroke-width="9" opacity=".55" filter="url(#b3)"/>'
            f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="2.6"/>')


def make():
    rng = random.Random(5); random.seed(5)
    defs = FILTERS + (
        lin('sky', [(0, '#020510'), (.3, '#061226'), (.55, '#0b2a30'), (1, '#03080a')]) +
        '<linearGradient id="aur" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff3a6a" stop-opacity="0"/>'
        '<stop offset=".12" stop-color="#ff4a7a" stop-opacity=".75"/><stop offset=".38" stop-color="#7affb0" stop-opacity=".95"/>'
        '<stop offset=".7" stop-color="#2aff9a" stop-opacity=".45"/><stop offset="1" stop-color="#2aff9a" stop-opacity="0"/></linearGradient>' +
        halo('h', 820, 300, 430, inner='#eafff6', outer='#3affb8') +
        lin('gnd', [(0, '#0c2018'), (.3, '#06120c'), (1, '#020604')]) +
        lin('pole', [(0, '#2a1a0e'), (.5, '#6a4a2c'), (1, '#24160a')], x2=1, y2=0) +
        lin('jar', [(0, '#9fd8e8'), (1, '#4a8aa0')], x2=1, y2=0) +
        rad('lamp', 880, 1520, 260, [(0, '#ffd27a', .45), (1, '#ffd27a', 0)]))
    b = '<rect width="1080" height="1920" fill="url(#sky)"/>'
    for _ in range(170):
        b += f'<circle cx="{rng.randint(0, 1080)}" cy="{rng.randint(60, 900)}" r="{rng.choice([1.4, 2, 2.8])}" fill="#e8fff4" opacity="{rng.uniform(.2, .8):.2f}"/>'
    # aurora curtains: three folded bands of vertical rays, red tops, green body
    for c, (base, amp, ln, op) in enumerate([(120, 70, 520, .26), (230, 90, 470, .34), (330, 60, 420, .3)]):
        for x in range(-20, 1100, 7):
            top = base + amp * math.sin(x / 150 + c * 1.7) + 30 * math.sin(x / 47 + c)
            L = ln + 120 * math.sin(x / 83 + c * 2.3)
            b += f'<rect x="{x}" y="{top:.0f}" width="9" height="{L:.0f}" fill="url(#aur)" opacity="{op * rng.uniform(.5, 1.3):.2f}" filter="url(#b6)"/>'
    b += '<ellipse cx="540" cy="460" rx="700" ry="260" fill="#2aff9a" opacity=".12" filter="url(#b50)"/>'
    b += '<ellipse cx="540" cy="150" rx="700" ry="120" fill="#ff3a6a" opacity=".14" filter="url(#b50)"/>'
    b += '<ellipse cx="820" cy="300" rx="430" ry="430" fill="url(#h)" opacity=".55"/>'
    # hills
    b += '<path d="M-20 840 Q220 770 520 812 T1100 780 L1100 1940 L-20 1940Z" fill="url(#gnd)"/>'
    b += '<path d="M-20 840 Q220 770 520 812 T1100 780" fill="none" stroke="#5affb0" stroke-width="3" opacity=".35"/>'
    # telegraph poles receding to the left
    poles = [(820, 846, 1.0), (560, 812, .62), (385, 806, .42), (262, 806, .29), (176, 810, .2), (118, 814, .14)]
    ins = []; pb = ''
    for (x, g, s) in poles:
        top = g - 600 * s; w = 26 * s
        pb += f'<rect x="{x - w / 2:.1f}" y="{top:.0f}" width="{w:.1f}" height="{g - top:.0f}" fill="url(#pole)" stroke="#120a04" stroke-width="{max(1, 3 * s):.1f}"/>'
        for arm_y, half in ((top + 40 * s, 120 * s), (top + 110 * s, 95 * s)):
            pb += f'<rect x="{x - half:.0f}" y="{arm_y:.0f}" width="{2 * half:.0f}" height="{14 * s:.1f}" fill="#4a3020" stroke="#120a04" stroke-width="{max(1, 2.5 * s):.1f}"/>'
        pts = []
        for arm_y, half in ((top + 40 * s, 120 * s), (top + 110 * s, 95 * s)):
            for f in (-.85, -.4, .4, .85):
                ix, iy = x + f * half, arm_y - 10 * s
                pb += f'<ellipse cx="{ix:.0f}" cy="{iy:.0f}" rx="{8 * s:.1f}" ry="{11 * s:.1f}" fill="#7affd0" opacity=".95" stroke="#0a3a2a" stroke-width="{max(1, 2 * s):.1f}"/>'
                pts.append((ix, iy - 4 * s))
        ins.append((pts, s))
    # glowing wires between poles and off the right edge
    wires = ''
    for k in range(len(ins) - 1):
        (pa, sa), (pb_, sb) = ins[k], ins[k + 1]
        for (x1, y1), (x2, y2) in zip(pa, pb_):
            sag = 30 * sa
            d = f'M{x1:.0f} {y1:.0f} Q{(x1 + x2) / 2:.0f} {(y1 + y2) / 2 + sag:.0f} {x2:.0f} {y2:.0f}'
            wires += (f'<path d="{d}" fill="none" stroke="#5affd8" stroke-width="{10 * sa:.1f}" opacity=".55" filter="url(#b6)"/>'
                      f'<path d="{d}" fill="none" stroke="#f0fff8" stroke-width="{max(1.2, 3 * sa):.1f}"/>')
    for (x1, y1) in ins[0][0]:
        d = f'M{x1:.0f} {y1:.0f} Q{(x1 + 1120) / 2:.0f} {y1 + 70:.0f} 1120 {y1 + 30:.0f}'
        wires += (f'<path d="{d}" fill="none" stroke="#5affd8" stroke-width="11" opacity=".55" filter="url(#b6)"/>'
                  f'<path d="{d}" fill="none" stroke="#f0fff8" stroke-width="3.2"/>')
    b += wires + pb
    # electric crackle at the near pole insulators
    for (ix, iy) in ins[0][0]:
        b += f'<circle cx="{ix:.0f}" cy="{iy:.0f}" r="30" fill="#bfffee" opacity=".5" filter="url(#b14)"/>'
    for (x1, y1, x2, y2) in [(722, 280, 660, 220), (918, 282, 990, 230), (742, 350, 690, 400), (896, 352, 960, 410), (820, 250, 830, 190)]:
        b += bolt(x1, y1, x2, y2, 6, 14, rng)
    for (x, y, s) in [(660, 210, 26), (995, 222, 30), (840, 180, 20), (450, 420, 16), (1010, 420, 18), (300, 560, 12)]:
        b += spark(x, y, s, '#ffffff', .95)
    b += fireflies(26, 160, 800, col='#7affc8', core='#f0fff8', seed=3)
    # foreground: lamp glow, battery jar with its cable pulled out, frog operator holding the loose clip
    b += '<rect x="0" y="1300" width="1080" height="620" fill="url(#lamp)"/>'
    jx, jy = 880, 1700
    b += (f'<ellipse cx="{jx}" cy="{jy + 6}" rx="120" ry="20" fill="#000" opacity=".5"/>'
          f'<rect x="{jx - 95}" y="{jy - 230}" width="190" height="230" rx="18" fill="url(#jar)" opacity=".55" stroke="#d8f6ff" stroke-width="5"/>'
          f'<rect x="{jx - 88}" y="{jy - 140}" width="176" height="134" rx="12" fill="#3a7a8a" opacity=".6"/>'
          f'<rect x="{jx - 60}" y="{jy - 270}" width="30" height="230" fill="#c87a3a" stroke="#4a2410" stroke-width="4"/>'
          f'<rect x="{jx + 30}" y="{jy - 270}" width="30" height="230" fill="#9aa0a8" stroke="#3a3a42" stroke-width="4"/>'
          f'<rect x="{jx - 102}" y="{jy - 240}" width="204" height="22" rx="6" fill="#5a3a20" stroke="#1a0c04" stroke-width="4"/>'
          f'<circle cx="{jx - 45}" cy="{jy - 280}" r="12" fill="#e0b060" stroke="#4a2410" stroke-width="4"/>'
          f'<circle cx="{jx + 45}" cy="{jy - 280}" r="12" fill="#e0b060" stroke="#3a3a42" stroke-width="4"/>'
          f'<path d="M{jx - 48} {jy - 236} q8 -8 14 0 M{jx + 40} {jy - 236} q8 -8 14 0" fill="none" stroke="#fff" stroke-width="4" opacity=".6"/>')
    # loose cable from the + terminal to the frog's raised hand
    hx, hy = 330 + 58 * 3.0, 1760 - 60 * 3.0
    cable = f'M{jx - 45} {jy - 280} C{jx - 120} {jy - 330} {jx - 200} {jy + 40} {hx + 120:.0f} {jy - 10} S{hx + 20:.0f} {hy + 80:.0f} {hx:.0f} {hy:.0f}'
    b += f'<path d="{cable}" fill="none" stroke="#1a0c04" stroke-width="13"/><path d="{cable}" fill="none" stroke="#c04030" stroke-width="7"/>'
    b += (f'<g transform="translate({hx:.0f} {hy:.0f}) rotate(-35)"><rect x="-10" y="-46" width="20" height="40" rx="4" fill="#d8b060" stroke="#2a1404" stroke-width="4"/>'
          f'<path d="M-8 -46 l-6 -18 M8 -46 l6 -18" stroke="#2a1404" stroke-width="5" fill="none"/></g>')
    # frog operator: green eyeshade + sleeve garters, raised hand holding the clip, looking up at the glowing wires
    shade = ('<path d="M-30 -76 q36 -20 72 0" fill="none" stroke="#1a5a3a" stroke-width="7"/>'
             '<path d="M-26 -80 q34 -14 64 0 l16 -10 q-46 -26 -96 0z" fill="#2a9a6a" opacity=".85" stroke-width="2.6"/>'
             '<rect x="-36" y="-32" width="10" height="10" fill="#c04040" stroke="none" opacity=".9"/><rect x="40" y="-32" width="10" height="10" fill="#c04040" stroke="none" opacity=".9"/>')
    b += '<ellipse cx="330" cy="1764" rx="140" ry="22" fill="#000" opacity=".5"/>'
    b += frog(330, 1760, 3.0, look=(-3, -4), mouth='o', flip=True, arms='lup', head=shade)
    b += spark(hx - 40, hy - 70, 16) + spark(160, 1420, 12, '#bfffee', .7)
    b += darkband(850, 1250, .5)
    b += '<rect width="1080" height="1920" fill="none" stroke="#000" stroke-width="220" opacity=".45" filter="url(#b50)"/>'
    return vpage('#020510', vsvg(defs, b), [('POWER FROM', 128, 'w'), ('THE SKY', 212, 'y')], top=888)


open(os.path.join(HERE, 'A.html'), 'w', encoding='utf-8').write(make())
print('wrote A')
