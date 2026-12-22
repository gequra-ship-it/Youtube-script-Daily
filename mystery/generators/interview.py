#!/usr/bin/env python3
"""Script generator for Miya's Exit Interview (separate from Miya's Note; imports nothing from it).
env: GEMINI_API_KEY (required), GEMINI_MODEL, SEED (optional topic memo from miya),
REFS (optional YouTube links, separated by spaces; empty = pick one from the reference channel,
needs YOUTUBE_API_KEY). Used videos are listed in scripts/used_refs.txt.
"""
import json
import os
import re
import sys
import time
from datetime import datetime, timedelta, timezone

import reference

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "scripts")
MODEL = os.environ.get("GEMINI_MODEL") or "gemini-4-hydrogen"
TARGET, MIN_WORDS, MAX_WORDS = 7200, 6800, 7900
CHAPTERS = 7

VOICE = """You write for the YouTube channel "Miya's Exit Interview": a fictional former researcher who slipped out of the SCP Foundation tells what happened inside.
Rules:
- English only. First person, calm, confessional, spoken aloud for late-night listening. Short and medium sentences.
- An ORIGINAL story set in the SCP universe. Do not retell or quote any existing wiki article, and do not use an existing SCP number for your anomaly.
- The narrator is a man (the video is read by a male voice).
- No real private persons, no claim that this is true, no graphic gore, no jump-scare writing, no subscribe or like requests, no greetings like "welcome back".
- Never name or imitate another channel.
- Any real-world fact mentioned must be true and common knowledge; otherwise leave it out.
- Narration text only: no headings, stage directions, sound cues, markdown or bracketed notes. Separate paragraphs with a blank line."""


HOOK = """Retention rules (the episode runs over 40 minutes, so these outrank the reference's own order):
1. The first two sentences state something that overturns what the listener would assume and what it cost the narrator. No scenery, weather or job history first.
2. Within the first 300 words a concrete event happens, with a visible consequence, and the listener gets one real answer.
3. By then one central question is open. It is answered only in the last chapter.
4. Background about the narrator or the site comes in pieces of at most 3 sentences, inside scenes.
5. Every chapter adds a new fact or event that changes what the listener believed, and ends quietly on something still unexplained.
6. A major reversal lands in the middle chapter.
7. No more than 4 sentences of pure description in a row."""


def ask(client, prompt, as_json=False):
    cfg = {"response_mime_type": "application/json"} if as_json else None
    for wait in (30, 60, 120, 240, None):
        try:
            text = client.models.generate_content(model=MODEL, contents=prompt, config=cfg).text
            if not text:
                raise RuntimeError("empty response")
            return json.loads(text) if as_json else text.strip()
        except Exception as e:  # 429/503 and bad JSON are retried
            if wait is None:
                raise
            print(f"retry in {wait}s: {type(e).__name__}", file=sys.stderr)
            time.sleep(wait)


def words(t):
    return len(t.split())


def clean(t):
    t = re.sub(r"^\s*(#+.*|\*\*.*\*\*|\[.*\]|\(.*\))\s*$", "", t, flags=re.M)
    return re.sub(r"\n{3,}", "\n\n", t.replace("*", "")).strip()


def build(client, seed, history, notes=""):
    plan = ask(client, f"""{VOICE}

{HOOK}

Reference notes (borrow the theme and the shape of the reveals only; invent new setting, characters, events and wording): {notes or '(none)'}

Plan one new {TARGET}-word episode. Already used (do not repeat premise or anomaly): {history[-60:]}
Topic memo from the producer (inspiration only, may be empty): {seed or '(none)'}
Return JSON: {{"title": "under 70 characters, no episode number", "summary": "2 sentences for the video description, no spoilers",
"anomaly": "what it is and its fixed rules", "narrator_arc": "...", "chapters": [{{"name": "short chapter title", "beats": "what happens, 4-6 sentences"}}]}}
Exactly {CHAPTERS} chapters: chapter 1 opens cold on a concrete incident, the last one closes slowly and quietly.""", as_json=True)
    parts, per = [], TARGET // CHAPTERS
    for i, ch in enumerate(plan["chapters"], 1):
        tail = "\n\n".join(parts[-1].split("\n\n")[-3:]) if parts else "(start of episode)"
        prompt = f"""{VOICE}

{HOOK}

Story bible (keep every rule consistent): {json.dumps(plan, ensure_ascii=False)}
Previous narration ends with:
{tail}

Write chapter {i} of {len(plan['chapters'])} only: "{ch['name']}". {ch['beats']}
Length: about {per} words. Continue directly, do not recap."""
        text = clean(ask(client, prompt))
        if words(text) < per * 0.8:
            longer = clean(ask(client, prompt + f"\nThe last draft was only {words(text)} words. Write at least {per} words with more concrete scene detail.\nDraft:\n{text}"))
            text = max(text, longer, key=words)
        if i == 1:  # second look at the part that decides whether anyone stays
            edited = clean(ask(client, f"""{VOICE}

{HOOK}

Edit this opening chapter so that rules 1 to 4 hold. Keep the story, the voice and about {words(text)} words. Return the whole chapter.

{text}"""))
            if words(edited) >= words(text) * 0.9:
                text = edited
        parts.append(text)
        print(f"chapter {i}: {words(text)} words", file=sys.stderr)
    return plan, parts


def korean_summary(client, md):
    """For miya to read; the script itself stays English. A failure keeps the script without it."""
    try:
        return ask(client, f"""아래 영어 대본을 번역하지 말고 한국어 요약만 써. 대본에 없는 내용은 더하지 마. 인사말 없이 아래 양식만 출력해.
■ 영상 제목: <영어 제목> (<한국어 번역>)
■ 한 줄 요약: <한 문장>
■ 도입 2분: <청자를 붙잡는 내용 2~3줄>
■ 전체 흐름 (장별 1~2줄):
■ 반전과 결말:

{md}""")
    except Exception as e:
        print(f"::warning::Korean summary failed: {type(e).__name__}")
        return ""


def korean_name(summary):
    m = re.search(r"영상 제목:.*\((.*[가-힣].*)\)", summary)
    return re.sub(r'[\\/:*?"<>|]+', " ", m.group(1)).strip()[:60] if m else ""


def render_md(plan, parts):
    total = sum(map(words, parts))
    body = "\n\n".join(f"## {c['name']}\n\n{t}" for c, t in zip(plan["chapters"], parts))
    credit = ("This is a work of fiction based on the SCP Foundation (https://scp-wiki.wikidot.com/), "
              "licensed CC BY-SA 3.0 (https://creativecommons.org/licenses/by-sa/3.0/). Unofficial; not affiliated with the SCP wiki.\n"
              "This video's script is released under CC BY-SA 3.0. Narration is synthetic (AI voice).")
    return f"# {plan['title']}\n\n<!-- words: {total} -->\n\n<!-- description\n{plan['summary']}\n\n{credit}\n-->\n\n{body}\n", total


def main():
    from google import genai
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        sys.exit("GEMINI_API_KEY is not set")
    os.makedirs(OUT, exist_ok=True)
    hist_path = os.path.join(OUT, "history.txt")
    history = open(hist_path, encoding="utf-8").read().splitlines() if os.path.exists(hist_path) else []
    client = genai.Client(api_key=key)
    used_path = os.path.join(OUT, "used_refs.txt")
    used = open(used_path, encoding="utf-8").read().split() if os.path.exists(used_path) else []
    refs = os.environ.get("REFS", "").split() or [reference.pick(set(used))]
    notes = reference.notes(client, ask, refs)
    plan, parts = build(client, os.environ.get("SEED", "").strip(), history, notes)
    md, total = render_md(plan, parts)
    slug = re.sub(r"[^a-z0-9]+", "-", plan["title"].lower()).strip("-")[:60] or "episode"
    date = datetime.now(timezone(timedelta(hours=9))).strftime("%Y-%m-%d")
    summary = korean_summary(client, md)
    if summary:  # inside a comment, so tools/render.py never reads it aloud
        head, rest = md.split("\n", 1)
        md = f"{head}\n\n<!-- 한국어 요약 (참고 영상: {' '.join(refs)})\n{summary.replace('-->', '->')}\n-->\n{rest}"
    path = os.path.join(OUT, f"{date}_{korean_name(summary) or slug}.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(md)
    with open(hist_path, "a", encoding="utf-8") as f:
        f.write(f"{plan['title']} :: {plan['anomaly'][:160]}".replace("\n", " ") + "\n")
    with open(used_path, "a", encoding="utf-8") as f:
        f.writelines(reference.video_id(u) + "\n" for u in refs)
    print(path)
    if not MIN_WORDS <= total <= MAX_WORDS:
        print(f"::warning::script is {total} words, expected {MIN_WORDS}-{MAX_WORDS}")


if __name__ == "__main__":
    main()
