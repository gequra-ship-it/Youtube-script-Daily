import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the good face and the thumb from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
ROCK = "#a9a498"
for f in ("ghead", "thumbm"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#2f2a55"/><g clip-path="url(#c)">'
b += ghead(1.75, "#8f93b0", "awake", 0, -10) + thumbm(0, 150, .95, "#c9382e", "#fbf6e6", 6) + "</g></g>"
save(sys.argv[1], b, ["IT TOOK", "MY VERBS"], "140 MEN")
