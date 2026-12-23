import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

K = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round"'
b = f'<g transform="translate({CX} 540)"><circle r="410" fill="#8a5a34"/><rect x="-330" y="-420" width="660" height="300" fill="#fff0c9" {K}/><text x="0" y="-190" text-anchor="middle" font-family="DejaVu Sans Mono" font-weight="700" font-size="150" fill="#a5432a">40p</text>'
b += "".join(f'<rect x="{-318 + i * 108}" y="-100" width="92" height="84" rx="12" fill="{"#ffd76a" if i < 5 else "#fdfbf3"}" {K}/><text x="{-272 + i * 108}" y="-34" text-anchor="middle" font-family="DejaVu Sans Mono" font-weight="700" font-size="66" fill="#23304a">{c}</text>' for i, c in enumerate("MOTHER"))
b += f'<rect x="-250" y="20" width="500" height="390" fill="#14181c" {K}/><path d="M-120 110 H120 L92 380 H-92z" fill="#f4efe0" {K}/><path d="M-112 190 H112 L105 250 H-105z" fill="#a5672e"/><ellipse cy="110" rx="120" ry="34" fill="#9fe6ff" {K}/><path d="M-40 90 q-20 -40 0 -70 M20 90 q-20 -40 0 -70" stroke="#cfeef8" stroke-width="12" fill="none" stroke-linecap="round"/></g>'
save(sys.argv[1], b, ["IT POURED", "MY MOTHER"], "FORTY PENCE")
