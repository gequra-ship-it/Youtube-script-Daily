# Miya's Exit Interview pipeline tools (Pixelcore Plan B — Windows Local GPU)

> Last updated: 2026-12-30 · Rules live in the guideline (`docs/miyas-exit-interview-guideline.md`); this file says which tool does what.

Script → voice (`Kokoro` CUDA 13 GPU) → thumbnail → Pixelcore continuous chapters (`480x270` -> `1080p` local GPU `h264_nvenc`) → join + captions + soundscape → Google Drive (and optional YouTube).

## 1. Layout

| Folder / File | What | Files |
|---|---|---|
| `pixelcore/` | WebGL2 pixel-art engine & shared mystery sets | `engine/`, `rows/`, `scripts/`, `sets/{palette,backdrops,props,film,horror,rig,biomes,anomalies,vehicles,creatures,weather}.js`, `LICENSE` (MIT, `xikhar/pixelcore`) |
| `tools/` | importable audio & script libraries | `script_txt` (script parts), `bgm` (10 synthesized beds), `sfx` (42 warm RMS-balanced effects + 10 rooms), `soundscape` (restrained audio mix + TTS vocal DSP: `radio`, `tape`, `intercom`, `phone`), `say` (pronunciation), `thumb_lib` (thumbnail layout), `hook_map` |
| `tools/build/` | pipeline steps | `capture_pixelcore.mjs` (Windows D3D11/hardware GPU Raw-RGBA HTTP -> ffmpeg `h264_nvenc`/BT.709 streamer + smooth float nearest-neighbor zoom), `render.py` (CUDA 13 voice, chapter orchestration, ASS captions, intro/outro splice, soundscape mix, A/V parity check), `pixel_intro_outro.py`, `deliver.py`, `to_drive.sh` |
| `tools/check/` | gates & QA | `used_check.py`, `script_check.py`, `verify_foundation.mjs` (gait/IK/Verlet/physics regression gate), `contact_sheet.mjs` (single-image 4×2 chapter QA at `u=0.72` + `ffprobe` A/V & BT.709 check) |
| `tools/publish/` | YouTube | `yt_upload.py` (private, scheduled; refuses any other channel) |
| `tools/writing/` | reference-only helpers | `hookscore.py` + `hooks.json`, `title_lint.py` |
| `tools/briefs/` | AI agent briefs (same layout as `note/tools/briefs/`) | `episode_build.md` (end-to-end episode production + `.render` trigger SOP + Pixelcore pitfalls) |
| `setup_win.ps1`, `setup_runner_win.ps1`, `fix_runner_user.ps1`, `check_gpu.ps1`, `render_win.ps1` | Windows local GPU helpers | PC setup, Self-Hosted Runner registration, hidden user-session task, GPU check, low-impact render / Drive upload |

## 2. Per-video folder `videos/<slug>/`

| File | What |
|---|---|
| `video.json` | `dest` (Drive folder), `bgm` |
| `film.json` | `{"engine":"pixelcore","resolution":[480,270],"chapters":[{"id":"ch01","page":"index.html","extra":"ch=1","paras":[1,17]}]}` covering every narration paragraph once, in order |
| `index.html`, `scene.js` | `<canvas id="view">` + continuous multi-shot `pixelcore` chapters built on `pixelcore/sets/` (`tools/art_spec.md`) |
| `sound.txt` | effects, rooms, vocal DSP (`radio`/`tape`/`intercom`/`phone`), silences (guideline 9-4) |
| `thumb.py` | silhouette and words for `thumb_lib` |
| `deliver/` | `<slug>_thumbnail.png`, `<slug>_metadata.txt` |
| `.cache/` (gitignored) | cached `voice.npz` and per-chapter `1080p` MP4s (auto-cleaned on runner after Drive upload) |

Reference templates: `videos/what-knocked-beneath-seventh-street/` and `videos/the-brass-canister-in-sub-level-three/`.

## 3. Windows Local GPU Workflow

| # | Command (from `mystery/`) | Result |
|---|---|---|
| 0 | `.\setup_win.ps1` (once) / `.\check_gpu.ps1` | install Python deps + Kokoro v1.0 models (`%USERPROFILE%\tts`), verify Chrome hardware WebGL2 & `rclone` |
| 1 | `git mv scripts/daily/<file>.txt "scripts/daily/used/<slug>__<file>.txt"` & `python tools/check/used_check.py <slug>` | script reserved |
| 2 | `python tools/check/script_check.py <file>` | rule check, length |
| 3 | `python -B videos/<slug>/thumb.py videos/<slug>/deliver/<slug>_thumbnail.png` | thumbnail |
| 4 | Write `film.json` + chapter `scene.js` (reusing `pixelcore/sets/`), preview live: `.\render_win.ps1 <slug> -Preview` & `node tools/check/contact_sheet.mjs videos/<slug> --out out/<slug>_qa.jpg` | live 60fps Chrome preview + 4×2 QA sheet |
| 5 | Write `sound.txt`, `python tools/soundscape.py videos/<slug>` | sound cue check |
| 6 | `.\render_win.ps1 <slug> -Upload` | local GPU 1080p MP4 + SRT + deliverables + automatic Google Drive upload |
