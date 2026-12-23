import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

K = 'stroke="#0c0e12" stroke-width="11" stroke-linejoin="round" stroke-linecap="round"'
C, D = "#5a6b52", "#38463a"
b = f'<g transform="translate({CX} 540)"><circle r="410" fill="#c9c23c"/><circle cx="120" cy="-120" r="300" fill="#e6e06a" opacity=".6"/>'
b += "".join(f'<path d="M{-400 + i * 96} {-60 - i * 34} l40 -110 l62 82z" fill="{D}" {K}/>' for i in range(6))
b += f'<path d="M-480 460 V-20 Q-260 -110 -60 -210 Q60 -290 200 -240 Q360 -190 420 -60 Q430 10 380 40 L-60 90 Q60 200 60 460z" fill="{C}" {K}/><path d="M-60 90 L380 40 L372 90 Q180 190 -20 170z" fill="#6b1f1f" {K}/>'
b += "".join(f'<path d="M{q} {86 - (q + 60) * .115:.0f} l18 {56 - i % 2 * 14} l26 -{60 - i % 2 * 14}z" fill="#f7efd6" {K}/>' for i, q in enumerate(range(-20, 360, 56)))
b += f'<circle cx="110" cy="-110" r="78" fill="#ffc83a" stroke="#0c0e12" stroke-width="13"/><ellipse cx="118" cy="-110" rx="17" ry="62" fill="#14181c"/><circle cx="84" cy="-140" r="13" fill="#fff"/><path d="M0 -196 Q100 -240 226 -160" fill="none" stroke="#0c0e12" stroke-width="26" stroke-linecap="round"/><circle cx="372" cy="-60" r="14" fill="#0c0e12"/>'
b += f'<path d="M-330 60 q80 50 40 130 M-230 10 q90 60 40 150" fill="none" stroke="{D}" stroke-width="17" stroke-linecap="round"/></g>'
save(sys.argv[1], b, ["388", "ATTEMPTS"], "STILL ALIVE")
