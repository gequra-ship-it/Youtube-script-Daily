"""The room of the family is the one of the intro: wall, lamp light, table, recorder, corridor, glass are drawn by tools/build/pixel_intro_outro.py (flat shapes, two or three colours a material).
This file only hands them over, so that banner, covers, intro and outro stay one place. P = that module; on(art, draw) lets one of its functions draw on an Art."""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

from kit import HERE, Art

sys.path.append(os.path.join(HERE, "..", "build"))
import pixel_intro_outro as P  # noqa: E402


def lay(a, im):
    """a picture with a clear ground on top of an Art"""
    o = np.asarray(im.convert("RGBA")).astype(int)
    m = o[..., 3] > 0
    a.o[m] = o[..., :3][m]
    a.m = a.m | m


def on(a, draw):
    im = Image.new("RGBA", (a.m.shape[1], a.m.shape[0]))
    draw(ImageDraw.Draw(im), im)
    lay(a, im)


def wall(w, h, cx=None, ly=None, end=None, slope=.40, **bricks):
    """the brick wall, and the lamp's light on it -> Art"""
    im, joints = P.bricks(w, h, **bricks)
    if cx is not None:
        im = P.cone(im, joints, cx, ly, end, slope=slope)
    a = Art(w=w, h=h)
    lay(a, im)
    return a
