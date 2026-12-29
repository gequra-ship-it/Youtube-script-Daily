## 18. 저장 위치 (Google Drive)

> 최종 수정: 2026-12-28

- `Video & Thumbnail/Miya's Exit Interview/NN_<slug>/` (루트 폴더 ID: `1lBexNbmVvKNahw56d-s2rUVR5Qp76V3i`). NN은 두 자리 순서(`01`부터).
- 경로는 `videos/<slug>/video.json`의 `dest`에 적는다(`Miya's Exit Interview/NN_<slug>`).

| 파일 | 내용 |
|---|---|
| `<slug>.mp4`, `<slug>.srt` | 1080p 24fps BT.709 영상, 영어 자막 |
| `<slug>_thumbnail.png` | 썸네일 1장 |
| `<slug>_metadata.txt` | 제목·설명·타임라인·출처·해시태그 |

- **업로드 방식**: Windows PC에서 `.\render_win.ps1 <slug> -Upload`가 `rclone copy`로 `gdrive:<dest>/`에 같은 이름을 덮어쓰며 올린다(`tools/build/to_drive.sh`는 GitHub Actions의 `mystery-youtube.yml` 다운로드용으로 유지).
- 대본 파일은 올리지 않는다.

---

### 개정 이력
- 2026-12-28 (miya): Windows 로컬 GPU 렌더 직후 `render_win.ps1 -Upload`(`rclone`)로 Drive에 직접 올리는 흐름 반영. Pixelcore 리셋 후 01번부터 재시작.
- 2026-12-22 (miya): 신설.
