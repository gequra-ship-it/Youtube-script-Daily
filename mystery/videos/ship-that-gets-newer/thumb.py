import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

K = 'stroke="#14181c" stroke-width="10" stroke-linejoin="round"'
b = f'<g transform="translate({CX} 540)"><circle r="410" fill="#33467a"/>'
b += f'<path d="M0 -420 V-190" stroke="#7a5236" stroke-width="22"/><path d="M-120 -390 H120 Q150 -320 124 -250 H-124 Q-90 -320 -120 -390z" fill="#f1e6c6" {K}/>'
b += f'<path d="M-330 -210 Q-300 170 -170 270 H170 Q300 170 330 -210 Q170 -150 0 -250 Q-170 -150 -330 -210z" fill="#4a8f68" {K}/><path d="M-330 -206 Q-170 -146 0 -246 Q170 -146 330 -206" fill="none" stroke="#e6bf55" stroke-width="18"/>'
for x, y, r in ((-256, -100, 10), (250, -90, -12)):
    b += f'<rect transform="translate({x} {y}) rotate({r})" x="-46" y="-32" width="92" height="64" fill="#aab6bf" {K}/>'
b += f'<ellipse cx="0" cy="50" rx="226" ry="164" fill="#b5483f" {K}/><ellipse cx="0" cy="50" rx="200" ry="140" fill="#2a0d12"/><ellipse cx="0" cy="130" rx="120" ry="54" fill="#a5323a"/>'
for i in range(9):
    a = -math.pi * (.08 + .84 * i / 8)
    for q in (1, -1):
        x, y = 200 * math.cos(a), 140 * math.sin(a) * q
        b += f'<path d="M{x - 24:.0f} {50 + y - 5 * q:.0f} L{x * .84:.0f} {50 + y + 70 * q:.0f} L{x + 24:.0f} {50 + y - 5 * q:.0f}z" fill="#fff8e2" stroke="#14181c" stroke-width="6" stroke-linejoin="round"/>'
b += '<path d="M-430 250 q45 -34 90 0 t90 0 t90 0 t90 0 t90 0 t90 0 t90 0 t90 0 t90 0 t90 0 V440 H-430z" fill="#2b5a7a" stroke="#8fc0d4" stroke-width="9"/></g>'
save(sys.argv[1], b, ["WE SHOT IT", "IT GREW"], "DON'T FIRE")
