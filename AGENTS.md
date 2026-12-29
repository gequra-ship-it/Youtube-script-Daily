# 레포 안내 (모든 AI 에이전트 공통 시작 지침)

> 이 파일은 `CLAUDE.md`와 동일한 내용의 공용 진입점이다(Codex, Antigravity, Gemini 등 `AGENTS.md`를 자동 로드하는 모든 AI용).

채널 두 개가 폴더로 분리되어 있다. 작업 대상 채널의 문서만 읽고 따른다.

| 작업 | 먼저 읽을 파일 |
|---|---|
| Miya's Note | `note/CLAUDE.md` → `note/docs/miyas-note-guideline.md` |
| Miya's Exit Interview (미스터리) | `mystery/CLAUDE.md` → `mystery/docs/miyas-exit-interview-guideline.md` → `mystery/tools/briefs/episode_build.md` |

- 두 채널의 코드·규칙·그림·소리를 섞지 않는다.
- **미스터리 채널 기본 자동 동작**: 사용자가 대본을 주거나 새 편 제작을 요청하면 별도 추가 지시 없이 `mystery/tools/briefs/episode_build.md`와 `mystery/docs/guideline/09-audio.md`를 따르고, `mystery/videos/what-knocked-beneath-seventh-street/` 수준으로 제작·검수한 뒤 `mystery/render/.render`에 푸시해 Windows GPU 자동 렌더 및 Google Drive 업로드까지 완료한다(YouTube 업로드는 별도 지시 시에만).
- 비밀값(`RCLONE_CONF`, API 키, `LAB_YT_*`)은 읽거나 출력하지 않는다.
