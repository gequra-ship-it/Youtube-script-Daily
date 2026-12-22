"""Turns miya's reference videos into story notes (topic and shape only, never sentences).
The script writer sees only these notes, not the reference's own wording."""
import re
import sys

RULES = """Make story notes from a reference video so that another writer, who never sees it, can write a completely new story.
Write short English notes, not sentences from the source:
- premise and theme
- what makes the first two minutes hold a listener (what is revealed, what is withheld)
- the order of turns and reveals, 6 to 12 steps
- the mood and pacing
Never quote or translate its sentences. Leave out names of people, characters, the channel, greetings and subscribe requests."""


def video_id(url):
    m = re.search(r"(?:v=|youtu\.be/|/shorts/|/live/)([\w-]{11})", url) or re.fullmatch(r"([\w-]{11})", url)
    if not m:
        sys.exit(f"not a YouTube video link: {url}")
    return m.group(1)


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
