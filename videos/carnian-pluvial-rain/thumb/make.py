# Thumbnails A-C for carnian-pluvial-rain (guideline 16-6 / 16-8, brief tools/briefs/thumb_art.md). Run: python3 videos/carnian-pluvial-rain/thumb/make.py
# Title: "The Carnian Rain That Let Dinosaurs Rise" -> thumbnail texts avoid carnian/rain/let/dinosaurs/rise.
# A  1-2 MILLION YEARS      homage (film): Singin' in the Rain lamppost pose, redrawn: a small early dinosaur swings from a glowing lamppost
#                           in a night downpour among Triassic conifers, closed umbrella held out; the frog shelters under a seed-fern leaf.
#                           Script S01: "That rain fell for somewhere between one and two million years".
# B  THE OLD RULERS FADED   intuitive: one landscape split in two: red dry desert (left) / gray wet swamp under rain (right). A big crocodile-line
#                           predator stands stuck and glum in the mud at the border; a small two-legged dinosaur runs happily on the wet side.
#                           Script S20 "Crocodile-line hunters ... several of those lineages dwindled", S34 "an ending for the old rulers".
# C  BLAME THE VOLCANO?     intuitive: an ocean volcano (Wrangellia in Panthalassa) erupts lava under a huge dark cloud wall with lightning
#                           and rain curtains sweeping onto a conifer coast; the frog in a yellow raincoat watches from the shore rocks.
#                           Script S09 "The trigger was volcanic. Out in the Panthalassa Ocean, a giant volcanic province called Wrangellia".
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ckit import *
from thumb_lib import page, svg, lin, rad, spark


def veil(d, op=.6):
    return f'<path d="{d}" fill="#000" opacity="{op}" filter="url(#b50)"/>'


# =============================== A: Singin' in the Rain lamppost ===============================
def make_A():
    rnd = random.Random(11)
    PX, LY = 1180, 150          # post x, lantern centre y
    GY = 880                    # ground line
    d = FILTERS
    d += lin('skyA', [(0, '#071426'), (.55, '#0e2a44'), (1, '#16384f')])
    d += lin('gndA', [(0, '#1a2a30'), (1, '#070d12')])
    d += rad('lampA', PX, LY, 760, [(0, '#fff2c4', .95), (.18, '#ffd27a', .55), (.5, '#e09a3a', .18), (1, '#e09a3a', 0)])
    d += rad('poolA', PX + 60, GY + 70, 520, [(0, '#ffd890', .55), (.5, '#e0a050', .18), (1, '#e0a050', 0)])
    d += rad('vigA', 960, 540, 1150, [(0, '#000', 0), (.6, '#000', 0), (1, '#000', .7)])
    d += lin('postA', [(0, '#1c2228'), (.45, '#4a5560'), (.6, '#2a3038'), (1, '#0e1216')], x2=1, y2=0)
    d += lin('glassA', [(0, '#fffbe6'), (1, '#ffcf6a')])
    b = '<rect width="1920" height="1080" fill="url(#skyA)"/>'
    # far rain haze + far conifers
    b += rain(rnd, 260, 0, 1950, -60, 900, ang=10, lmin=40, lmax=90, col='#7fa6c8', omin=.06, omax=.2, w=(1.2, 1.8))
    for k in range(14):
        x = 60 + k * 140 + rnd.randint(-40, 40)
        b += conifer(x, GY - 20, rnd.randint(380, 520), '#18324a', op=.75)
    b += f'<rect x="0" y="{GY - 200}" width="1920" height="220" fill="#16384f" opacity=".35" filter="url(#b24)"/>'
    for k in range(10):
        x = rnd.choice([rnd.randint(-40, 760), rnd.randint(1500, 1960)])
        b += conifer(x, GY + 10, rnd.randint(520, 700), '#0b1c2a', op=.95)
    # lamp glow
    b += f'<ellipse cx="{PX}" cy="{LY}" rx="800" ry="760" fill="url(#lampA)"/>'
    # light cone + lit rain
    b += f'<path d="M{PX - 50} {LY + 40} L{PX + 50} {LY + 40} L{PX + 520} {GY + 60} L{PX - 520} {GY + 60}Z" fill="#ffe2a0" opacity=".10" filter="url(#b12)"/>'
    # ground
    b += f'<path d="M0 {GY} Q480 {GY - 14} 960 {GY + 4} Q1440 {GY + 18} 1920 {GY - 4} V1080 H0Z" fill="url(#gndA)"/>'
    b += f'<ellipse cx="{PX + 60}" cy="{GY + 70}" rx="620" ry="150" fill="url(#poolA)"/>'
    # puddles with lamp reflection
    for (cx, cy, rx, ry) in ((PX + 40, GY + 95, 360, 46), (560, GY + 140, 300, 34), (1660, GY + 60, 200, 22), (240, GY + 70, 180, 20)):
        b += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#2b4a60" opacity=".85"/>'
        b += f'<ellipse cx="{cx}" cy="{cy - 4}" rx="{rx * .92:.0f}" ry="{ry * .6:.0f}" fill="none" stroke="#8fb8d8" stroke-width="2" opacity=".35"/>'
    for k in range(9):
        y = GY + 62 + k * 7; w = 34 - k * 3 + rnd.randint(-4, 4)
        b += f'<rect x="{PX - w / 2 + rnd.randint(-6, 6)}" y="{y}" width="{w}" height="4" rx="2" fill="#ffe4a0" opacity="{.75 - k * .07:.2f}"/>'
    b += splashes(rnd, 30, 80, 1840, GY + 30, 1070)
    # ---- the dinosaur's tail goes behind the post ----
    s = 3.0
    spine = [(1000, 694), (1080, 724), (1170, 722), (1240, 698), (1292, 650), (1330, 594), (1362, 540), (1392, 492), (1412, 452)]
    ws = [3, 22, 44, 80, 112, 108, 74, 50, 42]
    far_leg = ((1272, 690), (1300, 770), (1236, 818), (1226, 846), 1)
    near_leg = ((1292, 676), (1384, 704), (1448, 752), (1490, 754), 1)
    far_arm = ((1350, 560), (1290, 530), (1206, 488))
    near_arm = ((1376, 570), (1446, 574), (1520, 556))
    # tail first (separate so the post can sit between tail and body)
    dd, body = dino(spine, ws, None, (far_leg, near_leg), (None, near_arm), s, mouth='open', idp='dA', head_ang=-50, head_s=2.7)
    d += dd
    # post (drawn over the tail, under the body)
    post = f'<path d="M{PX - 60} {GY + 6} L{PX + 60} {GY + 6} L{PX + 46} {GY - 40} L{PX - 46} {GY - 40}Z" fill="url(#postA)" stroke="{INK}" stroke-width="5"/>'
    post += f'<rect x="{PX - 54}" y="{GY - 52}" width="108" height="16" rx="5" fill="#3a444e" stroke="{INK}" stroke-width="4"/>'
    post += f'<path d="M{PX - 30} {GY - 52} Q{PX - 16} {GY - 120} {PX - 14} {GY - 200} L{PX - 11} {LY + 80} L{PX + 11} {LY + 80} L{PX + 14} {GY - 200} Q{PX + 16} {GY - 120} {PX + 30} {GY - 52}Z" fill="url(#postA)" stroke="{INK}" stroke-width="5"/>'
    for yy in (GY - 210, 520, LY + 140):
        post += f'<rect x="{PX - 22}" y="{yy}" width="44" height="14" rx="5" fill="#3a444e" stroke="{INK}" stroke-width="4"/>'
    post += f'<path d="M{PX - 6} {GY - 200} L{PX - 4} {LY + 90}" stroke="#ffe0a0" stroke-width="4" opacity=".45"/>'
    # lantern
    post += f'<path d="M{PX - 30} {LY + 80} L{PX + 30} {LY + 80} L{PX + 20} {LY + 62} L{PX - 20} {LY + 62}Z" fill="#2a3038" stroke="{INK}" stroke-width="4"/>'
    post += f'<path d="M{PX - 44} {LY - 52} L{PX + 44} {LY - 52} L{PX + 30} {LY + 62} L{PX - 30} {LY + 62}Z" fill="url(#glassA)" stroke="{INK}" stroke-width="5"/>'
    post += f'<path d="M{PX} {LY - 52} L{PX} {LY + 62} M{PX - 37} {LY - 4} L{PX + 37} {LY - 4}" stroke="#3a3020" stroke-width="3" opacity=".6"/>'
    post += f'<ellipse cx="{PX}" cy="{LY + 4}" rx="34" ry="44" fill="#fff" opacity=".7" filter="url(#b12)"/>'
    post += f'<path d="M{PX - 62} {LY - 52} L{PX + 62} {LY - 52} L{PX + 18} {LY - 92} L{PX - 18} {LY - 92}Z" fill="#2a3038" stroke="{INK}" stroke-width="5"/>'
    post += f'<circle cx="{PX}" cy="{LY - 102}" r="11" fill="#3a444e" stroke="{INK}" stroke-width="4"/>'
    post += f'<path d="M{PX - 50} {LY - 56} L{PX + 10} {LY - 86}" stroke="#ffe0a0" stroke-width="3" opacity=".5"/>'
    # split dino output: tail part is the first tube of spine; simplest: redraw post over the tail region only where it crosses
    b += body.replace('<!--POST-->', '')
    b += post
    # redraw the body (without the tail) over the post: clip to x > post right edge
    d += f'<clipPath id="cA"><rect x="{PX + 14}" y="0" width="1920" height="1080"/></clipPath>'
    b += f'<g clip-path="url(#cA)">{body}</g>'
    # gripping arm over the post (hand wraps it)
    b += arm(*far_arm, s, '#b0662a', lw=4)
    b += f'<path d="M{PX - 20} {478} q-6 14 4 26" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/><path d="M{PX - 20} {478} q-6 14 4 26" fill="none" stroke="#b0662a" stroke-width="5" stroke-linecap="round"/>'
    # closed umbrella held out (crook handle in the hand)
    hx, hy = near_arm[2]
    b += f'<path d="M{hx - 4} {hy + 6} q-6 -26 14 -28 q16 0 16 18 L{hx + 26} {hy}" fill="none" stroke="#1a1a1a" stroke-width="10" stroke-linecap="round"/>'
    b += f'<path d="M{hx + 26} {hy} L{hx + 250} {hy + 70}" stroke="#2a2a2a" stroke-width="7" stroke-linecap="round"/>'
    b += f'<path d="M{hx + 70} {hy + 6} Q{hx + 150} {hy + 2} {hx + 236} {hy + 64} Q{hx + 150} {hy + 50} {hx + 64} {hy + 26}Z" fill="#b0303c" stroke="{INK}" stroke-width="4"/>'
    b += f'<path d="M{hx + 80} {hy + 10} Q{hx + 150} {hy + 10} {hx + 220} {hy + 56}" fill="none" stroke="#ffb0a0" stroke-width="4" opacity=".7"/>'
    # rim light on the dino from the lamp (upper-left): soft glow
    b += f'<ellipse cx="1330" cy="560" rx="170" ry="220" fill="#ffd890" opacity=".08" filter="url(#b50)"/>'
    # ---- frog under a seed-fern leaf ----
    leaf = ('<path d="M48 -84 L48 -178" stroke="#3a5a2a" stroke-width="5"/>'
            '<g transform="translate(48 -178) scale(.8) translate(-48 178)"><path d="M-74 -150 Q-40 -222 48 -226 Q140 -222 168 -150 Q140 -168 118 -158 Q100 -176 78 -162 Q60 -178 40 -162 Q18 -178 0 -160 Q-20 -174 -40 -156 Q-58 -166 -74 -150Z" fill="#4f8a3a" stroke-width="4"/>'
            '<path d="M48 -224 L48 -164 M48 -210 L0 -168 M48 -210 L96 -168 M48 -196 L-36 -160 M48 -196 L130 -160" stroke="#2f5a22" stroke-width="3" fill="none"/>'
            '<path d="M-50 -170 Q-10 -214 48 -218" fill="none" stroke="#a8e070" stroke-width="5" opacity=".7"/></g>')
    for k in range(7):
        dx = -46 + k * 31; leaf += f'<path d="M{dx} {-152 + (k % 2) * 6} l-3 {16 + (k * 7) % 14}" stroke="#cfe6ff" stroke-width="3" opacity=".7"/>'
    b += f'<ellipse cx="790" cy="{GY + 112}" rx="170" ry="26" fill="#000" opacity=".35" filter="url(#b6)"/>'
    b += frog(790, GY + 108, 2.3, look=(4, -4), armR='M38 -24 q12 -30 10 -60', armL='M-34 -22 q-12 6 -14 20', front=leaf)
    # foreground rain (bright in the lamp light)
    b += rain(rnd, 150, 500, 1950, -40, 1060, ang=10, lmin=50, lmax=110, col='#dcecff', omin=.18, omax=.55)
    b += rain(rnd, 120, PX - 420, PX + 520, LY, GY + 40, ang=10, lmin=40, lmax=90, col='#ffe7b8', omin=.3, omax=.8)
    for sx_, sy_, ss in ((PX + 120, LY - 40, 20), (PX - 140, LY + 60, 16), (PX + 90, LY + 200, 12), (1600, 300, 14)):
        b += spark(sx_, sy_, ss, col='#fff1c8')
    b += '<rect width="1920" height="1080" fill="url(#vigA)"/>'
    b += veil('M0 0 H880 Q860 330 640 450 Q340 540 0 500Z', .55)
    b += veil('M1600 900 H1920 V1080 H1600Z', .35)
    return page('#071426', svg(d, b), [('1-2', 250, 'y'), ('MILLION', 150, 'w'), ('YEARS', 150, 'w')])

# =============================== B: dry red world | wet gray world ===============================
def make_B():
    rnd = random.Random(5)
    GY = 800
    border = [(915, -10), (890, 120), (922, 260), (870, 400), (890, 520), (800, 640), (790, 760), (690, 880), (640, 980), (560, 1090)]
    wet = 'M' + ' L'.join(f'{x} {y}' for x, y in border) + ' L1930 1090 L1930 -10Z'
    d = FILTERS
    d += lin('skyRB', [(0, '#e8743a'), (.5, '#f4a65a'), (1, '#ffd79a')])
    d += lin('skyGB', [(0, '#2a333c'), (.5, '#4a5660'), (1, '#6c7880')])
    d += lin('sandB', [(0, '#d0603a'), (1, '#7a2a1a')])
    d += lin('wgB', [(0, '#5c666a'), (1, '#20282c')])
    d += lin('mudB', [(0, '#6a5a44'), (1, '#3a2e22')])
    d += rad('sunB', 760, 170, 520, [(0, '#fffbe0', 1), (.2, '#ffe7a0', .7), (.6, '#ffb060', .2), (1, '#ff9040', 0)])
    d += rad('vigB', 960, 540, 1150, [(0, '#000', 0), (.62, '#000', 0), (1, '#000', .6)])
    d += rad('haloB', 1600, 720, 360, [(0, '#fff3c0', .5), (.5, '#ffd890', .15), (1, '#ffd890', 0)])
    d += f'<clipPath id="wetB"><path d="{wet}"/></clipPath>'
    # ---------------- dry world (whole frame, the wet world covers the right) ----------------
    b = '<rect width="1920" height="1080" fill="url(#skyRB)"/>'
    b += '<ellipse cx="760" cy="170" rx="560" ry="520" fill="url(#sunB)"/><circle cx="760" cy="170" r="66" fill="#fffbe6"/>'
    # heat shimmer lines
    for k in range(8):
        y = 560 + k * 26; b += f'<path d="M{rnd.randint(0, 300)} {y} q60 -8 120 0 t120 0 t120 0 t120 0" fill="none" stroke="#fff3d0" stroke-width="2" opacity=".18"/>'
    # mesas with strata
    for (x0, x1, top, h) in ((-40, 330, 600, 260), (250, 560, 650, 200), (500, 880, 620, 230)):
        b += f'<path d="M{x0} {GY + 20} L{x0 + 40} {top} L{x1 - 40} {top} L{x1} {GY + 20}Z" fill="#b8502e" stroke="#5a1e10" stroke-width="4"/>'
        for j in range(1, 6):
            y = top + j * (GY + 20 - top) / 6; b += f'<path d="M{x0 + 40 - j * 6} {y:.0f} L{x1 - 40 + j * 6} {y:.0f}" stroke="#7a2a1a" stroke-width="3" opacity=".45"/>'
        b += f'<path d="M{x0 + 40} {top} L{x1 - 40} {top}" stroke="#ffd0a0" stroke-width="5" opacity=".7"/>'
    b += f'<path d="M0 {GY} Q300 {GY - 30} 600 {GY - 4} Q800 {GY + 10} 960 {GY - 10} V1080 H0Z" fill="url(#sandB)"/>'
    # cracked ground
    for _ in range(26):
        x = rnd.randint(0, 880); y = rnd.randint(GY + 30, 1070); w = rnd.randint(40, 110)
        b += f'<path d="M{x} {y} l{w * .3:.0f} {rnd.randint(-10, 10)} l{w * .3:.0f} {rnd.randint(-14, 14)} l{w * .4:.0f} {rnd.randint(-10, 10)} M{x + w * .3:.0f} {y} l{rnd.randint(-10, 10)} {rnd.randint(12, 26)}" fill="none" stroke="#4a1a10" stroke-width="3" opacity=".6"/>'
    b += fern(150, GY + 60, 1.2, '#8a6a3a', dead=True)
    b += fern(560, GY + 40, 1.0, '#9a7040', dead=True, rot=8)
    # ---------------- wet world ----------------
    w = '<rect width="1920" height="1080" fill="url(#skyGB)"/>'
    w += blobs_(rnd, 30, 880, 1950, -60, 260, '#20282f', .5, .9, 120, 260)
    w += blobs_(rnd, 20, 880, 1950, 120, 360, '#59646c', .3, .5, 100, 220)
    for k in range(8):
        x = 960 + k * 130 + rnd.randint(-30, 30); w += conifer(x, GY - 10, rnd.randint(260, 380), '#2c3c3a', op=.85)
    w += f'<rect x="880" y="{GY - 160}" width="1100" height="180" fill="#6c7880" opacity=".35" filter="url(#b24)"/>'
    for x, h in ((1180, 560), (1800, 640), (1490, 470)):
        w += conifer(x, GY + 30, h, '#1f3a2c', line='#0c1a12', lw=3, rim='#9ab8a0')
    w += f'<path d="M540 {GY - 6} Q1200 {GY - 26} 1500 {GY} Q1700 {GY + 14} 1930 {GY - 10} V1080 H540Z" fill="url(#wgB)"/>'
    for (cx, cy, rx, ry) in ((1700, 950, 200, 26), (1250, 1030, 260, 30), (1820, 860, 120, 14)):
        w += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#8a9aa4" opacity=".55"/><ellipse cx="{cx}" cy="{cy - 3}" rx="{rx * .9:.0f}" ry="{ry * .5:.0f}" fill="none" stroke="#e0ecf2" stroke-width="2" opacity=".4"/>'
    w += rain(rnd, 460, 540, 1960, -60, 1060, ang=14, lmin=40, lmax=100, col='#dfe8ef', omin=.15, omax=.5)
    w += splashes(rnd, 30, 900, 1880, GY + 20, 1070)
    b += f'<g clip-path="url(#wetB)">{w}</g>'
    # border glow
    b += f'<path d="{smooth(border)}" fill="none" stroke="#fff3d6" stroke-width="16" opacity=".35" filter="url(#b12)"/>'
    b += f'<path d="{smooth(border)}" fill="none" stroke="#fff8e8" stroke-width="3" opacity=".6"/>'
    # ---------------- crocodile-line predator stuck in the mud ----------------
    s = 1.0
    spine = [(250, 760), (360, 742), (500, 706), (640, 680), (780, 668), (900, 676), (980, 690), (1040, 704)]
    ws = [6, 52, 104, 170, 190, 168, 130, 112]
    sk, dk, bl = '#8a7a52', '#5e5236', '#c8b88a'
    A_, B_ = sides(spine, ws)
    rb = ''
    # far legs (darker), stumps into the mud
    rb += tube([(660, 740), (700, 810), (690, 880)], [90, 64, 58], dk)
    rb += tube([(930, 730), (960, 800), (950, 880)], [80, 58, 52], dk)
    rb += tube(spine, ws, sk, lw=6)
    rb += line_along(B_, 2, 7, bl, 26, .55)
    rb += line_along(A_, 1, 8, '#ffe2b0', 7, .7)
    rb += scutes(A_, 1, 7, 1.6, col='#5a4a34', n=18)
    # skin texture
    for _ in range(80):
        i = rnd.randint(2, 6); t = rnd.random()
        x = spine[i][0] + (spine[i + 1][0] - spine[i][0]) * t + rnd.randint(-30, 30); y = spine[i][1] + (spine[i + 1][1] - spine[i][1]) * t + rnd.randint(-40, 40)
        rb += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.choice([3, 4, 5])}" fill="#3a3020" opacity=".18"/>'
    rb += rauisuchian_head(1030, 702, 16, 1.45, sk, bl, mouth=6, rim='#ffe2b0')
    # near legs
    rb += tube([(700, 730), (740, 812), (722, 900)], [110, 76, 66], sk, lw=6)
    rb += tube([(960, 726), (994, 806), (980, 900)], [96, 68, 60], sk, lw=6)
    rb += '<path d="M670 712 q30 -20 64 -6" fill="none" stroke="#ffe2b0" stroke-width="6" opacity=".6" stroke-linecap="round"/>'
    b += rb
    # mud pool over the legs
    b += '<path d="M470 872 Q560 826 700 840 Q860 812 1020 834 Q1180 816 1330 846 Q1440 870 1400 912 Q1260 976 960 980 Q700 984 520 950 Q430 916 470 872Z" fill="url(#mudB)" stroke="#2a2016" stroke-width="5"/>'
    b += '<path d="M520 872 Q640 840 760 852 Q900 830 1020 848 Q1160 834 1320 864" fill="none" stroke="#a8946e" stroke-width="5" opacity=".6"/>'
    for _ in range(14):
        x = rnd.randint(520, 1360); y = rnd.randint(880, 960); b += f'<path d="M{x} {y} q30 -6 60 0" fill="none" stroke="#9a8664" stroke-width="3" opacity=".5"/>'
    for (x, y) in ((690, 850), (722, 860), (960, 846), (984, 856)):
        b += f'<ellipse cx="{x}" cy="{y}" rx="44" ry="9" fill="none" stroke="#c8b48a" stroke-width="3" opacity=".6"/>'
    for (x, y, r) in ((640, 840, 16), (1080, 838, 12), (1180, 846, 14), (860, 832, 10)):
        b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#7a6a50" stroke="#2a2016" stroke-width="3"/><circle cx="{x - r * .3:.0f}" cy="{y - r * .3:.0f}" r="{r * .3:.0f}" fill="#d8c8a0" opacity=".6"/>'
    # rain drops running off the predator (it is on the wet side mostly)
    b += f'<g clip-path="url(#wetB)">{rain(rnd, 60, 600, 1400, 500, 860, ang=14, lmin=40, lmax=90, col="#eef4f8", omin=.3, omax=.7)}</g>'
    # ---------------- small dinosaur running on the wet side ----------------
    b += '<ellipse cx="1600" cy="720" rx="360" ry="300" fill="url(#haloB)"/>'
    b += '<ellipse cx="1580" cy="884" rx="130" ry="16" fill="#000" opacity=".3" filter="url(#b6)"/>'
    s = 2.3
    spine = [(1330, 612), (1400, 640), (1470, 660), (1540, 668), (1600, 660), (1648, 640), (1680, 606), (1700, 572), (1716, 548)]
    ws = [3, 18, 36, 64, 86, 80, 52, 38, 33]
    far_leg = ((1545, 680), (1500, 742), (1462, 800), (1430, 816), 1)
    near_leg = ((1565, 676), (1630, 742), (1606, 822), (1630, 876), 1)
    far_arm = ((1652, 660), (1690, 680), (1726, 668))
    near_arm = ((1660, 668), (1704, 694), (1744, 680))
    dd, body = dino(spine, ws, None, (far_leg, near_leg), (far_arm, near_arm), s, mouth='open', idp='dB', head_ang=-14, head_s=2.2)
    d += dd; b += body
    b += splashes(rnd, 3, 1600, 1680, 866, 884, col='#ffffff', op=.9)
    # ---------------- frog in a sun hat on the dry side ----------------
    hat = ('<ellipse cx="6" cy="-90" rx="66" ry="14" fill="#e8c878" stroke-width="3.4"/><path d="M-26 -92 Q-24 -128 6 -130 Q36 -128 38 -92Z" fill="#f0d488" stroke-width="3.4"/>'
           '<path d="M-26 -98 L38 -98 L38 -90 L-26 -90Z" fill="#c8483a" stroke-width="2.4"/>')
    sweat = '<path d="M-44 -76 q-8 12 0 16 q8 -4 0 -16z" fill="#bfe6ff" stroke-width="2.4"/>'
    b += '<ellipse cx="300" cy="1004" rx="120" ry="18" fill="#000" opacity=".3" filter="url(#b6)"/>'
    b += frog(300, 1000, 2.5, look=(5, -2), head=hat, front=sweat, armR='M38 -24 q24 -16 40 -40', armL='M-34 -22 q-14 6 -16 22')
    for sx_, sy_, ss in ((760, 300, 18), (1700, 420, 16), (1500, 560, 14), (1840, 640, 12)):
        b += spark(sx_, sy_, ss, col='#fff6d6')
    b += '<rect width="1920" height="1080" fill="url(#vigB)"/>'
    b += veil('M0 0 H700 Q680 300 500 420 Q260 500 0 480Z', .18)
    b += veil('M1620 900 H1920 V1080 H1620Z', .3)
    return page('#7a2a1a', svg(d, b), [('THE OLD', 120, 'w'), ('RULERS', 170, 'w'), ('FADED', 200, 'y')], outline='#2a0e06')


def blobs_(rnd, n, x0, x1, y0, y1, col, o0, o1, rmin, rmax):
    return ''.join(f'<ellipse cx="{rnd.randint(x0, x1)}" cy="{rnd.randint(y0, y1)}" rx="{rnd.randint(rmin, rmax)}" ry="{rnd.randint(rmin // 2, rmax // 2)}" '
                   f'fill="{col}" opacity="{rnd.uniform(o0, o1):.2f}"/>' for _ in range(n))


# =============================== C: ocean volcano under the cloud wall ===============================
def make_C():
    rnd = random.Random(23)
    HZ = 770                      # sea horizon
    VX, VY = 1420, 392            # crater
    d = FILTERS
    d += lin('skyC', [(0, '#0e0a14'), (.5, '#2a1e2a'), (1, '#5a3a34')])
    d += lin('seaC', [(0, '#1a2430'), (1, '#05080c')])
    d += lin('coneC', [(0, '#3a2a28'), (.6, '#1e1618'), (1, '#0c0a0c')])
    d += rad('lavaC', VX, VY, 700, [(0, '#fff2b0', .95), (.15, '#ffb040', .7), (.45, '#e0502a', .3), (1, '#a02010', 0)])
    d += rad('vigC', 960, 540, 1150, [(0, '#000', 0), (.6, '#000', 0), (1, '#000', .7)])
    d += lin('rcC', [(0, '#8a96a8'), (1, '#8a96a8')])
    d += '<filter id="turbC" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".012 .05" numOctaves="3" seed="4"/><feColorMatrix type="matrix" values="0 0 0 0 .55  0 0 0 0 .6  0 0 0 0 .68  0 0 0 1.4 -.55"/><feComposite in2="SourceGraphic" operator="in"/></filter>'
    b = '<rect width="1920" height="1080" fill="url(#skyC)"/>'
    # distant lava glow on the horizon / under the clouds
    b += f'<ellipse cx="{VX}" cy="{VY + 40}" rx="900" ry="640" fill="url(#lavaC)"/>'
    # far coastline (Pangaea) on the left with conifers
    b += f'<path d="M0 {HZ - 40} Q200 {HZ - 70} 420 {HZ - 40} Q600 {HZ - 20} 760 {HZ} L0 {HZ}Z" fill="#141018"/>'
    for k in range(12):
        x = 20 + k * 60 + rnd.randint(-10, 10); b += conifer(x, HZ - 34 + k * 3, rnd.randint(70, 110), '#0c0a10')
    # sea
    b += f'<rect x="0" y="{HZ}" width="1920" height="{1080 - HZ}" fill="url(#seaC)"/>'
    for k in range(40):
        y = HZ + 8 + k * 7 + rnd.randint(0, 4); w = 120 + k * 10 + rnd.randint(-40, 40)
        b += f'<rect x="{VX - w / 2 + rnd.randint(-80, 80):.0f}" y="{y}" width="{w}" height="3" rx="1.5" fill="#ff9a40" opacity="{max(.05, .5 - k * .012):.2f}"/>'
    # ---- volcano cone ----
    cone = f'M880 {HZ + 6} Q1060 {HZ - 70} 1190 {HZ - 190} Q1300 {VY + 140} {VX - 70} {VY + 6} L{VX - 40} {VY + 18} Q{VX} {VY + 30} {VX + 46} {VY + 16} L{VX + 76} {VY + 4} Q{VX + 160} {VY + 150} {VX + 250} {HZ - 180} Q{VX + 380} {HZ - 60} 1960 {HZ + 10} Z'
    b += f'<path d="{cone}" fill="url(#coneC)" stroke="#080608" stroke-width="5"/>'
    # rock texture / ridges
    for k in range(16):
        x0 = VX + rnd.randint(-60, 60); x1 = VX + rnd.randint(-460, 460)
        b += f'<path d="M{x0} {VY + 30} Q{(x0 + x1) / 2 + rnd.randint(-40, 40):.0f} {(VY + HZ) / 2:.0f} {x1} {HZ}" fill="none" stroke="#000" stroke-width="{rnd.choice([3, 4, 6])}" opacity=".35"/>'
    # rim light from the lava (left flank) and right flank
    b += f'<path d="M1200 {HZ - 180} Q1300 {VY + 140} {VX - 70} {VY + 6}" fill="none" stroke="#ff9a50" stroke-width="7" opacity=".8"/>'
    b += f'<path d="M{VX + 76} {VY + 4} Q{VX + 150} {VY + 140} {VX + 230} {HZ - 170}" fill="none" stroke="#ffb070" stroke-width="5" opacity=".6"/>'
    # lava rivers (glow + core)
    for pts in (((VX - 20, VY + 20), (VX - 60, VY + 120), (VX - 30, VY + 200), (VX - 120, HZ - 60), (VX - 180, HZ + 4)),
                ((VX + 30, VY + 20), (VX + 70, VY + 110), (VX + 140, VY + 190), (VX + 170, HZ - 50), (VX + 250, HZ + 4)),
                ((VX + 4, VY + 24), (VX + 10, VY + 140), (VX - 10, HZ - 100), (VX + 30, HZ + 2))):
        dd = smooth(pts)
        b += f'<path d="{dd}" fill="none" stroke="#ff6a20" stroke-width="34" opacity=".55" filter="url(#b12)"/>'
        b += f'<path d="{dd}" fill="none" stroke="#ff8a30" stroke-width="16" stroke-linecap="round"/>'
        b += f'<path d="{dd}" fill="none" stroke="#ffe08a" stroke-width="6" stroke-linecap="round"/>'
    # steam where the lava meets the sea
    for x in (VX - 180, VX + 250, VX + 30):
        b += f'<g filter="url(#b6)">' + blobs_(rnd, 6, x - 60, x + 60, HZ - 60, HZ - 10, '#d8d0d0', .2, .4, 30, 60) + '</g>'
    # ---- ash column + cloud wall ----
    b += f'<path d="M{VX - 60} {VY} Q{VX - 160} 250 {VX - 420} -20 L{VX + 460} -20 Q{VX + 180} 250 {VX + 70} {VY}Z" fill="#2a2024" opacity=".95"/>'
    d += lin('plC', [(0, '#3a2c30'), (.6, '#5a3a32'), (1, '#d0682e')])
    for k in range(26):
        t = k / 25; y = VY - 40 - t * 460; spread = 60 + t * 300
        for _ in range(2):
            x = VX + rnd.uniform(-spread, spread) * .8; r = 50 + t * 110 + rnd.uniform(-10, 20)
            b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="url(#plC)" opacity="{.97 - t * .15:.2f}"/>'
            b += f'<path d="M{x - r * .8:.0f} {y + r * .45:.0f} Q{x:.0f} {y + r * 1.05:.0f} {x + r * .8:.0f} {y + r * .45:.0f}" fill="none" stroke="#ffa050" stroke-width="4" opacity="{.55 - t * .45:.2f}"/>'
    # cloud wall across the sky (left)
    for k in range(5):
        y = 60 + k * 70
        b += blobs_(rnd, 22, -100, VX - 200, y - 60, y + 40, ['#1a141c', '#241c24', '#2e242a', '#3a2e30', '#463634'][k], .85, 1, 90, 200)
    b += f'<path d="M-40 400 Q300 380 600 410 Q900 440 1200 400 L1200 330 L-40 330Z" fill="#3a2e30"/>'
    for k in range(14):
        x = -40 + k * 95 + rnd.randint(-20, 20)
        b += f'<ellipse cx="{x}" cy="{400 + rnd.randint(-14, 20)}" rx="{rnd.randint(60, 100)}" ry="{rnd.randint(26, 44)}" fill="#463634" stroke="#a0603a" stroke-width="3" stroke-opacity=".5"/>'
    # rain curtains under the cloud wall
    for x0, w in ((60, 220), (360, 260), (700, 200), (930, 220)):
        b += f'<path d="M{x0} 420 L{x0 + w} 420 L{x0 + w - 140} {HZ + 40} L{x0 - 140} {HZ + 40}Z" fill="#8a96a8" opacity=".22" filter="url(#b12)"/>'
    b += rain(rnd, 380, -60, 1220, 410, HZ + 30, ang=18, lmin=40, lmax=110, col='#c8d4e4', omin=.1, omax=.45)
    # volcanic lightning in the column
    bolt = f'M{VX + 90} 60 L{VX + 10} 170 L{VX + 60} 180 L{VX - 40} 300 L{VX + 20} 300 L{VX - 50} 400'
    b += f'<path d="{bolt}" fill="none" stroke="#c8e0ff" stroke-width="22" opacity=".45" filter="url(#b12)"/>'
    b += f'<path d="{bolt}" fill="none" stroke="#ffffff" stroke-width="9" stroke-linejoin="round"/>'
    b += f'<path d="M{VX + 10} 170 L{VX - 80} 220 L{VX - 110} 290" fill="none" stroke="#e8f2ff" stroke-width="3"/>'
    # lava fountain at the crater
    b += f'<ellipse cx="{VX}" cy="{VY}" rx="180" ry="140" fill="#ffb040" opacity=".55" filter="url(#b24)"/>'
    for _ in range(70):
        a = math.radians(rnd.uniform(-150, -30)); r = rnd.uniform(20, 170)
        x = VX + math.cos(a) * r * 1.1; y = VY + math.sin(a) * r * 1.2
        rr = rnd.uniform(3, 9)
        b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr * 2.2:.1f}" fill="#ff7a20" opacity=".35"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{rr:.1f}" fill="{rnd.choice(["#ffe08a", "#ffb040", "#fff4c0"])}"/>'
    b += f'<ellipse cx="{VX}" cy="{VY - 20}" rx="70" ry="60" fill="#fff2b0" opacity=".9" filter="url(#b24)"/>'
    b += f'<ellipse cx="{VX}" cy="{VY + 4}" rx="56" ry="16" fill="#fff8d0"/>'
    # ---- foreground shore rocks + conifers ----
    b += f'<path d="M-20 1090 L-20 900 Q120 860 260 880 Q420 850 560 900 Q700 920 860 950 Q980 980 1060 1090Z" fill="#140f12" stroke="#050405" stroke-width="5"/>'
    b += f'<path d="M260 880 Q420 850 560 900 Q700 920 860 950" fill="none" stroke="#ff9a50" stroke-width="4" opacity=".55"/>'
    for (x, h) in ((80, 470), (230, 360)):
        b += conifer(x, 900, h, '#0e0c0e', line='#050405', lw=3, rim='#c06a3a')
    b += rain(rnd, 160, -40, 1100, 380, 1080, ang=18, lmin=60, lmax=130, col='#dde6f0', omin=.2, omax=.55, w=(2, 3))
    # ---- frog in a yellow raincoat on the rocks ----
    coat = ('<path d="M-36 -2 q-4 -22 0 -30 q14 6 22 6 l22 0 q12 0 32 -6 q6 12 2 32 q-38 8 -78 -2z" fill="#f2c230" stroke-width="3.4"/>'
            '<path d="M8 -26 L8 4" stroke-width="2.4"/><circle cx="14" cy="-16" r="2.6" fill="#2a2a2a" stroke="none"/><circle cx="14" cy="-5" r="2.6" fill="#2a2a2a" stroke="none"/>'
            '<path d="M-30 -24 q8 4 16 4" fill="none" stroke="#fff2a0" stroke-width="3" opacity=".8"/>')
    hat = ('<g transform="translate(0 -12)"><path d="M-40 -84 Q-30 -124 8 -126 Q46 -124 54 -84 Q70 -78 76 -66 Q40 -76 8 -78 Q-26 -76 -58 -64 Q-52 -80 -40 -84Z" fill="#f2c230" stroke-width="3.4"/>'
           '<path d="M-22 -110 q14 -10 30 -8" fill="none" stroke="#fff2a0" stroke-width="4" opacity=".8"/></g>')
    drops = ''.join(f'<path d="M{x} {y} q-4 8 0 11 q4 -3 0 -11z" fill="#cfe6ff" stroke-width="1.6"/>' for x, y in ((-50, -62), (68, -58), (-60, -48)))
    b += '<ellipse cx="760" cy="944" rx="120" ry="16" fill="#000" opacity=".4" filter="url(#b6)"/>'
    b += frog(760, 940, 2.6, look=(5, -3), mid=coat, head=hat, front=drops, armR='M38 -26 q30 -14 52 -40', armL='M-34 -22 q-14 6 -16 22')
    for sx_, sy_, ss in ((VX - 220, VY - 60, 18), (VX + 240, VY - 20, 16), (VX + 120, VY + 180, 12), (1760, 640, 14)):
        b += spark(sx_, sy_, ss, col='#fff1c8')
    b += '<rect width="1920" height="1080" fill="url(#vigC)"/>'
    b += veil('M0 0 H900 Q880 300 640 420 Q340 500 0 480Z', .35)
    b += veil('M1600 900 H1920 V1080 H1600Z', .35)
    return page('#0e0a14', svg(d, b), [('BLAME', 150, 'w'), ('THE', 110, 'w'), ('VOLCANO?', 170, 'y')])


if __name__ == '__main__':
    fns = {'A': make_A, 'B': make_B, 'C': make_C}
    for n in (sys.argv[1:] or fns):
        open(os.path.join(HERE, f'{n}.html'), 'w').write(fns[n]())
    print('ok')
