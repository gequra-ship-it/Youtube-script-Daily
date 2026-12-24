import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the red hands and the boat from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
DYE = "#c94030"
for f in ("redarm", "boatk"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---|@|exec))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#f0c39a"/><g clip-path="url(#c)">'
b += rect(-420, -60, 840, 500, "#5f8fa0", E9) + boatk(0, 0, .72, "#fbfaf4") + redarm(-190, -60, 1.15, -8) + redarm(190, -60, 1.15, 8, True) + "</g></g>"
save(sys.argv[1], b, ["RED HANDS", "NO BODY"], "NINE YEARS")
