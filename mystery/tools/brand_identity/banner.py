"""Banner: 640 x 360 dots x 4, the room of the intro: he at his table under the lamp, the name on the wall, the chair for whoever asks.
Computer and phone show only rows 127-232, the phone app only columns 127-512 of them: he and the words live there. The rest is for a television."""
from PIL import ImageDraw

from kit import save, write
from room import P, lay, on, wall
import intro  # tools/build, his table

FLOOR, EDGE, CX, LY = 220, 217, 176, 66                                            # skirting, far edge of his table, his column, the lamp


def main(out="banner.png", words=True):
    a = wall(640, 360, CX, LY, FLOOR, y0=9, bw=46, bh=18, seed=6, slope=.24)
    B = P.box

    def back(d, im):
        B(d, 0, 0, 639, 8, "#07090e")
        B(d, 0, 9, 639, 9, "#182033")
        for x, w in ((28, 9), (44, 5)):                                             # two pipes
            B(d, x, 9, x + w, FLOOR, "#0b0e16")
            B(d, x + 1, 9, x + 2, FLOOR, "#222d44")
            B(d, x - 2, 108, x + w + 2, 114, "#0b0e16")
            B(d, x - 2, 108, x + w + 2, 108, "#222d44")
        x0, y0, x1, y1 = 286, 34, 462, 100                                          # those who listen stand behind a dark pane
        P.pane(d, x0, y0, x1, y1)
        P.watcher(d, 338, y1, .96, 1, y0, x0, x1)
        P.watcher(d, 412, y1, 1.08, 0, y0, x0, x1)
        B(d, 373, y0, 375, y1, "#1c222b")
        B(d, x0 - 1, y1 + 1, x1 + 1, y1 + 3, "#39434f")
    on(a, back)
    lay(a, P.desk(FLOOR, (CX + 20, FLOOR + 34, 230, 74), vx=300, vy=110, w=640, h=360, step=50, seed=5, edge=False))

    def front(d, im):
        B(d, 0, FLOOR - 7, 639, FLOOR - 1, "#0b0f19")
        B(d, 0, FLOOR - 7, 639, FLOOR - 7, "#222d44")
        B(d, CX - 61, FLOOR - 7, CX + 61, FLOOR - 1, "#3a1c10")
        B(d, CX - 61, FLOOR - 7, CX + 61, FLOOR - 7, "#b8702c")
        B(d, 0, FLOOR, 639, FLOOR, "#0a0709")
        P.door_frame(d, 548, 122, 596, FLOOR)
        P.corridor(d, 548, 122, 596, FLOOR)
        P.sign(im, d, 549, 88, 9)
        x, y = 66, FLOOR + 6                                                         # a cabinet
        B(d, x, y - 62, x + 36, y, "#07090e")
        B(d, x + 1, y - 61, x + 35, y - 1, "#1c2735")
        B(d, x + 1, y - 61, x + 35, y - 60, "#3a4a5c")
        for v in (-56, -38, -20):
            B(d, x + 4, y + v, x + 32, y + v + 15, "#16202c")
            B(d, x + 4, y + v, x + 32, y + v, "#2c3b4c")
            B(d, x + 14, y + v + 5, x + 22, y + v + 6, "#6a788c")
        P.lamp(d, CX, LY, 9)
        P.put(im, None, CX, EDGE + 1, "right")
    on(a, front)
    t = intro.table(CX + 14, EDGE, 62)                                              # 480 x 270 is enough for it
    d = ImageDraw.Draw(t)
    d.polygon([(CX - 42, EDGE + 3), (CX - 20, EDGE + 3), (CX - 23, EDGE + 7), (CX - 46, EDGE + 7)], fill="#e6c684")
    d.line((CX - 40, EDGE + 5, CX - 26, EDGE + 5), fill="#15110f")
    P.recorder(d, CX + 38, EDGE - 27, .30, .4, 0)
    on(a, lambda d, im: im.paste(t, (0, 0), t))
    on(a, lambda d, im: P.chair(d, 330, 244, .9, ("#07080c", "#0b0d13", "#1a1512"), rim="#8a5428", cold="#285062"))
    if words:
        write(a, "MIYA'S", 256, 133, 22, 14, 6, 3, "#f2b85a", "#b8702c")
        e = write(a, "EXIT INTERVIEW", 256, 161, 40, 16, 7, 3)
        print("words end at column", e, "of 512")
    save(a, out, 4, 112)
    return a


if __name__ == "__main__":
    import sys
    main(*sys.argv[1:])
