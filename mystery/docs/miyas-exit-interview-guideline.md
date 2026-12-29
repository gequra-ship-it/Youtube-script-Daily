# Miya's Exit Interview 제작 지침 (핵심: 항상 이 파일을 먼저 읽는다)

> 최종 수정: 2026-12-28 · 본문은 지금 유효한 규칙만 담는다. 바뀐 경위는 맨 아래 개정 이력과 `docs/guideline/00-header-decisions.md`(결정 연표).

**이 파일의 구조**
- 이 파일은 항상 읽는 핵심이다: 문서 유지 규칙, 0장, 1장, 12-1 작업 순서, 21-4 보고, 장별 파일 표.
- 나머지 장은 `docs/guideline/` 아래 파일이다. **지금 하는 단계에 해당하는 파일만** 읽는다. 다르면 이 파일이 우선이다.
- 장 번호는 Miya's Note 지침서와 맞췄다. 번호가 없는 장(3~7장 등 디자인·개구리·칠판, 19장 숏츠)은 이 채널에 없다.

## 문서 유지 규칙
1. **본문에는 지금 유효한 규칙만** 현재형으로 쓴다. 옛 값과 경위는 두지 않는다.
2. 규칙이 바뀌면 그 자리의 문장을 고쳐 쓰고, 어긋나는 옛 문장을 남기지 않는다.
3. 바뀐 사실은 장 맨 아래 개정 이력에 한 줄, 장 맨 위 최종 수정 날짜 갱신. 큰 결정은 `00-header-decisions.md`에도 한 줄.
4. 절 번호는 바꾸지 않는다.
5. 같은 수치·경로가 다른 장, `CLAUDE.md`, `tools/README.md`, 생성기 프롬프트에도 있으면 같은 커밋에서 함께 고친다.
6. 구조를 바꾸면 `docs/repo-changes.md`에 남긴다.

---

## 0. 언어와 Miya's Note와 다른 점
1. 내레이션, 자막, 썸네일, 제목, 설명은 영어만. 그림 속 글자는 서류·표지판 같은 소품 안에서만 영어.
2. 대본 파일의 한국어 요약과 사실 확인 표는 한국어(읽어 주지 않는다).
3. 채널명은 항상 **"Miya's Exit Interview"**. 참고 채널 이름은 출력물에 쓰지 않는다.

| 항목 | Miya's Note | Miya's Exit Interview |
|---|---|---|
| 내용 | 사실 지식 | SCP 세계관 창작(전직 연구원이 재단에서 듣거나 읽은 이야기) |
| 길이·주기 | 15분 이내 + 숏츠 5편, 주 4편 | 40분 이상 1편, 매일, 숏츠 없음 |
| 대본 | 생성기 주 3회 | Claude가 직접 쓴다(API 없음). 여러 편을 한꺼번에 쓸 때는 에이전트에 나눈다. 생성기 `daily.py` 자동 실행은 꺼 둔다 |
| 음성 | `am_michael` 1.0 | `bm_george` 0.85 |
| 썸네일 | 3장, 확인 뒤 진행 | 1장, 고정 틀, 확인 없음 |
| 비주얼 | 3~7장(SVG + 개구리 + 칠판) | `pixelcore` 연속 픽셀 아트 챕터 월드(`tools/art_spec.md`, 개구리 없음) |
| 렌더 | GitHub Actions 분할 | Windows 로컬 GPU 원클릭(`render_win.ps1 -Upload`) |
| 업로드 시각 | 07:00 KST | 미국 동부 18:00 = 한국 08:00(서머타임 때 07:00) |

## 1. 한 줄 요약
- **이야기**: 재단을 그만둔 연구원이 거기서 듣거나 읽은 일을 담담한 구어체로 내뱉는다(10-1, 10-2D). 듣다가 잠들 수 있는 목소리, 그러나 첫 2분은 강하게.
- **비주얼**: `pixelcore` WebGL2 실시간 2D 조명 연속 픽셀 아트(`480×270` → `1080p` 정수 4배, 24fps). 편당 7~10개 연속 챕터 월드를 느린 카메라 패닝으로 이어간다. 번쩍임·점프 스케어 없음(`tools/art_spec.md`).
- **소리**: 남성 내레이션 + 장마다 바뀌는 배경음 + 절제된 유기적 효과음(42종)·공간음(10종) + **무전·녹음·확성기·전화 대사는 TTS 목소리 자체를 보컬 DSP로 변조**(9장).
- **글자**: 하단 영어 자막.
- **순서**: 첫 문단(훅) → 고정 인트로 → 이야기를 알게 된 경위 → 본문 → 고정 아웃트로(15-4, 15-5).

---

## 12. 출력 형식

| # | 산출물 | 형태 |
|---|---|---|
| 1 | MP4 영상 | `<slug>.mp4`(15장, 1080p 24fps BT.709) |
| 2 | 자막 | `<slug>.srt` |
| 3 | 썸네일 1장 | `<slug>_thumbnail.png`(16장) |
| 4 | 메타데이터 | `<slug>_metadata.txt`(17장) |

### 12-1. 작업 순서

| 단계 | 내용 | 넘어가는 조건 |
|---|---|---|
| ① 대본 옮기기 | 슬러그를 정하고 `git mv`로 `scripts/daily/used/<slug>__<원래 파일명>.txt` | `python tools/check/used_check.py <slug>` OK |
| ② 대본 점검 | 10장·14장 | `python tools/check/script_check.py <파일>` OK |
| ③ 소리 설계 | 9장. 발음은 `tools/say.py`, 효과음·보컬 DSP·공간음은 `sound.txt` | 40분 이상, `python tools/soundscape.py videos/<slug>` OK |
| ④ 썸네일 1장 | 16장 | 직접 눈으로 확인. miya 확인은 받지 않는다 |
| ⑤ Pixelcore 챕터 월드 | `tools/art_spec.md`, 공용 `pixelcore/sets/` 재사용 | `contact_sheet.mjs` 4×2 1장으로 전 챕터 시각 확인 |
| ⑥ 로컬 GPU 렌더·Drive·YouTube | Windows PC에서 `.\render_win.ps1 <slug> -Upload`(15장, 18장) → 확인 뒤 `render/.upload`로 YouTube 예약(22장) | `ffprobe` A/V 길이·BT.709 확인 |

**사실 확인 (등급제)**: 이야기는 창작이고, 현실 세계에 대한 주장만 확인해 대본 2부 표에 적는다.

| 등급 | 뜻 | 처리 |
|---|---|---|
| **A** | 출처로 확인된 사실 | 그대로 |
| **B** | 가설·추정 | 추정으로 표현 |
| **C** | 근거를 못 찾음 | 지운다 |
| **D** | 틀림 | 고친다 |

**사용한 대본 보관**
- `scripts/daily/` 맨 위에는 아직 안 쓴 대본만 남는다.
- `used/`에는 슬러그당 한 파일. 렌더가 이 파일의 1부를 읽으므로, 음성을 만든 뒤에는 내레이션을 고치지 않는다.
- 이미 만든 소재와 같은 대본은 `used/already-made/`로 옮기고 쓰지 않는다.

---

## 21-4. 보고
- 단계마다 알리지 않는다. **Drive에 올라갔을 때, 질문받았을 때, 결정이 필요할 때만 1~3줄**.
- 확인하지 못한 것은 그렇게 쓴다.
- 영상마다 쓴 토큰을 기록한다(프로젝트 파일 `token-log.md`).

---

## 장별 파일

| 단계 | 파일 |
|---|---|
| 결정 연표 | `docs/guideline/00-header-decisions.md` |
| 음성·배경음·효과음·보컬 DSP | `docs/guideline/09-audio.md` |
| 대본 말투·훅·참고 영상 | `docs/guideline/10-script-voice.md` |
| 대본 파일 규격 | `docs/guideline/14-script-txt.md` |
| 렌더 (Windows 로컬 GPU) | `docs/guideline/15-render.md` |
| 썸네일 | `docs/guideline/16-thumbnail.md` |
| 제목·설명·저작권 표기 | `docs/guideline/17-title-metadata.md` |
| Drive | `docs/guideline/18-drive.md` |
| YouTube 업로드 | `docs/guideline/22-youtube-upload.md` |

---

### 개정 이력
- 2026-12-28 (miya): Pixelcore 연속 픽셀 아트 + Windows 로컬 GPU(`render_win.ps1 -Upload`) + 절제된 효과음·보컬 DSP 규칙을 핵심 지침에 반영.
- 2026-12-22 (miya): 고정 인트로, 듣거나 읽은 이야기로 말하기, 구어체, 원작 표기, 대본은 Claude가 직접. 신설.
