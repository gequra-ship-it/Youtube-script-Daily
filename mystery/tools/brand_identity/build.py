"""All channel art of brand/ from nothing but this folder: avatar, banner, watermark, playlist covers.
  python -B build.py                 draw everything from parts/ into brand/ (CPU, about 15 s; needs Python with numpy and Pillow)
  python -B build.py --shoot         first render parts/ again with the film's own engine (needs node). Look at the result: the film's code may have changed since
  python -B build.py --out DIR       write somewhere else instead of brand/
  python -B build.py --sheet FILE    also the overview at the sizes viewers get"""
import argparse, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); CWD = os.getcwd(); os.chdir(HERE)
BRAND = os.path.normpath(os.path.join(HERE, "..", "..", "brand"))
# parts/<name>.png <- scenes/<scene>.js
SHOTS = {"room": ("room", "x=1", "0,0,640,360"), "logs_wide": ("logs", "w=320&g=146&hz=-0.60&sx=0", "0,0,320,180"), "logs_square": ("logs", "w=180&g=178&hz=-0.409&sx=130", "0,0,180,180"),
         "cell_wide": ("cell", "shape=wide", "0,0,320,180"), "cell_square": ("cell", "shape=square", "0,0,180,180"), "gate_wide": ("gate", "w=320&off=0", "0,0,320,180"), "gate_square": ("gate", "w=180&off=0.6", "0,0,180,180")}
def shoot():
    subprocess.run(["node", "figures.mjs"], check=True)
    for part, (scene, params, crop) in SHOTS.items():
        subprocess.run(["node", "../../pixelcore/scripts/preview.mjs", f"scenes/{scene}.js", "--t", "0.5", "--params", params, "--crop", crop, "--scale", "1", "--out", f"parts/{part}.png"], check=True, stdout=subprocess.DEVNULL); print("parts/" + part)
def build(out):
    import avatar, banner, mark, logs, got_out, night_shift
    os.makedirs(os.path.join(out, "playlists"), exist_ok=True); p = lambda *a: os.path.join(out, *a)
    avatar.main(p("logo.png")); banner.main(p("banner.png")); mark.main(p("watermark.png"))
    for name, m in (("incident-logs", logs), ("the-ones-that-got-out", got_out), ("sites-and-night-shifts", night_shift)): m.cover("wide", p("playlists", name + ".png")); m.cover("square", p("playlists", name + "-square.png"))
if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); a.add_argument("--shoot", action="store_true"); a.add_argument("--out", default=BRAND); a.add_argument("--sheet"); a = a.parse_args()
    out = os.path.join(CWD, a.out); to = a.sheet and os.path.join(CWD, a.sheet)
    if a.shoot: shoot()
    build(out); print("written to", out)
    if a.sheet: import sheet as s; s.sheet(out, to)
