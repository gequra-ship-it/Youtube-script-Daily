# Tools

> Last change 2027-01-02. Which tool does what; each says more in its first lines or with `--help`. The order of work: `tools/briefs/episode_build.md`.

## Make a film
| Tool | Does |
|---|---|
| `build/new_episode.py <script> [slug] [--number N]` | the whole folder `videos/<slug>/` with a draft of every file; moves the script to `used/`. `--short --out <folder>`: a small trial outside the repo |
| `../render_win.ps1 <slug> [-VoiceOnly] [-Upload] [-Preview] [-Force]` | check, voice, pictures, sound, film, delivery folder, Google Drive |
| `build/render.py` | what the line above calls; goes on where it stopped |
| `build/drive.py` ready · push · pull · state | Google Drive, compared before anything is deleted |
| `thumbs/make_thumb.py videos/<slug>` | the thumbnail; `--sheet` puts several side by side in the sizes of YouTube |
| `publish/yt_upload.py` | YouTube; run by `mystery-youtube.yml`, only when the owner asks |

## Check
| Tool | Finds |
|---|---|
| `check/script_check.py [--strict] <script>` | length, hook map, beats, style |
| `check/kinds.mjs [table ...] [--find word]` | every name that `scene.js` may use |
| `check/film_check.mjs videos/<slug>` | cuts, dips to black, fillers (with the sentence), torches turned away, who is seen, what is said and not shown, scares, moods. `--chapter N --sheet x.png` draws the shots without the graphics card (`--cuts`, `--at`, `--flash`, `--cues`) |
| `check/contact_sheet.mjs videos/<slug> --out x.jpg` | the real pictures (graphics card); `--qa film.mp4` looks at a finished film |
| `check/episode_check.py <slug> [--draft]` | is everything there and right, before hours of work |
| `check/sound_check.py`, `soundscape.py videos/<slug>` | names of sounds; the lines of `sound.txt` |
| `check/voice_check.py` | badly spoken sentences (render.py uses it) |
| `check/used_check.py`, `uploaded_check.py` | script in its place; what is on the channel |
| `check/verify_foundation.mjs [--only part]` | after any change in `pixelcore/sets/`: everything drawn and measured |
| `check/seam_check.mjs [kind/layout]` | hard vertical seams in outdoor places |
| `check/close_check.mjs [kind/layout]` | mush of dots and faint shapes in the near pictures of a place |

## Libraries
`voice.py` the narrator · `say.py`, `tts_text.py`, `tts_words.txt` pronunciation · `sfx.py`, `sfx_catalog.py`, `sfx_places.py`, `bgm.py`, `soundscape.py` sound · `script_txt.py`, `hook_map.py` script file · `store.py` where files go and the lock of the graphics card · `build/{captions,deliver,word_times}.py`, `build/{capture_pixelcore,browser,page_server,zoom,store,chapter_keys,word_clock}.mjs`, `build/render_queue.py` parts of the render · `build/{pixel_intro_outro,intro,outro}.py`, `brand_identity/` channel art (`brand/README.md`) · `writing/` advice on hooks and titles, no gate.

Old: `thumb_lib.py`, only for the `thumb.py` of films 1 and 2 until those are made again; `pixelcore/sets/rig.js` (the thin figure).

## The PC
`../setup_win.ps1` once · `../check_gpu.ps1` any time · `../setup_runner_win.ps1`, `../fix_runner_user.ps1` the queue of GitHub. See `docs/guideline/15-render.md`.
