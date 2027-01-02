## 18. 구글 드라이브

> 최종 수정: 2027-01-02. 도구: `tools/build/drive.py`.

- 완성본이 있는 곳: `Video & Thumbnail/Miya's Exit Interview/NN_<slug>/`. NN은 `scripts/cast.json`의 `order`와 같게 한다. 경로는 `video.json`의 `dest`에 있다.
- 파일 넷: mp4, srt, 썸네일, 메타데이터. 대본은 올리지 않는다.
- `render_win.ps1 -Upload`와 렌더 대기열이 `drive.py`를 부른다: 시작 전에 드라이브가 답하는지 보고(`ready`), 올린 뒤 파일을 하나씩 비교하고(`push`), 같을 때만 D드라이브의 캐시와 영상을 지운다. 이미 올린 편인지는 `state`, 다시 가져오기는 `pull`.
- 시험은 드라이브 대신 폴더로: `.\render_win.ps1 <slug> -Upload -To D:\시험폴더`.
