import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the sleeper and the hand marks from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
GIA, GIA2 = "#4f6b5a", "#3a5245"
for f in ("print_", "hillm"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---|@|exec))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#2f7f9a"/><g clip-path="url(#c)">'
b += hillm(80, 90, .62) + rect(-420, 200, 840, 300, "#c9b58a", E9) + "".join(print_(-290 + i * 150, -230 + (i % 2) * 30, .8, i % 2 == 0) for i in range(5)) + "</g></g>"
save(sys.argv[1], b, ["61 DRILLERS", "ONE DREAM"], "SCP AQUARIUM")
