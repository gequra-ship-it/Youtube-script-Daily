# Miya's Exit Interview pipeline tools

> Last updated: 2026-12-23 · Rules live in the guideline (`docs/miyas-exit-interview-guideline.md`); this file says which tool does what.

Script → voice → thumbnail → pictures → GitHub Actions render → Google Drive.

## 1. Layout

| Folder | What | Files |
|---|---|---|
| `tools/` | importable libraries | `script_txt` (script file parts), `artkit` (textures, light, figures), `motion` (movement inside a still), `bgm` (10 synthesized beds), `sfx` (synthesized effects and rooms), `soundscape` (mix of one video from `sound.txt`), `say` (sentence split, pronunciation), `thumb_lib` (the thumbnail layout) |
| `tools/build/` | pipeline steps | `render.py` (voice, parts, join), `deliver.py` (what goes to Drive), `to_drive.sh` (Actions only) |
| `tools/check/` | gates | `used_check.py`, `script_check.py` |
| `tools/build/intro.py` | intro | makes `brand/intro/intro.{mp4,wav,json}` (added after paragraph 1 by `render.py --join`) |
| `tools/build/outro.py` | outro, watermark | makes `brand/outro/outro.{mp4,wav}` (10 s, added by `render.py --join`) and `brand/watermark.png` |
| `tools/publish/` | YouTube | `yt_upload.py` (private, scheduled; refuses any other channel) |
| `tools/writing/` | reference-only helpers | `hookscore.py` + `hooks.json`, `title_lint.py` |

A new tool goes into the folder that matches what it does; add it here.

## 2. Per-video folder `videos/<slug>/`

| File | What |
|---|---|
| `video.json` | `dest` (Drive folder), `bgm`. Samples only: `script` (own script file) |
| `shots.json` | `[{"art":"01.svg","paras":[1,2],"move":"in|out|left|right|down"}]`, every narration paragraph once, in order. `art` may be a list that shares the time |
| `sound.txt` | effects, rooms, tape voices, silences (guideline 9-1) |
| `art.py`, `art/*.svg` | pictures (`tools/art_spec.md`) |
| `thumb.py` | silhouette and words for `thumb_lib` |
| `deliver/` | `<slug>_thumbnail.png`, `<slug>_metadata.txt` |

The script stays in `scripts/daily/used/<slug>__<original name>.txt`; `render.py` finds it by the folder name.
Full-length example: `videos/what-knocked-beneath-seventh-street/` (112 pictures). `videos/sample`, `videos/knock-sample` are short tests.

## 3. Steps

| # | Command | Result |
|---|---|---|
| 1 | `git mv scripts/daily/<file>.txt "scripts/daily/used/<slug>__<file>.txt"`, `python3 tools/check/used_check.py <slug>` | script reserved |
| 2 | `python3 tools/check/script_check.py <file>` | rule check, length |
| 3 | `python3 -B videos/<slug>/thumb.py videos/<slug>/deliver/<slug>_thumbnail.png` | thumbnail |
| 4 | `python3 videos/<slug>/art.py`, write `shots.json` | pictures |
| 5 | write `sound.txt`, `python3 tools/soundscape.py videos/<slug>` | sound cues |
| 6 | `<slug> 14` in `render/.chunked`, push | render, Drive, YouTube schedule (guidelines 15, 22) |
