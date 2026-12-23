import math
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the devil and the folded shirt from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
FEATH, FEATH2 = "#5f6675", "#454b5a"
for f in ("wingd", "devil", "shirt"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#33486b"/><g clip-path="url(#c)">' + circ(0, -160, 270, "#dfe6ea", 'opacity=".8"')
b += devil(0, 150, 1.12, 1.0, "wide", claws=False) + shirt(0, 330, 1.35, "#c9382e") + "</g></g>"
save(sys.argv[1], b, ["41 MEN,", "FOLDED"], "1 CAME BACK")
