"""Thumbnail: python3 -B thumb.py deliver/<slug>_thumbnail.png (layout: tools/thumb_lib.py)"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403


def gauge():
    """The pressure gauge, needle past the red line, with a frightened pair of eyes in the dial."""
    a = lambda q: math.radians(135 + 270 * q / 350)
    s = f'<circle r="330" fill="{INK}" stroke="{CREAM}" stroke-width="16"/>'
    for q in range(0, 351, 25):
        r1, w = (236, 15) if q % 50 == 0 else (264, 8)
        s += f'<path d="M{r1 * math.cos(a(q)):.0f} {r1 * math.sin(a(q)):.0f} L{298 * math.cos(a(q)):.0f} {298 * math.sin(a(q)):.0f}" stroke="{RED if q >= 300 else CREAM}" stroke-width="{w}"/>'
    s += "".join(f'<path d="M{x - 74} -20 q74 -96 148 0 q-74 66 -148 0z" fill="{CREAM}"/><circle cx="{x}" cy="-22" r="29" fill="{INK}"/>' for x in (-104, 104))
    s += f'<path d="M-186 -84 L-52 -130 M186 -84 L52 -130" stroke="{CREAM}" stroke-width="17" stroke-linecap="round"/>'
    s += f'<path d="M{-60 * math.cos(a(320)):.0f} {150 - 60 * math.sin(a(320)):.0f} L250 214" stroke="{RED}" stroke-width="20" stroke-linecap="round"/><circle cy="140" r="34" fill="{RED}"/>'
    return s


save(sys.argv[1], f'<g transform="translate({CX} 540)">{gauge()}</g>', ["KEEP IT", "QUIET"], "IT KNOCKS BACK", rec="26:46", stamp_y=905)
