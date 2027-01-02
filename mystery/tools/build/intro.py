#!/usr/bin/env python3
"""The fixed intro, as long as its words, 28 s at most: brand/intro/intro.{mp4, wav, json, png}. render.py puts it after a paragraph of every film.
usage: intro.py [--voice | --mix | --frames DIR n ...]      (see pixel_intro_outro.py)
Seven pictures, hard cuts: the room, Miya behind the lit window; three short looks at what is told (a corridor, a call from a booth, a page);
the microphone and the tape while somebody passes the door; the screen with source and licence; the room again, the light behind the window goes out.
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
    k = dict(on=f(HIT), title=f(TITLE), saw=f(starts[1] - .08), told=f(starts[2] - .08), read=f(half[2] - .04), tape=f(starts[3] - .10), turn=f(starts[5] - .10), screen=f(starts[6] - .12), wiki=f(starts[7] - .04), site=f(starts[7] + .42 * sec[7]),
             licence=f(half[7]), look=f(starts[8]), back=f(starts[9] - .12), off=f(at + .06), end=min(f(LONGEST), f(at + TAIL)))
    t = {n: v / FPS for n, v in k.items()}
    cues = [(t["on"], "two_hit", -6.5, 0, 0), (t["saw"] + .5, "breaker_down", -25, .3, 0), (t["told"] + .05, "phone_ringback", -33, .2, 0), (t["read"] + .05, "paper_slide", -25, -.1, 0),
            (t["turn"] + .05, "step_concrete", -23, .2, 0), (t["turn"] + .48, "step_concrete", -22, .1, 1), (t["turn"] + .9, "step_concrete", -22, .05, 2),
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
        self.seat, d = P.layer()
        P.chair(d, 244, 194, .62, ("#07080c", "#0b0d13", "#1a1512"), rim="#8a5428", cold="#285062")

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
        P.put(im, self.seat)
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

    def draw(self, u, n):
        k = 0 if u < 9 else 1 if u < 18 else 2 if u < 28 else 3
        im = self.steps[min(k, 2) if k < 3 else 3].copy()
        d = ImageDraw.Draw(im)
        near = (0, 0, 7, 20 + max(0, u - 28) // 2 * 2)[k]                                                # with each lamp it is a little nearer
        x, foot, h = 240 + (0, 1)[u // 5 % 2] * (k < 3), 166 + near, 88 + near * 2
        s = h / 88
        q = lambda *p: d.polygon([(x + round(a * s), foot - round(b * s)) for a, b in p], fill="#05070b")  # noqa: E731
        q((-3, 74), (-5, 80), (-4, 87), (0, 89), (4, 87), (5, 80), (3, 74))           # a small head, bent
        q((-3, 77), (3, 77), (10, 71), (8, 40), (6, 0), (2, 0), (1, 34), (-1, 34), (-2, 0), (-6, 0), (-8, 40), (-10, 71))
        q((-9, 72), (-14, 60), (-15, 24), (-17, 8), (-14, 8), (-12, 24), (-10, 56)); q((9, 72), (14, 60), (15, 24), (18, 6), (14, 8), (12, 24), (10, 56))   # arms down to the knees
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
        b, c = int(u % 13 < 5), "#0b0d12"
        q = lambda *p, c=c, head=1: d.polygon([(214 + a, h + b * head) for a, h in p], fill=c)  # noqa: E731
        q((-28, 186), (-30, 140), (-26, 120), (-12, 110), (10, 109), (21, 116), (28, 132), (28, 186), head=0)      # a coat with its collar up
        q((-14, 113), (-15, 100), (-4, 96), (8, 98), (11, 112), head=0)
        q((-11, 104), (-15, 90), (-14, 76), (-8, 68), (4, 66), (12, 72), (14, 82), (20, 90), (15, 92), (15, 98), (9, 103), (2, 106))      # a head from the side: brow, nose, chin
        q((-16, 80), (-15, 68), (-8, 61), (4, 60), (12, 65), (15, 76), (15, 79))                   # a woollen cap
        q((20, 134), (33, 132), (34, 123), (20, 99), (12, 97), (6, 103), (18, 119))                # the arm, bent up to the cheek
        q((-9, 83), (-5, 81), (1, 85), (11, 97), (15, 99), (16, 104), (10, 107), (5, 103), (6, 100), (-2, 91), (-7, 91), c="#6e3616")      # the receiver
        q((-6, 83), (1, 87), (11, 98), c="#b8702c")
        for i in range(21):                                                          # its cord
            x, y = 229 + i * 2, 107 + b * (i < 8) + i % 2 + round(20 * math.sin(i / 20 * math.pi) + i * 1.05)
            B(d, x, y, x + 1, y + 1, "#3a1c10")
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
    """a page in a dark room, the round light of a small lamp goes along its lines; then a shadow falls on it"""
    X0, Y0, X1, Y1 = 92, -8, 388, 300

    def __init__(self):
        x0, y0, x1, y1 = self.X0, self.Y0, self.X1, self.Y1
        self.both = []
        for lit in (0, 1):
            paper, line, black, low, red = (("#232a38", "#161b27", "#07090e", "#1b2130", "#3a1a22"), ("#f2e6c4", "#9a8a66", "#15110f", "#d9c696", "#c8372d"))[lit]
            im = P.desk(0, (240, 110, 900, 900) if lit else (240, 2000, 1, 1), vx=240, vy=-120, seed=12, edge=False, step=52)
            d = ImageDraw.Draw(im)
            B(d, x0 + 5, y0, x1 + 7, y1, "#0b0705"); B(d, x0, y0, x1, y1, paper); B(d, x1 - 2, y0, x1, y1, low)
            w = signs.word("INCIDENT REPORT", 15, 9, 3, 2)
            P.stamp(im, w, x0 + 22, 20, black)
            B(d, x0 + 22, 42, x1 - 22, 43, line)
            rng = P.random.Random(5)
            for i, y in enumerate(range(56, 236, 14)):                                 # typed lines, and what somebody struck out
                x = x0 + 22
                end = x1 - 22 - (90 if i % 5 == 4 else rng.randrange(0, 30))
                while x < end:
                    n = min(rng.randrange(10, 34), end - x)
                    if n < 5:
                        break
                    if (i * 7 + x // 9) % 5 == 0:
                        B(d, x, y - 2, x + n + 6, y + 6, black); n += 6
                    else:
                        B(d, x, y + 1, x + n, y + 3, line)
                    x += n + 5
            s = signs.word("DO NOT COPY", 13, 8, 3, 2)                                  # stamped across
            X, Y = x1 - s.shape[1] - 34, 156
            B(d, X - 9, Y - 9, X + s.shape[1] + 8, Y + 21, paper)
            for a, b in ((7, red), (5, paper)):
                B(d, X - a, Y - a, X + s.shape[1] - 1 + a, Y + 12 + a, b)
            P.stamp(im, s, X, Y, red)
            self.both.append(np.asarray(im))

    def draw(self, u, late):
        yy, xx = np.mgrid[0:P.H, 0:P.W]
        cx, cy = 158 + u * 2.9, 72 + u * 1.5 + 5 * math.sin(u * .2)
        m = (xx - round(cx)) ** 2 + ((yy - round(cy)) * 1.15) ** 2 < 70 ** 2
        a = np.where(m[..., None], self.both[1], self.both[0]).astype("uint8")
        im = Image.fromarray(a)
        if late > 0:                                                                 # somebody stands behind the reader
            q, x = ImageDraw.Draw(im), 462 - min(late, 9) * 9 - late // 4
            at = lambda p: [(x + round(a), round(b)) for a, b in p]  # noqa: E731
            q.polygon(at(P.flat.rounded("-92,290 -88,222 -74,188 -40,170 -18,164 18,164 40,170 74,188 88,222 92,290")), fill="#07090e")
            q.polygon(at(P.flat.rounded("-22,172 -25,148 -36,126 -38,98 -34,82 34,82 38,98 36,126 25,148 22,172")), fill="#07090e")
            q.polygon(at(P.flat.rounded("-47,92 -38,86 -40,72 -50,62 -42,48 0,40 42,48 50,62 40,72 38,86 47,92 0,97")), fill="#07090e")      # a peaked cap
        return im


# ---------------------------------------------------------------------------------------------- 5: the microphone, the tape, the door
class Tape:
    CX, LY = 104, 12

    def __init__(self):
        wall, joints = brick_wall(9)
        wall = P.cone(wall, joints, self.CX, self.LY, 190, hw=28, slope=.52)
        d = ImageDraw.Draw(wall)
        P.lamp(d, self.CX, self.LY)
        x0, y0, x1, y1 = self.DOOR = (238, 46, 300, 190)
        P.door_frame(d, x0, y0, x1, y1)
        B(d, x0, y0, x1, y1, "#1c2735"); B(d, x0, y0, x0 + 1, y1, "#2c3b4c"); B(d, x0, y0, x1, y0, "#2c3b4c")
        self.pane = (x0 + 11, y0 + 12, x1 - 11, y0 + 68)
        B(d, self.pane[0] - 2, self.pane[1] - 2, self.pane[2] + 2, self.pane[3] + 2, "#07090e")
        B(d, x0 + 11, y0 + 80, x1 - 11, y1, "#16202c"); B(d, x0 + 11, y0 + 80, x1 - 11, y0 + 80, "#0b0f19")
        B(d, x1 - 7, y0 + 76, x1 - 4, y0 + 84, "#c49c58"); B(d, x1 - 12, y0 + 78, x1 - 5, y0 + 79, "#f0d08a")
        self.wall = wall
        self.dust = P.Dust(10, self.CX, self.LY, 150, 28, .5, 8)
        self.table = P.desk(178, (250, 200, 250, 60), vx=260, vy=70, seed=8)
        d = ImageDraw.Draw(self.table)                                              # a card in front of it all
        d.polygon((28, 200, 158, 200, 150, 234, 16, 234), fill=P.WOOD[0])
        d.polygon((24, 196, 156, 196, 147, 230, 12, 230), fill="#ecd6a0")
        d.line((12, 230, 147, 230), fill="#c9a866", width=2)
        d.line((24, 196, 156, 196), fill="#fbf0d2")
        P.stamp(self.table, signs.word("VOICE: AI", 18, 10, 3, 2), 41, 204, "#1b2130")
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
        if v >= 0:                                                                   # steps, and then a head stays behind the glass of the door
            P.watcher(d, x1 + 26 - min(45, v * 3), y1, 1.0, int(v < 19), y0, x0, x1)
        self.dust.draw(im, t)
        hide = (0, 2, 5, 9, 13, 16, 18, 19, 20)[max(0, min(8, (v - 12) // 2))] if v >= 12 else 0    # Miya sinks into the dark and goes on, lower
        P.miya(im, self.CX, 50, 1.12, (0, talk), hide + breath(t))
        P.put(im, self.table)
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

    def draw(self, t, n, state, u, look):
        """state: the slide; u: frames since it came"""
        x0, y0, x1, y1 = self.X0, self.Y0, self.X1, self.Y1
        im = self.slides[state].copy()
        if state < 3 and u < 3:                                                 # a slide drops in
            box_ = (x0, y0, x1 + 1, y1 + 1)
            part = im.crop(box_)
            d = ImageDraw.Draw(im)
            B(d, x0, y0, x1, y1, "#2a3040" if u == 0 else "#f2e6c4")
            if u:
                dy = (0, 18, 6)[u]
                im.paste(part.crop((0, 0, x1 - x0 + 1, y1 - y0 + 1 - dy)), (x0, y0 + dy))
        d = ImageDraw.Draw(im)
        for i, c in enumerate(("#d3c193", "#d3c193", "#b9a675")):                      # dust on the glass: a hair and a few specks that hop
            k = n // 5 * 7 + i * 31
            x, y = x0 + 14 + k * 37 % (x1 - x0 - 28), y0 + 4 + k * 53 % 12 + (i == 2) * 136
            B(d, x, y, x + (1, 0, 5)[i], y + (1, 4, 0)[i], c)
        if state == 4 and u > 6:                                                      # a red line under the licence, drawn while they speak of it
            B(d, 236, 121, min(372, 236 + (u - 6) * 7), 122, "#8a241f")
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
            return saw.draw(n - k["saw"], n)
        if n < k["read"]:
            return told.draw(n - k["told"], loud[n])
        if n < k["tape"]:
            return read.draw(n - k["read"], n - (k["tape"] - 14))
        if n < k["screen"]:
            return tape.draw(t, n, max(loud[n], loud[n - 1] * .7), talk(n), turn(n), n - k["turn"])
        if n < k["back"]:
            state, since = (0, k["screen"]) if n < k["screen"] + 24 else (1, k["screen"] + 24) if n < k["wiki"] else (2, k["wiki"]) if n < k["site"] else (3, k["site"]) if n < k["licence"] else (4, k["licence"])
            return screen.draw(t, n, state, n - since, (2 if n < k["look"] else 0, talk(n)))
        if n < k["off"]:
            return room.draw(t, (0, talk(n)), breath(t), turn(n), n, True, 0)
        return room.draw(t, (0, 0), breath(t), turn(n), n, False, 2)                   # the light is out; the tape runs on
    return frame


if __name__ == "__main__":
    P.main("intro")
