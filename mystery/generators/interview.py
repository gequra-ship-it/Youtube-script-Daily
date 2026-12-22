#!/usr/bin/env python3
"""Script generator for Miya's Exit Interview (separate from Miya's Note; imports nothing from it).
env: GEMINI_API_KEY (required), GEMINI_MODEL, SEED (optional topic memo from miya)
"""
import json
import os
import re
import sys
import time
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "scripts")
MODEL = os.environ.get("GEMINI_MODEL") or "gemini-4-hydrogen"
TARGET, MIN_WORDS, MAX_WORDS = 7200, 6800, 7900
CHAPTERS = 7

VOICE = """You write for the YouTube channel "Miya's Exit Interview": a fictional former researcher who slipped out of the SCP Foundation tells what happened inside.
Rules:
- English only. First person, calm, confessional, spoken aloud for late-night listening. Short and medium sentences.
- An ORIGINAL story set in the SCP universe. Do not retell or quote any existing wiki article, and do not use an existing SCP number for your anomaly.
- No real private persons, no claim that this is true, no graphic gore, no jump-scare writing, no subscribe or like requests, no greetings like "welcome back".
- Never name or imitate another channel.
- Any real-world fact mentioned must be true and common knowledge; otherwise leave it out.
- Narration text only: no headings, stage directions, sound cues, markdown or bracketed notes. Separate paragraphs with a blank line."""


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


def build(client, seed, history):
    plan = ask(client, f"""{VOICE}

Plan one new {TARGET}-word episode. Already used (do not repeat premise or anomaly): {history[-60:]}
Topic memo from the producer (inspiration only, may be empty): {seed or '(none)'}
Return JSON: {{"title": "under 70 characters, no episode number", "summary": "2 sentences for the video description, no spoilers",
"anomaly": "what it is and its fixed rules", "narrator_arc": "...", "chapters": [{{"name": "short chapter title", "beats": "what happens, 4-6 sentences"}}]}}
Exactly {CHAPTERS} chapters: chapter 1 opens cold on a concrete incident, the last one closes slowly and quietly.""", as_json=True)
    parts, per = [], TARGET // CHAPTERS
    for i, ch in enumerate(plan["chapters"], 1):
        tail = "\n\n".join(parts[-1].split("\n\n")[-3:]) if parts else "(start of episode)"
        prompt = f"""{VOICE}

Story bible (keep every rule consistent): {json.dumps(plan, ensure_ascii=False)}
Previous narration ends with:
{tail}

Write chapter {i} of {len(plan['chapters'])} only: "{ch['name']}". {ch['beats']}
Length: about {per} words. Continue directly, do not recap."""
        text = clean(ask(client, prompt))
        if words(text) < per * 0.8:
            longer = clean(ask(client, prompt + f"\nThe last draft was only {words(text)} words. Write at least {per} words with more concrete scene detail.\nDraft:\n{text}"))
            text = max(text, longer, key=words)
        parts.append(text)
        print(f"chapter {i}: {words(text)} words", file=sys.stderr)
    return plan, parts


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
    plan, parts = build(genai.Client(api_key=key), os.environ.get("SEED", "").strip(), history)
    md, total = render_md(plan, parts)
    slug = re.sub(r"[^a-z0-9]+", "-", plan["title"].lower()).strip("-")[:60] or "episode"
    date = datetime.now(timezone(timedelta(hours=9))).strftime("%Y-%m-%d")
    path = os.path.join(OUT, f"{date}_{slug}.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(md)
    with open(hist_path, "a", encoding="utf-8") as f:
        f.write(f"{plan['title']} :: {plan['anomaly'][:160]}".replace("\n", " ") + "\n")
    print(path)
    if not MIN_WORDS <= total <= MAX_WORDS:
        print(f"::warning::script is {total} words, expected {MIN_WORDS}-{MAX_WORDS}")


if __name__ == "__main__":
    main()
