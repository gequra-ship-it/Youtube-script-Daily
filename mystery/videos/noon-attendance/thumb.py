"""Thumbnail: python3 -B thumb.py deliver/<slug>_thumbnail.png (layout: tools/thumb_lib.py)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403


def rite():
    """The black mask in its hood, seven stones behind."""
    d = f'stroke="{CREASE}" stroke-width="6" stroke-linejoin="round"'
    s = "".join(f'<path d="M{x - w} 640 L{x - w * .6:.0f} {640 - h} L{x + w * .5:.0f} {640 - h + 14} L{x + w} 640z" fill="{LINE}"/>' for x, w, h in ((-370, 50, 330), (370, 54, 380), (-290, 34, 210), (290, 34, 230)))
    s += f'<path d="M-250 1000 Q-300 560 -230 260 Q-160 -50 0 -60 Q160 -50 230 260 Q300 560 250 1000z" fill="{INK}" {d}/>'
    s += f'<g transform="translate(0 330) scale(1.12)"><path d="M-150 -170 Q0 -240 150 -170 Q176 0 110 140 Q50 226 0 232 Q-50 226 -110 140 Q-176 0 -150 -170z" fill="{INK}" stroke="{CREAM}" stroke-width="9"/>'
    s += "".join(f'<path d="M{q * 116} -26 Q{q * 66} -70 {q * 22} -20 Q{q * 66} -4 {q * 116} -26z" fill="{CREAM}"/><path d="M{q * 126} -78 Q{q * 70} -122 {q * 18} -70" fill="none" stroke="{CREAM}" stroke-width="8"/>' for q in (-1, 1))
    return s + f'<path d="M0 -40 L-14 56 Q0 70 16 58" fill="none" stroke="{CREASE}" stroke-width="8"/><path d="M-50 128 Q0 108 50 128" fill="none" stroke="{RED}" stroke-width="13" stroke-linecap="round"/></g>'


save(sys.argv[1], f'<g transform="translate({CX} 190)">{rite()}</g>', ["IT LEARNED", "THE LINES"], "EVERY DAY AT NOON", rec="12:00", stamp_y=850)
