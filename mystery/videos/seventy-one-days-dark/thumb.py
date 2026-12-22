"""Thumbnail: python3 -B thumb.py deliver/<slug>_thumbnail.png (layout: tools/thumb_lib.py)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403


def outside():
    """The steel door raised a hand's width, and those outside looking in."""
    s = f'<rect x="-460" y="-120" width="920" height="400" fill="{INK}"/>' + "".join(f'<path d="M-460 {y} H460" stroke="{CREASE}" stroke-width="7"/>' for y in range(-40, 270, 84))
    s += f'<text x="0" y="210" text-anchor="middle" font-family="DejaVu Sans Mono" font-weight="700" font-size="290" fill="{CREAM}">9</text><rect x="-460" y="270" width="920" height="30" fill="{RED}"/>'
    s += f'<path d="M-460 1000 V520 Q-330 370 -200 480 Q-100 350 0 450 Q100 350 200 480 Q330 370 460 520 V1000z" fill="{INK}" stroke="{CREASE}" stroke-width="7"/>'
    s += "".join(f'<path d="M{x - 52} {y} q20 -22 42 0 q-22 14 -42 0z M{x + 12} {y} q20 -22 42 0 q-22 14 -42 0z" fill="{CREAM}"/>' for x, y in ((-200, 545), (0, 520), (200, 545)))
    return s


save(sys.argv[1], f'<g transform="translate({CX} 190)">{outside()}</g>', ["THEY ONLY", "KNOCKED"], "71 DAYS DARK", rec="21:00", stamp_y=905)
