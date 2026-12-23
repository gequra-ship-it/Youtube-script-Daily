import os
import random  # noqa: F401  (used by the borrowed drawings)
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the goat and the visitor from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
CH = "#8d9a90"
for name in ("goat", "chupa"):
    exec(re.search(rf"^def {name}\(.*?(?=^def )", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><circle r="410" fill="#1b2650"/><circle cx="210" cy="-250" r="62" fill="#f7f0d0"/><path d="M-420 60 L-300 -40 H-180 L-110 50 L20 -20 H150 L230 60 H420 V420 H-420z" fill="#4a3f63"/><rect x="-420" y="130" width="840" height="300" fill="#8a6a48"/>'
b += at(-150, 300, 1.12, goat(0, 0, 1, "#f4eee0", holes=True, shut=True)) + at(170, 330, 1.35, chupa(0, 0, 1, "stand", flip=True)) + "</g>"
save(sys.argv[1], b, ["NO BLOOD", "SAME WEIGHT"], "212 GOATS")
