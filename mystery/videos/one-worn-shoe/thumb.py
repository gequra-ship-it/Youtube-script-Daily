import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow him from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
COAT, HOR, HOR2, GS = "#7a5638", "#8a5a34", "#5f3d24", "#d9a583"
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
for f in ("limb", "himc"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#f0c39a"/><g clip-path="url(#c)">'
b += '<path d="M-420 60 L-240 -90 L-60 30 L150 -120 L420 60 V420 H-420z" fill="#a5808a" stroke="#14181c" stroke-width="9"/><path d="M-420 150 Q0 90 420 150 V420 H-420z" fill="#eef4f7" stroke="#14181c" stroke-width="9"/>'
b += himc(40, 270, .78) + "</g></g>"
save(sys.argv[1], b, ["HALF MAN", "HALF HORSE"], "69 WINTERS")
