import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow her from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
HR, HR2, KIM = "#1b2028", "#3f5366", "#8a949e"
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
for f in ("hairk", "lady"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#5f7f95"/><g clip-path="url(#c)">'
b += '<path d="M-420 150 Q0 90 420 150 V420 H-420z" fill="#33566b" stroke="#14181c" stroke-width="9"/>'
b += hairk("M-440 -120 Q-300 -220 -200 -60 Q-140 60 -300 140 Q-420 200 -300 330", 74)
b += lady(60, 300, 1.32, sleeve=True) + "</g></g>"
save(sys.argv[1], b, ["HER HAIR RAN", "A MILE"], "211 HAIRCUTS")
