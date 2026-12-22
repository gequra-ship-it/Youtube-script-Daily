# Shorts thumbnail (guideline 16-9 style B) for solar-storm-missed-earth-short2.
# Scene: winter night in Quebec, a high-voltage pylon whose lines blaze with storm current and arc at the insulators while the
# city below has gone dark; the frog in a winter hat holds a candle. Text 6 MILLION / LOST POWER (S04 "Around six million people
# lost electricity", S02/S03 power lines, S04 Canadian winter).
# usage: python3 make.py ; then SLUG=solar-storm-missed-earth-short2 python3 tools/build/thumb_shot.py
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


def bolt(x1, y1, x2, y2, n, amp, rng, col='#9fd8ff', w=9):
    pts = [(x1, y1)]
    for k in range(1, n):
        t = k / n; pts.append((x1 + (x2 - x1) * t + rng.uniform(-amp, amp), y1 + (y2 - y1) * t + rng.uniform(-amp, amp)))
    pts.append((x2, y2)); d = 'M' + ' L'.join(f'{x:.0f} {y:.0f}' for x, y in pts)
    return (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" opacity=".6" filter="url(#b3)"/>'
            f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="{w * .3:.1f}"/>')


def make():
    rng = random.Random(8)
    defs = FILTERS + (
        lin('sky', [(0, '#03060f'), (.35, '#081a3a'), (.5, '#123064'), (1, '#04070e')]) +
        halo('h', 540, 330, 520, inner='#f4fbff', outer='#5ab8ff') +
        lin('snow', [(0, '#3a5a80'), (.12, '#1c3050'), (1, '#05080f')]) +
        lin('steel', [(0, "#3a5070"), (.5, "#9ab8d8"), (1, "#2a3a50")], x2=1, y2=0) +
        rad('candle', 820, 1600, 300, [(0, '#ffc860', .55), (.4, '#ff9a3a', .18), (1, '#ff9a3a', 0)]))
    b = '<rect width="1080" height="1920" fill="url(#sky)"/>'
    for _ in range(150):
        b += f'<circle cx="{rng.randint(0, 1080)}" cy="{rng.randint(60, 820)}" r="{rng.choice([1.4, 2, 2.6])}" fill="#e8f2ff" opacity="{rng.uniform(.2, .8):.2f}"/>'
    b += '<ellipse cx="540" cy="330" rx="520" ry="520" fill="url(#h)" opacity=".6"/>'
    # snowy plain and a dark city skyline on the horizon (all windows out)
    H = 830
    sky = ''; x = -10
    while x < 1090:
        w = rng.randint(34, 80); h = rng.randint(30, 120) if not 330 < x < 750 else rng.randint(20, 60)
        sky += f'<rect x="{x}" y="{H - h}" width="{w}" height="{h + 4}" fill="#070b14" stroke="#1a2a44" stroke-width="2"/>'
        for wy in range(H - h + 10, H - 8, 16):
            for wx in range(x + 7, x + w - 9, 14):
                sky += f'<rect x="{wx}" y="{wy}" width="6" height="8" fill="#1a2438"/>'
        x += w + rng.randint(2, 10)
    b += sky
    b += f'<path d="M-20 {H} L1100 {H} L1100 1940 L-20 1940Z" fill="url(#snow)"/>'
    b += f'<path d="M-20 {H} L1100 {H}" stroke="#8ac8ff" stroke-width="3" opacity=".5"/>'
    # power lines to the left and right, glowing with storm current
    cx, top, base = 540, 210, H + 10
    arms = [(top + 120, 250), (top + 230, 205)]
    tips = []
    for (ay, half) in arms:
        for sgn in (-1, 1):
            tips.append((cx + sgn * half, ay + 70))
    lines = ''
    for (tx, ty) in tips:
        ex = -40 if tx < cx else 1120
        d = f'M{tx} {ty} Q{(tx + ex) / 2:.0f} {ty + 120} {ex} {ty + 60}'
        lines += (f'<path d="{d}" fill="none" stroke="#5ab8ff" stroke-width="16" opacity=".55" filter="url(#b6)"/>'
                  f'<path d="{d}" fill="none" stroke="#eaf6ff" stroke-width="4"/>')
    b += lines
    # lattice pylon
    def lx(y, sgn):   # leg x at height y: wide base, narrow waist
        t = (base - y) / (base - (top + 120))
        return cx + sgn * (160 - 125 * min(t, 1) ** .8) if y > top + 120 else cx + sgn * 35
    py = ''
    for sgn in (-1, 1):
        pts = ' '.join(f'{lx(y, sgn):.0f},{y}' for y in range(base, top + 40, -20))
        py += f'<polyline points="{pts} {cx + sgn * 20},{top}" fill="none" stroke="url(#steel)" stroke-width="12"/>'
    ys = list(range(base, top + 120, -70))
    for y1, y2 in zip(ys, ys[1:]):
        py += (f'<path d="M{lx(y1, -1):.0f} {y1} L{lx(y2, 1):.0f} {y2} M{lx(y1, 1):.0f} {y1} L{lx(y2, -1):.0f} {y2} M{lx(y2, -1):.0f} {y2} L{lx(y2, 1):.0f} {y2}" '
               f'stroke="#3a5070" stroke-width="5" fill="none"/>')
    py += f'<path d="M{cx - 35} {top + 120} L{cx + 20} {top} M{cx + 35} {top + 120} L{cx - 20} {top}" stroke="#3a5070" stroke-width="5"/>'
    for (ay, half) in arms:
        py += (f'<path d="M{cx - half} {ay} L{cx + half} {ay} L{cx + 35} {ay + 34} L{cx - 35} {ay + 34}Z" fill="none" stroke="url(#steel)" stroke-width="9"/>'
               f'<path d="M{cx - half + 30} {ay + 4} L{cx - half + 90} {ay + 22} M{cx + half - 30} {ay + 4} L{cx + half - 90} {ay + 22}" stroke="#3a5070" stroke-width="4"/>')
        for sgn in (-1, 1):
            ix = cx + sgn * half
            py += f'<line x1="{ix}" y1="{ay}" x2="{ix}" y2="{ay + 70}" stroke="#8aa0b8" stroke-width="4"/>'
            for k in range(6):
                py += f'<ellipse cx="{ix}" cy="{ay + 10 + k * 10}" rx="13" ry="4" fill="#b8e0ff" stroke="#3a5a80" stroke-width="2"/>'
    py += f'<path d="M{cx - 20} {top} L{cx} {top - 40} L{cx + 20} {top}" fill="none" stroke="url(#steel)" stroke-width="8"/>'
    b += py
    b += f'<path d="M{cx - 160} {base} L{cx - 35} {top + 120} M{cx + 160} {base} L{cx + 35} {top + 120}" stroke="#8ac8ff" stroke-width="2" opacity=".5"/>'
    # arcs at the insulators: the protective equipment tripping
    for i, (tx, ty) in enumerate(tips):
        b += f'<circle cx="{tx}" cy="{ty}" r="{60 if i < 2 else 42}" fill="#cfeaff" opacity=".55" filter="url(#b14)"/>'
        for k in range(3):
            ang = rng.uniform(0, 6.28); L = rng.uniform(70, 140) * (1 if i < 2 else .7)
            b += bolt(tx, ty, tx + math.cos(ang) * L, ty + math.sin(ang) * L, 6, 14, rng)
        b += spark(tx + rng.randint(-30, 30), ty - 40, 26, '#ffffff', .95)
    b += bolt(tips[0][0], tips[0][1], tips[2][0], tips[2][1], 7, 22, rng, w=12) + bolt(tips[1][0], tips[1][1], tips[3][0], tips[3][1], 7, 22, rng, w=12)
    b += fireflies(40, 120, 1880, col='#bfe4ff', core='#ffffff', seed=4)
    # foreground: dead street lamp (left) and the frog with a candle (right)
    b += ('<rect x="150" y="1320" width="16" height="420" fill="#1a2232" stroke="#05080f" stroke-width="3"/>'
          '<path d="M158 1330 q0 -40 60 -40 l20 0" fill="none" stroke="#1a2232" stroke-width="14"/>'
          '<path d="M222 1290 l40 0 l-8 30 l-24 0z" fill="#2a3448" stroke="#05080f" stroke-width="3"/>'
          '<ellipse cx="242" cy="1322" rx="10" ry="4" fill="#3a4458"/>')
    b += '<rect x="0" y="1300" width="1080" height="620" fill="url(#candle)"/>'
    hat = ('<path d="M-30 -80 q36 -40 76 0z" fill="#e0a030" stroke-width="3"/><path d="M-22 -86 q20 -30 56 -6" fill="none" stroke="#b87818" stroke-width="3"/><rect x="-34" y="-86" width="84" height="14" rx="6" fill="#f0f0f0" stroke-width="2.6"/>'
           '<circle cx="8" cy="-112" r="11" fill="#f0f0f0" stroke-width="2.6"/>'
           '<path d="M-30 -30 q36 14 72 0 l0 12 q-36 14 -72 0z" fill="#d05a3a" stroke-width="2.6"/><path d="M30 -26 l6 34 l12 -2 l-4 -32z" fill="#d05a3a" stroke-width="2.6"/>')
    # candle in the frog's right (forward) hand
    fx, fy, s = 820, 1760, 3.0
    hx, hy = fx + 66 * s, fy - 32 * s
    hx, hy = fx - 60 * s, fy - 32 * s   # flipped: the left forward hand points to -x
    candle = (f'<g transform="translate({hx:.0f} {hy:.0f})"><ellipse cx="0" cy="-150" rx="40" ry="60" fill="#ffd27a" opacity=".5" filter="url(#b14)"/>'
              f'<rect x="-14" y="-110" width="28" height="100" rx="4" fill="#f6efe0" stroke="#3a2a1a" stroke-width="4"/>'
              f'<ellipse cx="0" cy="-10" rx="38" ry="10" fill="#c8a040" stroke="#3a2a1a" stroke-width="4"/>'
              f'<path d="M0 -112 l0 -12" stroke="#2a1a0a" stroke-width="3"/><path d="M0 -168 q16 22 0 44 q-16 -22 0 -44z" fill="#ffe27a" stroke="#ff9a3a" stroke-width="3"/></g>')
    b += f'<ellipse cx="{fx}" cy="{fy + 4}" rx="140" ry="22" fill="#000" opacity=".5"/>'
    b += frog(fx, fy, s, look=(-2, -4), mouth='o', flip=False, arms='fwd', head=hat) + candle
    b += darkband(850, 1250, .5)
    b += '<rect width="1080" height="1920" fill="none" stroke="#000" stroke-width="220" opacity=".45" filter="url(#b50)"/>'
    return vpage('#03060f', vsvg(defs, b), [('6 MILLION', 200, 'y'), ('LOST POWER', 140, 'w')], top=880)


open(os.path.join(HERE, 'A.html'), 'w', encoding='utf-8').write(make())
print('wrote A')
