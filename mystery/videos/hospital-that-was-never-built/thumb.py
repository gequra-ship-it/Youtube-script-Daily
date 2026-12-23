"""Thumbnail: python3 -B thumb.py deliver/<slug>_thumbnail.png (layout: tools/thumb_lib.py)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

# six steps, a door, and a tall doctor who is the top of a head all the way around
K = f'stroke="{INK}" stroke-width="11" stroke-linejoin="round"'
hair = "".join(f'<path d="M0 -330 Q{q} -320 {q * 1.4:.0f} -258 M0 -330 Q{q} -372 {q * 1.2:.0f} -396" fill="none" stroke="{CREAM}" stroke-width="5" opacity=".55"/>' for q in (-44, -22, 0, 22, 44))
doc = f'<path d="M-112 150 L-96 -170 Q-88 -240 0 -246 Q88 -240 96 -170 L112 150z" fill="{CREAM}" {K}/><path d="M-70 -262 Q-88 -400 0 -414 Q88 -400 70 -262 Q50 -214 0 -210 Q-50 -214 -70 -262z" fill="{INK}" stroke="{CREAM}" stroke-width="5"/>{hair}<rect x="-70" y="-120" width="140" height="106" fill="{RED}" {K}/><path d="M-48 -88 H44 M-48 -62 H30 M-48 -36 H40" stroke="{CREAM}" stroke-width="8"/>'
door = f'<rect x="-190" y="-450" width="380" height="600" fill="{INK}"/><rect x="-162" y="-424" width="324" height="574" fill="{RED}"/>'
steps = "".join(f'<rect x="{-330 + i * 26}" y="{330 - i * 42}" width="{660 - i * 52}" height="44" fill="{CREAM}" {K}/>' for i in range(5))
save(sys.argv[1], f'<g transform="translate({CX} 560) scale(.9)">{door}{doc}{steps}</g>', ["640 BEDS", "NO BUILDING"], "NEVER BUILT", rec="00:45", stamp_y=905)
