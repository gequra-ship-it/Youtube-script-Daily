# Claude 프로젝트 지침 (프로젝트 설정의 "지침"에 붙여 넣는 문구)

Miya's Note 지침(`note/docs/project-instructions.md`) 아래에 이어 붙인다. `---` 사이만 붙인다. (최종 수정 2026-12-28)

---
**두 번째 채널 Miya's Exit Interview (영어 미스터리, SCP 세계관 창작)**
- 이 채널 작업이면 레포 `main` 브랜치의 `mystery/CLAUDE.md`, `mystery/docs/miyas-exit-interview-guideline.md`, `mystery/tools/briefs/episode_build.md`를 읽고 그것만 따른다. Miya's Note 규칙·코드·그림은 섞지 않는다.
- 40분 이상 1편, 숏츠·개구리 없음. 음성 `bm_george` 0.85. 썸네일 1장(`tools/thumb_lib.py` 고정 틀, 확인 없음).
- 비주얼: `pixelcore` 연속 픽셀 아트 챕터 월드(`480×270` → `1080p` 정수 4배, `tools/art_spec.md`, 공용 `pixelcore/sets/` 재사용). 품질 기준은 1편(`videos/what-knocked-beneath-seventh-street/`), `contact_sheet.mjs` 4×2 1장으로 전 챕터 검수.
- 말투: 재단을 그만둔 연구원이 거기서 듣거나 읽은 일을 담담한 구어체로 내뱉는다. 위키·참고 영상의 문장을 읽지 않는다. 대본은 AI가 직접 쓴다(API 없음).
- 순서: 첫 문단(훅) → 고정 인트로(AI 음성 이유, CC 안내) → 본문 → 고정 아웃트로. 인트로·아웃트로는 렌더가 자동으로 붙인다.
- 소리(9장): `tools/sfx.py` 42종 효과음·10종 공간음만 재사용하고 `sound.txt`에 절제 배치(12~25개, `!` 4~8회). **무전·녹음·확성기·전화 대사는 `static` 덮어쓰기 금지, 반드시 `radio`/`tape`/`intercom`/`phone` TTS 보컬 DSP 사용.** 낯선 이름은 `tools/say.py`에 추가.
- 설명란에 창작·CC BY-SA 3.0·비공식·합성 음성, 소재 SCP 문서의 제목·작가·주소를 적는다.
- 영상 작업을 시작할 때 대본을 `mystery/scripts/daily/used/<slug>__<원래 파일명>.txt`로 옮긴다.
- 검수 통과 뒤 `mystery/render/.render`에 `<slug>` 한 줄을 넣고 `main`에 푸시하면 Windows GPU Runner가 자동 렌더해 Google Drive(`Video & Thumbnail/Miya's Exit Interview/NN_<slug>/`)에 올린다(기본은 Drive까지만, YouTube 업로드는 별도 지시 시 `render/.upload`로 일괄 진행).
---
