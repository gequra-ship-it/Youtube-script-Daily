import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the animal from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
FUR, FUR2, SKN, OCH = "#5a4a42", "#3b302c", "#8a6a5a", "#a5402c"
for f in ("face_", "ahool"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---|@))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#5fa58f"/><g clip-path="url(#c)">'
b += "".join(circ(0, -110, 230 + i * 70, "none", f'stroke="#e6f5ee" stroke-width="12" opacity="{.8 - i * .18:.2f}"') for i in range(4)) + ahool(0, 120, 1.3) + "</g></g>"
save(sys.argv[1], b, ["THE ECHO", "CAME FIRST"], "3 DAYS EARLY")
