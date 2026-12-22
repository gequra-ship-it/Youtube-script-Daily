"""Thumbnail: python3 -B thumb.py deliver/<slug>_thumbnail.png (layout: tools/thumb_lib.py)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

# a head tipped right back, mouth wide open, birds going round over it
K = f'stroke="{INK}" stroke-width="12" stroke-linejoin="round"'
bird = lambda x, y, s, r: f'<path transform="translate({x} {y}) rotate({r}) scale({s})" d="M0 0 Q-16 -34 -58 -26 Q-30 -20 -12 8 L0 16 L12 8 Q30 -20 58 -26 Q16 -34 0 0z" fill="{INK}"/>'
birds = "".join(bird(*b) for b in ((-250, -190, 1.3, -14), (-140, -280, 1.2, 8), (10, -320, 1.4, -6), (160, -270, 1.2, 12), (260, -170, 1.4, -10), (-310, -60, 1.1, 10), (315, -40, 1.1, 6)))
man = f'<path d="M-330 420 Q-320 210 -120 170 L-90 40 H90 L120 170 Q320 210 330 420z" fill="{INK}"/><path d="M-84 190 L-92 0 H92 L84 190 Q0 240 -84 190z" fill="{CREAM}" {K}/>'
head = f'<path d="M-150 -60 Q-156 -210 0 -216 Q156 -210 150 -60 Q138 118 0 128 Q-138 118 -150 -60z" fill="{CREAM}" {K}/><ellipse cx="0" cy="-30" rx="94" ry="106" fill="{RED}" {K}/><path d="M-70 -100 Q0 -138 70 -100 L62 -78 Q0 -106 -62 -78z" fill="#fff"/><ellipse cx="0" cy="-170" rx="30" ry="15" fill="none" {K}/>'
save(sys.argv[1], f'<g transform="translate({CX} 560)">{birds}{man}{head}</g>', ["ONE WORD", "THREE GONE"], "YOU SAID IT TOO", rec="05:50", stamp_y=905)
