# Miya's Exit Interview 안내 (Claude가 세션 시작 때 읽는 파일)

> **경로 기준:** 이 채널 파일은 모두 `mystery/` 아래에 있다. 문서 속 경로는 `mystery/` 기준이고 명령도 `cd mystery` 뒤에 실행한다. `.github/workflows/mystery-*.yml`만 레포 루트에 있다. Miya's Note(`note/`)의 규칙·코드·그림·소리는 여기에 적용하지 않는다.

> 최종 수정: 2026-12-28 · 이 파일은 요약과 길잡이다. 규칙의 원본은 지침서이고, 다르면 지침서가 우선이다.

SCP 재단을 그만둔 연구원이 안에서 보고 듣고 읽은 일을 들려주는 영어 미스터리 채널이다. **영상 작업을 하기 전에 지침서 핵심 파일을 끝까지 읽고 따른다.** 폴더 구조와 작업 방식은 Miya's Note와 같고, 다른 점은 핵심 파일 0장 표에 있다.

## 먼저 읽을 파일

| 파일 | 내용 |
|---|---|
| `docs/miyas-exit-interview-guideline.md` | 지침서 핵심(항상 읽는다). 맨 아래 표에서 지금 단계에 해당하는 장만 `docs/guideline/`에서 읽는다 |
| `tools/briefs/episode_build.md` | **에이전트 표준 작업 지시문** (대본→사운드→Pixelcore→`.render` 자동 렌더·Drive 업로드 전체 절차, 기준 템플릿: `videos/what-knocked-beneath-seventh-street/`) |
| `tools/README.md` | 도구 목록·사용법, `videos/<slug>/` 폴더 구성 (Pixelcore Windows 로컬 GPU 파이프라인) |
| `tools/art_spec.md` | Pixelcore 연속 픽셀 아트 영상 명세 |
| `docs/repo-changes.md` | 구조 변경 기록 |
| `docs/project-instructions.md` | 프로젝트 채팅 설정에 붙이는 짧은 지침의 원본 |
| `brand/README.md` | 채널 이름·로고·배너·설명란 |

## 폴더

| 폴더 | 내용 |
|---|---|
| `generators/` | (자동 실행 꺼짐) 대본 생성(`daily.py`), 참고 영상 소재 노트(`source_notes.py`) |
| `scripts/daily/` | 아직 안 쓴 대본. `history.txt`(쓴 참고 영상), `premises.txt`(쓴 소재), `used/`(영상에 쓴 대본), `used/already-made/` |
| `pixelcore/` | `xikhar/pixelcore` WebGL2 픽셀 아트 엔진(`engine/`, `rows/`, `scripts/`) 및 채널 공용 세트 모듈(`sets/`) |
| `tools/build/` `check/` `writing/` `publish/` | 실행 도구(용도별). `tools/*.py`는 음성·음향·썸네일 공용 라이브러리 |
| `videos/<slug>/` | 영상별 원본(`video.json`, `film.json`, `index.html`, `scene.js`, `sound.txt`, `thumb.py`, `deliver/`) |
| `setup_win.ps1`, `setup_runner_win.ps1`, `check_gpu.ps1`, `render_win.ps1` | Windows PC 세팅, Self-Hosted Runner 등록, GPU 점검, 원클릭 렌더·업로드 스크립트 |
| `render/.render`, `render/.upload` | `.render`: Windows GPU Runner 자동 렌더→Drive→YouTube 트리거 / `.upload`: Drive 완성본만 YouTube 예약 |

- 이 채널은 `main` 브랜치만 쓴다. `render-pipeline`은 Note 전용이다.

## 자동 GPU 렌더 & 업로드 (Windows Self-Hosted Runner)

- **자동 파이프라인(기본)**: `mystery/render/.render`에 `<slug>` 한 줄을 넣고 `main`에 푸시하면 `.github/workflows/mystery-render-win.yml`이 Windows GPU Runner에서 렌더 → **Google Drive 업로드(`RCLONE_CONF`)까지만** 자동 실행한다(YouTube 업로드는 나중에 `render/.upload`로 일괄 진행). 끝나면 `.render` 줄을 지운다.
- **Windows PC 최초 1회 등록**: `.\setup_runner_win.ps1 -Token <GitHub_Runner_Token> -AsService` → `.\fix_runner_user.ps1` (수동 실행은 `.\render_win.ps1 <slug> -Upload`).
- 비밀값(`RCLONE_CONF`, API 키, `LAB_YT_*`)은 읽거나 출력하지 않는다.

## 항상 지킬 것

| 주제 | 규칙 | 지침서 |
|---|---|---|
| 언어 | 영상에 들리고 보이는 것은 영어만. 대본 파일 맨 앞에 miya가 읽을 한국어 요약 | 0장, 14장 |
| 작업 순서 | 대본 `used/`로 이동 → 대본 점검 → 소리 설계(`sound.txt`) → 썸네일 1장 → Pixelcore 챕터 월드 작성·4×2 컨택트 시트 검수 → Windows 로컬 GPU 렌더·Drive 업로드 → YouTube 예약 | 12-1 |
| 대본 | 훅 규칙(첫 두 문장, 2분 안 결과 장면, 5분 안 질문 3개 이하·숫자 4개 이상)과 5분 이후 규칙(전환 450단어 이내, 열린 질문 2개 이상, 큰 반전 두 번, 5부 훅 지도). `tools/check/script_check.py`가 OK | 10장 |
| 말투 | 재단을 그만둔 사람이 내뱉는 담담한 구어체. 인트로·본문·아웃트로 모두 | 10-1 |
| 이야기 방식 | 재단에서 들었거나 읽은 이야기로 전한다. 2번째 문단에서 알게 된 경위, 본문에 진행자가 16~22번. 위키 문장을 읽지 않는다 | 10-2D |
| 인트로·아웃트로 | 합칠 때 자동으로 붙는다(첫 문단 뒤 / 맨 끝). 대본에 쓰지 않는다 | 15-4, 15-5 |
| 대본 쓰기 | Claude가 직접(API 없음). 자동 생성 워크플로는 꺼 둔다 | 0장 |
| 참고 영상 | `@monsterlab_k`. 주제와 반전 순서만 쓰고 문장·설정·인물은 새로 쓴다. 채널 이름 금지 | 10-2B |
| 사용한 대본 | 영상 작업을 **시작할 때** `git mv`로 `scripts/daily/used/<slug>__<원래 파일명>.txt`. 슬러그당 하나. `used_check.py`가 OK가 아니면 렌더가 멈춘다 | 12-1 |
| 창작 표시 | 모든 설명란에 창작·SCP CC BY-SA 3.0·비공식·합성 음성 표기 + 소재 문서 제목·작가·주소 | 17장 |
| 음성·효과음 | Kokoro `bm_george` 0.85(분당 약 129단어, 40분+). 효과음 42종·공간음 10종(`tools/sfx.py`) 재사용, 절제된 배치(12~25개, `!` 4~8회). 무전·녹음·확성기·전화 대사는 `static` 덮어쓰기 금지, 반드시 `radio`/`tape`/`intercom`/`phone` 보컬 DSP 사용 | 9장 |
| 썸네일 | 영상당 1장, `tools/thumb_lib.py` 틀만 쓴다. 확인 없이 올린다 | 16장 |
| 비주얼 | `pixelcore` 연속 픽셀 아트 챕터 월드(`480x270` -> `1080p` 정수 4배, `film.json` + `scene.js`), 지면 고정 보폭(`58px/cycle`)·단일 연속 보행(`zoom 1.0` 고정)·~2.8초 부드러운 클로즈업 줌, 개구리·마스코트 없음. 템플릿: `videos/what-knocked-beneath-seventh-street/` | `tools/art_spec.md` |
| 보고 | Drive에 올라갔을 때, 질문받았을 때, 결정이 필요할 때만 1~3줄 | 21-4 |
| 문서 유지 | 본문에는 지금 유효한 규칙만. 이력은 장 맨 아래 한 줄 | 핵심 파일 |

---

### 개정 이력
- 2026-12-30 (miya): CUDA 13 Kokoro TTS·NVIDIA `h264_nvenc`·숨김 사용자 세션 Runner·Drive 단독 기본 업로드/C: 캐시 자동 정리, 픽셀 아트 인트로/아웃트로(`pixel_intro_outro.py`), 지면 고정 보폭(`58px/cycle`)·단일 연속 보행·부드러운 클로즈업 줌 규칙화, 구형 샘플(`knock-sample`) 및 미사용 워크플로(`win-disk-cleanup.yml`) 정리.
- 2026-12-28 (miya): Windows PC 원클릭 세팅(`setup_win.ps1`)·Drive 자동 업로드(`render_win.ps1 -Upload`), 절제된 효과음 42종·공간음 10종·TTS 보컬 DSP(`radio`/`tape`/`intercom`/`phone`) 규칙 반영(9장, 15장, 18장).
- 2026-12-27 (miya): 기존 SVG 정지화면·GitHub Actions CPU 렌더 파이프라인 제거. `xikhar/pixelcore` 기반 Windows 로컬 GPU 연속 픽셀 아트 파이프라인(Plan B)으로 전환(`pixelcore/`, `capture_pixelcore.mjs`, `render_win.ps1`, `videos/knock-sample/` 템플릿).
- 2026-12-22 (miya): 채널 시작. Miya's Note와 같은 구조로 정리(`scripts/daily/used/`, 장별 지침서, `render/.chunked`).
