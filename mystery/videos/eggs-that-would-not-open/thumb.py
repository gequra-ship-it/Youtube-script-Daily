import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#241a12"/><g clip-path="url(#c)">'
O = 'M0 -330 C150 -300 232 -60 232 90 C232 250 130 330 0 330 C-130 330 -232 250 -232 90 C-232 -60 -150 -300 0 -330Z'
b += f'<path d="{O}" fill="#e98b2e" stroke="#14181c" stroke-width="26"/>'
b += '<ellipse cx="0" cy="30" rx="168" ry="240" fill="#ffc46a"/>'
# the one inside: head tucked over its knees, eye open, a hand flat on the shell
b += '<path d="M-60 40 C40 -10 170 60 160 170 C150 270 20 290 -70 250 C-130 220 -130 90 -60 40Z" fill="#7a3a16"/>'
b += '<circle cx="-30" cy="-40" r="104" fill="#7a3a16"/>'
b += '<circle cx="-62" cy="-52" r="42" fill="#fff6dc"/><circle cx="-70" cy="-50" r="22" fill="#14181c"/>'
b += hand(-150, 40, .8, -14, "#5a2a10", "#5a2a10")
b += "</g></g>"
save(sys.argv[1], b, ["THEY WON'T", "COME OUT"], "412 EGGS")
