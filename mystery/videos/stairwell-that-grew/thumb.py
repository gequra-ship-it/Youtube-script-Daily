import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

K = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round"'
b = f'<g transform="translate({CX} 540)"><circle r="410" fill="#0b0d10"/><path d="M-420 -420 H-250 L-110 0 L-230 420 H-420z" fill="#7d8a80" {K}/><path d="M420 -420 H250 L110 0 L230 420 H420z" fill="#96a398" {K}/>'
for i in range(8):
    k = i / 8
    w, y, h = 236 - 120 * k, 400 - i * 52, 50 - 12 * k
    b += f'<rect x="{-w:.0f}" y="{y - h:.0f}" width="{2 * w:.0f}" height="{h:.0f}" fill="#c9cdb9" {K}/><rect x="{-w:.0f}" y="{y - h:.0f}" width="{2 * w:.0f}" height="{h:.0f}" fill="#000" opacity="{k * .75:.2f}"/>'
b += f'<path d="M-140 -30 Q-140 -130 -50 -150 H50 Q140 -130 140 -30z" fill="#3a3632" {K}/><path d="M-92 -240 Q-102 -404 0 -408 Q102 -404 92 -240 Q76 -112 0 -108 Q-76 -112 -92 -240z" fill="#f6f1e6" {K}/>'
b += '<circle cx="-36" cy="-276" r="27" fill="#fff" stroke="#59524a" stroke-width="6"/><circle cx="36" cy="-276" r="27" fill="#fff" stroke="#59524a" stroke-width="6"/><circle cx="-36" cy="-270" r="12"/><circle cx="36" cy="-270" r="12"/><ellipse cy="-168" rx="24" ry="32" fill="#2a1512"/>'
b += '<text x="-330" y="-60" font-family="monospace" font-weight="700" font-size="110" fill="#fff" transform="rotate(-6 -300 -60)">40</text></g>'
save(sys.argv[1], b, ["13 STEPS", "19 MILES"], "DON'T COUNT")
