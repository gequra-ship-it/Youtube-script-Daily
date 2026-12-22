import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

K = 'stroke="#14181c" stroke-width="10"'
b = f'<g transform="translate({CX} 540)"><circle r="400" fill="#7f898d"/><ellipse cy="40" rx="290" ry="215" fill="#7d1f1e" {K}/><ellipse cy="50" rx="276" ry="196" fill="#b5352e"/><ellipse cx="-70" cy="-60" rx="140" ry="40" fill="#e0685a" opacity=".55"/>'
for i in range(12):
    a = 2 * math.pi * (i + .5) / 12
    x, y = 345 * math.cos(a), 25 + 300 * math.sin(a)
    b += f'<g transform="translate({x:.0f} {y:.0f}) rotate({math.degrees(math.atan2(math.cos(a), -math.sin(a))):.0f})"><rect x="-11" y="20" width="22" height="64" fill="#2f363b" stroke="#14181c" stroke-width="6"/><circle r="34" fill="#4f5a60" {K}/></g>'
SK = "#e6bb9d"
f = lambda x, y, L, r: f'<g transform="translate({x} {y}) rotate({r})"><rect x="-23" y="{-L}" width="46" height="{L + 30}" rx="23" fill="{SK}" {K}/></g>'
b += f(-66, -60, 130, -12) + f(-20, -76, 156, -3) + f(28, -74, 146, 4) + f(74, -52, 112, 13)
b += f'<path d="M-92 130 V-50 Q0 -92 100 -48 V130z" fill="{SK}" {K}/><rect x="-84" y="-62" width="168" height="40" fill="{SK}"/>' + f(-92, 40, 110, -52)
b += '<path d="M-110 100 H112 V170 H-110z" fill="#5f7fa0" stroke="#14181c" stroke-width="10"/><path d="M-190 176 Q0 120 190 176 Q0 236 -190 176z" fill="#b5352e"/><path d="M-190 170 Q0 214 190 170" fill="none" stroke="#e0685a" stroke-width="9"/></g>'
save(sys.argv[1], b, ["48 WENT IN", "ONE BACK"], "OR DID HE?")
