"""The logo and the six playlist covers of brand/. Needs Python with numpy and Pillow.
  python -B build.py logo            brand/logo.png
  python -B build.py covers          brand/playlists/*.png
  python -B build.py                 both
  python -B build.py … --out DIR     somewhere else instead of brand/
Banner, watermark, intro and outro are made by tools/build/pixel_intro_outro.py, which also loads flat.py, font.py and signs.py from this folder."""
import argparse
import os

import covers
import logo

BRAND = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "brand"))

if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("what", nargs="?", choices=("logo", "covers", "all"), default="all")
    a.add_argument("--out", default=BRAND)
    a = a.parse_args()
    if a.what != "covers":
        logo.main(a.out)
    if a.what != "logo":
        covers.main(os.path.join(a.out, "playlists"))
