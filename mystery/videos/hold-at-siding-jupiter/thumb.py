"""Thumbnail: python3 -B thumb.py deliver/<slug>_thumbnail.png (layout: tools/thumb_lib.py)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

# Jupiter; the Red Spot has a warship lying in it
bands = "".join(f'<path d="M-420 {y} q105 {q} 210 0 t210 0 t210 0 t210 0 V{y + 46} H-420z" fill="{INK}" opacity=".8"/>' for y, q in ((-250, 22), (-130, -20), (-20, 20), (260, -18)))
disc = f'<clipPath id="d"><circle r="372"/></clipPath><circle r="378" fill="{CREAM}" stroke="{INK}" stroke-width="13"/><g clip-path="url(#d)">{bands}<ellipse cx="20" cy="140" rx="300" ry="136" fill="{CREAM}"/><ellipse cx="20" cy="140" rx="276" ry="116" fill="{RED}"/></g>'
ship = f'<g transform="translate(20 146) rotate(-5)"><path d="M-226 -16 L-206 -4 L-214 14 L-190 34 H196 L214 -58 H176 L138 -18z" fill="{INK}" stroke="{CREAM}" stroke-width="7" stroke-linejoin="round"/>' + "".join(f'<rect x="{-150 + i * 40}" y="-32" width="24" height="16" fill="{INK}"/><rect x="{-150 + i * 40}" y="4" width="14" height="10" fill="{CREAM}"/>' for i in range(8)) + '</g>'
save(sys.argv[1], f'<g transform="translate({CX} 535)">{disc}{ship}</g>', ["I LIED TO", "A WARSHIP"], "FAKE ORDERS", rec="00:43", stamp_y=905)
