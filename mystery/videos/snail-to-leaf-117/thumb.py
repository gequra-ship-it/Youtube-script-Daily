import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the beast, the snail and the knight from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
SICK, GRAY, INK = "#6f8f3f", "#8b8d8c", "#14181c"
for f in ("limb", "beast", "snailk", "knightk"):
    exec(re.search(rf"^def {f}\(.*?(?=^(?:def |# ---|@|exec))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><clipPath id="c"><circle r="410"/></clipPath><circle r="410" fill="#ecdcb4"/><g clip-path="url(#c)">'
b += "".join(line(f"M-400 {-330 + i * 44} H400", "#b59a6b", 13, 'stroke-dasharray="44 14 26 11 60 16"') for i in range(2)) + beast(230, 150, .72, belly=.8) + snailk(-40, 250, .001) + "</g></g>"
save(sys.argv[1], b, ["WHY MONKS", "DREW SNAILS"], "TO KEEP IT IN")
