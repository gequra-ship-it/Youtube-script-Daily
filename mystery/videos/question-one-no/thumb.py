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
for f in ("nin",):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---|@))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#e0a57a"/><g clip-path="url(#c)">'
b += "".join(ell(-380 + i * 110, 10 - (i % 3) * 20, 90, 80, "#4f6b4a", E9) for i in range(8)) + rect(-420, 60, 840, 400, "#5f8a90", E9) + nin(100, 400, 1.35, "up") + "</g></g>"
save(sys.argv[1], b, ["ONLY THE", "DYING SEE IT"], "I NEVER DID")
