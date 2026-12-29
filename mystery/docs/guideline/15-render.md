## 15. 렌더

> 최종 수정: 2026-12-28 · Pixelcore 연속 픽셀 아트 + Windows 로컬 GPU 파이프라인(Plan B).

### 15-1. Windows GPU Self-Hosted Runner 자동 렌더 (기본)
1. **최초 1회 PC 등록** (`mystery/` 폴더, 관리자 PowerShell):
   ```powershell
   .\setup_runner_win.ps1 -Token <GitHub_Runner_Token> -AsService
   ```
   Python 패키지(`numpy`, `scipy`, `pillow`, `soundfile`, `kokoro-onnx==0.6.1`), Kokoro v1.0 모델(`%USERPROFILE%\tts`), `rclone`, Chrome 하드웨어 WebGL2(D3D11), GitHub Actions Windows Runner 서비스를 한 번에 설치·등록한다.
2. **영상 폴더 준비**: `videos/<slug>/`에 `video.json`(`dest`, `bgm`), `film.json`, `index.html`, `scene.js`, `sound.txt`, `thumb.py`, `deliver/`를 갖춘다.
3. **사전 검수(푸시 전 필수)**:
   - 대본·대본 보관: `python3 tools/check/used_check.py <slug>` 및 `python3 tools/check/script_check.py <파일>`
   - 소리 큐 검사: `python3 tools/soundscape.py videos/<slug>`
   - 1장 통합 컨택트 시트 검수(4×2): `node tools/check/contact_sheet.mjs videos/<slug> --out /tmp/<slug>_qa.jpg --frames 8`
4. **자동 렌더·Drive 업로드·YouTube 예약 트리거**:
   - `mystery/render/.render`에 `<slug>` 한 줄을 적고 `main`에 푸시한다(또는 Actions에서 `Mystery Render (Windows GPU Self-Hosted)` 수동 실행).
   - `.github/workflows/mystery-render-win.yml`이 Windows GPU Runner에서 `480×270` Raw RGBA HTTP 스트리밍 → **1920×1080 (정수 4배 nearest), 24fps, H.264, `yuv420p`, BT.709, AAC 160k** 렌더 → `secrets.RCLONE_CONF`로 Google Drive 자동 업로드 → Ubuntu Runner에서 `yt_upload.py`로 YouTube 비공개 예약까지 자동 실행한다.
   - `videos/<slug>/.cache/`에 `voice.npz`와 챕터별 MP4를 캐시하므로 중단 시 이어서 재개된다.
   - 완료 후 `mystery/render/.render`에서 해당 슬러그 줄을 지운다.
   - (수동 로컬 실행이 필요하면 Windows PC에서 `.\render_win.ps1 <slug> -Upload` 실행.)

### 15-2. 수동/분할 실행 (디버깅·음성만 생성)
```powershell
.\render_win.ps1 <slug> -VoiceOnly                  # 음성·자막 캐시만 먼저 생성
.\render_win.ps1 <slug> -Deliver out\<slug>_deliver # Drive 업로드 없이 로컬 납품 폴더만 생성
```

### 15-3. 렌더 뒤 확인
- `render.py`가 `ffprobe`로 영상·오디오 길이 차이(±0.5초 이내)와 BT.709 색공간을 자동 검사한다.
- `node tools/check/contact_sheet.mjs videos/<slug> --video out/<slug>.mp4`로 최종 MP4의 4×2 챕터 프레임과 A/V 상태를 확인한다. 보지 못한 것은 못 봤다고 쓴다.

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
- 2026-12-28 (miya): Windows PC 원클릭 세팅(`setup_win.ps1`)·로컬 GPU 스트리밍 렌더+자동 업로드(`render_win.ps1 -Upload`), Raw-RGBA HTTP 스트리밍·BT.709·4×2 컨택트 시트 검수 규칙 반영.
- 2026-12-27 (miya): GitHub Actions CPU 분할 렌더(`render/.chunked`) 폐지, Pixelcore 로컬 GPU 파이프라인(Plan B)으로 전환.
- 2026-12-22 (miya): 고정 인트로·10초 고정 아웃트로 신설.
