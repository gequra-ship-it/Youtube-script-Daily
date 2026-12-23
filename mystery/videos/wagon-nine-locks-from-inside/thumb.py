import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow his face from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
MANE, HIDE, HAIR = "#8a3324", "#b5492f", "#3a2418"
exec(re.search(r"^def face\(.*?(?=^(?:def |# ---))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#1b2542"/><g clip-path="url(#c)">'
b += face(0, -50, 1.75, "teeth")
b += "".join(f'<path d="M{x} -420 V420" stroke="#14181c" stroke-width="40"/><path d="M{x} -420 V420" stroke="#8b98a0" stroke-width="24"/>' for x in (-300, -150, 150, 300)) + "</g></g>"
save(sys.argv[1], b, ["THE LOCK IS", "ON THE INSIDE"], "WHO'S CAGED?")
