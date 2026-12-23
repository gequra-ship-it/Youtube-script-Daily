## 15. 렌더

> 최종 수정: 2026-12-23

### 15-1. 서버 렌더 (기본)
1. `videos/<slug>/`에 `video.json`(`dest`, `bgm`), `shots.json`, `art/`, `deliver/`를 갖춘다.
2. `render/.chunked`에 `<slug> 14` 한 줄을 넣고 푸시한다.
3. `mystery-render.yml`: `used_check` → 음성 → 14구간 병렬 → 합치기·길이 확인 → Drive 업로드. YouTube 예약은 miya가 말할 때만 따로 한다(22장). 영상마다 따로 돌아 서로 기다리지 않는다.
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

### 15-4. 고정 아웃트로(10초)와 워터마크
- 합칠 때 `brand/outro/outro.{mp4,wav}`가 모든 영상 끝에 자동으로 붙는다. 다시 렌더하지 않고 이어 붙인다. 문구: "That's it for tonight. Subscribe if you want the next one. I'll be here tomorrow." 다시 만들 때는 `tools/build/outro.py`.
- 화면의 빈 칸은 YouTube 최종 화면 자리다: 왼쪽 틀 = 동영상, 오른쪽 틀 = 재생목록이나 동영상, 가운데 원 = 구독(22장).
- 최종 화면 요소는 Studio에서 넣는다: 새 영상의 최종 화면 > 동영상에서 가져오기 > 앞 영상 선택 > 저장. 시간은 끝에서부터 맞춰져 아웃트로 10초에 그대로 들어간다(2026-12-22 1~3편에서 확인).
- 본문 대본에는 구독 요청을 쓰지 않는다.
- 워터마크(`brand/watermark.png`)는 YouTube Studio 채널 설정에 저장되어 모든 영상에 자동으로 나온다. 영상에는 새기지 않는다.

### 15-5. 고정 인트로(약 38초)
- 합칠 때 `brand/intro/intro.{mp4,wav,json}`가 **첫 문단 바로 뒤**에 자동으로 들어간다. 첫 문단이 먼저 붙잡고, 인트로가 채널을 소개하고, 두 번째 문단이 이야기의 출처를 말한다. 앞뒤 1초는 어두워진다. 챕터 시각과 SRT도 함께 밀린다.
- 문구: "This is Miya's Exit Interview. I did research for the Foundation. One night I just didn't go back. Nobody gave me an exit interview. So, this is it. Some of this I saw. The rest, somebody told me, or I read it when I shouldn't have. The voice is AI. It isn't mine. They'd know mine. And it's all fiction. It's set in the world of the SCP Foundation wiki, under Creative Commons. It's on the screen. Anyway. Here's tonight's." 화면에 위키 주소와 CC BY-SA 3.0을 적는다.
- 같은 인트로를 모든 영상에 써도 되는 근거: 본문이 서로 다르면 같은 인트로·아웃트로는 괜찮다(https://support.google.com/youtube/answer/1311392). 남의 글을 읽기만 하는 영상은 수익 창출이 안 된다. 그래서 10-2D를 지킨다.
- 다시 만들 때는 `tools/build/intro.py`.

---

### 개정 이력
- 2026-12-23 (miya): 렌더 뒤 Drive에만 저장한다.
- 2026-12-22 (miya): 모든 영상에 같은 인트로를 넣는다.
- 2026-12-22 (miya): 10초 고정 아웃트로를 영상 끝에 붙인다. 워터마크는 Studio 기능으로.
- 2026-12-22: 신설.
