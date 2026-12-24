import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the animal from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
HID, HID2, INK = "#8a9290", "#6b7472", "#14181c"
for f in ("flow", "moke"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---|@|exec))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#26599a"/><g clip-path="url(#c)">'
b += circ(-230, -240, 70, "#f4ecd0") + moke(-10, 230, 1.0) + path("M-420 190 Q0 150 420 190 V420 H-420z", "#a5764a", E9) + "</g></g>"
save(sys.argv[1], b, ["THE RIVER", "WALKED OUT"], "130 MILES")
