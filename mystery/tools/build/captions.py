#!/usr/bin/env python3
"""Captions of the films: one line at a time, in dots of the picture's own grid (480x270, 4 px each at 1080p), at the lower edge.
Georgia without smoothing at 13 dots is a pixel serif: the channel's letters, cream with a dark rim, as sharp as the scene behind them.

  captions(sentence, start, dur)   [(start, end, line)]: cut where a speaker would pause, never after "the" or "of"
  strip(line)                      RGBA image, 480 wide, HEIGHT high, whose upper edge is row TOP of the picture
  track(folder, cues, seconds)     the strips and a list ffmpeg's concat reads as one input (render.py)
  write_srt(path, cues)
usage: captions.py <out.png> "a sentence" ...      how they look
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

WIDE, TOP, HEIGHT = 480, 240, 22
LINE, GAP = 424, 5  # dots: a line at most, between two words
CREAM, RIM = (226, 214, 186, 255), (6, 6, 10, 255)
# a line does not end with one of these: the next word belongs to it
HANG = set("a an the of to in on at by for from with into onto and or but nor so as if than that which who whose my your his her its our their this these those "
           "i he she we they it you is was were are be been had has have would could should did do does not no very one two mr. mrs. dr. ms.".split())


def font():
    for name, size in (("C:/Windows/Fonts/georgia.ttf", 13), ("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", 11), ("DejaVuSerif.ttf", 11)):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    raise SystemExit("no caption font (Georgia or DejaVu Serif)")


FONT = font()


RULER = ImageDraw.Draw(Image.new("1", (1, 1)))


def width(text):
    words = text.split()
    return sum(round(RULER.textlength(w, font=FONT)) for w in words) + GAP * (len(words) - 1)


def lines(sentence):
    """The sentence in as few lines as fit, each about as long as the others, broken at a comma where there is one."""
    words = sentence.split()
    if width(" ".join(words)) <= LINE:
        return [" ".join(words)]
    long = [width(w) + GAP for w in words]
    aim = sum(long) / -(-sum(long) // (LINE * 0.92))
    best = [(0.0, 0)] + [(float("inf"), 0)] * len(words)  # (cost of the first i words, where their last line begins)
    for i in range(1, len(words) + 1):
        size = 0.0
        for j in range(i - 1, -1, -1):
            size += long[j]
            if size > LINE and j < i - 1:
                break
            cost = best[j][0] + 1 + ((size - aim) / aim) ** 2
            if i < len(words):
                last = words[i - 1]
                cost += -0.25 if last[-1] in ",;:\u2014.?!" else 0.6 if last.lower() in HANG else 0
                cost -= 0.12 if words[i].lower() in ("and", "but", "or", "because", "when", "while", "where", "until", "before", "after", "that", "which", "who", "if", "as") else 0
            if cost < best[i][0]:
                best[i] = (cost, j)
    out, i = [], len(words)
    while i:
        j = best[i][1]
        out.insert(0, " ".join(words[j:i]))
        i = j
    return out


def captions(sentence, start, dur):
    """Time is shared by the number of letters."""
    parts = lines(sentence)
    total, out = sum(map(len, parts)), []
    for part in parts:
        d = dur * len(part) / total
        out.append((start, start + d, part))
        start += d
    return out


def strip(text):
    ink = Image.new("1", (WIDE, HEIGHT), 0)
    d = ImageDraw.Draw(ink)
    d.fontmode = "1"
    x = (WIDE - width(text)) // 2
    for word in text.split():
        d.text((x, 15), word, font=FONT, fill=1, anchor="ls")
        x += width(word) + GAP
    out = Image.new("RGBA", ink.size)
    for dx, dy in [(x, y) for x in (-1, 0, 1) for y in (-1, 0, 1)] + [(1, 2), (0, 2)]:
        out.paste(RIM, (dx, dy), ink)
    out.paste(CREAM, (0, 0), ink)
    return out


def track(folder, cues, seconds):
    """-> the list file. One strip after another with its length; an empty one between two of them."""
    os.makedirs(folder, exist_ok=True)
    Image.new("RGBA", (WIDE, HEIGHT)).save(os.path.join(folder, "none.png"))
    rows, at = ["ffconcat version 1.0"], 0.0
    for i, (a, b, text) in enumerate(cues):
        a, b = max(a, at), min(b, seconds)
        if b - a < 0.02:
            continue
        if a - at > 0.001:
            rows += ["file none.png", f"duration {a - at:.4f}"]
        strip(text).save(os.path.join(folder, f"{i:05d}.png"), compress_level=1)
        rows += [f"file {i:05d}.png", f"duration {b - a:.4f}"]
        at = b
    rows += ["file none.png", f"duration {max(0.1, seconds - at) + 1:.4f}", "file none.png"]
    path = os.path.join(folder, "captions.ffconcat")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(rows) + "\n")
    return path


def write_srt(path, cues):
    def ts(x):
        ms = int(round(x * 1000))
        return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        for i, (a, b, text) in enumerate(cues, 1):
            f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{text}\n\n")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    shown = [x for s in sys.argv[2:] for x in lines(s)]
    sheet = Image.new("RGB", (WIDE, HEIGHT * len(shown)), (34, 40, 52))
    for n, text in enumerate(shown):
        s = strip(text)
        sheet.paste(s, (0, n * HEIGHT), s)
    sheet.resize((WIDE * 3, sheet.height * 3), Image.NEAREST).save(sys.argv[1])
