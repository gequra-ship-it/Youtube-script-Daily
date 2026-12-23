import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403
from thumb_lib import *  # noqa: E402,F403

# borrow the voice from art.py without building the stills
src = open(os.path.join(HERE, "art.py"), encoding="utf-8").read()
K = 'stroke="#14181c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
exec(re.search(r"^def callr\(.*?(?=^(?:def |# ---))", src, re.S | re.M).group(0))
b = f'<g transform="translate({CX} 540)"><circle r="410" fill="#4a6a8f"/><path d="M-420 40 Q0 -160 420 40 V420 H-420z" fill="#dfe8ec"/>'
b += "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#fff"/>' for x, y in ((-280, -200), (250, -260), (-340, -60), (320, -90), (-170, -330), (180, -140), (-220, 90), (260, 110)))
b += at(0, 420, 1.15, callr(0, 0, 1)) + "</g>"
save(sys.argv[1], b, ["IT CALLED", "MY NAME"], "DON'T ANSWER")
