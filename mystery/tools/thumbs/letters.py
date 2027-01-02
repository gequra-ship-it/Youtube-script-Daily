"""The thumbnail letters: a narrow, heavy signboard face laid on whole dots (THUMB.md rules 11 and 19). Same construction as the letters of the channel's
banner (tools/brand_identity/font.py), here with all capitals, figures and stops, so that banner, covers and thumbnails speak with one voice.

    glyph(ch, h, w, s) -> bool array      h = height, w = width of a normal letter, s = upright stem; level bars are one dot thinner
    word(text, h, w, s, gap) -> bool array
    fit(text, width, h) -> (h, w, s, gap)  the widest letters of that height that still fit the width, or None
"""
import numpy as np

LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'’.,!?-:&/ "


def _slant(a, x0, x1, y0, y1, s):
    """a stroke of level width s from (x0, y0) to (x1, y1), left edge"""
    n = max(1, y1 - y0)
    for y in range(max(0, y0), min(a.shape[0], y1)):
        x = int(np.floor(x0 + (x1 - x0) * (y - y0 + .5) / n + .5))
        x = max(min(x0, x1), min(max(x0, x1), x))
        a[y, max(0, x):x + s] = 1


def glyph(c, h, w, s):
    if c not in LETTERS: raise SystemExit(f'thumbnail letters: no "{c}" (have: {LETTERS})')
    b = max(2, s - 1); m = (h - b) // 2; cut = 3 if h > 36 else 2 if h > 20 else 1
    W = {"I": s, "'": s, "’": s, ".": s, ",": s, "!": s, ":": s, "M": w + s + 1, "W": w + s + 3, " ": max(4, w * 5 // 9), "1": s + max(2, s // 2), "-": max(s, w * 2 // 3), "&": w + 2, "/": w - 1}.get(c, w)
    a = np.zeros((h, W), bool)

    def box(x, y, ww, hh): a[max(0, y):y + hh, max(0, x):x + ww] = 1

    def corner(*k, n=cut):
        for q in k:
            for i in range(n):
                y = i if q[0] == "t" else h - 1 - i
                if q[1] == "l": a[y, :n - i] = 0
                else: a[y, W - (n - i):] = 0

    def frame(): box(0, 0, s, h); box(W - s, 0, s, h); box(0, 0, W, b); box(0, h - b, W, b)
    L = lambda: box(0, 0, s, h)
    R = lambda: box(W - s, 0, s, h)
    T = lambda: box(0, 0, W, b)
    M = lambda k=0: box(0, m, W - k, b)
    B = lambda: box(0, h - b, W, b)
    mid = (W - s) // 2
    if c == "I": L()
    elif c in "'’": box(0, 0, s, max(3, h // 5)); a[max(3, h // 5):max(3, h // 5) + max(1, h // 12), 0:s - 1] = 1
    elif c == ".": box(0, h - s, s, s)
    elif c == ",": box(0, h - s - 1, s, s); a[h - max(2, s // 2):, max(1, s - s // 3):] = 0; a[h - 1, :] = 0; a[h - 1, :max(1, s // 2)] = 1
    elif c == ":": box(0, h - s, s, s); box(0, h // 3 - s // 2, s, s)
    elif c == "!": box(0, 0, s, h - s - max(2, s // 2)); box(0, h - s, s, s)
    elif c == "?": T(); box(W - s, 0, s, h * 3 // 8); box(0, 0, s, h // 4); corner("tl", "tr"); _slant(a, W - s, mid, h * 3 // 8, h * 9 // 16, s); box(mid, h * 9 // 16 - 1, s, max(1, h - s - max(2, s // 2) - h * 9 // 16 + 1)); box(mid, h - s, s, s)
    elif c == "-": box(0, m, W, b)
    elif c == "/": _slant(a, W - s, 0, 0, h, s)
    elif c == "E": L(); T(); M(max(1, w // 8)); B()
    elif c == "F": L(); T(); M(max(1, w // 8))
    elif c == "L": L(); B()
    elif c == "T": T(); box(mid, 0, s + (W - s) % 2, h)
    elif c == "H": L(); R(); M()
    elif c == "N": L(); R(); _slant(a, 0, W - s, h // 8, h - h // 8, s)
    elif c == "M": L(); R(); q = mid; _slant(a, 0, q, 0, h * 5 // 8, s); _slant(a, W - s, W - s - q, 0, h * 5 // 8, s)
    elif c == "W": q = mid; t = 2 if h > 24 else 1; _slant(a, 0, t + 1, 0, h, s); _slant(a, W - s, W - s - t - 1, 0, h, s); _slant(a, q, t + 1, h // 4, h, s); _slant(a, q, W - s - t - 1, h // 4, h, s)
    elif c == "V": _slant(a, 0, mid, 0, h, s); _slant(a, W - s, W - s - mid, 0, h, s)
    elif c == "X": _slant(a, 0, W - s, 0, h, s); _slant(a, W - s, 0, 0, h, s)
    elif c == "Y": k = h * 9 // 16; _slant(a, 0, mid, 0, k, s); _slant(a, W - s, W - s - mid, 0, k, s); box(mid, k - 1, s + (W - s) % 2, h - k + 1)
    elif c == "K": L(); _slant(a, W - s, s - 1, 0, m + b // 2 + 1, s); _slant(a, s - 1, W - s, m + b // 2 - 1, h, s)
    elif c == "Z": T(); B(); _slant(a, W - s - 1, 1, b, h - b, s + 1)
    elif c == "A":
        q = h // 4; box(0, q, s, h - q); box(W - s, q, s, h - q); box(0, h * 9 // 16, W, b); box(s - 1, 0, W - 2 * s + 2, b); _slant(a, s - 1, 0, 0, q, s); _slant(a, W - 2 * s + 1, W - s, 0, q, s)
    elif c in "S5":
        T(); M(); B(); box(0, 0, s, m + b); box(W - s, m, s, h - m); box(0, h - h // 4, s, h // 4)
        if c == "S": box(W - s, 0, s, h // 4); corner("tl", "tr", "bl", "br"); a[m + b - 1, :1] = 0
        else: corner("bl", "br")
        a[m, W - cut:] = 0; a[m + 1, W - cut + 1:] = 0
    elif c == "2": T(); M(); B(); box(W - s, 0, s, m + b); box(0, m, s, h - m); box(0, 0, s, h // 4); corner("tl", "tr"); a[m, :cut] = 0; a[m + b - 1, W - cut:] = 0
    elif c == "3": T(); box(W // 3, m, W - W // 3, b); B(); R(); box(0, 0, s, h // 4); box(0, h - h // 4, s, h // 4); corner("tl", "tr", "bl", "br"); a[m + b // 2, W - 1:] = 0
    elif c == "4": R(); box(0, h * 5 // 8, W, b); box(0, 0, s, h * 5 // 8)
    elif c == "6": L(); T(); M(); B(); box(W - s, m, s, h - m); box(W - s, 0, s, h // 4); corner("tl", "tr", "bl", "br"); a[m, W - cut:] = 0
    elif c == "9": R(); T(); M(); B(); box(0, 0, s, m + b); box(0, h - h // 4, s, h // 4); corner("tl", "tr", "bl", "br"); a[m + b - 1, :cut] = 0
    elif c == "8": frame(); M(); corner("tl", "tr", "bl", "br"); a[m + b // 2, :1] = 0; a[m + b // 2, W - 1:] = 0
    elif c == "7": T(); _slant(a, W - s, W // 4, b, h, s)
    elif c == "1": box(W - s, 0, s, h); _slant(a, W - s, 0, 0, max(3, h // 5), s)
    elif c in "O0Q":
        frame(); corner("tl", "tr", "bl", "br")
        if c == "Q": _slant(a, W // 2, W - s + 1, h - h // 4, h, s)
    elif c == "U": L(); R(); B(); corner("bl", "br")
    elif c == "J": R(); B(); box(0, h - h // 3, s, h // 3); corner("bl", "br")
    elif c == "C": L(); T(); B(); box(W - s, 0, s, h * 5 // 16); box(W - s, h - h * 5 // 16, s, h * 5 // 16); corner("tl", "tr", "bl", "br")
    elif c == "G": T(); L(); B(); box(W - s, m, s, h - m); box(W - s, 0, s, h // 4); box(W // 2, m, W - W // 2, b); corner("tl", "tr", "bl", "br")
    elif c == "D": frame(); corner("tr", "br", n=cut + 1)
    elif c == "B": frame(); M(); corner("tr", "br"); a[m + b // 2 - 1:m + b // 2 + 1, W - max(1, cut - 1):] = 0
    elif c == "P": L(); T(); M(); box(W - s, 0, s, m + b); corner("tr"); [a.__setitem__((m + b - 1 - i, slice(W - (cut - i), None)), 0) for i in range(cut)]
    elif c == "R": L(); T(); M(); box(W - s, 0, s, m + b); corner("tr"); a[m + b - 1, W - cut:] = 0; _slant(a, W - 2 * s + (s > 3), W - s, m + b - 1, h, s)
    elif c == "&": box(1, 0, W - s, b); box(1, 0, s, m); box(W - s - 2, 0, s, m); box(0, m, W - 2, b); box(0, m, s, h - m); B(); _slant(a, s, W - s, m, h, s); corner("tl", "bl")
    return a


KERN = {"T ": -2, "LT": -2, "LY": -2, "AY": -2, "YA": -2, "TA": -2, "AT": -2, "RV": -1, "VA": -2, "AV": -2, "FA": -1, "PA": -1, "L'": -1, "A'": 0, "Y ": -2, "WA": -1, "AW": -1, "KO": -1, "RT": -1, "RY": -1, "7 ": -1}


def word(t, h, w, s, gap=2):
    out, x = [], 0
    for i, c in enumerate(t):
        g = glyph(c, h, w, s); out.append((x, g)); nxt = t[i + 1] if i + 1 < len(t) else ""
        x += g.shape[1] + (0 if c == " " or nxt == " " else gap) + KERN.get(c + nxt, 0)
    o = np.zeros((h, max(a + g.shape[1] for a, g in out)), bool)
    for a, g in out: o[:, a:a + g.shape[1]] |= g
    return o


def fit(t, width, h, wide=.66, thick=.25):
    """heavy first: letters get narrower, then thinner, never lower"""
    for w in range(int(h * wide), max(7, int(h * .38)) - 1, -1):
        s = max(3, min(int(round(h * thick)), int(w * .4))); gap = max(2, round(s * .36))
        if word(t, h, w, s, gap).shape[1] <= width: return h, w, s, gap
    return None


if __name__ == "__main__":
    import sys
    from PIL import Image
    S = np.zeros((330, 330), np.uint8); y = 3
    for t, h in (("ABCDEFGHIJKLM", 32), ("NOPQRSTUVWXYZ", 32), ("0123456789", 40), ("IT'S 9 O'CLOCK!", 28), ("WHO WOKE UP? &", 28), ("QUICK, JUDGE-BOX", 20), ("SMALL PRINT 2,387.", 14)):
        k = fit(t, 324, h); m = word(t, *k); S[y:y + m.shape[0], 3:3 + m.shape[1]] = m; y += h + 6
    Image.fromarray(S * 220).resize((1320, 1320), 0).save(sys.argv[1])
