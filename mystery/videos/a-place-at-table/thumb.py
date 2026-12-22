"""Thumbnail: python3 -B thumb.py deliver/<slug>_thumbnail.png (layout: tools/thumb_lib.py)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

# an old wireless with a flight of stairs going up inside its dial
K = f'stroke="{INK}" stroke-width="12" stroke-linejoin="round"'
box = f'<rect x="-290" y="-190" width="580" height="400" rx="60" fill="{INK}" stroke="{CREAM}" stroke-width="8"/><path d="M-120 -190 Q0 -330 120 -190" fill="none" stroke="{INK}" stroke-width="22"/>'
dial = f'<rect x="-245" y="-145" width="330" height="310" rx="26" fill="{CREAM}"/>'
stair = f'<path d="M-245 165 V120 H-190 V74 H-135 V28 H-80 V-18 H-25 V-64 H30 V-110 H85 V165z" fill="{INK}"/>'
steps = "".join(f'<ellipse cx="{-216 + i * 55}" cy="{104 - i * 46}" rx="19" ry="8" fill="{RED}"/>' for i in range(6))
knobs = f'<circle cx="188" cy="-70" r="56" fill="{RED}" stroke="{CREAM}" stroke-width="8"/><path d="M188 -70 L220 -104" stroke="{CREAM}" stroke-width="12"/><circle cx="188" cy="90" r="44" fill="{CREAM}"/><path d="M188 90 V58" stroke="{INK}" stroke-width="12"/>'
save(sys.argv[1], f'<g transform="translate({CX} 520)">{box}{dial}{stair}{steps}{knobs}</g>', ["312 HEARD", "THE END"], "ALL GONE", rec="21:35", stamp_y=905)
