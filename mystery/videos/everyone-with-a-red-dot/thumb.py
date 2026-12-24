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
CIN, HAIR1, HAIR2, HAIR3 = "#c4302a", "#4a3a44", "#2d2430", "#6f5a66"
for f in ("beast",):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#a58a80"/><g clip-path="url(#c)">'
b += rect(-420, 180, 840, 300, "#59483f") + beast(150, 330, 1.35, cry=True) + "</g></g>"
save(sys.argv[1], b, ["EVERY DOT", "WAS DEAD"], "ON PAPER")
