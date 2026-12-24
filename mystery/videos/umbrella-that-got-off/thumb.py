import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the umbrella and the tag from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
UMB, TON, INK = "#2f4f7a", "#c77a7f", "#14181c"
for f in ("tagk", "tong", "umbr"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---|@|exec))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#5f6b52"/><g clip-path="url(#c)">'
b += umbr(-30, -60, 1.0, -14, True) + ell(-20, -150, 74, 54, "#f4efe0", E9) + circ(-14, -146, 24, INK) + tong("M-10 -70 Q-60 60 60 90 Q160 110 150 10", 44) + tagk(-150, 170, ["VALUE| none"], .62, -8, 520, 84) + "</g></g>"
save(sys.argv[1], b, ["IT SAYS WHAT", "YOU THINK"], "VALUE: NONE")
