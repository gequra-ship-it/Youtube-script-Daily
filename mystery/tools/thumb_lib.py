"""The one thumbnail layout of the channel (guideline 16): same look as brand/banner.svg and brand/logo.svg.
A video's thumb.py draws only the silhouette inside the gold disc and gives the words:

    from thumb_lib import *
    save(sys.argv[1], art, ["IT KNOCKED", "3 TIMES"], "UNDER 7TH STREET", rec="03:00")
"""
import os
import subprocess
import tempfile

GOLD, CREAM, INK, RED, LINE = "#c9a46a", "#f0e2c2", "#0b0d12", "#c8372d", "#8a6a3b"
CREASE = "#5d4c31"  # thin details on the black silhouette
CX, CY, RAD = 1445, 540, 420  # the disc on the 1920x1080 stage
LEFT, WIDTH = 70, 860  # the text column


def _font(kind, size):
    from PIL import ImageFont
    return ImageFont.truetype(f"/usr/share/fonts/truetype/liberation/Liberation{kind}-Bold.ttf", 200).getlength, size / 200


def _fit(text, kind, spacing, biggest):
    """Largest size at which the text fits the column."""
    length, _ = _font(kind, 200)
    return min(biggest, int((WIDTH - 20 - spacing * len(text)) / length(text) * 200))


def _bar(x, y, w):
    return f'<rect x="{x}" y="{y}" width="{w}" height="30" fill="#1d212a"/>'


def _mono(x, y, s, size, fill, extra=""):
    return f'<text x="{x}" y="{y}" font-family="\'Liberation Mono\', \'Courier New\', monospace" font-size="{size}" fill="{fill}" {extra}>{s}</text>'


def svg(art, lines, label, rec="", stamp="REDACTED", stamp_y=742):
    if len(lines) != 2 or len(" ".join(lines).split()) > 5:
        raise SystemExit("headline: two lines, at most 5 words together")
    a, b = (_fit(t, "Serif", 4, top) for t, top in zip(lines, (150, 208)))
    words = "".join(f'<text x="{LEFT - 6}" y="{y}" font-family="\'Liberation Serif\', Georgia, serif" font-weight="700" font-size="{s}" letter-spacing="4" fill="{CREAM}">{t}</text>'
                    for t, s, y in ((lines[0], a, 470), (lines[1], b, 700)))
    tag = _fit(label, "Mono", 2, 74)
    mark = f'<g transform="rotate(-9 {CX} {stamp_y})"><rect x="{CX - 330}" y="{stamp_y - 52}" width="660" height="104" fill="{RED}"/>{_mono(CX, stamp_y + 27, stamp, 86, CREAM, "text-anchor=%r font-weight=%r letter-spacing=%r" % ("middle", "700", "14"))}</g>' if stamp else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080">
<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14171e"/><stop offset="1" stop-color="#05060a"/></linearGradient>
<radialGradient id="disc" cx=".5" cy=".36" r=".72"><stop offset="0" stop-color="#e6c78e"/><stop offset=".6" stop-color="{GOLD}"/><stop offset="1" stop-color="#7a5c33"/></radialGradient>
<clipPath id="in"><circle cx="{CX}" cy="{CY}" r="{RAD}"/></clipPath></defs>
<rect width="1920" height="1080" fill="url(#bg)"/>
{_bar(70, 60, 470)}{_bar(70, 116, 330)}{_bar(1640, 60, 230)}{_bar(1720, 116, 150)}{_bar(70, 1000, 260)}{_bar(360, 1000, 420)}
<circle cx="{CX}" cy="{CY}" r="{RAD}" fill="url(#disc)"/><g clip-path="url(#in)">{art}</g>
<circle cx="{CX}" cy="{CY}" r="{RAD + 32}" fill="none" stroke="{LINE}" stroke-width="7" stroke-dasharray="4 20" stroke-linecap="round"/>
{mark}<circle cx="92" cy="256" r="21" fill="#d9443a"/>{_mono(132, 273, ("REC " + rec).strip(), 54, GOLD, 'letter-spacing="7"')}
{words}<rect x="{LEFT}" y="756" width="800" height="6" fill="{LINE}"/>
<rect x="{LEFT}" y="806" width="800" height="112" rx="12" fill="{GOLD}"/>{_mono(LEFT + 400, 885, label, tag, INK, 'text-anchor="middle" font-weight="700" letter-spacing="2"')}
</svg>'''


def save(out, art, lines, label, **kw):
    from playwright.sync_api import sync_playwright
    page_svg, exe = svg(art, lines, label, **kw), "/opt/pw-browsers/chromium"
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as p:
        pg = p.chromium.launch(**({"executable_path": exe} if os.path.exists(exe) else {})).new_page(viewport={"width": 1920, "height": 1080})
        pg.set_content(f'<body style="margin:0">{page_svg}</body>')
        pg.screenshot(path=os.path.join(tmp, "t.png"))
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", os.path.join(tmp, "t.png"), "-vf", "scale=1280:720:flags=lanczos", out], check=True)
