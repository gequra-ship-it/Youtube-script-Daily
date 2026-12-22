## 22. YouTube 업로드 (Drive 다음에 자동 예약)

> 최종 수정: 2026-12-22

### 22-1. 흐름
렌더가 끝나 Drive에 올라가면 `mystery-render.yml`이 이어서 `tools/publish/yt_upload.py`로 올린다. miya 확인을 기다리지 않는다. 비공개 예약이므로 공개 시각 전에 Studio에서 보고 고치거나 지울 수 있다.

### 22-2. 정해지는 값

| 항목 | 규칙 |
|---|---|
| 예약 | 미국 동부 18:00(한국 08:00, 서머타임 때 07:00), 하루 1편. 채널에 영상이 없는 가장 빠른 날. 두 시간 안쪽이면 다음 날 |
| 제목·설명 | `deliver/`의 메타데이터. 같은 제목이 채널에 있으면 올리지 않는다 |
| 설정 | 카테고리 24(엔터테인먼트), 언어 en, 아동용 아님, 라이선스 youtube |
| 태그 | `Miya's Exit Interview` + 설명의 해시태그 |
| 재생목록 | `Incident Logs`(없으면 만든다). 다른 목록으로 옮기는 것은 손으로 |
| 썸네일 | YouTube 처리가 끝난 뒤 설정 |
| 자막 파일 | 키 권한이 되면 올린다. 안 되면 건너뛴다(화면에 자막이 이미 있음) |
| 채널 확인 | `@MiyasExitInterview`가 아니면 멈춘다 |
| 워터마크 | 채널 설정에 저장되어 모든 영상에 자동으로 나온다(`brand/watermark.png`) |
| miya가 Studio에서 | 종료 화면: 첫 영상에 한 번 만들고, 다음부터는 "동영상에서 가져오기"로 그대로 쓴다(API로는 못 넣는다). 합성 콘텐츠 표시 여부 확인 |

### 22-3. 손으로 올리기·키 확인
- `render/.upload`에 `<slug>` 한 줄: Drive의 파일로 올린다(렌더는 됐는데 예약만 실패했을 때).
- `--check` 한 줄: 키와 다음 예약 자리만 확인한다.
- 끝난 줄은 지운다.

### 22-4. 비밀값
이 채널 전용은 GitHub secret `LAB_YT_REFRESH_TOKEN` 하나다(채널마다 토큰이 다르다. Note의 `YT_REFRESH_TOKEN`을 쓰면 Note에 올라간다). 앱 키 `YT_CLIENT_ID`·`YT_CLIENT_SECRET`은 Note와 같이 쓴다. 토큰 원본은 Drive `필요한거 모음/키별 보관/miyas lab/refresh_token.txt`. **읽거나 출력하지 않는다.** 등록은 miya가 한다.

- 올린 영상은 `docs/upload-log.md`에 적는다.

---

### 개정 이력
- 2026-12-22 (miya): 신설. Drive 업로드 뒤 바로 예약, 12/23부터 매일 한국 08:00.
