#!/usr/bin/env python3
"""Put one finished video on the Miya's Exit Interview channel: private + scheduled, one on each weekday (guideline 22).
usage: yt_upload.py --check                    only sign in and show the channel and the next free slot
       yt_upload.py <slug> <folder> --dry-run  everything except the upload: files, metadata, same title on the channel, slot
       yt_upload.py <slug> <folder> --upload   the same, and uploads. Without one of the two nothing happens
folder: with <slug>.mp4, .srt, _thumbnail.png, _metadata.txt
env: LAB_YT_CLIENT_ID, LAB_YT_CLIENT_SECRET, LAB_YT_REFRESH_TOKEN (never printed)
exit: 0 done; 1 refused before anything went up (a title that is on the channel already, a bad file, a wrong channel);
      3 the day's quota or the upload limit is used up, nothing went up, try again tomorrow; 4 the video is up but the playlist or thumbnail is not
It never deletes and never changes a video that is on the channel. That is done by hand in Studio.
"""
import datetime as dt
import json
import os
import re
import sys
import time

HANDLE = "@miyasexitinterview"  # refuses any other channel, so a mixed-up key cannot post to Miya's Note


class Eastern(dt.tzinfo):
    """New York since 2007, summer time from the second Sunday of March to the first of November (Windows has no zone table of its own)"""
    def dst(self, t):
        sunday = lambda month, n: (d := dt.datetime(t.year, month, 1, 2)) + dt.timedelta(days=(6 - d.weekday()) % 7 + 7 * (n - 1))  # noqa: E731
        return dt.timedelta(hours=int(sunday(3, 2) <= t.replace(tzinfo=None) < sunday(11, 1)))

    def utcoffset(self, t):
        return dt.timedelta(hours=-5) + self.dst(t)

    def tzname(self, t):
        return "EDT" if self.dst(t) else "EST"


ET, HOUR, WEEKDAYS = Eastern(), 18, range(5)  # Monday to Friday, 6 PM Eastern as on the banner = 08:00 KST (07:00 while US daylight time is on)
KST = dt.timezone(dt.timedelta(hours=9))


def next_slot(taken, now):
    """First 6 PM Eastern at least 2 hours away, Monday to Friday, on a day without a video. taken: aware datetimes."""
    days = {t.astimezone(ET).date() for t in taken}
    day = now.astimezone(ET).date()
    while True:
        slot = dt.datetime(day.year, day.month, day.day, HOUR, tzinfo=ET)
        if slot - now >= dt.timedelta(hours=2) and day.weekday() in WEEKDAYS and day not in days:
            return slot
        day += dt.timedelta(days=1)


def parts(text):
    """(title, description) of a metadata file, None when it is not one"""
    m = re.search(r"=== TITLE ===\s*(.+?)\s*=== DESCRIPTION ===\s*(.*)", text, re.S)
    return (m[1].strip(), m[2].strip()) if m else None


def metadata_problems(text, final=True):
    """what is wrong with it; final=False: before the render, when the chapter times are still to come"""
    if not parts(text):
        return ["title or description missing (=== TITLE ===, === DESCRIPTION ===)"]
    title, desc = parts(text)
    out = []
    left = re.findall(r"\[\[.*?\]\]|TODO", text)
    if final and left or not final and left != ["[[CHAPTERS]]"]:
        out.append(f"placeholders: {left or 'none'}" + ("" if final else ", wanted exactly one [[CHAPTERS]]"))
    if "\n" in title or len(title) > 100:  # (script_check.py wants 60; this is where YouTube stops)
        out.append(f"the title must be one line of at most 100 characters, it has {len(title)}")
    if re.search(r"[<>]", title + desc):
        out.append("YouTube takes no < or > in a title or description")
    if len(desc.encode()) > 4900:
        out.append(f"the description has {len(desc.encode())} bytes, 4900 at most")
    if "CC BY-SA 3.0" not in desc or "scp-wiki.wikidot.com" not in desc:
        out.append("the SCP wiki and CC BY-SA 3.0 credit is missing (guideline 17-4)")
    if "AI voice" not in desc:
        out.append("the line about the synthetic narration (AI voice) is missing")
    tags = re.findall(r"#\w+", desc)
    if not tags or tags[0] != "#MiyasExitInterview":
        out.append("the hashtags must begin with #MiyasExitInterview")
    return out


def metadata(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    bad = metadata_problems(text)
    if bad:
        sys.exit("metadata: " + "; ".join(bad))
    title, desc = parts(text)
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


LIMITS = {"quotaExceeded": "the API quota of today", "uploadLimitExceeded": "the number of videos the channel may upload a day", "rateLimitExceeded": "the API rate"}


def limit(e):
    """what is used up, or None when the error is another one"""
    return next((why for key, why in LIMITS.items() if key in str(getattr(e, "content", "")) + str(e)), None)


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


def same_title(videos, title):
    """ids of the videos that have it: capitals, spaces and the kind of apostrophe do not count"""
    plain = lambda t: re.sub(r"\W+", " ", re.sub(r"['\u2018\u2019]", "", t.lower())).strip()  # noqa: E731
    return [v for v, t, _ in videos if plain(t) == plain(title)]


def files_of(slug, folder):
    """{end: path}; stops when one is missing or cannot be right"""
    out = {end: os.path.join(folder, slug + end) for end in (".mp4", ".srt", "_thumbnail.png", "_metadata.txt")}
    bad = [os.path.basename(p) for p in out.values() if not os.path.exists(p) or not os.path.getsize(p)]
    if bad:
        sys.exit(f"missing or empty: {', '.join(bad)}")
    if os.path.getsize(out["_thumbnail.png"]) >= 2 * 10 ** 6:
        sys.exit("the thumbnail has 2 MB or more: YouTube refuses it")
    cfg = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "videos", slug, "video.json")
    if os.path.exists(cfg):
        with open(cfg, encoding="utf-8") as f:
            about = json.load(f)
            if about.get("short"):
                sys.exit("a short piece made to try the tools with (video.json short): it is not for the channel")
            if about.get("replaces"):
                sys.exit('video.json "replaces" is no longer done here: nothing is deleted by a program. Take the old video down in Studio, remove the line, upload again')
    return out


def run(yt, uploads, slug=None, folder=None, really=False, now=None):
    """the whole thing for a signed-in channel; the exit code"""
    now = now or dt.datetime.now(dt.timezone.utc)
    if slug:
        f = files_of(slug, folder)
        title, desc, tags = metadata(f["_metadata.txt"])
    videos = channel_videos(yt, uploads)
    slot = next_slot([t for _, _, t in videos if t], now)
    print(f"channel OK, {len(videos)} videos, next free slot {slot:%a %Y-%m-%d %H:%M} ET = {slot.astimezone(KST):%Y-%m-%d %H:%M} KST")
    if not slug:
        return 0
    same = same_title(videos, title)
    if same:
        print(f"::error::ALREADY ON THE CHANNEL, nothing uploaded: {title} https://youtu.be/{same[0]} (a new version: take the old one down in Studio first)")
        return 1
    if not really:
        print(f"dry run, nothing uploaded: {title}")
        return 0
    try:
        vid = upload(yt, f[".mp4"], {
            "snippet": {"title": title, "description": desc, "tags": tags, "categoryId": "24", "defaultLanguage": "en", "defaultAudioLanguage": "en"},
            "status": {"privacyStatus": "private", "publishAt": slot.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                       "selfDeclaredMadeForKids": False, "embeddable": True, "license": "youtube"}})
    except Exception as e:
        if not limit(e):
            raise
        print(f"::error::NOT UPLOADED, used up: {limit(e)}. {title} is not on the channel; run the same line again tomorrow")
        return 3
    print(f"uploaded: {title} https://youtu.be/{vid} scheduled {slot.astimezone(KST):%Y-%m-%d %H:%M} KST")
    print(f"for docs/upload-log.md: | {slot.astimezone(KST):%Y-%m-%d} | {slug} | [{title}](https://youtu.be/{vid}) | | |")
    bad = 0
    steps = {"captions": lambda: captions(yt, vid, f[".srt"]), "playlist": lambda: add_to_playlist(yt, vid), "thumbnail": lambda: thumbnail(yt, vid, f["_thumbnail.png"])}
    for name, step in steps.items():  # the video is already up; a failure here is reported and fixed by hand
        try:
            step()
            print(f"{name}: OK")
        except Exception as e:
            bad += name != "captions"  # subtitles are burned in anyway; the key may lack the caption permission
            print(f"::warning::{name} failed: {type(e).__name__} {limit(e) or str(e)[:200]}")
    return 4 if bad else 0


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    args, flags = [a for a in sys.argv[1:] if not a.startswith("--")], {a for a in sys.argv[1:] if a.startswith("--")}
    if flags == {"--check"} and not args:
        sys.exit(run(*connect()))
    if len(args) != 2 or flags not in ({"--dry-run"}, {"--upload"}):
        sys.exit(__doc__)
    files_of(*args), metadata(os.path.join(args[1], args[0] + "_metadata.txt"))  # before anybody signs in
    sys.exit(run(*connect(), *args, really=flags == {"--upload"}))


def captions(yt, vid, srt):
    from googleapiclient.http import MediaFileUpload
    yt.captions().insert(part="snippet", body={"snippet": {"videoId": vid, "language": "en", "name": ""}}, media_body=MediaFileUpload(srt, mimetype="application/octet-stream")).execute()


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
