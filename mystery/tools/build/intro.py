#!/usr/bin/env python3
"""The fixed intro, as long as its words, 28 s at most: brand/intro/intro.{mp4, wav, json, png}. render.py puts it after a paragraph of every film.
usage: intro.py [--voice | --mix | --frames DIR n ...]      (see pixel_intro_outro.py)
Seven pictures, hard cuts: the room, Miya behind the lit window; three short looks at what is told (a corridor, a call from a booth, a page);
the microphone and the tape while somebody comes to the door and Miya draws the curtain; the screen with source and licence; the room again, the light behind the window goes out.
Miya is a black outline, the one of the logo, and a voice. They hide and tell; they never search (owner, 2027-01-02).
The words say source and licence aloud, the screen shows them."""
import math

import numpy as np
from PIL import Image, ImageDraw

import pixel_intro_outro as P

NAME, POSTER, FPS, LONGEST = "intro", 60, P.FPS, 28.0
LINES = ["This is Miya's Exit Interview.", "Some of this I saw.", "Most of it, somebody told me, or I read it when I shouldn't have.", "The voice is AI.", "It isn't mine.", "They'd know mine.",
         "And it's all fiction.", "It's set in the world of the SCP Foundation wiki, under Creative Commons.", "It's on the screen.", "Anyway.", "Here's tonight's."]
HIT, TITLE, FIRST, TAIL = .3, .6, .85, .42                                           # seconds
GAPS = (.24, .20, .30, .12, .16, .34, .16, .12, .32, .12)                            # air after each line; a slow voice gets less of it, so that the whole stays under LONGEST
CUT = {2: (", or", .44), 7: (", under", .68)}                                        # the long lines have two captions: where the second begins, and about when
DARK = (7, 21, 35)                                                                   # frames of the corridor: a lamp goes out with each blow of breaker_down
signs, B = P.signs, P.box


def breath_in(x, near):
    """the pause inside a line (share of its length), looked for round `near`"""
    w = int(.02 * P.RATE)
    e = np.array([np.abs(x[i:i + w]).mean() for i in range(0, len(x) - w, w)])
    e = np.convolve(e, np.ones(5) / 5, "same")
    a, b = int(len(e) * (near - .14)), int(len(e) * (near + .14))
    return (a + int(np.argmin(e[a:b])) + 2) / len(e)


def plan(takes):
    sec, at, starts = [len(x) / P.RATE - .06 for x in takes], FIRST, []              # (speak() leaves .06 s of air round each line)
    k = min(1, (LONGEST - .02 - FIRST - TAIL - sum(sec)) / sum(GAPS))
    if k < .3:
        k = .3
        print(f"[intro] this voice is slow: {FIRST + TAIL + sum(sec) + k * sum(GAPS):.1f} s, more than {LONGEST:.0f}", flush=True)
    for s, gap in zip(sec, (*GAPS, 0)):
        starts.append(at)
        at += s + gap * k
    f = lambda t: round(t * FPS)  # noqa: E731
    half = {n: starts[n] + sec[n] * breath_in(takes[n], near) for n, (_, near) in CUT.items()}
    k = dict(on=f(HIT), title=f(TITLE), saw=f(starts[1] - .08), told=f(starts[2] - .08), read=f(half[2] - .04), tape=f(starts[3] - .10), turn=f(starts[5] - .35), screen=f(starts[6] - .12), wiki=f(starts[7] - .04), site=f(starts[7] + .8),
             licence=f(half[7] - .95), under=f(half[7]), look=f(starts[8]), back=f(starts[9] - .12), off=f(at + .06), end=min(f(LONGEST), f(at + TAIL)))
    t = {n: v / FPS for n, v in k.items()}
    cues = [(t["on"], "two_hit", -6.5, 0, 0), (t["saw"] + DARK[0] / FPS, "breaker_down", -25, .3, 0), (t["told"] + .05, "phone_ringback", -33, .2, 0), (t["read"] + .05, "paper_slide", -25, -.1, 0),
            (t["turn"] + .05, "step_concrete", -23, .2, 0), (t["turn"] + .39, "step_concrete", -22, .1, 1), (t["turn"] + .71, "step_concrete", -23, .05, 2),   # the third one ends before the word "mine"
            (t["turn"] + .42, "cloth", -33, -.3, 0),
            (t["screen"] + .02, "latch", -22, .2, 0), (t["wiki"], "latch", -23, .2, 1), (t["site"], "text_blip", -30, .2, 1), (t["licence"], "stamp", -24, .2, 2), (t["off"], "lamp_switch", -14, -.2, 0)]
    n = round(k["end"] / FPS * P.RATE)
    beds = [(P.room(n), P.curve(n, [(0, -62), (t["on"] - .01, -62), (t["on"] + .05, -42), (t["off"] - .02, -42), (t["off"] + .06, -54), (t["end"], -62)])),
            (P.hiss(n, 5, 900, 5200), P.curve(n, [(0, -90), (t["tape"], -90), (t["tape"] + .1, -50), (t["screen"], -50), (t["screen"] + .03, -90)])),
            (P.hiss(n, 7, 1400, 6500), P.curve(n, [(0, -90), (t["told"] - .01, -90), (t["told"] + .04, -42), (t["read"] - .03, -42), (t["read"] + .02, -90)]))]      # rain
    captions = []
    for i, (a, s, line) in enumerate(zip(starts, sec, LINES)):
        cut = line.find(CUT[i][0]) + 1 if i in CUT else 0
        captions += [(a, half[i], line[:cut]), (half[i], a + s, line[cut + 1:])] if cut else [(a, a + s, line)]
    return dict(frames=k["end"], starts=starts, captions=captions, cues=cues, beds=beds, k=k, loud=P.loudness(takes, starts, k["end"]), json={"after_paragraph": 2, "hit": HIT})


def brick_wall(seed):
    wall, joints = P.bricks(P.W, P.H, y0=6, seed=seed)
    d = ImageDraw.Draw(wall)
    B(d, 0, 0, P.W, 5, "#07090e")
    B(d, 0, 6, P.W, 6, "#182033")
    return wall, joints


def floor_and_foot(wall, FLOOR, pool):
    """boards and skirting"""
    f = P.desk(FLOOR, pool, vx=240, vy=110, step=46, seed=3, edge=False)
    wall.paste(f, (0, 0), f)
    d = ImageDraw.Draw(wall)
    B(d, 0, FLOOR - 7, P.W, FLOOR - 1, "#0b0f19")
    B(d, 0, FLOOR - 7, P.W, FLOOR - 7, "#222d44")
    B(d, 0, FLOOR, P.W, FLOOR, "#0a0709")
    return d


def breath(t):
    return int(math.sin(t * 2 * math.pi / 3.4) > .1)


# ---------------------------------------------------------------------------------------------- 1 and 7: the room, the window, the name
class Wide:
    FLOOR, EDGE = 196, 196

    def __init__(self):
        FLOOR = self.FLOOR
        self.rooms = []
        for on, someone in ((True, False), (True, True), (False, False)):
            w, _ = brick_wall(3)
            d = floor_and_foot(w, FLOOR, (116, 222, 150, 42) if on else (100, 900, 10, 10))
            P.door_frame(d, 408, 108, 450, FLOOR)
            P.corridor(d, 408, 108, 450, FLOOR, pane=not someone)
            P.sign(w, d, 406, 76, 6)
            self.rooms.append(w)
        self.names = Image.new("RGBA", (P.W, P.H))
        P.letters(self.names, "MIYA'S", 196, 40, 22, 14, 5, 3, P.AMBER, P.AMBER2)
        P.letters(self.names, "EXIT INTERVIEW", 196, 69, 36, 13, 5, 2)
        self.booth = P.Booth((P.W, P.H), (30, 32, 166, 178), 104, 52, 96, .88, 42, (149, 139))
        self.table = P.table(132, self.EDGE, 62)
        self.seat = []
        for lit in (True, False):                                                    # its warm edge goes out with the lamp; the cold one comes from the corridor
            im, d = P.layer()
            P.chair(d, 244, 194, .62, ("#07080c", "#0b0d13", "#1a1512" if lit else "#0b0d13"), rim="#8a5428" if lit else None, cold="#285062")
            self.seat.append(im)

    def draw(self, t, look, down, turn, n, named=True, room=0):
        on = room < 2
        im = self.rooms[room].copy()
        if named:
            P.put(im, self.names)
        self.booth.draw(im, t, on, look, down)
        P.put(im, self.table if on else P.shadow(self.table, (16, 13, 14, 255)))
        tape, d = P.layer()
        P.recorder(d, 142, self.EDGE - 27, .30, turn, 0)
        P.put(im, tape if on else P.dim(tape, .25))                                   # light off: only the corridor, the sign and the red lamp of the tape
        d = ImageDraw.Draw(im)
        B(d, 157, self.EDGE - 31, 163, self.EDGE - 28, "#07090e")
        P.rec(d, 160, self.EDGE - 31, n % 24 < 16)
        P.put(im, self.seat[not on])
        return im


# ---------------------------------------------------------------------------------------------- 2: "Some of this I saw."
class Saw:
    """a cold corridor. Its lamps go out one after another; at the end stands something too tall for the door"""
    def __init__(self):
        self.steps = [self.paint(k) for k in range(4)]

    @staticmethod
    def paint(dark):
        C = P.COLD
        im, d = P.layer()
        x0, y0, x1, y1 = 176, 62, 304, 166                                            # the end wall
        d.rectangle((0, 0, P.W, P.H), fill=C[1])
        ring = lambda q: (round(x0 * (1 - q)), round(y0 * (1 - q) - 30 * q), round(x1 + (P.W - x1) * q), round(y1 + (P.H - y1) * q + 24 * q))  # noqa: E731
        cuts = (0, .16, .42, 1)                                                      # three bays, near ones last
        for i in range(2, -1, -1):
            a, b = ring(cuts[i]), ring(cuts[i + 1])
            lit = i >= 3 - 0 or not (dark > i)
            roof, left, right, floor = (C[1], C[3], C[2], C[2]) if lit else (C[0], C[1], "#0a141d", "#0a1219")
            d.polygon((b[0], b[1], b[2], b[1], a[2], a[1], a[0], a[1]), fill=roof)
            d.polygon((b[0], b[1], a[0], a[1], a[0], a[3], b[0], b[3]), fill=left)
            d.polygon((b[2], b[1], a[2], a[1], a[2], a[3], b[2], b[3]), fill=right)
            d.polygon((b[0], b[3], a[0], a[3], a[2], a[3], b[2], b[3]), fill=floor)
            for k, (u, v) in enumerate((((a[0], a[1]), (a[0], a[3])), ((a[2], a[1]), (a[2], a[3])), ((a[0], a[3]), (a[2], a[3])), ((a[0], a[1]), (a[2], a[1])))):
                d.line((*u, *v), fill="#07090e" if k < 2 else C[0], width=1 + i)
            m = ring((cuts[i] + cuts[i + 1]) / 2 - .03 * i)                           # its lamp
            w, h = 15 + 16 * i, 2 + 2 * i
            c = (m[0] + m[2]) // 2
            B(d, c - w, m[1], c + w, m[1] + h, C[6] if lit else "#16202a")
            if lit:
                B(d, c - w - 4, m[1] + h + 1, c + w + 4, m[1] + h + 1, C[4])
                d.polygon((c - w, b[3], c + w, b[3], c + w - 8 - 4 * i, a[3], c - w + 8 + 4 * i, a[3]), fill=C[3])
            q = ring((cuts[i] + cuts[i + 1]) / 2)                                     # a door in each wall
            p = ring((cuts[i] + cuts[i + 1]) / 2 + .09 + .05 * i)
            for s in (0, 2):
                top = lambda r: r[1] + round((r[3] - r[1]) * .34)  # noqa: E731
                d.polygon((q[s], top(q), p[s], top(p), p[s], p[3], q[s], q[3]), fill="#0a0f16" if not lit else "#122430")
                e = p if s == 0 else q
                d.line((e[s], top(e), e[s], e[3]), fill=C[4] if lit else "#13202a")
        B(d, x0, y0, x1, y1, C[2] if dark < 1 else C[1])
        B(d, 205, 82, 275, y1, "#07090e")                                            # the open door, and light far behind it
        B(d, 209, 86, 271, y1, C[4])
        B(d, 222, 86, 258, y1, C[5])
        return im

    def draw(self, u):
        """it never walks: it stands, and when the next lamp is out it stands nearer. Foot and head follow the lines of the corridor (horizon: row 105)"""
        k = sum(u >= q for q in DARK)
        im = self.steps[k].copy()
        d = ImageDraw.Draw(im)
        s = (1, 1.28, 1.64, 2.1)[k]
        x, foot = 240, 105.5 + 60.5 * s
        q = lambda *p: d.polygon([(x + round(a * s), round(foot - b * s)) for a, b in p], fill="#05070b")  # noqa: E731
        h, l, r = ((0, 0, 0), (-3, 2, -3), (3, -4, 3), (0, -5, -5))[k]                  # head, left hand, right hand: another stance each time
        q((h - 3, 74), (h - 5, 80), (h - 4, 87), (h, 89), (h + 4, 87), (h + 5, 80), (h + 3, 74))       # a small head, bent
        q((h - 2, 78), (h + 2, 78), (4, 72), (10, 70), (11, 62), (8, 44), (7, 22), (7, 2), (9, 0), (3, 0), (2, 20), (1, 36), (-1, 36), (-3, 20), (-3, 0), (-9, 0), (-7, 2), (-7, 22), (-8, 44), (-11, 62), (-10, 70), (-4, 72))
        for side, low in ((-1, l), (1, r)):                                           # arms down to the knees, long fingers
            q(*[(side * a, b + (low if b < 50 else 0)) for a, b in ((9, 71), (14, 60), (15, 38), (18, 18), (19, 9), (17, 15), (17, 7), (15, 14), (14, 8), (13, 20), (11, 38), (9, 56))])
        return im


# ---------------------------------------------------------------------------------------------- 3: "… somebody told me,"
class Told:
    """a telephone booth in the rain, somebody in it who talks"""
    X0, Y0, X1, Y1 = 176, 24, 302, 214

    def __init__(self):
        im, d = P.layer()
        d.rectangle((0, 0, P.W, P.H), fill="#0e1522")
        for a, b, t in ((0, 52, 92), (52, 112, 66), (112, 150, 104), (322, 366, 84), (366, 430, 52), (430, 480, 98)):      # houses, all asleep
            B(d, a, t, b - 1, 196, "#162135")
            B(d, a, t, b - 1, t, "#263650")
        for x, y in ((66, 84), (88, 84), (66, 110), (380, 70), (404, 70), (380, 98), (18, 120), (446, 124)):
            B(d, x, y, x + 9, y + 12, "#0b111c")
        B(d, 404, 98, 413, 110, "#b8702c")
        B(d, 404, 98, 408, 110, "#f2b85a")
        B(d, 0, 196, P.W, 201, "#263650")
        B(d, 0, 202, P.W, P.H, "#0c131f")
        for y, x0, x1 in ((214, 16, 120), (226, 350, 470), (238, 40, 130), (250, 330, 430)):
            B(d, x0, y, x1, y, "#1f2d44")
        x0, y0, x1, y1 = self.X0, self.Y0, self.X1, self.Y1
        for y in range(y1 + 6, P.H, 5):                                              # its light on the wet street
            w = 62 - (y - y1) // 4 + (y // 5 % 3) * 7
            B(d, 239 - w, y, 239 + w, y + 2, "#6e3616" if y > 244 else "#94491c")
        B(d, x0 - 6, y0 - 6, x1 + 6, y1 + 4, "#07090e")
        B(d, x0 - 5, y0 - 5, x1 + 5, y1 + 3, "#6e1a1c")
        B(d, x0 - 5, y0 - 5, x0 - 3, y1 + 3, "#a02822")
        B(d, x0 - 5, y0 - 5, x1 + 5, y0 - 4, "#a02822")
        B(d, x0, y0 + 24, x1, y1, "#dd9c44")
        B(d, x0 + 20, y0 + 24, x1 - 34, y1, "#f2b85a")
        B(d, x0 + 4, y0, x1 - 4, y0 + 18, "#07090e")
        B(d, x0 + 6, y0 + 2, x1 - 6, y0 + 16, "#efe4c8")
        w = signs.word("PHONE", 11, 9, 3, 3)
        P.stamp(im, w, 240 - w.shape[1] // 2, y0 + 4, "#7d1d22")
        B(d, 268, 84, 297, 136, "#07090e"); B(d, 269, 85, 296, 135, "#33475a"); B(d, 269, 85, 296, 87, "#7f95a5"); B(d, 294, 88, 296, 135, "#1f2d3a")      # the apparatus
        B(d, 274, 92, 291, 99, "#0b0f19")
        d.ellipse((275, 104, 289, 118), fill="#0b0f19"); d.ellipse((278, 107, 286, 115), fill="#8a9aa4")
        B(d, 276, 124, 289, 129, "#1b2733")
        self.back = im
        self.front, d = P.layer()
        for y in (y0 + 21, 144):
            B(d, x0, y, x1, y + 3, "#6e1a1c"); B(d, x0, y, x1, y, "#a02822")
        for x in (x0 - 2, x1 - 1):
            B(d, x, y0 + 21, x + 3, y1, "#6e1a1c")
        B(d, x0 - 2, 184, x1 + 2, y1, "#6e1a1c"); B(d, x0 - 2, 184, x1 + 2, 185, "#a02822"); B(d, x0 + 8, 192, x1 - 8, 207, "#541416")
        rng = P.random.Random(8)
        self.rain = [(rng.randrange(P.W), rng.randrange(P.H), rng.randrange(8, 12), rng.choice(("#33496a", "#4a6688", "#4a6688"))) for _ in range(150)]

    def draw(self, u, loud):
        im = self.back.copy()
        d = ImageDraw.Draw(im)
        b, c, e = int(u % 13 < 5), "#0b0d12", "#3a1c10"
        m = -1 if 24 <= u < 42 else 1                                                # they turn round: was there somebody outside?
        out = u in (22, 23, 42, 43)
        q = lambda *p, c=c, x=0, y=0: d.polygon([(212 + a * m + x, h + y) for a, h in p], fill=c)  # noqa: E731
        g = lambda p, c=c, x=0, y=0: d.polygon([(212 + round(a) * m + x, round(h) + y) for a, h in P.flat.rounded(p)], fill=c)  # noqa: E731
        q((-14, 150), (-15, 186), (-1, 186), (0, 162), (3, 186), (16, 186), (13, 150))             # trousers
        g("-16,154 -13,138 -18,120 -16,109 -6,103 7,103 17,109 19,121 13,138 16,154")               # a short jacket, in at the waist
        q((-15, 109), (-21, 118), (-25, 140), (-25, 153), (-19, 155), (-18, 141), (-13, 126))        # the other arm hangs, with a bag
        for a in (27, 15):
            d.line((212 - 22 * m, 154, 212 - a * m, 164), fill=c, width=2)
        q((-31, 164), (-11, 164), (-9, 186), (-33, 186))
        d.line((212 - 30 * m, 168, 212 - 12 * m, 168), fill=e)
        q((-5, 90), (5, 90), (6, 105), (-6, 105), y=b)
        if out:                                                                      # from the front: hair to the jaw, no face
            g("-13,91 -14,74 -9,63 0,59 9,63 14,74 13,91 8,91 5,95 -5,95 -8,91", x=-3)
        else:                                                                        # from the side: hair to the jaw, brow, nose, chin
            g("-15,92 -15,74 -10,63 -1,59 8,62 12,70", y=b)
            q((-15, 74), (11, 66), (12, 73), (17, 80), (13, 82), (13, 87), (11, 93), (3, 96), (-3, 92), (-15, 93), y=b)
        q((10, 110), (18, 108), (31, 127), (26, 134), (14, 128))                               # the near arm: elbow, forearm
        q((31, 128), (24, 132), (9, 100), (17, 96), y=b)
        q((-5, 74), (1, 71), (6, 76), (5, 80), (18, 96), (24, 96), (24, 103), (17, 105), (12, 102), (12, 99), (1, 84), (-4, 81), c="#8a4a20", y=b)      # the receiver: ear, grip, mouthpiece
        q((-4, 74), (1, 72), (5, 76), (4, 77), (1, 74), c="#dd9c44", y=b); d.line((212 + 19 * m, 97 + b, 212 + 23 * m, 97 + b), fill="#dd9c44")
        q((4, 84), (12, 79), (20, 87), (19, 96), (12, 100), (5, 93), c=e, y=b)                  # the fist round the middle of it
        q((5, 85), (12, 80), (19, 88), (18, 95), (12, 99), (6, 92), y=b)
        for a in (0, 3, 6):
            d.line((212 + (11 + a // 2) * m, 84 + a + b, 212 + (15 + a // 2) * m, 82 + a + b), fill=e)
        for i in range(21):                                                          # its cord
            x = 212 + 22 * m
            x, y = x + round(i * (270 - x) / 20), 104 + b * (i < 8) + i % 2 + round((24 if m > 0 else 14) * math.sin(i / 20 * math.pi) + i * 1.3)
            B(d, x, y, x + 1, y + 1, "#3a1c10" if m > 0 else "#8a4a20")
        P.put(im, self.front)
        px = im.load()
        for x, y, v, col in self.rain:
            y = (y + u * v) % (P.H + 20) - 10
            x = (x - u * 2) % P.W
            if self.X0 - 2 < x < self.X1 + 4 and self.Y0 + 24 < y < 184:
                continue
            for j in range(7):
                if 0 <= y + j < P.H:
                    px[(x - j // 3) % P.W, y + j] = P.rgb(col) + (255,)
        for i in range(5):                                                           # rings on the street
            k = (u + i * 5) % 12
            x, y = (52, 128, 338, 402, 446)[i], (220, 246, 232, 214, 246)[i]
            if k < 6:
                B(d, x - k, y, x - k + 2, y, "#4f86a0"); B(d, x + k - 2, y, x + k, y, "#4f86a0")
        return im


# ---------------------------------------------------------------------------------------------- 4: "… or I read it when I shouldn't have."
class Read:
    """a page on a table, seen from above, in the small still light of a lamp; the light steps from line to line as somebody reads. Then a shadow comes up over it"""
    X0, Y0, X1, Y1 = 104, 12, 384, 300
    LAMP, FIRST = (236, 116, 152, 82), 2                                                # middle and half axes of the light; the line it begins with

    def __init__(self):
        x0, y0, x1, y1 = self.X0, self.Y0, self.X1, self.Y1
        tones = (("#232a38", "#161b27", "#07090e", "#1b2130", "#3a1a22", ("#120c0c", "#1a1211", "#1f1614")),        # no light
                 ("#c9b488", "#85744f", "#15110f", "#a8925f", "#a02822", ("#341d12", "#553017", "#7a431c")),        # the light of the lamp
                 ("#f2e6c4", "#8a7a56", "#15110f", "#d9c696", "#c8372d", ("#341d12", "#553017", "#7a431c")),        # the line that is being read
                 ("#7a6a4c", "#4e4230", "#0f0d0d", "#5e5038", "#6e1a1c", ("#1b100d", "#341d12", "#46270f")),        # the lamp, under the shadow
                 ("#171c27", "#0e121a", "#07090e", "#12161f", "#26131a", ("#0d0909", "#120d0c", "#151010")))        # no light, under the shadow
        self.all = [self.paint(*t) for t in tones]
        yy, xx = np.mgrid[0:P.H, 0:P.W]
        cx, cy, rx, ry = self.LAMP
        self.lit = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 < 1
        self.yy = yy

    def paint(self, paper, line, black, low, red, wood):
        x0, y0, x1, y1 = self.X0, self.Y0, self.X1, self.Y1
        im, d = P.layer()
        rng = P.random.Random(5)
        for n, y in enumerate(range(-14, P.H, 38)):                                  # boards side by side: from above nothing runs away
            B(d, 0, y, P.W, y + 37, wood[1]); B(d, 0, y, P.W, y, wood[2]); B(d, 0, y + 37, P.W, y + 37, wood[0])
            a = (64, 430, 30, 452, 80, 410, 50, 440)[n]
            B(d, a, y, a, y + 37, wood[0])
            for q in range(3):
                a, w = rng.randrange(0, 440), rng.randrange(18, 60)
                B(d, a, y + 8 + q * 9, a + w, y + 8 + q * 9, wood[0])
        for q, c in ((21, wood[0]), (20, low), (17, paper), (15, wood[0]), (14, black)):          # a cup, from above
            d.ellipse((434 - q, 78 - q, 434 + q, 78 + q), fill=c)
        B(d, 453, 76, 462, 80, low); B(d, 460, 72, 463, 84, low)
        B(d, x0 + 6, y0 + 7, x1 + 8, y1, wood[0])                                     # the sheets under it, its shadow
        B(d, x0 + 3, y0 + 4, x1 + 4, y1, low); B(d, x0 + 3, y0 + 4, x1 + 4, y0 + 4, line)
        B(d, x0, y0, x1, y1, paper); B(d, x1, y0, x1, y1, line)
        w = signs.word("INCIDENT REPORT", 15, 9, 3, 2)
        P.stamp(im, w, x0 + 20, y0 + 12, black)
        B(d, x0 + 20, y0 + 33, x1 - 20, y0 + 34, line)
        rng = P.random.Random(5)
        for i, y in enumerate(range(56, 236, 14)):                                     # typed lines, and what somebody struck out
            x, end = x0 + 20, x1 - 20 - (90 if i % 5 == 4 else rng.randrange(0, 30))
            while x < end:
                n = min(rng.randrange(10, 34), end - x)
                if n < 5:
                    break
                if (i * 7 + x // 9) % 5 == 0:
                    B(d, x, y - 2, x + n + 6, y + 6, black); n += 6
                else:
                    B(d, x, y + 1, x + n, y + 3, line)
                x += n + 5
        s = signs.word("DO NOT COPY", 13, 8, 3, 2)                                      # stamped across
        X, Y = x1 - s.shape[1] - 30, 142
        B(d, X - 9, Y - 9, X + s.shape[1] + 8, Y + 21, paper)
        for a, b in ((7, red), (5, paper)):
            B(d, X - a, Y - a, X + s.shape[1] - 1 + a, Y + 12 + a, b)
        P.stamp(im, s, X, Y, red)
        return np.asarray(im)

    def draw(self, u, late):
        y = 56 + 14 * (self.FIRST + min(u // 9, 5))
        line = self.lit & (self.yy >= y - 4) & (self.yy < y + 10)
        m = np.zeros((P.H, P.W), bool)
        if late > 0:                                                                 # somebody stands behind the reader: a shadow on the table, never more
            g, x, up = Image.new("1", (P.W, P.H)), 318, 250 - (38, 74, 108, 138, 160, 174, 182, 186)[min(7, (late - 1) // 2)]
            q = ImageDraw.Draw(g)
            at = lambda p: [(x + round(a), up + round(b)) for a, b in p]  # noqa: E731
            q.polygon(at(P.flat.rounded("-104,300 -100,190 -84,150 -44,130 -20,122 20,122 44,130 84,150 100,190 104,300")), fill=1)
            q.polygon(at(P.flat.rounded("-22,130 -26,108 -36,88 -37,52 37,52 36,88 26,108 22,130")), fill=1)
            q.polygon(at(P.flat.rounded("-38,44 -52,26 -46,10 0,0 46,10 52,26 38,44")), fill=1)          # the cap: crown, band
            q.polygon(at(P.flat.pts("-38,40 38,40 44,56 30,63 0,66 -30,63 -44,56")), fill=1)           # and its peak, one closed shape
            m = np.asarray(g)
        a = np.where(self.lit[..., None], self.all[1], self.all[0])
        a = np.where(line[..., None], self.all[2], a)
        a = np.where((m & self.lit)[..., None], self.all[3], np.where((m & ~self.lit)[..., None], self.all[4], a))
        return Image.fromarray(a.astype("uint8"))


# ---------------------------------------------------------------------------------------------- 5: the microphone, the tape, the door
class Tape:
    PANE = (22, 30, 140, 152)

    def __init__(self):
        wall, joints = brick_wall(9)
        d = ImageDraw.Draw(wall)
        x0, y0, x1, y1 = self.DOOR = (238, 46, 300, 190)
        P.door_frame(d, x0, y0, x1, y1)
        B(d, x0, y0, x1, y1, "#1c2735"); B(d, x0, y0, x0 + 1, y1, "#2c3b4c"); B(d, x0, y0, x1, y0, "#2c3b4c")
        self.pane = (x0 + 11, y0 + 12, x1 - 11, y0 + 68)
        B(d, self.pane[0] - 2, self.pane[1] - 2, self.pane[2] + 2, self.pane[3] + 2, "#07090e")
        B(d, x0 + 11, y0 + 80, x1 - 11, y1, "#16202c"); B(d, x0 + 11, y0 + 80, x1 - 11, y0 + 80, "#0b0f19")
        B(d, x1 - 7, y0 + 76, x1 - 4, y0 + 84, "#c49c58"); B(d, x1 - 12, y0 + 78, x1 - 5, y0 + 79, "#f0d08a")
        self.wall = wall
        self.booth = P.Booth((P.W, P.H), self.PANE, 88, 51, 82, .66, 30, (125, 117), hw=24, slope=.42)
        self.table = []                                                              # by the light of the window, and when the curtain is drawn
        for pool in ((160, 196, 250, 58), (120, 190, 150, 24)):
            im = P.desk(178, pool, vx=260, vy=70, seed=8)
            d = ImageDraw.Draw(im)                                                   # a card in front of it all
            d.polygon((28, 200, 158, 200, 150, 234, 16, 234), fill=P.WOOD[0])
            d.polygon((24, 196, 156, 196, 147, 230, 12, 230), fill="#ecd6a0")
            d.line((12, 230, 147, 230), fill="#c9a866", width=2)
            d.line((24, 196, 156, 196), fill="#fbf0d2")
            P.stamp(im, signs.word("VOICE: AI", 18, 10, 3, 2), 41, 204, "#1b2130")
            self.table.append(im)
        self.mic, d = P.layer()
        self.big(d, 190, 92)

    @staticmethod
    def big(d, x, y):
        """the microphone: steel, lit from the lamp on the left. x, y: middle of its head"""
        pill = lambda r, h, c, dx=0: (d.ellipse((x + dx - r, y - h, x + dx + r, y - h + 2 * r), fill=c), d.ellipse((x + dx - r, y + h - 2 * r, x + dx + r, y + h), fill=c), B(d, x + dx - r, y - h + r, x + dx + r, y + h - r, c))  # noqa: E731
        d.polygon((x - 4, y + 50, x + 4, y + 50, x + 4, 198, x - 4, 198), fill="#07090e"); B(d, x - 3, y + 50, x + 3, 197, "#33475a"); B(d, x - 3, y + 50, x - 2, 197, "#8a9aa4")
        d.ellipse((x - 28, 188, x + 28, 204), fill="#07090e"); d.ellipse((x - 27, 188, x + 27, 201), fill="#33475a"); d.ellipse((x - 27, 187, x + 27, 198), fill="#56687a"); d.ellipse((x - 22, 188, x + 6, 194), fill="#8a9aa4"); B(d, x - 3, 180, x + 3, 192, "#33475a"); B(d, x - 3, 180, x - 2, 192, "#8a9aa4")
        for a, c in ((32, "#07090e"), (31, "#33475a")):                                # the fork
            k = 32 - a
            d.polygon((x - a, y - 8 + k, x - a + 5 - 2 * k, y - 8 + k, x - a + 5 - 2 * k, y + 34, x - 16, y + 46 + k, x + 16, y + 46 + k, x + a - 5 + 2 * k, y + 34, x + a - 5 + 2 * k, y - 8 + k, x + a, y - 8 + k, x + a, y + 38 - k, x + 20, y + 53 - k, x - 20, y + 53 - k, x - a, y + 38 - k), fill=c)
        B(d, x - 31, y - 6, x - 30, y + 36, "#8a9aa4")
        pill(25, 43, "#07090e"); pill(24, 42, "#56687a"); pill(22, 41, "#8a9aa4", -2)
        pill(20, 38, "#1b2733")
        for j in range(y - 33, y + 34, 5):                                           # the grille
            h = math.sqrt(max(0, 1 - (max(0, abs(j - y) - 18) / 20) ** 2))
            w = int(19 * h)
            B(d, x - w, j, x + w, j + 1, "#56687a"); B(d, x - w, j, x - w + int(13 * h), j + 1, "#c6d0d4"); B(d, x + w - int(8 * h), j, x + w, j + 1, "#33475a")
        B(d, x - 24, y - 3, x + 24, y + 5, "#07090e"); B(d, x - 24, y - 2, x + 24, y + 4, "#56687a"); B(d, x - 24, y - 2, x - 4, y + 4, "#c6d0d4"); B(d, x - 24, y + 4, x + 24, y + 4, "#33475a")
        B(d, x - 31, y - 1, x - 25, y + 3, "#c6d0d4"); B(d, x + 25, y - 1, x + 31, y + 3, "#33475a")

    def draw(self, t, n, loud, talk, turn, v):
        """v: frames since the steps outside began, or less than 0"""
        im = self.wall.copy()
        d = ImageDraw.Draw(im)
        x0, y0, x1, y1 = self.pane
        for a, b, c in ((0, 40, P.COLD[3]), (7, 31, P.COLD[4]), (13, 22, P.COLD[5])):    # light in the corridor behind it
            B(d, x0 + a, y0, x0 + b, y1, c)
        if v >= 5:                                                                   # steps, and then a head stays behind the glass of the door
            P.watcher(d, x1 + 26 - min(45, (v - 5) * 3), y1, .86, int(v < 24), y0, x0, x1)
        pull = (0, 0, 12, 26, 32, 48, 62, 66, 78)[max(0, min(8, (v - 6) // 2))] if v >= 6 else 0        # Miya hears them and draws the curtain, in three pulls, to a slit; the voice goes on
        self.booth.draw(im, t, True, (0, talk), breath(t), self.booth.curtain + pull)
        P.put(im, self.table[pull > 40])
        P.put(im, self.mic)
        d = ImageDraw.Draw(im)
        x, y = 326, 92
        P.recorder(d, x, y, 1.0, turn, 0)
        P.rec(d, x + 110, y - 11, n % 24 < 16, 4)
        B(d, x + 11, y - 22, x + 97, y - 1, "#07090e")                                # the level: ten lamps
        B(d, x + 12, y - 21, x + 96, y - 2, "#1b2733")
        B(d, x + 12, y - 21, x + 96, y - 21, "#56687a")
        for i in range(10):
            on = P.RED[2] if i > 7 else "#f2b85a" if i > 5 else "#7fc49a"
            B(d, x + 17 + i * 8, y - 16, x + 21 + i * 8, y - 7, on if i < round(loud * 10) else "#2c3b4c")
        return im


# ---------------------------------------------------------------------------------------------- 6: the screen
class Screen:
    X0, Y0, X1, Y1 = 150, 16, 456, 176
    ROWS = (("SCP FOUNDATION WIKI", 19, 11, 4, 2, "#1b2130", 34), ("SCP-WIKI.WIKIDOT.COM", 14, 9, 3, 2, "#1b2130", 66), ("CC BY-SA 3.0", 19, 11, 4, 2, "#8a241f", 99), ("UNOFFICIAL FICTION", 13, 8, 3, 2, "#5a4a34", 136))

    def __init__(self):
        x0, y0, x1, y1 = self.X0, self.Y0, self.X1, self.Y1
        wall, _ = P.bricks(P.W, P.H, y0=6, seed=21, colors=("#1f2a42", "#151d2f", "#263350", "#33446a"))    # the screen lights the wall
        d = floor_and_foot(wall, 206, (310, 226, 190, 30))
        for q, c in (((x0 - 8, y0 - 10, x1 + 8, y0 - 4), "#07090e"), ((x0 - 7, y0 - 9, x1 + 7, y0 - 5), "#33475a"), ((x0 - 7, y0 - 9, x1 + 7, y0 - 9), "#6a84a4"), ((x0 - 4, y0 - 4, x1 + 4, y1 + 4), "#07090e"),
                     ((x0, y0, x1, y1), "#f2e6c4"), ((x0, y1 + 5, x1, y1 + 7), "#33475a"), ((303, y1 + 8, 304, y1 + 14), "#33475a")):
            B(d, *q, c)
        self.slides = [self.story(wall.copy())]                                       # first a picture: that is all it is
        for show in ((), (3, 0), (3, 0, 1), (3, 0, 1, 2)):
            im = wall.copy()
            q = ImageDraw.Draw(im)
            if 0 in show:
                B(q, 192, 127, 416, 127, "#c9b488")
            for i in show:
                t, h, w, s, g, c, y = self.ROWS[i]
                m = signs.word(t, h, w, s, g)
                P.stamp(im, m, 304 - m.shape[1] // 2, y, c)
            if not show:                                                             # a slide of its own, large
                for y, t in ((56, "UNOFFICIAL"), (94, "FICTION")):
                    m = signs.word(t, 27, 15, 5, 3)
                    P.stamp(im, m, 304 - m.shape[1] // 2, y, "#1b2130")
            self.slides.append(im)

    def story(self, im):
        """a slide: the tower, the moon and what looks over the wood"""
        x0, y0, x1, y1 = self.X0, self.Y0, self.X1, self.Y1
        d = ImageDraw.Draw(im)
        B(d, x0 + 8, y0 + 8, x1 - 8, y1 - 8, "#16303f")
        d.ellipse((322, 34, 372, 84), fill="#efe4c8")
        d.polygon((x0 + 8, 132, 200, 118, 262, 126, 330, 112, 400, 124, x1 - 8, 116, x1 - 8, y1 - 8, x0 + 8, y1 - 8), fill="#0d1a26")
        for a, b in (((334, 168), (336, 64)), ((358, 168), (356, 64))):                 # two long legs, a small bent head
            d.line((*a, *b), fill="#0b0d12", width=4)
        d.polygon((330, 78, 334, 58, 342, 50, 352, 50, 360, 58, 363, 80, 356, 92, 337, 92), fill="#0b0d12")
        d.polygon((340, 52, 334, 44, 336, 36, 343, 34, 349, 38, 350, 50), fill="#0b0d12")
        d.line((332, 74, 316, 108, 318, 146), fill="#0b0d12", width=3); d.line((361, 74, 378, 108, 375, 146), fill="#0b0d12", width=3)
        for i, x in enumerate(range(x0 + 10, x1 - 12, 11)):                            # the wood in front
            h = (26, 34, 22, 38, 30, 24, 36)[i * 3 % 7]
            B(d, x, y1 - 12, min(x1 - 8, x + 11), y1 - 8, "#08101a")
            for j in range(3):
                w = 4 + j * 2
                y = y1 - 9 - h + j * h // 3
                d.polygon((x + 4, y, max(x0 + 8, x + 4 - w), y + h // 3 + 3, min(x1 - 8, x + 4 + w), y + h // 3 + 3), fill="#08101a")
        B(d, x0, y1 - 7, x1, y1, "#f2e6c4")
        return im

    def draw(self, t, n, state, u, look, under=-1):
        """state: the slide; u: frames since it came; under: frames since they speak of the licence"""
        x0, y0, x1, y1 = self.X0, self.Y0, self.X1, self.Y1
        im = self.slides[state].copy()
        if state in (1, 2) and u < 5:                                           # the next slide pushes the last one out, upward: the light never goes
            w, h = x1 - x0 + 1, y1 - y0 + 1
            dy = round(h * (.74, .42, .18, .06, .02)[u])
            both = Image.new("RGBA", (w, 2 * h + 5), P.rgb("#c9b488") + (255,))
            both.paste(self.slides[state - 1].crop((x0, y0, x1 + 1, y1 + 1)), (0, 0))
            both.paste(im.crop((x0, y0, x1 + 1, y1 + 1)), (0, h + 5))
            im.paste(both.crop((0, h + 5 - dy, w, 2 * h + 5 - dy)), (x0, y0))
        d = ImageDraw.Draw(im)
        for i, c in enumerate(("#d3c193", "#d3c193", "#b9a675")):                      # dust on the glass: a hair and a few specks that hop
            k = n // 5 * 7 + i * 31
            x, y = x0 + 14 + k * 37 % (x1 - x0 - 28), y0 + 4 + k * 53 % 12 + (i == 2) * 136
            B(d, x, y, x + (1, 0, 5)[i], y + (1, 4, 0)[i], c)
        if state == 4 and under > 0:                                                      # a red line under the licence, drawn while they speak of it
            B(d, 236, 121, min(372, 236 + under * 7), 122, "#8a241f")
        me, _ = P.layer()                                                            # Miya from behind, in the dark before the screen, its light along one side
        P.miya(me, 72, 100, 1.30, look, breath(t), collar=None)
        a = np.asarray(me).copy()
        on = a[..., 3] > 0
        edge = on & ~P.flat.moved(on, -1, 0) & (np.mgrid[0:P.H, 0:P.W][1] > 72)
        a[edge] = P.rgb("#8fa6b4") + (255,)
        P.put(im, Image.fromarray(a))
        return im


def scene(plan):
    k, loud = plan["k"], plan["loud"]
    room, saw, told, read, tape, screen = Wide(), Saw(), Told(), Read(), Tape(), Screen()
    black = Image.new("RGBA", (P.W, P.H), (5, 6, 9, 255))
    turn = lambda n: (n - k["on"]) * .11  # noqa: E731
    talk = lambda n: -int(loud[n - n % 2] > .34)  # noqa: E731

    def frame(n):
        t = n / FPS
        if n < k["on"]:
            return black
        if n < k["saw"]:
            passing = k["on"] + 40 <= n < k["on"] + 52                              # somebody goes by at the end of the corridor
            return room.draw(t, (0, talk(n)), breath(t), turn(n), n, n >= k["title"], int(passing))
        if n < k["told"]:
            return saw.draw(n - k["saw"])
        if n < k["read"]:
            return told.draw(n - k["told"], loud[n])
        if n < k["tape"]:
            return read.draw(n - k["read"], n - (k["tape"] - 22))
        if n < k["screen"]:
            return tape.draw(t, n, max(loud[n], loud[n - 1] * .7), talk(n), turn(n), n - k["turn"])
        if n < k["back"]:
            state, since = (0, k["screen"]) if n < k["screen"] + 24 else (1, k["screen"] + 24) if n < k["wiki"] else (2, k["wiki"]) if n < k["site"] else (3, k["site"]) if n < k["licence"] else (4, k["licence"])
            q = loud[n - n % 2]                                                      # the head goes with the words, and wanders a little
            return screen.draw(t, n, state, n - since, ((2 if n < k["look"] else 0) + round(1.5 * math.sin(t * 1.9)), -2 if q > .34 else -int(q > .12)), n - k["under"])
        if n < k["off"]:
            return room.draw(t, (0, talk(n)), breath(t), turn(n), n, True, 0)
        return room.draw(t, (0, 0), breath(t), turn(n), n, False, 2)                   # the light is out; the tape runs on
    return frame


if __name__ == "__main__":
    P.main("intro")
