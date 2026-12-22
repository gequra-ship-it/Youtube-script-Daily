# Shared drawing helpers for the spider-tomb thumbnails (long make.py + make_shorts.py).
# Cute orb-weaving spider (8 jointed legs, silvery abdomen with a leaf pattern), pale legless wasp larva (rides OUTSIDE the spider),
# Hymenoepimecis-style ichneumonid wasp (slender, black + orange, long ovipositor), glowing silk lines.
# Mascot frog = tools/assets/frog.svg body (eye whites #f4f5ea r13.5 so tools/check/eyecheck.py can read them).
import math, random, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../tools'))
from thumb_lib import lin, rad, spark

INK = '#1d2b1c'; GREEN = '#6aa55a'
FILTERS = ''.join(f'<filter id="b{d}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{d}"/></filter>' for d in (2, 3, 4, 6, 10, 12, 24, 50))
_uid = [0]


def uid(p='u'):
    _uid[0] += 1
    return f'{p}{_uid[0]}'


# ---------------- mascot frog ----------------
def frog(x, y, s, mouth='o', arms=('q-14 6 -16 22', 'q14 6 16 22'), look=(2, 0), back='', torso='', head='', front='', flip=False, sweat=False):
    sx = -s if flip else s
    dx, dy = look; d = math.hypot(dx, dy)
    if d > 6: dx, dy = dx * 6 / d, dy * 6 / d
    g = f'<g transform="translate({x} {y}) scale({sx} {s})" stroke="{INK}" stroke-linejoin="round" stroke-linecap="round">'
    g += back
    g += '<ellipse cx="-22" cy="4" rx="16" ry="9" fill="#4d8a4a" stroke-width="3.2"/><ellipse cx="22" cy="4" rx="16" ry="9" fill="#4d8a4a" stroke-width="3.2"/>'
    g += f'<path d="M-34 0 q-6 -64 34 -70 q40 -2 42 62 q0 10 -6 12 q-36 6 -70 -4z" fill="{GREEN}" stroke-width="4"/>'
    g += '<ellipse cx="2" cy="-12" rx="22" ry="20" fill="#9cc98a" stroke="none" opacity=".7"/>'
    g += '<path d="M-26 -50 q6 -16 22 -18" fill="none" stroke="#b9e0a6" stroke-width="3" opacity=".7"/>'
    g += torso
    for ex in (-10, 22):
        g += f'<circle cx="{ex}" cy="-66" r="13.5" fill="#f4f5ea" stroke-width="3.2"/><circle cx="{ex + dx:.1f}" cy="{-66 + dy:.1f}" r="5" fill="{INK}" stroke="none"/>'
        g += f'<circle cx="{ex + 1.6 + dx * .6:.1f}" cy="{-67.8 + dy * .6:.1f}" r="1.7" fill="#fff" stroke="none"/>'
    g += '<ellipse cx="-18" cy="-46" rx="5" ry="3" fill="#e98a8a" stroke="none" opacity=".55"/><ellipse cx="30" cy="-46" rx="5" ry="3" fill="#e98a8a" stroke="none" opacity=".55"/>'
    if mouth == 'o':
        g += '<ellipse cx="6" cy="-42" rx="6.5" ry="8" fill="#7a2f33" stroke-width="3"/><ellipse cx="6" cy="-38" rx="3.5" ry="2.6" fill="#e07b7b" stroke="none"/>'
    elif mouth == 'O':
        g += '<ellipse cx="6" cy="-40" rx="8" ry="11" fill="#7a2f33" stroke-width="3"/><ellipse cx="6" cy="-35" rx="4.5" ry="3.2" fill="#e07b7b" stroke="none"/>'
    else:
        g += '<path d="M-8 -45 q14 14 28 0 q-14 4 -28 0z" fill="#7a2f33" stroke-width="3"/>'
    if sweat:
        g += '<path d="M40 -84 q6 9 0 13 q-6 -4 0 -13z" fill="#bfe8ff" stroke-width="2.2"/>'
    g += head
    la, ra = arms
    for st, path in (('M-32 -22', la), ('M38 -22', ra)):
        g += f'<path d="{st} {path}" fill="none" stroke-width="7.5"/><path d="{st} {path}" fill="none" stroke="{GREEN}" stroke-width="3.4"/>'
        sx0, sy0 = map(float, st[1:].split()); q = [float(v) for v in path[1:].split()]
        g += f'<circle cx="{sx0 + q[2]}" cy="{sy0 + q[3]}" r="5.5" fill="{GREEN}" stroke-width="3"/>'
    g += front
    return g + '</g>'




def glowline(pts, w=6, col='#ffffff', glow='#cfe8ff', gw=26, op=1.0, curve=0):
    """thick glowing silk line through pts (straight segments, or one quadratic sag if curve != 0 and 2 points)"""
    if len(pts) == 2 and curve:
        (x1, y1), (x2, y2) = pts; mx, my = (x1 + x2) / 2, (y1 + y2) / 2 + curve
        d = f'M{x1:.0f},{y1:.0f} Q{mx:.0f},{my:.0f} {x2:.0f},{y2:.0f}'
    else:
        d = 'M' + ' L'.join(f'{a:.0f},{b:.0f}' for a, b in pts)
    return (f'<path d="{d}" fill="none" stroke="{glow}" stroke-width="{gw}" opacity="{.35 * op:.2f}" filter="url(#b10)" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" opacity="{op}" stroke-linecap="round"/>')


# right-side legs (front -> back), points relative to the cephalothorax centre, head pointing up (-y)
LEGS = [[(22, -26), (95, -120), (128, -205), (138, -262)],
        [(32, -10), (140, -80), (222, -96), (266, -66)],
        [(32, 10), (132, 46), (208, 104), (232, 156)],
        [(22, 28), (100, 120), (128, 224), (140, 282)]]
SP = dict(leg='#6a4a32', leg_hi='#b88a5a', band='#2a1a10', ceph='#5a3e2a', ceph_hi='#a8784c', ab_hi='#fbf6e6', ab_mid='#d8ccb0', ab_lo='#7e7058',
          folium='#4a3a2a', spot='#f6d77a')


def spider(x, y, s, rot=0, legs=None, legsL=None, look=(0, 3), face='o', P=None, rim='#d8f0ff', glow=None, abd=1.0, sweat=False, lids=False):
    """top/front view, head up. legs: 4 right-side point lists (mirrored for the left unless legsL)."""
    P = P or SP; legs = legs or LEGS; legsL = legsL or [[(-a, b) for a, b in l] for l in legs]
    gid = uid('sa'); cid = uid('sc'); hid = uid('sh')
    o = f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" stroke-linejoin="round" stroke-linecap="round">'
    o += (f'<defs><radialGradient id="{gid}" cx=".38" cy=".3" r=".8"><stop offset="0" stop-color="{P["ab_hi"]}"/><stop offset=".55" stop-color="{P["ab_mid"]}"/>'
          f'<stop offset="1" stop-color="{P["ab_lo"]}"/></radialGradient><radialGradient id="{hid}" cx=".4" cy=".3" r=".8"><stop offset="0" stop-color="{P["ceph_hi"]}"/>'
          f'<stop offset="1" stop-color="{P["ceph"]}"/></radialGradient></defs>')
    if glow:
        o += f'<ellipse cx="0" cy="60" rx="300" ry="330" fill="{glow}" opacity=".35" filter="url(#b50)"/>'
    for l in legs + legsL:
        d = 'M' + ' L'.join(f'{a:.0f},{b:.0f}' for a, b in l)
        o += f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="17"/><path d="{d}" fill="none" stroke="{P["leg"]}" stroke-width="10"/>'
        o += f'<path d="{d}" fill="none" stroke="{P["leg_hi"]}" stroke-width="3" opacity=".7" transform="translate(-2 -2)"/>'
        for (a, b) in l[1:3]:
            o += f'<circle cx="{a}" cy="{b}" r="8" fill="{P["band"]}" stroke="{INK}" stroke-width="3"/>'
        # little hairs on the outer segment
        (a1, b1), (a2, b2) = l[2], l[3]
        for t in (.3, .6):
            hx, hy = a1 + (a2 - a1) * t, b1 + (b2 - b1) * t
            nx, ny = -(b2 - b1), (a2 - a1); n = math.hypot(nx, ny) or 1
            o += f'<path d="M{hx:.0f},{hy:.0f} l{nx / n * 9:.1f},{ny / n * 9:.1f}" stroke="{INK}" stroke-width="2.4"/>'
    # abdomen
    ab = f'<ellipse cx="0" cy="{100 * abd:.0f}" rx="{76 * abd:.0f}" ry="{92 * abd:.0f}"/>'
    o += f'<ellipse cx="0" cy="{100 * abd:.0f}" rx="{76 * abd:.0f}" ry="{92 * abd:.0f}" fill="url(#{gid})" stroke="{INK}" stroke-width="5"/>'
    o += f'<defs><clipPath id="{cid}">{ab}</clipPath></defs><g clip-path="url(#{cid})">'
    k = abd
    o += (f'<path d="M0,{30 * k:.0f} C{40 * k:.0f},{60 * k:.0f} {46 * k:.0f},{120 * k:.0f} {20 * k:.0f},{170 * k:.0f} L0,{196 * k:.0f} L{-20 * k:.0f},{170 * k:.0f} '
          f'C{-46 * k:.0f},{120 * k:.0f} {-40 * k:.0f},{60 * k:.0f} 0,{30 * k:.0f}Z" fill="{P["folium"]}" opacity=".75"/>')
    for i in range(5):
        yy = (58 + i * 26) * k; ww = (30 - abs(i - 1.5) * 5) * k
        o += f'<path d="M{-ww:.0f},{yy:.0f} L0,{yy + 12 * k:.0f} L{ww:.0f},{yy:.0f}" fill="none" stroke="{P["ab_hi"]}" stroke-width="{3.5 * k:.1f}" opacity=".7"/>'
    for sx_, sy_ in ((-44, 70), (44, 70), (-50, 118), (50, 118), (-34, 160), (34, 160)):
        o += f'<circle cx="{sx_ * k:.0f}" cy="{sy_ * k:.0f}" r="{6 * k:.1f}" fill="{P["spot"]}" opacity=".85"/>'
    o += f'<ellipse cx="{-28 * k:.0f}" cy="{50 * k:.0f}" rx="{20 * k:.0f}" ry="{30 * k:.0f}" fill="#fff" opacity=".45" transform="rotate(-25 {-28 * k:.0f} {50 * k:.0f})"/></g>'
    o += f'<path d="M{58 * k:.0f},{40 * k:.0f} C{82 * k:.0f},{80 * k:.0f} {82 * k:.0f},{130 * k:.0f} {52 * k:.0f},{170 * k:.0f}" fill="none" stroke="{rim}" stroke-width="5" opacity=".9"/>'
    # cephalothorax
    o += f'<ellipse cx="0" cy="-6" rx="44" ry="48" fill="url(#{hid})" stroke="{INK}" stroke-width="5"/>'
    o += '<path d="M-26,-30 C-18,-44 0,-50 14,-48" fill="none" stroke="#fff" stroke-width="5" opacity=".35"/>'
    o += f'<path d="M34,-34 C46,-14 46,8 34,28" fill="none" stroke="{rim}" stroke-width="4" opacity=".85"/>'
    # chelicerae
    o += f'<path d="M-12,-50 q-6 -16 2 -22 q8 6 6 22z M12,-50 q6 -16 -2 -22 q-8 6 -6 22z" fill="{P["ceph"]}" stroke="{INK}" stroke-width="3.5"/>'
    # eyes: two big + four small (whites are pure #ffffff, never the frog colour)
    dx, dy = look
    for ex in (-16, 16):
        o += f'<circle cx="{ex}" cy="-22" r="13" fill="#ffffff" stroke="{INK}" stroke-width="3.5"/>'
        if lids:
            o += f'<path d="M{ex - 13},-22 a13 13 0 0 1 26 0z" fill="{P["ceph"]}" stroke="{INK}" stroke-width="3"/><circle cx="{ex + dx * .6:.1f}" cy="{-18 + dy * .4:.1f}" r="4.5" fill="{INK}"/>'
        else:
            o += f'<circle cx="{ex + dx:.1f}" cy="{-22 + dy:.1f}" r="6" fill="{INK}"/><circle cx="{ex + dx + 2:.1f}" cy="{-24 + dy:.1f}" r="2" fill="#fff"/>'
    for ex, ey in ((-30, -36), (30, -36), (-8, -42), (8, -42)):
        o += f'<circle cx="{ex}" cy="{ey}" r="4" fill="{INK}"/><circle cx="{ex + 1}" cy="{ey - 1}" r="1.3" fill="#fff"/>'
    if face == 'o':
        o += f'<ellipse cx="0" cy="8" rx="5" ry="6" fill="#7a2f33" stroke="{INK}" stroke-width="2.5"/>'
    elif face == 'tired':
        o += f'<path d="M-8,10 q8 -6 16 0" fill="none" stroke="{INK}" stroke-width="3"/>'
    elif face == 'smile':
        o += f'<path d="M-8,6 q8 8 16 0" fill="none" stroke="{INK}" stroke-width="3"/>'
    o += '<ellipse cx="-28" cy="0" rx="6" ry="3.5" fill="#e98a8a" opacity=".5"/><ellipse cx="28" cy="0" rx="6" ry="3.5" fill="#e98a8a" opacity=".5"/>'
    if sweat:
        o += '<path d="M44 -52 q7 10 0 15 q-7 -5 0 -15z" fill="#bfe8ff" stroke="#1d2b1c" stroke-width="2.2"/>'
    return o + '</g>'


def larva(x, y, s, rot=0, face='smile', glow=None, col='#f6efd6', shade='#d9c79c', edge='#5a4630', arc=(205, -35), R=62, w=58):
    """pale, legless, C-shaped wasp larva; head at the arc start. face: smile | sleep | o | None"""
    o = f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" stroke-linecap="round" stroke-linejoin="round">'
    if glow:
        o += f'<ellipse cx="0" cy="0" rx="{R * 2.4:.0f}" ry="{R * 2.1:.0f}" fill="{glow}" opacity=".55" filter="url(#b24)"/>'
    a0, a1 = map(math.radians, arc)
    pts = [(R * math.cos(a0 + (a1 - a0) * t / 30), -R * math.sin(a0 + (a1 - a0) * t / 30)) for t in range(31)]
    d = 'M' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b in pts)
    o += f'<path d="{d}" fill="none" stroke="{edge}" stroke-width="{w + 9}"/>'
    o += f'<path d="{d}" fill="none" stroke="{shade}" stroke-width="{w}"/>'
    o += f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w * .62:.0f}" transform="translate(-4 -5)"/>'
    o += f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="{w * .16:.0f}" opacity=".7" transform="translate(-9 -12)"/>'
    # segment rings
    for i in range(3, 30, 3):
        (ax, ay), (bx, by) = pts[i - 1], pts[i + 1]
        tx, ty = bx - ax, by - ay; n = math.hypot(tx, ty); nx, ny = -ty / n, tx / n; cx, cy = pts[i]
        o += f'<path d="M{cx - nx * w * .48:.1f},{cy - ny * w * .48:.1f} Q{cx + tx / n * 6:.1f},{cy + ty / n * 6:.1f} {cx + nx * w * .48:.1f},{cy + ny * w * .48:.1f}" fill="none" stroke="{shade}" stroke-width="3.2" opacity=".9"/>'
    # head
    hx, hy = pts[0]
    o += f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{w * .5:.1f}" fill="#efd9a6" stroke="{edge}" stroke-width="4.5"/>'
    o += f'<path d="M{hx - 8:.1f},{hy + w * .44:.1f} l-4 9 M{hx + 8:.1f},{hy + w * .44:.1f} l4 9" stroke="#8a5a2a" stroke-width="4"/>'
    if face == 'smile':
        o += f'<circle cx="{hx - 9:.1f}" cy="{hy - 4:.1f}" r="4" fill="{edge}"/><circle cx="{hx + 9:.1f}" cy="{hy - 4:.1f}" r="4" fill="{edge}"/><path d="M{hx - 7:.1f},{hy + 7:.1f} q7 7 14 0" fill="none" stroke="{edge}" stroke-width="3"/>'
    elif face == 'sleep':
        o += f'<path d="M{hx - 14:.1f},{hy - 3:.1f} q5 5 10 0 M{hx + 4:.1f},{hy - 3:.1f} q5 5 10 0" fill="none" stroke="{edge}" stroke-width="3"/><path d="M{hx - 5:.1f},{hy + 9:.1f} q5 4 10 0" fill="none" stroke="{edge}" stroke-width="3"/>'
    elif face == 'o':
        o += f'<circle cx="{hx - 9:.1f}" cy="{hy - 4:.1f}" r="4" fill="{edge}"/><circle cx="{hx + 9:.1f}" cy="{hy - 4:.1f}" r="4" fill="{edge}"/><ellipse cx="{hx:.1f}" cy="{hy + 9:.1f}" rx="4" ry="5" fill="#7a2f33"/>'
    if face:
        o += f'<ellipse cx="{hx - 16:.1f}" cy="{hy + 5:.1f}" rx="4" ry="2.5" fill="#e98a8a" opacity=".6"/><ellipse cx="{hx + 16:.1f}" cy="{hy + 5:.1f}" rx="4" ry="2.5" fill="#e98a8a" opacity=".6"/>'
    return o + '</g>'


def wasp(x, y, s, flip=False, rot=0, wing=0, body='#1c1612', orange='#e0782a', hi='#ff9a4a', rim='#ffe2b0', eye='#3a1a10'):
    """side view, facing left: big eye, long antennae, slender petiole, long banded abdomen, long ovipositor, orange legs"""
    sx = -s if flip else s
    o = f'<g transform="translate({x} {y}) rotate({rot}) scale({sx} {s})" stroke="{INK}" stroke-linejoin="round" stroke-linecap="round">'
    # far wings
    o += f'<g transform="rotate({-18 - wing} -30 -16)"><path d="M-30,-16 C10,-70 120,-92 190,-74 C150,-50 60,-26 -30,-16Z" fill="#dff2ff" fill-opacity=".28" stroke="#9fc8e8" stroke-width="2.4"/></g>'
    # legs
    for bx, pts in ((-50, 'l-22 34 l-10 44 l-14 10'), (-32, 'l2 44 l-8 48 l-12 8'), (-14, 'l26 40 l10 56 l14 10')):
        o += f'<path d="M{bx},14 {pts}" fill="none" stroke="{INK}" stroke-width="8"/><path d="M{bx},14 {pts}" fill="none" stroke="{orange}" stroke-width="4"/>'
    # abdomen (petiole + long curved gaster)
    o += f'<path d="M-4,8 C14,14 24,18 34,22" fill="none" stroke="{INK}" stroke-width="10"/><path d="M-4,8 C14,14 24,18 34,22" fill="none" stroke="{body}" stroke-width="5"/>'
    gas = 'M30,14 C70,-2 140,10 182,52 C196,66 196,84 180,86 C140,90 70,60 34,34 C24,28 22,18 30,14Z'
    o += f'<path d="{gas}" fill="{body}" stroke-width="4"/>'
    for t, c in ((70, orange), (110, orange), (148, orange)):
        o += f'<path d="M{t},{6 + (t - 70) * .25:.0f} C{t + 6},{24 + (t - 70) * .3:.0f} {t + 4},{40 + (t - 70) * .3:.0f} {t - 6},{52 + (t - 70) * .25:.0f}" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="butt"/>'
    o += f'<path d="M40,12 C80,0 140,12 178,50" fill="none" stroke="{rim}" stroke-width="3.5" opacity=".85"/>'
    o += f'<path d="M184,80 C210,96 240,120 262,150" fill="none" stroke="{INK}" stroke-width="6"/><path d="M184,80 C210,96 240,120 262,150" fill="none" stroke="#c8602a" stroke-width="2.6"/>'
    # thorax
    o += f'<ellipse cx="-32" cy="0" rx="34" ry="24" fill="{body}" stroke-width="4"/><path d="M-50,-14 q18 -12 36 -4" fill="none" stroke="{orange}" stroke-width="6"/>'
    o += f'<path d="M-58,-12 q20 -16 46 -10" fill="none" stroke="{rim}" stroke-width="3" opacity=".8"/>'
    # head + eye + antennae
    o += f'<path d="M-78,-14 C-100,-60 -130,-80 -160,-86 M-74,-16 C-86,-70 -100,-100 -126,-118" fill="none" stroke="{INK}" stroke-width="5"/>'
    o += f'<path d="M-78,-14 C-100,-60 -130,-80 -160,-86 M-74,-16 C-86,-70 -100,-100 -126,-118" fill="none" stroke="{orange}" stroke-width="2"/>'
    o += f'<circle cx="-76" cy="-2" r="22" fill="{body}" stroke-width="4"/>'
    o += f'<ellipse cx="-80" cy="-6" rx="13" ry="16" fill="{eye}" stroke-width="2.5"/><circle cx="-84" cy="-12" r="4.5" fill="#fff" stroke="none" opacity=".9"/>'
    o += f'<path d="M-92,10 l-8 8 M-86,14 l-4 10" stroke="{INK}" stroke-width="4"/>'
    # near wing
    o += f'<g transform="rotate({-8 - wing} -30 -16)"><path d="M-30,-16 C20,-60 140,-70 210,-44 C160,-24 60,-8 -30,-16Z" fill="#e8f6ff" fill-opacity=".38" stroke="#b8dcf4" stroke-width="2.6"/>'
    o += '<path d="M-20,-18 C40,-40 120,-46 190,-42 M40,-30 l30,-26 M90,-34 l20,-24 M120,-30 l30 -6" fill="none" stroke="#b8dcf4" stroke-width="1.6" opacity=".8"/>'
    o += '<path d="M10,-34 C60,-50 120,-56 170,-50" fill="none" stroke="#fff" stroke-width="3" opacity=".55"/></g>'
    return o + '</g>'


def leaf(x, y, s, rot=0, col='#3f7a3a', dark='#1f4220', hi='#7ab85a', vein='#a8d88a'):
    o = f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" stroke-linejoin="round">'
    o += f'<path d="M0,0 C60,-70 200,-80 300,0 C200,80 60,70 0,0Z" fill="{col}" stroke="{dark}" stroke-width="5"/>'
    o += f'<path d="M0,0 C60,-70 200,-80 300,0 C200,-30 80,-20 0,0Z" fill="{hi}" opacity=".35"/>'
    o += f'<path d="M0,0 L300,0" stroke="{vein}" stroke-width="4" opacity=".8"/>'
    o += ''.join(f'<path d="M{t},0 q20 {-22 * sgn} 50 {-34 * sgn}" fill="none" stroke="{vein}" stroke-width="2.4" opacity=".6"/>' for t in (50, 110, 170, 230) for sgn in (1, -1))
    return o + '</g>'


def twig(d, w=26, col='#3a2a1e', hi='#7a5a3a', ink='#120a06'):
    return (f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="{w + 8}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{hi}" stroke-width="{max(3, w // 5)}" stroke-linecap="round" opacity=".7" transform="translate(-3 -4)"/>')


def cocoon(x, y, s, rot=0, col='#f2ead2', shade='#b8a880', glow=None):
    o = f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
    if glow:
        o += f'<ellipse cx="0" cy="0" rx="120" ry="160" fill="{glow}" opacity=".5" filter="url(#b24)"/>'
    o += f'<path d="M0,-110 L0,-80" stroke="#fff" stroke-width="5"/><ellipse cx="0" cy="0" rx="44" ry="84" fill="{col}" stroke="#6a5a3a" stroke-width="5"/>'
    for i in range(-3, 4):
        o += f'<path d="M-42,{i * 22} Q0,{i * 22 + 14} 42,{i * 22}" fill="none" stroke="{shade}" stroke-width="3" opacity=".8"/>'
    o += '<path d="M-24,-50 C-30,-10 -28,30 -16,60" fill="none" stroke="#fff" stroke-width="7" opacity=".6"/>'
    return o + '</g>'
def motes(n, x0, y0, x1, y1, col='#dfeee8', omax=.55, rmax=2.6):
    return ''.join(f'<circle cx="{random.uniform(x0, x1):.0f}" cy="{random.uniform(y0, y1):.0f}" r="{random.uniform(.8, rmax):.1f}" fill="{col}" opacity="{random.uniform(.1, omax):.2f}"/>' for _ in range(n))

