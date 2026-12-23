import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the leg and the balloon from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
LG, LG2, RD = "#8f9a9f", "#6f7b82", "#d8392f"
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
for f in re.findall(r"^def (limb|leg1|slow|gullk|balloon)\(", src, re.M):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#b9c6cf"/><g clip-path="url(#c)">'
b += '<rect x="-420" y="150" width="840" height="300" fill="#2f6f86"/><path d="M-420 150 H420" stroke="#14181c" stroke-width="9"/>'
b += slow(60, 250, 1.0, h=760) + balloon(-240, -60, .8, "#d8392f", 200)
b += '<path d="M-430 -430 H430 V-250 Q340 -190 250 -240 Q150 -170 40 -235 Q-60 -170 -170 -240 Q-300 -180 -430 -250z" fill="#f4f6f4" stroke="#14181c" stroke-width="9"/></g></g>'
save(sys.argv[1], b, ["DON'T WRITE", "IT DOWN"], "214 TO 1")
