"""Thumbnail: python3 -B thumb.py deliver/<slug>_thumbnail.png (layout: tools/thumb_lib.py)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403


def patient():
    """A man in a coat whose head is a scored white tablet, asleep, with rods in the brow."""
    s = f'<path d="M-330 640 Q-310 250 -90 190 H90 Q310 250 330 640z" fill="{INK}" stroke="{CREAM}" stroke-width="10"/><path d="M-90 190 L0 420 L90 190z" fill="{CREAM}"/>'
    s += "".join(f'<g transform="rotate({-34 + i * 11} 60 -120)"><rect x="50" y="-350" width="20" height="190" fill="{RED}" stroke="{INK}" stroke-width="6"/></g>' for i in range(7))
    s += f'<circle cx="0" cy="-10" r="222" fill="{CREAM}" stroke="{INK}" stroke-width="12"/><circle cx="0" cy="-10" r="190" fill="none" stroke="{INK}" stroke-width="5" opacity=".35"/><path d="M-190 -20 H190" stroke="{INK}" stroke-width="13" opacity=".8"/>'
    return s + "".join(f'<path d="M{x - 52} 34 Q{x} 74 {x + 52} 34" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>' for x in (-88, 88)) + f'<path d="M-40 126 H40" stroke="{INK}" stroke-width="11" stroke-linecap="round"/>'


save(sys.argv[1], f'<g transform="translate({CX} 460)">{patient()}</g>', ["ONE, AND", "IT'S GONE"], "400 MILLION SOLD", rec="16:10", stamp_y=905)
