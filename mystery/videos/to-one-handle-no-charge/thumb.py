import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the creature and the canoe from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
RED1, RED2, SKN = "#9c3b33", "#6b2420", "#b96352"
WD, WD2, KEEL = "#a5713f", "#7d5230", "#2b2320"
for f in ("kfoot", "khead", "konga", "upturn"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#7f9a94"/><g clip-path="url(#c)">'
b += rect(-420, 150, 840, 300, "#2f4a4a") + upturn(20, 240, .95, True) + konga(60, 160, 1.12, "sit", look=4, open_=True) + "</g></g>"
save(sys.argv[1], b, ["IT TIPS", "CANOES OVER"], "NOT MINE")
