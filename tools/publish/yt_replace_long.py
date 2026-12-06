"""Replace one already uploaded, still PRIVATE + scheduled video with a re-rendered MP4 from Drive.
Keeps title, description, tags, category, language, publishAt (same slot) and playlist membership (same position), keeps the old thumbnail,
then deletes the old video. YouTube cannot swap the file of an existing video, so this uploads a new one first and deletes the old one last.
Env: OLD_VIDEO_ID, DRIVE_FILE (path under ROOT_ID, e.g. "Miya's Note/01. Life & History/13_x/x.mp4"), DRY_RUN=1 (plan only), ROOT_ID,
     YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN (rclone configured). Never prints secrets. End screen is lost (manual in Studio)."""
import os, sys, time, subprocess, urllib.request, datetime as dt
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from googleapiclient.errors import HttpError

OLD = os.environ["OLD_VIDEO_ID"].strip()
DRIVE = os.environ["DRIVE_FILE"].strip()
DRY = os.environ.get("DRY_RUN") == "1"
ROOT = os.environ.get("ROOT_ID", "")
creds = Credentials(None, refresh_token=os.environ["YT_REFRESH_TOKEN"], token_uri="https://oauth2.googleapis.com/token",
    client_id=os.environ["YT_CLIENT_ID"], client_secret=os.environ["YT_CLIENT_SECRET"], scopes=["https://www.googleapis.com/auth/youtube"])
creds.refresh(Request())
yt = build("youtube", "v3", credentials=creds)

items = yt.videos().list(part="snippet,status,contentDetails", id=OLD).execute().get("items", [])
if not items: sys.exit("old video not found: " + OLD)
old = items[0]; sn, st = old["snippet"], old["status"]
pa = st.get("publishAt")
if st.get("privacyStatus") != "private" or not pa: sys.exit("old video is not private + scheduled; refusing")
when = dt.datetime.fromisoformat(pa.replace("Z", "+00:00"))
if when < dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=45): sys.exit("publish time is too close or in the past: " + pa)
print("old:", OLD, "|", sn["title"], "| publishAt", pa, "| duration", old["contentDetails"]["duration"])

# playlists that contain the old video
memb = []
tok = None
while True:
    r = yt.playlists().list(part="snippet", mine=True, maxResults=50, pageToken=tok).execute()
    for p in r.get("items", []):
        t2 = None
        while True:
            q = yt.playlistItems().list(part="snippet", playlistId=p["id"], maxResults=50, pageToken=t2).execute()
            for i in q.get("items", []):
                if i["snippet"]["resourceId"]["videoId"] == OLD:
                    memb.append((p["id"], p["snippet"]["title"], i["snippet"].get("position", 0)))
            t2 = q.get("nextPageToken")
            if not t2: break
    tok = r.get("nextPageToken")
    if not tok: break
print("playlists:", [(m[1], m[2]) for m in memb])
th = sn.get("thumbnails", {})
th_url = (th.get("maxres") or th.get("standard") or th.get("high") or {}).get("url")
print("keep thumbnail:", bool(th_url), "| drive file:", DRIVE)
if DRY: print("DRY RUN only."); sys.exit(0)

new = os.environ.get("NEW_VIDEO_ID", "").strip()  # resume: skip upload
if new:
    print("resuming with existing new video:", new)
else:
    local = "/tmp/replace_long.mp4"
    subprocess.run(["rclone", "copyto", f"gdrive:{DRIVE}", local, "--drive-root-folder-id", ROOT], check=True)
    body = {"snippet": {"title": sn["title"], "description": sn.get("description", ""), "tags": sn.get("tags", []),
                        "categoryId": sn.get("categoryId", "27"), "defaultLanguage": sn.get("defaultLanguage", "en"),
                        "defaultAudioLanguage": sn.get("defaultAudioLanguage", "en")},
            "status": {"privacyStatus": "private", "publishAt": pa, "selfDeclaredMadeForKids": False, "embeddable": True,
                       "publicStatsViewable": True, "license": st.get("license", "youtube")}}
    req = yt.videos().insert(part="snippet,status", body=body, media_body=MediaFileUpload(local, chunksize=16 * 1024 * 1024, resumable=True))
    resp = None
    while resp is None:
        for retry in range(4):
            try:
                _, resp = req.next_chunk(); break
            except HttpError as e:
                if 500 <= e.resp.status < 600 and retry < 3: time.sleep(2 ** (retry + 1)); continue
                raise
            except OSError:
                if retry < 3: time.sleep(2 ** (retry + 1)); continue
                raise
    new = resp["id"]
    print("uploaded new:", new)
    os.remove(local)
for pid, title, pos in memb:
    sn_pl = {"playlistId": pid, "resourceId": {"kind": "youtube#video", "videoId": new}}
    try:
        yt.playlistItems().insert(part="snippet", body={"snippet": dict(sn_pl, position=pos)}).execute()
    except HttpError as e:
        if e.resp.status != 400: raise
        yt.playlistItems().insert(part="snippet", body={"snippet": sn_pl}).execute()
    print("added to playlist:", title)
if th_url:
    try:
        png = "/tmp/old_thumb.jpg"
        urllib.request.urlretrieve(th_url, png)
        deadline = time.time() + 40 * 60
        while time.time() < deadline:
            d = yt.videos().list(part="processingDetails", id=new).execute()["items"][0].get("processingDetails", {})
            if d.get("processingStatus") in ("succeeded", "failed", "terminated"): break
            time.sleep(20)
        yt.thumbnails().set(videoId=new, media_body=MediaFileUpload(png)).execute()
        print("thumbnail kept")
    except Exception as e:
        print("WARN thumbnail not copied:", type(e).__name__, str(e)[:200])
yt.videos().delete(id=OLD).execute()
print("deleted old:", OLD, "| done. Studio: set end screen again; long thumbnail check.")
