"""Thumbnail: python3 -B thumb.py deliver/<slug>_thumbnail.png (layout: tools/thumb_lib.py)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403


def sleeper(x, y, s, c, awake=False):
    """A head and shoulders; asleep, or wide awake."""
    e = f'<circle cx="-44" cy="-20" r="21" fill="{CREAM}"/><circle cx="44" cy="-20" r="21" fill="{CREAM}"/><circle cx="-44" cy="-20" r="9" fill="{INK}"/><circle cx="44" cy="-20" r="9" fill="{INK}"/>' if awake else "".join(f'<path d="M{q - 30} -18 Q{q} 8 {q + 30} -18" fill="none" stroke="{INK}" stroke-width="11" stroke-linecap="round"/>' for q in (-46, 46))
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-210 420 Q-200 160 -60 120 H60 Q200 160 210 420z" fill="{c}" stroke="{INK}" stroke-width="12"/><ellipse cx="0" cy="-20" rx="112" ry="142" fill="{c}" stroke="{INK}" stroke-width="12"/>{e}<path d="M-26 62 H26" stroke="{CREAM if awake else INK}" stroke-width="10" stroke-linecap="round"/></g>'


art = sleeper(-190, 0, .82, CREAM) + sleeper(190, 0, .82, CREAM) + sleeper(-90, 190, 1.0, CREAM) + sleeper(130, 210, 1.1, RED, True)
save(sys.argv[1], f'<g transform="translate({CX} 380)">{art}</g>', ["THREE IN", "FOUR OUT"], "COUNT AGAIN", rec="04:12", stamp_y=905)
