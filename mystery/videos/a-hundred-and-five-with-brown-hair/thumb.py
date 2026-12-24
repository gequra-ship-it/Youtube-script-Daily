import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the mask from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
RUB = "#6b757c"
for f in ("gasm",):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |GM|# ---|@))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#b59a72"/><g clip-path="url(#c)">'
b += rect(0, -420, 420, 840, "#6fb5e6") + who(0, 780, 2.3, "#e8c0a0", "#6b4426", "bob", "#5f7a8a", GOLD, 1) + gasm(0, 780 - 318 * 2.3, 2.3, strap=False)
b += "".join(clip(f'<circle cx="{q}" cy="-20" r="62"/>', rect(q - 70, -90, 140, 90, "#6fb5e6") + rect(q - 70, 0, 140, 90, "#7ab565") + ell(q - 14, -44, 26, 12, "#ffffff")) for q in (-85, 85)) + "</g></g>"
save(sys.argv[1], b, ["IT WAS 2070", "IN THERE"], "2001 OUTSIDE")
