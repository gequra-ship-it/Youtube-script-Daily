import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

L = 'stroke="#14181c" stroke-width="11" stroke-linejoin="round" stroke-linecap="round"'
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#c9d4c0"/><g clip-path="url(#c)">'
# the water under the bath goes on for good
b += "".join(f'<rect x="{-300 + i * 22}" y="{-150 + i * 84}" width="{600 - i * 44}" height="560" fill="{c}"/>' for i, c in enumerate(("#5fb4cc", "#357a9c", "#1f5474", "#122e4b", "#0a182b", "#050d18")))
b += f'<path d="M-300 -150 V410 M300 -150 V410" stroke="#14181c" stroke-width="11"/><rect x="-420" y="-150" width="120" height="600" fill="#8a7f72"/><rect x="300" y="-150" width="120" height="600" fill="#8a7f72"/>'
b += f'<rect x="-345" y="-190" width="690" height="60" rx="26" fill="#fdfbf3" {L}/><path d="M230 -190 V-300 H140 V-262" fill="none" stroke="#14181c" stroke-width="46"/><path d="M230 -190 V-300 H140 V-262" fill="none" stroke="#9aa7ae" stroke-width="26"/>'
# somebody a long way down, looking up
b += '<g transform="translate(0 20) scale(.62)"><path d="M-30 0 L-130 -110 M30 0 L130 -110 M-20 120 L-50 260 M20 120 L50 260" stroke="#14181c" stroke-width="56" stroke-linecap="round"/><path d="M-30 0 L-130 -110 M30 0 L130 -110 M-20 120 L-50 260 M20 120 L50 260" stroke="#e6bfa5" stroke-width="36" stroke-linecap="round"/><path d="M-50 -10 H50 L40 150 H-40z" fill="#c4563f" stroke="#14181c" stroke-width="12"/><circle cy="-70" r="60" fill="#e6bfa5" stroke="#14181c" stroke-width="12"/></g>'
b += "".join(f'<circle cx="{x}" cy="{y}" r="{z}" fill="none" stroke="#d9f2f7" stroke-width="7"/>' for x, y, z in ((-120, -60, 15), (130, -80, 11), (170, 10, 17), (-190, 40, 12)))
b += "</g></g>"
save(sys.argv[1], b, ["THE POOL HAD", "NO BOTTOM"], "DON'T LOOK")
