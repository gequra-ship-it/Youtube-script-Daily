import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the parrot from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
PG, PG2 = "#9aa3aa", "#7a848c"
for f in ("item", "squawk"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#26324a"/><g clip-path="url(#c)">'
b += squawk(-130, -210, 1.35, 4) + item(90, 190, 1.75, True, True) + "</g></g>"
save(sys.argv[1], b, ["TOMORROW'S", "SCREAM"], "9 PM TONIGHT")
