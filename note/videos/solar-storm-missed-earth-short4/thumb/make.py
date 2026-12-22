# Shorts thumbnail (guideline 16-9 style B) for solar-storm-missed-earth-short4.
# Scene: a train of flat Starlink satellites over the night side of Earth; the storm-heated upper atmosphere has puffed up into a
# thick glowing band and the lower satellites are burning up in it as fireballs (S03-S05). The big flat satellite at the top is
# turned edge-on (S06 low-drag position). Text TRAPPED BY / THICKER AIR (S04 "Thicker air means more drag", S06 "a trap").
# usage: python3 make.py ; then SLUG=solar-storm-missed-earth-short4 python3 tools/build/thumb_shot.py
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


def sat(x, y, s, rot, burn=0.0):
    """flat Starlink-style satellite: thin flat body + one long solar array. burn 0..1 adds a fireball and a trail (moving down-left)."""
    out = ''
    if burn:
        L = 340 * burn * s
        out += (f'<path d="M{x} {y} L{x + L:.0f} {y - L * .75:.0f}" stroke="#ff7a3a" stroke-width="{60 * s:.0f}" stroke-linecap="round" opacity=".5" filter="url(#b14)"/>'
                f'<path d="M{x} {y} L{x + L:.0f} {y - L * .75:.0f}" stroke="url(#trail)" stroke-width="{24 * s:.0f}" stroke-linecap="round"/>'
                f'<circle cx="{x}" cy="{y}" r="{46 * s * burn + 10:.0f}" fill="#ffb060" opacity=".7" filter="url(#b14)"/>')
    out += (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<rect x="-40" y="-10" width="80" height="20" rx="3" fill="#cfd6e0" stroke="#2a3040" stroke-width="3"/>'
            f'<rect x="-30" y="-6" width="60" height="5" fill="#8a94a8"/>'
            f'<line x1="40" y1="0" x2="58" y2="0" stroke="#2a3040" stroke-width="4"/>'
            f'<rect x="58" y="-15" width="150" height="30" fill="#1a3a7a" stroke="#9fc0ff" stroke-width="3"/>'
            + ''.join(f'<line x1="{58 + k * 15}" y1="-15" x2="{58 + k * 15}" y2="15" stroke="#4a7ad0" stroke-width="1.5"/>' for k in range(1, 10)) +
            '<line x1="58" y1="0" x2="208" y2="0" stroke="#4a7ad0" stroke-width="1.5"/></g>')
    if burn:
        out += (f'<circle cx="{x}" cy="{y}" r="{70 * s * burn:.0f}" fill="#ff8a3a" opacity="{.45 * burn:.2f}" filter="url(#b6)"/>'
                f'<circle cx="{x}" cy="{y}" r="{22 * s:.0f}" fill="#fff6d6" opacity=".95"/>')
    return out


def make():
    rng = random.Random(21)
    EX, EY, ER = 540, 2560, 1820     # Earth (limb near y 740)
    defs = FILTERS + (
        lin('sky', [(0, '#03020a'), (.4, '#0a0620'), (1, '#120830')]) +
        rad('atm', EX, EY, ER + 220, [(0, '#000', 0), (.86, '#ff7a3a', 0), (.89, '#ffb070', .95), (.925, '#ff5a8a', .6), (.96, '#a03ad0', .25), (1, '#3a1a8a', 0)]) +
        rad('earth', EX, EY - 1500, 1900, [(0, '#0e2a5a', 1), (.35, '#071834', 1), (1, '#02060e', 1)]) +
        '<linearGradient id="trail" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#fff6d6"/><stop offset=".3" stop-color="#ffb060"/>'
        '<stop offset="1" stop-color="#ff3a6a" stop-opacity="0"/></linearGradient>' +
        halo('h', 640, 360, 360, inner='#fff0e0', outer='#ff9a6a'))
    b = '<rect width="1080" height="1920" fill="url(#sky)"/>'
    for _ in range(230):
        b += f'<circle cx="{rng.randint(0, 1080)}" cy="{rng.randint(40, 760)}" r="{rng.choice([1.3, 1.9, 2.6])}" fill="#eae6ff" opacity="{rng.uniform(.2, .8):.2f}"/>'
    # puffed-up, storm-heated atmosphere: thick band plus billowing blobs along the limb
    b += f'<circle cx="{EX}" cy="{EY}" r="{ER + 220}" fill="url(#atm)"/>'
    for k in range(26):
        a = math.radians(-90 + rng.uniform(-24, 24)); rr = ER + rng.uniform(40, 130)
        x, y = EX + math.cos(a) * rr, EY + math.sin(a) * rr
        b += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rng.randint(70, 150)}" ry="{rng.randint(30, 60)}" fill="{rng.choice(["#ff9a5a", "#ff6a8a", "#ffc070"])}" opacity="{rng.uniform(.12, .28):.2f}" filter="url(#b14)"/>'
    b += f'<circle cx="{EX}" cy="{EY}" r="{ER}" fill="url(#earth)"/>'
    b += f'<circle cx="{EX}" cy="{EY}" r="{ER}" fill="none" stroke="#ffd0a0" stroke-width="5" opacity=".8" filter="url(#b3)"/>'
    # city lights and clouds on the night side
    for _ in range(260):
        x, y = rng.randint(0, 1080), rng.randint(790, 1900)
        if math.hypot(x - EX, y - EY) < ER - 25:
            b += f'<circle cx="{x}" cy="{y}" r="{rng.choice([1.5, 2, 2.8])}" fill="#ffd27a" opacity="{rng.uniform(.35, .9):.2f}"/>'
    for _ in range(14):
        b += f'<ellipse cx="{rng.randint(0, 1080)}" cy="{rng.randint(860, 1850)}" rx="{rng.randint(80, 200)}" ry="{rng.randint(14, 30)}" fill="#8aa0d0" opacity=".08" filter="url(#b6)"/>'
    # the satellite train: upper ones still flying, lower ones burning up in the thick air
    b += '<ellipse cx="640" cy="360" rx="360" ry="360" fill="url(#h)" opacity=".35"/>'
    train = [(1010, 120, .55, -8, 0), (900, 200, .7, -10, 0), (640, 360, 1.45, -14, .12), (380, 520, .85, -18, .55),
             (230, 620, .7, -22, .8), (110, 690, .55, -26, 1.0), (960, 500, .5, -12, .4), (820, 640, .5, -14, .85)]
    for (x, y, s, r, burn) in sorted(train, key=lambda t: t[2]):
        b += sat(x, y, s, r, burn)
    b += spark(690, 300, 30, '#ffffff', .95) + spark(400, 470, 20) + spark(150, 640, 18) + spark(860, 600, 16)
    b += fireflies(24, 600, 800, col='#ffb070', core='#fff6d6', seed=7)
    # frog on the right, pointing up at the falling satellites
    cap = ('<path d="M-30 -78 q36 -30 74 0z" fill="#3a5ad0" stroke-width="3"/><path d="M40 -80 l34 4 q-6 8 -34 6z" fill="#2a3a9a" stroke-width="2.6"/>')
    b += f'<circle cx="800" cy="1640" r="200" fill="#ffd27a" opacity=".08" filter="url(#b30)"/>'
    b += f'<ellipse cx="800" cy="1764" rx="140" ry="22" fill="#000" opacity=".45"/>'
    b += frog(800, 1760, 3.0, look=(-3, -4), mouth='o', flip=True, arms='lup', head=cap)
    b += darkband(850, 1250, .5)
    b += '<rect width="1080" height="1920" fill="none" stroke="#000" stroke-width="220" opacity=".45" filter="url(#b50)"/>'
    return vpage('#03020a', vsvg(defs, b), [('TRAPPED BY', 138, 'w'), ('THICKER AIR', 150, 'y')], top=900)


open(os.path.join(HERE, 'A.html'), 'w', encoding='utf-8').write(make())
print('wrote A')
