"""THE HERO, drawn dot for dot in flat shapes: direction A of qa/hero (hair, head and coat are three dark shapes, light only touches the profile).
He is small wherever he is seen in a place: 100 dots when he stands, 62 over a table (small(), behind()); no large face, no hands with fingers (owner, 2027-01-02). bust() is for the logo only.
  python -B hero.py [DIR]    writes the sprites of intro, outro and banner into DIR (brand/intro/hero)"""
import json
import os
import sys

from kit import HERE, RED, Art, P, moved_by, rgba

o, h, d, s, m, k, c, C, e = (P[q] for q in "ohdsmkcCe")


def bar(a, x0, y0, x1, y1, light=False):
    a.rect(RED[1], x0, y0, x1, y1)
    a.rect(RED[0], x0, y1 - (y1 - y0 > 9), x1, y1)
    if light:
        a.rect(RED[2], x0, y0, x1, y0)


def bust(w=80, h_=80, ox=0, oy=0, low=80, barred=True, seated=False):
    """head and chest from his right side, 56 dots from hair to chin; in an 80 x 80 picture it stands as in the avatar. low: last row of the coat"""
    a = Art(w=w, h=h_)
    q = lambda p: moved_by(p, ox, oy)  # noqa: E731
    # coat: the far side, the near side in shade
    if seated:
        a.poly(c, q(f"-10,{low} -9,97 -6,89 1,82 12,77 20,70 62,70 73,77 82,85 87,97 88,{low}"))
        a.poly(k, q(f"-10,{low} -9,97 -6,89 1,82 12,77 20,70 38,80 47,91 48,{low}"))
    else:
        a.poly(c, q("-6,80 -4,79 8,74 18,69 62,69 70,73 77,79 78,80"))
        a.poly(k, q("-6,80 -4,79 8,74 18,69 38,70 47,80"))
    # neck and face: one plane in shade, one plane in the light that cuts down from brow to jaw
    a.poly(d, q("34,50 52,50 54,70 36,70"))
    f = Art(w=w, h=h_)
    f.poly(d, q("29,20 54,20 56,26 57,31 56,34 59,39 62,43 62,45 58,46 58,48 60,50 59,52 59,54 58,56 59,58 58,61 56,63 50,65 41,61 34,55 31,42"))
    f.poly(s, q("54,20 56,26 57,31 56,34 59,39 62,43 62,45 58,46 58,48 60,50 59,52 59,54 58,56 59,58 58,61 56,63 52,64 52,54 46,47 52,41 53,36 51,28"), only=d)
    for y, x in zip(range(40, 66), (60, 61, 62, 63, 62, 59, 58, 58, 59, 60, 60, 60, 59, 59, 58, 58, 59, 59, 59, 59, 58, 57, 56, 54, 52, 50)):   # the profile under the bar, row by row
        if 0 <= oy + y < h_:
            f.m[oy + y, max(0, ox + 50):] = 0
            f.rect(s, ox + 52, oy + y, ox + x, oy + y) if y < 64 else None
            f.rect(d, ox + 46, oy + y, ox + 51, oy + y)
    f.poly(s, q("52,42 46,47 52,53"))
    f.rect(o, ox + 53, oy + 51, ox + 60, oy + 51)                                   # the mouth, one line
    # hair: one mass with cut ends
    f.poly(o, q("32,57 26,54 28,49 22,45 24,40 20,34 18,26 21,19 17,16 25,13 32,8 46,8 49,9 51,8 54,6 55,8 55,12 58,16 59,21 58,28 55,24 52,32 48,24 45,25 42,33 39,27 37,39 34,43 35,56"))
    f.poly(h, q("34,13 40,11 46,10 43,14 42,17 38,16"))
    f.poly(h, q("49,11 54,14 56,19 50,16 46,17 47,13"))
    f.poly(h, q("28,16 32,16 27,26 27,36 23,28"))
    if barred:
        f.poly(o, q("36,22 59,21 58,28 36,28"))                                     # over the bar only two gaps between the locks are left
        f.dots(ox + 42, oy + 23, " # \n # \n###\n###", {"#": d})
        f.dots(ox + 54, oy + 23, " #\n##\n##\n###", {"#": s})
    a.put(f)
    # collar turned up: near flap in shade, far flap a blade of light
    a.poly(c, q("27,50 20,60 18,68 29,82 47,91 62,84 67,72 65,55 59,62 46,63 35,58"))
    a.poly(k, q("26,50 20,60 18,68 29,82 47,91 48,82 35,70 30,60"))
    a.poly(C, q("65,55 67,72 62,84 61,72 61,61 62,58"))
    a.line(o, q("46,63 52,74 51,90"))
    if seated:
        a.poly(c, q(f"48,82 51,82 51,{low} 48,{low}"))
        a.poly(k, q(f"38,86 47,91 48,91 48,{low} 38,{low}"))
        a.line(o, q(f"51,88 52,100 52,{low}"))
        a.line(o, q(f"11,86 14,100 12,{low}"))                                     # the sleeve against the body
        a.line(o, q(f"72,90 69,102 71,{low}"))
        a.line(C, q("73,77 82,85 87,97"))
        for v in (93, 104):
            a.rect(C, ox + 57, oy + v, ox + 58, oy + v + 1)
    if barred:
        x0, x1 = (14, 65) if barred == "short" else (11, 68)
        bar(a, ox + x0, oy + 27, ox + x1, oy + 39)
    return a


# ------------------------------------------------------------------------------------------------ he at 100 dots
FRONT = """
.....ooooooooo.....
...oooohhhhhoooo...
..oooohhhhhhhoooo..
..ooohhooooohhooo..
.oooohoooooooooooo.
.ooooooooooooooooo.
.ooooooooooooooooo.
.oooodoooodooosooo.
.ooddddddddsssssoo.
.ooddddddddsssssoo.
.ooddddddddsssssoo.
.ooddddddddsssssoo.
..oddddddddsssssso.
...dddddddsssssss..
...dddddddssssss...
...ddddddddsssss...
....dddddoooosss...
....ddddddddssss...
.....dddddddsss....
......dddddss......
......ddddddd......
......ddddddd......
"""
SIDE = """
.....oooooooo......
...oooohhhhooo.....
..oooohhhhhhooo....
oooohhhooohhhoo....
.ooohhoooooooooo...
.ooohhoooooooooo...
.ooohoooooooooooo..
.ooohooooooooooo...
.oooooooooddddss...
.oooooooodddddss...
.oooooooodddddsss..
..ooooooodddddsss..
..oooooooddddsssss.
...ooooooddddsssss.
...oooooodddddsss..
..ooooooddddddsss..
....ooooddddddooo..
....oooodddddddss..
.....oooddddddsss..
......oddddddss....
......ddddddd......
......ddddddd......
"""
REAR = """
.....ooooooooo.....
...oooohhhhhoooo...
..oooohhhhhhhoooo..
..ooohhoooohhhooo..
.oooohhoooooohoooo.
.oooohoooooooooooo.
.ooooooooooooooooo.
.ooooooooooooooooo.
.ooooooooooooooooo.
.ooooooooooooooooo.
.ooooooooooooooooo.
.ooooooooooooooooo.
..ooooooooooooooo..
..ooooooooooooooo..
..oooooooooooooo...
...oooooooooooooo..
...ooooooooooooo...
....oooooooooo.....
"""
INKS = dict(o=o, h=h, d=d, s=s, k=k, c=c, C=C)


def small(w, h_, ox, oy, view="front", seated=False, drop=0, mouth=False, reach=False):
    """he at 100 dots, facing us; the head to the side when view is left or right. Origin: between the feet. drop: the head bends by so many dots"""
    a = Art(w=w, h=h_)
    q = lambda p: moved_by(p, ox, oy)  # noqa: E731
    if not seated:
        a.poly(o, q("-11,-18 -2,-18 -2,-4 -1,0 -12,0 -10,-5"))
        a.poly(o, q("2,-18 11,-18 10,-5 12,0 1,0 2,-4"))
    a.poly(c, q("-5,-82 -15,-76 -20,-67 -20,-42 -18,-34 -20,-14 20,-14 18,-34 20,-42 20,-67 15,-76 5,-82"))
    a.poly(k, q("-5,-82 -15,-76 -20,-67 -20,-42 -18,-34 -20,-14 1,-14 2,-40 -3,-56 -1,-66"))
    a.line(C, q("15,-76 20,-67 20,-42"))
    if seated and reach:                                                           # one sleeve out to the recorder; the hand is four dots, no fingers
        a.poly(k, q("-20,-58 -12,-58 -10,-48 4,-45 4,-36 -20,-36"))
        a.line(o, q("-12,-62 -11,-50 2,-46"))
        a.poly(c, q("8,-70 18,-72 21,-62 41,-50 39,-43 14,-50"))
        a.line(C, q("18,-72 21,-63 41,-51"))
        a.line(o, q("13,-58 15,-50 38,-43"))
        a.rect(s, ox + 41, oy - 50, ox + 44, oy - 46)
    elif seated:                                                                   # both forearms on the table, folded
        a.poly(k, q("-20,-58 -12,-58 -10,-49 8,-44 8,-36 -20,-36"))
        a.poly(c, q("20,-58 12,-58 10,-49 -6,-43 -6,-36 20,-36"))
        a.line(o, q("-12,-62 -11,-50 -4,-47"))
        a.line(o, q("12,-62 10,-50 -7,-43 -7,-36"))
    else:
        a.line(o, q("-13,-62 -13,-42 -15,-36"))
        a.line(o, q("13,-62 13,-42 15,-36"))
        a.line(o, q("2,-58 3,-40 2,-14"))
        for v in (-50, -38):
            a.rect(C, ox + 6, oy + v, ox + 7, oy + v + 1)
    side = -1 if view == "left" else 1
    t = Art(w=w, h=h_)
    t.dots(ox - 9, oy - 102 + drop, FRONT if view == "front" else SIDE, INKS)
    t.poly(o, moved_by("-7,-97 7,-97 7,-94 -7,-94", ox, oy + drop), only=(d, s))
    if mouth:                                                                      # he speaks: the line of the mouth gets a second row
        y = oy - 102 + drop + (16 if view == "front" else 16)
        t.rect(o, *((ox - 1, y, ox + 1, y + 1) if view == "front" else (ox + 5, y, ox + 7, y + 1)))
    bar(t, ox - 11, oy - 94 + drop, ox + 11, oy - 90 + drop)
    a.put(t.flip(ox) if side < 0 else t)
    # the collar stands up round the chin
    a.poly(k, q("-9,-86 -12,-77 -8,-68 1,-62 1,-72 -6,-79"))
    a.poly(c, q("9,-86 12,-77 8,-68 1,-62 1,-72 6,-79"))
    a.poly(C, q("10,-82 12,-76 8,-69 8,-77" if view == "right" else "9,-87 11,-77 8,-69 7,-79"))
    a.line(o, q("-6,-79 1,-71 6,-78"))
    return a


def behind(w, h_, ox, oy, step=0):
    """he from behind, 100 dots: one long dark coat, one edge of light"""
    a = Art(w=w, h=h_)
    q = lambda p: moved_by(p, ox, oy)  # noqa: E731
    l, r = {0: (0, 0), 1: (6, 0), 2: (0, 6)}[step]
    a.poly(o, q(f"-11,-18 -2,-18 -2,{-4 - l} -1,{-l} -12,{-l} -10,{-5 - l}"))
    a.poly(o, q(f"2,-18 11,-18 10,{-5 - r} 12,{-r} 1,{-r} 2,{-4 - r}"))
    u = {0: 0, 1: 2, 2: -2}[step]
    a.poly(c, q(f"-5,-82 -15,-76 -20,-67 -20,-42 -18,-34 {-20 + u},-14 {20 + u},-14 18,-34 20,-42 20,-67 15,-76 5,-82"))
    a.poly(k, q(f"-5,-82 -15,-76 -20,-67 -20,-42 -18,-34 {-20 + u},-14 {8 + u},-14 10,-44 6,-60 9,-72 5,-82"))
    a.line(C, q("15,-76 20,-67 20,-42"))
    a.line(o, q(f"-13,-64 -13,-42 -15,-35"))
    a.line(o, q(f"14,-64 14,-42 16,-35"))
    a.line(o, q(f"-1,-46 {u // 2 - 1},-14"))
    a.dots(ox - 9, oy - 102, REAR, INKS)
    a.poly(k, q("-10,-87 10,-87 12,-77 6,-72 -6,-72 -12,-77"))
    a.poly(c, q("3,-87 10,-87 12,-77 6,-72 2,-72"))
    a.line(C, q("10,-87 12,-77"))
    a.line(o, q("-11,-76 -6,-71 6,-71 11,-76"))
    return a


def pictures():
    """name -> (Art, anchor), the sprites of intro, outro and banner (brand/intro/hero). Seated ones: anchor = far edge of the table, standing ones: between the feet"""
    D = lambda **q: (small(96, 68, 40, 105, seated=True, **q), (40, 67))  # noqa: E731
    return dict(front=D(), front_talk=D(mouth=True), right=D(view="right"), right_talk=D(view="right", mouth=True), left=D(view="left"), down=D(view="right", drop=2), press=D(view="right", drop=2, reach=True),
                stand=(small(72, 108, 36, 107), (36, 107)), back_0=(behind(72, 108, 36, 107), (36, 107)), back_1=(behind(72, 108, 36, 107, 1), (36, 107)), back_2=(behind(72, 108, 36, 107, 2), (36, 107)))


def main(folder):
    os.makedirs(folder, exist_ok=True)
    for f in os.listdir(folder):
        if f.endswith(".png"):
            os.remove(os.path.join(folder, f))
    about = {}
    for n, (a, at) in pictures().items():
        im = rgba(a)
        im.save(os.path.join(folder, n + ".png"), optimize=True)
        about[n] = {"size": [im.width, im.height], "anchor": list(at)}
    with open(os.path.join(folder, "hero.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(about, f, indent=1)
    print("hero:", len(about), "pictures in", folder)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "..", "brand", "intro", "hero"))
