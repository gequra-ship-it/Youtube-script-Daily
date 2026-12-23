import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

K = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round"'
S = 'stroke="#5f3a18" stroke-width="9" stroke-linejoin="round"'
b = f'<g transform="translate({CX} 540)"><circle r="410" fill="#8fa6b0"/>'
b += '<path d="M-300 330 Q-320 40 -130 -20 Q-150 -350 0 -350 Q150 -350 130 -20 Q320 40 300 330z" fill="#d9954a" ' + S + '/>'
b += '<path d="M-92 -110 Q-100 -270 0 -274 Q100 -270 92 -110 Q80 -10 0 10 Q-80 -10 -92 -110z" fill="#f0b86a" ' + S + '/>'
b += '<path d="M-60 -140 q24 14 46 0 M14 -140 q24 14 46 0 M0 -120 l-12 46 h18 M-34 -40 q34 14 68 0" fill="none" stroke="#5f3a18" stroke-width="10" stroke-linecap="round"/>'
b += '<path d="M-22 40 Q-60 180 -30 330 H30 Q60 180 22 40z" fill="#1d1510" ' + S + '/>'
b += '<path d="M-250 250 Q-250 90 -170 40 M250 250 Q250 90 170 40 M-84 -272 Q-50 -322 0 -326" fill="none" stroke="#ffe3ad" stroke-width="12" stroke-linecap="round"/>'
b += f'<rect x="-420" y="300" width="840" height="140" fill="#e6dcc3" {K}/>'
for x, r in ((-260, -20), (-190, 14), (-120, 40), (130, -30), (200, 18), (270, 50)):
    b += f'<path transform="translate({x} 340) rotate({r})" d="M-26 -30 Q-30 -54 0 -46 Q30 -54 26 -30 Q26 -4 16 28 Q8 36 4 4 Q0 -4 -4 4 Q-8 36 -16 28 Q-26 -4 -26 -30z" fill="#fff" {K}/>'
b += '</g>'
save(sys.argv[1], b, ["NOBODY", "IN HER SKIN"], "DON'T EAT IT")
