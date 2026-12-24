import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the fish from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
HID, LAMP, INK, RD = "#a58a5f", "#ffd45a", "#14181c", "#c93a2f"
for f in ("limb", "ffront"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---|@|exec))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#d9744a"/><g clip-path="url(#c)">'
b += rect(-420, 200, 840, 320, "#c9a08a", E9) + ffront(0, 560, .95) + "</g></g>"
save(sys.argv[1], b, ["IT EATS", "THE GREEDY"], "I LIED")
