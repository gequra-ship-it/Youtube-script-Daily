# Mystery channel guideline (draft 2026-12-22, current rules only)
Concept (miya 2026-12-22): a fictional researcher who slipped out of the SCP Foundation tells what happened inside.
Separate from `docs/miyas-note-guideline.md`; Note rules do not apply unless stated.
| Topic | Rule |
|---|---|
| Language | Narration, titles, descriptions: English only |
| Format | 1 long video/day, 40-45 min, no shorts, no subscribe ask in body |
| Script | 7,000-7,600 words (about 172-180 words/min at Kokoro 0.85; re-measure on the first real script) |
| Structure | cold open with a concrete incident → 7 chapters → slow closing; each chapter ends quietly on something still unexplained |
| Hook / retention | First 2 sentences overturn an assumption and name the cost; within 300 words an event with a consequence and one real answer; one central question stays open to the last chapter; a reversal mid-episode; background in pieces of 3 sentences or less (`HOOK` in `generators/interview.py`) |
| Narrator | One fictional former researcher, first person, calm, confessional. No real name, no claim of real experience outside the fiction; the description and first screen say it is fiction |
| Stories | Original stories in the SCP setting, or adaptations of specific wiki articles with per-article credit. Real-world facts mentioned inside must be true |
| Real people | No living private persons; no victim-blaming; no graphic detail of real deaths beyond news-level wording |
| Source use | Reference videos give topic and structure only; sentences are written fresh; never name the reference channel |
| SCP license | Every video is SCP-derived: CC BY-SA 3.0 credit block in every description, script shared under the same license. Adapted article: title, author, URL required. No SCP-173 photo/likeness, no wiki images (each has its own license); draw our own. State it is unofficial |
| Voice | Kokoro `bm_george` (alt `bm_lewis`), speed 0.85, paragraph pauses 0.6-0.9 s |
| Visuals | `docs/art_spec.md`: dark stills incl. creature and incident scenes; slow pan/zoom, 3 s cross-fade; every still has calm horror motion (moving objects or figures plus rain, mist, dust or screen static, `tools/motion.py`); pictures drawn with `tools/artkit.py`; no flashes, no jump scares |
| Sound | One of 10 horror beds (`tools/bgm.py`) per video, never the same as the previous one, far below the voice; no SFX bursts |
| Korean summary | Every script file starts with a Korean summary for miya (comment block, not narrated); file name uses the Korean title, as in Note |
| Subtitles | Burned in, English, small, bottom centre; .srt kept for YouTube |
| Deliverables | MP4 + SRT + one thumbnail (no A/B/C, no check first; miya 2026-12-22) + metadata txt (title, description, chapters, sources, credits, hashtags) |
| Gate | Render to Drive → miya OK → upload (private + schedule) |
| Secrets | `LAB_YT_*` names only; never read or print values |
| Separation | Only `mystery/**` and `mystery-*.yml`; never edit Note workflows, `render/.chunked`, `render/.upload` |
