import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the boot from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
RD, LEA, LEA2, INK = "#c93a2f", "#9a5f33", "#6b3f20", "#14181c"
for f in ("boot",):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---|@|exec))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#4a7a8a"/><g clip-path="url(#c)">'
b += path("M-420 190 Q0 120 420 190 V420 H-420z", "#d9c49a", E9) + boot(-60, 200, 1.5, True) + boot(270, 240, .34) + "</g></g>"
save(sys.argv[1], b, ["ONE BOOT", "A YEAR"], "ONLY THE LEFT")
