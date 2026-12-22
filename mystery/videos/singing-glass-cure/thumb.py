"""Thumbnail: python3 -B thumb.py deliver/<slug>_thumbnail.png (layout: tools/thumb_lib.py)"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403


def giant():
    """The winged glass giant: long shard wings, faceted hood, no face."""
    s = ""
    for side in (-1, 1):
        for a, n, w in ((14, 470, 34), (30, 520, 40), (47, 540, 42), (64, 500, 38), (80, 430, 30), (-4, 400, 28)):
            r = math.radians(a)
            x, y = side * math.cos(r), -math.sin(r)
            px, py = -y, x
            bx, by, k = 60 * side, 560, .55
            s += f'<path d="M{bx + px * w * .4:.0f} {by + py * w * .4:.0f} L{bx + x * n * k + px * w:.0f} {by + y * n * k + py * w:.0f} L{bx + x * n:.0f} {by + y * n:.0f} L{bx + x * n * k - px * w * .3:.0f} {by + y * n * k - py * w * .3:.0f} L{bx - px * w * .4:.0f} {by - py * w * .4:.0f}z" fill="{INK}"/>'
            s += f'<path d="M{bx + x * 90:.0f} {by + y * 90:.0f} L{bx + x * n * .9:.0f} {by + y * n * .9:.0f}" stroke="{CREASE}" stroke-width="4"/>'
    s += f'<path d="M0 214 L62 300 L70 392 L150 440 L176 560 L140 760 L190 1100 H-190 L-140 760 L-176 560 L-150 440 L-70 392 L-62 300z" fill="{INK}" stroke="{GOLD}" stroke-width="7" stroke-linejoin="round"/>'
    s += f'<path d="M0 262 L36 312 L40 372 L0 402 L-40 372 L-36 312z" fill="#1d212a" stroke="{CREASE}" stroke-width="5"/><path d="M0 262 V402" stroke="{CREASE}" stroke-width="4"/>'
    ribs = "".join(f'<path d="M{8 * q} {470 + k * 42} Q{q * 90} {452 + k * 42} {q * (112 - k * 7)} {512 + k * 44}" fill="none" stroke="{CREAM}" stroke-width="{12 - k}" stroke-linecap="round"/>' for q in (-1, 1) for k in range(4))
    return s + ribs + f'<path d="M0 456 V640" stroke="{CREAM}" stroke-width="9" stroke-linecap="round"/>'


save(sys.argv[1], f'<g transform="translate({CX} 0)">{giant()}</g>', ["IT SINGS", "IN MY RIBS"], "40,000 PATIENTS", rec="14 HZ", stamp_y=800)
