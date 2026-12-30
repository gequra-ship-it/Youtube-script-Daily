# Art spec — Pixelcore Continuous Film (Miya's Exit Interview)

> This channel uses `mystery/pixelcore/` (WebGL2 deferred 2D lighting, multi-plane parallax, procedural materials, living weather/water/figures). Note's `art_spec.md` does not apply here.

| Topic | Rule |
|---|---|
| Engine & Resolution | `pixelcore` (`480x270` internal pixels, exact 4x nearest-neighbor integer upscale to `1920x1080` @ 24 fps) |
| Format | Continuous chapter worlds (`videos/<slug>/film.json` with separate `"page": "index.html"` & `"extra": "ch=N"` + `index.html` containing `<canvas id="view">` + `scene.js`), ~7–10 chapters per episode. Model templates: `videos/what-knocked-beneath-seventh-street/`, `videos/the-brass-canister-in-sub-level-three/` |
| Shared Library | Reuse `pixelcore/sets/{palette,backdrops,props,film,horror}.js` for consistent channel look, multi-shot camera direction, and SCP horror entities |
| Palette | `#07090d #141a24 #2b3040` (dark slate), `#8a6a3b #c9a46a #e3b566 #e8d9b8` (warm brass light), `#a5322a` (muted red accent), brine/telemetry accents (`sets/palette.js`) |
| Look & Lighting | Unlit albedo + real computed deferred 2D lighting (spotlights, point lamps, volumetric `air` `'rain'|'mist'`, cast shadows, wet reflections, subtle bloom); textured stone/brick/timber/metal with real surface forms (`formBevel`, `formRelief`, `formRound`, `formPlane`); no cute outlines, no mascot, no frog |
| Depth Planes | 4-plane parallax stack (`bg2` far -> `bg1` mid -> `surface` play -> sparse `fore` corner framing that never occludes hero subjects) |
| Camera, Walk & Zoom | **NO slow L->R pan, NO stop-and-go walking, NO mid-walk zoom popping.** Use `film.js` multi-shot director (`shots: [...]`): locked `hold`, single uninterrupted `follow` walk (`zoom: 1.0` locked, ground-locked `onTwo` stride `stridePx ≈ size * 0.93` = `58px` for 62px character), 1st-person flashlight `pov`, `vertical` descent (`worldH=540`), and `horror` close-ups that smoothly ease zoom over ~2.8s via float nearest-neighbor crop in `capture_pixelcore.mjs` |
| Creatures & Anomalies | **NEVER recycle the same monster silhouette or shot template across different scripts!** Design bespoke per-episode palettes, biomes, and anomalous visuals that match the script's exact SCP concept (e.g. optical cognitohazard blind-spots, sepia memory bleeds, floating vanished keepsakes, architectural shifts, or unique creatures). `sets/horror.js` helpers are optional building blocks — never paste `drawShadowStalker`/`drawWatcherEyes` into a story that has no stalker monster. Atmospheric dread only; no cheap bright jump-scare flashes or cartoon gore |
| Intro & Outro | Fixed `480x270` -> `1080p` 4x pixel-art `brand/intro/intro.{mp4,wav,json}` (37.71s) and `brand/outro/outro.{mp4,wav}` (10s), rebuilt via `tools/build/pixel_intro_outro.py` |
| Text & Licensing | English only inside props; draw everything procedurally via `pixelcore`; no wiki images, no SCP logo, no SCP-173 likeness |
