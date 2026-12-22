"""Thumbnail: python3 -B thumb.py deliver/<slug>_thumbnail.png (layout: tools/thumb_lib.py)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403


def guard():
    """Half researcher in a lab coat, half the thing he guarded: spines, cheek plate, slit eye."""
    d = f'stroke="{CREASE}" stroke-width="5" stroke-linejoin="round"'
    s = f'<path d="M-400 960 C-396 690 -330 590 -120 560 L-90 470 H90 L120 560 C330 590 396 690 400 960z" fill="{INK}" {d}/>'
    s += "".join(f'<path d="M{x} {y} L{tx} {ty} L{x + 18} {y + 60}z" fill="{INK}" {d}/>' for x, y, tx, ty in ((20, 130, 90, -30), (80, 160, 210, 20), (120, 220, 290, 120), (136, 290, 300, 240)))
    s += f'<path d="M-150 300 C-156 170 -90 110 0 110 C90 110 156 170 150 300 C146 420 80 510 0 514 C-80 510 -146 420 -150 300z" fill="{INK}" {d}/>'
    s += f'<path d="M150 330 L74 380 L40 500 L86 520 L156 430z" fill="{INK}" {d}/>' + "".join(f'<path d="M{150 + k * 66} {600 + k * 26} L{190 + k * 74} {500 + k * 34} L{216 + k * 66} {626 + k * 30}z" fill="{INK}" {d}/>' for k in range(3))
    s += f'<path d="M36 300 Q84 246 140 290 Q88 330 36 300z" fill="{CREAM}"/><ellipse cx="88" cy="290" rx="7" ry="30" fill="{INK}"/>'
    s += f'<path d="M-120 304 Q-80 280 -40 304" fill="none" stroke="{CREASE}" stroke-width="8" stroke-linecap="round"/>'
    s += f'<rect x="-250" y="700" width="130" height="170" rx="10" fill="{CREAM}"/><rect x="-232" y="722" width="50" height="62" fill="{INK}"/><path d="M-170 734 H-138 M-170 760 H-138 M-232 812 H-138 M-232 838 H-160" stroke="{INK}" stroke-width="9"/><path d="M-190 700 L-110 566" stroke="{CREASE}" stroke-width="7"/>'
    return s


save(sys.argv[1], f'<g transform="translate({CX} 110)">{guard()}</g>', ["I GUARDED", "MY OWN KIND"], "CELL 4B", rec="00:12", stamp_y=790)
