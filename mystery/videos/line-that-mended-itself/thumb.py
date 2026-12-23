import math
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow him and the splice from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
WIRE, FUR, FUR2, SKIN = "#c3ccd2", "#8f3d22", "#6b2a18", "#6b4a3a"
for f in ("shag", "limb", "yface", "yow", "splice"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#e09a5a"/><g clip-path="url(#c)"><rect x="-420" y="120" width="840" height="320" fill="#8f4a2e"/><circle cx="250" cy="60" r="90" fill="#ffd98a"/>'
b += yow(0, 700, 1.12, "splice") + splice(0, 160, .62, -5) + "</g></g>"
save(sys.argv[1], b, ["IT FIXED", "MY LINE"], "NOT HUMAN")
