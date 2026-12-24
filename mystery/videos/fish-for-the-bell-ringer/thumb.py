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
RD = "#c93a2f"
DK, DK2, WARM = "#34434a", "#222d33", "#a5402f"
for f in ("lari",):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---|@))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#8fa0a5"/><g clip-path="url(#c)">'
b += path("M-420 60 L60 -330 L420 -20 V120 H-420z", "#4a5a5f", E9) + rect(-420, 60, 840, 400, "#a82620") + lari(60, 330, 1.25) + "</g></g>"
save(sys.argv[1], b, ["MY DYE", "WOKE IT"], "IT RANG BACK")
