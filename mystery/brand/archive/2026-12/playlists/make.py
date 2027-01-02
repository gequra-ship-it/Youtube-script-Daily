"""Playlist covers in the thumbnail layout: python3 -B make.py   (writes the PNGs next to this file)"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from thumb_lib import *  # noqa: E402,F403


def p(d, fill=INK, extra=""):
    return f'<path d="{d}" fill="{fill}" {extra}/>'


def rule(d, w=8, c=CREASE):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'


# a case folder with a clipped photograph
folder = p("M1200 330 h190 l40 50 h260 v420 h-490z") + p("M1236 420 h416 v330 h-416z", "#171b24") + p("M1270 450 h130 v160 h-130z", CREASE) + \
    p("M1335 480 a26 30 0 1 1 -.1 0z M1288 610 q4 -62 47 -62 q43 0 47 62z") + rule("M1440 470 H1610 M1440 520 H1580 M1440 570 H1620") + rule("M1300 436 v44 a14 14 0 0 0 28 0 v-60", 7, GOLD)
# a doorway standing open, somebody already past it
door = p("M1240 250 h330 v760 h-330z") + p("M1275 290 h260 v720 h-260z", "#dcb97c") + p("M1275 290 L1180 350 V1010 H1275z", "#171b24") + rule("M1206 660 v44", 10, GOLD) + \
    p("M1405 540 a34 38 0 1 1 -.1 0z M1346 1010 L1366 800 L1340 790 L1356 660 Q1405 610 1454 660 L1470 790 L1446 800 L1464 1010 H1424 L1405 850 L1386 1010z")
# a guarded site at night: tower, fence, one lit window
site = p("M1030 760 H1870 V1010 H1030z") + p("M1230 520 H1530 V770 H1230z M1560 610 H1700 V770 H1560z") + p("M1290 560 h50 v46 h-50z", GOLD) + p("M1390 560 h50 v46 h-50z M1390 650 h50 v46 h-50z M1290 650 h50 v46 h-50z", "#171b24") + \
    p("M1130 380 h90 v60 h-90z M1115 440 h120 v16 h-120z M1140 456 h14 l-18 320 h-14z M1196 456 h14 l18 320 h-14z") + rule("M1138 560 L1214 640 M1212 560 L1134 640", 9, INK) + \
    p("M1560 230 a62 62 0 1 0 62 74 a50 50 0 1 1 -62 -74z")

for name, art, words, label, y in (("incident-logs", folder, ["INCIDENT", "LOGS"], "CASE FILES", 742),
                                   ("the-ones-that-got-out", door, ["THE ONES", "THAT GOT OUT"], "NOT CONTAINED", 760),
                                   ("sites-and-night-shifts", site, ["SITES AND", "NIGHT SHIFTS"], "AFTER HOURS", 850)):
    save(os.path.join(HERE, name + ".png"), art, words, label, stamp_y=y)
