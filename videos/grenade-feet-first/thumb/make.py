# Long-form thumbnails for grenade-feet-first (guideline 16-6, brief tools/briefs/thumb_art.md).
# A: intuitive - a real grenade burst: sharp flash, small grey puff, a spray of hot steel shards and shock-wave rings; helmeted frog peeks
#    over sandbags. Text NOT A FIREBALL (script: "Real fragmentation grenades do not [make a fireball] ... a puff of grey smoke, and a spray of metal").
# B: painting homage (Magritte, The Son of Man) - frog in bowler hat and overcoat before a sea wall, a pomegranate floating in front of its face;
#    a cut pomegranate and a pineapple grenade on the wall. Text IT MEANS POMEGRANATE (script: "grenade comes from the French word for pomegranate").
# C: intuitive - side view at ground level: frog lying flat, sneaker soles toward a pineapple grenade, head (helmet) farthest away, the
#    fragment cone rising over it. Text WHICH END FIRST? (question; picture answers it: feet toward the blast, head farthest away).
# usage: python3 videos/grenade-feet-first/thumb/make.py ; then SLUG=grenade-feet-first python3 tools/build/thumb_shot.py
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'tools'))
from thumb_lib import page, svg, lin, rad, stars, spark, blobs

INK = '#1d2b1c'; GREEN = '#6aa55a'; DKG = '#4d8a4a'
FILTERS = ''.join(f'<filter id="b{s}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{s}"/></filter>'
                  for s in (2, 3, 6, 14, 30, 50))


def frog(x, y, s, look=(0, 0), mouth='o', flip=False, arms='down', back='', head='', front='', arm_col=GREEN):
    """the notebook frog (tools/assets/frog.svg), feet at (x, y), height ~82*s. look = pupil offset (clamped inside the eye white)."""
    lx, ly = look; d = math.hypot(lx, ly)
    if d > 5: lx, ly = lx * 5 / d, ly * 5 / d
    sx = -s if flip else s
    arm = {'down': ('M-34 -22 q-14 6 -16 22', 'M38 -22 q14 6 16 22'),
           'up': ('M-34 -24 q-20 -8 -24 -36', 'M38 -24 q20 -8 24 -36'),
           'fwd': ('M-34 -22 q-18 0 -26 -10', 'M38 -22 q20 0 28 -10'),
           'none': ('', '')}[arms]
    def a(p): return (f'<path d="{p}" fill="none" stroke-width="7.5"/><path d="{p}" fill="none" stroke="{arm_col}" stroke-width="3.4"/>') if p else ''
    mouths = {'o': f'<ellipse cx="6" cy="-43" rx="6" ry="7.5" fill="#5a2324" stroke-width="3"/><ellipse cx="6" cy="-40" rx="3.5" ry="3" fill="#d9707a" stroke="none"/>',
              'worry': '<path d="M-4 -40 q10 -8 20 0" fill="none" stroke-width="3.4"/>',
              'none': ''}
    return (f'<g transform="translate({x} {y}) scale({sx} {s})" stroke="{INK}" stroke-linejoin="round" stroke-linecap="round">{back}'
            f'<ellipse cx="-22" cy="4" rx="16" ry="9" fill="{DKG}" stroke-width="3.2"/><ellipse cx="22" cy="4" rx="16" ry="9" fill="{DKG}" stroke-width="3.2"/>'
            f'<path d="M-34 0 q-6 -64 34 -70 q40 -2 42 62 q0 10 -6 12 q-36 6 -70 -4z" fill="{GREEN}" stroke-width="4"/>'
            f'<ellipse cx="2" cy="-12" rx="22" ry="20" fill="#9cc98a" stroke="none" opacity=".7"/>'
            f'{head}'
            f'<circle cx="-10" cy="-66" r="13.5" fill="#f4f5ea" stroke-width="3.2"/><circle cx="{-10 + lx:.1f}" cy="{-66 + ly:.1f}" r="5.5" fill="{INK}" stroke="none"/>'
            f'<circle cx="22" cy="-66" r="13.5" fill="#f4f5ea" stroke-width="3.2"/><circle cx="{22 + lx:.1f}" cy="{-66 + ly:.1f}" r="5.5" fill="{INK}" stroke="none"/>'
            f'<circle cx="{-10 + lx - 2:.1f}" cy="{-66 + ly - 2:.1f}" r="1.6" fill="#fff" stroke="none"/><circle cx="{22 + lx - 2:.1f}" cy="{-66 + ly - 2:.1f}" r="1.6" fill="#fff" stroke="none"/>'
            f'<path d="M-22 -84 q8 -6 16 -2 M16 -86 q8 -4 16 2" fill="none" stroke-width="3"/>'   # worried brows
            f'<ellipse cx="-24" cy="-48" rx="6" ry="3.5" fill="#e88a8a" stroke="none" opacity=".55"/><ellipse cx="34" cy="-48" rx="6" ry="3.5" fill="#e88a8a" stroke="none" opacity=".55"/>'
            f'{mouths[mouth]}{a(arm[0])}{a(arm[1])}{front}</g>')


def helmet(cx=6, by=-80, w=46, strap=True):
    """olive steel helmet sitting on top of the frog's head (frog-local units); brim at y=by"""
    return (f'<path d="M{cx - w} {by} q2 -46 {w} -48 q{w - 2} 2 {w} 48z" fill="#5f6b3e" stroke-width="3.4"/>'
            f'<path d="M{cx - w + 10} {by - 10} q6 -30 {w - 14} -34" fill="none" stroke="#9aa86a" stroke-width="5" opacity=".8"/>'
            f'<path d="M{cx - w + 14} {by - 22} l{2 * w - 28} 0 M{cx - w + 24} {by - 36} l{2 * w - 48} 0 M{cx - 20} {by - 4} l8 -40 M{cx + 14} {by - 4} l-6 -40" stroke="#3a4226" stroke-width="1.8" opacity=".7"/>'
            f'<ellipse cx="{cx}" cy="{by}" rx="{w + 8}" ry="7" fill="#4c5632" stroke-width="3"/>'
            + (f'<path d="M{cx - w + 2} {by + 4} q-6 26 6 40 M{cx + w - 2} {by + 4} q8 26 -4 40" fill="none" stroke="#3b3524" stroke-width="3.2"/>' if strap else ''))


def grenade(x, y, s, lever=True, glow='#ffb060'):
    """pineapple-style grenade standing on its base, base centre at (x, y), height ~ 150*s px. light from upper left, warm rim on the right."""
    gid = f'gr{int(x)}{int(y)}'
    o = (f'<defs>{rad(gid + "b", -22, -84, 90, [(0, "#a7ae84", 1), (.45, "#5d6644", 1), (1, "#23281a", 1)])}'
         f'<clipPath id="{gid}c"><ellipse cx="0" cy="-62" rx="48" ry="60"/></clipPath></defs>'
         f'<g transform="translate({x} {y}) scale({s})" stroke="#14170f" stroke-linejoin="round">'
         f'<ellipse cx="4" cy="2" rx="52" ry="9" fill="#000" opacity=".45" stroke="none"/>'
         f'<ellipse cx="0" cy="-62" rx="48" ry="60" fill="url(#{gid}b)" stroke-width="3.5"/>'
         f'<g clip-path="url(#{gid}c)">')
    for r in range(7):            # raised segments (the "pineapple" grooves)
        yc = -116 + r * 17
        for c in range(-4, 5):
            xc = c * 13 * math.cos((yc + 62) / 60 * 1.2) * 1.0
            w = 11 * max(.35, math.cos((xc) / 50 * 1.3)); h = 13
            lit = max(0, 1 - math.hypot(xc + 20, yc + 90) / 110)
            o += (f'<rect x="{xc - w / 2:.1f}" y="{yc:.1f}" width="{w:.1f}" height="{h}" rx="3" fill="#2b3120" opacity=".55" stroke="none"/>'
                  f'<rect x="{xc - w / 2 + .8:.1f}" y="{yc + .5:.1f}" width="{w - 2.4:.1f}" height="{h - 3}" rx="2.5" fill="#{int(0x60 + 0x50 * lit):02x}{int(0x68 + 0x50 * lit):02x}{int(0x46 + 0x40 * lit):02x}" stroke="none"/>')
    o += (f'<ellipse cx="44" cy="-58" rx="10" ry="52" fill="{glow}" opacity=".55" stroke="none" filter="url(#b3)"/>'
          f'<ellipse cx="-24" cy="-92" rx="14" ry="9" fill="#eef0d8" opacity=".55" stroke="none" filter="url(#b2)"/></g>'
          f'<ellipse cx="0" cy="-62" rx="48" ry="60" fill="none" stroke-width="3.5"/>'
          # fuse head, lever (spoon), pin ring
          f'<rect x="-14" y="-140" width="28" height="22" rx="4" fill="#7a7f78" stroke-width="3"/>'
          f'<rect x="-10" y="-150" width="20" height="12" rx="3" fill="#9a9f98" stroke-width="2.6"/>'
          f'<path d="M-6 -146 l12 0" stroke="#d8dcd8" stroke-width="2"/>')
    if lever:
        o += (f'<path d="M10 -146 q30 -4 34 18 q6 30 -2 60 l-6 -2 q6 -28 0 -54 q-4 -14 -26 -14z" fill="#8a8f88" stroke-width="2.8"/>'
              f'<circle cx="-30" cy="-140" r="13" fill="none" stroke="#c8ccc4" stroke-width="4"/><circle cx="-30" cy="-140" r="13" fill="none" stroke="#14170f" stroke-width="1.4"/>')
    return o + '</g>'


def shard(x, y, sz, ang, hot, rng, streak=True):
    """one irregular steel fragment at (x, y) flying in direction ang (rad), with a motion streak behind it"""
    o = ''
    if streak:
        L = sz * rng.uniform(4, 9)
        bx, by = x - math.cos(ang) * L, y - math.sin(ang) * L
        px, py = -math.sin(ang) * sz * .35, math.cos(ang) * sz * .35
        o += f'<path d="M{x + px:.1f} {y + py:.1f} L{bx:.1f} {by:.1f} L{x - px:.1f} {y - py:.1f}Z" fill="{"#ffb25a" if hot else "#c9d2d8"}" opacity="{.5 if hot else .28}"/>'
    pts = []
    n = rng.choice([3, 4, 4, 5])
    for k in range(n):
        a = ang + k * 2 * math.pi / n + rng.uniform(-.5, .5); r = sz * rng.uniform(.5, 1.1)
        pts.append(f'{x + math.cos(a) * r:.1f},{y + math.sin(a) * r * .7:.1f}')
    if hot:
        o += f'<polygon points="{" ".join(pts)}" fill="#ffd9a0" stroke="#ff8a30" stroke-width="{max(1, sz * .18):.1f}"/>'
    else:
        o += (f'<polygon points="{" ".join(pts)}" fill="{rng.choice(["#6d757c", "#7f878e", "#5a6168"])}" stroke="#20252a" stroke-width="{max(1, sz * .14):.1f}"/>'
              f'<polyline points="{" ".join(pts[:2])}" fill="none" stroke="#eef3f6" stroke-width="{max(1, sz * .16):.1f}" opacity=".9"/>')
    return o


# ---------------------------------------------------------------- A: intuitive - NOT A FIREBALL
def thumb_a():
    rng = random.Random(7)
    BX, BY = 1250, 650      # burst centre (grenade lay at ground y ~700)
    HY = 720                # horizon
    defs = FILTERS + (
        lin('aSky', [(0, '#16191c'), (.5, '#2c3134'), (.82, '#5a5546'), (1, '#7a6648')]) +
        lin('aGround', [(0, '#4a4632'), (.25, '#35321f'), (1, '#121309')]) +
        rad('aFlash', BX, BY, 520, [(0, '#ffffff', 1), (.06, '#fff4d8', .95), (.18, '#ffc070', .55), (.45, '#d07030', .16), (1, '#000', 0)]) +
        rad('aGlowG', BX, BY + 60, 700, [(0, '#ffb060', .55), (.4, '#a05a20', .18), (1, '#000', 0)]) +
        rad('aSmoke', BX - 20, BY - 60, 170, [(0, '#c7c9c6', .95), (.6, '#8d918f', .9), (1, '#5a5e5e', 0)]) +
        rad('aVig', 960, 560, 1200, [(0, '#000', 0), (.6, '#000', 0), (1, '#000', .7)]))
    b = '<rect width="1920" height="1080" fill="url(#aSky)"/>'
    b += blobs(16, 0, 60, 1920, 420, '#454a4c', .15, .35, 120, 320)       # heavy cloud layer
    b += blobs(10, 700, 380, 1920, 640, '#6a6050', .1, .25, 120, 300)
    # far hills + broken tree line
    b += f'<path d="M0 {HY} L0 640 q160 -40 320 -10 q200 -50 420 -6 q240 -40 480 0 q260 -46 700 -8 L1920 {HY}z" fill="#2c2e26"/>'
    for k in range(14):
        tx = rng.randint(40, 1880); th = rng.randint(30, 80)
        b += f'<path d="M{tx} {HY - 30} l0 {-th} M{tx} {HY - 30 - th * .6:.0f} l{rng.randint(-18, 18)} {-rng.randint(10, 24)}" stroke="#1c1e18" stroke-width="{rng.choice([3, 4, 5])}" stroke-linecap="round"/>'
    b += f'<rect y="{HY - 40}" width="1920" height="{1080 - HY + 40}" fill="url(#aGround)"/>'
    b += f'<path d="M0 {HY - 40} q480 -16 960 -6 q480 -10 960 4" fill="none" stroke="#6a6248" stroke-width="3" opacity=".5"/>'
    # ground glow from the flash
    b += f'<ellipse cx="{BX}" cy="{BY + 70}" rx="760" ry="180" fill="url(#aGlowG)"/>'
    b += '<rect width="1920" height="1080" fill="url(#aFlash)"/>'
    # shock-wave rings on the ground + dust kicked up at the ring edge
    for k, (rx, op) in enumerate(((170, .9), (320, .65), (480, .42), (660, .24))):
        b += f'<ellipse cx="{BX}" cy="{BY + 66}" rx="{rx}" ry="{rx * .16:.0f}" fill="none" stroke="#ffe2b0" stroke-width="{7 - k}" opacity="{op}" filter="url(#b2)"/>'
        b += f'<ellipse cx="{BX}" cy="{BY + 66}" rx="{rx}" ry="{rx * .16:.0f}" fill="none" stroke="#fff6e0" stroke-width="2" opacity="{op}"/>'
    for k in range(26):
        a = rng.uniform(0, 2 * math.pi); rx = 320
        dx, dy = BX + math.cos(a) * rx, BY + 66 + math.sin(a) * rx * .16
        b += f'<ellipse cx="{dx:.0f}" cy="{dy - 14:.0f}" rx="{rng.randint(24, 50)}" ry="{rng.randint(12, 24)}" fill="#8a7a5a" opacity="{rng.uniform(.15, .35):.2f}" filter="url(#b6)"/>'
    # small grey puff (the real "explosion"), rising a little
    for k in range(13):
        a = rng.uniform(math.pi, 2 * math.pi); r = rng.uniform(10, 95)
        cx, cy = BX + math.cos(a) * r * 1.1, BY - 30 + math.sin(a) * r * .9
        rr = rng.randint(50, 92)
        b += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{rr}" fill="#6f7472" opacity=".95" stroke="#4a4e4e" stroke-width="3"/><circle cx="{cx - rr * .25:.0f}" cy="{cy - rr * .3:.0f}" r="{rr * .7:.0f}" fill="#b2b4ae" opacity=".55"/>'
    b += f'<ellipse cx="{BX - 10}" cy="{BY - 50}" rx="150" ry="120" fill="url(#aSmoke)" opacity=".55"/>'
    b += f'<ellipse cx="{BX + 60}" cy="{BY - 40}" rx="120" ry="90" fill="#ffb060" opacity=".25" filter="url(#b14)"/>'
    # sharp flash star
    for k in range(18):
        a = math.radians(k * 20 + rng.uniform(-6, 6)); L = rng.uniform(150, 260) if k % 2 == 0 else rng.uniform(60, 120)
        if math.sin(a) > .2: L *= .35          # the ground cuts off the downward rays
        w = math.radians(1.6)
        b += f'<path d="M{BX} {BY} L{BX + math.cos(a - w) * L:.0f} {BY + math.sin(a - w) * L:.0f} L{BX + math.cos(a) * L * 1.04:.0f} {BY + math.sin(a) * L * 1.04:.0f} L{BX + math.cos(a + w) * L:.0f} {BY + math.sin(a + w) * L:.0f}Z" fill="#fff8e6" opacity=".8"/>'
    b += f'<circle cx="{BX}" cy="{BY}" r="70" fill="#fff6dc" filter="url(#b14)"/><circle cx="{BX}" cy="{BY}" r="34" fill="#ffffff"/>'
    # the spray of steel: hundreds of fragments in an upward cone (the ground blocks the downward half)
    for k in range(330):
        a = math.radians(rng.uniform(-178, -2) if rng.random() < .9 else rng.uniform(-2, 8) * rng.choice([1, -1]) + rng.choice([0, 180]))
        d = 90 + rng.random() ** .8 * 760
        x, y = BX + math.cos(a) * d * 1.15, BY + math.sin(a) * d * .82
        if x < 1000 and y < 470: continue       # keep the text area clear
        if x > 1640 and y > 900: continue       # bottom-right corner stays empty
        hot = d < 260 or rng.random() < .18
        b += shard(x, y, rng.uniform(4, 9) + (d / 760) * 7, a, hot, rng)
    # a few big near-camera fragments (depth), blurred
    for (x, y, sz, ang) in ((1700, 190, 34, -30), (1560, 470, 22, -15), (1010, 560, 18, -160), (1830, 640, 26, -5)):
        b += f'<g filter="url(#b2)">{shard(x, y, sz, math.radians(ang), False, rng)}</g>'
    # sandbag wall (cover) bottom-left with the frog peeking over it
    b += '<ellipse cx="560" cy="1060" rx="480" ry="70" fill="#000" opacity=".45" filter="url(#b14)"/>'
    frog_back = ''
    b += frog(600, 1010, 3.2, look=(5, -1.5), mouth='o', arms='fwd', head=helmet(), flip=False)
    bags = ''
    for row, (y0, n, x0) in enumerate(((1040, 6, 210), (968, 5, 260), (900, 4, 330))):
        for i in range(n):
            x = x0 + i * 150 + rng.randint(-6, 6); yy = y0 + rng.randint(-4, 4)
            bags += (f'<path d="M{x - 78} {yy} q-6 -50 30 -56 q48 -8 96 0 q34 6 28 56 q-4 18 -76 18 q-74 0 -78 -18z" fill="#8a7b56" stroke="#2a2416" stroke-width="5"/>'
                     f'<path d="M{x - 62} {yy - 40} q60 -10 118 0" fill="none" stroke="#c4b282" stroke-width="6" opacity=".7"/>'
                     f'<path d="M{x + 40} {yy - 50} q-24 22 -8 50" fill="none" stroke="#5a4e34" stroke-width="3" opacity=".7"/>'
                     f'<path d="M{x + 72} {yy - 30} q10 18 0 30" fill="none" stroke="#ffb060" stroke-width="5" opacity=".55"/>')
    b += bags
    b += '<path d="M0 1062 q400 -12 1000 0 L1000 1080 L0 1080z" fill="#16150d"/>'
    # fragments pinging off the bags: little sparks
    for (x, y) in ((880, 860), (760, 905), (930, 960)):
        b += spark(x, y, 18, '#ffe2a8', .95) + f'<circle cx="{x}" cy="{y}" r="16" fill="#ffb060" opacity=".45" filter="url(#b6)"/>'
    b += spark(1480, 300, 20) + spark(1110, 420, 14) + spark(1760, 520, 16)
    b += '<rect width="1920" height="1080" fill="url(#aVig)"/>'
    return page('#16191c', svg(defs, b), [('NOT A', 150, 'w'), ('FIREBALL', 196, 'y')], outline='#0b0c0a', top=46)


# ---------------------------------------------------------------- B: Magritte "The Son of Man" homage - IT MEANS POMEGRANATE
def pomegranate(x, y, r, gid, leaves=True):
    o = (f'<defs>{rad(gid, x - r * .35, y - r * .4, r * 1.5, [(0, "#ff8a7a", 1), (.25, "#e0303a", 1), (.7, "#9a1426", 1), (1, "#4a0812", 1)])}</defs>'
         f'<g stroke="#2a0a0e" stroke-linejoin="round" stroke-linecap="round">'
         f'<circle cx="{x}" cy="{y}" r="{r * 1.25:.0f}" fill="#ffb090" opacity=".25" stroke="none" filter="url(#b30)"/>'
         f'<path d="M{x - r} {y} q0 {-r * .98:.0f} {r} {-r} q{r * 1.02:.0f} 0 {r * 1.02:.0f} {r} q0 {r * 1.02:.0f} {-r * 1.02:.0f} {r * .96:.0f} q{-r} 0 {-r} {-r * .96:.0f}z" fill="url(#{gid})" stroke-width="{r * .05:.1f}"/>'
         f'<path d="M{x - r * .55:.0f} {y - r * .55:.0f} q{r * .2:.0f} {-r * .25:.0f} {r * .5:.0f} {-r * .3:.0f}" fill="none" stroke="#ffe0d0" stroke-width="{r * .09:.1f}" opacity=".8"/>'
         f'<path d="M{x + r * .9:.0f} {y - r * .3:.0f} q{r * .12:.0f} {r * .5:.0f} {-r * .2:.0f} {r * .95:.0f}" fill="none" stroke="#ffd2a0" stroke-width="{r * .06:.1f}" opacity=".55"/>'
         + ''.join(f'<ellipse cx="{x + r * dx:.0f}" cy="{y + r * dy:.0f}" rx="{r * .16:.0f}" ry="{r * .1:.0f}" fill="#f0a060" opacity=".22" stroke="none"/>' for dx, dy in ((-.5, .1), (.3, .45), (.55, -.1), (-.1, .6), (-.6, -.3), (.1, -.5))) +
         # crown (calyx)
         f'<path d="M{x - r * .26:.0f} {y - r * .9:.0f} l{-r * .1:.0f} {-r * .42:.0f} l{r * .14:.0f} {r * .16:.0f} l{r * .08:.0f} {-r * .3:.0f} l{r * .14:.0f} {r * .24:.0f} l{r * .14:.0f} {-r * .24:.0f} l{r * .08:.0f} {r * .3:.0f} l{r * .14:.0f} {-r * .16:.0f} l{-r * .1:.0f} {r * .42:.0f}z" fill="#9a2a30" stroke-width="{r * .04:.1f}"/>'
         f'<ellipse cx="{x}" cy="{y - r * .9:.0f}" rx="{r * .2:.0f}" ry="{r * .06:.0f}" fill="#5a1018" stroke="none"/>')
    if leaves:
        o += (f'<g transform="translate({x + r * .35:.0f} {y - r * 1.05:.0f}) scale(.6) translate({-x:.0f} {-y + r * 1.15:.0f})">'
              f'<path d="M{x + r * .1:.0f} {y - r * 1.15:.0f} q{r * .5:.0f} {-r * .5:.0f} {r * 1.0:.0f} {-r * .3:.0f} q{-r * .45:.0f} {r * .45:.0f} {-r * 1.0:.0f} {r * .3:.0f}z" fill="#4f7a3a" stroke-width="{r * .035:.1f}"/>'
              f'<path d="M{x + r * .1:.0f} {y - r * 1.15:.0f} q{r * .45:.0f} {-r * .15:.0f} {r * .9:.0f} {-r * .28:.0f}" fill="none" stroke="#a6c88a" stroke-width="{r * .025:.1f}"/>'
              f'<path d="M{x - r * .05:.0f} {y - r * 1.12:.0f} q{-r * .45:.0f} {-r * .55:.0f} {-r * .85:.0f} {-r * .35:.0f} q{r * .35:.0f} {r * .45:.0f} {r * .85:.0f} {r * .35:.0f}z" fill="#3f6a30" stroke-width="{r * .035:.1f}"/></g>')
    return o + '</g>'


def thumb_b():
    rng = random.Random(3)
    HY = 700
    defs = FILTERS + (
        lin('bSky', [(0, '#5c666e'), (.45, '#8f9aa0'), (1, '#c9cfcc')]) +
        lin('bSea', [(0, '#5a6c72'), (.4, '#3e4e56'), (1, '#28343c')]) +
        lin('bWall', [(0, '#b4aa96'), (.08, '#8e8574'), (1, '#4e483e')]) +
        lin('bCoat', [(0, '#4a4f56'), (1, '#24272c')], x2=1, y2=1) +
        rad('bLight', 1380, 520, 760, [(0, '#fff2d8', .55), (.4, '#e8dcc0', .18), (1, '#000', 0)]) +
        rad('bVig', 960, 540, 1150, [(0, '#000', 0), (.6, '#000', 0), (1, '#000', .55)]))
    b = '<rect width="1920" height="1080" fill="url(#bSky)"/>'
    # Magritte's low, heavy clouds
    for k in range(26):
        cx, cy = rng.randint(-100, 2000), rng.randint(40, 600); rx = rng.randint(140, 340)
        sh = rng.choice(['#6e777e', '#7a838a', '#a7aeb0', '#b9bfbe'])
        b += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{rx * .32:.0f}" fill="{sh}" opacity="{rng.uniform(.35, .7):.2f}" filter="url(#b14)"/>'
        b += f'<ellipse cx="{cx - rx * .15:.0f}" cy="{cy - rx * .1:.0f}" rx="{rx * .6:.0f}" ry="{rx * .16:.0f}" fill="#dfe3e0" opacity=".25" filter="url(#b6)"/>'
    b += '<rect width="1920" height="1080" fill="url(#bLight)"/>'
    # sea
    b += f'<rect y="{HY}" width="1920" height="{1080 - HY}" fill="url(#bSea)"/>'
    b += f'<rect y="{HY - 2}" width="1920" height="4" fill="#d9dedb" opacity=".6"/>'
    for k in range(60):
        y = HY + 8 + (rng.random() ** 1.6) * 200; x = rng.randint(0, 1920); w = 20 + (y - HY) * .5
        b += f'<path d="M{x} {y:.0f} q{w / 2:.0f} -4 {w:.0f} 0" fill="none" stroke="#c9d2d2" stroke-width="{1.5 + (y - HY) / 80:.1f}" opacity="{rng.uniform(.2, .5):.2f}"/>'
    b += f'<ellipse cx="1380" cy="{HY + 40}" rx="420" ry="30" fill="#e8ecea" opacity=".25" filter="url(#b14)"/>'
    # low stone sea wall
    WY = 820
    b += f'<rect y="{WY}" width="1920" height="{1080 - WY}" fill="url(#bWall)"/>'
    b += f'<rect y="{WY - 18}" width="1920" height="24" fill="#c4baa4"/><rect y="{WY + 6}" width="1920" height="6" fill="#3a352c" opacity=".55"/>'
    for row in range(5):
        y = WY + 12 + row * 52
        for i in range(-1, 14):
            x = i * 150 + (75 if row % 2 else 0) + rng.randint(-6, 6)
            b += f'<rect x="{x}" y="{y}" width="146" height="48" rx="6" fill="#{rng.choice(["7a7262", "6e6758", "857c6a", "625c4f"])}" stroke="#3a352c" stroke-width="3" opacity=".75"/>'
    b += f'<rect y="{WY}" width="1920" height="{1080 - WY}" fill="#000" opacity=".18"/>'
    # on the wall: a cut pomegranate (seeds) and a pineapple grenade - the look-alikes
    px, py = 760, WY - 14
    b += f'<ellipse cx="{px + 70}" cy="{py + 4}" rx="190" ry="16" fill="#000" opacity=".35" filter="url(#b6)"/>'
    b += (f'<g stroke="#2a0a0e" stroke-linejoin="round"><path d="M{px - 100} {py} q0 -120 100 -120 q100 0 100 120z" fill="#a8202e" stroke-width="4"/>'
          f'<path d="M{px - 86} {py - 4} q0 -102 86 -102 q86 0 86 102z" fill="#f2dcc0" stroke-width="2"/>'
          f'<path d="M{px} {py - 104} l0 100 M{px - 60} {py - 76} l40 70 M{px + 60} {py - 76} l-40 70" stroke="#e8c8a0" stroke-width="5"/>')
    for k in range(90):
        a = rng.uniform(math.pi * 1.04, math.pi * 1.96); r = rng.uniform(10, 80)
        sx_, sy_ = px + math.cos(a) * r, py - 8 + math.sin(a) * r * 1.12
        b += f'<ellipse cx="{sx_:.0f}" cy="{sy_:.0f}" rx="7.5" ry="6" fill="#d0203a" stroke="#6a0c18" stroke-width="1.2"/><circle cx="{sx_ - 2:.0f}" cy="{sy_ - 2:.0f}" r="1.6" fill="#ffd0d4" stroke="none"/>'
    b += '</g>'
    b += grenade(960, WY - 8, 1.05, lever=True, glow='#f0d8b0')
    # the frog in Magritte's bowler hat and overcoat, a pomegranate floating in front of its face
    FX, FY, S = 1370, 1028, 3.9
    b += f'<ellipse cx="{FX + 10}" cy="{FY + 10}" rx="260" ry="34" fill="#000" opacity=".4" filter="url(#b14)"/>'
    b += f'<ellipse cx="{FX}" cy="{FY - 200}" rx="330" ry="300" fill="#fff4dc" opacity=".14" filter="url(#b50)"/>'
    coat = ('<path d="M-36 -30 q-6 20 -4 34 q38 10 76 2 q4 -18 -2 -38 q-16 -10 -36 -10 q-20 0 -34 12z" fill="url(#bCoat)" stroke-width="3.6"/>'
            '<path d="M-6 -40 l8 20 l8 -20z" fill="#f2f0ea" stroke-width="2.2"/>'
            '<path d="M2 -21 l-4 6 l4 16 l4 -16z" fill="#b0262e" stroke-width="2"/><path d="M-1 -26 l6 0 l-3 5z" fill="#b0262e" stroke-width="1.8"/>'
            '<path d="M-24 -36 l18 22 M30 -36 l-20 22" fill="none" stroke="#14161a" stroke-width="2.4"/>'
            '<path d="M-20 -10 l0 6 M28 -10 l0 6" stroke="#6a6e74" stroke-width="2"/>')
    bowler = ('<path d="M-30 -84 q0 -40 36 -40 q36 0 36 40z" fill="#202226" stroke-width="3.2"/>'
              '<path d="M-22 -100 q6 -18 24 -20" fill="none" stroke="#6a6e78" stroke-width="4" opacity=".8"/>'
              '<path d="M-30 -88 l72 0" stroke="#3a3c42" stroke-width="5"/>'
              '<path d="M-44 -82 q50 -10 100 0 q-6 7 -50 7 q-44 0 -50 -7z" fill="#202226" stroke-width="3"/>')
    b += frog(FX, FY, S, look=(-1, -5), mouth='worry', arms='down', head=bowler + coat, arm_col='#34383e')
    b += pomegranate(FX + 6 * S, FY - 28 * S, 24 * S, 'bPom')
    b += spark(FX + 150, FY - 330, 16, '#fff6e0', .85) + spark(1700, 380, 18, '#ffffff', .7) + spark(FX - 120, FY - 170, 10, '#fff6e0', .7)
    b += '<rect width="1920" height="1080" fill="url(#bVig)"/>'
    return page('#5c666e', svg(defs, b), [('IT MEANS', 140, 'w'), ('POMEGRANATE', 132, 'y')], outline='#14181c', top=54)


# ---------------------------------------------------------------- C: intuitive - WHICH END FIRST? (lying flat, soles toward the grenade)
def frog_prone(x, y, s, look=(4, 0)):
    """the notebook frog lying flat on its belly, head LEFT (far from danger), legs and sneaker soles RIGHT. ground at y."""
    lx, ly = look; d = math.hypot(lx, ly)
    if d > 5: lx, ly = lx * 5 / d, ly * 5 / d
    def shoe(cx, cy):
        return (f'<g transform="translate({cx} {cy}) rotate(-78)">'
                f'<path d="M-14 -4 q-2 -16 14 -18 l20 0 q12 2 12 14 l0 10 l-46 0z" fill="#f0f0ea" stroke-width="3"/>'
                f'<path d="M-4 -20 l6 -8 l10 0 l4 8" fill="#d84a3a" stroke-width="2.6"/>'
                f'<path d="M-6 -8 l30 0" stroke="#d84a3a" stroke-width="4"/>'
                f'<rect x="-16" y="2" width="50" height="9" rx="4" fill="#c4823a" stroke-width="3"/>'
                f'<path d="M-10 6 l4 0 M0 6 l4 0 M10 6 l4 0 M20 6 l4 0" stroke="#6a3a10" stroke-width="2"/></g>')
    legs = ''
    for dy, col in ((-8, '#3f7a3e'), (0, DKG)):     # back leg (darker) then front leg
        legs += (f'<path d="M34 {-16 + dy} q30 -6 56 {2}" fill="none" stroke-width="{17}" stroke="{INK}"/>'
                 f'<path d="M34 {-16 + dy} q30 -6 56 {2}" fill="none" stroke-width="{11}" stroke="{col}"/>'
                 f'{shoe(96, -12 + dy)}')
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-linejoin="round" stroke-linecap="round">'
            f'{legs}'
            # body + head outline underlay, then fills (one clean outline)
            f'<ellipse cx="8" cy="-20" rx="46" ry="20" fill="{INK}" stroke-width="8"/><ellipse cx="-44" cy="-30" rx="30" ry="26" fill="{INK}" stroke-width="8"/>'
            f'<ellipse cx="8" cy="-20" rx="46" ry="20" fill="{GREEN}" stroke="none"/><ellipse cx="-44" cy="-30" rx="30" ry="26" fill="{GREEN}" stroke="none"/>'
            f'<ellipse cx="0" cy="-8" rx="40" ry="8" fill="#9cc98a" stroke="none" opacity=".7"/>'
            f'<ellipse cx="-46" cy="-12" rx="20" ry="7" fill="#9cc98a" stroke="none" opacity=".6"/>'
            f'<path d="M-20 -40 q20 -8 50 -4" fill="none" stroke="#9cd08a" stroke-width="4" opacity=".7"/>'
            f'<path d="M30 -34 q14 4 20 14" fill="none" stroke="#ffb060" stroke-width="4" opacity=".6"/>'
            # helmet on the back of the head (farthest from the grenade)
            f'<g transform="translate(-50 -2) rotate(-18)">{helmet(cx=0, by=-44, w=34, strap=False)}</g>'
            # eyes on top of the head, looking back at the grenade
            f'<circle cx="-56" cy="-56" r="13.5" fill="#f4f5ea" stroke-width="3.2"/><circle cx="{-56 + lx:.1f}" cy="{-56 + ly:.1f}" r="5.5" fill="{INK}" stroke="none"/>'
            f'<circle cx="-30" cy="-58" r="13.5" fill="#f4f5ea" stroke-width="3.2"/><circle cx="{-30 + lx:.1f}" cy="{-58 + ly:.1f}" r="5.5" fill="{INK}" stroke="none"/>'
            f'<circle cx="{-56 + lx - 2:.1f}" cy="{-56 + ly - 2:.1f}" r="1.6" fill="#fff" stroke="none"/><circle cx="{-30 + lx - 2:.1f}" cy="{-58 + ly - 2:.1f}" r="1.6" fill="#fff" stroke="none"/>'
            f'<path d="M-66 -76 q8 -4 16 0 M-38 -78 q8 -4 16 2" fill="none" stroke-width="3"/>'
            f'<ellipse cx="-66" cy="-32" rx="6" ry="3.5" fill="#e88a8a" stroke="none" opacity=".55"/>'
            f'<ellipse cx="-72" cy="-22" rx="4.5" ry="5.5" fill="#5a2324" stroke-width="2.6"/>'
            # arm bent up so the hand covers the ear side of the head
            f'<path d="M-20 -14 q-14 10 -34 10" fill="none" stroke-width="7.5"/><path d="M-20 -14 q-14 10 -34 10" fill="none" stroke="{GREEN}" stroke-width="3.4"/>'
            f'</g>')


def frog_duck(x, y, s):
    """crouched frog, both hands gripping the helmet, head bowed (leaning toward the grenade at the right)"""
    hands = ''
    for (sx, sy, ex, ey) in ((-34, -22, -44, -86), (38, -22, 52, -88)):
        p = f'M{sx} {sy} q{(ex - sx) * 0.1:.0f} {(ey - sy) * 0.7:.0f} {ex - sx} {ey - sy}'
        hands += (f'<path d="{p}" fill="none" stroke-width="7.5"/><path d="{p}" fill="none" stroke="{GREEN}" stroke-width="3.4"/>'
                  f'<circle cx="{ex}" cy="{ey}" r="8" fill="{GREEN}" stroke-width="3.4"/>')
    f = frog(0, 0, 1, look=(5, 4), mouth='worry', arms='none', head=helmet(cx=4, by=-82, w=44, strap=False), front=hands)
    return (f'<g transform="translate({x} {y}) rotate(13) scale({s} {s * .9})">{f}</g>')


def thumb_c():
    rng = random.Random(21)
    HY = 742; GX, GY = 1330, 905     # grenade base
    defs = FILTERS + (
        lin('cSky', [(0, '#1b2028'), (.45, '#3a4148'), (.78, '#8a6a4a'), (1, '#d08a48')]) +
        lin('cGround', [(0, '#5a5236'), (.3, '#3e3a26'), (1, '#16150d')]) +
        rad('cSun', GX + 40, HY - 10, 560, [(0, '#ffe2a8', .95), (.15, '#ffb060', .55), (.45, '#c06a30', .18), (1, '#000', 0)]) +
        rad('cCone', GX, GY - 60, 820, [(0, '#ffcf8a', .5), (.5, '#ff9a4a', .14), (1, '#ff9a4a', 0)]) +
        '<linearGradient id="cSafe" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9fe0ff" stop-opacity="0"/><stop offset=".5" stop-color="#9fe0ff" stop-opacity=".35"/><stop offset="1" stop-color="#9fe0ff" stop-opacity="0"/></linearGradient>' +
        rad('cVig', 960, 560, 1150, [(0, '#000', 0), (.6, '#000', 0), (1, '#000', .6)]))
    b = '<rect width="1920" height="1080" fill="url(#cSky)"/>'
    b += blobs(14, 0, 40, 1920, 420, '#2c333a', .25, .5, 140, 340)
    b += '<rect width="1920" height="1080" fill="url(#cSun)"/>'
    b += f'<path d="M0 {HY} L0 690 q220 -36 420 -8 q260 -40 520 -4 q280 -30 560 6 q220 -26 420 -10 L1920 {HY}z" fill="#3a3a30" opacity=".85"/>'
    b += f'<path d="M0 {HY} L0 712 q300 -20 640 0 q340 -24 700 4 q300 -18 580 -6 L1920 {HY}z" fill="#2b2b22"/>'
    b += f'<rect y="{HY}" width="1920" height="{1080 - HY}" fill="url(#cGround)"/>'
    b += f'<ellipse cx="{GX}" cy="{GY}" rx="700" ry="90" fill="#ffb060" opacity=".18" filter="url(#b30)"/>'
    for k in range(70):     # pebbles / clods
        x = rng.randint(0, 1920); y = HY + 10 + rng.random() ** .7 * (1080 - HY - 10)
        if x > 1640 and y > 930: continue
        r = 2 + (y - HY) / 40 * rng.uniform(.5, 1.4)
        b += f'<ellipse cx="{x}" cy="{y:.0f}" rx="{r * 1.6:.1f}" ry="{r:.1f}" fill="#{rng.choice(["5a5440", "6e6650", "2e2b1e"])}" opacity=".8"/>'
    # the fragment cone: glow + dashed flight lines rising from the grenade, all passing above the flat frog
    b += f'<path d="M{GX} {GY - 70} L{GX - 1100} {GY - 470} L{GX - 1100} {GY - 1200} L{GX + 900} {GY - 1200} L{GX + 900} {GY - 430}z" fill="url(#cCone)" opacity=".8"/>'
    for k in range(26):
        side = -1 if k % 3 else 1
        a = math.radians(rng.uniform(13, 70)) if side < 0 else math.radians(rng.uniform(18, 60))
        L = rng.uniform(440, 760) if side < 0 else rng.uniform(300, 520)
        x1, y1 = GX + side * math.cos(a) * L, GY - 110 - math.sin(a) * L
        if side < 0 and (x1 < 1000 and y1 < 480):     # stop short of the text block
            t = max((x1 - GX) / (1000 - GX) if x1 < 1000 else 0, 0)
            L *= min(1, (GY - 110 - 490) / max(1, math.sin(a) * L)); x1, y1 = GX + side * math.cos(a) * L, GY - 110 - math.sin(a) * L
        b += f'<path d="M{GX} {GY - 110} L{x1:.0f} {y1:.0f}" stroke="#ffd9a8" stroke-width="3" stroke-dasharray="14 12" opacity=".5"/>'
        b += shard(x1, y1, rng.uniform(7, 12), math.atan2(y1 - (GY - 110), x1 - GX), rng.random() < .35, rng)
    # the thin safer layer close to the ground
    b += f'<rect x="120" y="{GY - 120}" width="1160" height="120" fill="url(#cSafe)" opacity=".7" filter="url(#b6)"/>'
    # grenade (big, rim-lit by the low sun behind it)
    b += f'<ellipse cx="{GX}" cy="{GY - 100}" rx="190" ry="190" fill="#ffc070" opacity=".28" filter="url(#b30)"/>'
    b += grenade(GX, GY, 1.38, lever=False, glow='#ffc070')
    b += f'<path d="M{GX + 6} {GY - 205} q-24 -40 6 -80 q30 -40 -4 -80" fill="none" stroke="#c8c4b8" stroke-width="10" opacity=".35" filter="url(#b6)"/>'
    # the released lever spinning away + the pin ring on the ground
    b += (f'<g transform="translate({GX + 180} {GY - 290}) rotate(30)" stroke="#14170f" stroke-width="3">'
          f'<path d="M0 0 q40 -6 46 22 q8 40 -2 80 l-8 -2 q8 -36 0 -72 q-6 -18 -36 -20z" fill="#9a9f98"/></g>')
    b += f'<path d="M{GX + 150} {GY - 330} q30 -20 70 -6" fill="none" stroke="#ffe2b0" stroke-width="3" opacity=".6"/>'
    b += f'<ellipse cx="{GX - 230}" cy="{GY + 40}" rx="26" ry="10" fill="none" stroke="#d8dcd4" stroke-width="6"/><ellipse cx="{GX - 230}" cy="{GY + 40}" rx="26" ry="10" fill="none" stroke="#14170f" stroke-width="1.8"/>'
    # the frog lying flat: soles toward the grenade, head + helmet farthest away
    b += f'<ellipse cx="760" cy="{GY + 6}" rx="420" ry="26" fill="#000" opacity=".45" filter="url(#b6)"/>'
    b += frog_duck(640, GY, 4.4)
    # dry grass tufts (foreground depth)
    for (x, y, h) in ((90, 1040, 90), (300, 1070, 60), (1180, 1060, 70), (1560, 1000, 50), (1000, 1075, 40)):
        for k in range(9):
            b += f'<path d="M{x + k * 6} {y} q{rng.randint(-20, 20)} {-h * .5:.0f} {rng.randint(-34, 34)} {-h * rng.uniform(.6, 1.1):.0f}" fill="none" stroke="#{rng.choice(["8a7a4a", "6a5e36", "a8945a"])}" stroke-width="4" stroke-linecap="round"/>'
    b += spark(GX - 60, GY - 230, 20, '#fff6dc', .9) + spark(1600, 380, 18) + spark(GX + 110, GY - 150, 12)
    b += '<rect width="1920" height="1080" fill="url(#cVig)"/>'
    return page('#1b2028', svg(defs, b), [('WHICH END', 150, 'w'), ('FIRST?', 220, 'y')], outline='#0b0c0e', top=40)


for n, f in (('A', thumb_a), ('B', thumb_b), ('C', thumb_c)):
    open(os.path.join(HERE, f'{n}.html'), 'w', encoding='utf-8').write(f())
print('wrote A B C')
