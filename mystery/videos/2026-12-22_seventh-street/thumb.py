"""Thumbnail (one per video), in the look of brand/banner.svg and brand/logo.svg: python3 -B thumb.py out.png"""
import os, subprocess, sys, tempfile

GOLD, CREAM, INK, RED = "#c9a46a", "#f0e2c2", "#0b0d12", "#c8372d"
CX, CY, RAD = 1445, 540, 420


def bar(x, y, w):
    return f'<rect x="{x}" y="{y}" width="{w}" height="30" fill="#1d212a"/>'


def serif(x, y, s, size, fill=CREAM):
    return f'<text x="{x}" y="{y}" font-family="\'Liberation Serif\', Georgia, serif" font-weight="700" font-size="{size}" letter-spacing="4" fill="{fill}">{s}</text>'


def mono(x, y, s, size, fill, extra=""):
    return f'<text x="{x}" y="{y}" font-family="\'Liberation Mono\', \'Courier New\', monospace" font-size="{size}" fill="{fill}" {extra}>{s}</text>'


# a hand far too long, reaching up from below the street: (base, knuckle, joint, tip, width)
FINGERS = (((1290, 960), (1226, 800), (1196, 640), (1206, 500), 50), ((1366, 930), (1342, 700), (1330, 520), (1352, 350), 54),
           ((1440, 930), (1446, 670), (1444, 470), (1452, 296), 56), ((1512, 940), (1548, 710), (1560, 540), (1548, 384), 52),
           ((1556, 1010), (1660, 860), (1706, 740), (1716, 620), 46))


def hand(fill, grow=0):
    s = f'<path d="M1250 1100 C1240 1000 1262 920 1300 880 H1530 C1580 920 1590 1000 1584 1100z" fill="{fill}" stroke="{fill}" stroke-width="{grow}"/>'
    for a, k, j, t, w in FINGERS:
        s += f'<path d="M{a[0]} {a[1]} L{k[0]} {k[1]} L{j[0]} {j[1]} L{t[0]} {t[1]}" fill="none" stroke="{fill}" stroke-width="{w + grow}" stroke-linecap="round" stroke-linejoin="round"/>'
        for x, y in (k, j):
            s += f'<ellipse cx="{x}" cy="{y}" rx="{w * .62 + grow / 2}" ry="{w * .7 + grow / 2}" fill="{fill}"/>'
        dx, dy = t[0] - j[0], t[1] - j[1]
        n = (dx * dx + dy * dy) ** .5
        ux, uy, h = dx / n, dy / n, w * .5
        tip = (t[0] + ux * 92 - uy * 10, t[1] + uy * 92 + ux * 10)  # a long nail that bends slightly inwards
        s += f'<path d="M{t[0] + uy * h} {t[1] - ux * h} Q{t[0] + uy * h + ux * 58} {t[1] - ux * h + uy * 58} {tip[0]} {tip[1]} Q{t[0] - uy * h + ux * 40} {t[1] + ux * h + uy * 40} {t[0] - uy * h} {t[1] + ux * h}z" fill="{fill}" stroke="{fill}" stroke-width="{4 + grow}" stroke-linejoin="round"/>'
    return s


def creases():
    s = ""
    for a, k, j, t, w in FINGERS:
        for x, y in (k, j):
            s += "".join(f'<path d="M{x - w * .36} {y + d} q{w * .36} -12 {w * .72} 0" fill="none" stroke="#5d4c31" stroke-width="4" stroke-linecap="round"/>' for d in (-12, 2, 16))
    return s


svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080">
<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14171e"/><stop offset="1" stop-color="#05060a"/></linearGradient>
<radialGradient id="disc" cx=".5" cy=".36" r=".72"><stop offset="0" stop-color="#e6c78e"/><stop offset=".6" stop-color="{GOLD}"/><stop offset="1" stop-color="#7a5c33"/></radialGradient>
<clipPath id="in"><circle cx="{CX}" cy="{CY}" r="{RAD}"/></clipPath></defs>
<rect width="1920" height="1080" fill="url(#bg)"/>
{bar(70, 60, 470)}{bar(70, 116, 330)}{bar(1640, 60, 230)}{bar(1720, 116, 150)}{bar(70, 1000, 260)}{bar(360, 1000, 420)}
<circle cx="{CX}" cy="{CY}" r="{RAD}" fill="url(#disc)"/>
<g clip-path="url(#in)"><g transform="translate(25 0)">{hand(INK)}{creases()}</g></g>
<circle cx="{CX}" cy="{CY}" r="{RAD + 32}" fill="none" stroke="#8a6a3b" stroke-width="7" stroke-dasharray="4 20" stroke-linecap="round"/>
<g transform="rotate(-9 {CX} 742)"><rect x="{CX - 330}" y="690" width="660" height="104" fill="{RED}"/>{mono(CX, 769, "REDACTED", 86, CREAM, 'text-anchor="middle" font-weight="700" letter-spacing="14"')}</g>
<circle cx="92" cy="256" r="21" fill="#d9443a"/>{mono(132, 273, "REC 03:00", 54, GOLD, 'letter-spacing="7"')}
{serif(66, 470, "IT KNOCKED", 132)}{serif(62, 700, "3 TIMES", 208)}
<rect x="70" y="756" width="800" height="6" fill="#8a6a3b"/>
<rect x="70" y="806" width="800" height="112" rx="12" fill="{GOLD}"/>{mono(470, 885, "UNDER 7TH STREET", 74, INK, 'text-anchor="middle" font-weight="700" letter-spacing="2"')}
</svg>'''

with tempfile.TemporaryDirectory() as tmp:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        pg = p.chromium.launch(executable_path=next((c for c in ("/opt/pw-browsers/chromium",) if os.path.exists(c)), None)).new_page(viewport={"width": 1920, "height": 1080})
        pg.set_content(f'<body style="margin:0">{svg}</body>')
        pg.screenshot(path=os.path.join(tmp, "t.png"))
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", os.path.join(tmp, "t.png"), "-vf", "scale=1280:720:flags=lanczos", sys.argv[1]], check=True)
