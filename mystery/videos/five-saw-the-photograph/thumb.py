"""Thumbnail: python3 -B thumb.py deliver/<slug>_thumbnail.png (layout: tools/thumb_lib.py)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403


def boy():
    """The small one in its corner, both hands over its face."""
    e = f'stroke="{INK}" stroke-width="11" stroke-linejoin="round" stroke-linecap="round"'
    s = f'<path d="M-460 -120 H0 V560 L-460 760z" fill="{INK}" opacity=".78"/><path d="M0 -120 H460 V760 L0 560z" fill="{INK}" opacity=".62"/>'
    s += f'<path d="M-190 1000 Q-200 610 -110 570 H110 Q200 610 190 1000z" fill="{CREAM}" {e}/><path d="M-160 640 Q-330 700 -210 480 L-120 380 M160 640 Q330 700 210 480 L120 380" fill="none" stroke="{INK}" stroke-width="92" stroke-linecap="round" stroke-linejoin="round"/><path d="M-160 640 Q-330 700 -210 480 L-120 380 M160 640 Q330 700 210 480 L120 380" fill="none" stroke="{CREAM}" stroke-width="70" stroke-linecap="round" stroke-linejoin="round"/>'
    s += f'<path d="M-170 330 Q-180 70 0 66 Q180 70 170 330 Q150 540 0 556 Q-150 540 -170 330z" fill="{CREAM}" {e}/><path d="M-186 420 Q-220 40 0 34 Q220 40 186 420 L150 250 L110 290 L70 220 L20 280 L-30 216 L-76 286 L-116 230 L-150 300z" fill="{INK}"/>'
    for q in (-1, 1):
        s += f'<ellipse cx="{q * 74}" cy="446" rx="72" ry="58" fill="{CREAM}" {e}/>' + "".join(f'<path d="M{q * (20 + i * 38)} 420 L{q * (16 + i * 40)} {(262, 244, 256, 288)[i]}" stroke="{INK}" stroke-width="46" stroke-linecap="round"/><path d="M{q * (20 + i * 38)} 430 L{q * (16 + i * 40)} {(262, 244, 256, 288)[i]}" stroke="{CREAM}" stroke-width="29" stroke-linecap="round"/>' for i in range(4))
    return s


save(sys.argv[1], f'<g transform="translate({CX} 190)">{boy()}</g>', ["DO I", "KNOW YOU?"], "5 PEOPLE SAW HIM", rec="19:76", stamp_y=905)
