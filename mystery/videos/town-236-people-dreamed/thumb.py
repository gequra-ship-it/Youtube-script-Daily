import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

K = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round"'
b = f'<g transform="translate({CX} 540)"><circle r="410" fill="#33467a"/>'
b += "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#fff"/>' for x, y in ((-280, -190), (-190, -290), (-90, -340), (250, -250), (320, -120), (-330, -60), (180, -330)))
b += '<path d="M110 -290 L-330 300 H-60z" fill="#fff1b0" opacity=".4"/>'
b += f'<path d="M-330 60 Q-220 -110 -30 -160 Q140 -170 240 -90 Q320 -20 340 60z" fill="#3f4a44" {K}/>'
b += f'<g transform="translate(70 -140) rotate(11)"><path d="M-36 0 L-26 -130 H26 L36 0z" fill="#a59f90" {K}/><rect x="-42" y="-196" width="84" height="68" fill="#ffe48f" {K}/><path d="M-56 -194 L0 -252 L56 -194z" fill="#7a4a30" {K}/></g>'
for x, y in ((-210, 0), (-90, -70), (30, -80), (150, -50), (250, 10), (-60, 30), (90, 30)):
    b += f'<rect x="{x - 44}" y="{y - 20}" width="88" height="80" fill="#806a62" {K}/><path d="M{x - 56} {y - 18} L{x} {y - 66} L{x + 56} {y - 18}z" fill="#59402f" {K}/><rect x="{x - 28}" y="{y + 2}" width="20" height="28" fill="#ffd76a"/><rect x="{x + 8}" y="{y + 2}" width="20" height="28" fill="#ffd76a"/>'
b += f'<rect x="-420" y="60" width="840" height="120" fill="#8b8578" {K}/><path d="M-74 180 V100 Q-74 26 0 22 Q74 26 74 100 V180z" fill="#fffdf6" {K}/><path d="M0 24 V180" stroke="#14181c" stroke-width="8"/>'
b += f'<rect x="-420" y="180" width="840" height="260" fill="#5f584e"/><path d="M-70 180 H70 L230 440 H-230z" fill="#a59f94" {K}/>'
b += '</g>'
save(sys.argv[1], b, ["236 DREAMED", "THIS TOWN"], "DON'T DRAW IT")
