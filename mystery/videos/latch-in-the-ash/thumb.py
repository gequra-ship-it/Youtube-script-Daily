"""Thumbnail: python3 -B thumb.py deliver/<slug>_thumbnail.png (layout: tools/thumb_lib.py)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403


def latch():
    """The figure on its pillar, both arms up, holding the tear in the sky shut."""
    d = f'stroke="{CREASE}" stroke-width="5" stroke-linejoin="round"'
    s = f'<path d="M0 -40 Q74 200 26 640 H-26 Q-74 200 0 -40z" fill="{CREAM}"/>'
    s += "".join(f'<path d="M{q * 84} 330 Q{q * 190} 290 {q * 206} 180 Q{q * 212} 90 {q * 60} 44" fill="none" stroke="{INK}" stroke-width="58" stroke-linecap="round"/>' for q in (1, -1))
    s += f'<path d="M-70 280 Q-124 310 -130 410 L-170 800 H170 L130 410 Q124 310 70 280 Q0 250 -70 280z" fill="{INK}" {d}/>' + "".join(f'<path d="M{k * 27} 480 L{k * 38} 790" stroke="{CREASE}" stroke-width="4"/>' for k in (-3, -2, -1, 1, 2, 3))
    s += f'<path d="M-58 214 Q-66 104 0 98 Q66 104 58 214 Q48 296 0 308 Q-48 296 -58 214z" fill="{INK}" {d}/><path d="M-34 204 q12 8 24 0 M10 204 q12 8 24 0" fill="none" stroke="{CREAM}" stroke-width="6" stroke-linecap="round"/>'
    s += f'<path d="M-60 360 L-26 420 L-54 480 L-14 560 L-40 660" fill="none" stroke="{CREAM}" stroke-width="7" stroke-linejoin="round"/>'
    return s + f'<path d="M-230 800 H230 L260 1000 H-260z" fill="{INK}" {d}/>'


save(sys.argv[1], f'<g transform="translate({CX} 130)">{latch()}</g>', ["IT HOLDS", "THE DOOR"], "43 YEARS LEFT", rec="00:43", stamp_y=800)
