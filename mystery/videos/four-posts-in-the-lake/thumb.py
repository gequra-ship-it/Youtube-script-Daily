import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

G, G2, G3 = "#6fa892", "#477a6a", "#9ccbb5"
K = 'stroke="#14181c" stroke-width="10"'


def fin(x, L, a, y=60):
    return f'<g transform="translate({x} {y}) rotate({a})"><rect x="-42" y="{-L}" width="84" height="{L + 30}" rx="40" fill="{G}" {K}/><rect x="10" y="{-L + 14}" width="22" height="{L}" fill="{G2}" opacity=".7"/><path d="M-40 {-L * .4} H40 M-38 {-L * .7} H38" stroke="#14181c" stroke-width="8"/></g>'


b = f'<g transform="translate({CX} 540)"><circle r="400" fill="#23405a"/><circle cy="-120" r="230" fill="#e9c98a" opacity=".55"/>'
b += f'<path d="M-160 330 Q-215 120 -190 20 Q0 -40 190 30 Q205 160 160 330z" fill="{G}" {K}/><path d="M60 330 Q110 150 70 0 Q150 0 190 30 Q205 160 160 330z" fill="{G2}" opacity=".6"/>'
b += fin(-145, 250, -10) + fin(-48, 310, -3, 40) + fin(50, 300, 3, 40) + fin(146, 225, 11)
b += f'<g transform="translate(-172 210) rotate(-58)"><rect x="-44" y="-230" width="88" height="250" rx="42" fill="{G}" {K}/><path d="M-42 -110 H42" stroke="#14181c" stroke-width="8"/></g>'
b += '<path d="M-372 150 A400 400 0 0 0 372 150 Q200 120 0 150 T-372 150z" fill="#2f6b8a" opacity=".82"/><path d="M-372 150 Q-190 180 0 150 T372 150" fill="none" stroke="#a9d6e6" stroke-width="9"/>'
b += '<path d="M-330 178 Q-300 226 -240 226 Q-180 226 -150 168 Q-240 200 -330 178z" fill="#c9583a" stroke="#14181c" stroke-width="8"/></g>'
save(sys.argv[1], b, ["FOUR POSTS", "ONE HAND"], "IT MEANS STOP")
