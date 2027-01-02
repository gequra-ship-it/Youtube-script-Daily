"""The family's letters: a narrow, heavy signboard face laid on whole dots. Upright stems of one width, level bars one dot thinner, corners cut by one or two dots.
glyph(ch, h, w, s) -> bool array; w = width of a normal letter, s = stem. word(text, h, w, s, gap) -> bool array."""
import numpy as np
def diag(a, x0, x1, y0, y1, s):
    """a slanted stroke of level width s from (x0, y0) to (x1, y1), left edge"""
    n = y1 - y0
    for y in range(y0, y1):
        x = x0 + (x1 - x0) * (y - y0 + .5) / n; x = int(np.floor(x + .5)); x = max(min(x0, x1), min(max(x0, x1), x)); a[y, max(0, x):x + s] = 1
def glyph(c, h, w, s):
    b = max(2, s - 1); m = (h - b) // 2; cut = 2 if h > 24 else 1
    W = {"I": s, "'": s, "M": w + s + 1, "W": w + s + 3, " ": max(4, w * 3 // 4), "1": s + 2}.get(c, w); a = np.zeros((h, W), bool)
    def box(x, y, ww, hh): a[y:y + hh, x:x + ww] = 1
    def corner(*k):
        for q in k:
            for i in range(cut):
                n = cut - i; y = i if q[0] == "t" else h - 1 - i
                if q[1] == "l": a[y, :n] = 0
                else: a[y, W - n:] = 0
    def bowl(): box(0, 0, s, h); box(W - s, 0, s, h); box(0, 0, W, b); box(0, h - b, W, b)
    if c == "I": box(0, 0, s, h)
    elif c == "'": box(0, 0, s, max(3, h // 5)); a[max(3, h // 5):max(3, h // 5) + max(1, h // 12), 0:s - 1] = 1
    elif c == "E": box(0, 0, s, h); box(0, 0, W, b); box(0, m, W - 2, b); box(0, h - b, W, b)
    elif c == "F": box(0, 0, s, h); box(0, 0, W, b); box(0, m, W - 2, b)
    elif c == "L": box(0, 0, s, h); box(0, h - b, W, b)
    elif c == "T": box(0, 0, W, b); box((W - s) // 2, 0, s, h)
    elif c == "H": box(0, 0, s, h); box(W - s, 0, s, h); box(0, m, W, b)
    elif c == "N": box(0, 0, s, h); box(W - s, 0, s, h); diag(a, 0, W - s, h // 8, h - h // 8, s)
    elif c == "M": box(0, 0, s, h); box(W - s, 0, s, h); q = (W - s) // 2; diag(a, 0, q, 0, h * 5 // 8, s); diag(a, W - s, W - s - q, 0, h * 5 // 8, s)
    elif c == "W": q = (W - s) // 2; t = 2 if h > 24 else 1; diag(a, 0, t + 1, 0, h, s); diag(a, W - s, W - s - t - 1, 0, h, s); diag(a, q, t + 1, h // 4, h, s); diag(a, q, W - s - t - 1, h // 4, h, s)
    elif c == "V": q = (W - s) // 2; diag(a, 0, q, 0, h, s); diag(a, W - s, W - s - q, 0, h, s)
    elif c == "X": diag(a, 0, W - s, 0, h, s); diag(a, W - s, 0, 0, h, s)
    elif c == "Y": q = (W - s) // 2; k = h * 9 // 16; diag(a, 0, q, 0, k, s); diag(a, W - s, W - s - q, 0, k, s); box(q, k - 1, s + (W - s) % 2, h - k + 1)
    elif c == "A": box(0, h // 4, s, h - h // 4); box(W - s, h // 4, s, h - h // 4); box(0, h * 9 // 16, W, b); q = (W - s) // 2; box(s - 1, 0, W - 2 * s + 2, b); k = h // 4; diag(a, s - 1, 0, 0, k, s); diag(a, W - 2 * s + 1, W - s, 0, k, s)
    elif c == "S": box(0, 0, W, b); box(0, m, W, b); box(0, h - b, W, b); box(0, 0, s, m + b); box(W - s, m, s, h - m); box(W - s, 0, s, h // 4); box(0, h - h // 4, s, h // 4); corner("tl", "tr", "bl", "br"); a[m, W - cut:] = 0; a[m + b - 1, :cut] = 0
    elif c == "O": bowl(); corner("tl", "tr", "bl", "br")
    elif c == "U": box(0, 0, s, h); box(W - s, 0, s, h); box(0, h - b, W, b); corner("bl", "br")
    elif c == "G": box(0, 0, W, b); box(0, 0, s, h); box(0, h - b, W, b); box(W - s, m, s, h - m); box(W - s, 0, s, h // 4); box(W // 2, m, W - W // 2, b); corner("tl", "tr", "bl", "br")
    elif c == "R": box(0, 0, s, h); box(0, 0, W, b); box(0, m, W, b); box(W - s, 0, s, m + b); corner("tr"); a[m + b - 1, W - cut:] = 0; diag(a, W - 2 * s + (s > 3), W - s, m + b - 1, h, s)
    return a
def word(t, h, w, s, gap=2):
    kern = {("T", " "): -2, ("A", "'"): 0, ("R", "V"): -1}
    gs = []; x = 0
    for i, c in enumerate(t):
        g = glyph(c, h, w, s); gs.append((x, g)); x += g.shape[1] + (gap if c != " " else 0) + kern.get((c, t[i + 1] if i + 1 < len(t) else ""), 0)
        if c == " ": x -= 0
    o = np.zeros((h, max(a + g.shape[1] for a, g in gs)), bool)
    for a, g in gs: o[:, a:a + g.shape[1]] |= g
    return o
if __name__ == "__main__":
    from PIL import Image
    S = np.zeros((300, 262), np.uint8); y = 3
    for t, *k in (("MIYA'S", 18, 11, 4, 2), ("EXIT INTERVIEW", 34, 16, 6, 2), ("MIYA'S EXIT", 32, 20, 7, 3), ("INTERVIEW", 32, 24, 8, 3), ("LOGS", 30, 18, 7, 3), ("GOT OUT", 30, 18, 7, 3), ("NIGHT SHIFT", 24, 14, 5, 2)):
        m = word(t, *k); print(t, m.shape); S[y:y + m.shape[0], 3:3 + m.shape[1]] = m[:, :259]; y += m.shape[0] + 6
    Image.fromarray(S * 220).resize((1048, 1200), 0).save("src/words.png")
