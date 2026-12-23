import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

K = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round"'
b = f'<g transform="translate({CX} 540)"><circle r="410" fill="#33467a"/>'
b += '<path d="M-420 -330 Q0 -120 420 -330" fill="none" stroke="#14181c" stroke-width="40"/><path d="M-420 -330 Q0 -120 420 -330" fill="none" stroke="#5fb08a" stroke-width="26"/>' + "".join(f'<path d="M{x} {-215 - abs(x) * .25:.0f} V240" stroke="#5fb08a" stroke-width="12"/>' for x in (-300, -180, 180, 300))
b += f'<rect x="-420" y="230" width="840" height="60" fill="#5fb08a" {K}/><rect x="-420" y="290" width="840" height="150" fill="#2b5a7a"/>'
b += f'<path d="M-130 -140 Q-300 -60 -270 260 Q-190 220 -120 150z M130 -140 Q300 -60 270 260 Q190 220 120 150z" fill="#6b6f7a" {K}/><path d="M-170 40 Q-180 -300 0 -310 Q180 -300 170 40 Q170 230 80 240 H-80 Q-170 230 -170 40z" fill="#9a9ea8" {K}/>'
for q in (-1, 1):
    b += f'<circle cx="{q * 72}" cy="-150" r="64" fill="#3a1512" {K}/><circle cx="{q * 72}" cy="-150" r="52" fill="#ff4a3a"/><circle cx="{q * 72}" cy="-150" r="22" fill="#ffe0b0"/><path d="M{q * 50} -300 Q{q * 100} -370 {q * 150} -350" fill="none" stroke="#14181c" stroke-width="12"/>'
b += '<path d="M-60 -20 L60 100 M70 -30 L-90 130" stroke="#fff" stroke-width="26" stroke-linecap="round"/></g>'
save(sys.argv[1], b, ["IT SIGNED", "MY NAME"], "DON'T SHOOT IT")
