"""The black shape inside the gold disc, one function a film, named in the spec ("shape").

A sheet is 140 x 140 dots, the disc is the circle of radius 70 round (70, 70); what lies outside of it is cut off. The red band later covers a strip 20 high, from y 114 at the left rim to y 94 at the right.
One black shape (INK) with a few crease lines (CREASE), and nothing else: the gold of the disc may look through as an eye or a window (HOLE).
Hands are built out of bones: see hand()."""
from math import cos, radians, sin

import numpy as np

from dots import Art

INK, CREASE, HOLE = "#0b0d12", "#5d4c31", "#010203"


def sheet(): return Art(None, 140, 140)


def finger(a, x, y, deg, bones, bends, r, nail=0, creases=2, clip=None):
    """one finger from its knuckle (x, y): straight bones, thick at the joints and thinner between them, each turned by its bend. deg: 0 is up, + to the right. Returns the joints."""
    out = [(x, y)]; n = len(bones); R = [r * (1 - .1 * i) for i in range(n)] + [r * (.98 - .13 * n)]; marks = []
    for i, (l, b) in enumerate(zip(bones, bends)):
        deg += b; ux, uy = sin(radians(deg)), -cos(radians(deg)); x1, y1 = x + ux * l, y + uy * l
        a.limb(INK, [(x, y, R[i]), (x + ux * l * .32, y + uy * l * .32, R[i] * .78), (x + ux * l * .7, y + uy * l * .7, R[i + 1] * .8), (x1, y1, R[i + 1])], smooth=False)
        if i: marks.append((x, y, ux, uy, R[i]))
        x, y = x1, y1; out.append((x, y))
    if nail: a.limb(INK, [(x, y, R[-1]), (x + ux * nail * .5, y + uy * nail * .5, R[-1] * .72), (x + ux * nail, y + uy * nail, .2)], smooth=False)
    for x, y, ux, uy, q in marks:
        for k in range(creases):
            d = (k - (creases - 1) / 2) * 3; w = q * .62; cx, cy = x + ux * d, y + uy * d
            a.bow(CREASE, [(cx - uy * -w, cy - ux * w), (cx + ux * 1.2, cy + uy * 1.2), (cx + uy * -w, cy + ux * w)], 1, True)
    return out


def hand(a, palm, fingers, r, nail=0, creases=2):
    """palm: the outline of the back of the hand. fingers: (x, y, deg, bones, bends[, r]), the thumb with two bones and last"""
    a.curve(INK, palm)
    return [finger(a, *f[:5], f[5] if len(f) > 5 else r, nail, creases) for f in fingers]


def tufts(a, line, size, lean=0):
    """long hair along an edge: wedges of uneven length, hanging down and outward"""
    p = [tuple(map(float, q.split(","))) for q in line.split()]
    for (x0, y0), (x1, y1) in zip(p, p[1:]):
        L = max(1, np.hypot(x1 - x0, y1 - y0)); n = max(1, round(L / 6)); nx, ny = (y1 - y0) / L, -(x1 - x0) / L
        for i in range(n):
            t = (i + .5) / n; x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t; s = size * (.7, 1.25, .9, 1.1)[i % 4]; dx, dy = (x1 - x0) / L * 4, (y1 - y0) / L * 4
            a.poly(INK, [(x - dx, y - dy), (x + dx, y + dy), (x + nx * s + lean, y + ny * s + s * .7)])


def knocking_hand():
    a = sheet()
    hand(a, "50,142 47,128 33,106 31,92 44,84 60,80 76,83 90,91 99,104 93,120 86,130 84,142", [
        (37, 93, -15, (28, 17, 12), (0, 8, 7), 5), (52, 86, -6, (33, 21, 13), (0, 5, 5), 5.4), (68, 84, 1, (35, 21, 13), (0, -2, 3), 5.6), (83, 89, 8, (32, 21, 14), (0, -5, -5), 5.2),
        (92, 112, 44, (24, 19, 13), (0, -18, -16), 5.2)], 5.4, 11)
    for x0, y0, x1, y1 in ((56, 122, 50, 114), (66, 122, 64, 113), (76, 122, 79, 114)): a.line(CREASE, [(x0, y0), (x1, y1)], 1, True)
    return a


def canister():
    a = sheet(); a.rect(INK, 54, 0, 76, 30); a.rect(INK, 51, 29, 79, 35); a.line(CREASE, "53,32 77,32")
    def turn(x, y): t = radians(-7); return 65 + x * cos(t) - y * sin(t), 83 + x * sin(t) + y * cos(t)
    def shape(c, p, w=0): q = [turn(x, y) for x, y in p]; a.line(c, q + q[:1] if w > 1 else q, 1, True) if w else a.poly(c, q)
    shape(INK, [(-19, -27), (-17, -29), (17, -29), (19, -27), (19, 27), (17, 29), (-17, 29), (-19, 27)])
    shape(CREASE, [(-18, -24), (18, -24)], 1); shape(CREASE, [(-18, -20), (18, -20)], 1); shape(CREASE, [(-11, -9), (11, -9), (11, 9), (-11, 9)], 2); shape(CREASE, [(-7, -3), (6, -3)], 1); shape(CREASE, [(-7, 2), (3, 2)], 1)
    for i in range(7): a.rect(INK, 42 + i * 9, 122, 43 + i * 9, 140)
    a.poly(INK, "31,120 35,120 39,140 35,140"); a.poly(INK, "99,120 103,120 99,140 95,140"); a.rect(INK, 34, 134, 100, 136); return a


def carrier():
    """the thing on the mountain, a limp climber across its arms"""
    a = sheet()
    a.curve(INK, "70,6 78,9 83,18 86,25 98,31 107,42 108,56 100,70 98,90 104,112 108,142 32,142 36,112 42,90 40,70 32,56 33,42 42,31 54,25 57,18 62,9")
    tufts(a, "32,56 40,72 42,90 34,118", -5, -2); tufts(a, "108,56 100,72 98,90 106,118", 5, 2); tufts(a, "54,25 42,31 33,42 32,56", -4, -3); tufts(a, "86,25 98,31 107,42 108,56", 4, 3)
    a.limb(INK, [(42, 62, 8), (28, 61, 8), (20, 62, 4), (16, 64, 3.2)], smooth=False)                           # the climber: chest, neck, head fallen back
    a.curve(INK, "18,61 11,59 6,63 5,69 8,74 14,74 18,69"); a.poly(INK, "7,62 9,68 4,80 1,70 2,64")
    a.limb(INK, [(28, 64, 4.2), (25, 79, 3), (26, 81, 3.2), (24, 92, 2.2)], smooth=False); a.limb(INK, [(24, 92, 3), (23, 97, 2.6)], smooth=False)
    for x, y in ((20, 103), (23, 105), (26, 103)): a.line(INK, [(23, 97), (x, y)], 2)
    a.limb(INK, [(96, 60, 7), (121, 50, 5), (128, 68, 3.6)], smooth=False); a.limb(INK, [(96, 64, 7), (113, 55, 5), (114, 73, 3.6)], smooth=False)
    a.poly(INK, "124,67 132,65 134,73 139,76 139,79 126,79"); a.poly(INK, "110,72 118,72 119,82 107,82 103,82 103,79 110,77")
    for x in (64, 76): a.rect(HOLE, x - 1, 18, x + 1, 19)                                                      # eyes
    a.bow(CREASE, "40,54 54,56 70,58 88,56 101,52", 1, True); a.bow(CREASE, "42,71 56,73 70,74 84,73 97,70", 1, True)   # where the climber lies across it
    return a


def cut_rope():
    """a fist held up, a rope through it, both ends cut"""
    a = sheet()
    def rope(p, ends):
        a.limb(INK, p); q = [tuple(map(float, s.split(","))) for s in p.split()]; x, y, r = q[-1]
        for dx, dy in ends: a.bow(INK, [(x + dx * .25, y - 3), (x + dx * .6, y + dy * .5), (x + dx, y + dy)], 2)
    rope("50,56,4 32,51,4 19,56,4 13,72,4 14,90,4.4", ((-8, 12), (-4, 16), (1, 13), (5, 17), (8, 10))); rope("90,56,4 107,50,4 120,54,4 126,66,4 126,74,4.4", ((-8, 11), (-3, 15), (1, 12), (5, 15), (8, 9)))
    for p in ("38,54 35,47", "31,55 27,47", "24,57 17,51", "19,63 10,60", "18,71 9,69", "18,80 10,77", "19,88 10,85", "101,54 104,45", "109,54 113,46", "116,58 122,51", "121,65 130,62", "122,73 131,70"): a.line(CREASE, p, 1, True)
    a.curve(INK, "44,52 45,74 50,86 55,96 55,142 87,142 87,96 94,84 97,70 96,50 88,42 52,42")
    F = ((50, 42), (63, 38), (76, 39), (89, 44))                                                               # four fingers closed, side by side: the joint on top, the tips tucked in
    for x, y in F: a.limb(INK, [(x, y, 6.6), (x, y + 11, 5.8), (x, 64, 6)], smooth=False)
    for x, y in ((56, 41), (69, 38), (82, 41)): a.line(CREASE, [(x, y), (x, 62)], 1, True)
    for x, y in F: a.bow(CREASE, [(x - 3, y + 1), (x, y - 1), (x + 3, y + 1)], 1, True); a.bow(CREASE, [(x - 3, y + 4), (x, y + 2), (x + 3, y + 4)], 1, True); a.line(CREASE, [(x - 4, y + 14), (x + 4, y + 14)], 1, True)
    a.limb(CREASE, [(93, 80, 8.4), (84, 71, 7.8), (66, 67, 6.6), (55, 69, 6)], True, False); a.limb(INK, [(95, 81, 8), (84, 72, 6.9), (66, 68, 5.6), (55, 70, 5)], smooth=False)   # the thumb across them
    a.bow(CREASE, "82,68 84,71 83,75", 1, True); a.bow(CREASE, "79,68 81,71 80,75", 1, True); a.bow(CREASE, "52,67 56,67 58,70 56,73 52,73", 1, True); a.bow(CREASE, "60,92 70,94 82,92", 1, True); return a


def hands_up():
    a = sheet()
    a.curve(INK, "70,18 84,21 93,32 95,46 88,60 78,69 70,71 62,69 52,60 45,46 47,32 56,21"); a.poly(INK, "49,28 45,50 38,42 27,16"); a.poly(INK, "91,28 95,50 102,42 113,16")
    a.curve(INK, "64,66 76,66 84,77 82,100 82,112 86,142 75,142 70,112 65,142 54,142 58,112 58,100 56,77")
    for s in (-1, 1):
        X = lambda x: 70 + s * x
        a.limb(INK, [(X(11), 79, 4), (X(28), 87, 2.6), (X(44), 93, 3.6), (X(49), 78, 2.4), (X(53), 64, 2.8)], smooth=False)
        a.curve(INK, [(X(50), 66), (X(48), 57), (X(50), 51), (X(58), 51), (X(61), 57), (X(57), 66)])
        for x, y, d, b in ((49, 54, -18, (10, 8, 6)), (53, 52, -5, (12, 9, 7)), (57, 52, 8, (11, 9, 6)), (60, 55, 20, (8, 7, 5))): finger(a, X(x), y, s * d, b, (0, s * 4, s * 4), 2.1, 4, 0)
        finger(a, X(49), 61, s * -55, (7, 6), (0, s * 25), 2.1, 3, 0)
        a.poly(HOLE, [(X(5), 47), (X(9), 41), (X(17), 37), (X(18), 42), (X(13), 48), (X(7), 50)]); a.rect(INK, X(12) - 1, 41, X(12), 47)
    a.bow(CREASE, "63,60 70,62 77,60", 1, True); return a


def drowned_bus():
    a = sheet(); a.curve(INK, "22,24 30,15 70,12 110,15 118,24 121,60 121,142 19,142 19,60")
    a.rect(HOLE, 48, 19, 92, 34); a.rect(INK, 50, 21, 90, 32)
    for x, rows in ((60, "0110 1110 0110 0110 0110 0110 0110 1111 1111"), (71, "1111 1111 1100 1110 1111 0011 0011 1111 1110")):
        for j, r in enumerate(rows.split()):
            for i, q in enumerate(r): q == "1" and a.rect(HOLE, x + i * 2, 22 + j, x + i * 2 + 1, 22 + j)
    a.poly(HOLE, "29,42 67,40 67,73 27,73"); a.poly(HOLE, "73,40 111,42 112,73 73,73")
    def rider(x, y, k, cap=False):                                                                             # those who ride: heads and shoulders in the window
        a.ell(INK, x, y, 5 * k, 6.4 * k); a.curve(INK, [(x - 11 * k, 74), (x - 10 * k, y + 13 * k), (x - 3 * k, y + 8 * k), (x + 3 * k, y + 8 * k), (x + 10 * k, y + 13 * k), (x + 11 * k, 74)]); a.rect(INK, x - 2 * k, y, x + 2 * k, y + 10 * k)
        if cap: a.poly(INK, [(x - 8, y - 4), (x - 8, y - 8), (x - 4, y - 10), (x + 5, y - 10), (x + 8, y - 7), (x + 8, y - 3)])
    rider(92, 56, 1.1, True); rider(36, 60, .8); rider(48, 57, .85); rider(60, 60, .8)
    a.line(INK, "27,74 47,66", 1); a.line(INK, "75,74 99,64", 1)
    for x in (34, 106): a.ell(HOLE, x, 83, 5, 5); a.ell(INK, x, 83, 3, 3); a.ell(HOLE, x, 83, 1, 1)
    for s in (-1, 1): a.line(INK, [(70 + s * 49, 42), (70 + s * 57, 38)], 2); a.curve(INK, [(70 + s * 55, 36), (70 + s * 61, 37), (70 + s * 61, 54), (70 + s * 55, 53)])
    a.line(CREASE, "24,77 116,77", 1, True)
    for p in ("24,124 34,121 44,124 54,121 64,124 74,121 84,124 94,121 104,124 114,121", "34,132 44,129 54,132 64,129 74,132 84,129 94,132 104,129"): a.bow(CREASE, p, 1, True)
    return a


def screaming_parrot():
    a = sheet()
    a.curve(INK, "44,34 54,21 72,16 90,22 101,38 108,62 114,86 113,108 104,124 92,128 74,122 60,108 54,90 52,74 47,62")
    a.poly(INK, "92,118 112,100 130,142 106,142")
    a.curve(INK, "50,24 36,24 22,32 14,46 13,60 17,68 21,58 29,51 40,50 52,54")                                 # upper beak
    a.curve(INK, "52,62 44,70 33,76 24,78 29,86 41,89 53,86 60,76"); a.limb(INK, "52,66,3.4 40,64,3 31,67,2.6")   # lower beak, tongue
    a.ell(HOLE, 63, 38, 6.4, 6.4); a.ell(INK, 63, 38, 3, 3); a.bow(CREASE, "48,26 45,34 47,44 52,52", 1, True)
    a.bow(CREASE, "78,62 74,82 80,102 94,116", 1, True)
    for p in ("88,70 86,84 92,98", "97,74 96,90 101,104", "82,92 90,104 98,110"): a.bow(CREASE, p, 1, True)
    a.limb(INK, [(92, 112, 5), (84, 126, 4)], smooth=False); a.rect(INK, 0, 125, 140, 140)
    return a


def man_faced_lion():
    """a lion on its feet, with the face of a man"""
    a = sheet()
    a.curve(INK, "44,40 66,44 88,47 106,46 117,54 119,70 112,86 92,84 76,90 60,98 44,92")                      # the body
    for p in ((54, 82, 12), (51, 104, 7), (53, 122, 6), (51, 142, 5.6)), ((68, 80, 11), (70, 104, 6.6), (68, 122, 5.8), (69, 142, 5.4)), ((106, 66, 13), (108, 86, 9), (114, 104, 5), (109, 122, 4.6), (108, 142, 5)), ((98, 68, 12), (94, 88, 8), (98, 106, 5), (92, 122, 4.6), (91, 142, 5)): a.limb(INK, p, smooth=False)
    a.limb(INK, "115,54,3.4 127,52,2.6 133,42,2.3 128,30,2.2 120,26,2.2"); a.curve(INK, "123,30 112,31 104,24 108,16 118,18 125,24")
    a.curve(INK, "36,14 50,10 63,16 72,28 76,44 74,62 68,80 58,96 46,98 36,90 32,78 34,62 32,40")                   # the mane, falling
    tufts(a, "50,10 63,16 72,28 76,44 74,62 68,80 58,96 46,98 36,90 30,76", 6)
    a.poly(INK, "34,16 27,19 23,25 23,30 21,33 22,36 19,41 15,46 16,49 21,50 20,53 22,55 20,58 23,60 22,64 25,68 29,75 36,80 50,70 50,20")   # from the side: brow, nose, lips, bearded chin
    a.poly(HOLE, "25,33 31,31 34,33 28,35"); a.rect(INK, 28, 31, 29, 35); a.line(CREASE, "23,29 28,26 34,28", 1, True); a.line(CREASE, "22,56 28,57 31,59", 1, True); a.bow(CREASE, "21,48 25,46 24,42", 1, True)
    for p in ("40,18 40,36 44,52 41,70 45,86", "50,17 53,36 56,54 52,72 54,88", "62,24 65,42 65,58 61,74"): a.bow(CREASE, p, 1, True)
    a.bow(CREASE, "98,56 92,68 94,80", 1, True); return a


def giants_hand():
    """the mooring posts: a hand as big as a harbour, a boat still tied to it"""
    a = sheet()
    hand(a, "32,142 31,108 34,93 52,86 76,85 94,91 99,104 96,142", [
        (40, 98, -9, (27, 18, 13), (0, 8, 9), 7.6), (57, 92, -2, (33, 22, 15), (0, 4, 6), 8.2), (75, 92, 5, (31, 20, 14), (0, 2, 4), 8), (92, 98, 14, (23, 15, 11), (0, 0, 0), 6.8),
        (33, 124, -46, (24, 17), (0, 18), 7.8)], 8, 0, 2)
    for x, y, w in ((36, 84, 6), (56, 72, 7), (77, 75, 7), (95, 86, 5)): a.rect(CREASE, x - w, y, x + w, y, True); a.rect(CREASE, x - w, y + 3, x + w, y + 3, True)
    a.rect(INK, 0, 125, 140, 140)
    for p in ("56,73 84,84 112,86 140,80", "36,85 20,92 6,92 0,90", "95,87 112,95 126,96 140,92"): a.bow(INK, p, 2)                # the boats' ropes, still made fast
    a.bow(CREASE, "14,129 28,127 42,129 56,127 70,129 84,127 98,129 112,127 124,129", 1, True); a.bow(CREASE, "28,134 44,132 60,134 76,132 92,134 108,132", 1, True); return a


def fourth_sleeper():
    a = sheet()
    def sleeper(x, y, k, neck=0):
        a.ell(INK, x, y, 7 * k, 8.6 * k); a.limb(INK, [(x, y + 6 * k, 3.4 * k), (x, y + 14 * k + neck, 3.6 * k)]); s = y + 13 * k + neck
        a.curve(INK, [(x - 4 * k, s), (x - 12 * k, s + 4 * k), (x - 14 * k, s + 14 * k), (x - 12 * k, 142), (x + 12 * k, 142), (x + 14 * k, s + 14 * k), (x + 12 * k, s + 4 * k), (x + 4 * k, s)])
        for d in (-5, 0, 5): a.bow(INK, [(x + d * k, y - 5 * k), (x + d * 1.5, y - 16), (70 + (x - 70) * .45 + d * .4, 0)], 1); a.rect(CREASE, x + d * k - 1, y - 4 * k, x + d * k, y - 4 * k + 1, True)
        a.line(CREASE, [(x, s + 8 * k), (x, 140)], 1, True)
    sleeper(22, 64, .92); sleeper(49, 60, .95); sleeper(76, 62, .93); sleeper(108, 38, 1.14, 9); return a


SHAPES = {f.__name__.replace("_", "-"): f for f in (canister, knocking_hand, carrier, cut_rope, hands_up, drowned_bus, screaming_parrot, man_faced_lion, giants_hand, fourth_sleeper)}
