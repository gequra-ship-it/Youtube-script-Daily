"""The overview of the whole set at the sizes viewers meet (avatar 176 to 24 px round, banner strip 1070 and 343 px, watermark 40 px, cover tiles 210 and 160 px with the video count)."""
import os

from PIL import Image, ImageDraw

NAMES = ("incident-logs", "the-ones-that-got-out", "sites-and-night-shifts")
LOGOS = (("logo_L1.png", "LOGO L1  the old one in dots, 160 x 160 x 10"), ("logo_L2.png", "LOGO L2  the man of the banner, 50 x 50 x 32"))
BG, FG, Z = "#0f0f0f", "#9aa4ae", Image.LANCZOS


def sheet(brand, out):
    get = lambda *a, m="RGB": Image.open(os.path.join(brand, *a)).convert(m)  # noqa: E731
    S = Image.new("RGB", (1960, 2420), BG)
    d = ImageDraw.Draw(S)
    t = lambda x, y, s, n=13: d.text((x, y), s, fill=FG, font_size=n)  # noqa: E731

    def disc(im, x, y, n):
        m = Image.new("L", (n * 8, n * 8))
        ImageDraw.Draw(m).ellipse((0, 0, n * 8 - 1, n * 8 - 1), fill=255)
        S.paste(im.resize((n, n), Z), (x, y), m.resize((n, n), Z))
    for j, (f, words) in enumerate(LOGOS):
        im, x0 = get(f), 20 + j * 770
        t(x0, 8, words, 15)
        S.paste(im.resize((400, 400), 0 if j else Z), (x0, 32))
        d.rectangle((x0 + 410, 232, x0 + 750, 432), fill="#ffffff")
        for y in (38, 242):
            x = x0 + 418
            for n in (176, 72, 40, 24):
                disc(im, x, y, n)
                x += n + 5
    t(1560, 8, "WATERMARK 40 x 40 x 10, and at 40 px on the film", 15)
    M = get("watermark.png", m="RGBA")
    d.rectangle((1560, 32, 1859, 331), fill="#3a4652")
    S.paste(M.resize((280, 280), 0), (1570, 42), M.resize((280, 280), 0))
    m = M.resize((40, 40), 0)
    for i, c in enumerate(("#05070c", "#3a4652", "#9aa4ad", "#e8e4da")):
        d.rectangle((1560 + i * 78, 342, 1632 + i * 78, 432), fill=c)
        S.paste(m, (1580 + i * 78, 376), m)
    B = get("banner.png")
    strip, app = B.crop((0, 508, 2560, 932)), B.crop((507, 508, 2053, 932))
    t(20, 448, "COMPUTER: strip 1070 x 177 and the round picture", 15)
    S.paste(strip.resize((1070, 177), Z), (20, 472))
    for j, (f, _) in enumerate(LOGOS):
        disc(get(f), 20 + j * 540, 660, 120)
        d.text((160 + j * 540, 694), "Miya's Exit Interview", fill="#f1f1f1", font_size=30)
    t(1120, 448, "PHONE PAGE 343 x 57", 15)
    S.paste(strip.resize((343, 57), Z), (1120, 472))
    t(1120, 548, "PHONE APP, centre only, 375 x 103", 15)
    S.paste(app.resize((375, 103), Z), (1120, 572))
    t(20, 800, "TELEVISION: the whole banner 2560 x 1440 = 640 x 360 dots x 4; the marks show the strip", 15)
    S.paste(B.resize((1280, 720), Z), (20, 824))
    for y in (824 + 254, 824 + 466):
        d.line((2, y, 18, y), fill=FG)
        d.line((1302, y, 1318, y), fill=FG)
    t(1330, 800, "PLAYLIST TILES: 210 and 160 wide, 16:9 and 1:1", 15)
    for j, n in enumerate(NAMES):
        for sq in (0, 1):
            c = get("playlists", n + "-square" * sq + ".png")
            for w, dy in ((210, 0), (160, 126)):
                h, x0, y = w * 9 // 16, 1330 + sq * 300, 824 + j * 240 + dy
                d.rectangle((x0, y, x0 + w - 1, y + h - 1), fill=c.resize((1, 1), Image.BOX).getpixel((0, 0)))
                S.paste(c.resize((h, h) if sq else (w, h), Z), (x0 + ((w - h) // 2 if sq else 0), y))
                bx, by = (.54, .82) if w == 210 else (.62, .76)
                d.rounded_rectangle((x0 + w * bx, y + h * by, x0 + w - 5, y + h - 4), 4, fill="#1a1a1a")
                d.text((x0 + w * bx + 7, y + h * by + 2), "34 videos", fill="#fff", font_size=11)
        x = 20 + j * 646
        t(x, 1570, n + "   320 x 180 dots x 8", 15)
        S.paste(get("playlists", n + ".png").resize((640, 360), 0), (x, 1594))
        S.paste(get("playlists", n + "-square.png").resize((430, 430), Z), (x, 1966))
        t(x + 440, 1966, "180 x 180 dots x 8", 15)
    S.save(out, optimize=True)
    print("sheet", out)
