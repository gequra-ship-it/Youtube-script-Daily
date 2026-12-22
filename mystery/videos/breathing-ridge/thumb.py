"""Thumbnail: python3 -B thumb.py deliver/<slug>_thumbnail.png (layout: tools/thumb_lib.py)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403


def organism():
    """The buried thing from above: a segmented shell with side spines, and one person standing on it."""
    s = ""
    for k in range(9, -1, -1):
        y, w = 330 + k * 62, 300 - abs(k - 2.5) ** 1.7 * 9
        for q in (-1, 1):
            s += f'<path d="M0 {y - 34} Q{q * w * .7:.0f} {y - 40} {q * w:.0f} {y + 26} L{q * (w + 74):.0f} {y + 118} Q{q * w * .8:.0f} {y + 66} 0 {y + 44}z" fill="{INK}" stroke="{CREASE}" stroke-width="5" stroke-linejoin="round"/>'
        s += f'<path d="M{-w * .3:.0f} {y + 40} Q0 {y - 62} {w * .3:.0f} {y + 40} Q0 {y + 66} {-w * .3:.0f} {y + 40}z" fill="{INK}" stroke="{CREASE}" stroke-width="5"/>'
    s += f'<path d="M-340 380 C-330 190 -170 130 0 130 C170 130 330 190 340 380 L300 450 Q270 330 150 316 Q0 296 -150 316 Q-270 330 -300 450z" fill="{INK}" stroke="{CREASE}" stroke-width="5"/>'
    s += "".join(f'<path d="M{q * 96} 250 Q{q * 150} 196 {q * 214} 262 Q{q * 150} 240 {q * 96} 250z" fill="{CREAM}"/>' for q in (-1, 1))
    man = f'<ellipse cx="0" cy="-92" rx="17" ry="20"/><path d="M-32 0 C-38 -46 -26 -66 0 -68 C26 -66 38 -46 32 0 L22 74 H4 L0 20 L-4 74 H-22z"/>'
    return s + f'<g transform="translate(0 590) scale(1.15)" fill="{CREAM}">{man}</g>'


save(sys.argv[1], f'<g transform="translate({CX} 20)">{organism()}</g>', ["WE BURIED IT", "ALIVE"], "UNDER 40,000 TONS", rec="00:11", stamp_y=790)
