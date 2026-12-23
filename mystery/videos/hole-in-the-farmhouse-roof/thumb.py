import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the visitor from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
TINC, CEDAR = "#c3ccd0", "#b5744a"
exec(re.search(r"^def tin\(.*?(?=^(?:def |# ---))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><circle r="410" fill="#1b2650"/>'
b += "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#f7f0d0"/>' for x, y in ((-250, -260), (270, -230), (-320, -90), (330, -60), (0, -370)))
b += at(0, 300, 1.35, tin(0, 0, 1)) + '<path d="M-420 190 H420 V430 H-420z" fill="#b5744a" stroke="#14181c" stroke-width="11"/><path d="M-420 270 H420 M-420 350 H420 M-280 190 V270 M-90 190 V270 M110 190 V270 M290 190 V270 M-190 270 V350 M20 270 V350 M210 270 V350" stroke="#59321f" stroke-width="8"/></g>'
save(sys.argv[1], b, ["THEY SHOT", "FOR HOURS"], "HANDS UP")
