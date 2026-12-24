import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the short person and the orchid from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
FUR, FUR2, LEAF, INK, RD = "#4a3626", "#33251a", "#4f7a45", "#14181c", "#c93a2f"
for f in ("limb", "shor", "shor_small", "orcf", "orch"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---|@|exec))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#9fb9a6"/><g clip-path="url(#c)">'
b += rect(-300, -420, 110, 900, "#5f7a68", E9) + rect(230, -420, 120, 900, "#5f7a68", E9) + shor(0, 470, 1.75, "up") + orch(0, -160, 1.0, 0, 3, None, False) + "</g></g>"
save(sys.argv[1], b, ["IT MOVED", "MY MAP"], "EVERY NIGHT")
