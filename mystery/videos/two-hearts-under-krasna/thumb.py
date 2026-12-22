"""Thumbnail: python3 -B thumb.py deliver/<slug>_thumbnail.png (layout: tools/thumb_lib.py)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

# her, asleep under the village, and the two lines
K = f'stroke="{INK}" stroke-width="12" stroke-linejoin="round" stroke-linecap="round"'
town = f'<path d="M-420 -190 H420 V-230 H330 L290 -270 L250 -230 H150 V-330 L110 -400 L70 -330 V-280 L0 -330 L-70 -280 V-230 H-170 L-215 -275 L-260 -230 H-420z" fill="{INK}"/>'
face = f'<path d="M-420 160 Q-330 -20 -190 -20 L-150 160z M-190 160 Q-230 -110 -20 -140 Q190 -150 240 0 Q270 110 170 160z" fill="{CREAM}" {K}/><path d="M-210 170 Q-290 -140 -40 -180 Q200 -200 270 -50 Q200 -100 90 -90 Q-40 -70 -80 40 Q-90 120 -120 170z" fill="{INK}"/><path d="M20 20 q56 38 112 4 M60 112 q50 26 90 -6 M196 26 q44 34 12 54" fill="none" {K}/>'
beat = f'<path d="M-420 250 H-250 l24 -60 l30 100 l26 -40 H-40 l24 -60 l30 100 l26 -40 H170 l24 -60 l30 100 l26 -40 H420" fill="none" stroke="{RED}" stroke-width="16" stroke-linejoin="round"/>'
save(sys.argv[1], f'<g transform="translate({CX} 540)">{town}{face}{beat}</g>', ["TWO", "HEARTBEATS"], "12 KM LONG", rec="26 S", stamp_y=905)
