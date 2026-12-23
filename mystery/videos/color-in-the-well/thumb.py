import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

K = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round"'
b = f'<g transform="translate({CX} 540)"><circle r="410" fill="#7f8284"/><rect x="-420" y="-420" width="840" height="430" fill="#6b6e72"/>'
b += f'<path d="M-330 40 V-160 L-230 -260 L-130 -160 V40z" fill="#a3a5a6" {K}/><path d="M250 40 V-120 M250 -40 L190 -140 M250 -70 L320 -150" stroke="#14181c" stroke-width="30" fill="none"/>'
b += '<defs><filter id="tb"><feGaussianBlur stdDeviation="20"/></filter></defs><g filter="url(#tb)"><ellipse cx="-70" cy="-150" rx="170" ry="190" fill="#ff9ac4"/><ellipse cx="80" cy="-160" rx="170" ry="190" fill="#8ff0a8"/><ellipse cx="0" cy="-190" rx="150" ry="170" fill="#fff0a0"/><ellipse cx="0" cy="10" rx="150" ry="110" fill="#fff6cc"/></g>'
b += f'<path d="M-210 40 H210 L190 300 Q0 370 -190 300z" fill="#a5988a" {K}/><ellipse cy="40" rx="210" ry="56" fill="#fffbe0" {K}/>'
b += "".join(f'<path d="M{-204 + j * 6} {110 + j * 62} Q0 {160 + j * 62} {204 - j * 6} {110 + j * 62}" fill="none" stroke="#5a5048" stroke-width="9"/>' for j in range(3)) + "</g>"
save(sys.argv[1], b, ["THERE IS", "NO NAME"], "FOR THIS COLOR")
