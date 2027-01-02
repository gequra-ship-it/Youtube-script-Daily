# 구조 변경 기록 (Miya's Exit Interview)

> 기록이다. 지금 구조는 `CLAUDE.md`와 `tools/README.md`.

- 2026-12-22 (miya): `mystery/` 폴더 신설. 생성기, 렌더러, 배경음, 첫 샘플.
- 2026-12-22 (miya): Miya's Note와 같은 구조로 개편.

| 예전 | 지금 |
|---|---|
| `generators/interview.py`, `reference.py` | `generators/daily.py`, `source_notes.py` |
| `scripts/*.md` | `scripts/daily/*.txt`(14장 형식), 쓴 것은 `scripts/daily/used/<slug>__*.txt` |
| `scripts/history.txt`(소재), `used_refs.txt`(영상) | `scripts/daily/premises.txt`, `history.txt` |
| `docs/guideline.md`, `design.md` | `docs/miyas-exit-interview-guideline.md` + `docs/guideline/` |
| `docs/art_spec.md`, `docs/brand.md` | `tools/art_spec.md`, `brand/README.md` |
| `tools/render.py`, `deliver.py` | `tools/build/`, 점검은 `tools/check/` |
| `render.txt` | `render/.chunked` |
| `videos/<날짜>_<이름>/` | `videos/<slug>/` |
- 2026-12-22 (miya): `brand/intro/`, `tools/build/intro.py` 신설. `render.py --join`이 첫 문단 뒤에 인트로를 넣고, `deliver.py`가 챕터 시각을 민다. `video.json`의 `replaces`로 예약된 영상을 바꾼다(22-3).
- 2026-12-27 (miya): 기존 SVG 스틸 파이프라인(`artkit/castkit/propkit/scenekit/motion`, `videos/*/art*`, `shots.json`, `mystery-render.yml`, `render/.chunked`) 제거. `pixelcore/`(엔진 + 공용 미스터리 세트 `sets/`) 및 Windows 로컬 GPU 스트리밍 렌더러(`capture_pixelcore.mjs`, `render.py`, `check_gpu.ps1`, `render_win.ps1`) 도입. `videos/knock-sample/`을 첫 Pixelcore 연속 챕터 템플릿으로 전환.
- 2026-12-28 (miya): `nano-code2video` 최적화(Raw-RGBA HTTP 스트리밍, BT.709, 4×2 `contact_sheet.mjs`) 적용. `sfx.py`/`soundscape.py` 절제 음향 + TTS 보컬 DSP(`radio`/`tape`/`intercom`/`phone`) 개편 및 9장 규칙화. 구 영상 29편 제거·대본 99편 `scripts/daily/` 복구 후 1편(`what-knocked-beneath-seventh-street`) 7챕터 재제작. Windows GPU Self-Hosted Runner 자동 파이프라인(`.github/workflows/mystery-render-win.yml`, `render/.render`, 저부하 `BelowNormal` + Drive 전용 기본값) 구축. Miya's Note와 동일한 `tools/briefs/episode_build.md` 및 루트/`mystery/` 공용 `AGENTS.md`·`CLAUDE.md` 체계로 표준화.
- 2026-12-30 (miya): CUDA 13 Kokoro TTS(`onnxruntime-gpu[cuda,cudnn]` + `_register_nvidia_dlls`), NVIDIA `h264_nvenc` 자동 감지, 숨김 사용자 세션 Runner(`fix_runner_user.ps1`), 포터블 `rclone.exe` 자동 설치 및 Drive 업로드 직후 C: 캐시 자동 정리 완료. `pixelcore/sets/horror.js`·멀티 샷 디렉터(`film.js`)·픽셀 아트 인트로/아웃트로(`pixel_intro_outro.py`) 도입 및 지면 고정 보폭(`58px/cycle`)·단일 연속 보행(`zoom 1.0` 고정)·~2.8초 부드러운 클로즈업 줌 규칙화. 구형 샘플(`videos/knock-sample/`) 및 미사용 워크플로(`.github/workflows/win-disk-cleanup.yml`) 제거.
- 2027-01-02: 도트 영상의 기초를 새로 만듦. 한 편은 `scene.js`의 자료(EPISODE)로 쓰고 `pixelcore/sets/episode.js`가 그린다. 장소 `sets/places/`, 물건 `sets/things/`, 클로즈업 `sets/closeups/`, 투시 공간 `scene3d.js`, 동작 `motion.js`, 연출 `director.js`·`staging.js`·`says.js`. 시작 도구 `tools/build/new_episode.py`, 주인공 표 `scripts/cast.json`, 준비 검사 `tools/check/episode_check.py`, 이름 목록 `tools/check/kinds.mjs`.
- 2027-01-02: `to_drive.sh` 대신 `tools/build/drive.py`, `thumb_lib.py`와 `thumb.py` 대신 `tools/thumbs/`, 저장 위치는 `tools/store.py`(D드라이브). 렌더는 구글 드라이브까지만, 유튜브는 손으로.
- 2027-01-02: 문서를 다시 씀. 소유자 규칙은 `CLAUDE.md` 한 곳, 제작 순서는 `tools/briefs/episode_build.md` 한 곳. `docs/RUNTIME.md`, `SCENE3D.md`, `MOTION.md` 추가. `docs/upgrade/`에는 처음 약속(`CONTRACT.md`)만 기록으로 남김.
