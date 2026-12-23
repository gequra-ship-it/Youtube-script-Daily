import math
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the ship and the hand from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
for f in ("limb", "ship", "bighand"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#2f7a96"/><g clip-path="url(#c)">'
b += '<rect x="-420" y="-420" width="840" height="300" fill="#e6b27a"/><path d="M-420 -120 H420" stroke="#14181c" stroke-width="9"/>'
b += bighand(-10, 560, .78, .35) + ship(0, -110, .62, .8) + "</g></g>"
save(sys.argv[1], b, ["SOMETHING", "UNDER US"], "19 DAYS")
