import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

K = 'stroke="#0c0e12" stroke-width="11" stroke-linejoin="round" stroke-linecap="round"'
P = "#f2b894"


def limb(d, w=30):
    return f'<path d="{d}" fill="none" stroke="#0c0e12" stroke-width="{w + 18}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{P}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


b = f'<g transform="translate({CX} 540)"><circle r="410" fill="#1f2c4a"/><path d="M-420 250 Q0 200 420 250 V420 H-420z" fill="#2f4434"/>'
b += f'<g transform="translate(-160 -40)"><rect x="-15" y="190" width="30" height="280" fill="#8b979d" {K}/><path d="M0 -220 L220 0 L0 220 L-220 0z" fill="#f5b81e" {K}/><path d="M0 -188 L188 0 L0 188 L-188 0z" fill="none" stroke="#14181c" stroke-width="9"/><circle cx="6" cy="-96" r="40" fill="#14181c"/><path d="M-22 -50 Q0 -64 26 -50 L22 34 H-20z" fill="#14181c"/><path d="M-16 -40 L-66 -24 L-88 12 M18 -40 L62 -50 L88 -84 M-10 28 L-22 84 L-26 128 M12 28 L58 58 L40 110" fill="none" stroke="#14181c" stroke-width="27" stroke-linecap="round" stroke-linejoin="round"/></g>'
b += limb("M170 190 L160 290 L150 390 M210 190 L280 250 L240 340") + f'<ellipse cx="190" cy="120" rx="66" ry="110" fill="{P}" {K}/>' + limb("M150 60 L90 110 L60 190 M230 60 L300 40 L350 -30") + "".join(limb(d, 13) for d in ("M350 -30 L330 -110", "M350 -30 L366 -116", "M350 -30 L396 -96", "M60 190 L20 240", "M60 190 L50 262", "M60 190 L88 256"))
b += f'<ellipse cx="190" cy="-80" rx="140" ry="122" fill="{P}" {K}/><ellipse cx="140" cy="-140" rx="44" ry="24" fill="#ffd9c0" opacity=".7"/>' + "".join(f'<circle cx="{q}" cy="-70" r="37" fill="#7a3f14"/><circle cx="{q}" cy="-70" r="30" fill="#ff8a1e"/><circle cx="{q - 10}" cy="-80" r="11" fill="#ffe6b0"/>' for q in (136, 246)) + "</g>"
save(sys.argv[1], b, ["IT COPIED", "THE SIGNS"], "31 IN A ROW")
