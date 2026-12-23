import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

K = 'stroke="#0c0e12" stroke-width="10" stroke-linejoin="round"'
b = f'<g transform="translate({CX} 540)"><circle r="410" fill="#26324a"/><path d="M-250 420 V-120 Q-230 -390 0 -400 Q230 -390 250 -120 V420z" fill="#7a4a2c" {K}/>'
b += "".join(f'<path d="M{q} {-330 if abs(q) < 150 else -220} V420" stroke="#4a2f1a" stroke-width="10"/>' for q in (-170, -85, 0, 85, 170))
b += f'<path d="M-260 420 Q-270 120 -150 40 H150 Q270 120 260 420z" fill="#23262d" {K}/><path d="M-170 -120 Q-180 -290 0 -300 Q180 -290 170 -120 Q160 40 90 120 Q0 180 -90 120 Q-160 40 -170 -120z" fill="#2b2f38" {K}/>'
b += f'<path d="M-140 -260 Q-270 -270 -260 -60 Q-200 -60 -160 -150z M140 -260 Q270 -270 260 -60 Q200 -60 160 -150z" fill="#14171c" {K}/><path d="M-80 -20 Q0 -70 80 -20 Q100 90 0 130 Q-100 90 -80 -20z" fill="#59606c"/><ellipse cy="-10" rx="46" ry="34" fill="#0c0e12"/><path d="M0 24 V70 Q-40 100 -70 70 M0 70 Q40 100 70 70" fill="none" stroke="#0c0e12" stroke-width="10"/>'
b += f'<circle cx="-76" cy="-130" r="50" fill="#3a0f0c" {K}/><circle cx="-76" cy="-130" r="40" fill="#ff4030"/><circle cx="-64" cy="-144" r="13" fill="#ffe0c0"/><path d="M50 -130 Q80 -110 112 -130" fill="none" stroke="#0c0e12" stroke-width="12"/></g>'
save(sys.argv[1], b, ["IF YOU SEE", "THIS DOG"], "YOU'RE NOT ALONE")
