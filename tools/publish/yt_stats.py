"""Weekly channel stats -> stats/yt_stats_<date>.csv (per video, from 2026-10-30 to today).
Env: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN. Never prints secrets.
Also writes yt_traffic_<date>.csv (traffic sources per day) and yt_summary_<date>.md (weekly summary).
Skips writing new files when the stats rows are identical to the previous snapshot (API 2-3 day lag)."""
import os, re, io, csv, sys, datetime as dt, pathlib
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

START = "2026-10-30"
KST = dt.timezone(dt.timedelta(hours=9))
METRICS = "views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,subscribersGained,likes"


def parse_dur(s):
    m = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", s or "")
    if not m:
        return 0
    return int(m.group(1) or 0) * 3600 + int(m.group(2) or 0) * 60 + int(m.group(3) or 0)


def fmt_metric(idx, val):
    # idx in METRICS: 0 views, 1 mins, 2 avd, 3 avp, 4 subs, 5 likes
    if idx == 3:
        return round(float(val), 2)
    if idx == 2:
        return round(float(val), 1)
    return val


creds = Credentials(None, refresh_token=os.environ["YT_REFRESH_TOKEN"],
    token_uri="https://oauth2.googleapis.com/token", client_id=os.environ["YT_CLIENT_ID"],
    client_secret=os.environ["YT_CLIENT_SECRET"])
creds.refresh(Request())
an = build("youtubeAnalytics", "v2", credentials=creds)
yt = build("youtube", "v3", credentials=creds)
today = dt.datetime.now(KST).date().isoformat()

try:
    r = an.reports().query(ids="channel==MINE", startDate=START, endDate=today, metrics=METRICS,
                           dimensions="video", sort="-views", maxResults=200).execute()
except HttpError as e:
    print("API error", e.resp.status, str(e)[:300]); sys.exit(1)

rows = r.get("rows", [])
info = {}
for k in range(0, len(rows), 50):
    ids = ",".join(x[0] for x in rows[k:k+50])
    try:
        items = yt.videos().list(part="snippet,contentDetails,status", id=ids).execute().get("items", [])
    except HttpError as e:
        print("videos API error", e.resp.status, str(e)[:300])
        if e.resp.status in (403, 429):
            break
        continue
    for v in items:
        info[v["id"]] = (v["snippet"]["title"], v["contentDetails"]["duration"],
                         v["snippet"].get("publishedAt", ""), v["status"].get("publishAt", ""))

out = pathlib.Path("stats"); out.mkdir(exist_ok=True)
buf = io.StringIO()
w = csv.writer(buf)
w.writerow(["video_id", "kind", "title", "duration", "published", "scheduled"] + METRICS.split(","))
parsed = []
for x in rows:
    t = info.get(x[0], ("", "", "", ""))
    dur_s = parse_dur(t[1])
    kind = "long" if dur_s >= 300 else "short"
    ms = [fmt_metric(i, v) for i, v in enumerate(x[1:])]
    w.writerow([x[0], kind, t[0], t[1], t[2], t[3]] + ms)
    parsed.append(dict(id=x[0], kind=kind, title=t[0], dur=t[1], pub=t[2],
                       views=int(ms[0]), mins=float(ms[1]), avd=float(ms[2]),
                       avp=float(ms[3]), subs=int(ms[4]), likes=int(ms[5])))

csv_text = buf.getvalue()
prev_files = sorted(p for p in out.glob("yt_stats_*.csv") if p.name != f"yt_stats_{today}.csv")
prev_map = {}
if prev_files:
    prev_path = prev_files[-1]
    if prev_path.read_text(encoding="utf-8") == csv_text:
        print("unchanged since", prev_path.name, "(skipping duplicate snapshot)")
        sys.exit(0)
    with open(prev_path, encoding="utf-8") as pf:
        for pr in csv.DictReader(pf):
            prev_map[pr["video_id"]] = int(pr.get("views") or 0)

f = out / f"yt_stats_{today}.csv"
f.write_text(csv_text, encoding="utf-8")
print("wrote", f, len(rows), "videos")

# ---- traffic sources per day ----
tr_rows = []
try:
    tr = an.reports().query(ids="channel==MINE", startDate=START, endDate=today,
                            metrics="views,estimatedMinutesWatched",
                            dimensions="day,insightTrafficSourceType", sort="day").execute()
    tr_rows = tr.get("rows", [])
    g = out / f"yt_traffic_{today}.csv"
    with open(g, "w", newline="", encoding="utf-8") as fh:
        tw = csv.writer(fh)
        tw.writerow([h["name"] for h in tr["columnHeaders"]]); tw.writerows(tr_rows)
    print("wrote", g, len(tr_rows), "rows")
except HttpError as e:
    print("yt_traffic NOT AVAILABLE:", e.resp.status, str(e)[:200])

# ---- weekly summary markdown ----
def summarize(grp):
    tv = sum(x["views"] for x in grp)
    tm = sum(x["mins"] for x in grp)
    ts = sum(x["subs"] for x in grp)
    wavp = sum(x["avp"] * x["views"] for x in grp) / max(tv, 1)
    wavd = sum(x["avd"] * x["views"] for x in grp) / max(tv, 1)
    return len(grp), tv, tm, wavd, wavp, ts

longs = [x for x in parsed if x["kind"] == "long"]
shorts = [x for x in parsed if x["kind"] == "short"]
md = [f"# YouTube Weekly Summary ({today})", "",
      "| Kind | Videos | Views | Watch mins | wAVD (s) | wAVP (%) | Subs |",
      "|---|---:|---:|---:|---:|---:|---:|"]
for label, grp in (("Long", longs), ("Short", shorts)):
    n, tv, tm, wavd, wavp, ts = summarize(grp)
    md.append(f"| {label} | {n} | {tv} | {tm:.0f} | {wavd:.1f} | {wavp:.1f}% | {ts} |")

if prev_map:
    deltas = sorted(((x["views"] - prev_map.get(x["id"], 0), x) for x in parsed), key=lambda z: -z[0])
    top_d = [(d, x) for d, x in deltas[:8] if d > 0]
    if top_d:
        md += ["", "## Top Growth Since Previous Snapshot",
               "| Delta | Total | Kind | AVP | Title |", "|---:|---:|---|---:|---|"]
        for d, x in top_d:
            md.append(f"| +{d} | {x['views']} | {x['kind']} | {x['avp']:.1f}% | {x['title']} |")

low_long = [x for x in longs if x["views"] >= 10 and x["avp"] < 20.0]
if low_long:
    md += ["", "## Long-Form Early Drop Alerts (AVP < 20%, views >= 10)"]
    for x in sorted(low_long, key=lambda z: z["avp"]):
        md.append(f"- `{x['pub'][:10]}` **{x['title']}**: {x['views']} views, AVD {x['avd']:.0f}s, AVP {x['avp']:.1f}%")

if tr_rows:
    by_src = {}
    for _, src, v, m in tr_rows:
        s = by_src.setdefault(src, [0, 0])
        s[0] += int(v); s[1] += int(m)
    tot_v = max(sum(v for v, _ in by_src.values()), 1)
    md += ["", "## Traffic Sources (Cumulative)", "| Source | Views | Share | Mins |", "|---|---:|---:|---:|"]
    for src, (v, m) in sorted(by_src.items(), key=lambda z: -z[1][0]):
        md.append(f"| {src} | {v} | {v / tot_v * 100:.1f}% | {m} |")

sf = out / f"yt_summary_{today}.md"
sf.write_text("\n".join(md) + "\n", encoding="utf-8")
print("wrote", sf)
