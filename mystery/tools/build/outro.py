#!/usr/bin/env python3
"""The fixed outro, 21 s: brand/outro/outro.{mp4, wav, json, png}. render.py puts it after every film.
usage: outro.py [--voice | --mix | --frames DIR n ...]      (see pixel_intro_outro.py)
Spec: qa/study/INTRO_OUTRO.md 8. The room of the intro from the front: Miya behind the lit window, a black outline. They say good night, draw the curtain
and put out the light; nobody sees them go (owner, 2027-01-02: hidden, telling). The two shelves of tapes and the clock are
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


def shelf(d, slot, seed):
    """tapes on three boards, dark and even: nothing looks out of this room, nobody knows where it is"""
    x0, y0, x1, y1 = slot
    P.box(d, x0 - 5, y0 - 5, x1 + 5, y1 + 5, "#07090e"); P.box(d, x0 - 4, y0 - 4, x1 + 4, y1 + 4, P.WOOD[1]); P.box(d, x0 - 4, y0 - 4, x1 + 4, y0 - 4, P.WOOD[2])
    P.box(d, x0, y0, x1, y1, "#0b0d13")
    rng = random.Random(seed)
    for y in (y0 + 27, y0 + 57, y1):
        x = x0 + 3
        while x < x1 - 8:
            if rng.random() < .10:                                               # a gap; the next box leans into it
                n, h = rng.choice((9, 14)), 21
                d.polygon((x + n - 7, y - h, x + n - 2, y - h - 1, x + n + 4, y - 1, x + n - 1, y - 1), fill="#1c2432")
                x += n + 6
                continue
            w, h = rng.choice((6, 7, 7, 8)), rng.choice((21, 22, 22, 24))
            a, b = rng.choice((("#1a2436", "#24324a"), ("#1a2436", "#24324a"), ("#2a1d16", "#3a281c"), ("#172a26", "#21392f")))
            w = min(w, x1 - 2 - x)
            P.box(d, x, y - h, x + w - 1, y - 1, a); P.box(d, x, y - h, x, y - 1, b); P.box(d, x + 2, y - h + 5, x + w - 2, y - h + 10, "#54503f")
            x += w + 1
        P.box(d, x0, y, x1, y + 2, P.WOOD[1]); P.box(d, x0, y, x1, y, P.WOOD[2])
    P.box(d, x0, y1 + 1, x1, y1 + 4, P.WOOD[1])
    P.box(d, (x0 + x1) // 2 - 1, y0, (x0 + x1) // 2 + 1, y1, P.WOOD[1])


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
    shelf(d, SLOTS["film_left"], 2)
    shelf(d, SLOTS["playlist_right"], 9)
    for x in (38, 76):
        P.box(d, x - 1, 199, x + 35, 247, "#07090e"); P.box(d, x, 200, x + 34, 246, "#1c2735"); P.box(d, x, 200, x + 34, 201, "#3a4a5c"); P.box(d, x + 32, 202, x + 34, 246, "#33475a")
        for y in (205, 219, 233):
            P.box(d, x + 3, y, x + 29, y + 11, "#16202c"); P.box(d, x + 3, y, x + 29, y, "#2c3b4c"); P.box(d, x + 12, y + 4, x + 20, y + 5, "#6a788c")
    return wall


def scene(plan):
    k, loud = plan["k"], plan["loud"]
    rooms = [room_front(q) for q in (0, .45, .72, 1)]
    desk = P.table(CX + 4, EDGE, 58)
    booth = P.Booth((P.W, P.H), PANE, CX - 3, 108, 128, .52, 15, (271, 150), hw=17, slope=.44, lamp_=False, sill=9)
    seats = []
    for rim in (None, "#341d12", "#5a3519", "#8a5428"):                           # its edge has no light but that of the window: it goes with it
        im, d = P.layer()
        P.chair(d, 334, 192, .62, ("#07080c", "#0b0d13", "#1a1512" if rim else "#0b0d13"), rim=rim)
        seats.append(im)
    rooms[0] = P.dim(rooms[0], .72)                                              # and when it is gone, the whole room is a step darker
    black = Image.new("RGBA", (P.W, P.H), (5, 6, 9, 255))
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
        face, q = P.layer()
        clock(q, int(t) + 31)
        P.put(im, face if light else P.dim(face, .72))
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
        P.put(im, seats[light])
        return P.dim(im, min(1, .28 + .144 * ((n - k["on"]) // 2)))
    return frame


if __name__ == "__main__":
    P.main("outro")
