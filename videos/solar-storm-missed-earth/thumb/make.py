# Long-form thumbnails for solar-storm-missed-earth (guideline 16-6, brief tools/briefs/thumb_art.md).
# A: film homage (2001: A Space Odyssey, "Dawn" alignment) - Sun with a huge CME flying past a dark crescent Earth over a Moon limb. Text JULY 2012 / CLOSE CALL (S13-S14: NASA "a close call").
# B: painting homage (Van Gogh, The Starry Night) - aurora swirls over a sleeping village. Text AURORAS IN THE CARIBBEAN (S02).
# C: intuitive - a telegraph key throwing sparks, paper tape on fire, aurora + telegraph pole in the window. Text PAPER CAUGHT FIRE (S03).
# usage: cd videos/solar-storm-missed-earth/thumb && python3 make.py ; then SLUG=solar-storm-missed-earth python3 tools/build/thumb_shot.py
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'tools'))
from thumb_lib import page, svg, lin, rad, stars, spark

INK = '#1d2b1c'; GREEN = '#6aa55a'
FILTERS = ('<filter id="b6" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>'
           '<filter id="b14" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>'
           '<filter id="b30" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="30"/></filter>'
           '<filter id="b50" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="50"/></filter>'
           '<filter id="b3" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>')


def frog(x, y, s, look=(0, 0), mouth='o', flip=False, arms='down', back='', head='', front=''):
    """the notebook frog (tools/assets/frog.svg), feet at (x, y), height ~82*s. look = pupil offset (clamped inside the eye white).
    back: drawn behind the body, head: drawn over the head (hats), front: over everything (helmet glass, props)."""
    lx, ly = look; d = math.hypot(lx, ly)
    if d > 5: lx, ly = lx * 5 / d, ly * 5 / d
    sx = -s if flip else s
    arm = {'down': ('M-34 -22 q-14 6 -16 22', 'M38 -22 q14 6 16 22'),
           'up': ('M-34 -24 q-20 -8 -24 -36', 'M38 -24 q20 -8 24 -36'),
           'lup': ('M-34 -24 q-20 -8 -24 -36', 'M38 -22 q14 6 16 22'),
           'fwd': ('M-34 -22 q-18 0 -26 -10', 'M38 -22 q20 0 28 -10')}[arms]
    def a(p): return (f'<path d="{p}" fill="none" stroke-width="7.5"/><path d="{p}" fill="none" stroke="{GREEN}" stroke-width="3.4"/>')
    mouths = {'o': f'<ellipse cx="6" cy="-43" rx="6" ry="7.5" fill="#5a2324" stroke-width="3"/><ellipse cx="6" cy="-40" rx="3.5" ry="3" fill="#d9707a" stroke="none"/>',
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


# ---------------------------------------------------------------- A: 2001 "Dawn" alignment homage
def thumb_a():
    random.seed(11)
    SX, SY = 1290, 300          # Sun
    EX, EY, ER = 1290, 760, 300  # Earth (mostly night side, lit crescent on top)
    defs = FILTERS + (
        lin('aSky', [(0, '#05030c'), (.55, '#0b0a1e'), (1, '#120a18')]) +
        rad('aSunGlow', SX, SY, 760, [(0, '#fff6dc', .95), (.12, '#ffd27a', .75), (.35, '#ff8a3a', .25), (.7, '#7a2a6a', .08), (1, '#000', 0)]) +
        rad('aSun', SX - 25, SY - 25, 150, [(0, '#ffffff', 1), (.5, '#fff1b8', 1), (.85, '#ffc04a', 1), (1, '#ff9a2a', 1)]) +
        rad('aEarth', EX - 60, EY - 330, 520, [(0, '#3d7fc0', 1), (.45, '#123a66', 1), (.62, '#061428', 1), (1, '#02060e', 1)]) +
        rad('aAtm', EX, EY, ER + 40, [(0, '#6ad0ff', 0), (.86, '#6ad0ff', 0), (.9, '#9fe6ff', .9), (.95, '#5ab8ff', .35), (1, '#5ab8ff', 0)]) +
        rad('aMoon', 1150, 1900, 1100, [(0, '#8a8a8e', 1), (.78, '#5a5a62', 1), (.88, '#34343c', 1), (1, '#1a1a20', 1)]) +
        rad('aCme', 1650, 230, 520, [(0, '#ffd9a8', .9), (.3, '#ff7a3a', .6), (.65, '#d0306a', .3), (1, '#5a1a6a', 0)]) +
        '<clipPath id="aEclip"><circle cx="%d" cy="%d" r="%d"/></clipPath>' % (EX, EY, ER) +
        '<clipPath id="aMclip"><circle cx="1150" cy="1900" r="1000"/></clipPath>')
    b = '<rect width="1920" height="1080" fill="url(#aSky)"/>'
    b += stars(260, 1060, col='#dfe8ff', op=.55, sparks=0)
    b += '<rect width="1920" height="1080" fill="url(#aSunGlow)"/>'
    # CME: a giant expanding cloud of plasma blasting up-right (missing Earth), drawn as layered loops + filaments
    cme = ''
    for k in range(9):
        r = 120 + k * 52; cx = SX + 120 + k * 46; cy = SY - 40 - k * 22
        cme += f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r * .72:.0f}" transform="rotate(-28 {cx} {cy})" fill="none" stroke="#ffb070" stroke-width="{14 - k}" opacity="{.42 - k * .03:.2f}" filter="url(#b6)"/>'
    b += f'<ellipse cx="1660" cy="210" rx="470" ry="300" transform="rotate(-28 1660 210)" fill="url(#aCme)" filter="url(#b30)"/>'
    b += cme
    for k in range(46):   # filaments streaming out of the Sun along the CME
        ang = math.radians(random.uniform(-62, 8)); L = random.uniform(380, 820)
        x2 = SX + math.cos(ang) * L; y2 = SY + math.sin(ang) * L
        cx1 = SX + math.cos(ang + .35) * L * .45; cy1 = SY + math.sin(ang + .35) * L * .45
        col = random.choice(['#ffd28a', '#ff9a5a', '#ff6a8a', '#ffe9c0'])
        b += f'<path d="M{SX} {SY} Q{cx1:.0f} {cy1:.0f} {x2:.0f} {y2:.0f}" fill="none" stroke="{col}" stroke-width="{random.uniform(1.5, 4.5):.1f}" opacity="{random.uniform(.25, .6):.2f}"/>'
    for k in range(70):   # particles in the cloud
        ang = math.radians(random.uniform(-58, 4)); L = random.uniform(260, 900)
        b += f'<circle cx="{SX + math.cos(ang) * L:.0f}" cy="{SY + math.sin(ang) * L:.0f}" r="{random.choice([2, 3, 4])}" fill="#fff0d0" opacity="{random.uniform(.4, .9):.2f}"/>'
    # Sun: corona rays + disc + prominence loop on the limb
    for k in range(36):
        ang = k * 10 + random.uniform(-3, 3); L = random.uniform(190, 330)
        b += f'<path d="M{SX} {SY} L{SX + math.cos(math.radians(ang - 1.2)) * L:.0f} {SY + math.sin(math.radians(ang - 1.2)) * L:.0f} L{SX + math.cos(math.radians(ang + 1.2)) * L:.0f} {SY + math.sin(math.radians(ang + 1.2)) * L:.0f}Z" fill="#fff2c8" opacity=".22" filter="url(#b3)"/>'
    b += f'<circle cx="{SX}" cy="{SY}" r="190" fill="#ffd27a" opacity=".55" filter="url(#b30)"/>'
    b += f'<circle cx="{SX}" cy="{SY}" r="120" fill="url(#aSun)"/>'
    for k in range(40):  # granulation
        a_ = random.uniform(0, 6.28); rr = random.uniform(0, 100)
        b += f'<circle cx="{SX + math.cos(a_) * rr:.0f}" cy="{SY + math.sin(a_) * rr:.0f}" r="{random.uniform(6, 14):.0f}" fill="#ffb84a" opacity=".22"/>'
    b += f'<circle cx="{SX + 38}" cy="{SY + 20}" r="13" fill="#c0601a" opacity=".55"/><circle cx="{SX + 56}" cy="{SY + 30}" r="8" fill="#c0601a" opacity=".5"/>'
    b += (f'<path d="M{SX + 70} {SY - 92} q80 -120 150 -20" fill="none" stroke="#ff7a3a" stroke-width="22" opacity=".85" filter="url(#b3)"/>'
          f'<path d="M{SX + 70} {SY - 92} q80 -120 150 -20" fill="none" stroke="#ffe0a0" stroke-width="7"/>')
    b += spark(SX + 150, SY - 60, 46, '#ffffff', .95) + spark(SX - 150, SY + 70, 22, '#fff6d6', .7)
    # Earth: dark disc with lit crescent on top, city lights on the night side, atmosphere rim
    b += f'<circle cx="{EX}" cy="{EY}" r="{ER + 30}" fill="#5ab8ff" opacity=".35" filter="url(#b30)"/>'
    b += f'<circle cx="{EX}" cy="{EY}" r="{ER}" fill="url(#aEarth)"/>'
    land = ('<g clip-path="url(#aEclip)" opacity=".85">'
            f'<path d="M{EX - 220} {EY - 230} q60 -60 150 -40 q40 30 110 0 q60 -10 80 40 q-40 50 -120 40 q-60 30 -120 10 q-70 0 -100 -50z" fill="#2f6a3a"/>'
            f'<path d="M{EX + 90} {EY - 120} q80 -20 130 30 q10 60 -40 100 q-60 20 -90 -40z" fill="#183a22"/>'
            f'<path d="M{EX - 260} {EY - 40} q70 -10 120 40 q30 80 -30 120 q-70 0 -90 -60z" fill="#10261a"/></g>')
    b += land
    b += f'<g clip-path="url(#aEclip)"><ellipse cx="{EX - 30}" cy="{EY - 250}" rx="230" ry="70" fill="#ffffff" opacity=".18" filter="url(#b14)"/></g>'
    for k in range(70):   # city lights on the night side
        a_ = random.uniform(.15, 2.95); rr = random.uniform(60, ER - 20)
        x_ = EX + math.cos(a_) * rr; y_ = EY + math.sin(a_) * rr * .9 - 40
        if math.hypot(x_ - EX, y_ - EY) < ER - 12:
            b += f'<circle cx="{x_:.0f}" cy="{y_:.0f}" r="{random.choice([1.6, 2.2, 3])}" fill="#ffd27a" opacity="{random.uniform(.5, .95):.2f}"/>'
    b += f'<circle cx="{EX}" cy="{EY}" r="{ER + 40}" fill="url(#aAtm)"/>'
    b += f'<path d="M{EX - ER + 20} {EY - 90} A{ER} {ER} 0 0 1 {EX + ER - 20} {EY - 90}" fill="none" stroke="#c8f0ff" stroke-width="5" opacity=".9" filter="url(#b3)"/>'
    # Moon foreground limb (2001 "Dawn")
    b += '<circle cx="1150" cy="1900" r="1000" fill="url(#aMoon)"/>'
    mc = '<g clip-path="url(#aMclip)">'
    for k in range(38):
        cx = random.randint(250, 1950); cy = random.randint(930, 1080); r = random.randint(10, 46)
        mc += f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r * .38:.0f}" fill="#2e2e36" opacity=".6"/><path d="M{cx - r} {cy} a{r} {r * .38:.0f} 0 0 0 {2 * r} 0" fill="none" stroke="#b8b8c0" stroke-width="2.5" opacity=".5"/>'
    mc += '<ellipse cx="1150" cy="900" rx="900" ry="40" fill="#d8d8e0" opacity=".25" filter="url(#b14)"/></g>'
    b += mc
    b += '<path d="M150 1080 A1000 1000 0 0 1 2150 1080" fill="none"/>'
    # small spacecraft for scale (STEREO-A-like probe) watching from the side
    px, py = 1700, 640
    b += (f'<g transform="translate({px} {py}) rotate(-12)"><rect x="-70" y="-12" width="52" height="24" fill="#2b4a8a" stroke="#9fc0ff" stroke-width="2"/>'
          f'<rect x="18" y="-12" width="52" height="24" fill="#2b4a8a" stroke="#9fc0ff" stroke-width="2"/><rect x="-18" y="-20" width="36" height="40" rx="4" fill="#d8b860" stroke="#5a4a20" stroke-width="2"/>'
          f'<circle cx="-4" cy="-26" r="9" fill="#e8e8f0" stroke="#5a5a6a" stroke-width="2"/></g>')
    b += spark(1720, 600, 12, '#ffffff', .8)
    # frog astronaut floating left of Earth, looking up at the passing CME
    helmet_back = '<circle cx="6" cy="-46" r="58" fill="#9fd8ff" opacity=".12" stroke="none"/>'
    suit = ('<path d="M-36 -8 q-4 30 10 36 l52 0 q14 -6 10 -36z" fill="#e9ecf2" stroke-width="3.2"/>'
            '<rect x="-8" y="0" width="26" height="16" rx="3" fill="#ff8a3a" stroke-width="2.4"/>'
            '<path d="M-50 -60 q-16 -10 -18 -28" fill="none" stroke-width="3"/><circle cx="-68" cy="-92" r="5" fill="#ff5a3a" stroke-width="2"/>')
    glass = ('<circle cx="6" cy="-46" r="58" fill="none" stroke="#e8f6ff" stroke-width="6"/>'
             '<path d="M-30 -80 q20 -22 52 -20" fill="none" stroke="#ffffff" stroke-width="6" opacity=".8"/>')
    b += f'<circle cx="520" cy="770" r="170" fill="#ffd27a" opacity=".12" filter="url(#b30)"/>'
    b += frog(520, 900, 2.6, look=(4, -3.5), mouth='o', arms='lup', back=helmet_back, head=suit, front=glass)
    b += spark(980, 560, 16) + spark(700, 640, 10) + spark(1600, 470, 20)
    # darken lower-left behind nothing / vignette
    b += '<rect width="1920" height="1080" fill="none" stroke="#000" stroke-width="160" opacity=".35" filter="url(#b50)"/>'
    return page('#05030c', svg(defs, b), [('JULY', 150, 'w'), ('2012', 230, 'y'), ('CLOSE CALL', 132, 'w')], top=46)


# ---------------------------------------------------------------- B: The Starry Night homage, aurora swirls over a village
def thumb_b():
    random.seed(22)
    defs = FILTERS + (
        lin('bSky', [(0, '#08164a'), (.5, '#14307a'), (1, '#1f4a8a')]) +
        lin('bHill', [(0, '#1d3a5a'), (1, '#0a1628')]) +
        rad('bMoon', 1740, 150, 140, [(0, '#fff6c0', 1), (.45, '#ffe27a', .8), (1, '#ffb84a', 0)]) +
        rad('bAur', 1240, 330, 620, [(0, '#b8ffb0', .55), (.4, '#5ae08a', .3), (1, '#20406a', 0)]))
    b = '<rect width="1920" height="1080" fill="url(#bSky)"/>'
    # aurora glow masses (green core, crimson top) - the auroras of 1859
    b += '<ellipse cx="1240" cy="360" rx="700" ry="260" fill="url(#bAur)"/>'
    b += '<ellipse cx="1300" cy="120" rx="760" ry="150" fill="#d0305a" opacity=".38" filter="url(#b50)"/>'
    b += '<ellipse cx="700" cy="560" rx="600" ry="110" fill="#3ad08a" opacity=".22" filter="url(#b50)"/>'
    # flow field brush strokes (Van Gogh texture)
    swirls = [(1240, 340, 230, 1.0), (820, 520, 150, -1.0), (1620, 560, 120, 1.0)]
    def flow(x, y):
        vx, vy = 1.0, -0.12 + 0.18 * math.sin(x / 260.0)
        for cx, cy, R, sgn in swirls:
            dx, dy = x - cx, y - cy; d = math.hypot(dx, dy) + 1
            w = math.exp(-((d - R) / (R * .9)) ** 2) * 2.6
            vx += -dy / d * w * sgn; vy += dx / d * w * sgn
        n = math.hypot(vx, vy); return vx / n, vy / n
    blues = ['#2a5ab0', '#3a72c8', '#1c3c8a', '#5a8ad8', '#8ab0e8', '#26489a']
    for k in range(2300):
        x = random.uniform(-20, 1940); y = random.uniform(-20, 760)
        dx, dy = flow(x, y); L = random.uniform(14, 30)
        x2, y2 = x + dx * L, y + dy * L; dx2, dy2 = flow(x2, y2)
        x3, y3 = x2 + dx2 * L, y2 + dy2 * L
        near = min(math.hypot(x - cx, y - cy) - R for cx, cy, R, _ in swirls)
        if abs(near) < 60 and random.random() < .55: col = random.choice(['#9af0b0', '#5ae08a', '#c8ffd0', '#3ab870'])
        elif y < 220 and random.random() < .35: col = random.choice(['#e05a7a', '#ff8aa0', '#b8306a'])
        else: col = random.choice(blues)
        b += f'<path d="M{x:.0f} {y:.0f} Q{x2:.0f} {y2:.0f} {x3:.0f} {y3:.0f}" fill="none" stroke="{col}" stroke-width="{random.uniform(5, 9):.1f}" stroke-linecap="round" opacity="{random.uniform(.55, .95):.2f}"/>'
    # big swirl outline (the famous double spiral) in aurora colours
    for k, (cx, cy, R, sgn) in enumerate(swirls[:2]):
        for j in range(4):
            r = R - 25 + j * 22
            b += f'<path d="M{cx - r} {cy} a{r} {r * .62:.0f} 0 1 {1 if sgn > 0 else 0} {2 * r} 0 a{r * .7:.0f} {r * .45:.0f} 0 1 {1 if sgn > 0 else 0} {-r * 1.4:.0f} 0" fill="none" stroke="{["#c8ffd0", "#7af0a0", "#ff9ab0", "#4ad08a"][j]}" stroke-width="{12 - j * 2}" stroke-linecap="round" opacity=".75"/>'
    b += '<ellipse cx="1240" cy="340" rx="200" ry="120" fill="#c8ffd0" opacity=".25" filter="url(#b30)"/>'
    # stars with halos (Van Gogh style)
    for (x, y, r) in [(1000, 120, 26), (1500, 300, 30), (1880, 420, 24), (930, 380, 20), (1080, 620, 18), (1640, 90, 22), (560, 660, 16)]:
        b += f'<circle cx="{x}" cy="{y}" r="{r * 2.6:.0f}" fill="#fff3a8" opacity=".25" filter="url(#b14)"/>'
        for j in range(3):
            b += f'<circle cx="{x}" cy="{y}" r="{r * (1.2 + j * .45):.0f}" fill="none" stroke="{["#fff6c0", "#ffe27a", "#9ad0ff"][j]}" stroke-width="6" stroke-dasharray="14 8" opacity=".85"/>'
        b += f'<circle cx="{x}" cy="{y}" r="{r * .75:.0f}" fill="#fffbe0"/>'
    # crescent moon top right
    b += '<circle cx="1740" cy="150" r="150" fill="url(#bMoon)"/>'
    b += '<circle cx="1740" cy="150" r="62" fill="#ffe27a"/><circle cx="1712" cy="132" r="54" fill="#f2a83a"/>'
    for j in range(3):
        b += f'<circle cx="1740" cy="150" r="{80 + j * 18}" fill="none" stroke="#ffe9a0" stroke-width="7" stroke-dasharray="18 10" opacity=".7"/>'
    # rolling hills
    b += '<path d="M-20 760 q260 -90 520 -40 q260 50 520 -30 q300 -80 520 0 q240 60 400 20 L1940 1100 L-20 1100z" fill="url(#bHill)"/>'
    for k in range(260):
        x = random.uniform(0, 1920); y = random.uniform(760, 900)
        b += f'<path d="M{x:.0f} {y:.0f} q12 -4 24 0" fill="none" stroke="{random.choice(["#2a5a8a", "#3a6a9a", "#1a3a5a"])}" stroke-width="5" stroke-linecap="round" opacity=".7"/>'
    # village: houses with warm windows (people woke up thinking dawn had come), church spire
    houses = [(330, 900, 90, 70), (440, 915, 80, 60), (720, 905, 110, 80), (860, 920, 90, 62), (980, 900, 120, 86), (1120, 925, 80, 58),
              (1360, 915, 100, 70), (1490, 930, 80, 56), (1600, 940, 90, 60), (1730, 950, 80, 52), (200, 930, 80, 56), (60, 945, 90, 60)]
    vil = ''
    for (x, y, w, h) in houses:
        vil += (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="#25334a" stroke="#0a1020" stroke-width="4"/>'
                f'<path d="M{x - 10} {y - h} L{x + w / 2:.0f} {y - h - 40} L{x + w + 10} {y - h}z" fill="#3a2a3a" stroke="#0a1020" stroke-width="4"/>')
        for j in range(2):
            wx = x + 14 + j * (w - 40); wy = y - h + 18
            vil += f'<rect x="{wx}" y="{wy}" width="16" height="20" fill="#ffd25a"/><rect x="{wx - 8}" y="{wy - 8}" width="32" height="36" fill="#ffd25a" opacity=".3" filter="url(#b6)"/>'
    # church
    vil += ('<rect x="1220" y="800" width="90" height="140" fill="#22304a" stroke="#0a1020" stroke-width="4"/>'
            '<path d="M1220 800 L1265 560 L1310 800z" fill="#2a3a5a" stroke="#0a1020" stroke-width="4"/>'
            '<rect x="1250" y="850" width="30" height="40" fill="#ffd25a"/>')
    b += vil
    # faceless villagers looking up (tiny silhouettes)
    for (x, y) in [(620, 985), (650, 990), (1180, 990)]:
        b += f'<g fill="#0a1020"><circle cx="{x}" cy="{y - 46}" r="10"/><path d="M{x - 12} {y} L{x - 9} {y - 34} q9 -6 18 0 L{x + 12} {y}z"/></g>'
    b += '<rect x="-20" y="960" width="1960" height="140" fill="#081222" opacity=".85"/>'
    # cypress (flame-shaped, dark) - right of the church, away from the text
    cyp = ''
    for k in range(9):
        w = 70 - k * 6; yy = 1060 - k * 70
        cyp += f'<path d="M{1560 - w} {yy} q{w * .3:.0f} -60 {w} -110 q{w * .7:.0f} 50 {w} 110z" fill="{["#0e2a1e", "#163a26", "#0a1f16"][k % 3]}" stroke="#04100a" stroke-width="3"/>'
    b += cyp
    # frog in a night cap on the hill, peeking past the cypress
    cap = ('<path d="M-30 -78 q30 -40 66 -6 q24 -2 40 30" fill="#d0404a" stroke-width="3.2"/>'
           '<circle cx="78" cy="-50" r="9" fill="#f4f5ea" stroke-width="2.6"/>'
           '<path d="M-32 -78 q36 -12 70 -4" fill="none" stroke="#f4f5ea" stroke-width="7"/>')
    b += f'<ellipse cx="760" cy="1000" rx="170" ry="40" fill="#ffd25a" opacity=".12" filter="url(#b14)"/>'
    b += frog(770, 1010, 2.9, look=(4, -4), mouth='o', arms='up', head=cap)
    b += '<rect width="1920" height="1080" fill="none" stroke="#000" stroke-width="160" opacity=".35" filter="url(#b50)"/>'
    return page('#08164a', svg(defs, b), [('AURORAS', 150, 'w'), ('IN THE', 96, 'w'), ('CARIBBEAN', 150, 'y')], top=50)


# ---------------------------------------------------------------- C: intuitive - the telegraph that caught fire (1859)
def thumb_c():
    random.seed(33)
    defs = FILTERS + (
        lin('cWall', [(0, '#1a1210'), (1, '#2a1c16')]) +
        lin('cDesk', [(0, '#6a3a1e'), (.3, '#4a2614'), (1, '#1e0e06')]) +
        lin('cWin', [(0, '#0a1430'), (.45, '#1a6a4a'), (.7, '#2a1a40'), (1, '#0a0a20')]) +
        lin('cBrass', [(0, '#ffe6a0'), (.4, '#d8a03a'), (1, '#6a4010')], 1, 0) +
        rad('cArc', 1140, 600, 420, [(0, '#ffffff', .95), (.15, '#c8e8ff', .7), (.45, '#5aa8ff', .25), (1, '#1a3a8a', 0)]) +
        rad('cFire', 1490, 840, 260, [(0, '#fff2b0', .9), (.3, '#ffa040', .6), (1, '#ff4010', 0)]) +
        '<clipPath id="cWinClip"><rect x="1240" y="70" width="560" height="440" rx="8"/></clipPath>')
    b = '<rect width="1920" height="1080" fill="url(#cWall)"/>'
    # wallpaper stripes
    for x in range(0, 1920, 64):
        b += f'<rect x="{x}" y="0" width="22" height="760" fill="#3a2818" opacity=".35"/>'
    # window with aurora + telegraph pole and wires
    win = '<g clip-path="url(#cWinClip)"><rect x="1240" y="70" width="560" height="440" fill="url(#cWin)"/>'
    for k in range(8):
        x = 1240 + k * 80
        win += f'<path d="M{x} 520 q30 -260 {random.randint(-40, 60)} -450" fill="none" stroke="{random.choice(["#5af0a0", "#8affc0", "#ff6a8a"])}" stroke-width="{random.randint(26, 50)}" opacity=".45" filter="url(#b14)"/>'
    win += '<rect x="1240" y="70" width="560" height="120" fill="#e0306a" opacity=".3" filter="url(#b30)"/>'
    win += stars(0, 0, sparks=0)
    win += '<rect x="1560" y="130" width="14" height="380" fill="#0a0a12"/><rect x="1500" y="170" width="134" height="12" fill="#0a0a12"/><rect x="1515" y="215" width="104" height="10" fill="#0a0a12"/>'
    win += '<path d="M1240 300 Q1400 340 1506 176 M1240 340 Q1400 380 1628 176 M1240 380 Q1420 400 1520 220" fill="none" stroke="#0a0a12" stroke-width="4"/>'
    win += '<path d="M1240 470 q120 -40 240 -10 q120 30 320 -20 L1800 520 L1240 520z" fill="#0a1018"/></g>'
    b += '<rect x="1220" y="50" width="600" height="480" rx="12" fill="#3a2414" stroke="#120a06" stroke-width="6"/>' + win
    b += '<path d="M1520 70 v440 M1240 290 h560" stroke="#3a2414" stroke-width="14"/>'
    b += '<rect x="1200" y="520" width="640" height="26" rx="4" fill="#4a2c18" stroke="#120a06" stroke-width="4"/>'
    # aurora light spilling through the window onto the wall
    b += '<path d="M1240 520 L1800 520 L1700 760 L980 760z" fill="#5af0a0" opacity=".07"/>'
    # wire coming in from the window to the instrument
    b += '<path d="M1240 330 Q1100 360 1060 480 Q1040 560 1000 640" fill="none" stroke="#1a1008" stroke-width="7"/>'
    b += '<path d="M1240 330 Q1100 360 1060 480 Q1040 560 1000 640" fill="none" stroke="#9ad8ff" stroke-width="3" opacity=".9" filter="url(#b3)"/>'
    # desk
    b += '<path d="M-20 760 L1940 760 L1940 1100 L-20 1100z" fill="url(#cDesk)"/>'
    b += '<rect x="-20" y="752" width="1960" height="20" fill="#8a4e28"/>'
    for k in range(14):
        y = 790 + k * 20
        b += f'<path d="M-20 {y} q480 {random.randint(-8, 8)} 960 0 t960 0" fill="none" stroke="#2a1408" stroke-width="2" opacity=".5"/>'
    # electric arc glow
    b += '<circle cx="1140" cy="600" r="420" fill="url(#cArc)"/>'
    # telegraph key (big brass instrument) on a wooden base
    K = ('<g>'
         '<rect x="820" y="700" width="560" height="70" rx="10" fill="#5a2e14" stroke="#1a0a04" stroke-width="6"/>'
         '<rect x="820" y="700" width="560" height="16" rx="6" fill="#8a4e28"/>'
         '<rect x="900" y="640" width="70" height="66" rx="6" fill="url(#cBrass)" stroke="#2a1404" stroke-width="5"/>'
         '<rect x="1230" y="630" width="70" height="76" rx="6" fill="url(#cBrass)" stroke="#2a1404" stroke-width="5"/>'
         '<path d="M880 612 L1290 590 L1300 618 L880 640z" fill="url(#cBrass)" stroke="#2a1404" stroke-width="5"/>'
         '<rect x="925" y="598" width="20" height="50" fill="#c89030" stroke="#2a1404" stroke-width="4"/>'
         '<ellipse cx="1300" cy="588" rx="64" ry="22" fill="#1a1a1a" stroke="#000" stroke-width="5"/>'
         '<ellipse cx="1300" cy="580" rx="56" ry="16" fill="#3a3a3a"/>'
         '<rect x="1290" y="590" width="20" height="40" fill="#c89030" stroke="#2a1404" stroke-width="4"/>'
         '<circle cx="1135" cy="650" r="20" fill="url(#cBrass)" stroke="#2a1404" stroke-width="4"/>'
         '<circle cx="1135" cy="620" r="9" fill="#fff6d6"/>'
         '</g>')
    # sounder (two coils) behind the key
    S = ('<g><rect x="990" y="470" width="58" height="150" rx="10" fill="#7a1a10" stroke="#1a0604" stroke-width="5"/>'
         '<rect x="1060" y="470" width="58" height="150" rx="10" fill="#7a1a10" stroke="#1a0604" stroke-width="5"/>'
         '<rect x="980" y="450" width="150" height="26" rx="5" fill="url(#cBrass)" stroke="#2a1404" stroke-width="4"/>'
         '<path d="M995 490 h45 M995 520 h45 M995 550 h45 M995 580 h45 M1065 490 h45 M1065 520 h45 M1065 550 h45 M1065 580 h45" stroke="#c04020" stroke-width="3"/></g>')
    b += S + K
    # sparks: jagged arcs + flying embers
    def bolt(x0, y0, x1, y1, seg=8, jit=26):
        pts = [(x0, y0)]
        for i in range(1, seg):
            t = i / seg; pts.append((x0 + (x1 - x0) * t + random.uniform(-jit, jit), y0 + (y1 - y0) * t + random.uniform(-jit, jit)))
        pts.append((x1, y1)); return 'M' + ' L'.join(f'{x:.0f} {y:.0f}' for x, y in pts)
    arcs = [(1135, 620, 1050, 470), (1135, 620, 1260, 430), (1135, 620, 960, 540), (1135, 620, 1340, 540), (1135, 620, 1200, 380), (1048, 470, 1000, 640)]
    for (x0, y0, x1, y1) in arcs:
        d = bolt(x0, y0, x1, y1)
        b += f'<path d="{d}" fill="none" stroke="#7ac8ff" stroke-width="16" opacity=".55" filter="url(#b6)"/><path d="{d}" fill="none" stroke="#ffffff" stroke-width="4"/>'
    b += '<circle cx="1135" cy="620" r="60" fill="#ffffff" opacity=".9" filter="url(#b14)"/>'
    for k in range(90):
        a_ = random.uniform(-3.1, -0.05); L = random.uniform(60, 360)
        x = 1135 + math.cos(a_) * L; y = 620 + math.sin(a_) * L * .8
        b += f'<path d="M{x:.0f} {y:.0f} l{math.cos(a_) * 14:.0f} {math.sin(a_) * 14:.0f}" stroke="{random.choice(["#fff6c0", "#ffd25a", "#ffffff", "#9ad8ff"])}" stroke-width="{random.choice([3, 4, 5])}" stroke-linecap="round"/>'
    b += spark(1135, 620, 70, '#ffffff', 1) + spark(1260, 430, 30) + spark(960, 540, 24) + spark(1200, 380, 22)
    # paper tape spooling off the desk to the right, its end on fire
    b += '<path d="M1300 740 q110 -6 160 40 q40 50 20 120" fill="none" stroke="#e8dcc0" stroke-width="46"/>'
    for k in range(9):
        b += f'<rect x="{1320 + k * 18}" y="{732 + (k * k) * .7:.0f}" width="9" height="5" fill="#2a1a10"/>'
    b += '<circle cx="1490" cy="840" r="260" fill="url(#cFire)" filter="url(#b14)"/>'
    b += ('<path d="M1440 900 q-30 -70 10 -120 q0 40 30 50 q-6 -70 40 -110 q-10 60 30 90 q20 -30 10 -60 q50 50 20 150z" fill="#ff7a20"/>'
          '<path d="M1460 900 q-14 -46 14 -76 q4 30 22 36 q0 -40 26 -66 q0 50 20 66 q10 -14 6 -30 q26 34 6 70z" fill="#ffd25a"/>'
          '<path d="M1478 900 q-4 -26 10 -40 q6 18 16 20 q4 -16 10 -24 q8 26 -2 44z" fill="#fff6d6"/>')
    b += '<path d="M1440 900 q-10 30 30 60" fill="none" stroke="#2a1408" stroke-width="40" opacity=".6"/>'
    for k in range(20):
        b += f'<circle cx="{1520 + random.uniform(-90, 90):.0f}" cy="{random.uniform(560, 760):.0f}" r="{random.choice([2.5, 3.5, 5])}" fill="#ffb040" opacity="{random.uniform(.5, 1):.2f}"/>'
    b += '<path d="M1500 720 q-40 -90 20 -170 q50 -70 0 -150" fill="none" stroke="#6a6060" stroke-width="30" opacity=".18" filter="url(#b14)"/>'
    # old oil lamp (left) for warm light
    b += ('<ellipse cx="190" cy="720" rx="200" ry="200" fill="#ffb84a" opacity=".12" filter="url(#b30)"/>'
          '<rect x="150" y="700" width="80" height="60" rx="14" fill="url(#cBrass)" stroke="#2a1404" stroke-width="4"/>'
          '<path d="M160 700 q-10 -60 30 -100 q40 40 30 100z" fill="#ffe9b0" opacity=".55" stroke="#c89030" stroke-width="3"/>'
          '<path d="M182 670 q8 -30 16 0 q-8 10 -16 0z" fill="#ffd25a"/>')
    # frog telegraph operator: green eyeshade, sleeve garters, leaning back from the sparks
    shade = ('<path d="M-30 -76 q36 -20 72 0" fill="none" stroke="#1a5a3a" stroke-width="7"/>'
             '<path d="M-26 -80 q34 -14 64 0 l16 -10 q-46 -26 -96 0z" fill="#2a9a6a" opacity=".85" stroke-width="2.6"/>'
             '<rect x="-36" y="-32" width="10" height="10" fill="#c04040" stroke="none" opacity=".9"/><rect x="40" y="-32" width="10" height="10" fill="#c04040" stroke="none" opacity=".9"/>')
    b += frog(640, 862, 3.1, look=(5, -1), mouth='o', arms='up', head=shade)
    b += '<rect width="1920" height="1080" fill="none" stroke="#000" stroke-width="160" opacity=".4" filter="url(#b50)"/>'
    return page('#1a1210', svg(defs, b), [('PAPER', 150, 'w'), ('CAUGHT', 150, 'w'), ('FIRE', 230, 'y')], outline='#120805', top=40)


for n, f in (('A', thumb_a), ('B', thumb_b), ('C', thumb_c)):
    open(os.path.join(HERE, f'{n}.html'), 'w', encoding='utf-8').write(f())
print('wrote A B C')
