# Miya's Exit Interview (mystery channel)
Fully separate from Miya's Note: its own generator, renderer, art spec, sounds and guideline. Do not import or apply anything from `tools/`, `docs/`, `videos/` or `render/` of the Note pipeline.

| Step | How | State |
|---|---|---|
| 1 Script | Actions "Mystery script" (`.github/workflows/mystery-script.yml`, optional topic memo) → `scripts/<date>_<title>.md` | tested with a mock only; first real run needs the workflow on `main` |
| 2 Art | draw stills by `docs/art_spec.md` into `videos/<slug>/art/`, list them in `shots.json` | by Claude agents |
| 3 Render | `python3 tools/render.py videos/<slug> scripts/<file>.md out.mp4 --models <kokoro dir>` | tested locally (203 s sample with motion in about 6 min on 4 cores) |
| 4 Upload | not built yet (needs `LAB_YT_*` secrets and an upload script) | to do |

`shots.json`: `[{"art":"01.svg","paras":[1,2],"move":"in|out|left|right|down"}]`, covering every narration paragraph once, in order.
Pictures: `tools/artkit.py` (textures, light, figures), motion inside the stills: `tools/motion.py`.
Sound: `tools/bgm.py` (10 beds, synthesized here); render picks the least used and records it in `videos/bgm_log.txt`.
Sample: `videos/sample/`.
