"""Thumbnail: python3 -B thumb.py deliver/<slug>_thumbnail.png (layout: tools/thumb_lib.py)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

# the ox with an old man's face, looking for the word it lost
K = f'stroke="{INK}" stroke-width="12" stroke-linejoin="round"'
horns = "".join(f'<g transform="scale({q} 1)"><path d="M62 -206 Q76 -330 190 -350 Q262 -366 250 -400 Q330 -300 236 -232 Q170 -190 140 -170z" fill="{INK}"/><path d="M150 -110 Q250 -160 300 -100 Q240 -50 150 -70z" fill="{CREAM}" {K}/></g>' for q in (-1, 1))
face = f'<path d="M-150 -190 Q-176 -20 -140 120 Q-110 250 0 280 Q110 250 140 120 Q176 -20 150 -190 Q0 -270 -150 -190z" fill="{CREAM}" {K}/><path d="M-160 -170 Q-60 -100 0 -140 Q60 -100 160 -170 Q90 -280 0 -270 Q-90 -280 -160 -170z" fill="{INK}"/>'
eyes = "".join(f'<ellipse cx="{q * 66}" cy="-10" rx="42" ry="28" fill="#fff" {K}/><circle cx="{q * 66 + 16}" cy="-20" r="15" fill="{RED}"/>' for q in (-1, 1)) + f'<path d="M-112 -66 Q-66 -96 -26 -72 M26 -84 Q66 -112 112 -72" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><path d="M-10 20 L-34 110 H34 L10 20" fill="none" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/><ellipse cx="0" cy="176" rx="36" ry="20" fill="{INK}"/>'
save(sys.argv[1], f'<g transform="translate({CX} 560)">{horns}{face}{eyes}</g>', ["KEEP IT", "FORGETTING"], "EVERY 378 DAYS", rec="THU", stamp_y=905)
