import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the lizard from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
REX, INK = "#8b8f68", "#14181c"
for f in ("limb", "foot3", "tuft", "rhin", "rex"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---|@|exec))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#a9d3e0"/><g clip-path="url(#c)">'
b += rect(-420, 120, 840, 320, "#d9b85a", E9) + rex(190, 560, 1.0) + "</g></g>"
save(sys.argv[1], b, ["I FAKED", "THIS PHOTO"], "IT CAME ALIVE")
