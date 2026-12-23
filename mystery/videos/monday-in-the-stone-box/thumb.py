import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the man and his box from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
BLACK, MON = "#23262e", "#9a6242"
exec(re.search(r"^def monday\(.*?(?=^(?:def |# ---))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#59707a"/><g clip-path="url(#c)">' + "".join(line(f"M-420 {q} H420", "#48606a", 9) for q in range(-380, 200, 120)) + circ(0, -170, 330, "#8fa8ad", 'opacity=".45"')
b += monday(0, 260, 1.32, dust=True) + rect(-430, 120, 860, 320, BLACK, E9) + "".join(line(f"M{-380 + i * 58} {176 + (i % 3) * 8} l{(i % 4) * 6 - 8} 90", "#6b7484", 11) for i in range(14))
b += "".join(rect(q + i * 40, 92, 36, 66, MON, 'rx="16" stroke="#14181c" stroke-width="7"') for q in (-300, 150) for i in range(4)) + "</g></g>"
save(sys.argv[1], b, ["KILLED", "40 TIMES"], "STILL HERE")
