# Channel branding: Miya's Exit Interview

Everything here is drawn in dots by code and enlarged by whole numbers. Own artwork: no SCP logo, no wiki image, no frog, no gore.
**Miya is hidden and tells.** Most stories are things Miya heard or read, not lived through. So Miya is only a flat black outline (the one of `logo.png`, collar V two dots thick) behind a lit window, half behind a curtain, with a microphone and a running tape, or a voice. When somebody comes to the door, they draw the curtain and go on telling. Nothing shows where the room is: no windows to the outside. Never a face, skin, age or gender ("they"), never somebody who investigates: no string boards, no evidence (owner, 2027-01-02).
The man in the raincoat belongs to episode 1. He is not Miya and is not part of the channel art.

## Files
| File | What | Size |
|---|---|---|
| `logo.png` | the avatar, live: black figure, gold disc, REDACTED. (`logo_L1.png` was the identical file and is removed) | 1600 x 1600 (160 x 10) |
| `banner.png` | the room; the window with Miya, the tape and the words lie inside the 1546 x 423 safe area | 2560 x 1440 (640 x 4) |
| `watermark.png` | transparent; the logo as a badge, without the word (not readable at 40 px) | 400 x 400 (40 x 10) |
| `playlists/<name>.png`, `<name>-square.png` | covers in the frame of the thumbnails | 2560 x 1440 and 1440 x 1440 (x 8) |
| `intro/`, `outro/` | 28 s and 21 s: mp4, wav, json, poster | 1920 x 1080 (480 x 4) |
| `archive/2026-12/` | the set of December 2026 | |

## Make again
- `python -B tools/build/pixel_intro_outro.py`: banner, watermark, intro and outro (`--only banner|watermark|intro|outro`, `--voice` speaks again, `--mix` only the sound). After speaking, every line's last word is heard by the local recogniser; if it is another word ("minds" for "mine"), the end of the take is cut back until it is right. Miya's outline is `miya()`, the window `Booth` in that file.
- `python -B tools/brand_identity/build.py logo`: the logo
- `python -B tools/brand_identity/build.py covers`: the six covers (they need `tools/thumbs/`); without a word it makes both, `--out DIR` writes somewhere else

## Description (live on the channel)
```
This is Miya's Exit Interview. I used to do research for the Foundation, until I walked out without saying a word. Nobody gave me an exit interview, so this is it. One tape, one thing that happened inside.

Long stories for a dark room, told in pixel art. Most of it is quiet. Not all of it.

The voice is AI. They'd know mine.

This is unofficial fiction set in the SCP Foundation universe (CC BY-SA 3.0, https://scp-wiki.wikidot.com/).
```
Promise nothing about scares or about a fixed time of day.

## The intro says
> This is Miya's Exit Interview. Some of this I saw. Most of it, somebody told me, or I read it when I shouldn't have. The voice is AI. It isn't mine. They'd know mine. And it's all fiction. It's set in the world of the SCP Foundation wiki, under Creative Commons. It's on the screen. Anyway. Here's tonight's.

The source and the licence are spoken on purpose; the line about the AI voice is the gimmick around them. The whole stays under 28 s: a slower voice gets less air between the lines, and a warning if that is not enough. On the screen: SCP Foundation Wiki, scp-wiki.wikidot.com, CC BY-SA 3.0, unofficial fiction.

## Playlists
1. Incident Logs
2. The Ones That Got Out
3. Sites and Night Shifts

## Video description template
Line 1: hook sentence. Then the fiction/CC BY-SA block (guideline 17-4). Then 2-3 sentence summary, timeline (chapters), SOURCES, credits block (SCP block if used), hashtags (max 3), "Narration is synthetic."

Not verified: whether a synthetic narrator needs YouTube's altered-content toggle; check in Studio.
