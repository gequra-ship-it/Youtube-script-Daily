## 15. 렌더

> 최종 수정: 2027-01-02. 이 PC의 그래픽 카드로 만든다. 50분 영상 하나에 약 30분(추정. 전체 길이로는 아직 재지 않았다).

### 15-1. PC 준비 (한 번)
1. `.\setup_win.ps1`: Python 꾸러미와 목소리 모델을 받고 Chrome의 GPU를 확인한다. 나중에 확인만 할 때는 `.\check_gpu.ps1`.
2. 음성 인식기(빠진 말을 찾는 검사, 없어도 렌더는 되지만 그 검사가 빠진다): `<models>\asr\small.en`에 https://huggingface.co/Systran/faster-whisper-small.en (MIT) 파일을, `<models>\asr\venv`에 `faster-whisper==1.2.1 nvidia-cublas-cu12 nvidia-cudnn-cu12`를 깐 Python 3.12 가상 환경을 둔다. `<models>` = `python tools/store.py models`.
3. GitHub 대기열을 쓰려면 관리자 PowerShell에서 `.\setup_runner_win.ps1 -Token <토큰>` 뒤에 `.\fix_runner_user.ps1`(로그인한 사용자로 창 없이 돈다).

### 15-2. 만들기

| 방법 | 명령 |
|---|---|
| 목소리만(정확한 시각을 얻는다) | `.\render_win.ps1 <slug> -VoiceOnly` |
| 영상과 납품 폴더 | `.\render_win.ps1 <slug>` |
| 그리고 구글 드라이브까지 | `.\render_win.ps1 <slug> -Upload` |
| 여러 편 차례로, 드라이브까지 | `render/.render`에 슬러그를 한 줄씩 적어 푸시(`main` 또는 `claude/**`). 이미 올라간 편은 건너뛰고, 실패한 편이 다음 편을 막지 않는다 |

- 먼저 `tools/check/episode_check.py`가 통과해야 시작한다. 중간에 멈추면 같은 명령을 다시 친다. 바뀐 것만 새로 만든다.
- 저장 위치는 `tools/store.py`가 정한다: `D:\Mystery-Work\cache`, `out`, `models`. 납품 폴더는 `out\<slug>\`.
- 그래픽 카드는 한 번에 한 작업이다. 렌더가 `D:\Mystery-Work\qa\gpu.lock` 폴더를 기다렸다가 쓰고 지운다. 직접 만들어 잡고 있다면 `MYSTERY_GPU_LOCK=held`를 준다. 목소리를 프로세서로 만들려면 `python tools/build/render.py videos/<slug> --voice-only --voice-on cpu`.

### 15-3. 만든 뒤
렌더가 길이, 소리와 그림의 시각, 음량, 검거나 멈춘 구간을 재고 `out\<slug>_qa.jpg`에 장면 16개를 모은다. 그 그림을 보고, 깜짝 장면 하나와 인트로 앞뒤를 직접 튼다. 보지 못한 것은 못 봤다고 쓴다.

### 15-4. 인트로와 아웃트로
- 저절로 붙는다. 인트로는 2문단 뒤(다르게 하려면 `video.json`의 `intro_after`), 아웃트로는 맨 끝. 대본에는 쓰지 않는다.
- 내용과 다시 만드는 법은 `brand/README.md`. 워터마크는 유튜브 채널 설정에 있고 영상에는 새기지 않는다.
