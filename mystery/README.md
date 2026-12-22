# Miya's Exit Interview — script generation and video pipeline

All paths below are relative to this folder (`mystery/`); run commands after `cd mystery`. Workflows stay in `../.github/workflows/mystery-*.yml`.

English mystery channel **Miya's Exit Interview** (fiction in the SCP setting, one long video a day). Same folder structure and working order as Miya's Note, but no shared code, rules, art or sounds. Start with `CLAUDE.md`, then:

- Guideline: `docs/miyas-exit-interview-guideline.md` (core) + `docs/guideline/` (chapters)
- Tools and their order: `tools/README.md`; picture spec `tools/art_spec.md`
- Scripts: `scripts/daily/` (waiting), `scripts/daily/used/<slug>__<original name>.txt` (made into a video)
- Per video: `videos/<slug>/`; render trigger `render/.chunked`
- Repo change log: `docs/repo-changes.md`

| Step | Workflow |
|---|---|
| Script, every day 05:00 KST | `mystery-script.yml` → `generators/daily.py` |
| Render and Drive | `mystery-render.yml`, started by `render/.chunked` |
| YouTube | not built yet (guideline 22) |

Pushing a changed `render/.chunked` starts a render that overwrites the Drive files of that video.
