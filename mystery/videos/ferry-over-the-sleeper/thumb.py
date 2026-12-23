import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

K = 'stroke="#0c0e12" stroke-width="11" stroke-linejoin="round" stroke-linecap="round"'
C, D = "#3f7a72", "#234a48"
b = f'<g transform="translate({CX} 540)"><circle r="410" fill="#1f2f55"/><circle cx="-230" cy="-250" r="56" fill="#f7f0d0"/><rect x="-420" y="-120" width="840" height="560" fill="#1a4256"/><path d="M-420 -120 q40 -20 80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0" fill="none" stroke="#a5dce6" stroke-width="13"/>'
b += f'<g transform="translate(40 -150) scale(.62)"><path d="M-340 -40 H340 L310 60 H-310z" fill="#c4604a" {K}/><rect x="-340" y="-66" width="680" height="30" fill="#fdfbf3" {K}/><rect x="-100" y="-290" width="200" height="120" fill="#fdfbf3" {K}/><rect x="-120" y="-310" width="240" height="30" fill="#c4604a" {K}/><rect x="-76" y="-264" width="64" height="56" fill="#ffe19a" {K}/><rect x="12" y="-264" width="64" height="56" fill="#ffe19a" {K}/><path d="M-70 -166 V-66 M70 -166 V-66" stroke="#0c0e12" stroke-width="22"/></g>'
b += f'<path d="M-440 60 Q-200 90 0 60 T440 50" fill="none" stroke="#0c0e12" stroke-width="40"/><path d="M-440 60 Q-200 90 0 60 T440 50" fill="none" stroke="#d9cba5" stroke-width="22"/>'
b += f'<path d="M-330 460 V130 Q-330 20 -250 20 Q-190 -30 -130 14 Q-60 -40 0 10 Q70 -36 130 20 Q200 0 230 70 Q300 100 310 200 V460z" fill="{C}" {K}/>' + "".join(f'<path d="M{q} 60 Q{q + 8} 150 {q - 6} 300" fill="none" stroke="{D}" stroke-width="15" stroke-linecap="round"/>' for q in (-176, -64, 62)) + "".join(f'<path d="M{q - 36} 66 Q{q} 34 {q + 36} 66" fill="none" stroke="{D}" stroke-width="12" stroke-linecap="round"/>' for q in (-242, -122, -2, 124)) + "</g>"
save(sys.argv[1], b, ["IT HOLDS", "THE FERRY"], "HAND OVER HAND")
