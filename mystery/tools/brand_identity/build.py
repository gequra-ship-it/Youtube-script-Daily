"""All channel art of brand/ from nothing but code: both logos, banner, watermark, playlist covers, the hero of intro and outro.
  python -B build.py                 draw everything into brand/ (a few seconds; Python with numpy, Pillow, and soundfile and scipy for the room of the intro)
  python -B build.py --logo L2       which of the two logos becomes logo.png (L1 = the redacted figure in the gold disc, L2 = the man of the banner)
  python -B build.py --out DIR       write somewhere else instead of brand/
  python -B build.py --sheet FILE    also the overview at the sizes viewers get
After a change of hero.py make intro and outro again: tools/build/pixel_intro_outro.py"""
import argparse
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
BRAND = os.path.normpath(os.path.join(HERE, "..", "..", "brand"))


def build(out, logo="L1"):
    import avatar
    import covers
    import hero
    hero.main(os.path.join(BRAND, "intro", "hero"))                                  # the banner takes him from there
    import banner
    import mark
    os.makedirs(out, exist_ok=True)
    avatar.main(out)
    shutil.copyfile(os.path.join(out, f"logo_{logo}.png"), os.path.join(out, "logo.png"))
    banner.main(os.path.join(out, "banner.png"))
    mark.main(os.path.join(out, "watermark.png"))
    covers.main(os.path.join(out, "playlists"))


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--out", default=BRAND)
    a.add_argument("--logo", choices=("L1", "L2"), default="L1")
    a.add_argument("--sheet")
    a = a.parse_args()
    build(a.out, a.logo)
    print("written to", a.out)
    if a.sheet:
        import sheet
        sheet.sheet(a.out, a.sheet)
