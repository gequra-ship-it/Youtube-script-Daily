import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the Lodger from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
ROT = "#5a3f28"
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
for f in ("shoek", "lodger", "rotk"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#9fb0a8"/><g clip-path="url(#c)">'
b += '<path d="M-420 190 H420 V420 H-420z" fill="#6b5f4a" stroke="#14181c" stroke-width="9"/>'
b += rotk(0, -60, 560, 620) + lodger(0, 130, .82, 330) + "</g></g>"
save(sys.argv[1], b, ["THE WORLD", "DIDN'T END"], "ONLY A DRILL")
