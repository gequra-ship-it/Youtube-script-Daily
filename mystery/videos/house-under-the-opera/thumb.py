"""Thumbnail: python3 -B thumb.py deliver/<slug>_thumbnail.png (layout: tools/thumb_lib.py)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403


def courtier():
    """One of the household: powdered wig, long jaw, somebody else's teeth."""
    d = f'stroke="{CREASE}" stroke-width="6" stroke-linejoin="round"'
    s = f'<path d="M-330 1000 Q-320 660 -90 620 H90 Q320 660 330 1000z" fill="{INK}" {d}/><path d="M-90 620 Q0 760 90 620 L70 780 Q0 860 -70 780z" fill="{CREAM}"/>'
    s += "".join(f'<ellipse cx="{q * 178}" cy="{210 + k * 92}" rx="56" ry="44" fill="{INK}" {d}/>' for q in (-1, 1) for k in range(4))
    s += f'<path d="M-134 170 Q-150 -20 0 -30 Q150 -20 134 170 L168 470 Q150 640 0 650 Q-150 640 -168 470z" fill="{INK}" {d}/><path d="M-160 220 Q-230 -110 0 -170 Q230 -110 160 220 Q130 40 0 30 Q-130 40 -160 220z" fill="{INK}" {d}/>'
    s += "".join(f'<circle cx="{q * 58}" cy="190" r="15" fill="{CREAM}"/>' for q in (-1, 1)) + f'<path d="M-10 230 L-22 320 Q0 334 22 320" fill="none" stroke="{CREASE}" stroke-width="7"/>'
    s += f'<path d="M-128 396 Q0 366 128 396 L112 560 Q0 590 -112 560z" fill="{RED}"/>'
    s += "".join(f'<rect x="{-118 + k * 34}" y="{392 - 10 * (1 - abs(k - 3) / 3):.0f}" width="31" height="70" rx="9" fill="{CREAM}"/><rect x="{-108 + k * 31}" y="{500 + 8 * (1 - abs(k - 3) / 3):.0f}" width="28" height="60" rx="9" fill="{CREAM}"/>' for k in range(7))
    return s


save(sys.argv[1], f'<g transform="translate({CX} 280) scale(.92)">{courtier()}</g>', ["I MADE", "THE TEETH"], "6 TIMES TOO BIG", rec="01:10", stamp_y=880)
