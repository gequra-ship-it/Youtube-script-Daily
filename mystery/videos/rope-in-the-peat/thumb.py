import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the ham from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
RD, GRY, SLM = "#c93a2f", "#8a8f8a", "#8ab54a"
for f in ("hamk", "slop"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---|@|exec))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#33424a"/><g clip-path="url(#c)">'
b += '<clipPath id="l"><rect x="-420" y="-420" width="420" height="840"/></clipPath><clipPath id="r"><rect x="0" y="-420" width="420" height="840"/></clipPath>'
b += rect(0, -420, 420, 840, "#2a3a2a") + '<g clip-path="url(#l)">' + hamk(-10, -40, 1.45) + '</g><g clip-path="url(#r)">' + slop(-10, 0, 2.1) + "</g>" + line("M0 -420 V420", "#f0e2c4", 12) + "</g></g>"
save(sys.argv[1], b, ["IT WANTS", "TO BE EATEN"], "11 BARRELS")
