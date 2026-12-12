"""원본 영상에서 '소재 노트'(주제·사실·이야기 흐름)만 뽑고, 사실을 따로 확인하는 공용 모듈.

2026-12-12 (miya 요청): 원본 자막을 그대로 대본 작가에게 넘기지 않는다.
1) 원본(업로더 자막 → 자동 생성 자막 → 영상 자체) → 소재 노트: 주제, 사실, 이야기 흐름(훅, 반전 위치, 전개)만 한국어 메모로
2) 소재 노트의 사실 → 구글 검색으로 따로 확인 + 확인된 사실 몇 개 추가
3) 작가는 원본 문장을 보지 않고 소재 노트와 확인 결과만으로 문장·예시·마무리를 새로 쓴다
원본을 못 구하면(자막 차단 + 영상 분석 실패) 예전처럼 제목만으로 쓴다(source_material의 mode = "title").
"""
import multiprocessing
import os
import re
import sys
import time

from google import genai
from google.genai import types

MODEL = "gemini-4-hydrogen"
# 가격(유료 등급, 1M 토큰당, 2026-12-12 Google AI Studio 가격표): 입력 $1.50, 출력(생각 토큰 포함) $7.50
PRICE_IN, PRICE_OUT = 1.50, 7.50
CAPTION_LANGS = ["ko", "en", "ja"]
VIDEO_FPS = 0.2  # 영상 분석은 말소리가 핵심이라 화면은 5초에 1장만 본다(토큰 절약)

USAGE = {"calls": 0, "prompt": 0, "output": 0}

MODE_LABEL = {
    "captions": "업로더 자막",
    "auto": "유튜브 자동 생성 자막",
    "video": "Gemini 영상 직접 분석",
    "title": "제목만",
}


def log(msg):
    print(msg, flush=True)


# ---------------------------------------------------------------- Gemini 호출

def fetch_gemini_response(api_key, prompt, return_dict, config=None, model=MODEL):
    """별도 프로세스에서 돈다. prompt는 문자열 또는 types.Content."""
    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(model=model, contents=prompt, config=config)
        return_dict['status'] = 'SUCCESS'
        return_dict['text'] = response.text
        um = getattr(response, "usage_metadata", None)
        if um:
            return_dict['prompt_tokens'] = (um.prompt_token_count or 0) + (um.tool_use_prompt_token_count or 0)
            return_dict['output_tokens'] = (um.candidates_token_count or 0) + (um.thoughts_token_count or 0)
    except Exception as e:
        return_dict['status'] = 'ERROR'
        return_dict['text'] = str(e)


def add_usage(return_dict):
    """부모 프로세스에서 호출 1회의 토큰 수를 누적한다."""
    pi, po = int(return_dict.get('prompt_tokens') or 0), int(return_dict.get('output_tokens') or 0)
    USAGE["calls"] += 1
    USAGE["prompt"] += pi
    USAGE["output"] += po
    log(f"   (토큰: 입력 {pi:,} / 출력 {po:,}, 약 ${pi / 1e6 * PRICE_IN + po / 1e6 * PRICE_OUT:.3f})")


def usage_report():
    cost = USAGE["prompt"] / 1e6 * PRICE_IN + USAGE["output"] / 1e6 * PRICE_OUT
    return (f"💰 제미나이 사용량: 호출 {USAGE['calls']}회, 입력 {USAGE['prompt']:,} 토큰, "
            f"출력 {USAGE['output']:,} 토큰 → 추정 약 ${cost:.3f} (가격표 기준, 실제 청구는 AI 스튜디오에서 확인)")


def is_quota_error(text):
    t = (text or "").lower()
    return "429" in t or "quota" in t or "resource_exhausted" in t


def call_gemini(api_key, prompt, config=None, timeout=300, tries=2, label=""):
    """한 번 호출(실패 시 tries번까지). 성공하면 텍스트, 아니면 None."""
    for attempt in range(tries):
        with multiprocessing.Manager() as manager:
            rd = manager.dict()
            p = multiprocessing.Process(target=fetch_gemini_response, args=(api_key, prompt, rd, config))
            p.start()
            p.join(timeout)
            if p.is_alive():
                p.terminate()
                p.join(5)
                if p.is_alive():
                    p.kill()
                    p.join(5)
                log(f"❌ {label} 무응답 {timeout}초 (시도 {attempt+1}/{tries})")
            else:
                text = rd.get('text') or ''
                if rd.get('status') == 'SUCCESS' and text.strip():
                    add_usage(rd)
                    return text
                if is_quota_error(text):
                    log(f"🚨 {label}: 제미나이 한도/크레딧 오류. 더 시도하지 않습니다. ({text[:200]})")
                    return None
                log(f"❌ {label} 에러 (시도 {attempt+1}/{tries}): {text[:300]}")
        if attempt < tries - 1:
            time.sleep(20)
    return None


# ---------------------------------------------------------------- 자막

def fetch_caption_segments(video_id):
    """업로더 자막 → 자동 생성 자막 순으로 찾는다. (segments, source) 또는 (None, None).
    segments는 {'text', 'start', 'duration'} dict 리스트."""
    try:
        from youtube_transcript_api import YouTubeTranscriptApi
    except ImportError:
        log("⚠️ youtube-transcript-api가 없어 자막을 건너뜁니다.")
        return None, None
    try:
        tl = YouTubeTranscriptApi().list(video_id)
    except AttributeError:
        try:
            return YouTubeTranscriptApi.get_transcript(video_id, languages=CAPTION_LANGS), "captions"
        except Exception as e:
            log(f"⚠️ 자막 목록 조회 실패 ({type(e).__name__}).")
            return None, None
    except Exception as e:
        log(f"⚠️ 자막 목록 조회 실패 ({type(e).__name__}: {(str(e).strip().splitlines() or [''])[0][:150]}).")
        return None, None

    transcripts = list(tl)
    steps = [
        ("captions", "업로더 자막", lambda: tl.find_manually_created_transcript(CAPTION_LANGS),
         [t for t in transcripts if not t.is_generated]),
        ("auto", "유튜브 자동 생성 자막", lambda: tl.find_generated_transcript(CAPTION_LANGS),
         [t for t in transcripts if t.is_generated]),
    ]
    for source, label, find_preferred, others in steps:
        candidates = []
        try:
            candidates.append(find_preferred())
        except Exception:
            pass
        candidates += [t for t in others if t not in candidates]
        for t in candidates:
            try:
                segments = t.fetch().to_raw_data()
            except Exception as e:
                log(f"⚠️ {label}({t.language_code}) 내려받기 실패 ({type(e).__name__}).")
                continue
            if segments:
                log(f"✅ {label} 사용 (언어: {t.language_code}, {len(segments)}줄)")
                return segments, source
        log(f"ℹ️ {label} 없음.")
    return None, None


def segments_text(segments, start=None, end=None):
    return " ".join(s['text'] for s in segments
                    if (start is None or s['start'] >= start) and (end is None or s['start'] < end))


# ---------------------------------------------------------------- 소재 노트

NOTES_RULES = """
너는 유튜브 영상의 '소재 노트'를 만드는 조사원이야. 다른 작가가 원본을 전혀 보지 않고 자기 채널 규칙대로 **완전히 새로운 대본**을 쓸 수 있도록, 원본에서 **주제와 사실**을 뽑고 원본 구성은 참고용으로만 짧게 적어 줘.

[규칙 - 저작권 때문에 꼭 지켜]
- 원본 문장을 옮기거나 비슷하게 바꿔 쓰지 마. 모든 항목은 짧은 한국어 개조식 메모(한 줄 40자 안팎)로만 써.
- 원본의 비유, 농담, 예시 이야기, 가상 인물, 말버릇, 인사, 마무리 멘트는 가져오지 마. 구성에 필요하면 '여기서 일상 비유로 설명함'처럼 역할만 적어.
- 원본 채널 이름, 진행자 이름, 구독·광고 언급은 쓰지 마.
- 숫자·연도·인명·지명·연구 이름은 원본 그대로 적어. 원본이 단정한 것과 가설·추정으로 말한 것을 구분해.
- 자동 자막이나 음성 인식 때문에 틀렸을 수 있는 고유명사·숫자에는 '(?)'를 붙여.
- 영화·드라마·게임 내용은 사실 목록에 넣지 마(구성에서 '영화 장면을 예로 듦'처럼 역할만).

[출력 양식 - 이 제목들만, 설명이나 인사 없이]
■ 주제: <한 줄>
■ 핵심 질문: <시청자가 끝까지 보게 만드는 질문 한 줄>
■ 이야기 흐름 (참고용, 원본 순서, 6~12단계):
1. [역할: 훅/배경/전개/반전/절정/정리 중] <다루는 내용 한 줄> (사실: F번호들, 위치: 대략 몇 %)
■ 원본에서 가장 놀라웠던 사실 (참고용):
- <사실 번호와 한 줄, 1~3개>
■ 사실 목록:
F1. <사실 한 줄> [원본 단정 | 원본 가설]
■ 원본에 없지만 주제에 필요한 확인 거리 (0~3개):
- <한 줄>
"""


def notes_from_text(api_key, title, text, auto=False, part_hint=""):
    note = ("\n(아래는 유튜브 자동 생성 자막이라 오인식·문장부호 누락이 있을 수 있음.)" if auto else "")
    prompt = (NOTES_RULES + f"\n[원본 영상 제목]: \"{title}\"{part_hint}{note}\n[원본 자막 (참고 자료, 문장을 옮기지 말 것)]:\n{text}\n")
    return call_gemini(api_key, prompt, timeout=240, label="소재 노트(자막)")


def notes_from_video(api_key, title, video_id, start=None, end=None, part_hint=""):
    """자막을 못 받을 때: 유튜브 URL을 Gemini에 넘겨 구글 쪽에서 영상을 보게 한다(공개 영상만)."""
    vm = {"fps": VIDEO_FPS}
    if start is not None:
        vm["start_offset"] = f"{int(start)}s"
    if end is not None:
        vm["end_offset"] = f"{int(end)}s"
    contents = types.Content(parts=[
        types.Part(file_data=types.FileData(file_uri=f"https://www.youtube.com/watch?v={video_id}"),
                   video_metadata=types.VideoMetadata(**vm)),
        types.Part(text=NOTES_RULES + f"\n[원본 영상 제목]: \"{title}\"{part_hint}\n원본은 위 영상이야. 내레이션(말소리)과 화면 글자를 근거로 소재 노트를 써.\n"),
    ])
    config = types.GenerateContentConfig(media_resolution=types.MediaResolution.MEDIA_RESOLUTION_LOW)
    return call_gemini(api_key, contents, config=config, timeout=420, label="소재 노트(영상)")


VERIFY_PROMPT = """
아래는 유튜브 영상에서 뽑은 '소재 노트'야. 구글 검색으로 '사실 목록'의 각 항목을 확인해 줘. 검색으로 뒷받침되는 것만 확인됨으로 표시하고, 확신이 없으면 미확인으로 둬.
그리고 이 주제를 더 풍부하게 해 줄 **검색으로 확인한** 사실을 2~4개 더 찾아 줘(원본에 없는 것, 구체적 숫자·연도·연구 이름 포함 가능).

[출력 양식 - 이 제목들만, 설명이나 인사 없이, 한국어]
■ 사실 확인:
F1. 확인됨 | <근거 한 줄, 출처 기관·사이트 이름>
F2. 수정 | 바른 내용: <한 줄> | <근거, 출처 이름>
F3. 미확인 | <이유 한 줄>
■ 더할 만한 확인된 사실:
N1. <사실 한 줄> | <출처 기관·사이트 이름>

[소재 노트]
{notes}
"""


def verify_facts(api_key, notes):
    config = types.GenerateContentConfig(tools=[types.Tool(google_search=types.GoogleSearch())])
    text = call_gemini(api_key, VERIFY_PROMPT.format(notes=notes), config=config, timeout=300, label="사실 확인(구글 검색)")
    if text:
        ok = len(re.findall(r"확인됨", text))
        fix = len(re.findall(r"\|\s*수정|수정\s*\|", text))
        log(f"✅ 사실 확인 완료 (확인됨 {ok}개, 수정 {fix}개)")
    else:
        log("⚠️ 사실 확인 실패: 소재 노트의 '원본 단정' 사실만으로 씁니다.")
    return text


# ---------------------------------------------------------------- 작가에게 넘길 자료

TITLE_ONLY = """
[원본 영상 제목]: "{title}"
(원본 자막을 구할 수 없습니다. 제목의 핵심 주제를 바탕으로 쓰되, 확실히 아는 일반 지식만 사용하고 구체적인 숫자·연도·인명·연구는 지어내지 마세요. 확신이 없는 내용은 B등급(가설 표현)으로만 쓰세요.)
"""


def build_source_material(title, notes, verified):
    if not notes:
        return TITLE_ONLY.format(title=title)
    if verified:
        grades = ("- A(단정): [사실 확인 결과]에서 '확인됨'인 사실, '수정'의 바른 내용, '더할 만한 확인된 사실'.\n"
                  "- B(가설 표현만): '미확인' 사실, 소재 노트에서 '원본 가설'인 사실, 네 배경지식으로만 아는 내용.\n"
                  "- D: '수정'으로 표시된 원래 내용은 쓰지 말고 바른 내용으로 써.")
    else:
        grades = ("- A(단정): 소재 노트에서 '원본 단정'인 사실 중 '(?)'가 없는 것.\n"
                  "- B(가설 표현만): '원본 가설'이거나 '(?)'가 붙은 사실, 네 배경지식으로만 아는 내용.")
    return f"""
[원본 영상 제목(참고용)]: "{title}"
[소재 노트 - 원본에서 주제·사실·이야기 흐름만 뽑은 메모. 원본 문장이 아님]:
{notes.strip()}

[사실 확인 결과 (구글 검색)]:
{(verified or '(확인하지 못함)').strip()}

[이 자료를 쓰는 방법 - 꼭 지켜]
- 가져올 것: 주제와 사실만. 소재 노트의 '이야기 흐름'·'가장 놀라웠던 사실'은 어떤 사실이 가장 놀라운지 고르는 참고일 뿐이야.
- **구성은 우리 채널 규칙이 우선**: 첫 문장, 훅, 1차 보상 위치, 질문 수, 반전 예고, 본문, 결말은 원본 순서를 따르지 말고 아래 작성 규칙(특히 규칙 3~5)대로 새로 짜. 원본 구성이 규칙과 다르면 규칙을 따라. 가장 놀라운 확인된 사실(A등급)을 훅과 첫 2분의 1차 보상에 써.
- 새로 쓸 것: 모든 문장, 장면 묘사, 예시, 비유, 마무리. 소재 노트의 메모를 영어로 옮겨 적지 말고 네 문장으로 처음부터 써. 원본에 있었을 법한 비유·예시를 짐작해서 쓰지 말고 새로 만들어.
- [사실 등급 기준] (아래 규칙 6의 A~D는 이 기준을 따라):
{grades}
"""


def video_duration_sec(youtube, video_id):
    try:
        res = youtube.videos().list(part="contentDetails", id=video_id).execute()
        iso = res["items"][0]["contentDetails"]["duration"]
        m = re.match(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso)
        d, h, mi, s = (int(x or 0) for x in m.groups())
        return d * 86400 + h * 3600 + mi * 60 + s
    except Exception as e:
        log(f"⚠️ 영상 길이 확인 실패 ({type(e).__name__}).")
        return None


def make_source(api_key, title, video_id, segments=None, segments_source=None, start=None, end=None, part_hint=""):
    """자막(있으면) → 영상 분석 → 제목 순으로 소재 노트를 만들고 사실을 확인한다.
    segments를 넘기면 자막을 다시 받지 않는다. (source_material, mode) 반환."""
    notes, mode = None, "title"
    if segments is None and segments_source is None:
        log("📜 원본 자막 받기 시도... (순서: 업로더 자막 → 자동 생성 자막 → 영상 직접 분석 → 제목)")
        segments, segments_source = fetch_caption_segments(video_id)
    if segments:
        text = segments_text(segments, start, end)
        if text.strip():
            notes = notes_from_text(api_key, title, text, auto=(segments_source == "auto"), part_hint=part_hint)
            if notes:
                mode = segments_source
    if not notes:
        log("🎬 자막을 쓸 수 없어 Gemini에 영상을 직접 보여 줍니다.")
        notes = notes_from_video(api_key, title, video_id, start, end, part_hint)
        if notes:
            mode = "video"
    if not notes:
        log("⚠️ 자막·영상 분석 모두 실패. 예전처럼 제목만으로 대본을 창작합니다.")
        return build_source_material(title, None, None), "title"
    log(f"✅ 소재 노트 완성 (원본: {MODE_LABEL[mode]}, {len(notes)}자)")
    verified = verify_facts(api_key, notes)
    dbg = os.environ.get("DEBUG_NOTES_DIR")  # 시험용: 소재 노트와 확인 결과를 파일로 남긴다
    if dbg:
        os.makedirs(dbg, exist_ok=True)
        with open(os.path.join(dbg, f"notes_{video_id}_{start or 0}.txt"), "w", encoding="utf-8") as f:
            f.write(f"mode: {mode}\n\n{notes}\n\n=== 사실 확인 ===\n{verified or '(실패)'}\n")
    return build_source_material(title, notes, verified), mode


def source_header(mode):
    if mode == "title":
        return "원본 활용: 제목만 (자막·영상 분석 실패)\n"
    return f"원본 활용: 소재 노트 (출처: {MODE_LABEL[mode]}) + 구글 검색 사실 확인, 문장은 새로 씀\n"


def unique_path(path):
    """같은 이름 파일이 있으면 ' (2)', ' (3)'…을 붙인다(다시 쓰기에서 덮어쓰지 않게)."""
    if not os.path.exists(path):
        return path
    base, ext = os.path.splitext(path)
    n = 2
    while os.path.exists(f"{base} ({n}){ext}"):
        n += 1
    return f"{base} ({n}){ext}"


if __name__ == "__main__":
    # 시험용: python generators/source_notes.py <video_id> <제목>
    vid, ttl = sys.argv[1], " ".join(sys.argv[2:]) or "(제목 없음)"
    material, mode = make_source(os.environ.get("GEMINI_API_KEY"), ttl, vid)
    log(f"=== mode: {mode} ===\n{material}")
    log(usage_report())
