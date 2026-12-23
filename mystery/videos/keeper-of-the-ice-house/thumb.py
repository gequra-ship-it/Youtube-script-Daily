import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the head and the thermometer from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
FUR, FUR2, INK = "#8d959b", "#5f686f", "#14181c"
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
for f in ("bristle", "eyek", "headk", "therm"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#8fc4d6"/><g clip-path="url(#c)">'
b += '<path d="M-420 -420 H420 V-300 Q200 -240 0 -290 T-420 -290z" fill="#4f7386" stroke="#14181c" stroke-width="9"/>'
b += headk(200, 40, 1.45) + therm(-300, -60, .85, "32") + "</g></g>"
save(sys.argv[1], b, ["IT WANTED", "TO BE COLD"], "31 STEPS DOWN")
