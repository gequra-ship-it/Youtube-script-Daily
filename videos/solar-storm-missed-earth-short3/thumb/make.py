# Shorts thumbnail (guideline 16-9 style B) for solar-storm-missed-earth-short3.
# Scene: Earth's orbit as a glowing gold track; the July 2012 cloud explodes across the orbit at a dashed "ghost Earth" where the
# planet used to be, while the real Earth has already moved on along the track (S04, S06). STEREO-A small inside the cloud edge (S07).
# Text IT HIT / EMPTY SPACE (S06 "The danger simply passed through empty space our planet had just passed through.").
# usage: python3 make.py ; then SLUG=solar-storm-missed-earth-short3 python3 tools/build/thumb_shot.py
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
    rng = random.Random(12)
    SX, SY, R = 30, 330, 790          # Sun (partly off the left edge) and Earth's orbit radius
    def orb(deg): return SX + R * math.cos(math.radians(deg)), SY + R * math.sin(math.radians(deg))
    GX, GY = orb(-6)                  # crossing point: ghost Earth, where the cloud hits
    EX, EY = orb(29)                  # real Earth, already moved on
    defs = FILTERS + (
        lin('sky', [(0, '#05030a'), (.5, '#0a0818'), (1, '#030208')]) +
        rad('sunG', SX, SY, 620, [(0, '#fff6dc', .95), (.15, '#ffc860', .6), (.45, '#ff6a2a', .15), (1, '#000', 0)]) +
        rad('sun', SX - 20, SY - 20, 200, [(0, '#ffffff', 1), (.45, '#fff0b0', 1), (.85, '#ffb03a', 1), (1, '#ff8a2a', 1)]) +
        rad('cme', GX + 10, GY, 330, [(0, '#fff0c8', .95), (.25, '#ffa05a', .7), (.6, '#e0406a', .3), (1, '#6a1a7a', 0)]) +
        rad('earth', EX - 25, EY - 25, 95, [(0, '#7ad0ff', 1), (.5, '#2a7ac8', 1), (.85, '#0e3a78', 1), (1, '#06204a', 1)]) +
        halo('eh', EX, EY, 190, inner='#bfe8ff', outer='#3a9aff'))
    b = '<rect width="1080" height="1920" fill="url(#sky)"/>'
    for _ in range(260):
        b += f'<circle cx="{rng.randint(0, 1080)}" cy="{rng.randint(40, 1880)}" r="{rng.choice([1.3, 1.9, 2.6])}" fill="#e8ecff" opacity="{rng.uniform(.15, .75):.2f}"/>'
    b += '<rect width="1080" height="1920" fill="url(#sunG)"/>'
    # orbit: wide soft glow + dashed gold track
    a0, a1 = -42, 48
    arc = f'M{orb(a0)[0]:.0f} {orb(a0)[1]:.0f} A{R} {R} 0 0 1 {orb(a1)[0]:.0f} {orb(a1)[1]:.0f}'
    b += f'<path d="{arc}" fill="none" stroke="#f2d27a" stroke-width="16" opacity=".22" filter="url(#b6)"/>'
    b += f'<path d="{arc}" fill="none" stroke="#f2d27a" stroke-width="5" stroke-dasharray="22 16" opacity=".85"/>'
    # Earth's motion trail from the crossing point to where it is now
    for k in range(40):
        t = k / 40; deg = -6 + 33 * t
        x, y = orb(deg)
        b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{8 + 26 * t:.0f}" fill="#7ad0ff" opacity="{.03 + .1 * t:.2f}" filter="url(#b6)"/>'
    # CME: a cone of plasma from the Sun blowing across the orbit at the crossing point
    ang = math.atan2(GY - SY, GX - SX)
    for k in range(60):
        a = ang + rng.uniform(-.28, .28); L = rng.uniform(300, 1050)
        x2, y2 = SX + math.cos(a) * L, SY + math.sin(a) * L
        cx1, cy1 = SX + math.cos(a + .12) * L * .5, SY + math.sin(a + .12) * L * .5
        col = rng.choice(['#ffd28a', '#ff9a5a', '#ff6a8a', '#ffe9c0'])
        b += f'<path d="M{SX + 170 * math.cos(a):.0f} {SY + 170 * math.sin(a):.0f} Q{cx1:.0f} {cy1:.0f} {x2:.0f} {y2:.0f}" fill="none" stroke="{col}" stroke-width="{rng.uniform(1.5, 5):.1f}" opacity="{rng.uniform(.25, .6):.2f}"/>'
    b += f'<ellipse cx="{GX + 20:.0f}" cy="{GY:.0f}" rx="330" ry="300" fill="url(#cme)" filter="url(#b14)"/>'
    for k in range(7):
        r = 110 + k * 38
        b += f'<path d="M{GX - r * .35:.0f} {GY - r:.0f} A{r} {r} 0 0 1 {GX - r * .35:.0f} {GY + r:.0f}" transform="rotate({math.degrees(ang):.0f} {GX - r * .35 - 40:.0f} {GY:.0f})" fill="none" stroke="#ffc890" stroke-width="{10 - k}" opacity="{.6 - k * .06:.2f}" filter="url(#b3)"/>'
    for k in range(90):
        a = ang + rng.uniform(-.3, .3); L = rng.uniform(450, 1100)
        b += f'<circle cx="{SX + math.cos(a) * L:.0f}" cy="{SY + math.sin(a) * L:.0f}" r="{rng.choice([2, 3, 4])}" fill="#fff0d0" opacity="{rng.uniform(.4, .95):.2f}"/>'
    # ghost Earth: dashed empty circle where the planet used to be
    b += (f'<circle cx="{GX:.0f}" cy="{GY:.0f}" r="78" fill="#000" opacity=".25"/>'
          f'<circle cx="{GX:.0f}" cy="{GY:.0f}" r="78" fill="none" stroke="#ffffff" stroke-width="6" stroke-dasharray="16 12" opacity=".9"/>')
    b += spark(GX - 70, GY - 90, 34, '#ffffff', .95) + spark(GX + 110, GY + 60, 22) + spark(GX + 40, GY - 150, 16)
    # STEREO-A, small, at the cloud's outer edge
    px, py = GX + 120, GY + 200
    b += (f'<g transform="translate({px:.0f} {py:.0f}) rotate(20)"><rect x="-56" y="-9" width="40" height="18" fill="#2b4a8a" stroke="#9fc0ff" stroke-width="2"/>'
          f'<rect x="16" y="-9" width="40" height="18" fill="#2b4a8a" stroke="#9fc0ff" stroke-width="2"/><rect x="-16" y="-16" width="32" height="32" rx="3" fill="#d8b860" stroke="#5a4a20" stroke-width="2"/>'
          f'<circle cx="0" cy="-20" r="7" fill="#e8e8f0" stroke="#5a5a6a" stroke-width="2"/></g>')
    # Sun
    for k in range(40):
        a = k * 9 + rng.uniform(-3, 3); L = rng.uniform(210, 330)
        b += f'<path d="M{SX} {SY} L{SX + math.cos(math.radians(a - 1.3)) * L:.0f} {SY + math.sin(math.radians(a - 1.3)) * L:.0f} L{SX + math.cos(math.radians(a + 1.3)) * L:.0f} {SY + math.sin(math.radians(a + 1.3)) * L:.0f}Z" fill="#fff2c8" opacity=".2" filter="url(#b3)"/>'
    b += f'<circle cx="{SX}" cy="{SY}" r="220" fill="#ffd27a" opacity=".5" filter="url(#b30)"/><circle cx="{SX}" cy="{SY}" r="150" fill="url(#sun)"/>'
    for k in range(30):
        a = rng.uniform(-1.5, 1.5); rr = rng.uniform(0, 130)
        b += f'<circle cx="{SX + math.cos(a) * rr:.0f}" cy="{SY + math.sin(a) * rr:.0f}" r="{rng.uniform(6, 14):.0f}" fill="#ffb84a" opacity=".25"/>'
    b += (f'<path d="M{SX + 110} {SY - 100} q90 -110 150 -10" fill="none" stroke="#ff7a3a" stroke-width="22" opacity=".85" filter="url(#b3)"/>'
          f'<path d="M{SX + 110} {SY - 100} q90 -110 150 -10" fill="none" stroke="#ffe0a0" stroke-width="7"/>')
    # real Earth, safe further along the orbit
    b += f'<ellipse cx="{EX:.0f}" cy="{EY:.0f}" rx="190" ry="190" fill="url(#eh)" opacity=".7"/>'
    b += f'<circle cx="{EX:.0f}" cy="{EY:.0f}" r="68" fill="url(#earth)" stroke="#bfe8ff" stroke-width="4"/>'
    b += (f'<path d="M{EX - 40:.0f} {EY - 30:.0f} q20 -20 46 -10 q10 18 -8 30 q-24 6 -38 -20z" fill="#3a9a5a" opacity=".9"/>'
          f'<path d="M{EX + 10:.0f} {EY + 18:.0f} q24 -6 34 12 q-8 22 -30 16z" fill="#3a9a5a" opacity=".9"/>'
          f'<ellipse cx="{EX - 20:.0f}" cy="{EY - 40:.0f}" rx="30" ry="9" fill="#fff" opacity=".45"/>')
    # small motion arrow ahead of Earth along the orbit
    ax, ay = orb(36); bx, by = orb(40)
    b += f'<path d="M{ax:.0f} {ay:.0f} L{bx:.0f} {by:.0f}" stroke="#bfe8ff" stroke-width="6" stroke-linecap="round"/><circle cx="{bx:.0f}" cy="{by:.0f}" r="7" fill="#bfe8ff"/>'
    b += fireflies(22, 1300, 1880, col='#ffd27a', core='#fff6d6', seed=6)
    # frog, relieved: wiping a sweat drop, looking back up at the explosion
    drop = '<path d="M50 -96 q8 12 0 20 q-10 -2 -6 -12z" fill="#9fe0ff" stroke-width="2.4"/>'
    b += f'<circle cx="300" cy="1640" r="200" fill="#ffd27a" opacity=".1" filter="url(#b30)"/>'
    b += frog(300, 1760, 3.1, look=(3, -4), mouth='smile', arms='lup', front=drop)
    b += darkband(830, 1290, .5)
    b += '<rect width="1080" height="1920" fill="none" stroke="#000" stroke-width="220" opacity=".45" filter="url(#b50)"/>'
    return vpage('#05030a', vsvg(defs, b), [('IT HIT', 124, 'w'), ('EMPTY', 206, 'y'), ('SPACE', 124, 'w')], top=846)


open(os.path.join(HERE, 'A.html'), 'w', encoding='utf-8').write(make())
print('wrote A')
