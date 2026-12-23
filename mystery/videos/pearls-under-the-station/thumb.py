"""Thumbnail: python3 -B thumb.py deliver/<slug>_thumbnail.png (layout: tools/thumb_lib.py)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

# an open shell with a pearl, and the cook asleep inside the pearl
K = f'stroke="{INK}" stroke-width="12" stroke-linejoin="round"'
low = f'<path d="M-360 110 Q-330 330 0 350 Q330 330 360 110 Q200 190 0 190 Q-200 190 -360 110z" fill="{INK}" stroke="{CREAM}" stroke-width="7"/>'
up = f'<path d="M-360 40 Q-350 -300 0 -350 Q350 -300 360 40 Q200 -130 0 -130 Q-200 -130 -360 40z" fill="{INK}" stroke="{CREAM}" stroke-width="7"/>' + "".join(f'<path d="M{q * .5:.0f} -160 L{q * .8:.0f} -262" stroke="{CREAM}" stroke-width="7" opacity=".55"/>' for q in (-240, -120, 0, 120, 240))
pearl = f'<circle cx="0" cy="40" r="205" fill="{CREAM}" {K}/><path d="M-150 -40 Q-90 -130 30 -136 Q-60 -90 -110 -10z" fill="#fff"/>'
man = f'<g transform="translate(14 60)"><path d="M-70 20 Q-10 -70 70 -40 Q160 -60 150 20 L110 90 H-60 Q-100 70 -70 20z" fill="{RED}" {K}/><circle cx="-96" cy="10" r="52" fill="{GOLD}" {K}/><path d="M-128 8 q12 10 24 0 M-92 8 q12 10 24 0" fill="none" stroke="{INK}" stroke-width="8"/><path d="M-132 36 Q-114 20 -98 32 Q-82 20 -64 36 Q-82 46 -98 40 Q-114 46 -132 36z" fill="{INK}"/></g>'
save(sys.argv[1], f'<g transform="translate({CX} 540) scale(.98)">{up}{low}{pearl}{man}</g>', ["MEN BECOME", "PEARLS"], "I WAS THE COOK", rec="01:19", stamp_y=905)
