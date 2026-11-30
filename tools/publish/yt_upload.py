"""Upload videos to YouTube as PRIVATE + scheduled (miya publishes / sets the long thumbnail and end screen in Studio).
Called by .github/workflows/youtube-upload.yml AFTER miya OK'd the rendered video (render/.upload).
Env: SLUGS_JSON  ([{"slug":..,"n":..}, ...]; n<=0 rows are ignored unless UPLOAD_EXISTING=true), ROOT_ID, YT_CLIENT_ID, YT_CLIENT_SECRET,
     YT_REFRESH_TOKEN (rclone is already configured). Never prints secrets.
Rules (2026-11-22, from the channel as miya uploaded it): see docs/guideline/22-youtube-upload.md
  - category 27, language en, not made for kids, license youtube, embeddable, stats public
  - long -> playlist "Deep Dives - ...", short -> "Bite-Sized Knowledge - ..." (found by name: Deep/Bite + Life/Space)
  - 01.* Drive folder = Life, 02.* = Space
  - hashtags "#Miya's Note #tag..." ; tags = "Miya's Note" + hashtags; description without < >, max 4900 bytes
  - videos alternate Life / Space (starting opposite to the last scheduled long)
  - slots: Tue/Thu/Sat/Sun (KST), long 07:00, shorts 08:00 11:00 14:00 17:00 20:00; next date after the last scheduled video
  - short thumbnail (<name>_thumbnail_A.png) is set after YouTube finished processing; LONG thumbnail and end screen stay manual (miya)
  - a title that already exists on the channel is skipped (no duplicate uploads)"""
import os, re, sys, json, glob, time, http.client, subprocess, datetime as dt, pathlib
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from googleapiclient.errors import HttpError
try:
    import httplib2
    NET_ERRS = (OSError, http.client.HTTPException, httplib2.HttpLib2Error)
except ImportError:
    NET_ERRS = (OSError, http.client.HTTPException)

KST = dt.timezone(dt.timedelta(hours=9))
DAYS = {1, 3, 5, 6}                       # Tue Thu Sat Sun (Mon=0)
SHORT_T = {1: (8, 0), 2: (11, 0), 3: (14, 0), 4: (17, 0), 5: (20, 0)}
creds = Credentials(None, refresh_token=os.environ["YT_REFRESH_TOKEN"],
    token_uri="https://oauth2.googleapis.com/token", client_id=os.environ["YT_CLIENT_ID"],
    client_secret=os.environ["YT_CLIENT_SECRET"], scopes=["https://www.googleapis.com/auth/youtube"])
creds.refresh(Request())
yt = build("youtube", "v3", credentials=creds)
ROOT = os.environ.get("ROOT_ID", "")

def cat_of(text):
    t = text.lower()
    return "life" if "life" in t else "space" if "space" in t else "?"

# ---- channel state ----
playlists, titles, title_publish_at, last, lastlong = {}, set(), {}, None, None   # playlists: (kind, cat) -> id; lastlong = (time, cat) of the latest scheduled LONG
long_vid_cat = {}
pl_tok = None
while True:
    pl_res = yt.playlists().list(part="snippet", mine=True, maxResults=50, pageToken=pl_tok).execute()
    for p in pl_res.get("items", []):
        pt = p["snippet"]["title"]
        kind = "long" if pt.lower().startswith("deep") else "short" if pt.lower().startswith("bite") else None
        if kind:
            cat = cat_of(pt)
            playlists[(kind, cat)] = p["id"]
            if kind == "long":
                tok = None
                while True:
                    r = yt.playlistItems().list(part="snippet", playlistId=p["id"], maxResults=50, pageToken=tok).execute()
                    for i in r.get("items", []):
                        long_vid_cat[i["snippet"]["resourceId"]["videoId"]] = cat
                    tok = r.get("nextPageToken")
                    if not tok: break
    pl_tok = pl_res.get("nextPageToken")
    if not pl_tok: break

upload_ids = []
ch_items = yt.channels().list(part="contentDetails", mine=True).execute().get("items", [])
uploads_pl = ch_items[0]["contentDetails"]["relatedPlaylists"]["uploads"] if ch_items else None
if uploads_pl:
    tok = None
    while True:
        r = yt.playlistItems().list(part="snippet", playlistId=uploads_pl, maxResults=50, pageToken=tok).execute()
        upload_ids += [i["snippet"]["resourceId"]["videoId"] for i in r.get("items", [])]
        tok = r.get("nextPageToken")
        if not tok: break
all_ids = list(dict.fromkeys(upload_ids + list(long_vid_cat.keys())))
for k in range(0, len(all_ids), 50):
    for v in yt.videos().list(part="snippet,status", id=",".join(all_ids[k:k+50])).execute().get("items", []):
        tkey = v["snippet"]["title"].strip().lower()
        titles.add(tkey)
        pa = v.get("status", {}).get("publishAt")
        if pa:
            t = dt.datetime.fromisoformat(pa.replace("Z", "+00:00")).astimezone(KST)
            title_publish_at[tkey] = t
            if last is None or t > last: last = t
            if v["id"] in long_vid_cat and (lastlong is None or t > lastlong[0]):
                lastlong = (t, long_vid_cat[v["id"]])
tomorrow = (dt.datetime.now(KST) + dt.timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0)
cur = max(tomorrow, (last + dt.timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0)) if last else tomorrow
def next_date():
    global cur
    while cur.weekday() not in DAYS: cur += dt.timedelta(days=1)
    d = cur; cur += dt.timedelta(days=1); return d
print("playlists:", sorted(f"{k[0]}-{k[1]}" for k in playlists))
print("last scheduled (KST):", last, "| next free date starts at", cur.date())

def sh(*a): subprocess.run(a, check=True)
def meta(p):
    t = pathlib.Path(p).read_text(encoding="utf-8")
    m = re.search(r"=== TITLE ===\s*(.+?)\s*=== DESCRIPTION ===\s*(.*)", t, re.S)
    return m.group(1).strip(), m.group(2).strip()
def desc_tags(d):
    d = d.replace("#MiyasNote", "#Miya's Note")
    d = d.replace("<", "").replace(">", "")
    out, seen = ["Miya's Note"], {"miya's note", "miya"}
    for h in re.findall(r"#([A-Za-z0-9]+)", d):
        if h.lower() not in seen: seen.add(h.lower()); out.append(h)
    while len(d.encode("utf-8")) > 4900: d = d[:-50]
    return d, out[:8]

rows = json.loads(os.environ["SLUGS_JSON"])
existing_ok = os.environ.get("UPLOAD_EXISTING") == "true"
groups = {}
for r in rows:
    if int(r["n"]) <= 0 and not existing_ok: continue
    m = re.match(r"^(.*)-short([0-9]?)$", r["slug"])
    base, num = (m.group(1), int(m.group(2) or 1)) if m else (r["slug"], 0)
    groups.setdefault(base, []).append((num, r["slug"]))
# ---- order: Life / Space alternate, starting with the category that did NOT have the last scheduled long ----
def gcat(items):
    f = f"render/{items[0][1]}/.dest"
    dest = pathlib.Path(f).read_text().strip() if os.path.exists(f) else ""
    return ("life" if "/01." in "/" + dest else "space" if "/02." in "/" + dest else "?"), dest
byc = {"life": [], "space": [], "?": []}
for base, items in groups.items():
    c, dest = gcat(sorted(items)); byc[c].append((dest, base, items))
for c in byc: byc[c].sort()          # Drive folder number order (NN_)
want = "space" if (lastlong and lastlong[1] == "life") else "life"
order = []
while byc["life"] or byc["space"]:
    pick = want if byc[want] else ("space" if want == "life" else "life")
    order.append(byc[pick].pop(0)[1:]); want = "space" if pick == "life" else "life"
order += [x[1:] for x in byc["?"]]
print("last long category:", lastlong[1] if lastlong else None, "| order:", [b for b, _ in order])
failed = 0
pending_thumbs = []   # (video id, png): set AFTER processing finished, else YouTube's own frame overwrites it (seen 2026-11-20)
for base, items in order:
    todo = []
    base_pub = None
    base_mf = sorted(glob.glob(f"render/{base}/deliver/*_metadata.txt"))
    if base_mf:
        try:
            base_title, _ = meta(base_mf[0])
            base_pub = title_publish_at.get(base_title.strip().lower())
        except Exception:
            pass
    for num, slug in sorted(items):
        mf = sorted(glob.glob(f"render/{slug}/deliver/*_metadata.txt"))
        if not mf: print("skip (no metadata):", slug); continue
        try:
            title, desc = meta(mf[0])
        except Exception as e:
            failed += 1; print("ERROR", slug, type(e).__name__, str(e)[:300]); continue
        tkey = title.strip().lower()
        if tkey in titles:
            print("skip (title exists):", title)
            if num == 0 and tkey in title_publish_at:
                base_pub = title_publish_at[tkey]
            continue
        todo.append((num, slug, title, desc))
    if not todo:
        continue
    now_kst = dt.datetime.now(KST)
    if base_pub is not None and base_pub > now_kst:
        day = base_pub.replace(hour=0, minute=0, second=0, microsecond=0)
    else:
        day = next_date()
    for num, slug, title, desc in todo:
        local = None
        try:
            dest = pathlib.Path(f"render/{slug}/.dest").read_text().strip() if os.path.exists(f"render/{slug}/.dest") else base
            outn = pathlib.Path(f"render/{slug}/.outname").read_text().strip() if os.path.exists(f"render/{slug}/.outname") else slug
            cat = "life" if "/01." in "/" + dest else "space" if "/02." in "/" + dest else "?"
            h, mi = SHORT_T.get(num, (10, 0)) if num else (7, 0)
            when = day.replace(hour=h, minute=mi)
            publish_at = when.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            local = f"/tmp/{slug}.mp4"
            sh("rclone", "copyto", f"gdrive:{dest}/{outn}.mp4", local, "--drive-root-folder-id", ROOT)
            d, tags = desc_tags(desc)
            body = {"snippet": {"title": title, "description": d, "tags": tags, "categoryId": "27",
                                "defaultLanguage": "en", "defaultAudioLanguage": "en"},
                    "status": {"privacyStatus": "private", "publishAt": publish_at, "selfDeclaredMadeForKids": False,
                               "embeddable": True, "publicStatsViewable": True, "license": "youtube"}}
            req = yt.videos().insert(part="snippet,status", body=body,
                                     media_body=MediaFileUpload(local, chunksize=16 * 1024 * 1024, resumable=True))
            resp = None
            while resp is None:
                for retry in range(4):
                    try:
                        _, resp = req.next_chunk()
                        break
                    except HttpError as e:
                        if 500 <= e.resp.status < 600 and retry < 3:
                            wait = 2 ** (retry + 1)
                            print(f"  WARN upload chunk HTTP {e.resp.status}, retry {retry + 1}/3 in {wait}s", flush=True)
                            time.sleep(wait)
                            continue
                        raise
                    except NET_ERRS as e:
                        if retry < 3:
                            wait = 2 ** (retry + 1)
                            print(f"  WARN upload chunk {type(e).__name__}, retry {retry + 1}/3 in {wait}s", flush=True)
                            time.sleep(wait)
                            continue
                        raise
            vid = resp["id"]; titles.add(title.strip().lower())
            if num == 0:
                title_publish_at[title.strip().lower()] = when
            print("uploaded:", title, "| scheduled", when.strftime("%Y-%m-%d %H:%M KST"), "|", vid)
            pl = playlists.get(("short" if num else "long", cat))
            if pl:
                yt.playlistItems().insert(part="snippet", body={"snippet": {"playlistId": pl,
                    "resourceId": {"kind": "youtube#video", "videoId": vid}}}).execute()
            else: print("  WARN no playlist for", "short" if num else "long", cat)
            if num:
                th = sorted(glob.glob(f"render/{slug}/deliver/*_thumbnail_A.png"))
                if th: pending_thumbs.append((vid, th[0]))
        except HttpError as e:
            failed += 1; print("API error", e.resp.status, str(e)[:300], "| slug", slug)
            if e.resp.status in (403, 429): sys.exit(1)   # quota: stop; the rest uploads when the same line is run again
        except Exception as e:
            failed += 1; print("ERROR", slug, type(e).__name__, str(e)[:300])
        finally:
            if local and os.path.exists(local):
                os.remove(local)
# ---- short thumbnails: wait until each video finished processing, then set (retry once if the portrait variant is missing) ----
def processed(v):
    items = yt.videos().list(part="processingDetails", id=v).execute().get("items", [])
    if not items:
        return False
    st = items[0].get("processingDetails", {})
    return st.get("processingStatus") in ("succeeded", "failed", "terminated")
def has_short_thumb(v):
    items = yt.videos().list(part="snippet", id=v).execute().get("items", [])
    if not items:
        return False
    return "shortsAspectRatio" in items[0].get("snippet", {}).get("thumbnails", {})
deadline = time.time() + 40 * 60
for vid, png in pending_thumbs:
    try:
        while not processed(vid) and time.time() < deadline: time.sleep(20)
        for attempt in (1, 2):
            yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(png)).execute()
            time.sleep(5)
            if has_short_thumb(vid): break
        print("thumbnail", "OK" if has_short_thumb(vid) else "NOT VISIBLE", vid)
    except HttpError as e:
        failed += 1; print("thumbnail API error", e.resp.status, str(e)[:200], vid)
        if e.resp.status in (403, 429): break
    except Exception as e:
        failed += 1; print("thumbnail ERROR", type(e).__name__, str(e)[:200], vid)
sys.exit(1 if failed else 0)
