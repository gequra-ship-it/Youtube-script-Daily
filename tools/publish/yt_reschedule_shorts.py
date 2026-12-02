"""Reschedule already-uploaded PRIVATE future-scheduled Shorts on the channel to 2-hour KST slots
(08:00, 10:00, 12:00, 14:00, 16:00 KST) grouped by their existing scheduled KST date.
Env: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN, optional DRY_RUN=1. Never prints secrets."""
import os, re, sys, collections, datetime as dt
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

KST = dt.timezone(dt.timedelta(hours=9))
SLOTS = [(8, 0), (10, 0), (12, 0), (14, 0), (16, 0)]
DRY = os.environ.get("DRY_RUN") == "1"


def parse_dur(s):
    m = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", s or "")
    if not m:
        return 0
    return int(m.group(1) or 0) * 3600 + int(m.group(2) or 0) * 60 + int(m.group(3) or 0)


creds = Credentials(
    None,
    refresh_token=os.environ["YT_REFRESH_TOKEN"],
    token_uri="https://oauth2.googleapis.com/token",
    client_id=os.environ["YT_CLIENT_ID"],
    client_secret=os.environ["YT_CLIENT_SECRET"],
    scopes=["https://www.googleapis.com/auth/youtube"],
)
creds.refresh(Request())
yt = build("youtube", "v3", credentials=creds)

ch = yt.channels().list(part="contentDetails", mine=True).execute()
uploads_pl = ch["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]

vids, tok = [], None
while True:
    r = yt.playlistItems().list(part="snippet", playlistId=uploads_pl, maxResults=50, pageToken=tok).execute()
    vids += [i["snippet"]["resourceId"]["videoId"] for i in r.get("items", [])]
    tok = r.get("nextPageToken")
    if not tok:
        break

# The uploads playlist can miss videos: add every channel playlist and a search over the channel's own videos.
n_up = len(vids)
tok = None
while True:
    r = yt.playlists().list(part="id", mine=True, maxResults=50, pageToken=tok).execute()
    for pl in r.get("items", []):
        t2 = None
        while True:
            q = yt.playlistItems().list(part="snippet", playlistId=pl["id"], maxResults=50, pageToken=t2).execute()
            vids += [i["snippet"]["resourceId"]["videoId"] for i in q.get("items", [])]
            t2 = q.get("nextPageToken")
            if not t2:
                break
    tok = r.get("nextPageToken")
    if not tok:
        break
n_pl = len(set(vids))
tok = None
while True:
    r = yt.search().list(part="id", forMine=True, type="video", maxResults=50, order="date", pageToken=tok).execute()
    vids += [i["id"]["videoId"] for i in r.get("items", [])]
    tok = r.get("nextPageToken")
    if not tok:
        break
vids = list(dict.fromkeys(vids))
print("DIAG ids: uploads", n_up, "| + playlists", n_pl, "| + search", len(vids))

now_utc = dt.datetime.now(dt.timezone.utc)
by_day = collections.defaultdict(list)
diag = collections.Counter()
diag_days = collections.defaultdict(lambda: [0, 0])
for k in range(0, len(vids), 50):
    res = yt.videos().list(part="snippet,contentDetails,status", id=",".join(vids[k:k+50])).execute()
    for v in res.get("items", []):
        st = v.get("status", {})
        pa = st.get("publishAt")
        _find = os.environ.get("FIND", "").strip().lower()
        if _find and _find in v["snippet"]["title"].lower():
            print("FOUND", v["id"], "|", v["snippet"]["title"], "| privacy:", st.get("privacyStatus"), "| publishAt:", pa, "| uploadStatus:", st.get("uploadStatus"), "| dur:", v.get("contentDetails", {}).get("duration"), "| publishedAt:", v["snippet"].get("publishedAt"))
        diag["total"] += 1
        diag["privacy=" + str(st.get("privacyStatus"))] += 1
        if pa:
            _t = dt.datetime.fromisoformat(pa.replace("Z", "+00:00")).astimezone(KST)
            diag["with_publishAt"] += 1
            if _t.astimezone(dt.timezone.utc) > now_utc:
                _long = parse_dur(v.get("contentDetails", {}).get("duration", "")) >= 300
                diag_days[_t.date()][1 if _long else 0] += 1
        if st.get("privacyStatus") != "private" or not pa:
            continue
        t_utc = dt.datetime.fromisoformat(pa.replace("Z", "+00:00"))
        if t_utc <= now_utc:
            continue
        dur_s = parse_dur(v.get("contentDetails", {}).get("duration", ""))
        if dur_s >= 300:
            continue  # long-form stays at 07:00 KST
        t_kst = t_utc.astimezone(KST)
        by_day[t_kst.date()].append((t_kst, v))

print("DIAG uploads playlist:", dict(diag))
print("DIAG future scheduled per KST day (shorts, longs):", {str(k): tuple(v) for k, v in sorted(diag_days.items())})
updated, skipped, failed = 0, 0, 0
for day in sorted(by_day):
    items = sorted(by_day[day], key=lambda x: (x[0], x[1]["id"]))
    print(f"=== {day.isoformat()} ({len(items)} scheduled short(s)) ===")
    for idx, (old_kst, v) in enumerate(items):
        h, mi = SLOTS[idx] if idx < len(SLOTS) else (16, 30 * (idx - len(SLOTS) + 1))
        new_kst = dt.datetime(day.year, day.month, day.day, h, mi, tzinfo=KST)
        if new_kst.astimezone(dt.timezone.utc) <= now_utc + dt.timedelta(minutes=5):
            print(f"  skip (target in past): {v['id']} {v['snippet']['title']} ({old_kst.strftime('%H:%M')} -> {new_kst.strftime('%H:%M')})")
            skipped += 1
            continue
        new_pa = new_kst.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        old_pa = v["status"]["publishAt"]
        if old_kst.hour == h and old_kst.minute == mi:
            print(f"  ok (already {h:02d}:{mi:02d} KST): {v['id']} | {v['snippet']['title']}")
            skipped += 1
            continue
        print(f"  {'DRY' if DRY else 'UPDATE'} {old_kst.strftime('%H:%M')} -> {h:02d}:{mi:02d} KST | {v['id']} | {v['snippet']['title']}")
        if DRY:
            updated += 1
            continue
        st = v["status"]
        body_status = {
            "privacyStatus": "private",
            "publishAt": new_pa,
            "selfDeclaredMadeForKids": st.get("selfDeclaredMadeForKids", False),
            "embeddable": st.get("embeddable", True),
            "publicStatsViewable": st.get("publicStatsViewable", True),
            "license": st.get("license", "youtube"),
        }
        try:
            yt.videos().update(part="status", body={"id": v["id"], "status": body_status}).execute()
            updated += 1
        except HttpError as e:
            failed += 1
            print("  API error", e.resp.status, str(e)[:300], "|", v["id"])
            if e.resp.status in (403, 429):
                sys.exit(1)

print(f"reschedule_shorts done: updated={updated}, skipped={skipped}, failed={failed}")
sys.exit(1 if failed else 0)
