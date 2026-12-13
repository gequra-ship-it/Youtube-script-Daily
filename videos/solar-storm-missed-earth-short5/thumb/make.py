# Shorts thumbnail (guideline 16-9 style B) for solar-storm-missed-earth-short5.
# Scene: a gold-foil watch spacecraft at Lagrange point one, between a huge Sun (top-left) and a small Earth (bottom-right), the
# solar wind streaming past it toward Earth (S01-S05). Its coronagraph boom holds a small occulting disk (S07).
# The frog holds a stopwatch. Text 15 TO 60 / MINUTES (S05 "roughly fifteen to sixty minutes of more precise warning").
# usage: python3 make.py ; then SLUG=solar-storm-missed-earth-short5 python3 tools/build/thumb_shot.py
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


def make():
    rng = random.Random(33)
    SX, SY = -60, 230          # Sun, mostly off the top-left corner
    PX, PY = 650, 560          # spacecraft at L1
    EX, EY = 860, 1500         # Earth, below the text
    defs = FILTERS + (
        lin('sky', [(0, '#06030a'), (.5, '#070a1c'), (1, '#02040c')]) +
        rad('sunG', SX, SY, 900, [(0, '#fff6dc', 1), (.18, '#ffd27a', .7), (.4, '#ff7a2a', .2), (1, '#000', 0)]) +
        rad('sun', SX + 40, SY + 40, 330, [(0, '#ffffff', 1), (.5, '#fff0b0', 1), (.85, '#ffb03a', 1), (1, '#ff8a2a', 1)]) +
        halo('h', PX, PY, 330, inner='#e8fbff', outer='#4ae0ff') +
        lin('foil', [(0, '#fff0a0'), (.45, '#e0a830'), (1, '#8a5a10')], x2=1, y2=1) +
        lin('panel', [(0, '#3a6ad8'), (1, '#122a6a')], x2=1, y2=1) +
        rad('earth', EX - 30, EY - 30, 120, [(0, '#7ad0ff', 1), (.5, '#2a7ac8', 1), (.85, '#0e3a78', 1), (1, '#06204a', 1)]) +
        halo('eh', EX, EY, 240, inner='#bfe8ff', outer='#3a9aff'))
    b = '<rect width="1080" height="1920" fill="url(#sky)"/>'
    for _ in range(240):
        b += f'<circle cx="{rng.randint(0, 1080)}" cy="{rng.randint(40, 1880)}" r="{rng.choice([1.3, 1.9, 2.6])}" fill="#eaf0ff" opacity="{rng.uniform(.15, .75):.2f}"/>'
    b += '<rect width="1080" height="1920" fill="url(#sunG)"/>'
    # solar wind: curved streams from the Sun sweeping past the spacecraft toward Earth
    for k in range(70):
        off = rng.uniform(-260, 260)
        x0, y0 = SX + 260, SY + 120 + off * .4
        c1x, c1y = PX + off * .9, PY - 60 + off * .5
        x1, y1 = EX + off * .5, EY - 120 + off * .3
        col = rng.choice(['#ffd28a', '#ffb070', '#ffe9c0', '#8ae8ff'])
        b += f'<path d="M{x0:.0f} {y0:.0f} Q{c1x:.0f} {c1y:.0f} {x1:.0f} {y1:.0f}" fill="none" stroke="{col}" stroke-width="{rng.uniform(1.2, 3.5):.1f}" stroke-dasharray="{rng.randint(30, 90)} {rng.randint(20, 60)}" opacity="{rng.uniform(.12, .35):.2f}"/>'
    # Sun
    for k in range(48):
        a = k * 7.5 + rng.uniform(-2, 2); L = rng.uniform(380, 520)
        b += f'<path d="M{SX} {SY} L{SX + math.cos(math.radians(a - 1)) * L:.0f} {SY + math.sin(math.radians(a - 1)) * L:.0f} L{SX + math.cos(math.radians(a + 1)) * L:.0f} {SY + math.sin(math.radians(a + 1)) * L:.0f}Z" fill="#fff2c8" opacity=".18" filter="url(#b3)"/>'
    b += f'<circle cx="{SX}" cy="{SY}" r="380" fill="#ffd27a" opacity=".45" filter="url(#b30)"/><circle cx="{SX}" cy="{SY}" r="310" fill="url(#sun)"/>'
    for k in range(40):
        a = rng.uniform(-.3, 1.9); rr = rng.uniform(80, 290)
        b += f'<circle cx="{SX + math.cos(a) * rr:.0f}" cy="{SY + math.sin(a) * rr:.0f}" r="{rng.uniform(7, 16):.0f}" fill="#ffb84a" opacity=".25"/>'
    b += (f'<path d="M{SX + 250} {SY + 170} q130 -20 120 120" fill="none" stroke="#ff7a3a" stroke-width="24" opacity=".85" filter="url(#b3)"/>'
          f'<path d="M{SX + 250} {SY + 170} q130 -20 120 120" fill="none" stroke="#ffe0a0" stroke-width="8"/>')
    # spacecraft: halo, gold-foil body, two solar wings, dish, coronagraph boom with occulting disk pointing at the Sun
    b += f'<ellipse cx="{PX}" cy="{PY}" rx="330" ry="330" fill="url(#h)" opacity=".55"/>'
    sc = f'<g transform="translate({PX} {PY}) rotate(32)">'
    for sgn in (-1, 1):
        x0 = 70 if sgn > 0 else -290
        sc += f'<line x1="{sgn * 60}" y1="0" x2="{sgn * 80}" y2="0" stroke="#c8c8d0" stroke-width="6"/>'
        sc += f'<rect x="{x0}" y="-48" width="220" height="96" rx="4" fill="url(#panel)" stroke="#bfe0ff" stroke-width="4"/>'
        for k in range(1, 6):
            sc += f'<line x1="{x0 + k * 220 / 6:.0f}" y1="-48" x2="{x0 + k * 220 / 6:.0f}" y2="48" stroke="#6a9af0" stroke-width="2"/>'
        sc += f'<line x1="{x0}" y1="0" x2="{x0 + 220}" y2="0" stroke="#6a9af0" stroke-width="2"/>'
        sc += f'<path d="M{x0 + 10} -40 l60 0" stroke="#ffffff" stroke-width="4" opacity=".6"/>'
    sc += ('<path d="M-62 -40 L-40 -66 L40 -66 L62 -40 L62 40 L40 66 L-40 66 L-62 40Z" fill="url(#foil)" stroke="#4a3008" stroke-width="5"/>'
           '<path d="M-40 -50 q20 30 0 60 M10 -56 q-14 40 8 90 M36 -40 q12 30 -4 70" fill="none" stroke="#fff6c8" stroke-width="3" opacity=".6"/>'
           '<path d="M-62 -40 L-40 -66 L40 -66" fill="none" stroke="#fffbe0" stroke-width="4" opacity=".8"/>'
           # dish (facing Earth, down-right in the rotated frame +y)
           '<line x1="0" y1="66" x2="0" y2="96" stroke="#c8c8d0" stroke-width="6"/>'
           '<path d="M-46 96 q46 40 92 0z" fill="#eef2f8" stroke="#4a5060" stroke-width="4"/><circle cx="0" cy="118" r="5" fill="#4a5060"/>'
           # coronagraph boom toward the Sun (-y) with the small occulting disk
           '<rect x="-10" y="-150" width="20" height="84" fill="#d8dce4" stroke="#4a5060" stroke-width="3"/>'
           '<ellipse cx="0" cy="-158" rx="34" ry="9" fill="#2a2a34" stroke="#d8dce4" stroke-width="4"/></g>')
    b += sc
    b += f'<circle cx="{PX + 60}" cy="{PY - 80}" r="16" fill="#e8fbff" opacity=".9" filter="url(#b6)"/>'
    b += spark(PX + 200, PY - 170, 36, '#ffffff', .95) + spark(PX - 210, PY + 130, 22) + spark(PX + 260, PY + 90, 16) + spark(380, 300, 18)
    b += fireflies(28, 300, 800, col='#8ae8ff', core='#f0fdff', seed=9)
    # Earth below the text, bottom-right
    b += f'<ellipse cx="{EX}" cy="{EY}" rx="240" ry="240" fill="url(#eh)" opacity=".7"/>'
    b += f'<circle cx="{EX}" cy="{EY}" r="110" fill="url(#earth)" stroke="#bfe8ff" stroke-width="5"/>'
    b += (f'<path d="M{EX - 70} {EY - 40} q30 -40 80 -20 q14 30 -14 50 q-40 10 -66 -30z" fill="#3a9a5a" opacity=".9"/>'
          f'<path d="M{EX + 14} {EY + 30} q40 -10 56 20 q-14 36 -50 26z" fill="#3a9a5a" opacity=".9"/>'
          f'<ellipse cx="{EX - 30}" cy="{EY - 66}" rx="50" ry="12" fill="#fff" opacity=".45"/>'
          f'<path d="M{EX - 110} {EY} A110 110 0 0 0 {EX + 110} {EY}" fill="none" stroke="#000" stroke-width="0"/>')
    # frog with a stopwatch, bottom-left
    fx, fy, s = 290, 1760, 3.0
    hx, hy = fx + 66 * s, fy - 32 * s
    watch = (f'<g transform="translate({hx:.0f} {hy - 40:.0f})"><circle cx="0" cy="0" r="80" fill="#fff3a8" opacity=".25" filter="url(#b14)"/>'
             f'<rect x="-12" y="-82" width="24" height="18" rx="4" fill="#c8a040" stroke="#3a2a10" stroke-width="4"/>'
             f'<circle cx="0" cy="0" r="62" fill="#f6f4ea" stroke="#3a2a10" stroke-width="8"/><circle cx="0" cy="0" r="54" fill="none" stroke="#e0a830" stroke-width="5"/>'
             + ''.join(f'<line x1="{math.cos(math.radians(k * 30)) * 42:.0f}" y1="{math.sin(math.radians(k * 30)) * 42:.0f}" x2="{math.cos(math.radians(k * 30)) * 50:.0f}" y2="{math.sin(math.radians(k * 30)) * 50:.0f}" stroke="#3a2a10" stroke-width="4"/>' for k in range(12)) +
             f'<path d="M0 0 L0 -40" stroke="#d04040" stroke-width="6" stroke-linecap="round"/><path d="M0 0 L28 10" stroke="#3a2a10" stroke-width="5" stroke-linecap="round"/>'
             f'<circle cx="0" cy="0" r="7" fill="#3a2a10"/></g>')
    b += f'<ellipse cx="{fx}" cy="{fy + 4}" rx="140" ry="22" fill="#000" opacity=".45"/>'
    b += frog(fx, fy, s, look=(4, -3), mouth='o', arms='fwd') + watch
    b += darkband(850, 1250, .5)
    b += '<rect width="1080" height="1920" fill="none" stroke="#000" stroke-width="220" opacity=".45" filter="url(#b50)"/>'
    return vpage('#06030a', vsvg(defs, b), [('15 TO 60', 210, 'y'), ('MINUTES', 160, 'w')], top=880)


open(os.path.join(HERE, 'A.html'), 'w', encoding='utf-8').write(make())
print('wrote A')
