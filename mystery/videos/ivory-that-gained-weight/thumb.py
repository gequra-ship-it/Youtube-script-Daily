import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the scale and the teeth from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
RD, IVO = "#c93a2f", "#f3ead2"
for f in ("tusk_", "scalek"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---|@|exec))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#4a6b4a"/><g clip-path="url(#c)">'
b += rect(-420, 60, 840, 400, "#8a6a45", E9) + scalek(-50, 190, .88, "62", tusk_(-250, -30, .95, 0) + tusk_(-230, -110, .85, -4)) + "</g></g>"
save(sys.argv[1], b, ["THE IVORY", "GAINED WEIGHT"], "1 KILO A NIGHT")
