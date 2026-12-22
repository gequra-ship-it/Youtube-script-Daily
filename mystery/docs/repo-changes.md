# 구조 변경 기록 (Miya's Exit Interview)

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
