#!/usr/bin/env python3
"""Daily script for Miya's Exit Interview, one a day (imports nothing from Miya's Note).
reference video -> story notes -> plan -> chapters -> opening edit -> hook map and repair -> rule check -> Korean summary + fact table -> scripts/daily/<date>_<Korean title>.txt
env: GEMINI_API_KEY (required), GEMINI_MODEL, SEED (optional topic memo from miya),
REFS (optional YouTube links, separated by spaces; empty = most viewed unused video of the reference channel, needs YOUTUBE_API_KEY).
REVISE (optional path of a script file: no new story, that script is repaired to the hook rules of 10-2C).
scripts/daily/history.txt = used reference videos, premises.txt = used premises. Rules: docs/guideline/10-script-voice.md.
"""
import json
import os
import re
import sys
import time
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(ROOT, "tools"), os.path.join(ROOT, "tools", "check"), os.path.join(ROOT, "tools", "writing")]
import hook_map  # noqa: E402
import script_check  # noqa: E402
import script_txt as st  # noqa: E402
import source_notes  # noqa: E402

OUT = st.SCRIPTS
MODEL = os.environ.get("GEMINI_MODEL") or "gemini-4-hydrogen"
TARGET, CHAPTERS = 6300, 7  # about 49 minutes at 129 words a minute; 40 minutes is the floor
PRICE_IN, PRICE_OUT = 1.50, 7.50  # USD per 1M tokens (price list 2026-12-12)
USAGE = {"calls": 0, "in": 0, "out": 0}

VOICE = """You write for the YouTube channel "Miya's Exit Interview": a fictional former researcher who slipped out of the SCP Foundation tells what happened inside.
Rules:
- English only. Flat, everyday spoken English: someone who quit the Foundation, late at night, telling one other person at a kitchen table. Deadpan and tired, no performance. Sentences of 9 to 13 words on average, contractions, now and then a fragment. No stacked adjectives, no poetic description, at most one plain comparison per paragraph.
- The host heard this account from the person it happened to, or read it in a report, or heard it on a tape at the Foundation. Paragraph 2 says how in 2 to 4 sentences; the body keeps that feeling (what they told me and how they said it / what I remember of reading it), at least every 450 words, and passes parts on as reported speech. One voice reads everything: a host line names the person or the page first.
- An ORIGINAL story set in the SCP universe. Do not retell or quote any existing wiki article, and do not use an existing SCP number for your anomaly.
- Never say whether the host is a man or a woman, and give the host no name.
- No real private persons, no claim that this is true, no graphic gore, no jump-scare writing, no subscribe or like requests, no greetings like "welcome back". Never call the channel a library.
- Never name or imitate another channel.
- Any real-world fact mentioned must be true and common knowledge; otherwise leave it out.
- One paragraph is one scene or one thought, 40 to 110 words (a line of dialogue may be shorter). Start a new paragraph when the place, the time or the object in view changes: every paragraph group becomes one picture.
- Narration text only: no headings, stage directions, sound cues, markdown or bracketed notes. Separate paragraphs with a blank line."""

HOOK = """Retention rules (the episode runs over 40 minutes, so these outrank the reference's own order; the voice reads about 129 words a minute):
1. The first two sentences state something concrete that overturns what the listener would assume and what it cost the narrator. Never open with a question, scenery, weather or job history.
2. That promise is paid with a result scene, shown and not explained, within the first 260 words (2 minutes). Setup between the promise and the scene is at most 130 words in total. Show the result first, then tell how.
3. In the first 650 words (5 minutes): at most 3 questions, each answered in its own paragraph, and at least 4 concrete numbers, dates, times or events. Something new every 130 words.
4. By then one central question is open, and the narrator hints at the next reversal. The question is answered only in the last chapter.
5. Background about the narrator or the site comes in pieces of at most 3 sentences, inside scenes.
6. No more than 4 sentences of pure description in a row.
After minute 5, to the very end:
7. TURNS: an event, discovery, danger, costly choice, loss or reversal at least every 400 words (3 minutes). Mood, memories and vague hints are not turns.
8. OPEN QUESTIONS: one central question runs through the episode and is answered only in the last chapter. At least 7 smaller ones: each gets a partial or full answer within 1,300 words, and the moment one is answered another is opened. Until the last chapter at least 2 are open at any time.
9. TWO MAJOR REVERSALS overturn what the listener believed: one near the middle (45-55%), one at 72-85%.
10. Every chapter starts with something happening and ends on a new event or question, each time a different kind (an object, a sound, an order, a decision, someone missing).
11. ONE RECURRING DEVICE (a number, a sound or an object) is planted early and comes back at least 5 times; each time its meaning gets worse. It returns in the last paragraph.
12. What is lost grows and cannot be undone: a thing, then a colleague, then the site, then the world outside.
13. After a big scene, a quiet human moment of at most 150 words, with one small clue in it.
14. About every 1,300 words one short line inside a scene lets a listener who drifted off know where the narrator is and what he is trying to do. Never a recap.
15. Everything planted is paid. At most one small question stays open at the end. "I did not know then" style teasers: at most 3 in the whole episode.
16. Never two scenes in a row in the same place doing the same thing.
17. The last paragraph returns to the narrator now and leaves one quiet aftertaste. No moral, no request to the viewer."""


def ask(client, prompt, as_json=False, search=False):
    cfg = {"response_mime_type": "application/json"} if as_json else {"tools": [{"google_search": {}}]} if search else None
    for wait in (30, 60, 120, 240, None):
        try:
            res = client.models.generate_content(model=MODEL, contents=prompt, config=cfg)
            use, text = res.usage_metadata, res.text
            USAGE["calls"] += 1
            USAGE["in"] += (use.prompt_token_count or 0) + (use.tool_use_prompt_token_count or 0)
            USAGE["out"] += (use.candidates_token_count or 0) + (use.thoughts_token_count or 0)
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
Return JSON: {{"title": "about 50 characters, Title Case, no episode number, no emoji; a paradox, a danger or a concrete scene, with the words people search for among the first 3 or 4", "summary": "1-2 sentences for the video description, under 260 characters, no spoilers",
"anomaly": "what it is and its fixed rules", "narrator_arc": "...", "central_question": "...", "recurring_device": "what it is and how its meaning gets worse, step by step",
"questions": [{{"question": "...", "opened_in": 1, "partial_answers_in": [2], "answered_in": 3}}],
"chapters": [{{"name": "short chapter title", "beats": "what happens, 5-8 sentences", "turns": ["at least 3 concrete turns, in order"], "ends_on": "the event or question that closes it"}}]}}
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
        for _ in range(2 if i == 1 else 0):  # second look at the part that decides whether anyone stays
            faults = [p for p in script_check.narration_problems(text.split("\n\n")) if "words, expected" not in p]
            fix = f"The last check found: {'; '.join(faults)}." if faults else ""
            edited = clean(ask(client, f"""{VOICE}

{HOOK}

Edit this opening chapter so that rules 1 to 5 hold. {fix} Keep the story, the voice and about {words(text)} words. Return the whole chapter.

{text}"""))
            if words(edited) >= words(text) * 0.85:
                text = edited
            if not [p for p in script_check.narration_problems(text.split("\n\n")) if "words, expected" not in p]:
                break
        parts.append(text)
        print(f"chapter {i}: {words(text)} words", file=sys.stderr)
    return plan, parts


def draw_map(client, paras):
    """Asks for the hook map; a turn counts only if its quoted words really stand in that paragraph."""
    numbered = "\n".join(f"[{i}] {p}" for i, p in enumerate(paras, 1))
    m = ask(client, f"""You are a strict story editor. Map what keeps a listener in this narration. Paragraphs are numbered.
Return JSON: {{"central": {{"question": "Korean", "opens": 1, "answered": 1}},
"questions": [{{"question": "Korean, short", "opens": 1, "answers": [paragraphs that answer it in part, the full answer last; 0 last if never]}}],
"turns": [{{"p": 1, "kind": "one of 사건 발견 위험 선택 상실 반전", "what": "Korean, short", "quote": "4 to 10 exact words from that paragraph"}}]}}
A turn is something that happens, is found out, is lost or is decided in that paragraph and changes the situation. Mood, description, memories, thoughts and vague hints are NOT turns. 반전 is only for a fact that overturns what the listener believed so far; expect 2 or 3. List every real turn and be honest about stretches that have none.

{numbered}""", as_json=True)
    flat = lambda t: re.sub(r"[^a-z0-9 ]", "", re.sub(r"\s+", " ", t.lower()))
    n, c, bar = len(paras), m["central"], lambda t: str(t).replace("|", "/").replace("\n", " ")
    turns = [(int(t["p"]), t["kind"] if t["kind"] in hook_map.KINDS else "사건", bar(t["what"])) for t in m["turns"]
             if 1 <= int(t["p"]) <= n and flat(t.get("quote", "")).strip() and flat(t["quote"]).strip() in flat(paras[int(t["p"]) - 1])]
    loops = [(int(q["opens"]), [int(a) for a in q["answers"]] or [0], bar(q["question"])) for q in m["questions"]]
    return (int(c["opens"]), int(c["answered"]), bar(c["question"])), loops, turns


def hold_attention(client, plan, parts, rounds=3):
    """Finds the stretches with nothing to hold a listener (tools/hook_map.py) and rewrites only those paragraphs."""
    paras = [[p.strip() for p in re.split(r"\n\s*\n", t) if p.strip()] for t in parts]
    best = None
    for k in range(rounds + 1):
        flat, starts = [p for c in paras for p in c], []
        for c in paras:
            starts.append(sum(len(x) for x in paras[:len(starts)]) + 1)
        found = draw_map(client, flat)
        faults = hook_map.problems(*found, flat, starts) + [(m, 1, len(flat)) for m in script_check.narration_problems(flat)]
        print(f"hook map, round {k}: {len(found[2])} turns, {len(found[1])} questions, {len(faults)} problems", file=sys.stderr)
        if best is None or len(faults) < len(best[2]):
            best = ([list(c) for c in paras], found, faults)
        if not faults or k == rounds:
            break
        paras = [list(c) for c in best[0]]
        flat = [p for c in paras for p in c]
        res = ask(client, f"""{VOICE}

{HOOK}

Story bible: {json.dumps(plan, ensure_ascii=False)}
The whole narration, paragraphs numbered:
{chr(10).join(f'[{i}] {p}' for i, p in enumerate(flat, 1))}

Current hook map (Korean notes): {hook_map.dump(*best[1])}
Problems found by the checker, with paragraph numbers:
{chr(10).join(f'- {m} [{a}-{b}]' for m, a, b in best[2])}

Repair them by rewriting as few paragraphs as needed (usually 6 to 20). Put real events, discoveries, dangers, losses or partial answers into weak stretches; replace mood, recap and explanation instead of adding length. Reuse what the story already has (its recurring device, its characters, its rules) and keep everything consistent with the paragraphs you leave alone. Each new paragraph stays 40 to 110 words.
Return JSON: {{"edits": [{{"p": 12, "text": "the full new paragraph"}}]}}""", as_json=True)
        edits = {int(e["p"]): clean(e["text"]).replace("\n\n", " ") for e in res["edits"]}
        i = 0
        for c in paras:
            for j in range(len(c)):
                i += 1
                c[j] = edits.get(i) or c[j]
    return ["\n\n".join(c) for c in best[0]], hook_map.dump(*best[1])


def korean_summary(client, narration, title):
    """For miya to read; the script itself stays English. A failure keeps the script without it."""
    try:
        return ask(client, f"""아래 영어 대본을 번역하지 말고 한국어 요약만 써. 대본에 없는 내용은 더하지 마. 숫자와 고유명사는 대본 그대로. 인사말 없이 아래 양식만 출력해.
■ 영상 제목: {title} (<한국어 번역>)
■ 한 줄 요약: <한 문장>
■ 도입 2분: <청자를 붙잡는 내용 2~3줄>
■ 전체 흐름 (대본 순서대로 8~15줄):
- <장면 흐름 한 줄씩>
■ 핵심 설정·숫자 (5~10개):
- <한 줄씩>
■ 반전과 결말: <2~3문장>

{narration}""")
    except Exception as e:
        print(f"::warning::Korean summary failed: {type(e).__name__}")
        return ""


def fact_table(client, narration):
    """The story is fiction; only claims about the real world are checked."""
    try:
        return ask(client, f"""아래는 SCP 세계관의 창작 대본이야. 창작 설정은 빼고, **현실 세계에 대한 사실 주장**(역사, 과학, 실제 장소·기관·기술)만 골라 구글 검색으로 확인해.
표만 출력해. 없으면 표에 '현실 사실 주장 없음' 한 줄만 써. 검색으로 확인하지 못한 것은 A로 쓰지 마.
등급: A 출처로 확인됨 / B 가설·추정 / C 근거 없음 / D 틀림
| 항목 | 내용(요지) | 등급(A~D) | 처리·근거(출처 이름) |
|---|---|---|---|

{narration}""", search=True)
    except Exception as e:
        print(f"::warning::fact check failed: {type(e).__name__}")
        return "(사실 확인 실패: 영상 작업 전에 직접 확인할 것)"


def korean_name(summary):
    m = re.search(r"영상 제목:.*\((.*[가-힣].*)\)", summary)
    return re.sub(r'[\\/:*?"<>|]+', " ", m.group(1)).strip()[:60] if m else ""


def render_txt(date, plan, parts, refs, summary, facts, hooks):
    paras, ch = [], []
    for c, text in zip(plan["chapters"], parts):
        ch.append(f"{len(paras) + 1} | {c['name']}")
        paras += [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    credit = ("This is a work of fiction based on the SCP Foundation (https://scp-wiki.wikidot.com/), "
              "licensed CC BY-SA 3.0 (https://creativecommons.org/licenses/by-sa/3.0/). Unofficial; not affiliated with the SCP wiki.\n"
              "This video's script is released under CC BY-SA 3.0. Narration is synthetic (AI voice).")
    return "\n".join([
        f"날짜: {date}", f"제목: {plan['title']}", f"레퍼런스 주제: {'; '.join(t for _, t in refs)}", f"레퍼런스 영상: {' '.join(v for v, _ in refs)}",
        "원본 활용: 소재 노트(주제·반전 순서만), 문장·설정·인물은 새로 씀", "",
        st.SUMMARY, summary.strip() or "(요약 실패)", "", f"[영상 제목]: {plan['title']}", "",
        st.P1, "\n\n".join(paras), "", st.P2, facts.strip(), "", st.P3, *ch, "", st.P4, plan["summary"], "", credit, "", st.P5, hooks, ""])


def lines(name):
    path = os.path.join(OUT, name)
    return open(path, encoding="utf-8").read().splitlines() if os.path.exists(path) else []


def revise(client, path):
    """Repairs one finished script in place: same story, same paragraph numbers, new hook map and summary."""
    text = st.read(path)
    old, ch, title = st.paragraphs(text), st.chapters(text), re.search(r"^\[영상 제목\]:\s*(.+)$", text, re.M)[1]
    ends = [n - 1 for n, _ in ch[1:]] + [len(old)]
    parts = ["\n\n".join(old[n - 1:e]) for (n, _), e in zip(ch, ends)]
    parts, hooks = hold_attention(client, {"title": title, "note": "finished script; keep its story, names and rules"}, parts)
    narration = "\n\n".join(parts)
    korean = korean_summary(client, narration, title)
    for head, new in ((st.P1, narration), (st.SUMMARY, korean and f"{korean}\n\n[영상 제목]: {title}"), (st.P2, fact_table(client, narration))):
        if new:
            text = text.replace(st.section(text, head), new.strip())
    text = text.split(st.P5)[0].rstrip() + f"\n\n{st.P5}\n{hooks}\n"
    open(path, "w", encoding="utf-8").write(text)
    for p in script_check.check(path):
        print(f"::warning::{p}")


def main():
    from google import genai
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        sys.exit("GEMINI_API_KEY is not set")
    client = genai.Client(api_key=key)
    if os.environ.get("REVISE", "").strip():
        return revise(client, os.path.join(ROOT, os.environ["REVISE"].strip().removeprefix("mystery/")))
    urls = os.environ.get("REFS", "").split() or [source_notes.pick(set(lines("history.txt")))]
    refs = [(source_notes.video_id(u), source_notes.title(source_notes.video_id(u))) for u in urls]
    notes = source_notes.notes(client, ask, urls)
    plan, parts = build(client, os.environ.get("SEED", "").strip(), lines("premises.txt"), notes)
    parts, hooks = hold_attention(client, plan, parts)
    narration = "\n\n".join(parts)
    summary, facts = korean_summary(client, narration, plan["title"]), fact_table(client, narration)
    date = datetime.now(timezone(timedelta(hours=9))).strftime("%Y-%m-%d")
    slug = re.sub(r"[^a-z0-9]+", "-", plan["title"].lower()).strip("-")[:60] or "episode"
    base = path = os.path.join(OUT, f"{date}_{korean_name(summary) or slug}")
    n = 2
    while os.path.exists(path + ".txt"):
        path, n = f"{base} ({n})", n + 1
    path += ".txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(render_txt(date, plan, parts, refs, summary, facts, hooks))
    with open(os.path.join(OUT, "premises.txt"), "a", encoding="utf-8") as f:
        f.write(f"{plan['title']} :: {str(plan['anomaly'])[:160]}".replace("\n", " ") + "\n")
    with open(os.path.join(OUT, "history.txt"), "a", encoding="utf-8") as f:
        f.writelines(v + "\n" for v, _ in refs)
    print(path)
    for p in script_check.check(path):  # kept anyway: miya sees the warning on the run page
        print(f"::warning::{p}")
    try:
        import hookscore
        _, verdict, name, _ = hookscore.score(" ".join(narration.split()[:40]))
        print(f"hook score (reference only): {verdict}/100, {name}")
    except Exception as e:
        print(f"hook score skipped: {type(e).__name__}")
    print(f"Gemini: {USAGE['calls']} calls, in {USAGE['in']:,}, out {USAGE['out']:,} tokens, about ${USAGE['in'] / 1e6 * PRICE_IN + USAGE['out'] / 1e6 * PRICE_OUT:.2f} by the price list")


if __name__ == "__main__":
    main()
