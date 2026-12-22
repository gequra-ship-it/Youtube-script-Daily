## 18. 저장 위치 (Google Drive)

> 최종 수정: 2026-12-22

- `Video & Thumbnail/Miya's Exit Interview/NN_<slug>/`. NN은 두 자리 순서(01부터). 정하기 전에 이미 있는 번호를 확인한다.
- 경로는 `videos/<slug>/video.json`의 `dest`에 적는다(`Miya's Exit Interview/NN_<slug>`).

| 파일 | |
|---|---|
| `<slug>.mp4`, `<slug>.srt` | 영상, 자막 |
| `<slug>_thumbnail.png` | 썸네일 1장 |
| `<slug>_metadata.txt` | 제목·설명·타임라인·출처·해시태그 |

- 모두 Actions(`tools/build/to_drive.sh`)가 올리고 같은 이름은 덮어쓴다. Drive 커넥터로 올리면 같은 이름이 둘 생길 수 있어 쓰지 않는다.
- 대본 파일은 올리지 않는다.

---

### 개정 이력
- 2026-12-22 (miya): 신설.
