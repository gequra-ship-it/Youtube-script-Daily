# Miya's Exit Interview

English mystery channel: fiction in the SCP setting, told over films drawn in dots, 40 minutes or more each. Paths are relative to this folder (`mystery/`).

- Start: `CLAUDE.md` (rules of the owner, which document for what)
- Make a film from a script: `tools/briefs/episode_build.md`
- Tools: `tools/README.md` · Third party data and licences: `docs/THIRD_PARTY.md`, `pixelcore/LICENSE`

| Workflow (`../.github/workflows/`) | Started by | Does |
|---|---|---|
| `mystery-render-win.yml` | a push that changes `render/.render` | films on the PC with the graphics card, one after another, then Google Drive |
| `mystery-youtube.yml` | by hand or `render/.upload` | dry run; only with `--upload` a private, scheduled video |
| `mystery-script.yml` | not used | the old script generator |

Stories and narration scripts: CC BY-SA 3.0, based on the SCP Foundation wiki (https://scp-wiki.wikidot.com/). Unofficial.
