import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

K = 'stroke="#0c0e12" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"'
b = f'<g transform="translate({CX} 540)"><circle r="410" fill="#4a2a6b"/><path d="M-280 420 V-250 Q-270 -350 -150 -360 Q-60 -400 0 -400 Q60 -400 150 -360 Q270 -350 280 -250 V420z" fill="#d9a83a" {K}/><path d="M-222 420 V-230 Q-210 -300 0 -320 Q210 -300 222 -230 V420z" fill="#8a4fc0" {K}/>'
b += f'<path d="M-150 420 Q-170 150 -100 90 Q0 40 100 90 Q170 150 150 420z" fill="#a9adb2" {K}/><ellipse cy="-70" rx="112" ry="146" fill="#a9adb2" {K}/><path d="M-66 -130 Q-46 -190 14 -192" fill="none" stroke="#fff" stroke-width="20" stroke-linecap="round" opacity=".9"/>'
b += '<g fill="#a5382a" stroke="#a5382a" stroke-linecap="round" transform="translate(150 -10) rotate(10)"><ellipse rx="52" ry="58"/>' + "".join(f'<path d="M{a} {-42 + abs(a) * .3:.0f} L{a * 1.75:.0f} {-140 + abs(a) * .75:.0f}" stroke-width="28"/>' for a in (-42, -14, 14, 42)) + '<path d="M44 20 L100 -16" stroke-width="30"/></g></g>'
save(sys.argv[1], b, ["NOT ONE BUG", "LEFT"], "IT CLEANED UP")
