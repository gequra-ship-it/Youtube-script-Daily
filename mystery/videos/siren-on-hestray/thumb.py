import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the rider from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
FLESH, FLESH2, STRAP = "#b53f36", "#7d2924", "#2b2220"
for f in ("rider",):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#8fa0a6"/><g clip-path="url(#c)">'
b += path("M-420 190 Q-100 120 420 180 V420 H-420z", "#4a5f4a", E9) + rider(-20, 300, .86) + ell(-200, 200, 380, 70, "#dfe6e6", 'opacity=".35" filter="url(#b16)"') + "</g></g>"
save(sys.argv[1], b, ["THE SIREN", "CALLED IT"], "THREE LONG")
