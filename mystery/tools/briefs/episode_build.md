# Miya's Exit Interview — AI 에이전트 표준 작업서 (Standard Operating Workbook)

> 최종 수정: 2026-12-28 · **어떤 AI(Claude, Gemini, Codex 등)가 투입되더라도 동일한 품질과 방식으로 에피소드를 제작·렌더·업로드하기 위한 단일 실행 매뉴얼이다.**
> 규칙의 세부 원본은 `docs/miyas-exit-interview-guideline.md`와 `docs/guideline/*.md`에 있으며, 모든 명령은 `mystery/` 폴더 기준이다.

---

## 0. 전체 파이프라인 한눈에 보기

```
[AI 에이전트 (원격/로컬)]
  1. 대본 선택 → scripts/daily/used/<slug>__<원본>.txt 이동 & 검증
  2. video.json · bgm_log.txt · 썸네일 · 메타데이터 작성
  3. sound.txt 작성 (42종 효과음·10종 공간음 재사용 + TTS 보컬 DSP)
  4. Pixelcore 연속 챕터 월드 작성 (film.json + index.html + scene.js)
  5. 4×2 컨택트 시트 1장으로 전 챕터 시각 검수
  6. mystery/render/.render 에 <slug> 적고 main 푸시
          │
          ▼  (GitHub Actions: mystery-render-win.yml 자동 실행)
[Windows PC Self-Hosted GPU Runner]
  7. Kokoro TTS + soundscape 믹스 + Chrome D3D11 GPU Raw-RGBA 1080p BT.709 렌더
  8. RCLONE_CONF로 Google Drive (Video & Thumbnail/Miya's Exit Interview/NN_<slug>/) 자동 업로드
          │
          ▼  (GitHub Actions: ubuntu-24.04 후속 잡 자동 실행)
[YouTube 자동 비공개 예약]
  9. yt_upload.py로 다음 빈 날짜 18:00 ET(한국 08:00) 비공개 예약
 10. 완료 후 mystery/render/.render 비우기
```

---

## 1단계. 대본 예약 및 검증 (필수 선행)

1. `scripts/daily/`에서 아직 안 쓴 대본 1개를 고르고 영문 슬러그(`<slug>`, 소문자·숫자·하이픈만)를 정한다.
2. **작업 시작 시** `git mv`로 `used/`에 옮긴다(원문 그대로, 슬러그당 1파일).
   ```bash
   cd mystery
   git mv "scripts/daily/<원래파일명>.txt" "scripts/daily/used/<slug>__<원래파일명>.txt"
   python3 tools/check/used_check.py <slug>
   python3 tools/check/script_check.py "scripts/daily/used/<slug>__<원래파일명>.txt"
   ```
3. 낯선 고유명사·발음이 있으면 `tools/say.py`의 `SAYS`에 추가한다(자막 철자는 유지되고 음성 발음만 바뀜).

---

## 2단계. `videos/<slug>/` 기본 파일 세팅

1. `videos/bgm_log.txt`를 확인해 가장 적게 쓰고 직전 편과 다른 배경음 1개를 고른다(`drone`, `heartbeat`, `vents`, `music_box`, `radio`, `cave`, `choir`, `clock`, `deep`, `metal`).
2. `videos/<slug>/video.json` 작성:
   ```json
   {"dest": "Miya's Exit Interview/NN_<slug>", "bgm": "<bgm이름>"}
   ```
   (`NN`은 두 자리 순번: `01`, `02`, `03`...)
3. `videos/<slug>/thumb.py` 작성 후 썸네일 1장 생성(`tools/thumb_lib.py` 고정 틀만 사용):
   ```bash
   python3 -B videos/<slug>/thumb.py videos/<slug>/deliver/<slug>_thumbnail.png
   ```
4. `videos/<slug>/deliver/<slug>_metadata.txt` 작성(17장 규칙: `=== TITLE ===`, `=== DESCRIPTION ===`, 창작·SCP CC BY-SA 3.0·비공식·합성 음성 표기 + 원작 문서 제목·작가·URL 필수).

---

## 3단계. 사운드 설계 (`videos/<slug>/sound.txt`) — 재사용 규칙

**절대 금지:**
- 효과음을 새로 만들거나 외부 샘플을 쓰지 않는다. `tools/sfx.py`에 검증 완료된 **원샷 42종·공간음 10종**만 재사용한다.
- **무전기·녹음기·확성기·전화 대사에 `static` 효과음을 원본 TTS 위에 덮어씌우지 않는다.** 반드시 보컬 DSP 모드(`radio`, `tape`, `intercom`, `phone`)로 TTS 목소리 자체를 변조한다.
- 비유·부정문("들리지 않았다")에는 효과음을 넣지 않는다.

**권장 밀도 (40~60분 1편 기준):**
- 원샷 효과음: **12~25개** (`GAIN_UNDER = 0.075`)
- 단독 정지 효과음(`!`): **4~8회 이내** (`GAIN_ALONE = 0.175`, 이야기 핵심 반복음 우선)
- 공간음(`room <name>`): 장소가 바뀔 때만 (`GAIN_ROOM = 0.0075`, 끌 때는 `room none`)
- 정적(`pause 1.2~1.8`): 가장 무서운 문장 직전

**형식 (`문단 | 대본의 정확한 낱말 | 동작`):**
```text
# 공간음·배경음
1 | | room rain
45 | | room cave

# 보컬 직접 변조 (TTS 파형 변조 — static 깔기 금지)
18 | stay in your rooms | radio
62 | surface biosphere | tape
94 | all personnel report | intercom
112 | do not open the door | phone

# 절제된 효과음 (@배수, L/R 패닝, ! 단독 정지)
7 | knocked three times | knock_stone x3 !
33 | heavy iron door | door @0.8 L
108 | They were all looking at me | pause 1.4
```

**검증 (통과 필수):**
```bash
python3 tools/soundscape.py videos/<slug> --find   # 후보 자리 조회
python3 tools/soundscape.py videos/<slug>          # OK N cues 확인
```
전체 42종 효과음·10종 공간음 목록과 DSP 스펙은 `docs/guideline/09-audio.md` 참고.

---

## 4단계. Pixelcore 연속 챕터 월드 작성 (`tools/art_spec.md`)

기준 템플릿: `videos/what-knocked-beneath-seventh-street/` 및 `videos/the-brass-canister-in-sub-level-three/` (7챕터 풀버전).

1. **`videos/<slug>/film.json`**: 대본 1문단~마지막 문단을 빠짐없이 순서대로 7~10개 챕터로 분할. **반드시 `"page": "index.html"`과 `"extra": "ch=N"`을 분리**한다(`"index.html?ch=1"`처럼 합치면 뒤에 `?paused=1`이 중복 붙어 모든 챕터가 1장으로 렌더됨).
   ```json
   {
     "engine": "pixelcore",
     "resolution": [480, 270],
     "chapters": [
       {"id": "ch01", "page": "index.html", "extra": "ch=1", "paras": [1, 22]},
       {"id": "ch02", "page": "index.html", "extra": "ch=2", "paras": [23, 48]}
     ]
   }
   ```
2. **`videos/<slug>/index.html` + `scene.js`**:
   - **`index.html`의 `<body>` 안에 `<canvas id="view"></canvas>` 필수** (누락 시 `app.renderer`가 `null`이 되어 `registerRamps` 에러 발생).
   - 반드시 채널 공용 모듈 `pixelcore/sets/{palette,backdrops,props,film,horror,rig,biomes,anomalies,vehicles,creatures,weather}.js`를 조합해 재사용하고, 최하단은 `await createMysteryFilm({ ..., paintWorld: spec.paint, setupScene: spec.setup })` 형식으로 호출한다:
     - **인물·물리 (`sets/rig.js`)**: `createArticulatedActor`(9종 직업 × 9종 포즈: `stand/walk/run/sit/crouch/work/climb/row/drive`, 역주행 없는 2-Bone IK + Verlet 코트·스카프), `evalDrop2D`(낙하·반동), `drawPendulumLamp`(진자 조명)
     - **배경 바이옴 (`sets/biomes.js`)**: 10종 파라메트릭 환경(기관실·숲·설산·선박·수족관·관제실·마을/상점·교량/고속도로/선로·작업실/대장간·사막/무한계단) + 10종 팔레트(`BIOME_PALETTES`)
     - **탈것·동물·기상·이상현상**: `sets/vehicles.js`(트럭·버스·카누/페리 부력·드론), `sets/creatures.js`(4족 보행 개/염소/소·파동형 뱀/머리카락/촉수·조류), `sets/weather.js`(눈보라·불/재·수중 기포·우주/일출), `sets/anomalies.js`(광학 공백·부유·그림자 신장·신호 글리치·생체발광)
   - **주인공 캐릭터는 선택 사항**: 모든 영상이나 모든 챕터에 주인공을 억지로 넣지 않는다. 대본 성격에 따라 **인물 없는 공간·사물·CCTV/관찰자 시점·1인칭 POV·군중/NPC 중심 연출**을 자유롭게 선택한다.
   - **좌→우 느린 일직선 패닝·걷는 중 줌 팝·걷다 멈추기 반복 금지**. 반드시 `film.js`의 `shots: [...]` 멀티 샷 디렉터로 챕터당 4~6개 샷(`hold` 정지 와이드, `pan`/`vertical` 카메라 이동, `pov` 1인칭 탐색, 필요 시에만 `follow` 1회 연속 보행·줌 `1.0` 고정, `horror` 클로즈업)을 조합한다. 같은 구간에 `follow`를 연속 2개로 쪼개지 말고 1개의 연속 샷으로 합치며, 같은 구도에서 클로즈업(`zoom: 1.5~2.0`)으로 넘어갈 때는 `film.js`가 ~2.8초 부드럽게 줌인한다.
   - **편별 고유 색감·구도·이상현상 필수 (1편 괴물·구도 복붙 금지)**: 대본마다 `sets/biomes.js`와 `sets/anomalies.js`로 고유한 색감·배경·이상현상을 조합한다. **대본에 그림자 괴물이 없는데 `drawShadowStalker`/`drawWatcherEyes`를 기계적으로 재활용하지 않는다.**
   - 4-plane 패럴랙스(`bg2` 원경 → `bg1` 중경 → `surface` 메인 → `fore` 성긴 전경 프레이밍). 개구리·마스코트·번쩍이는 점프 스케어 금지.

**Pixelcore API 주의사항 (다른 AI가 같은 에러를 겪지 않도록 필독):**
- `addLight({ kind: 'spot', angle, edge })`의 `angle`·`edge`는 **라디안이 아니라 도(degrees)** 단위다(예: `angle: 28, edge: 12`).
- `shapeCircle`은 없다 → `shapeEllipse` 사용.
- `envOverrides.air`는 `'rain' | 'mist'`만 허용(`'fog'` 금지). `formRound`는 `of: 'cylinder'` 사용(`'cylinderY'` 금지).
- `patternOf('boards', { along })`의 축은 **`'u'`(가로) / `'v'`(세로)**만 허용(`'h'` 금지).
- `paintCorridorBackdrop(bg1, stack, seed)`는 **인자 3개**(`bg2` 넘기지 말 것).
- `layerStack({ near: 1 })`의 전경 레이어 이름은 `L.fore` (`L.fg` 아님).
- `env.bloom` 세기는 `intensity` (`strength` 아님). `env.vignette` 없음.
- `paintSurface`의 `occ`는 5번째 옵션이 아니라 `material` 객체 안에 넣는다.
- `bakeOcclusion` 옵션은 `{ reach, contact, crevice }`.
- `PixelBuf.line(x0, y0, x1, y1, color, width)` (인자 순서 주의: `r.batch.line`과 반대).
- `createBody({ built: onTwo() })` 걷기 모션은 **`res.set('walk', stride)`**로 반드시 두 번째 인자를 넘겨야 하며(`pose.phase` 금지), `stride`는 시간이 아닌 **실제 이동 거리 기준**(`stridePx ≈ size * 0.93`, 62px 기준 58px당 1사이클: `(((dist % 58) + 58) % 58) / 58`)으로 맞춰 발이 헛구르거나 미끄러지지 않게 한다.

---

## 5단계. 시각 검수 (컨택트 시트 1장)

모든 챕터를 1장의 4×2 컨택트 시트로 뽑아 눈으로 확인한다(토큰 절약 + 전 챕터 조명·구도·배치 일괄 검증):
```bash
node tools/check/contact_sheet.mjs videos/<slug> --out /tmp/<slug>_qa.jpg --frames 8 --allow-software
```
(로컬 GPU PC에서는 `--allow-software` 생략 가능, 실시간 확인은 `.\render_win.ps1 <slug> -Preview`.)

---

## 6단계. 자동 렌더·Drive 업로드 트리거 (YouTube 업로드는 별도)

1. 모든 검증(`used_check.py`, `script_check.py`, `soundscape.py`, `contact_sheet.mjs`)을 통과하면 `mystery/render/.render`에 슬러그 한 줄을 적는다:
   ```text
   # One slug per line to trigger Windows GPU Self-Hosted Runner render -> Google Drive.
   <slug>
   ```
2. `main` 브랜치에 커밋·푸시한다.
3. GitHub Actions [`mystery-render-win.yml`](../../.github/workflows/mystery-render-win.yml)이 자동 실행되어:
   - Windows GPU Runner가 `1080p 24fps BT.709` MP4 + SRT + 납품 폴더를 생성하고,
   - `secrets.RCLONE_CONF`로 Google Drive(`Video & Thumbnail/Miya's Exit Interview/NN_<slug>/`)에 자동 업로드한다.
   - **기본값은 Drive 저장까지이며 YouTube 업로드는 하지 않는다.** (YouTube 업로드는 사용자가 나중에 일괄 지시할 때 `mystery/render/.upload`로 진행.)
4. 완료 확인 후 `mystery/render/.render`의 슬러그 줄을 지워 커밋한다.

---

## 부록: Windows PC Self-Hosted Runner 최초 1회 등록 방법

관리자 권한 PowerShell에서 딱 1번만 실행하면 이후 영구적으로 자동 대기·실행된다:
```powershell
git clone https://github.com/gequra-ship-it/Youtube-script-Daily.git
cd Youtube-script-Daily\mystery
.\setup_runner_win.ps1 -Token <GitHub_Runner_Token> -AsService
```
(`Token` 발급: GitHub 레포 → **Settings → Actions → Runners → New self-hosted runner → Windows**.)
