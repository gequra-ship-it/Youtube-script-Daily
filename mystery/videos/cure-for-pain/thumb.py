"""Thumbnail: python3 -B thumb.py deliver/<slug>_thumbnail.png (layout: tools/thumb_lib.py)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403


def pail():
    """The lunch pail with its lid up a hand's width, and something worried inside."""
    e = f'stroke="{CREAM}" stroke-width="11" stroke-linejoin="round"'
    s = f'<path d="M-120 60 Q-114 -60 0 -62 Q114 -60 120 60" fill="none" stroke="{CREAM}" stroke-width="30"/><path d="M-330 230 V170 Q-322 50 -170 46 H170 Q322 50 330 170 V230z" fill="{INK}" {e}/>'
    s += f'<rect x="-316" y="230" width="632" height="150" fill="#05070a"/><path d="M-160 330 q50 -66 100 0 q-50 44 -100 0z M60 330 q50 -66 100 0 q-50 44 -100 0z" fill="{CREAM}"/><circle cx="-108" cy="326" r="20" fill="{INK}"/><circle cx="108" cy="326" r="20" fill="{INK}"/><path d="M-176 286 L-76 256 M176 286 L76 256" stroke="{CREAM}" stroke-width="13" stroke-linecap="round"/>'
    s += f'<rect x="-330" y="372" width="660" height="330" rx="18" fill="{INK}" {e}/>' + "".join(f'<rect x="{x - 32}" y="350" width="64" height="86" fill="{CREAM}"/>' for x in (-210, 210))
    return s + "".join(f'<path d="M{x} 40 Q{x - 34} 380 {x} 706" fill="none" stroke="{RED}" stroke-width="17"/>' for x in (-280, 0, 280))


save(sys.argv[1], f'<g transform="translate({CX} 230)">{pail()}</g>', ["HOW DO", "YOU FEEL?"], "NEVER SAY ZERO", rec="16:10", stamp_y=905)
