"""Stills for 'The Singing Glass Cure We Built Inside Containment'. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from scenekit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
GLASS = "#dcebf4"


# ---------------------------------------------------------------- set pieces of this episode
def me(x, y, s, rim="#e3b566", side=1, arms="down"):
    return person(x, y, s, rim, side, hat=False, arms=arms)


def hollis(x, y, s, rim="#e3b566", side=1):
    """Hollis from the front: salt-stained sweater, copper glasses."""
    return bust(x, y, s, rim, side, "#c47a45", "#29313b", knit=True, face="#3a3330")


def brace(x, y, w, h, rot=0):
    return at(x, y, 1, rect(-w / 2, -h / 2, w, h, "url(#ice)", f'rx="{h * .2:.0f}" stroke="#fff" stroke-width="3"') + "".join(line(f"M{-w / 2 + w * k} {-h / 2 + 4} V{h / 2 - 4}", "#5b7184", 3, 'opacity=".6"') for k in (.25, .5, .75)), rot)


def prism(x, y, s=1, cradle=True):
    """The Basal Prism, about 700 units tall, centre (x, y)."""
    b = shard(-92, 90, 120, 470, -13, 4) + shard(104, 70, 130, 500, 11, 5) + shard(0, 0, 200, 720, 0, 6) + shard(-46, 190, 90, 360, -5, 7) + shard(64, 200, 84, 330, 6, 8)
    if cradle:
        b += "".join(path(f"M-240 {yy} Q0 {yy + 80} 240 {yy} V{yy + 36} Q0 {yy + 120} -240 {yy + 36}z", "url(#steel)", 'stroke="#05070a" stroke-width="5"') + line(f"M-236 {yy + 10} V-900 M236 {yy + 10} V-900", "#4a5463", 13) for yy in (150, -130))
    return at(x, y, s, b)


def spire(x, y, s=1, wings=True, seed=9, cracks=False):
    """The eighty-metre glass giant: feet at (x, y), about 900 units tall; crane booms for wings, a blank face."""
    r = random.Random(seed)
    b = ""
    if wings:
        for sx in (-1, 1):
            for a, ln in ((-58, 470), (-36, 520), (-14, 430), (8, 330)):
                a = math.radians(a)
                x1, y1 = sx * (60 + ln * math.cos(a)), -610 + ln * math.sin(a)
                d = f"M{sx * 50} -600 L{x1:.0f} {y1:.0f} M{sx * 50} -566 L{x1:.0f} {y1:.0f}" + "".join(f"M{sx * 50 + (x1 - sx * 50) * k:.0f} {-600 + (y1 + 600) * k:.0f} L{sx * 50 + (x1 - sx * 50) * (k + .07):.0f} {-566 + (y1 + 566) * (k + .07):.0f}" for k in (.1, .24, .38, .52, .66, .8))
                b += line(d, "#7f95a8", 13) + line(d, "#1a222d", 8)
                b += threads(sx * 50, -590, x1 * .7, -590 + (y1 + 590) * .7, 4, 26, 3, seed + int(ln), GLASS, .7)
    b += path("M-150 0 L-120 -260 L-60 -330 L-20 -200 L-40 0z M150 0 L126 -270 L60 -330 L20 -200 L44 0z", "url(#ice)", 'stroke="#eef6fb" stroke-width="5"')
    b += path("M-120 -640 L-60 -720 H60 L124 -640 L96 -430 L84 -250 L0 -200 L-84 -250 L-96 -430z", "url(#ice)", 'stroke="#eef6fb" stroke-width="5"')
    for _ in range(34):  # fused ribs and plates inside
        px, py = r.uniform(-84, 84), r.uniform(-660, -60)
        b += line(f"M{px:.0f} {py:.0f} q{r.uniform(-46, 46):.0f} {r.uniform(6, 34):.0f} {r.uniform(-60, 60):.0f} {r.uniform(20, 60):.0f}", r.choice(("#33475a", "#ffffff", "#5b7184")), r.uniform(3, 8), 'opacity=".55"')
    b += "".join(shard(r.uniform(-110, 110), r.uniform(-640, -180), 30, r.uniform(80, 170), r.uniform(-30, 30), k) for k in range(9))
    b += path("M-50 -720 L-64 -820 L-30 -890 L0 -930 L34 -888 L62 -820 L50 -720 L0 -690z", "url(#ice)", 'stroke="#fff" stroke-width="5"') + path("M-42 -740 L-50 -820 L0 -868 L50 -820 L42 -740 L0 -712z", "#0f1b27", 'opacity=".82"') + line("M0 -868 V-712", "#b9d4e4", 3, 'opacity=".6"')
    if cracks:
        b += line("M-80 -640 L-20 -560 L-60 -480 L10 -400 L-30 -300 L20 -210 M90 -620 L40 -520 L80 -440 L30 -340 M-120 -200 L-90 -120 L-120 -30 M110 -220 L80 -120 L110 -20", "#fff", 7) + line("M-80 -640 L-20 -560 L-60 -480 L10 -400 L-30 -300 L20 -210 M90 -620 L40 -520 L80 -440 L30 -340", "#0b1118", 3)
    return at(x, y, s, b)


def breakwater(y=720, c="#3a4452"):
    """Stone causeway running out to sea, in perspective from the lower left to the right."""
    return path(f"M0 {y + 250} L1920 {y - 60} V{y - 20} L0 1080z", c, 'filter="url(#stone)"') + line(f"M0 {y + 250} L1920 {y - 60}", "#8fa3b8", 4, 'opacity=".5"')


def nightsky(light="#46597280"):
    return rect(0, 0, 1920, 1080, "url(#night)")


def foundry_wall(d=.25):
    return bricks(0, 0, 1920, 1080, 120, 44, 4, ("#33272a", "#2c2328", "#3a2c2b", "#2a2530"), 6) + dim(d)


def tray(x, y, w, h):
    return rect(x, y, w, h, "url(#steel)", 'rx="26" stroke="#0a0d12" stroke-width="6"') + rect(x + 18, y + 18, w - 36, h - 36, "#16303c", 'rx="18"') + rect(x + 18, y + 18, w - 36, h - 36, "url(#brine)", 'rx="18" opacity=".35"')


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
