import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow her head and the houses from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
SCALE, DARKS = "#e3b53a", "#2a2f26"
for f in ("mother", "hs", "goal"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#1d2f4a"/><g clip-path="url(#c)">'
b += "".join(circ(x, y, 4, "#fff") for x, y in ((-300, -160), (-90, -350), (-200, -290), (330, -120), (240, -300))) + rect(-420, 200, 840, 260, "#2f4a5f")
b += "".join(hs(x, y, .62, True) for x, y in ((70, -112), (240, -150))) + mother(-60, 90, 1.12) + "</g></g>"
save(sys.argv[1], b, ["THE ISLAND", "GOT UP"], "41 HOUSES")
