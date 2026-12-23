import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

K = 'stroke="#0c0e12" stroke-width="11" stroke-linejoin="round" stroke-linecap="round"'
R = "#a5302f"
b = f'<g transform="translate({CX} 540)"><circle r="410" fill="#d98f8a"/><path d="M-420 -420 H420 V-200 Q200 -330 0 -300 Q-200 -330 -420 -200z" fill="#b86a6c" {K}/>'
b += "".join(f'<path d="M{(i * 211) % 760 - 380} {(i * 137) % 560 - 240} l70 -18 l-20 56z" fill="#efbcb3" opacity=".8"/>' for i in range(12))
b += f'<g transform="translate(-20 60)"><path d="M-430 420 Q-470 -90 -260 -230 Q0 -340 260 -230 Q470 -90 430 420z" fill="{R}" {K}/>' + "".join(f'<path d="M{q} {-262 + abs(q) * .2:.0f} l-20 -84 l60 62z" fill="#59181c" {K}/>' for q in (-190, -60, 60, 180))
b += '<path d="M-230 -130 Q0 -236 230 -130" fill="none" stroke="#c9504f" stroke-width="17" stroke-linecap="round"/>' + "".join(f'<circle cx="{q}" cy="{-84 + abs(q) * .1:.0f}" r="10" fill="#59181c"/>' for q in (-150, -90, -30, 30, 90, 150))
b += f'<path d="M-310 10 Q0 -130 310 10 Q320 250 0 290 Q-320 250 -310 10z" fill="#33090d" {K}/>' + "".join(f'<path d="M{-270 + i * 60} {-4 - 54 * (1 - ((i - 4) / 4) ** 2):.0f} l22 {118 if i % 2 else 88} l28 -{116 if i % 2 else 84}z" fill="#fbf3e0" {K}/>' for i in range(9)) + "".join(f'<path d="M{-240 + i * 62} {196 + 76 * (1 - ((i - 3.5) / 3.5) ** 2):.0f} l22 -{100 if i % 2 else 72} l30 {94 if i % 2 else 66}z" fill="#fbf3e0" {K}/>' for i in range(8)) + '</g>'
b += f'<g transform="translate(270 -20) rotate(74) scale(1.7)"><path d="M-110 -20 Q-110 -60 -60 -60 H60 Q110 -60 110 -20 V30 H56 V-6 H-56 V30 H-110z" fill="#e8762a" {K}/></g></g>'
save(sys.argv[1], b, ["DON'T", "ANSWER"], "IT KNOWS YOU")
