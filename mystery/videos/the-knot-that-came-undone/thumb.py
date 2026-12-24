import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the two cats from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
RD, FUR, FUR2 = "#c93a2f", "#dfb56a", "#8a5a2a"
for f in ("cath", "neckl"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---|@|exec))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#7a4a2a"/><g clip-path="url(#c)">'
f = lambda sg: (lambda t: (sg * 80 * math.sin(t * math.pi * 3) + (sg * 300 * ((t - .66) / .34) ** 1.3 if t > .66 else 0), 440 - 620 * t))
b += neckl(f(1), 44, 78, "#d0a559") + neckl(f(-1), 44, 78)
b += neckl(lambda t: f(1)(.12 + t * .1), 8, 78, "#d0a559", False) + neckl(lambda t: f(1)(.56 + t * .1), 8, 78, "#d0a559", False)
b += cath(200, -190, 1.25, c="#d0a559") + cath(-200, -190, 1.25, True) + "</g></g>"
save(sys.argv[1], b, ["41 COWS", "NOT EATEN"], "ONE BITE EACH")
