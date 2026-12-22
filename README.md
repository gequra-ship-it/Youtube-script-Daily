# YouTube channels

| Folder | Channel | Read first |
|---|---|---|
| `note/` | **Miya's Note** (English knowledge videos) | `note/README.md`, `note/CLAUDE.md` |
| `mystery/` | **Miya's Exit Interview** (SCP-setting fiction, long listen) | `mystery/README.md`, `mystery/CLAUDE.md` |

The two share only this repository and `.github/workflows/`. Same folder structure, but neither imports code, rules, art or sounds from the other.

| Workflow | Channel |
|---|---|
| `schedule.yml`, `schedule_owl.yml`, `schedule_igwahyung.yml`, `rework.yml` | Note: script generation |
| `yt-stats.yml`, `yt-reschedule.yml`, `yt-replace-long.yml`, `yt-update-desc.yml` | Note: YouTube |
| `mystery-script.yml` | Exit Interview: one script a day |
| `mystery-render.yml` | Exit Interview: render, Drive, YouTube schedule |
| `mystery-youtube.yml` | Exit Interview: YouTube upload by hand, key check |

Branches: `main` (scripts, scheduled workflows, everything of the Exit Interview), `render-pipeline` (Note video production). No other long-lived branches.
