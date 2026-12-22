"""Thumbnail: python3 -B thumb.py deliver/<slug>_thumbnail.png (layout: tools/thumb_lib.py)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403


# a hand far too long, reaching up from below the street: (base, knuckle, joint, tip, width)
FINGERS = (((1290, 960), (1226, 800), (1196, 640), (1206, 500), 50), ((1366, 930), (1342, 700), (1330, 520), (1352, 350), 54),
           ((1440, 930), (1446, 670), (1444, 470), (1452, 296), 56), ((1512, 940), (1548, 710), (1560, 540), (1548, 384), 52),
           ((1556, 1010), (1660, 860), (1706, 740), (1716, 620), 46))


def hand(fill, grow=0):
    s = f'<path d="M1250 1100 C1240 1000 1262 920 1300 880 H1530 C1580 920 1590 1000 1584 1100z" fill="{fill}" stroke="{fill}" stroke-width="{grow}"/>'
    for a, k, j, t, w in FINGERS:
        s += f'<path d="M{a[0]} {a[1]} L{k[0]} {k[1]} L{j[0]} {j[1]} L{t[0]} {t[1]}" fill="none" stroke="{fill}" stroke-width="{w + grow}" stroke-linecap="round" stroke-linejoin="round"/>'
        for x, y in (k, j):
            s += f'<ellipse cx="{x}" cy="{y}" rx="{w * .62 + grow / 2}" ry="{w * .7 + grow / 2}" fill="{fill}"/>'
        dx, dy = t[0] - j[0], t[1] - j[1]
        n = (dx * dx + dy * dy) ** .5
        ux, uy, h = dx / n, dy / n, w * .5
        tip = (t[0] + ux * 92 - uy * 10, t[1] + uy * 92 + ux * 10)  # a long nail that bends slightly inwards
        s += f'<path d="M{t[0] + uy * h} {t[1] - ux * h} Q{t[0] + uy * h + ux * 58} {t[1] - ux * h + uy * 58} {tip[0]} {tip[1]} Q{t[0] - uy * h + ux * 40} {t[1] + ux * h + uy * 40} {t[0] - uy * h} {t[1] + ux * h}z" fill="{fill}" stroke="{fill}" stroke-width="{4 + grow}" stroke-linejoin="round"/>'
    return s


def creases():
    s = ""
    for a, k, j, t, w in FINGERS:
        for x, y in (k, j):
            s += "".join(f'<path d="M{x - w * .36} {y + d} q{w * .36} -12 {w * .72} 0" fill="none" stroke="{CREASE}" stroke-width="4" stroke-linecap="round"/>' for d in (-12, 2, 16))
    return s


save(sys.argv[1], f'<g transform="translate(25 0)">{hand(INK)}{creases()}</g>', ["IT KNOCKED", "3 TIMES"], "UNDER 7TH STREET", rec="03:00")
