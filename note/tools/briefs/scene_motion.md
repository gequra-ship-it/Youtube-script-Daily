# Agent brief: scene-matched motion, camera tracking and speech bubbles for EXISTING pictures
Rule: motions, camera tracking and speech bubbles are NOT a fixed list of examples. For every unit you decide from
what ITS narration says happens. The building blocks are in `tools/art_spec.md` section 7 ("Object motions anywhere" paragraph) and guideline
`docs/guideline/04-motion.md` 4-1 (73 object motions, tracking camera) and `docs/guideline/03-illustration-style.md` 3-6 (speech bubbles).
Do NOT run git. Work only on the units you are given. Keep your scratch files in your own folder (`<scratch>/<you>/`). Report in at most 8 lines.

## Steps for each unit (uid in `videos/<slug>/plan.json`, picture `videos/<slug>/art3/<uid>.svg`, sidecar `<uid>.json`)
1. Read the unit text (plan.json `text`, plus `prev`/`nxt` for context) and look at the picture (render it with `python3 tools/preview/labelshot.py` or any SVG renderer you have).
2. Write ONE sentence: what the narration says happens here (an event, a movement, a change, a relation, a feeling). If nothing moves in the text
   (plain explanation, a still fact), do not force a motion: leave the picture alone except for a speech bubble if one fits.
3. Pick the motion that shows exactly that. Combine kinds (`path` + `dash`, `flip` + `fill` + `shake`, `topple` row, `popin` + `edge`) or, if none of the 73 fits,
   say so in your report with the motion you want (do not edit `tools/motions.py` yourself; the lead will add it). Typical mapping examples are only examples. **Frog gags:** if the narration has a word from the script-word -> gag-prop table in `tools/art_spec.md` section 12 (fall/drop, topple, roll, bounce, swing, slam, magnet, hop, drip, wheel, pop up, unroll, rise, sink, lift, rope), give a small prop that motion and a plain name; the frog's reaction is added automatically by `tools/build/frog_place.py`.
4. Edit the SVG surgically: wrap the EXISTING shapes of the moving thing in `<g id="mv-<kind>-<name>" data-...>` (ids `mv-*` become classes, duplicates are fine;
   other ids must stay unique). Never delete the picture's current `mv-` groups or the centre object; keep the style (thin sketch lines, palette colours, no text in the SVG,
   no filters). `data-pivot="x y"` is in picture coordinates (1920x1080). `data-delay` (s after the picture starts, default 0.3) orders events inside the picture; a unit
   is normally 8.5-9.3 s long (guideline 20-2; shorter on short paragraphs), so finish one-shot motions within the unit. Repeat a motion kind in neighbouring pictures only when the narration repeats the situation, not as a default filler.
5. Camera tracking (same rule, from the narration): if the text describes a long continuous movement, journey or survey (a creature crossing the scene, an arm reaching along a
   rock, a drifting current, scanning along a series), add an empty group `<g id="mv-track-<name>" data-path="M x y C ..." data-delay=".3" data-dur="3" data-scale="1.3"/>`
   whose path is where the camera centre goes (a picture with `mv-path-*` or 3+ `mv-topple-*` tracks automatically; `"track": false` in the sidecar turns it off).
   A tracking picture does not use `focus`; remove the sidecar `focus` and `focus_word` then.
6. Speech bubbles (`say`, sidecar `labels`): about 1 unit in 3 gets one, up to 2 when two things talk. Creatures, objects, people without a name. At most 4 words / 24 characters,
   no digits, a feeling or reaction, no facts, no real named person, `to` = the speaker's mouth/front, `word` = a word from the unit text. Not the same line twice in
   neighbouring units. Safe area x 120-1800, y 80-860 and not in the top-right corner (logo); keep clear of faces and the centre object. At most 3 labels per unit, 1 `name`/`num` kept as they are.
7. Sidecar: keep valid JSON; add `"motion": "<one short line: what you chose and why>"`.

## Checks (cheap, do them)
- `SLUG=<slug> python3 tools/preview/motion_preview.py <scratch>/pv <uid> ... --times 0.5,1.5,2.5,3.5,4.5` -> `<uid>_motion.png` strips; look at ONE strip per kind of motion you used (not every unit).
  It must print `no page errors`.
- `python3 tools/preview/labelshot.py <slug> <scratch>/lab <uid> ...` for the units with new bubbles; it prints problems (fix them).
- XML valid (python `xml.dom.minidom`), JSON valid.
Report: units changed / left alone, motion kinds used (counts), bubbles added, tracking pictures, wanted-but-missing motions, known flaws.

**Attachment check (mandatory):** every part you move or redraw must be attached to its body (`tools/art_spec.md` 7A). Name every moving group after the thing (head noun last, `tools/axis_catalog.md`), then before reporting run `axisfix` -> `splitlimbs` -> `partaxis` -> `attachcheck` (`python3 tools/fix/axisfix.py <slug> <your uids>` -> `tools/fix/splitlimbs.py` -> `tools/check/partaxis.py` -> `tools/check/attachcheck.py`, 0 problems) and look at `tools/preview/motionaudit.py` strips for pictures with creatures, machines or hinged things; the lead re-checks the built page with `tools/check/final_check.py`.

**Variety (mandatory, art_spec 7B):** the video has a theme pack (`tools/concepts_catalog.md`, `python3 tools/concepts.py <slug>`). Over your units use >= 4 of its compositions and >= 5 of its motion kinds, and give at least 1 picture in 6 a moving, named small prop (`mv-core-drop` / `mv-rollby` / `mv-topple` / `mv-bouncing` / `mv-swing` / `mv-rise` / `mv-popin` / `mv-toss` / `mv-coast` …) off the subject. Before reporting run `python3 tools/check/variety_check.py <slug> --report` and put its object-kind count and prop count in your report.

**Centre motions (mandatory, art_spec 7 table "Centre-motion justification"):** `mv-core-heartbeat / swell / tremble / ping / wobble / squeeze / pop / stamp / drop` only when the sentence has the word or the group name is that thing (heart, balloon, radar, volcano, vase …); otherwise `glide / sway / approach / orbit / flicker`. The builder's `corefix.py` rewrites and caps the rest (15 % per type), so an unjustified heartbeat never survives. The frog stands BESIDE a pulsing object (never on it): leave room next to it. 10 more object kinds are listed in art_spec 7 (`teeter jiggle peek spiral zigzag lift scatter converge nudge hatch`); use them when the sentence says exactly that, and count them toward the moving-prop quota.

---

### History
- 2026-10-22 (miya, repeated): motions decided per unit, not from a fixed list. 2026-10-27: repetition follows the narration. 2026-10-29: frog gags, attachment check. 2026-10-31: variety. 2026-11-05: centre-motion justification.
- 2026-11-14 (miya): dated notes moved here; no rule changed.
