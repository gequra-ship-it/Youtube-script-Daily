# Mystery channel pipeline design (draft 2026-12-22)

Channel: the former Miya's Lab, renamed (see brand.md). English. 1 long video per day, no shorts, 40+ min, calm long-listen format.
Reference for tone and structure only: youtube.com/@monsterlab_k. No copying of its scripts, logo or thumbnails.

## 1. Can the same repo be used?  Yes, if everything stays separated
| Item | Miya's Note | Mystery channel |
|---|---|---|
| Folder | existing paths | everything under `mystery/` (docs, generator, scripts, videos, render) |
| Workflows | existing `.github/workflows/*` | new files named `mystery-*.yml` only; existing files are not edited |
| Render trigger | `render/.chunked`, `render/.upload` | `mystery/.render`, `mystery/.upload` (own files; Note workflows never watch them) |
| YouTube secrets | `YT_CLIENT_ID/SECRET/REFRESH_TOKEN` | `LAB_YT_CLIENT_ID/SECRET/REFRESH_TOKEN` (separate names; values never read or printed) |
| Drive | `Miya's Note/...` | `Mystery/NN_<slug>/` (own root; rclone secret shared, path differs) |
| Scripts | `scripts/<daily|owl|igwahyung>/` | `mystery/scripts/` with `history.txt` and `used/` |
Rules: push triggers of existing workflows must not fire on `mystery/**` (check each `paths:` filter before the first push). Existing channel content on the Lab channel is not touched yet (miya: manage the channel later).
Branch: `main` is the default and the only branch where scheduled workflows run, so the daily generator lives on `main`. `render-pipeline` is not touched; the mystery render needs no hyperframes (see 3).

## 2. Script generation (daily, from miya's reference videos)
1. Source notes: miya gives reference video links (the monsterlab_k style). The generator reads title/description/transcript only as a topic and structure source, never copies sentences, never names the source channel (same rule as Note 10-2B).
2. Gemini writes about 7,200 English words (about 41 min at Kokoro 0.85, measured 172-180 words/min on a 87-word sample; a real script must be re-measured).
3. Sections: cold open (concrete scene, ≤ 1 min) → case file chapters (5-8) → slow closing. Facts graded A-D; invented cases, studies, quotes or people are banned. Fiction must be labelled as fiction in the description.
4. SCP use: allowed only as adapted retellings with attribution (below). Prefer public-domain and documented real cases (history, folklore, unexplained events) to keep licensing simple.
5. Self-check before saving: word count 7,000-7,600, no subscribe ask, no first-person "I" claims of real experience, no real private persons, no graphic gore beyond YouTube advertiser-friendly limits.

## 3. Video (calm format, cheap render)
- Narration: Kokoro `bm_george` (alt `bm_lewis`) speed 0.85, Apache-2.0 (miya chose 2026-12-22). Per-paragraph wav, 0.6-0.9 s pauses between paragraphs, very light low-pass; no reverb on speech.
- Picture: one dark still per 25-45 s (about 55-90 per video), slow pan/zoom only (ffmpeg zoompan), 3-4 s cross-fade, no motion graphics, no SFX bursts. Pictures made by art agents as dark SVG/PNG in one fixed palette; count is the cost driver, (miya 2026-12-22: keep one still per 25-45 s).
- Audio bed: one looped ambient drone at −28 LUFS under the voice, ducked; no jump scares.
- Subtitles: none burned in (YouTube captions from the script text instead).
- Render on Actions with ffmpeg only; chunk into 4-6 parts, concat. Estimated well below the 6 h job limit (to be measured on a first test; not measured yet).
- Deliver to Drive; miya checks; then upload (same OK gate as Note).

## 4. Upload
Reuse the logic of `tools/publish/yt_upload.py` copied into `mystery/publish/` with the LAB secret names. One video per day, scheduled private + publishAt at a fixed hour (North American audience: 10:00 KST = 20:00 US Eastern / 17:00 Pacific the previous day in winter; 09:00 KST while US daylight time is on), category 24 or 27 to be chosen, language en. Thumbnail: 1 per video, set after processing.

## 5. SCP / CC BY-SA 3.0 block (auto-appended to the description when a video uses SCP material)
```
This video adapts "<SCP title>" by <author>, from the SCP Foundation wiki (https://scp-wiki.wikidot.com/<page>), licensed CC BY-SA 3.0 (https://creativecommons.org/licenses/by-sa/3.0/).
Changes: retold and abridged as narration, text rewritten. This adaptation is shared under the same license, CC BY-SA 3.0.
```
Generator input per SCP source: title, author, URL (required; generation stops if one is missing). CC BY-SA applies to the adapted text, so this requirement is passed on to the video description; whether it extends to the whole video is not settled, so the block is added every time. Not legal advice. Check the page's own licensing box and any "credits" notes first.

## 6. Open questions for miya
1. Pictures: decided 2026-12-22, one still per 25-45 s (about 55-90 per video).
2. Whether horror topics will trip YouTube's age or monetisation limits (not verified).
3. Channel name pick (brand.md).
