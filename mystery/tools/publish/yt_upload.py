#!/usr/bin/env python3
"""Put one finished video on the Miya's Exit Interview channel: private + scheduled, one a day (guideline 22).
usage: yt_upload.py <slug> <folder with <slug>.mp4, .srt, _thumbnail.png, _metadata.txt> [--dry-run]
       yt_upload.py --check          only sign in and show the channel and the next free slot
       yt_upload.py --delete-old <slug> ...   delete the waiting uploads named in "replaces" of video.json, without a new one
env: LAB_YT_CLIENT_ID, LAB_YT_CLIENT_SECRET, LAB_YT_REFRESH_TOKEN (never printed). A title already on the channel is not uploaded again.
"""
import datetime as dt
import json
import os
import re
import sys
import time
from zoneinfo import ZoneInfo

HANDLE = "@miyasexitinterview"  # refuses any other channel, so a mixed-up key cannot post to Miya's Note
ET, HOUR = ZoneInfo("America/New_York"), 18  # 6 PM Eastern as on the banner = 08:00 KST (07:00 while US daylight time is on)
KST = dt.timezone(dt.timedelta(hours=9))


def next_slot(taken, now):
    """First 6 PM Eastern at least 2 hours away on a day without a video. taken: aware datetimes."""
    days = {t.astimezone(ET).date() for t in taken}
    day = now.astimezone(ET).date()
    while True:
        slot = dt.datetime(day.year, day.month, day.day, HOUR, tzinfo=ET)
        if slot - now >= dt.timedelta(hours=2) and day not in days:
            return slot
        day += dt.timedelta(days=1)


def metadata(path):
    text = open(path, encoding="utf-8").read()
    m = re.search(r"=== TITLE ===\s*(.+?)\s*=== DESCRIPTION ===\s*(.*)", text, re.S)
    if not m or "[[" in text:
        sys.exit("metadata: title or description missing, or a placeholder left")
    title, desc = m[1].strip(), m[2].strip().replace("<", "").replace(">", "")
    if len(title) > 100 or len(desc.encode()) > 4900:
        sys.exit("metadata: title over 100 characters or description over 4900 bytes")
    if "CC BY-SA 3.0" not in desc:
        sys.exit("metadata: the CC BY-SA 3.0 credit is missing (guideline 17-4)")
    return title, desc, ["Miya's Exit Interview"] + re.findall(r"#(\w+)", desc)[:7]


def connect():
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    names = ("LAB_YT_CLIENT_ID", "LAB_YT_CLIENT_SECRET", "LAB_YT_REFRESH_TOKEN")
    missing = [n for n in names if not os.environ.get(n, "").strip()]
    if missing:  # LAB_YT_CLIENT_* come from the YT_CLIENT_* secrets
        sys.exit(f"missing GitHub secrets: {', '.join(missing)}")
    cid, secret, token = (os.environ[n].strip() for n in names)
    creds = Credentials(None, refresh_token=token, client_id=cid, client_secret=secret, token_uri="https://oauth2.googleapis.com/token")
    creds.refresh(Request())
    yt = build("youtube", "v3", credentials=creds)
    ch = yt.channels().list(part="snippet,contentDetails", mine=True).execute()["items"][0]
    if ch["snippet"].get("customUrl", "").lower() != HANDLE:
        sys.exit(f"wrong channel: {ch['snippet']['title']}")
    return yt, ch["contentDetails"]["relatedPlaylists"]["uploads"]


def channel_videos(yt, uploads):
    """[(id, title, publish time or None)]; the uploads list alone can lag behind, so search is asked too."""
    from googleapiclient.errors import HttpError
    ids, token = [], None
    while True:
        try:
            r = yt.playlistItems().list(part="contentDetails", playlistId=uploads, maxResults=50, pageToken=token).execute()
        except HttpError as e:
            if e.resp.status == 404:  # an empty channel has no uploads list yet
                break
            raise
        ids += [i["contentDetails"]["videoId"] for i in r["items"]]
        token = r.get("nextPageToken")
        if not token:
            break
    r = yt.search().list(part="id", forMine=True, type="video", order="date", maxResults=50).execute()
    ids = list(dict.fromkeys(ids + [i["id"]["videoId"] for i in r.get("items", [])]))
    out = []
    for n in range(0, len(ids), 50):
        for v in yt.videos().list(part="snippet,status", id=",".join(ids[n:n + 50])).execute()["items"]:
            when = v["status"].get("publishAt") or (v["snippet"]["publishedAt"] if v["status"]["privacyStatus"] == "public" else None)
            out.append((v["id"], v["snippet"]["title"], dt.datetime.fromisoformat(when.replace("Z", "+00:00")) if when else None))
    return out


def upload(yt, path, body):
    from googleapiclient.errors import HttpError
    from googleapiclient.http import MediaFileUpload
    req = yt.videos().insert(part="snippet,status", body=body, media_body=MediaFileUpload(path, chunksize=32 << 20, resumable=True))
    res, tries = None, 0
    while res is None:
        try:
            _, res = req.next_chunk()
            tries = 0
        except (HttpError, OSError) as e:
            tries += 1
            if tries > 5 or (isinstance(e, HttpError) and e.resp.status < 500):
                raise
            time.sleep(2 ** tries)
    return res["id"]


def main():
    from googleapiclient.http import MediaFileUpload
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    yt, uploads = connect()
    videos = channel_videos(yt, uploads)
    slot = next_slot([t for _, _, t in videos if t], dt.datetime.now(dt.timezone.utc))
    print(f"channel OK, {len(videos)} videos, next free slot {slot:%Y-%m-%d %H:%M} ET = {slot.astimezone(KST):%Y-%m-%d %H:%M} KST")
    if "--check" in sys.argv:
        return
    if "--delete-old" in sys.argv:
        return delete_old(yt, args)
    slug, folder = args
    f = lambda end: os.path.join(folder, slug + end)  # noqa: E731
    title, desc, tags = metadata(f("_metadata.txt"))
    for end in (".mp4", ".srt", "_thumbnail.png"):
        if not os.path.getsize(f(end)):
            sys.exit(f"empty file: {slug}{end}")
    old = replaced(yt, slug, title)
    if old:
        slot = old["slot"]
        print(f"replaces https://youtu.be/{old['id']}, same time {slot.astimezone(KST):%Y-%m-%d %H:%M} KST")
    same = [v for v, t, _ in videos if t.strip().lower() == title.lower() and not (old and v == old["id"])]
    if same:
        return print(f"already on the channel, nothing uploaded: {title} https://youtu.be/{same[0]}")
    if "--dry-run" in sys.argv:
        return print(f"dry run: {title}")
    vid = upload(yt, f(".mp4"), {
        "snippet": {"title": title, "description": desc, "tags": tags, "categoryId": "24", "defaultLanguage": "en", "defaultAudioLanguage": "en"},
        "status": {"privacyStatus": "private", "publishAt": slot.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                   "selfDeclaredMadeForKids": False, "embeddable": True, "license": "youtube"}})
    print(f"uploaded: {title} https://youtu.be/{vid} scheduled {slot.astimezone(KST):%Y-%m-%d %H:%M} KST")
    bad = 0
    steps = {
        "captions": lambda: yt.captions().insert(part="snippet", body={"snippet": {"videoId": vid, "language": "en", "name": ""}}, media_body=MediaFileUpload(f(".srt"), mimetype="application/octet-stream")).execute(),
        "playlist": lambda: add_to_playlist(yt, vid),
        "thumbnail": lambda: thumbnail(yt, vid, f("_thumbnail.png"))}
    for name, step in steps.items():  # the video is already up; a failure here is reported and fixed by hand
        try:
            step()
            print(f"{name}: OK")
        except Exception as e:
            bad += name != "captions"  # subtitles are burned in anyway; the key may lack the caption permission
            print(f"::warning::{name} failed: {type(e).__name__} {str(e)[:200]}")
    if old:
        remove_old(yt, old["id"], vid)
    sys.exit(bool(bad))


def replaced(yt, slug, title):
    """video.json "replaces": an earlier upload of this video that is still private and waiting. The new one takes its time, then the old one is deleted (only with miya's OK, guideline 22-3)."""
    cfg = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "videos", slug, "video.json")
    vid = json.load(open(cfg, encoding="utf-8")).get("replaces") if os.path.exists(cfg) else None
    found = yt.videos().list(part="snippet,status", id=vid).execute()["items"] if vid else []
    if not found:
        return None
    v = found[0]
    when = v["status"].get("publishAt")
    slot = dt.datetime.fromisoformat(when.replace("Z", "+00:00")) if when else None
    if v["snippet"]["title"].strip().lower() != title.lower() or v["status"]["privacyStatus"] != "private" or not slot or slot - dt.datetime.now(dt.timezone.utc) < dt.timedelta(minutes=30):
        sys.exit(f"{vid} cannot be replaced: other title, already public, or less than 30 minutes left")
    return {"id": vid, "slot": slot}


def delete_old(yt, slugs):
    """Every id is checked first (private, still scheduled); one that does not fit stops the whole run before anything is deleted."""
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "videos")
    ids = {json.load(open(os.path.join(here, s, "video.json"), encoding="utf-8"))["replaces"]: s for s in slugs}
    found = {v["id"]: v for v in yt.videos().list(part="snippet,status", id=",".join(ids)).execute()["items"]}
    for vid, slug in ids.items():
        v = found.get(vid)
        if not v:
            print(f"{slug}: {vid} is already gone")
        elif v["status"]["privacyStatus"] != "private" or not v["status"].get("publishAt"):
            sys.exit(f"{slug}: {vid} is not a private scheduled video, nothing deleted")
    for vid, v in found.items():
        yt.videos().delete(id=vid).execute()
        print(f"deleted {vid} {v['status']['publishAt']} {v['snippet']['title']}")


def remove_old(yt, old, new):
    """Deletes the old one only when the new one is processed and scheduled."""
    v = yt.videos().list(part="status,processingDetails", id=new).execute()["items"]
    done = v and v[0]["status"].get("publishAt") and v[0].get("processingDetails", {}).get("processingStatus") == "succeeded"
    if not done:
        return print(f"::warning::{old} kept: the new video is not ready, delete the old one by hand")
    yt.videos().delete(id=old).execute()
    print(f"deleted the old video {old}")


def add_to_playlist(yt, vid, name="Incident Logs"):
    lists = {p["snippet"]["title"]: p["id"] for p in yt.playlists().list(part="snippet", mine=True, maxResults=50).execute()["items"]}
    pid = lists.get(name) or yt.playlists().insert(part="snippet,status", body={"snippet": {"title": name, "defaultLanguage": "en"}, "status": {"privacyStatus": "public"}}).execute()["id"]
    if not lists.get(name):
        time.sleep(20)  # a new playlist answers 409 for a moment
    yt.playlistItems().insert(part="snippet", body={"snippet": {"playlistId": pid, "resourceId": {"kind": "youtube#video", "videoId": vid}}}).execute()


def thumbnail(yt, vid, png):
    """Set after processing: YouTube's own frame overwrites an earlier one (seen on Miya's Note)."""
    from googleapiclient.http import MediaFileUpload
    end = time.time() + 40 * 60
    while time.time() < end:
        v = yt.videos().list(part="processingDetails", id=vid).execute()["items"]
        if v and v[0].get("processingDetails", {}).get("processingStatus") in ("succeeded", "failed", "terminated"):
            break
        time.sleep(30)
    yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(png)).execute()


if __name__ == "__main__":
    main()
