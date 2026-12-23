import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

K = 'stroke="#0c0e12" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"'
LEA, BLK = "#a5784a", "#1d2028"
b = f'<g transform="translate({CX} 540)"><circle r="410" fill="#3f5a6f"/><g transform="translate(-60 400) scale(1.3)">'
b += f'<path d="M-230 0 Q-200 -180 -90 -220 L0 -240 L90 -220 Q200 -180 230 0z" fill="{BLK}" {K}/><path d="M-110 -220 Q0 -300 110 -220 Q80 -160 0 -150 Q-80 -160 -110 -220z" fill="#2a2e3a" {K}/>'
b += f'<path d="M-100 -250 Q-120 -430 0 -440 Q110 -430 104 -330 L300 -210 Q310 -196 290 -196 L70 -236 Q0 -200 -100 -250z" fill="{LEA}" {K}/><path d="M-60 -420 Q-80 -330 -60 -250 M110 -320 L270 -214 M96 -270 L250 -212" fill="none" stroke="#6b4a2a" stroke-width="7" stroke-dasharray="4 11"/>'
b += f'<circle cx="44" cy="-338" r="42" fill="#5a4028" {K}/><circle cx="44" cy="-338" r="30" fill="#f0c86a"/><circle cx="50" cy="-336" r="12" fill="#14181c"/>'
b += f'<path d="M-170 -420 Q0 -470 170 -412 Q0 -390 -170 -420z" fill="{BLK}" {K}/><path d="M-86 -434 Q-90 -560 0 -556 Q90 -560 86 -430 Q0 -450 -86 -434z" fill="{BLK}" {K}/></g>'
b += f'<g transform="translate(250 330) scale(1.15)"><rect x="-80" y="-200" width="160" height="210" rx="24" fill="#cfe0e2" {K}/><path d="M-88 -196 Q-94 -246 -56 -246 H56 Q94 -246 88 -196 Q64 -172 50 -190 Q20 -168 0 -190 Q-30 -168 -50 -188 Q-70 -176 -88 -196z" fill="#f4efe2" {K}/><path d="M-36 -60 Q-50 -110 0 -116 Q58 -116 46 -72 Q38 -34 -8 -40 Q-40 -46 -26 -78 Q-10 -104 18 -94 Q38 -78 18 -62 M46 -72 Q64 -124 26 -156 Q-6 -176 -26 -148" fill="none" stroke="#0e0f14" stroke-width="10" stroke-linecap="round"/></g></g>'
save(sys.argv[1], b, ["WHOSE", "VOICE?"], "NOT YOURS")
