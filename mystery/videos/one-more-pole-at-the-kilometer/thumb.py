import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the poles from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
PINK, PINK2, PINK3 = "#f0b3a0", "#d98f7f", "#ffd9c9"
for f in ("hairs", "bumps", "skinpole", "tpole"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#1d2a4d"/><g clip-path="url(#c)">'
b += rect(-420, 170, 840, 260, "#dfe8ee") + "".join(circ(x, y, 4, "#fff") for x, y in ((-300, -160), (-90, -330), (-200, -290), (300, -120), (210, -300), (-340, -20)))
b += tpole(-270, 250, 420, 1.0) + tpole(280, 250, 420, 1.0)
b += skinpole(0, 330, 640, 1.0, w=78, seed=8, cross=True) + "</g></g>"
save(sys.argv[1], b, ["ONE MORE", "POLE"], "WITH SKIN")
