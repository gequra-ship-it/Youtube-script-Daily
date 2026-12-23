import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

K = 'stroke="#0c0e12" stroke-width="11" stroke-linejoin="round" stroke-linecap="round"'
b = f'<g transform="translate({CX} 540)"><circle r="410" fill="#17635f"/><path d="M-300 -420 L-380 300 H-200z M40 -420 L-40 300 H140z M330 -420 L250 300 H420z" fill="#7fd3bf" opacity=".14"/><path d="M-60 60 H60 L330 420 H-330z" fill="#2f4a50" {K}/>'
b += "".join(f'<ellipse cx="0" cy="{q}" rx="{w}" ry="{w * .5}" fill="#fff6b0"/>' for q, w in ((250, 12), (310, 18), (384, 26)))
b += f'<g transform="translate(0 210) scale(1.05)"><rect x="-290" y="-440" width="580" height="440" rx="50" fill="#b5322c" {K}/><path d="M-290 -200 V-390 Q-290 -440 -240 -440 H240 Q290 -440 290 -390 V-200z" fill="#f0e4c4" {K}/><rect x="-250" y="-370" width="500" height="190" rx="24" fill="#ffe19a" {K}/><rect x="-110" y="-428" width="220" height="48" fill="#14181c"/><text x="-46" y="-388" font-family="DejaVu Sans Mono" font-weight="700" font-size="46" fill="#ffe19a">15</text>'
for q in (-170, 0, 170):
    b += f'<path d="M{q - 70} -184 Q{q - 60} -236 {q} -240 Q{q + 60} -236 {q + 70} -184z" fill="#33424a" {K}/><circle cx="{q}" cy="-286" r="54" fill="#bcd3c6" {K}/>' + "".join(f'<circle cx="{q + w}" cy="-290" r="20" fill="#f0fffa" stroke="#0c0e12" stroke-width="6"/><circle cx="{q + w}" cy="-290" r="9" fill="#0c0e12"/>' for w in (-22, 22))
b += f'<circle cx="-210" cy="-90" r="42" fill="#fff3c0" {K}/><circle cx="210" cy="-90" r="42" fill="#fff3c0" {K}/><rect x="-120" y="-120" width="240" height="60" rx="14" fill="#14181c"/><rect x="-250" y="0" width="100" height="60" rx="14" fill="#14181c"/><rect x="150" y="0" width="100" height="60" rx="14" fill="#14181c"/></g></g>'
save(sys.argv[1], b, ["LAST STOP", "UNDERSEA"], "TO THE END?")
