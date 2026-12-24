import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the ship from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
RD, RUST, RUST2, GUM, GUM2, TOO = "#c93a2f", "#7a4a3a", "#5a3a33", "#a5302f", "#6b1f22", "#e6e9e4"
for f in ("shirtk", "ing"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---|@|exec))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#1c3048"/><g clip-path="url(#c)">'
b += ing(190, 40, .78, open_=1) + rect(-420, 170, 840, 300, "#33505e", E9) + "</g></g>"
save(sys.argv[1], b, ["THIS SHIP", "HAS TEETH"], "20 SHIPS GONE")
