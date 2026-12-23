import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

K = 'stroke="#0c0e12" stroke-width="11" stroke-linejoin="round" stroke-linecap="round"'
H = "#8a6552"
b = f'<g transform="translate({CX} 540)"><circle r="410" fill="#223056"/><circle cx="250" cy="-250" r="84" fill="#fff0c8"/>' + "".join(f'<path d="M{q} 460 L{q + 70} {-40 + i % 2 * 60} L{q + 140} 460z" fill="#142a26"/>' for i, q in enumerate(range(-480, 420, 110)))
for q in (-1, 1):
    b += f'<g transform="translate({q * 90} 90) scale({q} 1)"><path d="M0 40 Q40 -230 220 -300 Q330 -280 400 -160 Q320 -150 300 -70 Q240 -110 200 10 Q130 -30 90 110z" fill="#6b4840" {K}/><path d="M20 20 Q80 -190 220 -290 L300 -80 M220 -290 L204 0" fill="none" stroke="#97705f" stroke-width="13" stroke-linecap="round"/></g>'
b += f'<path d="M-190 440 Q-200 170 -110 110 Q0 70 110 110 Q200 170 190 440z" fill="#e9e2d0" {K}/>'
b += "".join(f'<path d="M{q * 60} -290 Q{q * 120} -370 {q * 90} -400 Q{q * 34} -370 {q * 20} -300z" fill="{H}" {K}/>' for q in (-1, 1))
b += f'<path d="M-130 -140 Q-170 -330 0 -340 Q170 -330 130 -140 Q170 60 200 220 Q130 180 104 40 H-104 Q-130 180 -200 220 Q-170 60 -130 -140z" fill="#17171f" {K}/><path d="M-78 90 Q-92 -80 -104 -150 Q-110 -270 0 -276 Q110 -270 104 -150 Q92 -80 78 90 Q50 150 0 152 Q-50 150 -78 90z" fill="{H}" {K}/><path d="M0 -276 Q-110 -270 -104 -150 Q-92 -80 -78 90 Q-50 150 0 152z" fill="#4a3228" opacity=".45"/>'
b += "".join(f'<ellipse cx="{q * 58}" cy="-128" rx="37" ry="29" fill="#fbeac4" stroke="#0c0e12" stroke-width="9"/><circle cx="{q * 58}" cy="-124" r="17" fill="#7a1f12"/><circle cx="{q * 58 - 6}" cy="-131" r="6" fill="#fff"/><path d="M{q * 24} -186 L{q * 98} -160" stroke="#2a1a12" stroke-width="13" stroke-linecap="round"/><path d="M{q * 60} -92 Q{q * 72} -30 {q * 58} 30" stroke="#bfe6f6" stroke-width="13" fill="none" stroke-linecap="round"/><ellipse cx="{q * 26}" cy="86" rx="11" ry="16" fill="#23130c"/>' for q in (-1, 1)) + '<path d="M-40 122 Q0 110 40 122" fill="none" stroke="#23130c" stroke-width="9" stroke-linecap="round"/></g>'
save(sys.argv[1], b, ["NOT THE", "BABY"], "WHO SCREAMS?")
