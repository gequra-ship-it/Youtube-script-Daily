import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

K = 'stroke="#14181c" stroke-width="9"'
B, B2 = "#a07a54", "#6b4f36"
b = f'<g transform="translate({CX} 540)"><circle r="400" fill="#e3bd86"/>'
for x, w in ((-330, 80), (-170, 60), (120, 64), (300, 90)):
    b += f'<rect x="{x - w / 2}" y="-400" width="{w}" height="800" fill="#8a6644" {K}/>' + "".join(f'<ellipse cx="{x + (i % 2 * 2 - 1) * w * .4}" cy="{-260 + i * 170}" rx="24" ry="40" fill="#7f7a48" stroke="#14181c" stroke-width="5"/>' for i in range(4))
b += '<path d="M-400 260 Q0 210 400 260 V400 H-400z" fill="#7a6540"/>'
b += f'<g transform="translate(-60 330) scale(1.12)"><path d="M-60 -250 Q-200 -260 -330 -330 Q-240 -200 -90 -170z" fill="{B}" {K}/>'
for d in ("M-30 -180 L-70 -80 L-30 0", "M50 -170 L20 -80 L60 0"):
    b += f'<path d="{d}" fill="none" stroke="#14181c" stroke-width="44"/><path d="{d}" fill="none" stroke="{B2}" stroke-width="28"/>'
b += f'<path d="M-120 -210 Q-90 -330 50 -320 Q110 -360 130 -440 Q150 -500 210 -500 L250 -480 Q340 -470 350 -440 Q300 -420 230 -424 Q200 -330 150 -240 Q80 -140 -40 -150 Q-110 -160 -120 -210z" fill="{B}" {K}/>'
b += "".join(f'<path d="M{150 - i * 16} {-496 + i * 16} l-38 -38 l-4 48z" fill="{B2}" stroke="#14181c" stroke-width="6"/>' for i in range(3)) + '<circle cx="232" cy="-462" r="12" fill="#14181c"/>'
b += '</g>'
b += '</g>'
save(sys.argv[1], b, ["IT KEEPS", "YOUR VOICE"], "TAPE WAS BLANK")
