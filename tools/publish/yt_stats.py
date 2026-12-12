"""Weekly channel stats -> stats/yt_stats_<date>.csv (per video, from 2026-10-30 to today).
Env: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN. Never prints secrets.
Also writes yt_traffic_<date>.csv (traffic sources per day) and yt_summary_<date>.md (weekly summary).
Skips writing new files when the stats rows are identical to the previous snapshot (API 2-3 day lag).
2026-12-12 additions:
- engaged_views column (Analytics API `engagedViews`).
- yt_retention_<date>.csv: audience retention curve per long video (Analytics API `audienceWatchRatio`,
  `relativeRetentionPerformance` by `elapsedVideoTimeRatio`).
- Thumbnail impressions + CTR from the YouTube Reporting API (report `channel_reach_basic_a1`).
  The Analytics API has no impressions metric. Reporting API daily files expire after 60 days, so every
  run appends them to yt_reach_daily.csv (kept), and writes per-video totals to yt_reach_<date>.csv.
  Needs: "YouTube Reporting API" enabled in the Cloud project of YT_CLIENT_ID, and a refresh token that
  includes the scope https://www.googleapis.com/auth/yt-analytics.readonly. Without them it prints why
  and the rest of the stats still run. The first run creates the reporting job; YouTube then makes the
  first files within about 48 hours, including the 30 days before the job was created."""
import os, re, io, csv, sys, datetime as dt, pathlib
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request, AuthorizedSession
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

START = "2026-10-30"
KST = dt.timezone(dt.timedelta(hours=9))
METRICS = "views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,subscribersGained,likes"
REACH_TYPE = "channel_reach_basic_a1"
REACH_DAILY = "yt_reach_daily.csv"      # date,video_id,impressions,clicks (cumulative, never pruned)
REACH_INDEX = "yt_reach_reports.txt"    # <startTime> <createTime> of each report file already merged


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
out = pathlib.Path("stats"); out.mkdir(exist_ok=True)


def collect_reach():
    """Merge new Reporting API reach files into stats/yt_reach_daily.csv. Returns True if the file exists."""
    daily_p, index_p = out / REACH_DAILY, out / REACH_INDEX
    try:
        rep = build("youtubereporting", "v1", credentials=creds)
        jobs = rep.jobs().list().execute().get("jobs", [])
        job = next((j for j in jobs if j.get("reportTypeId") == REACH_TYPE), None)
        if not job:
            job = rep.jobs().create(body={"reportTypeId": REACH_TYPE, "name": "miyas-note-reach"}).execute()
            print("created Reporting API job", REACH_TYPE, "- first files in ~48h (with 30 days of history)")
            return daily_p.exists()
        reports, tok = [], None
        while True:
            resp = rep.jobs().reports().list(jobId=job["id"], pageToken=tok).execute()
            reports += resp.get("reports", [])
            tok = resp.get("nextPageToken")
            if not tok:
                break
    except HttpError as e:
        print("reach (impressions/CTR) NOT AVAILABLE:", e.resp.status, str(e)[:200])
        print("  needs: YouTube Reporting API enabled in the Cloud project + refresh token with yt-analytics.readonly scope")
        return daily_p.exists()

    # a backfill file replaces an earlier one for the same day: keep the newest per startTime
    newest = {}
    for r in reports:
        k = r["startTime"]
        if k not in newest or r["createTime"] > newest[k]["createTime"]:
            newest[k] = r
    done = {}
    if index_p.exists():
        for line in index_p.read_text(encoding="utf-8").split("\n"):
            if line.strip():
                a, b = line.split()
                done[a] = b
    todo = [r for k, r in sorted(newest.items()) if done.get(k, "") < r["createTime"]]
    if not todo:
        print("reach: no new report files")
        return daily_p.exists()

    rows = {}
    if daily_p.exists():
        with open(daily_p, encoding="utf-8") as fh:
            for d in csv.DictReader(fh):
                rows[(d["date"], d["video_id"])] = [float(d["impressions"]), float(d["clicks"])]
    sess = AuthorizedSession(creds)
    for r in todo:
        resp = sess.get(r["downloadUrl"], timeout=120)
        if resp.status_code != 200:
            print("reach download failed", resp.status_code, r["startTime"][:10]); continue
        recs = list(csv.DictReader(io.StringIO(resp.text)))
        ctrs = [float(x.get("video_thumbnail_impressions_ctr") or 0) for x in recs]
        scale = 100.0 if ctrs and max(ctrs) > 1 else 1.0   # CTR given as percent or as ratio
        file_rows = {}
        for x in recs:
            d = x.get("date", "")
            d = f"{d[:4]}-{d[4:6]}-{d[6:8]}" if len(d) == 8 else d
            imp = float(x.get("video_thumbnail_impressions") or 0)
            ctr = float(x.get("video_thumbnail_impressions_ctr") or 0) / scale
            acc = file_rows.setdefault((d, x.get("video_id", "")), [0.0, 0.0])
            acc[0] += imp; acc[1] += imp * ctr
        days = {k[0] for k in file_rows}
        rows = {k: v for k, v in rows.items() if k[0] not in days}   # replace those days (backfill)
        rows.update(file_rows)
        done[r["startTime"]] = r["createTime"]
    with open(daily_p, "w", newline="", encoding="utf-8") as fh:
        cw = csv.writer(fh)
        cw.writerow(["date", "video_id", "impressions", "clicks"])
        for (d, v), (imp, clk) in sorted(rows.items()):
            cw.writerow([d, v, int(round(imp)), round(clk, 2)])
    index_p.write_text("".join(f"{a} {b}\n" for a, b in sorted(done.items())), encoding="utf-8")
    print("reach: merged", len(todo), "report files into", daily_p)
    return True


has_reach = collect_reach()

try:
    r = an.reports().query(ids="channel==MINE", startDate=START, endDate=today, metrics=METRICS,
                           dimensions="video", sort="-views", maxResults=200).execute()
except HttpError as e:
    print("API error", e.resp.status, str(e)[:300]); sys.exit(1)

rows = r.get("rows", [])
engaged = {}
try:
    er = an.reports().query(ids="channel==MINE", startDate=START, endDate=today, metrics="engagedViews",
                            dimensions="video", sort="-engagedViews", maxResults=200).execute()
    engaged = {x[0]: x[1] for x in er.get("rows", [])}
except HttpError as e:
    print("engagedViews NOT AVAILABLE:", e.resp.status, str(e)[:200])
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

buf = io.StringIO()
w = csv.writer(buf)
w.writerow(["video_id", "kind", "title", "duration", "published", "scheduled"] + METRICS.split(",") + ["engagedViews"])
parsed = []
for x in rows:
    t = info.get(x[0], ("", "", "", ""))
    dur_s = parse_dur(t[1])
    kind = "long" if dur_s >= 300 else "short"
    ms = [fmt_metric(i, v) for i, v in enumerate(x[1:])]
    w.writerow([x[0], kind, t[0], t[1], t[2], t[3]] + ms + [engaged.get(x[0], "")])
    parsed.append(dict(id=x[0], kind=kind, title=t[0], dur=t[1], dur_s=dur_s, pub=t[2],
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

# ---- audience retention curve per long video ----
ret = {}   # video_id -> [(elapsed_ratio, watch_ratio, relative_perf)]
ret_rows = []
for x in parsed:
    if x["kind"] != "long" or x["views"] < 1:
        continue
    try:
        rr = an.reports().query(ids="channel==MINE", startDate=START, endDate=today,
                                metrics="audienceWatchRatio,relativeRetentionPerformance",
                                dimensions="elapsedVideoTimeRatio", filters=f"video=={x['id']}").execute()
    except HttpError as e:
        print("retention NOT AVAILABLE for", x["id"], e.resp.status, str(e)[:200])
        if e.resp.status in (403, 429):
            break
        continue
    pts = [(float(a), float(b), float(c)) for a, b, c in rr.get("rows", [])]
    if pts:
        ret[x["id"]] = pts
        for a, b, c in pts:
            ret_rows.append([x["id"], x["title"], a, round(a * x["dur_s"]), round(b, 4), round(c, 3)])
if ret_rows:
    rf = out / f"yt_retention_{today}.csv"
    with open(rf, "w", newline="", encoding="utf-8") as fh:
        rw = csv.writer(fh)
        rw.writerow(["video_id", "title", "elapsed_ratio", "elapsed_s", "audienceWatchRatio", "relativeRetentionPerformance"])
        rw.writerows(ret_rows)
    print("wrote", rf, len(ret), "videos")


def ret_at(vid, sec, dur_s):
    """(watch ratio, relative perf) at the curve point nearest to `sec` seconds, or None."""
    pts = ret.get(vid)
    if not pts or not dur_s or sec > dur_s:
        return None
    t = sec / dur_s
    return min(pts, key=lambda p: abs(p[0] - t))[1:]


# ---- thumbnail impressions + CTR per video (Reporting API, cumulative since START) ----
reach = {}   # video_id -> [impressions, clicks]
if has_reach and (out / REACH_DAILY).exists():
    with open(out / REACH_DAILY, encoding="utf-8") as fh:
        for d in csv.DictReader(fh):
            if d["date"] >= START:
                acc = reach.setdefault(d["video_id"], [0.0, 0.0])
                acc[0] += float(d["impressions"]); acc[1] += float(d["clicks"])
if reach:
    hf = out / f"yt_reach_{today}.csv"
    with open(hf, "w", newline="", encoding="utf-8") as fh:
        hw = csv.writer(fh)
        hw.writerow(["video_id", "kind", "title", "impressions", "ctr_pct", "views"])
        for x in sorted(parsed, key=lambda z: -reach.get(z["id"], [0])[0]):
            imp, clk = reach.get(x["id"], [0, 0])
            if imp:
                hw.writerow([x["id"], x["kind"], x["title"], int(imp), round(clk / imp * 100, 2), x["views"]])
    print("wrote", hf, len(reach), "videos")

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

if reach:
    md += ["", "## Thumbnail Impressions & CTR (since " + START + ", Reporting API)",
           "| Kind | Impressions | CTR |", "|---|---:|---:|"]
    for label, grp in (("Long", longs), ("Short", shorts)):
        imp = sum(reach.get(x["id"], [0, 0])[0] for x in grp)
        clk = sum(reach.get(x["id"], [0, 0])[1] for x in grp)
        md.append(f"| {label} | {imp:.0f} | {clk / imp * 100:.1f}% |" if imp else f"| {label} | 0 | - |")
    top_l = sorted((x for x in longs if reach.get(x["id"], [0])[0] >= 100), key=lambda z: -reach[z["id"]][0])[:10]
    if top_l:
        md += ["", "| Impressions | CTR | Views | Long title |", "|---:|---:|---:|---|"]
        for x in top_l:
            imp, clk = reach[x["id"]]
            md.append(f"| {imp:.0f} | {clk / imp * 100:.1f}% | {x['views']} | {x['title']} |")

if ret:
    md += ["", "## Long-Form Retention (share of viewers still watching; rel = vs similar YouTube videos, 0.5 = median)",
           "| 0:30 | 1:00 | 2:00 | rel @2:00 | Views | Title |", "|---:|---:|---:|---:|---:|---|"]
    for x in sorted((x for x in longs if x["id"] in ret and x["views"] >= 10), key=lambda z: -z["views"]):
        cells = []
        for sec in (30, 60, 120):
            p = ret_at(x["id"], sec, x["dur_s"])
            cells.append(f"{p[0] * 100:.0f}%" if p else "-")
        p2 = ret_at(x["id"], 120, x["dur_s"])
        md.append(f"| {' | '.join(cells)} | {p2[1]:.2f} | {x['views']} | {x['title']} |" if p2 else
                  f"| {' | '.join(cells)} | - | {x['views']} | {x['title']} |")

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
