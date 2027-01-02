"""The overview of the whole set at the sizes viewers meet (measured in the study: avatar 176 to 24 px round, banner strip 1070 and 343 px, watermark 40 px, cover tiles 210 and 160 px with the video count)."""
import os
from PIL import Image, ImageDraw
NAMES = ("incident-logs", "the-ones-that-got-out", "sites-and-night-shifts"); BG, FG = "#0f0f0f", "#9aa4ae"
def sheet(brand, out):
    o = lambda *a, m="RGB": Image.open(os.path.join(brand, *a)).convert(m); A, B, M = o("logo.png"), o("banner.png"), o("watermark.png", m="RGBA"); S = Image.new("RGB", (1960, 2290), BG); d = ImageDraw.Draw(S); Z = Image.LANCZOS
    t = lambda x, y, s: d.text((x, y), s, fill=FG, font_size=13)
    def disc(x, y, n): m = Image.new("L", (n * 8, n * 8)); ImageDraw.Draw(m).ellipse((0, 0, n * 8 - 1, n * 8 - 1), fill=255); S.paste(A.resize((n, n), Z), (x, y), m.resize((n, n), Z))
    t(20, 8, "AVATAR 1600 x 1600 = 80 dots x 20"); S.paste(A.resize((400, 400), 0), (20, 28)); d.rectangle((440, 232, 1000, 428), fill="#ffffff")
    for y in (38, 242):
        x = 456
        for n in (176, 98, 72, 48, 24): disc(x, y, n); x += n + 18
    for x, n in ((1020, 24), (1240, 48)): S.paste(A.resize((n, n), Z).resize((200, 200), 0), (x, 28)); t(x, 232, f"{n} px, enlarged")
    t(1020, 262, "WATERMARK at 40 px in the corner of the film"); m = M.resize((40, 40), 0)
    for i, c in enumerate(("#05070c", "#3a4652", "#9aa4ad", "#e8e4da")): d.rectangle((1020 + i * 105, 282, 1118 + i * 105, 360), fill=c); S.paste(m, (1070 + i * 105, 314), m)
    d.rectangle((1470, 28, 1869, 427), fill="#3a4652"); S.paste(M, (1470, 28), M); t(1470, 8, "WATERMARK 400 x 400 = 40 dots x 10, transparent")
    strip = B.crop((0, 508, 2560, 932)); t(20, 448, "COMPUTER: strip 1070 x 177 and the round picture"); S.paste(strip.resize((1070, 177), Z), (20, 468)); disc(20, 656, 120); d.text((160, 690), "Miya's Exit Interview", fill="#f1f1f1", font_size=30)
    t(1120, 448, "PHONE PAGE 343 x 57"); S.paste(strip.resize((343, 57), Z), (1120, 468)); t(1120, 548, "PHONE APP, centre only, 375 x 103"); S.paste(B.crop((507, 508, 2053, 932)).resize((375, 103), Z), (1120, 568))
    t(20, 792, "TELEVISION: the whole banner 2560 x 1440 = 640 x 360 dots x 4; the marks show the strip"); S.paste(B.resize((1280, 720), 0), (20, 812))
    for y in (812 + 254, 812 + 466): d.line((2, y, 18, y), fill=FG); d.line((1302, y, 1318, y), fill=FG)
    t(1330, 792, "PLAYLIST TILES as in lists: 210 and 160 wide, 16:9 and 1:1")
    for j, n in enumerate(NAMES):
        for sq in (0, 1):
            c = o("playlists", n + ("-square" if sq else "") + ".png")
            for w, x0 in ((210, 1330 + sq * 300), (160, 1330 + sq * 300)):
                h = w * 9 // 16; y = 812 + j * 240 + (0 if w == 210 else 126); q = c.resize((h, h) if sq else (w, h), Z); d.rectangle((x0, y, x0 + w - 1, y + h - 1), fill=c.resize((1, 1), Image.BOX).getpixel((0, 0))); S.paste(q, (x0 + (w - q.width) // 2, y))
                bx, by = (.54, .82) if w == 210 else (.62, .76); d.rounded_rectangle((x0 + w * bx, y + h * by, x0 + w - 5, y + h - 4), 4, fill="#1a1a1a"); d.text((x0 + w * bx + 7, y + h * by + 2), "34 videos", fill="#fff", font_size=11)
        S.paste(c.convert("L").resize((90, 90), Z), (1870, 812 + j * 240))
    for j, n in enumerate(NAMES):
        x = 20 + j * 646; t(x, 1552, n + "   2560 x 1440 = 320 x 180 dots x 8"); S.paste(o("playlists", n + ".png").resize((640, 360), 0), (x, 1572)); S.paste(o("playlists", n + "-square.png").resize((320, 320), Image.BOX), (x, 1944)); t(x + 330, 1944, "1440 x 1440 = 180 dots x 8")
    S.save(out, optimize=True); print("sheet", out)
