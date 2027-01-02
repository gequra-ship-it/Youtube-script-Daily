#!/usr/bin/env python3
"""The fixed outro, 21 s: brand/outro/outro.{mp4, wav, json, png}. render.py puts it after every film.
usage: outro.py [--voice | --mix | --frames DIR n ...]      (see pixel_intro_outro.py)
Spec: qa/study/INTRO_OUTRO.md 8. The room of the intro from the front: Miya behind the lit window, a black outline. They say good night, draw the curtain
and put out the light; nobody sees them go (owner, 2027-01-02: hidden, telling). The two windows and the clock are
the places of YouTube's end screen elements (SLOTS, dots; outro.json has them in per cent); nothing that matters lies under them."""
import math
import random

from PIL import Image, ImageDraw

import pixel_intro_outro as P

NAME, POSTER, FPS, FRAMES = "outro", 130, P.FPS, 504
LINES = ["That's it for tonight.", "If you're still awake, there's another one on the left.", "Subscribe if you want the rest.", "Goodnight."]
STARTS = (1.5, 4.3, 8.6, 12.2)
SLOTS = {"film_left": (24, 88, 179, 175), "playlist_right": (301, 88, 456, 175), "subscribe": (203, 36, 277, 110)}   # first and last dot
CX, FLOOR, EDGE = 240, 190, 194                                                    # middle, foot of the back wall, far edge of the table
PANE = (198, 120, 282, 178)                                                        # the lit window between them


def plan(takes):
    sec, starts = [len(x) / P.RATE for x in takes], list(STARTS)
    for i in range(1, 4):                                                        # a slower voice pushes the next line back, never into it
        starts[i] = max(starts[i], starts[i - 1] + sec[i - 1] + .7)
    f = lambda t: round(t * FPS)  # noqa: E731
    bye = starts[3] + sec[3]
    stop = max(330, f(bye) + 14)
    k = dict(on=12, turn=f(starts[1] + sec[1] * .82), back=f(starts[2]) - 6, bye=f(bye), stop=stop, close=stop + 16, out=stop + 66, creep=476, end=FRAMES)
    if k["out"] > 462 or bye > 15.5:
        raise SystemExit(f"the voice is too slow for 21 s: Goodnight ends at {bye:.1f} s")
    t = {n: v / FPS for n, v in k.items()}
    cues = [(t["on"], "lamp_switch", -22, 0, 0), (t["on"] + .3, "tape_start", -27, .1, 0), (t["stop"], "tape_stop", -21, .1, 0),
            (t["close"], "cloth", -25, -.05, 0), (t["close"] + .7, "cloth", -27, .05, 1), (t["out"], "lamp_switch", -19, 0, 1)]
    cues += [(t["out"] + s, "step_wood", -33 - i * 2.5, .1, 20 + i) for i, s in enumerate((.9, 1.6, 2.35))]      # far behind the wall
    n = FRAMES * P.RATE // FPS
    low = P.room(n, 31)
    beds = [(low, P.curve(n, [(0, -58), (1, -40), (2, -36), (17, -36), (19, -39), (20.7, -66), (21, -80)])),
            (pad(n), P.curve(n, [(0, -80), (1, -60), (3.5, -37), (16, -37), (19, -41), (20.7, -70), (21, -90)])),
            (P.hiss(n, 5, 900, 5200), P.curve(n, [(0, -90), (t["on"] + .3, -90), (t["on"] + .8, -52), (t["stop"], -52), (t["stop"] + .08, -90), (21, -90)]))]
    return dict(frames=FRAMES, starts=starts, captions=[(a, a + s, line) for a, s, line in zip(starts, sec, LINES)], cues=cues, beds=beds, k=k, loud=P.loudness(takes, starts, FRAMES),
                json={"end_screen": {"seconds": 20, "percent_x_y_w": {n: [round(a / 4.8, 1), round(b / 2.7, 1), round((c - a + 1) / 4.8, 1)] for n, (a, b, c, _) in SLOTS.items()}}})


def pad(n):
    """two low notes that breathe: a night, no melody"""
    import numpy as np
    t = np.arange(n) / P.RATE
    x = sum(a * np.sin(2 * np.pi * f * t + p) * (1 + .5 * np.sin(2 * np.pi * r * t + p)) for f, a, r, p in ((73.4, 1, .07, 0), (110, .6, .05, 2), (110.4, .5, .05, 1), (146.8, .22, .09, 4)))
    return x / np.sqrt((x ** 2).mean())


def clock(d, hand):
    x0, y0, x1, y1 = SLOTS["subscribe"]
    c, r = ((x0 + x1) // 2, (y0 + y1) // 2), (x1 - x0) // 2
    E = lambda q, f, dx=0, dy=0: d.ellipse((c[0] - q + dx, c[1] - q + dy, c[0] + q + dx, c[1] + q + dy), fill=f)  # noqa: E731
    E(r, "#07090e"); E(r - 1, "#33281f"); E(r - 2, "#5a4632"); E(r - 5, "#1e1714"); E(r - 6, "#d8c290"); E(r - 7, "#efdcae", 0, 1)
    for i in range(12):
        a = i * math.pi / 6
        u, v = math.sin(a), -math.cos(a)
        q = 5 if i % 3 == 0 else 2
        d.line((round(c[0] + u * (r - 10)), round(c[1] + v * (r - 10)), round(c[0] + u * (r - 10 - q)), round(c[1] + v * (r - 10 - q))), fill="#2a1a12", width=2 if i % 3 == 0 else 1)
    for a, q, w in ((math.radians(55), 14, 3), (math.radians(300), 22, 2)):   # ten to two
        d.line((*c, round(c[0] + math.sin(a) * q), round(c[1] - math.cos(a) * q)), fill="#15110f", width=w)
    a = math.radians(hand * 6)
    d.line((*c, round(c[0] + math.sin(a) * 24), round(c[1] - math.cos(a) * 24)), fill=P.RED[2], width=1)
    E(2, "#15110f")


def night(d, slot, which):
    """a window of the room: outside, low buildings of the site against the night; a mast with one red lamp on the left, one lit window far off on the right"""
    x0, y0, x1, y1 = slot
    P.pane(d, x0, y0, x1, y1)
    far, near = "#12222f", "#0c151f"
    sky = ((0, 62, 30, 50), (30, 62, 74, 58), (74, 62, 104, 44), (104, 62, 156, 56)) if which == 0 else ((0, 62, 42, 54), (42, 62, 66, 40), (66, 62, 120, 57), (120, 62, 156, 46))
    for a, _, b, t in sky:
        P.box(d, x0 + a, y0 + t, min(x1, x0 + b), y1, far)
    P.box(d, x0, y0 + 68, x1, y1, near)
    for a in range(0, 156, 12):
        P.box(d, x0 + a, y0 + 61, x0 + a, y0 + 68, near)                          # a fence
    P.box(d, x0, y0 + 63, x1, y0 + 63, near)
    if which == 0:
        m = x0 + 118
        for j in range(44):
            w = 1 + j // 12
            d.point((m - w, y0 + 14 + j), fill=near); d.point((m + w, y0 + 14 + j), fill=near)
            if j % 8 == 0:
                d.line((m - w, y0 + 14 + j, m + w, y0 + 14 + j), fill=near)
        d.line((m, y0 + 6, m, y0 + 14), fill=near)
    else:
        P.box(d, x0 + 50, y0 + 47, x0 + 54, y0 + 51, P.LIT[1]); P.box(d, x0 + 52, y0 + 47, x0 + 52, y0 + 51, far)
    P.box(d, (x0 + x1) // 2 - 1, y0, (x0 + x1) // 2 + 1, y1, "#1c222b")
    P.box(d, x0 - 1, y1 + 1, x1 + 1, y1 + 3, "#39434f"); P.box(d, x0 - 8, y1 + 7, x1 + 8, y1 + 9, "#4b5866"); P.box(d, x0 - 8, y1 + 10, x1 + 8, y1 + 10, "#07090e")


def room_front(light):
    """light: how much of the window's light falls on the boards, 0 to 1"""
    wall, _ = P.bricks(P.W, P.H, y0=6, seed=14, bh=14, bw=34)
    d = ImageDraw.Draw(wall)
    P.box(d, 0, 0, P.W, 5, "#07090e"); P.box(d, 0, 6, P.W, 6, "#182033")
    floor = P.desk(FLOOR, (CX, FLOOR + 28 * light, 138 * light, 36 * light) if light else (CX, 900, 10, 10), vx=CX, vy=120, step=46, seed=3, edge=False)
    wall.paste(floor, (0, 0), floor)
    d = ImageDraw.Draw(wall)
    P.box(d, 0, FLOOR - 7, P.W, FLOOR - 1, "#0b0f19"); P.box(d, 0, FLOOR - 7, P.W, FLOOR - 7, "#222d44")
    P.box(d, 0, FLOOR, P.W, FLOOR, "#0a0709")
    for i, n in enumerate(("film_left", "playlist_right")):
        night(d, SLOTS[n], i)
    for x in (38, 76):
        P.box(d, x - 1, 199, x + 35, 247, "#07090e"); P.box(d, x, 200, x + 34, 246, "#1c2735"); P.box(d, x, 200, x + 34, 201, "#3a4a5c"); P.box(d, x + 32, 202, x + 34, 246, "#33475a")
        for y in (205, 219, 233):
            P.box(d, x + 3, y, x + 29, y + 11, "#16202c"); P.box(d, x + 3, y, x + 29, y, "#2c3b4c"); P.box(d, x + 12, y + 4, x + 20, y + 5, "#6a788c")
    return wall


def scene(plan):
    k, loud = plan["k"], plan["loud"]
    rooms = [room_front(q) for q in (0, .45, .72, 1)]
    desk = P.table(CX + 4, EDGE, 58)
    booth = P.Booth((P.W, P.H), PANE, CX - 3, 108, 128, .52, 15, (271, 150), hw=17, slope=.44, lamp_=False)
    seat, d = P.layer(); P.chair(d, 334, 192, .62, ("#07080c", "#0b0d13", "#1a1512"), rim="#8a5428", cold="#16303f")
    black = Image.new("RGBA", (P.W, P.H), (5, 6, 9, 255))
    rng = random.Random(4)
    snow = {n: [(rng.random(), rng.random(), rng.uniform(4, 8), rng.uniform(0, 6)) for _ in range(16)] for n in ("film_left", "playlist_right")}
    wide = PANE[2] - PANE[0] + 1

    def frame(n):
        if n < k["on"]:
            return black
        t = n / FPS
        on = n < k["out"]
        w = min(wide, 15 + round(max(0, n - k["close"]) * 1.7))                   # Miya draws the curtain, and the light on the floor goes with it
        light = 0 if not on or w > wide - 8 else 1 if w > wide * .74 else 2 if w > wide * .45 else 3
        im = rooms[light].copy()
        d = ImageDraw.Draw(im)
        px = im.load()
        for name, flakes in snow.items():
            x0, y0, x1, y1 = SLOTS[name]
            for a, b, v, ph in flakes:
                x, y = x0 + int((a * 155 + 2.5 * math.sin(t * .6 + ph) + t * 1.5) % 155), y0 + int((b * 87 + t * v) % 87)
                if abs(x - (x0 + x1) // 2) > 2:
                    px[x, y] = P.rgb("#8fb4c4") + (255,)
        m = SLOTS["film_left"][0] + 118
        if t % 4 < 2.2:                                                          # the red lamp of the mast, slow
            P.box(d, m - 1, 88 + 4, m + 1, 88 + 6, P.RED[2])
        clock(d, int(t) + 31)
        talk = -int(loud[n - n % 2] > .34) if n < len(loud) else 0
        look = (-2 if k["turn"] <= n < k["back"] else 0, talk + (2 if k["stop"] - 8 <= n < k["stop"] + 6 else 0))       # toward the film on the left; down to the key
        booth.draw(im, t, on, look, int(math.sin(t * 2 * math.pi / 3.8) > .1), w, someone=on)
        P.put(im, P.dim(desk, (.16, .5, .75, 1)[light]))
        # the recorder: it stops when they stop it. When all is dark the reels go on by a hand's breadth
        turn = (min(n, k["stop"]) - k["on"]) * .11 + max(0, n - k["creep"]) * .045
        tape, q = P.layer()
        P.recorder(q, 257, 173, .255, turn, 0 if n < k["stop"] else None)
        P.put(im, P.dim(tape, (.32, .6, .8, 1)[light]))
        d = ImageDraw.Draw(im)
        P.box(d, 269, 170, 275, 172, "#07090e")
        P.rec(d, 272, 170, n < k["stop"] and n % 24 < 16 or n >= k["creep"])
        P.put(im, seat)
        return P.dim(im, min(1, .28 + .144 * ((n - k["on"]) // 2)))
    return frame


if __name__ == "__main__":
    P.main("outro")
