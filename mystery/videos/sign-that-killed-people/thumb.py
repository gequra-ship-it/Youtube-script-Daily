"""Thumbnail: python3 -B thumb.py deliver/<slug>_thumbnail.png (layout: tools/thumb_lib.py)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

# the sign, and the tall gray thing standing right behind it
K = f'stroke="{INK}" stroke-width="12" stroke-linejoin="round"'
tall = f'<path d="M-66 260 L-78 -190 L-60 -330 L-74 -392 L-36 -366 L-24 -440 L6 -384 L34 -446 L44 -366 L72 -398 L62 -320 L80 -180 L66 260z" fill="{INK}" stroke="{CREAM}" stroke-width="6"/><path d="M-74 -140 L-220 10 L-250 250 M76 -150 L216 0 L256 240" fill="none" stroke="{CREAM}" stroke-width="46"/><path d="M-74 -140 L-220 10 L-250 250 M76 -150 L216 0 L256 240" fill="none" stroke="{INK}" stroke-width="35"/><ellipse cx="0" cy="-262" rx="44" ry="64" fill="{CREAM}"/>'
lines = "".join(f'<rect x="-200" y="{176 + i * 46}" width="{w}" height="20" fill="{CREAM}"/>' for i, w in enumerate((380, 330, 390)))
sign = f'<rect x="-190" y="280" width="36" height="260" fill="{INK}"/><rect x="154" y="280" width="36" height="260" fill="{INK}"/><rect x="-252" y="40" width="504" height="290" fill="{RED}" {K}/><text x="-208" y="140" font-family="DejaVu Sans Mono" font-weight="700" font-size="110" fill="{CREAM}">DANGER</text>{lines}'
save(sys.argv[1], f'<g transform="translate({CX} 540) scale(.95)">{tall}{sign}</g>', ["THIS SIGN", "KILLS"], "DON'T ANSWER", rec="02:10", stamp_y=905)
