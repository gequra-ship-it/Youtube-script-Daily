"""The avatar, two candidates; the owner picks.
  L1  disc()   the old logo in dots: a black figure in a gold disc, REDACTED across the eyes.   160 x 160 dots x 10
  L2  hero_()  the man of the banner and the intro, no face to speak of: hair, bar, collar.      50 x 50 dots x 32
YouTube cuts the circle: everything that counts lies well inside it.   python -B avatar.py [DIR]"""
import os

import covers
import hero
from kit import AMBER, RUST, Art, moved_by, save


def disc():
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


def hero_():
    a = Art(RUST, w=50, h=50)
    a.rect(AMBER, 0, 0, 28, 49)
    a.put(hero.small(50, 50, 25, 108, view="right"))
    return a


def main(folder="."):
    os.makedirs(folder, exist_ok=True)
    save(disc(), os.path.join(folder, "logo_L1.png"), 10, 16)
    save(hero_(), os.path.join(folder, "logo_L2.png"), 32, 16)


if __name__ == "__main__":
    import sys
    main(*sys.argv[1:])
