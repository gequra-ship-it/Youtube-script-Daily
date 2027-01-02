# 대본 한 편을 영상으로 만들기

> 최종 수정: 2027-01-02. 명령은 `mystery/`에서, PowerShell 기준. 소유자 규칙은 `CLAUDE.md`. PC 준비는 `docs/guideline/15-render.md` 15-1.
> `videos/`의 1·2편은 옛 형식이라 본보기로 쓰지 않는다. 본보기는 아래 6단계의 예와 `new_episode.py`가 만드는 초안이다.

| # | 하는 일 | 명령 | 넘어가는 조건 |
|---|---|---|---|
| 1 | 대본 고르고 검사 | `python tools/check/script_check.py --strict "scripts/daily/<파일>"` | OK |
| 2 | 영상 폴더 만들기 | `python tools/build/new_episode.py "scripts/daily/<파일>" --number <order>` | `videos/<slug>/`가 생기고 대본이 `used/`로 옮겨진다 |
| 3 | 발음 | `python tools/tts_text.py --scan "scripts/daily/used/<파일>"` | 처음 보는 이름을 `tools/say.py`에 |
| 4 | 목소리 먼저 | `.\render_win.ps1 <slug> -VoiceOnly` | 낱말마다 실제 시각이 생긴다. 이 뒤로 검사와 미리보기가 그 시각을 쓴다 |
| 5 | 처음부터 끝까지 `scene.js` | 아래 | `TODO`가 하나도 없다 |
| 6 | 컷 검사 | `node tools/check/film_check.mjs videos/<slug>` | 오류 0, 경고는 읽고 판단 |
| 7 | 그림을 눈으로 | `... film_check.mjs videos/<slug> --chapter 3 --sheet D:\Mystery-Work\out\c3.png` (GPU 없이), 마지막에 `node tools/check/contact_sheet.mjs videos/<slug> --chapter all --out D:\Mystery-Work\out\<slug>.jpg` | 아래 "볼 것"을 통과 |
| 8 | 소리 | `videos/<slug>/sound.txt`, `python tools/soundscape.py videos/<slug>` | 9장 |
| 9 | 썸네일 | `python -B tools/thumbs/make_thumb.py videos/<slug>` | 16장 |
| 10 | 제목과 설명 | `videos/<slug>/deliver/<slug>_metadata.txt` | 17장 |
| 11 | 준비됐나 | `python tools/check/episode_check.py <slug>` (`--draft`는 중간 점검) | READY |
| 12 | 만들기 | `.\render_win.ps1 <slug> -Upload` 또는 `render/.render`에 슬러그 | 구글 드라이브에 파일 넷 |
| 13 | 만든 것 확인 | `out\<slug>_qa.jpg`, 깜짝 장면 하나, 인트로 앞뒤 | 15-3. 보고는 한두 줄 |

**있는 편을 새 형식으로 다시 만들 때**: 2단계만 다르다. `python tools/build/new_episode.py "scripts/daily/used/<파일>" <slug> --remake`. 번호, 음악, 설명, 썸네일은 남고 옛 폴더는 `D:\Mystery-Work\qa\old_videos`에 복사된다. 대본을 고치면 목소리도 새로 만든다.

유튜브는 이 순서에 없다. 소유자가 말하면 22장.

## 폴더에 생기는 것

| 파일 | 내용 | 손으로 |
|---|---|---|
| `video.json` | `dest`, `bgm`, 필요하면 `intro_after`, `voice_ok` | 드물게 |
| `film.json`, `index.html` | 대본의 장과 문단 | 안 고친다 |
| `scene.js` | 그림 전체. 대본의 낱말로 짠 **초안** | 거의 다 |
| `sound.txt` | 대본에만 있는 소리 | 고른다 |
| `thumb.json` | 썸네일의 글자와 실루엣(`tools/thumbs/specs/<slug>.json`에 두어도 된다) | 쓴다 |
| `deliver/` | 메타데이터, 썸네일 | 다듬는다 |

## 5단계: `scene.js` 쓰는 법
형식은 `docs/RUNTIME.md`, 그림 규칙은 `tools/art_spec.md`. 쓸 수 있는 이름은 `node tools/check/kinds.mjs`(`--find door`).

1. **주인공**: `new_episode.py`가 `scripts/cast.json`에서 역할, 색, 손에 든 것을 가져온다. 장마다 `lead`를 정한다. 사람이 없는 장은 `lead: null`. 미야는 주인공이 아니다.
2. **색**: `mood`에 편 번호를 적으면 아홉 가지 색 분위기에서 이웃 편과 겹치지 않게 골라 준다. 한 장소에 오래 머물면 장마다 `second`, `relief`로 바꾼다.
3. **장소**: 장마다 대본이 말하는 그곳. 초안이 고른 장소는 낱말로 짐작한 것이니 확인한다. 같은 장소는 영상 전체에서 같은 모습이다.
4. **말과 그림**: 대본이 물건이나 행동을 말하면 그 순간 그림에 있어야 한다. `says`에 낱말과 누가, 무엇을, 어떤 행동(`act`)인지 적는다. `film_check.mjs`가 문단마다 물건, 동사, `says`, 컷을 나란히 보여 준다.
5. **비트**: 대본 5부의 startle과 reveal은 같은 문단의 연출 줄로 들어가야 한다(초안이 넣는다). 누구에게, 무엇이, 어떤 방식(`hit`)인지 정하고 이웃한 깜짝과 다르게 한다. 타격 소리는 그 줄의 `sound:`.
6. **이 편만의 것**: 이야기의 핵심 존재나 물건 1~3개는 `EPISODE.objects`, `EPISODE.effects`에 새로 그린다. 다른 편의 괴물을 다시 쓰지 않는다.
7. 나머지 컷은 비워 둔다. 빈 곳은 연출기가 채우되, 장마다 `cover: [...]`로 무엇을 보여도 되는지 적는다(대개 사람과 그 장의 물건 하나). 안 적으면 빈 벽과 끝난 물건이 나온다.
8. **어두운 곳**: 주인공에게 `torch: true`. 램프를 더하지 않는다. 한 방에 오래 있으면 같은 방을 다른 곳(위, 반대쪽)에서 본 장소를 하나 더 만들고, 문이 열리거나 불이 꺼지거나 누가 오게 한다.

## 7단계: 볼 것
- 소리 없이 봐도 무슨 일인지 알겠는가. 말하는 것이 보이는가.
- 가까이, 중간, 멀리가 모두 있는가. 사람이 배경에서 떨어져 보이는가.
- 같은 구도가 되풀이되지 않는가. 한 장이 한 가지 색으로 읽히는가.
- 사람의 발이 바닥에 있고 물건 속에 서 있지 않은가. 손과 도구가 맞는가.
- 깜짝 장면: 앞의 그림에 평온함과 작은 이상이 있고, 타격은 한눈에 읽히며, 뒤에 숨 돌릴 그림이 있는가(`--at 12:13.5:8`은 그 구간을 여덟 장으로).
- 도트로 보이는가. 번진 명암, 노이즈, 3D 느낌이 있으면 고친다.

## 막히면

| 말 | 뜻 |
|---|---|
| `target not seen` | 컷의 대상이 가려졌거나 화면 밖이다. 물건이나 사람을 옮기거나 다른 대상으로 |
| `these words are not in paragraph` | `says`의 낱말이 대본과 다르다. 그대로 베낀다 |
| `two rows start at the same moment` | 바로 앞의 비트가 길어서 뒤의 줄들이 한 시각으로 밀렸다. 그 문단 첫머리의 줄을 지운다 |
| 그림 만들기가 끝나지 않는다 | 새 역할이나 내 물건의 `draw` 안이 끝없이 돈다. `--at <초>`로 한 장만 그려 가며 그 장의 물건을 하나씩 뺀다 |
| `no mark` (내 장소의 `marks`) | 그 자리에 물건을 하나 두고 그 `id`를 쓴다 |
| `no lead` | 그 장의 `lead`를 적는다. 아무도 아니면 `null` |
| `the voice is not good enough` | 그 문장을 `tools/say.py`로 고치거나, 들어 보고 괜찮으면 `voice_ok` |
| 그림과 소리의 시각이 다르다고 멈춤 | 비트 줄과 연출 줄의 문단이 다르다 |

고치고 싶은 것이 공용 그림이나 도구에 있으면 고친 뒤 `node tools/check/verify_foundation.mjs`를 통과시킨다(`--only`로 부분만).
