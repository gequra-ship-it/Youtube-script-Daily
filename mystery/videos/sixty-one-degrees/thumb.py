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
exec("\n".join(re.findall(r"^(?:COAL|COAL2|FIR)\b.*=.*$", src, re.M)))
for f in ("dhead",):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---|@))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#f0913a"/><g clip-path="url(#c)">'
b += circ(0, 0, 330, "#f7b45a") + circ(0, 0, 220, "#fbd58a") + path("M120 -120 Q340 -170 480 -60 V300 Q300 180 120 160z", COAL, E9) + at(20, 30, 1.35, dhead()) + "</g></g>"
save(sys.argv[1], b, ["THE FIRE", "WAS BREATHING"], "FOR 100 YEARS")
