import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403

K = 'stroke="#0c0e12" stroke-width="11" stroke-linejoin="round" stroke-linecap="round"'
C, D = "#4f9a72", "#2a5f49"
b = f'<g transform="translate({CX} 540)"><circle r="410" fill="#17333a"/><circle cx="0" cy="-90" r="300" fill="#2f6a66" opacity=".7"/>' + "".join(f'<path d="M-420 {q} q35 -20 70 0 t70 0 t70 0 t70 0 t70 0 t70 0 t70 0 t70 0 t70 0 t70 0 t70 0 t70 0" fill="none" stroke="#bff0dc" stroke-width="{w}" opacity="{o}"/>' for q, w, o in ((-330, 13, .9), (-290, 6, .5)))
b += f'<g transform="translate(0 235) scale(1.12)">' + "".join(f'<path d="M{q - 40} {w + 38} Q{q} {w - 52} {q + 40} {w + 38}z" fill="{D}" {K}/>' for q, w in ((-130, -430), (-68, -470), (0, -486), (68, -470), (130, -430)))
b += f'<path d="M-180 60 Q-210 -120 -140 -220 H140 Q210 -120 180 60z" fill="{C}" {K}/><path d="M-210 -290 Q-220 -424 0 -430 Q220 -424 210 -290 Q190 -170 0 -164 Q-190 -170 -210 -290z" fill="{C}" {K}/><path d="M-210 -290 Q-220 -424 0 -430 V-164 Q-190 -170 -210 -290z" fill="{D}" opacity=".6"/>'
b += "".join(f'<circle cx="{q * 106}" cy="-326" r="56" fill="#fbeac4" stroke="#0c0e12" stroke-width="10"/><ellipse cx="{q * 106}" cy="-322" rx="14" ry="32" fill="#14181c"/><circle cx="{q * 106 - 12}" cy="-344" r="9" fill="#fff"/>' for q in (-1, 1)) + '<path d="M-170 -258 Q0 -196 170 -258 Q136 -176 0 -172 Q-136 -176 -170 -258z" fill="#14231d" stroke="#0c0e12" stroke-width="9" stroke-linejoin="round"/></g>'
b += f'<path d="M-430 180 H430 V460 H-430z" fill="#fdfbf3" {K}/>' + "".join(f'<ellipse cx="{q}" cy="212" rx="86" ry="22" fill="#e6b43a" {K}/>' for q in (-250, 0, 250)) + "</g>"
save(sys.argv[1], b, ["DROWNED", "AT DINNER"], "DRY CARPET")
