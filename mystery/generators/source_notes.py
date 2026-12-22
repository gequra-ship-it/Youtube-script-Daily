"""Turns miya's reference videos into story notes (topic and shape only, never sentences).
The script writer sees only these notes, not the reference's own wording."""
import json
import os
import re
import sys
import urllib.parse
import urllib.request

CHANNEL = "@monsterlab_k"  # miya's reference channel

RULES = """Make story notes from a reference video so that another writer, who never sees it, can write a completely new story.
Write short English notes, not sentences from the source:
- premise and theme
- what makes the first two minutes hold a listener (what is revealed, what is withheld)
- the order of turns and reveals, 6 to 12 steps
- the mood and pacing
- the 1 to 3 most surprising moments, and where they sit (percent of the running time)
Never quote or translate its sentences. Leave out names of people, characters, the channel, greetings and subscribe requests."""


def video_id(url):
    m = re.search(r"(?:v=|youtu\.be/|/shorts/|/live/)([\w-]{11})", url) or re.fullmatch(r"([\w-]{11})", url)
    if not m:
        sys.exit(f"not a YouTube video link: {url}")
    return m.group(1)


def api(path, **params):
    req = urllib.request.Request(f"https://www.googleapis.com/youtube/v3/{path}?{urllib.parse.urlencode(params)}",
                                 headers={"X-Goog-Api-Key": os.environ["YOUTUBE_API_KEY"]})
    with urllib.request.urlopen(req, timeout=30) as res:
        return json.load(res)


def title(vid):
    """Only for miya's record in the script header; the writer never sees it."""
    try:
        return api("videos", part="snippet", id=vid)["items"][0]["snippet"]["title"]
    except Exception as e:
        print(f"title unavailable for {vid}: {type(e).__name__}", file=sys.stderr)
        return "(제목 확인 실패)"


def seconds(iso):
    m = re.fullmatch(r"P(?:(\d+)D)?(?:T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?)?", iso)
    d, h, mi, s = (int(x or 0) for x in m.groups()) if m else (0, 0, 0, 0)
    return d * 86400 + h * 3600 + mi * 60 + s


def pick(used):
    """Most viewed not-yet-used single story (14-60 min: no shorts, no compilations) from the reference channel."""
    uploads = api("channels", part="contentDetails", forHandle=CHANNEL)["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
    ids, token = [], ""
    while True:
        page = api("playlistItems", part="contentDetails", playlistId=uploads, maxResults=50, pageToken=token)
        ids += [i["contentDetails"]["videoId"] for i in page["items"]]
        token = page.get("nextPageToken")
        if not token:
            break
    ids, found = [i for i in ids if i not in used], []
    for n in range(0, len(ids), 50):
        for v in api("videos", part="contentDetails,statistics", id=",".join(ids[n:n + 50]))["items"]:
            if 14 * 60 <= seconds(v["contentDetails"].get("duration", "")) <= 60 * 60:
                found.append((int(v["statistics"].get("viewCount", 0)), v["id"]))
    if not found:
        sys.exit("no unused reference video left")
    return max(found)[1]


def transcript(vid):
    try:
        from youtube_transcript_api import YouTubeTranscriptApi
        tracks = list(YouTubeTranscriptApi().list(vid))
        tracks.sort(key=lambda t: t.is_generated)
        return " ".join(s["text"] for s in tracks[0].fetch().to_raw_data())
    except Exception as e:
        print(f"captions unavailable for {vid}: {type(e).__name__}", file=sys.stderr)
        return ""


def notes(client, ask, urls):
    """urls: list of links. Stops the run if one cannot be read, rather than inventing from nothing."""
    out = []
    for url in urls:
        vid = video_id(url)
        text = transcript(vid)
        if text:
            contents = f"{RULES}\n\nTranscript:\n{text}"
        else:
            from google.genai import types
            contents = types.Content(parts=[
                types.Part(file_data=types.FileData(file_uri=f"https://www.youtube.com/watch?v={vid}")),
                types.Part(text=RULES)])
        out.append(ask(client, contents))
        print(f"reference {vid}: notes from {'captions' if text else 'video'}", file=sys.stderr)
    return "\n\n".join(out)
