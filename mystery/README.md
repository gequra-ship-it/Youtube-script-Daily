# Miya's Exit Interview (mystery channel)
Fully separate from Miya's Note: its own generator, renderer, art spec, sounds and guideline. Do not import or apply anything from `tools/`, `docs/`, `videos/` or `render/` of the Note pipeline.

| Step | How | State |
|---|---|---|
| 1 Script | Actions "Mystery script" (`.github/workflows/mystery-script.yml`, optional topic memo) → `scripts/<date>_<title>.md` | tested with a mock only; first real run needs the workflow on `main` |
| 2 Art | draw stills by `docs/art_spec.md` into `videos/<slug>/art/`, list them in `shots.json` | by Claude agents |
| 3 Render | `python3 tools/render.py videos/<slug> scripts/<file>.md out.mp4 --models <kokoro dir>` | tested locally (203 s sample with motion in about 6 min on 4 cores) |
| 3b Drive | add the video folder name to `render.txt` (or run `mystery-render.yml`): voice, 14 parallel parts, join, then straight to Drive `Video & Thumbnail/Miya's Exit Interview/NN_<slug>/` (MP4, SRT, one thumbnail, metadata; no thumbnail check, miya 2026-12-22). Needs `video.json` and `deliver/` in the video folder (`[[CHAPTERS]]` is filled in) | see `tools/deliver.py` |
| 4 YouTube | not built yet (needs `LAB_YT_*` secrets and an upload script) | to do |

`shots.json`: `[{"art":"01.svg","paras":[1,2],"move":"in|out|left|right|down"}]`, covering every narration paragraph once, in order. `art` may be a list; its pictures share those paragraphs' time equally.
Long videos: make the voice once (`--voice voice.npz --voice-only`), render in pieces (`--voice voice.npz --part 0 240`, `--part 240 480`, ...), then `--voice voice.npz --join p00.mp4 p01.mp4 ...` adds voice, bed and SRT.
Full-length example (112 pictures, helpers for figures, wardens, gauges, tubes): `videos/2026-12-22_seventh-street/` (`art.py`, `scenes.py`, `shots.json`).
Pictures: `tools/artkit.py` (textures, light, figures), motion inside the stills: `tools/motion.py`.
Sound: `tools/bgm.py` (10 beds, synthesized here); render picks the least used and records it in `videos/bgm_log.txt`.
Sample: `videos/sample/`.
