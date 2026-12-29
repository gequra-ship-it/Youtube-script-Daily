# Art spec — Pixelcore Continuous Film (Miya's Exit Interview)

> This channel uses `mystery/pixelcore/` (WebGL2 deferred 2D lighting, multi-plane parallax, procedural materials, living weather/water/figures). Note's `art_spec.md` does not apply here.

| Topic | Rule |
|---|---|
| Engine & Resolution | `pixelcore` (`480x270` internal pixels, exact 4x nearest-neighbor integer upscale to `1920x1080` @ 24 fps) |
| Format | Continuous chapter worlds (`videos/<slug>/film.json` + chapter `index.html` / `scene.js`), ~8–10 chapters per 40-minute episode (3–5 min continuous tracking shot each). Model template: `videos/knock-sample/` |
| Shared Library | Reuse `pixelcore/sets/{palette,backdrops,props,film,horror}.js` for consistent channel look, multi-shot camera direction, and SCP horror entities |
| Palette | `#07090d #141a24 #2b3040` (dark slate), `#8a6a3b #c9a46a #e3b566 #e8d9b8` (warm brass light), `#a5322a` (muted red accent), brine/telemetry accents (`sets/palette.js`) |
| Look & Lighting | Unlit albedo + real computed deferred 2D lighting (spotlights, point lamps, volumetric `air`, cast shadows, wet reflections, subtle bloom); textured stone/brick/timber/metal with real surface forms (`formBevel`, `formRelief`, `formRound`, `formPlane`); no cute outlines, no mascot, no frog |
| Depth Planes | 4-plane parallax stack (`bg2` far -> `bg1` mid -> `surface` play -> sparse `fore` corner framing that never occludes hero subjects) |
| Camera & Motion | **NO monotonous slow L->R pan** (slow sub-pixel pans cause pixel-snap judder!). Use `film.js` multi-shot director (`shots: [...]`) mixing 3–5 shots per chapter: locked `hold` establishing, smooth walking-speed `follow` (L->R or reverse R->L flee at >=24 px/s), 1st-person flashlight `pov` (`addPovFlashlight`), `vertical` shaft descent (`worldH=540`), and locked `horror` suspense close-ups with crisp 0.22s dark cuts |
| Creatures & Horror | Every chapter must carry genuine SCP mystery tension using `sets/horror.js`: glowing eyes in darkness (`drawWatcherEyes`), tall shadow stalkers stepping closer between lamp flickers (`drawShadowStalker`), pale reaching hands from cracks/glass (`drawReachingHands`), awakening vat specimens (`drawVatSpecimen`), and close-range anomalies (`drawWardenClose`); atmospheric dread, no cheap bright jump-scare flashes or cartoon gore |
| Text & Licensing | English only inside props; draw everything procedurally via `pixelcore`; no wiki images, no SCP logo, no SCP-173 likeness |
