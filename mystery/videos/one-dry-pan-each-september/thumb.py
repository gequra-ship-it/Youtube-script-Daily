import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the thing in the bay and the shoe from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
SEA = re.search(r'\bSEA\b.*?"(#[0-9a-f]{6})"', src).group(1)
for f in ("neck", "dhead", "serp", "shoe"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#1c2c4a"/><g clip-path="url(#c)">' + circ(-190, -210, 90, "#fbf3da")
b += rect(-420, 60, 840, 400, "#245a68") + serp(20, 130, .72, look="wide") + "</g>" + shoe(-60, 330, 1.15) + "</g>"
save(sys.argv[1], b, ["FED TO", "THE SEA"], "1 SHOE BACK")
