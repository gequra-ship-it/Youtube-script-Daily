# Mystery foundation v2: contract between the builders

LOOK TARGET (the user's own words: the protagonist style of episodes 1 and 2 is better; the earlier look feels more like real dot graphics)
- qa/base_ep1.jpg and qa/base_ep2.jpg are the look target: 480x270, visible pixel clusters, stone/brick/plank texture, dark slate, few warm accents, deferred light.
- EVERY person is `createBody({ built: onTwo(), row, size })` in the style of RESEARCHER_ROW. Roles are rows (clothes, build, colours) on that body. The thin rig.js actor and block civilians are NOT used in films.
- Improve by adding detail, objects, depth and composition inside that look. Never smooth, flatten, outline or modernise. No blotches, no concentric lamp rings on walls, no black void floors, no brick-patterned sky/snow/sand.

RULES: do not edit pixelcore/engine/**. Deterministic and seekable (reset + replay at 1/60 gives identical pixels). No Math.random/Date. Whole-pixel motion. English only on screen. No SCP logo, no SCP-173 likeness, no frog, no strobing or full-white flashes (photosensitive viewers), no gore.

## Files and owners (edit ONLY your own)
- RUNTIME: sets/film.js, sets/director.js (new), sets/episode.js (new), tools/check/film_check.mjs (new), tools/check/foundation_lab/** , tools/check/verify_foundation.mjs
- WORLD: sets/palette.js, sets/biomes.js, sets/objects.js (new), sets/inserts.js (new), sets/props.js, sets/backdrops.js
- LIVING: sets/people.js (new), sets/physics.js (new), sets/rig.js, sets/creatures.js, sets/vehicles.js, sets/weather.js, sets/anomalies.js, sets/horror.js
- PIPELINE: pixelcore/scripts/** (path fix only), tools/build/**, tools/check/contact_sheet.mjs, used_check, tools/*.py, render_win.ps1, ../.github/workflows/mystery-*.yml, docs/**, *.md, tools/briefs/**, render/.render and .upload COMMENT lines only (never add a slug)
Existing exports used by videos/*/scene.js must keep working (both episodes must still load) until they are migrated.

## Episode data: videos/<slug>/scene.js = `import { runEpisode } from '../../pixelcore/sets/episode.js'; await runEpisode(EPISODE);`
EPISODE = { slug, seed, chapters: { 1: CHAPTER, ... }, objects?: {name: paintFn}, effects?: {name: {make}} }   // episode-only custom art
CHAPTER = {
  air, grade?,                       // env.air kind; grade = named mood in palette.js GRADES
  worldW,                            // play world width; insert bays are appended by the runtime (480 each)
  ground,                            // default floor y
  biome: { kind, ...opts },          // or biomes: [{ kind, x0, x1, ...opts }] ; outdoor kinds own the background planes of the first entry
  objects: [{ kind, x, y?, ...opts }],
  inserts: [{ id, kind, ...opts }],  // macro close-up bays; mark id is created automatically
  people: [{ id, role, x, dir?, pose?, p?: [from,to], path?: [{p, x}] }],
  actors: [{ id, kind, x, y?, p?, ...opts }],   // vehicles, creatures
  effects: [{ id?, kind, x?, y?, p?, ...opts }],// weather, anomalies, fire, ropes, falling bodies
  lights: [{ kind:'lamp'|'window'|'beam'|'glow'|'pendulum', x, y, ...opts }],
  marks: { name: [x, y] },           // every object/person/insert with an id is a mark too
  rows: [{ p, f?, type, on?, at?, size?, ...}], // one shot per row, 8-20 s, hard cap 30 s
  cover: [marks],                    // auto-fill for paragraphs without a row
}
Time: `p` is a paragraph number of the whole script; the page gets p0 and pt (paragraph start seconds inside the chapter) in the URL; without them, even division.

## Dispatch tables (each library exports one; runtime only looks things up, an unknown kind throws with the list)
- biomes.js  `export const BIOMES = { kind: { outdoor: bool, paint(ctx, opts) } }`, ctx = { L (layers bg3?,bg2,bg1,surface,fore), stack, env, put, seed, worldW, worldH, x0, x1, ground }; may export `lights(ctx)` / `movers(ctx)` defaults
- objects.js `export const OBJECTS = { kind: { size:[w,h], paint(ctx, {x,y,seed,...}), lights?(o) -> [light], draw?(r, t, o) } }`
- inserts.js `export const INSERTS = { kind: { paint(ctx, {x,...}), draw?(r, t, o, shot) } }`
- people.js  `export const ROLES`, `export function createPerson({ role, size }) -> { reset(x,y), update(dt, state), draw(r), joint(name) }`, state = { x, groundY, dir, pose, t, walking, gesture?, lookAt? }; poses stand walk sit kneel crouch work carry point write phone sleep lie drive row climb; feet never slide
- creatures.js/vehicles.js/weather.js/anomalies.js/physics.js `export const ACTORS / EFFECTS = { kind: { make(ctx, opts) -> { reset(), update(dt, t, shot, wind), draw(r, t, shot), lights?(r,t) } } }` (each file exports its own piece: CREATURE_ACTORS, VEHICLE_ACTORS, WEATHER_EFFECTS, ANOMALY_EFFECTS, PHYSICS_EFFECTS)
- palette.js `export const GRADES`, all colours anyone registers in `RAMPS`; the palette per chapter is built from the ramps in use plus the lit mixes, max 256 colours, `fittedPalette` override supported

## Audit findings with file:line, numbers, API signatures verified in source
qa/audit_engine.md, qa/audit_physics.md, qa/audit_cinema.md, qa/audit_production.md . Scratch prototypes that already work: qa/dir.mjs, qa/proto.mjs (5-plane forest), qa/rigid2d.mjs, qa/eng/videos/t/scene.js.

## Looking at pictures
CPU preview, no GPU, about 1 s a frame, run it freely: work in your own copy so half-written files of others do not break you:
  cp -r of pixelcore + tools + videos into qa/<yourname>/, edit in the REPO, sync to the copy before a preview.
  preview.mjs/tone.mjs need the path fix `s#\.\./assets/engine#../engine#g` in pixelcore/scripts (apply it in your copy).
Chrome (contact_sheet.mjs) uses the GPU and 40-70 s: one at a time, take the lock `mkdir qa/gpu.lock`, always rmdir it after; the final check only.
Look at your images with the Read tool, beside base_ep1.jpg/base_ep2.jpg, and keep fixing until they hold up. Do not run git commit/push/checkout/stash/reset.

## Addendum: DEPTH (read qa/DEPTH.md; it is a user requirement and ranks with the look target)
- New owner DEPTH: sets/scene3d.js. WORLD builds BIOMES on its rigs (real perspective space, not frontal strips); ctx gains `space` (the scene3d camera: project, laneAt).
- CHAPTER people/actors/effects/lights/marks may give `depth` (metres; default = hero lane). RUNTIME places, scales, parallaxes and z-sorts them with laneAt. createPerson({role, size}) must draw well at sizes 24-120, plus `silhouette:true` for near/far passers-by; LIVING provides a `crowd` actor walking in several lanes.
- Close shots: RUNTIME supports `size:'closeup'` with a large redrawn person or an insert over a defocused, bokeh backdrop.
- A previous run was cut off by a usage limit. Its partial edits are in the checkout (git diff, untracked files) and in qa/runtime, qa/world, qa/living, qa/pipeline. Continue from them after checking them; do not start over and do not assume they work.
- Save progress often: leave files in a loadable state after each step and keep a short status list in qa/<yourname>/STATUS.md, so that another cut-off loses nothing.

## Addendum: storage (user requirement)
All kept work and by-products live on drive D, not C. Runner cache: MYSTERY_CACHE=D:\Mystery-Work\cache ; finished films and other render output: D:\Mystery-Work\out (with a fallback to the repo folder when D: does not exist). Nothing in tools, workflows or docs may default to a cache or output folder on C:. The checkout is D:/Mystery-Work/repo and QA is D:/Mystery-Work/qa; the old copies on C: are dead, never touch them. Never hard-code the checkout path in the repo.

Delivery stays as before: finished film, metadata and thumbnail go to Google Drive, same folders and names. D:\Mystery-Work\out is only a local staging copy.

## Addendum: learn from popular videos (user requirement, 2027-01-02)
The user finds self-invented results "too AI". Direction, startle moments, emotes, sound effects, scripts and picture quality must follow what popular existing videos and games demonstrably do. Evidence files: qa/study/VISUAL.md, qa/study/SOUND.md, qa/study/SCRIPT.md (each rule there carries its source with time codes). Where such a rule exists, follow it instead of inventing; cite its number in a code comment or STATUS. Take technique, timing and structure only: never another work's art, characters, recordings, music or sentences.
Startle moments are now WANTED: setup, silence, hit, reaction, release. Characters react with pixel emotes (!, ?, sweat, ...) and body acting.

## Addendum: split files (2027-01-02, many agents at once)
biomes.js/objects.js/inserts.js only join tables. The work is in pixelcore/sets/places/{institution,settlement,nature,water,works}.js (export PLACES), things/{indoor,institution,outdoor,industry}.js (export THINGS), closeups/{papers,devices}.js (export CLOSEUPS). One owner per file; kind names are unique over all files. Entry formats: qa/RUNTIME.md. Everybody else's files are read-only for you; write wishes into qa/REQUESTS.md (one line, appended: `to OWNER: ...`) and read the lines addressed to you. At most 3 processes at a time per agent, each under a minute; CPU preview only (film_check.mjs --sheet); no GPU, no Chrome.
