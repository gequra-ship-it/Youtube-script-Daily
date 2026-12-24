import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the hand from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
HID, HID2 = "#8f9590", "#5f6864"
for f in ("ghand", "armk"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---|@))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#33383f"/><g clip-path="url(#c)">'
b += glow(0, -60, 380, 300, .7) + ghand(0, -330, 1.35, -6) + "</g></g>"
save(sys.argv[1], b, ["MY BURN", "CAME LATE"], "24 YEARS LATE")
