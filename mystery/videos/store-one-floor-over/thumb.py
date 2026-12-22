"""Thumbnail: python3 -B thumb.py deliver/<slug>_thumbnail.png (layout: tools/thumb_lib.py)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403


def assistant():
    """A shop assistant, very neat, with the face pressed smooth."""
    s = f'<path d="M-330 640 Q-310 250 -90 190 H90 Q310 250 330 640z" fill="{INK}" stroke="{CREAM}" stroke-width="10"/><path d="M-110 186 L0 470 L110 186z" fill="{CREAM}"/>'
    s += f'<path d="M-92 226 L0 262 L92 226 V326 L0 288 L-92 326z" fill="{INK}" stroke="{RED}" stroke-width="12" stroke-linejoin="round"/><rect x="-60" y="96" width="120" height="110" fill="{CREAM}"/>'
    s += f'<path d="M-160 -120 Q-166 60 -90 130 Q0 190 90 130 Q166 60 160 -120 Q150 -250 0 -260 Q-150 -250 -160 -120z" fill="{CREAM}"/><path d="M-172 -70 Q-200 -310 0 -320 Q200 -310 172 -70 Q150 -190 60 -214 Q-110 -200 -172 -70z" fill="{INK}" stroke="{CREAM}" stroke-width="8"/>'
    return s + f'<path d="M-44 92 Q0 116 44 92" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'


save(sys.argv[1], f'<g transform="translate({CX} 440)">{assistant()}</g>', ["WE'RE", "CLOSING"], "206 DAYS INSIDE", rec="21:30", stamp_y=905)
