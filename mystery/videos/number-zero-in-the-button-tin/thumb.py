import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the animal and the tune from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
BISC, BRASS = "#d9a866", "#d9b04a"
for f in ("notesk", "hare"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---|@|exec))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#5f8a8f"/><g clip-path="url(#c)">'
b += rect(-420, 200, 840, 300, "#d9b560", E9) + hare(30, 130, 1.25, True, quills=True) + notesk(60, -270, .62, 4, on=False) + "</g></g>"
save(sys.argv[1], b, ["IT HUMMED", "GRAN'S SONG"], "NUMBER 388")
