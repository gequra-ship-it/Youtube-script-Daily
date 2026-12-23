import math
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow him from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
RD, FUR, FUR2, GR, NS = "#c93a2f", "#a5502c", "#7a3820", "#9a8578", "#c98f66"
for f in ("shag", "limb", "yhead", "yeti", "rider", "riderarms", "carry"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#26407a"/><g clip-path="url(#c)">'
b += '<circle cx="-250" cy="-210" r="58" fill="#f4efd0"/><path d="M-420 250 Q0 190 420 250 V420 H-420z" fill="#6b86bd" stroke="#14181c" stroke-width="10"/>'
b += carry(-40, 530, 1.13) + "</g></g>"
save(sys.argv[1], b, ["IT BRINGS", "THEM BACK"], "34 PEOPLE")
