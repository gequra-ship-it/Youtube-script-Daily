"""Thumbnail (one per video): python3 -B thumb.py out.png"""
import os, subprocess, sys, tempfile
sys.argv, OUTPNG = [sys.argv[0], "none"], sys.argv[1]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "art.py"), encoding="utf-8").read())


def big(x, y, s, size, f="#f6ecd4", w=22):
    return f'<text x="{x}" y="{y}" font-family="Inter" font-weight="900" font-size="{size}" letter-spacing="-5" fill="{f}" stroke="#05070a" stroke-width="{w}" stroke-linejoin="round" paint-order="stroke">{s}</text>'


def fingers(c, k=1.0, dx=0):
    paths = [("M1290 1120 C1260 960 1180 820 1130 650", 92), ("M1390 1100 C1370 900 1330 720 1310 520", 98), ("M1500 1100 C1500 880 1500 690 1490 470", 98), ("M1610 1110 C1630 910 1670 740 1690 560", 94), ("M1700 1140 C1760 1010 1810 900 1850 760", 84)]
    return "".join(line(p, c, w * k, f'transform="translate({dx} 0)"') for p, w in paths)


b = rect(0, 0, 1920, 1080, "#0b1018") + glow(1440, 250, 900, 420, .8, "cold")
b += "".join(rect(x, 300 - h, w, h, "#161d29") + "".join(rect(x + 18 + i * 34, 300 - h + 22 + j * 44, 13, 18, "#e3b566", f'opacity="{R.uniform(.2, .8):.2f}"') for i in range(int((w - 24) // 34)) for j in range(int((h - 20) // 44))) for x, w, h in ((840, 150, 200), (1010, 130, 260), (1740, 180, 240)))
b += path("M0 330 H1920 V1080 H0z", "#2b3038", 'filter="url(#stone)"') + rect(0, 300, 1920, 44, "#4a5265") + rect(0, 300, 1920, 8, "#aeb8c8") + "".join(rect(60 + i * 190, 319, 90, 9, "#e3b566") for i in range(10))
b += glow(1490, 760, 640, 520, 1, "brine") + glow(1490, 420, 420, 200, .8)
b += g(fingers("#000", 1.35), 'opacity=".7" filter="url(#b16)"') + fingers("#28343f", 1.1) + fingers("#74868f") + fingers("#b4c4c8", .62, -12) + fingers("#dfe9e8", .2, -24)
for (x, y), r in zip(((1218, 850), (1352, 770), (1494, 740), (1655, 760), (1795, 890), (1262, 985), (1374, 950), (1500, 930), (1622, 960)), (58, 60, 60, 58, 52, 60, 62, 62, 60)):
    b += ell(x, y, r, 40, "#74868f") + ell(x - 10, y - 6, r * .7, 26, "#a3b4b9") + "".join(line(f"M{x - 34} {y - 10 + k * 14} q34 {-10 + k * 6} 68 0", "#4c5b63", 5) for k in range(3))
b += path("M1000 1080 V820 Q1480 1010 1920 840 V1080z", "#05070a", 'opacity=".55" filter="url(#b16)"')
for x, y, r in ((1130, 650, 4), (1310, 520, 0), (1490, 470, 0), (1690, 560, 0), (1850, 760, 0)):
    b += ell(x - 2, y - 6, 25, 34, "#4b3f3a") + ell(x - 7, y - 12, 14, 20, "#8d7a6e")
b += "".join(line(d, "#07090d", 9, 'filter="url(#torn)"') for d in ("M1490 440 L1470 390 L1500 345", "M1480 400 L1380 380 L1330 346", "M1500 380 L1600 372 L1660 346"))
# the worker kneels, one ear to the road
b += at(1500, 302, 1.18, path("M-150 0 L-140 -34 Q-60 -44 -40 -92 Q0 -130 60 -104 Q118 -78 134 -30 L146 0 H100 L84 -28 L58 0z", "#0a0d12") + path("M-34 -88 Q0 -128 60 -104 Q100 -86 116 -56 L70 -40 Q20 -62 -20 -44z", "#e07a28") + line("M20 -114 L34 -52 M74 -98 L82 -44", "#f2ead0", 9) + ell(-126, -24, 24, 23, "#0a0d12") + path("M-154 -30 Q-150 -66 -118 -62 Q-94 -56 -98 -28z", "#d9a520") + line("M-40 -84 L-66 -4", "#0a0d12", 20))
b += ell(300, 640, 1000, 620, "url(#dark)", 'opacity=".6"')
b += big(70, 520, "IT KNOCKED", 176) + big(70, 760, "3 TIMES", 250, "#ffcf5c") + big(76, 905, "UNDER 7TH STREET", 92, "#f6ecd4", 16)
with tempfile.TemporaryDirectory() as tmp:
    save(tmp, "t", b, "", .55)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        pg = p.chromium.launch(executable_path=next((c for c in ("/opt/pw-browsers/chromium",) if os.path.exists(c)), None)).new_page(viewport={"width": 1920, "height": 1080})
        pg.set_content(f'<body style="margin:0">{open(os.path.join(tmp, "t.svg")).read()}</body>')
        pg.screenshot(path=os.path.join(tmp, "t.png"))
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", os.path.join(tmp, "t.png"), "-vf", "scale=1280:720:flags=lanczos", OUTPNG], check=True)
