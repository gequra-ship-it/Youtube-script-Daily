## 15. 렌더

> 최종 수정: 2026-12-22

### 15-1. 서버 렌더 (기본)
1. `videos/<slug>/`에 `video.json`(`dest`, `bgm`), `shots.json`, `art/`, `deliver/`를 갖춘다.
2. `render/.chunked`에 `<slug> 14` 한 줄을 넣고 푸시한다.
3. `mystery-render.yml`: `used_check` → 음성 → 14구간 병렬 → 합치기·길이 확인 → Drive → YouTube 비공개 예약(22장).
4. 끝나면 그 줄을 지운다. 로그에 나온 장 시각을 `deliver/`의 메타데이터에 적어 둔다.

- `<slug> 0`은 렌더 없이 `deliver/`만 올린다(썸네일·메타데이터 교체).
- 1080p 24fps H.264, AAC 160k.

### 15-2. 이 환경에서 렌더 (서버가 막힐 때)
```
python3 tools/build/render.py videos/<slug> x.mp4 --models <kokoro 폴더> --voice v.npz --voice-only
python3 tools/build/render.py videos/<slug> p00.mp4 --voice v.npz --part 0 240      # 240초씩 반복
python3 tools/build/render.py videos/<slug> full.mp4 --voice v.npz --bgm <이름> --join p*.mp4
```
4코어 실측: 음성 약 25분, 영상 240초당 약 5분.

### 15-3. 렌더 뒤 확인
영상과 소리 길이가 같은지, 구간 경계와 장면마다 한 장씩 그림·자막이 내레이션과 맞는지 본다. 보지 못한 것은 못 봤다고 쓴다.

---

### 15-4. 아웃트로(20초)와 종료 화면
- 합칠 때 `brand/outro/outro.mp4`가 모든 영상 끝에 자동으로 붙는다. 말은 없고 배경음만 이어진다. 다시 만들 때는 `tools/build/outro.py`.
- 화면의 빈 칸이 YouTube 종료 화면 자리다: 왼쪽 틀 = 동영상(시청자 맞춤 또는 최근 업로드), 오른쪽 틀 = 재생목록, 가운데 원 = 구독.
- 길이·코덱은 렌더 설정과 같아야 한다(그래야 다시 인코딩하지 않고 붙는다).

---

### 개정 이력
- 2026-12-22 (miya): 아웃트로와 워터마크 추가.
- 2026-12-22: 신설.
