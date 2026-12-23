import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

K = 'stroke="#0c0e12" stroke-width="11" stroke-linejoin="round" stroke-linecap="round"'
F = "#8d8a86"
b = f'<g transform="translate({CX} 540)"><circle r="410" fill="#223468"/>' + "".join(f'<circle cx="{(i * 173) % 780 - 390}" cy="{(i * 97) % 500 - 390}" r="{5 + i % 3 * 2}" fill="#fff"/>' for i in range(26))
b += f'<path d="M-420 300 Q0 220 420 300 V460 H-420z" fill="#e6eef8" {K}/>'
b += f'<path d="M-330 430 Q-310 150 -160 90 L0 60 L160 90 Q310 150 330 430z" fill="{F}" {K}/>' + "".join(f'<path d="M{q * 90} -150 Q{q * 230} -210 {q * 236} -360 Q{q * 226} -400 {q * 196} -392 Q{q * 200} -250 {q * 40} -210z" fill="#6b5743" {K}/>' for q in (-1, 1))
b += f'<path d="M-130 -130 Q-150 -240 0 -250 Q150 -240 130 -130 Q130 0 94 90 Q70 210 0 220 Q-70 210 -94 90 Q-130 0 -130 -130z" fill="#c4beb4" {K}/><path d="M0 -250 Q-150 -240 -130 -130 Q-130 0 -94 90 Q-70 210 0 220z" fill="#6b665f" opacity=".6"/><path d="M-142 -140 Q-160 -280 0 -288 Q160 -280 142 -140 Q80 -205 0 -200 Q-80 -205 -142 -140z" fill="#77736f" {K}/>'
b += "".join(f'<ellipse cx="{q * 62}" cy="-70" rx="32" ry="24" fill="#ffe9a0" stroke="#0c0e12" stroke-width="8"/><circle cx="{q * 62}" cy="-70" r="13" fill="#2a1a08"/><circle cx="{q * 62 - 5}" cy="-76" r="5" fill="#fff"/>' for q in (-1, 1)) + '<path d="M-30 -40 Q-40 80 -32 116 Q0 140 32 116 Q40 80 30 -40 M-44 170 Q0 182 44 170" fill="none" stroke="#33302c" stroke-width="10" stroke-linecap="round"/>'
b += f'<path d="M-330 330 Q0 420 330 330 L334 390 Q0 480 -334 390z" fill="#23262b" {K}/>' + "".join(f'<g transform="translate({-240 + i * 120} {372 + (26 if i in (1, 3) else 36 if i == 2 else 0)})"><circle r="44" fill="#e6b43a" {K}/><path d="M-24 14 H24" stroke="#3a2a10" stroke-width="10"/><path d="M-24 -18 Q-10 -30 6 -28" fill="none" stroke="#fff3c0" stroke-width="8"/></g>' for i in range(5)) + '</g>'
save(sys.argv[1], b, ["13 MASKS", "NOT 12"], "WHO CAME?")
