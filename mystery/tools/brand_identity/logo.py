"""The logo: a flat black outline in a gold disc, REDACTED across the eyes. 160 x 160 dots x 10.
YouTube cuts the circle: everything that counts lies well inside it.   python -B logo.py [DIR]"""
import os
import sys

import covers
from kit import moved_by, save


def draw():
    a = covers.T.Art("#171c2a", 160, 160)
    covers.ring(a, 80, 80, 70, 9)
    covers.disc(a, 80, 66, 50)
    q = lambda p: moved_by(p, 80, 0)  # noqa: E731
    a.curve(covers.INK, q("-24,62 -24,50 -19,39 -9,33 0,32 9,33 19,39 24,50 24,62 20,77 14,87 8,93 -8,93 -14,87 -20,77"))      # the head
    a.poly(covers.INK, q("-8,86 7,86 7,104 -8,104"))
    a.curve(covers.INK, q("-8,101 -24,107 -36,118 -43,132 -46,164 45,164 42,132 35,118 23,107 7,101"))                          # shoulders
    a.line(covers.GOLD, q("-12,102 -1,119"), 2)
    a.line(covers.GOLD, q("11,102 0,119"), 2)
    covers.redacted(a, 80, 63, 9, 9, 9)
    return a


def main(folder="."):
    os.makedirs(folder, exist_ok=True)
    save(draw(), os.path.join(folder, "logo.png"), 10, 16)


if __name__ == "__main__":
    main(*sys.argv[1:])
