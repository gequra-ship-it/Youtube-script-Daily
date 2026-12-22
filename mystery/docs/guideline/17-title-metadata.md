## 17. 제목 · 설명 · 타임라인 · 출처 · 해시태그

> 최종 수정: 2026-12-22

### 17-2. 파일 형식 (고정, `deliver/<slug>_metadata.txt`, 모두 영어)
```
=== TITLE ===
<제목 한 줄>

=== DESCRIPTION ===
<1~2문장, 약 260자 이하>

TIMELINE
[[CHAPTERS]]

SOURCES
- <17-4 문구>

#MiyasExitInterview #SCP #<해시태그> #<해시태그>
```
- `[[CHAPTERS]]`는 렌더할 때 실제 시각과 장 제목으로 채워진다.

### 17-3. 항목별 규칙
| 항목 | 규칙 |
|---|---|
| 제목 | 역설·위험·구체적 장면 중 하나. 앞 3~4단어에 검색어. 약 50자(최대 60자), Title Case. 이모지·전부 대문자·대본에 없는 내용 금지. 채널의 다른 제목과 겹치지 않게 |
| 설명 | 화자의 말투로 1~2문장. 결말을 밝히지 않는다. `<` `>` 금지 |
| 타임라인 | 7개 안팎, 첫 시각 00:00 |
| 해시태그 | 4~5개, 첫째는 `#MiyasExitInterview` |

- 제목 검사(참고용): `python3 tools/writing/title_lint.py --title "..."`.

### 17-4. 창작·저작권 표기 (모든 영상)
```
- This is a work of fiction based on the SCP Foundation (https://scp-wiki.wikidot.com/), licensed CC BY-SA 3.0 (https://creativecommons.org/licenses/by-sa/3.0/). Unofficial; not affiliated with the SCP wiki.
- This video's script is released under CC BY-SA 3.0. Narration is synthetic (AI voice).
```
- 소재가 된 SCP 문서가 있으면 첫 줄 다음에 넣는다: `Inspired by "<문서: 제목>" by <작가> (<URL>), CC BY-SA 3.0. Changes: new characters, setting and wording.` 작가는 문서의 라이선스 칸이나 위키의 Attribution Metadata에서 확인한다. 대본 4부에도 같은 줄을 둔다.
- 위키 그림, SCP 로고, SCP-173의 옛 사진·모습은 쓰지 않는다. 그림은 모두 직접 그린다.
- 근거: https://scp-wiki.wikidot.com/licensing-guide (법률 자문 아님).

---

### 개정 이력
- 2026-12-22 (miya): 소재 문서와 작가 표기를 모든 해당 영상에 넣는다.
- 2026-12-22: 신설. 파일 형식을 Miya's Note와 같게.
