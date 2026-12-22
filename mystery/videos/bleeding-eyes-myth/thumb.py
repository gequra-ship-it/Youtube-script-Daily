"""Thumbnail: python3 -B thumb.py deliver/<slug>_thumbnail.png (layout: tools/thumb_lib.py)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403


def shears(x, y, r, s=1.0):
    d = f'fill="{INK}" stroke="{CREASE}" stroke-width="5" stroke-linejoin="round"'
    half = "".join(f'<g transform="scale({q} 1) rotate(13)"><path d="M-12 10 L-24 -24 L-6 -230 L14 -24z" {d}/><path d="M-6 8 Q-52 70 -46 140 Q-30 186 4 160 Q26 120 10 12" fill="none" stroke="{INK}" stroke-width="20"/></g>' for q in (1, -1))
    return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{half}<circle r="12" fill="{CREAM}"/></g>'


def tall():
    """The Gutter-Tall Man: blank plate, wet coat, one shear-arm for each victim."""
    d = f'stroke="{CREASE}" stroke-width="5" stroke-linejoin="round"'
    s = "".join(f'<path d="M{q * 70} {y0} Q{q * (x * .7):.0f} {y1 - 30} {q * x} {y1}" fill="none" stroke="{INK}" stroke-width="38" stroke-linecap="round"/>' + shears(q * x, y1, q * r, .86) for q in (1, -1) for y0, x, y1, r in ((520, 250, 300, 26), (600, 300, 520, 62), (680, 270, 720, 128)))
    s += f'<path d="M-60 440 Q-190 470 -210 640 L-260 1000 H260 L210 640 Q190 470 60 440z" fill="{INK}" {d}/>' + "".join(f'<path d="M{k * 40} 600 L{k * 52} 1000" stroke="{CREASE}" stroke-width="4"/>' for k in (-3, -2, -1, 1, 2, 3))
    s += f'<path d="M-150 270 Q-160 90 0 84 Q160 90 150 270 Q130 450 0 496 Q-130 450 -150 270z" fill="{INK}" {d}/><path d="M-112 270 Q-120 126 0 120 Q120 126 112 270 Q96 414 0 456 Q-96 414 -112 270z" fill="{CREAM}"/>'
    return s


save(sys.argv[1], f'<g transform="translate({CX} 90)">{tall()}</g>', ["ONLY I", "COULD SEE IT"], "1 IN 40,000", rec="00:04", stamp_y=800)
