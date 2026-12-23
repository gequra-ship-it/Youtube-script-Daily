import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the guests from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
for f in ("collar", "g7"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#8a6f4f"/><g clip-path="url(#c)">'
b += g7(4, -10, 130, .88) + g7(6, -250, 330, 1.12) + g7(2, 260, 330, 1.12, side=-1) + g7(7, 0, 420, 1.0) + "</g></g>"
save(sys.argv[1], b, ["SEVEN DEVILS", "CHECKED IN"], "ONE NIGHT")
