# 미스터리 픽셀 작업 인계서 (어느 모델이든 여기부터 읽고 이어서 작업)
갱신: 2027-01-02 · 작업 단계가 끝날 때마다 아래 "현재 위치"를 고친다.

## 사용자 요구 (우선순위 순)
1. 모든 이야기(이미 올린 것 포함, 총 101편)를 픽셀 영상으로 처음부터 다시 만든다. 1·2편은 재렌더, 나머지 99편은 하나씩 제작.
2. 주인공과 도트 질감은 1·2편이 기준: `qa/base_ep1.jpg`, `qa/base_ep2.jpg`. 가는 막대 인물(rig.js)은 쓰지 않는다.
3. 공간 깊이는 https://youtu.be/CQwBBPhVxgs 가 기준: `qa/DEPTH.md`, `qa/ref/`.
4. 구도, 배경, 오브젝트, 물리 고도화 후 제작을 시작한다.
5. 작업물과 부산물은 C가 아니라 `D:\Mystery-Work`에 둔다. 완성 영상, 메타데이터, 썸네일의 최종 납품 위치는 기존대로 구글 드라이브다(D의 out은 임시 보관).
6. 사전 작업이 끝나면 **영상 제작 전에** 규칙과 레포를 정리해 커밋한다.
7. 사용자에게는 짧고 간결한 한국어로 답한다.

## 위치
- 코드: `repo` (브랜치 `claude/mystery-quality-upgrade`, 일부 폴더만 받은 저장소. 없는 폴더는 `git sparse-checkout add`)
- 약속 문서: `qa/CONTRACT.md` (파일 담당, 형식, 금지 사항). 감사 결과: `qa/audit_*.md`
- 커밋된 사본: `repo/mystery/docs/upgrade/` (D드라이브 원본이 없을 때 사용)
- 담당별 진행: `qa/runtime|living|pipeline|depth|world/STATUS.md`
- 구현 지시 원문: `qa/build_wf.js` (담당별 프롬프트)

## 현재 위치 (2027-01-02, 사용량 한도로 중단)
중간 저장 커밋. **영상 제작에 쓸 수 있는 상태가 아니다.** 진행 중인 작업이나 렌더는 없다.

| 담당 | 상태 |
|---|---|
| DEPTH `sets/scene3d.js` | 코드 작성됨. 6개 장면의 깊이감이 확인됨(`qa/depth_demo.png`), 다듬기 남음 |
| RUNTIME `film.js` `director.js` `episode.js` `film_check.mjs` `foundation_lab/` | 작성됨. `episode.js`는 `objects.js`가 없어 아직 로드되지 않음 |
| LIVING `people.js` | 34역할 x 15자세, 발 미끄러짐 0px 통과 |
| LIVING `physics.js` `rig.js` `creatures.js` `vehicles.js` `weather.js` | 수정됨. 물리 수치 검사만 통과, 화면 검수 전. 완료 여부는 확인 필요 |
| LIVING `anomalies.js` `horror.js` | 시작 전 |
| WORLD `palette.js` | 일부 수정 |
| WORLD `biomes.js` `objects.js` `inserts.js` | 시작 전 (뒤의 둘은 파일 없음) |
| PIPELINE `render.py` `deliver.py` `store.*` `capture` `contact_sheet` | 다시 작성됨, 실제 실행 시험 전 |
| PIPELINE `episode_check` `new_episode.py` `yt_upload` 워크플로 썸네일 문서 | 시작 전 |

검사 결과: 바뀐 JS/Python 문법 통과. `verify_foundation`은 2건 실패(둘 다 `objects.js` 없음). `film_check`는 1·2편에서 38건, 28건 실패(옛 형식의 긴 정지 샷, 새 형식으로 옮겨야 해결). 1·2편이 쓰는 import는 모두 존재하지만 바뀐 `film.js`로 화면을 다시 확인하지는 않았다. Chrome/GPU 렌더 시험은 안 했다.

## 다음 할 일 (순서대로)
1. 이 문서, `CONTRACT.md`, `DEPTH.md`, `SCENE3D.md`, `qa/*/STATUS.md`를 읽는다. 전체 지시는 `qa/build_wf.js`에 있다.
2. DEPTH 마무리. 시험 시트 `qa/depth_demo.png`에서 보이는 결함: 병실·계단실 끝에서 벽이 끊겨 빈 면이 보임, 병실 천장이 너무 밝음, 숲 3번째 화면의 달이 조각남, 자동차 바퀴가 네모로 보임, 계단 윗부분이 떠 보임. 고친 뒤 다시 비교한다.
3. WORLD: `objects.js`, `inserts.js`, `biomes.js`를 scene3d 위에 만든다. 작은 묶음으로 나눠 묶음마다 커밋한다.
4. LIVING: 행인(crowd), 이상 현상, horror를 마무리하고 동물·탈것·날씨를 화면으로 검수한다.
5. PIPELINE: 새 render.py를 짧은 길이로 시험하고 나머지 도구를 만든다. 워크플로는 `.render` 여러 줄 대기열, 캐시·출력은 D드라이브.
6. 통합: `node tools/check/verify_foundation.mjs`(mystery 폴더에서) 전부 통과, `foundation_lab` 화면 검수.
7. 규칙·문서·레포 정리 → 커밋 → 푸시 → 초안 PR. **영상 제작 전에 반드시 끝낸다.** 지금 문서(README, CLAUDE.md, 가이드라인)는 아직 옛 내용이다.
8. 1·2편을 새 형식으로 옮겨 재렌더(구글 드라이브의 `01_`, `02_` 폴더를 덮어씀).
9. 새 편 1개를 끝까지 시험 제작한 뒤 나머지를 하나씩 만든다.

주의: 같은 파일을 여러 에이전트가 동시에 고치지 않는다. 네 작업을 한꺼번에 돌리면 한도가 빨리 소진되므로 하나씩 진행하는 편이 안전하다.

## 지킬 것
- 비밀값(RCLONE_CONF, API 키, LAB_YT_*)은 읽거나 출력하지 않는다.
- 유튜브 업로드, 기존 영상 삭제·비공개, 저장소 설정 변경은 사용자 승인 없이 하지 않는다.
- `pixelcore/engine/**`은 고치지 않는다. 이 PC가 렌더 러너이므로 GPU 작업은 한 번에 하나(`qa/gpu.lock`).
- 커밋 전 `git status`로 남이 만든 변경을 확인한다. 검사하지 않은 것은 완료로 적지 않는다.
