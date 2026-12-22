# Mystery channel pipeline design (draft 2026-12-22)

Channel: the former Miya's Lab, renamed (see brand.md). English. 1 long video per day, no shorts, 40+ min, calm long-listen format.
Reference for tone and structure only: youtube.com/@monsterlab_k. No copying of its scripts, logo or thumbnails.

Concept (miya 2026-12-22): a fictional researcher who slipped out of the SCP Foundation tells incident stories.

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
1. Source notes: miya gives reference video links (workflow input `refs`; when empty the most viewed unused 14-60 min video of @monsterlab_k is picked and logged in `scripts/used_refs.txt`). `generators/reference.py` reads the captions, or the video itself when there are none, as a topic and structure source, never copies sentences, never names the source channel (same rule as Note 10-2B).
2. Gemini writes about 7,200 English words (about 41 min at Kokoro 0.85, measured 172-180 words/min on a 87-word sample; a real script must be re-measured).
3. Sections: cold open (an incident, ≤ 1 min) → 5-8 chapters as the researcher remembers them → slow closing. First-person fictional narrator, labelled as fiction.
4. Stories: original stories in the SCP setting by default; adaptations of existing articles only with title, author and URL.
5. Self-check before saving: word count 7,000-7,600, no subscribe ask, no real private persons, no graphic gore beyond YouTube advertiser-friendly limits, not a copy of any article's or reference video's sentences unless credited as an adaptation.

## 3. Video (calm format, cheap render)
- Narration: Kokoro `bm_george` (alt `bm_lewis`) speed 0.85, Apache-2.0 (miya chose 2026-12-22). Per-paragraph wav, 0.6-0.9 s pauses between paragraphs; no reverb on speech.
- Picture: one dark still per 25-45 s (about 55-90 per video), slow pan/zoom, 3-4 s cross-fade, plus calm horror motion inside the still (tools/motion.py, miya 2026-12-22), no SFX bursts. Pictures made by art agents as dark SVG/PNG in one fixed palette; count is the cost driver, (miya 2026-12-22: keep one still per 25-45 s).
- Audio bed: one of 10 synthesized horror beds (tools/bgm.py), rotated per video, well under the voice; no jump scares.
- Subtitles: small burned-in English lines (per sentence), plus an .srt next to the video.
- Render with mystery/tools/render.py (Python frames + ffmpeg); 203 s sample with motion took about 6 min on 4 cores, so 41 min is an estimated 70-75 min. Actions render workflow not built yet.
- Deliver to Drive; miya checks; then upload (same OK gate as Note).

## 4. Upload
Reuse the logic of `tools/publish/yt_upload.py` copied into `mystery/publish/` with the LAB secret names. One video per day, scheduled private + publishAt at a fixed hour (North American audience: 10:00 KST = 20:00 US Eastern / 17:00 Pacific the previous day in winter; 09:00 KST while US daylight time is on), category 24 or 27 to be chosen, language en. Thumbnail: 1 per video, set after processing.

## 5. SCP / CC BY-SA 3.0 (every video)
Source: https://scp-wiki.wikidot.com/licensing-guide (the wiki's own guide, not legal advice; re-read before launch).
```
This is a work of fiction based on the SCP Foundation (https://scp-wiki.wikidot.com/), licensed CC BY-SA 3.0 (https://creativecommons.org/licenses/by-sa/3.0/). Unofficial; not affiliated with the SCP wiki.
[when adapting] Adapted from "<title>" by <author>: <URL>. Changes: retold as first-person narration.
This video's script is released under CC BY-SA 3.0.
```
- Others may legally reuse our scripts under the same license; this comes with the concept.
- SCP-173's former photo is not licensed for commercial use; wiki images have their own licenses. Use only our own drawings and our own logo (not the SCP logo).

## 6. Open questions for miya
1. Pictures: decided 2026-12-22, one still per 25-45 s (about 55-90 per video).
2. Whether horror topics will trip YouTube's age or monetisation limits (not verified).
3. Channel name pick (brand.md).
