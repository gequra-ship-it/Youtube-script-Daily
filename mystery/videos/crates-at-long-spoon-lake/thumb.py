import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

K = 'stroke="#0c0e12" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"'
b = f'<g transform="translate({CX} 540)"><circle r="410" fill="#1f2c4a"/><circle cx="-190" cy="-230" r="56" fill="#fff3d0"/><path d="M-420 180 Q0 130 420 180 V420 H-420z" fill="#a9bcd9"/>'
s = "M40 -140 Q30 40 0 180 M0 180 L-60 420 M10 180 L90 420 M30 -110 L-120 60 L-150 250 M50 -110 L170 60 L190 250"
b += f'<path d="{s}" fill="none" stroke="#0c0e12" stroke-width="62" stroke-linecap="round" stroke-linejoin="round"/><path d="{s}" fill="none" stroke="#d9b0a0" stroke-width="42" stroke-linecap="round" stroke-linejoin="round"/>'
b += f'<g transform="translate(40 -220) rotate(12)"><path d="M-92 20 Q-124 -150 0 -160 Q124 -150 92 20 Q50 90 0 96 Q-50 90 -92 20z" fill="#d9b0a0" {K}/><ellipse cx="-38" cy="-50" rx="28" ry="36" fill="#0c0e12"/><ellipse cx="38" cy="-50" rx="28" ry="36" fill="#0c0e12"/><circle cx="-34" cy="-50" r="10" fill="#fff0c9"/><circle cx="42" cy="-50" r="10" fill="#fff0c9"/><ellipse cy="44" rx="26" ry="34" fill="#2a0f0c" {K}/><path d="M-90 108 Q0 146 90 108 L98 164 Q0 206 -98 164z" fill="#fdfbf3" {K}/></g>'
b += f'<rect x="-330" y="90" width="230" height="180" fill="#d9a868" {K}/><path d="M-330 150 H-100 M-330 210 H-100" stroke="#a5743f" stroke-width="8"/><text x="-306" y="204" font-family="DejaVu Sans Mono" font-weight="700" font-size="60" fill="#23180f">YOU</text></g>'
save(sys.argv[1], b, ["40 CRATES", "NEVER 39"], "DON'T SIGN IT")
