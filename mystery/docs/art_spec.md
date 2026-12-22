# Mystery art spec (separate from tools/art_spec.md; that file does not apply here)
| Topic | Rule |
|---|---|
| Canvas | SVG 1920x1080, one file per still, `videos/<slug>/art/NN.svg`, self-contained |
| Palette | #07090d #141a24 #2b3040 (dark), #8a6a3b #c9a46a #e3b566 #e8d9b8 (brass light), #a5322a (accent, small) |
| Look | flat vector, deep shadow, one warm light source, vignette; no outlines-and-cute style, no mascot, no frog |
| Count | one still per 25-45 s of narration; a new still when the place, object or event changes |
| Mix | places and objects first; the anomaly/creature and key incidents get their own stills (about 1 in 5) |
| Creatures | designed from the script's description, one design per episode kept identical; mostly silhouette, partly hidden, small lit details (eyes, hands); reveal late |
| Situations | show the moment before or after harm; no gore, no corpses in detail (advertiser limits) |
| People | silhouettes or from behind; no real persons |
| Text | only inside props (files, signs), English |
| Licensing | draw everything ourselves; no wiki images, no SCP logo, no SCP-173 statue likeness, no traced references |
| Motion | handled by `tools/render.py` only: slow zoom or pan (8%), 3 s cross-fade. Keep the subject inside the central 90% |
