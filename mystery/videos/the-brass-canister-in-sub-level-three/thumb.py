"""Thumbnail: python3 -B thumb.py deliver/<slug>_thumbnail.png (layout: tools/thumb_lib.py)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403


def canister_art():
    # Welded vertical pneumatic steel pipe dropping a scarred brass canister + curled typed slip
    s = []
    # Overhead welded flange + vertical steel shaft
    s.append(f'<rect x="1310" y="0" width="210" height="44" fill="{INK}"/>')
    s.append(f'<rect x="1346" y="44" width="138" height="270" fill="{INK}"/>')
    # Bolts on the welded steel cap
    for bx in (1330, 1372, 1415, 1458, 1500):
        s.append(f'<circle cx="{bx}" cy="22" r="10" fill="{CREASE}"/>')
    # Mouth rim of the pneumatic tube
    s.append(f'<rect x="1328" y="294" width="174" height="34" rx="6" fill="{INK}"/>')
    s.append(f'<line x1="1338" y1="311" x2="1492" y2="311" stroke="{CREASE}" stroke-width="5"/>')

    # Falling brass canister (tilted slightly, with ribbed cap & scratches)
    s.append('<g transform="translate(1415 620) rotate(-7)">')
    s.append(f'<rect x="-112" y="-175" width="224" height="350" rx="28" fill="{INK}"/>')
    # Threaded brass cap rings & body bands
    for dy in (-145, -120, 118, 142):
        s.append(f'<line x1="-102" y1="{dy}" x2="102" y2="{dy}" stroke="{CREASE}" stroke-width="7"/>')
    # Vertical highlight groove
    s.append(f'<line x1="-54" y1="-100" x2="-54" y2="100" stroke="{CREASE}" stroke-width="6" stroke-linecap="round"/>')
    # Label window / stamp on canister
    s.append(f'<rect x="-64" y="-54" width="128" height="108" rx="8" fill="none" stroke="{CREASE}" stroke-width="5"/>')
    s.append(f'<line x1="-40" y1="-18" x2="40" y2="-18" stroke="{CREASE}" stroke-width="5"/>')
    s.append(f'<line x1="-40" y1="12" x2="24" y2="12" stroke="{CREASE}" stroke-width="5"/>')
    s.append('</g>')

    # Wire receiving basket at bottom
    s.append(f'<path d="M1230 850 L1264 1080 H1580 L1614 850" fill="none" stroke="{INK}" stroke-width="26" stroke-linejoin="round"/>')
    for gx in range(1290, 1570, 52):
        s.append(f'<line x1="{gx}" y1="860" x2="{gx}" y2="1080" stroke="{INK}" stroke-width="14"/>')
    s.append(f'<line x1="1244" y1="948" x2="1600" y2="948" stroke="{INK}" stroke-width="14"/>')
    return "".join(s)


save(sys.argv[1], canister_art(), ["IT TOOK", "MY FACE"], "SUB-LEVEL THREE", rec="02:14")
