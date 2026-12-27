# Art spec — Pixelcore Continuous Film (Miya's Exit Interview)

> This channel uses `mystery/pixelcore/` (WebGL2 deferred 2D lighting, multi-plane parallax, procedural materials, living weather/water/figures). Note's `art_spec.md` does not apply here.

| Topic | Rule |
|---|---|
| Engine & Resolution | `pixelcore` (`480x270` internal pixels, exact 4x nearest-neighbor integer upscale to `1920x1080` @ 24 fps) |
| Format | Continuous chapter worlds (`videos/<slug>/film.json` + chapter `index.html` / `scene.js`), ~8–10 chapters per 40-minute episode (3–5 min continuous tracking shot each). Model template: `videos/knock-sample/` |
| Shared Library | Reuse `pixelcore/sets/{palette,backdrops,props,film}.js` for consistent channel look and fast episode creation |
| Palette | `#07090d #141a24 #2b3040` (dark slate), `#8a6a3b #c9a46a #e3b566 #e8d9b8` (warm brass light), `#a5322a` (muted red accent), brine/telemetry accents (`sets/palette.js`) |
| Look & Lighting | Unlit albedo + real computed deferred 2D lighting (spotlights, point lamps, volumetric `air`, cast shadows, wet reflections, subtle bloom); textured stone/brick/timber/metal with real surface forms (`formBevel`, `formRelief`, `formRound`, `formPlane`); no cute outlines, no mascot, no frog |
| Depth Planes | 4-plane parallax stack (`bg2` far -> `bg1` mid -> `surface` play -> sparse `fore` corner framing that never occludes hero subjects) |
| Motion | Slow continuous camera glide (`createPathCamera`, normalized `u: 0..1` auto-synced to Kokoro narration timestamps), living weather/mist/water/bulbs/characters on every plane; calm, atmospheric, no jump scares or harsh flashes |
| Creatures & People | Silhouettes or side/back profile (`createBody({ built: onTwo() })`); anomalies partially obscured and revealed late; no gore, no detailed corpses |
| Text & Licensing | English only inside props; draw everything procedurally via `pixelcore`; no wiki images, no SCP logo, no SCP-173 likeness |
