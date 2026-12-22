"""Thumbnail: python3 -B thumb.py deliver/<slug>_thumbnail.png (layout: tools/thumb_lib.py)"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403


def hatched():
    """The dark ball in six-sided plates, broken open, and something looking out."""
    s = f'<circle cx="0" cy="330" r="330" fill="{INK}" stroke="{CREAM}" stroke-width="12"/>'
    for j in range(-3, 4):
        for i in range(-3, 4):
            cx, cy = i * 124 + (j % 2) * 62, j * 107
            if math.hypot(cx, cy) < 262:
                p = " ".join(f"{cx + 71 * math.cos(math.radians(a)):.0f},{330 + cy + 71 * math.sin(math.radians(a)):.0f}" for a in range(30, 390, 60))
                s += f'<polygon points="{p}" fill="none" stroke="{CREASE}" stroke-width="7"/>'
    s += f'<path d="M-190 330 L-150 230 L-90 262 L-30 170 L50 236 L120 180 L150 270 L210 320 L150 380 L170 460 L70 430 L10 500 L-60 430 L-140 460 L-130 380z" fill="{RED}" stroke="{CREAM}" stroke-width="11" stroke-linejoin="round"/>'
    return s + f'<path d="M-110 335 Q5 215 120 335 Q5 455 -110 335z" fill="{CREAM}"/><circle cx="5" cy="335" r="52" fill="{INK}"/><circle cx="-12" cy="318" r="14" fill="{CREAM}"/>'


save(sys.argv[1], f'<g transform="translate({CX} 190)">{hatched()}</g>', ["PLUTO", "HATCHED"], "26 SECONDS LEFT", rec="02:50", stamp_y=905)
