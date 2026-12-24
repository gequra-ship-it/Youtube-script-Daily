import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the frogman from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
RD, FRG, FRG2, BEL, GLD, BRASS = "#c93a2f", "#6f8f6a", "#557352", "#c9d2ae", "#f0c23a", "#d9b04a"
for f in ("frg",):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---|@|exec))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#1c3048"/><g clip-path="url(#c)">'
b += rect(-420, 60, 840, 400, "#33505e", E9) + frg(40, 330, 1.35, up=True, spark=True) + "</g></g>"
save(sys.argv[1], b, ["THE FROGMAN", "HAD A JOB"], "$9 A MONTH")
