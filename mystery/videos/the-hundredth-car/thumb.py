import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow Brede and the car from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
ROCK, WEED = "#6b7c80", "#4f6a4a"
for name in ("brede", "car"):
    exec(re.search(rf"^def {name}\(.*?(?=^(?:def |# ---))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><circle r="410" fill="#1b2650"/><circle cx="250" cy="-260" r="56" fill="#f7f0d0"/>'
b += at(0, 210, .74, brede(0, 0, 1)) + '<rect x="-420" y="210" width="840" height="220" fill="#17394a"/><path d="M-420 -206 H420 V-150 H-420z" fill="#a5b0b5" stroke="#14181c" stroke-width="11"/>'
b += at(-30, -206, .62, car(0, 0, 1, "#d2503c", False)) + "</g>"
save(sys.argv[1], b, ["EVERY", "100TH CAR"], "PAYS TWICE")
