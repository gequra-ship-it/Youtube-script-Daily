# 제작 지침서: 차례와 공통 규칙

> 최종 수정: 2027-01-02. 소유자 규칙은 `CLAUDE.md`에만 있다. 영상 한 편을 만드는 순서는 `tools/briefs/episode_build.md`에만 있다.

## 문서 고치는 법
1. 본문에는 지금 유효한 규칙만 현재형으로 쓴다. 규칙이 바뀌면 그 문장을 고쳐 쓰고 옛 문장을 남기지 않는다.
2. 한 주제는 한 곳에만 쓴다. 다른 곳에서는 파일 이름만 가리킨다.
3. 도구가 검사하는 규칙은 수치를 옮겨 적지 말고 도구 이름을 적는다.
4. 장과 절 번호는 바꾸지 않는다(코드 주석이 가리킨다).
5. 큰 결정은 `guideline/00-header-decisions.md`, 구조 변경은 `repo-changes.md`에 한 줄.
6. `TO FILL(이름)`은 아직 정해지지 않은 자리다. 그 일을 맡은 사람이 채우고 표시를 지운다.

## 0. 언어
- 들리고 보이는 것은 영어만. 그림 속 글자는 서류나 표지판 같은 소품 안에서만.
- 대본 파일의 요약, 사실 확인 표, 훅 지도는 한국어다(읽어 주지 않는다).
- 채널 이름은 항상 **Miya's Exit Interview**. 참고한 채널 이름은 출력물에 쓰지 않는다.

## 12. 결과물
`<slug>.mp4`(1080p, 24fps), `<slug>.srt`, `<slug>_thumbnail.png`, `<slug>_metadata.txt`. 숏츠는 없다.

**사실 확인**: 이야기는 창작이다. 현실 세계에 대한 주장만 대본 2부 표에 적는다.

| 등급 | 뜻 | 처리 |
|---|---|---|
| A | 출처로 확인됨 | 그대로 |
| B | 가설, 추정 | 추정으로 표현 |
| C | 근거 없음 | 지운다 |
| D | 틀림 | 고친다 |

## 장

| 장 | 파일 |
|---|---|
| 0 결정 연표 | `guideline/00-header-decisions.md` |
| 9 목소리, 음악, 효과음 | `guideline/09-audio.md` |
| 10 대본 쓰기 | `guideline/10-script-voice.md` |
| 14 대본 파일 형식 | `guideline/14-script-txt.md` |
| 15 렌더, 인트로·아웃트로 자리 | `guideline/15-render.md` |
| 16 썸네일 | `guideline/16-thumbnail.md` |
| 17 제목, 설명, 출처 | `guideline/17-title-metadata.md` |
| 18 구글 드라이브 | `guideline/18-drive.md` |
| 22 유튜브 | `guideline/22-youtube-upload.md` |
| 그림 | `../tools/art_spec.md`, `RUNTIME.md`, `SCENE3D.md`, `MOTION.md` |
