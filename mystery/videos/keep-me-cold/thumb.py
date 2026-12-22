"""Thumbnail: python3 -B thumb.py deliver/<slug>_thumbnail.png (layout: tools/thumb_lib.py)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403


def shed():
    """A man from behind, split open down the back, nothing inside; plates of the big one behind him."""
    d = f'stroke="{CREASE}" stroke-width="5" stroke-linejoin="round"'
    s = "".join(f'<path d="M{x} {y} h150 v96 q-75 64 -150 0z" fill="none" stroke="{LINE}" stroke-width="9"/>' for j, y in enumerate(range(-60, 700, 108)) for x in range(-450 + (j % 2) * 75, 450, 150))
    s += f'<path d="M-58 250 Q-60 300 -120 322 Q-290 370 -316 560 L-350 1000 H350 L316 560 Q290 370 120 322 Q60 300 58 250z" fill="{INK}" {d}/><path d="M-112 140 Q-124 -24 0 -30 Q124 -24 112 140 Q100 262 0 282 Q-100 262 -112 140z" fill="{INK}" {d}/>'
    s += f'<path d="M0 60 Q26 240 40 420 Q74 640 46 1000 H-46 Q-74 640 -40 420 Q-26 240 0 60z" fill="{CREAM}"/><path d="M0 110 Q14 260 22 430 Q44 640 28 1000 H-28 Q-44 640 -22 430 Q-14 260 0 110z" fill="{INK}"/>'
    return s + "".join(f'<path d="M{q * 44} {y} q{q * 40} 16 {q * 66} 70" fill="none" stroke="{CREASE}" stroke-width="6"/>' for q in (-1, 1) for y in (420, 540, 660))


save(sys.argv[1], f'<g transform="translate({CX} 170)">{shed()}</g>', ["IT WAS", "JUST SKIN"], "7 MILES LONG", rec="00:11", stamp_y=800)
