import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the thing from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
for f in ("drumk", "thing", "figure"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#e0905a"/><g clip-path="url(#c)">'
b += circ(210, 60, 90, "#ffe0a0") + path("M-420 150 Q-200 60 0 140 T420 120 V420 H-420z", "#a5552c", E9)
b += thing(-10, 235, .76, 3) + figure(-255, 270, .55, "#4a6b8a", "#33506b", "#d9a07a", "#59402a", hat="#a5835a", back=True) + "</g></g>"
save(sys.argv[1], b, ["IT EATS", "PLACES"], "22 MINUTES")
