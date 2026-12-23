import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the long bird from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
PLUME, PLUME2, CREAM = "#8a5a34", "#5f3b22", "#f4e6c4"
for f in ("lorett", "pinesk", "marker"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#2b456b"/><g clip-path="url(#c)">'
b += circ(-190, -230, 70, "#f4f0dc") + g(pinesk(560, 3, 26, "#14302a"), 'transform="translate(-960 -400)"') + path("M-420 130 H420 V420 H-420z", "#3f464e", E9) + line("M-420 160 H420", "#fffaf0", 11)
b += marker(-290, 180, .8) + lorett(-70, 270, .92, 1) + "</g></g>"
save(sys.argv[1], b, ["IT RACED", "MY TRUCK"], "NOT A RACE")
