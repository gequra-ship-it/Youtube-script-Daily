"""Thumbnail: python3 -B thumb.py deliver/<slug>_thumbnail.png (layout: tools/thumb_lib.py)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

# the drone under a dripping tap, in front of a clock stopped at fourteen past nine
K = f'stroke="{INK}" stroke-width="12" stroke-linejoin="round"'
clock = f'<circle cx="0" cy="-60" r="270" fill="{CREAM}" {K}/>' + "".join(f'<path d="M0 -304 V-274" stroke="{INK}" stroke-width="16" transform="rotate({i * 30} 0 -60)"/>' for i in range(12)) + f'<path d="M0 -60 L-132 -78" stroke="{INK}" stroke-width="26" stroke-linecap="round"/><path d="M0 -60 L206 -46" stroke="{RED}" stroke-width="17" stroke-linecap="round"/><circle cx="0" cy="-60" r="20" fill="{INK}"/>'
arm = "".join(f'<path d="M{q * 60} 170 L{q * 230} {130 + r * 90}" stroke="{INK}" stroke-width="30"/><rect x="{q * 230 - 22}" y="{88 + r * 90}" width="44" height="60" fill="{INK}"/><path d="M{q * 230 - 100} {84 + r * 90} h200" stroke="{INK}" stroke-width="16" stroke-linecap="round"/>' for q in (-1, 1) for r in (0, 1))
body = f'<rect x="-120" y="110" width="240" height="124" rx="50" fill="{INK}" stroke="{CREAM}" stroke-width="7"/><circle cx="0" cy="236" r="40" fill="{RED}" {K}/><circle cx="-10" cy="226" r="11" fill="{CREAM}"/><path d="M-70 230 V300 M70 230 V300 M-110 300 H-30 M30 300 H110" stroke="{INK}" stroke-width="16"/>'
save(sys.argv[1], f'<g transform="translate({CX} 540) scale(.96)">{clock}<g stroke="{CREAM}" stroke-width="0">{arm}</g>{body}</g>', ["EVERYONE", "DIED 9:14"], "I WASHED IT", rec="09:14", stamp_y=905)
