#!/usr/bin/env python3
"""Script against guideline chapters 10 (with the hook map of 10-2C), 14 and 17, its beats and its style.
usage: script_check.py [--strict] <script.txt> ...   exit 1 when something is wrong
  PROBLEM  breaks the file format or a rule: the tools cannot work with it
  STYLE    what popular narrated horror does and this script does not (numbers: qa/study/SCRIPT.md, measured 2027-01-02, or our own choice).
           With --strict they count too: a script without beats, or with more than 2 style misses, is not ready to be filmed.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import hook_map  # noqa: E402
import script_txt as st  # noqa: E402

WPM = 129  # Kokoro bm_george 0.85 with pauses, measured on a full 55:52 video
MIN_WORDS, MAX_WORDS = 5500, 8200  # 40 minutes is 5,160 words
FIRST5 = WPM * 5
MISSES = 2  # style targets a script may miss
BANNED = ("welcome back", "subscribe", "like button", "have you ever wondered", "did you know", "here is a puzzle", "what if i told you", "smash that")
NUM = r"(?:\d[\d,.]*|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|\w+teen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|billion)"
NUMBER = re.compile(r"\b" + NUM + r"\b", re.I)


def straight(s):
    return s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')


def narration_problems(paras):
    out, body = [], "\n\n".join(paras)
    n, first = len(body.split()), " ".join(body.split()[:FIRST5])
    if not MIN_WORDS <= n <= MAX_WORDS:
        out.append(f"{n} words, expected {MIN_WORDS}-{MAX_WORDS}")
    if paras and re.split(r"(?<=[.!?])", paras[0])[0].endswith("?"):
        out.append("opens with a question")
    if first.count("?") > 3 + first.count('?"') + first.count("?”"):  # (people in the story may ask)
        out.append(f"{first.count('?')} questions in the first 5 minutes, at most 3 outside of speech")
    if len(NUMBER.findall(first)) < 4:
        out.append("fewer than 4 concrete numbers in the first 5 minutes")
    out += [f"banned phrase: {b}" for b in BANNED if b in body.lower()]
    if re.search(r"[가-힣]", body):
        out.append("Korean text in the narration")
    if re.search(r"^\s*(#|\[|<!--)|\*\*", body, re.M):
        out.append("headings, notes or markdown in the narration")
    out += [f"paragraph {i} has {len(p.split())} words, at most 120" for i, p in enumerate(paras, 1) if len(p.split()) > 120]
    return out


# ---- beats -----------------------------------------------------------------------------------------------------------------
def at_word(paras, b):
    """how many words are spoken before the hit"""
    p = paras[b["p"] - 1]
    return sum(len(q.split()) for q in paras[:b["p"] - 1]) + len(p[:p.find(b["words"])].split())


def beat_problems(beats, paras):
    out = []
    for b in beats:
        name = f"비트 {b['p']} {b['beat']}"
        if not 1 <= b["p"] <= len(paras):
            out.append(f"{name}: there is no paragraph {b['p']}")
            continue
        k = paras[b["p"] - 1].count(b["words"]) if b["words"] else 0
        if k != 1:
            out.append(f"{name}: '{b['words']}' stands {k} times in the paragraph, the words of the hit must stand there once")
        if b["beat"] not in st.BEATS:
            out.append(f"{name}: no such beat (have: {' '.join(st.BEATS)})")
        if b["strength"] is not None and b["strength"] not in (1, 2, 3):
            out.append(f"{name}: strength 1, 2 or 3")
        if b["beat"] == "reveal" and not b["threat"]:
            out.append(f"{name}: a reveal needs a threat, what is seen")
        if not b["who"] and not (b["beat"] == "dread" and b["threat"]):
            out.append(f"{name}: who does it happen to?")
    return out


def beat_style(beats, paras):
    """rule 1, 11, 18 of SCRIPT.md. The spacing of a beat counts in words, 129 a minute."""
    if not beats:
        return ["no 비트 lines in part 5: no startle, dread or reveal is planned, so nobody is ever frightened (format: tools/script_txt.py beats)"]
    out, total = [], sum(len(p.split()) for p in paras)
    at = {k: [at_word(paras, b) for b in beats if b["beat"] == k and 1 <= b["p"] <= len(paras)] for k in st.BEATS}
    hits = at["startle"]
    if not 5 <= len(hits) <= 7:
        out.append(f"{len(hits)} startle beats, 5-7 make 50 minutes")
    if hits and hits[0] > 580:
        out.append(f"the first startle comes after {hits[0]} words, before 580 (4:30) is better")
    for a, b in zip(hits, hits[1:]):
        if b - a < 4 * WPM:
            out.append(f"two startles {(b - a) / WPM:.1f} minutes apart (words {a} and {b}), at least 4")
    if hits and total - hits[-1] < 3 * WPM:
        out.append("a startle in the last 3 minutes")
    if len(at["dread"]) < 3:
        out.append(f"{len(at['dread'])} dread beats, 3-4 are usual")
    if len(at["reveal"]) < 4:
        out.append(f"{len(at['reveal'])} reveal beats, 4 are usual")
    for i, b in enumerate(beats):
        if b["beat"] == "startle" and (b["strength"] or 2) > 1 and not any(c["beat"] == "relief" for c in beats[i + 1:i + 3]):
            out.append(f"no relief after the strong startle of paragraph {b['p']}")
    return out


# ---- style -----------------------------------------------------------------------------------------------------------------
def style(paras):
    """[(name, value, low, high)]: what ai_tells.py of the script study counts. Measured in 15 popular works: words a sentence, run, had, he'd, there was, but, just. The rest is our own choice."""
    t = straight(" ".join(paras))
    n = len(t.split())
    split = lambda s: [q for q in re.split(r"(?<=[.!?])[\"']?\s+", s) if q]  # noqa: E731
    rate = lambda rx: len(re.findall(rx, t, re.I)) * 1000 / n  # noqa: E731
    said = sum(len(q.split()) for q in re.findall(r'"([^"]{2,600})"', t)) / n
    return [
        ("numbers in paragraph 1", len(re.findall(r"\b(?:one|" + NUM[3:] + r"\b", straight(paras[0]), re.I)), 0, 3),
        ("words a sentence", n / len(split(t)), 8, 15),
        ("share of paragraphs that end on 7 words or fewer", sum(len(split(straight(p))[-1].split()) <= 7 for p in paras) / len(paras), 0, .2),
        ("share of the words in quotes", said, .06, .25),
        ("run, grab, slam, scream ... per 1000", rate(r"\b(?:run|ran|running|grab\w*|slam\w*|jump\w*|rush\w*|burst\w*|scream\w*|yell\w*)\b"), 2.4, 99),
        ("'had' per 1000", rate(r"\bhad\b"), 0, 7.7),
        ("he'd, she'd, I'd per 1000", rate(r"\b(?:I|he|she|they|it|we|you)'d\b"), 0, 4.2),
        ("'there was' per 1000", rate(r"\bthere (?:was|were|is|are)\b"), 0, 3.7),
        ("but, however per 1000", rate(r"\b(?:but|however)\b"), 5, 99),
        ("just per 1000", rate(r"\bjust\b"), 2, 99),
    ]


def style_notes(paras):
    return [f"{name}: {v:.2f}, wanted {f'{lo}-{hi}' if hi < 99 else f'{lo} or more'}" for name, v, lo, hi in style(paras) if not lo <= v <= hi]


# ---- a whole file ----------------------------------------------------------------------------------------------------------
def read(path):
    """(problems, style notes, one line about the size)"""
    text, notes, size = st.read(path), [], ""
    out = [f"missing: {h}" for h in (st.SUMMARY, st.P1, st.P2, st.P3, st.P4, st.P5) if not st.section(text, h)]
    out += [f"missing header: {h}:" for h in ("날짜", "제목", "레퍼런스 영상", "원본 활용", "[영상 제목]") if not st.header(text, h)]
    if st.section(text, st.P1):
        paras, ch = st.paragraphs(text), st.chapters(text)
        words = sum(len(p.split()) for p in paras)
        out += narration_problems(paras)
        starts = [n for n, _ in ch]
        if starts and (starts[0] != 1 or starts != sorted(set(starts)) or starts[-1] > len(paras)):
            out.append("part 3: chapter paragraph numbers must start at 1 and rise")
        if not 5 <= len(ch) <= 12:
            out.append(f"{len(ch)} chapters, expected 5-12")
        if st.section(text, st.P5):
            out += [f"hook map: {m} [paragraphs {a}-{b}]" for m, a, b in hook_map.problems(*hook_map.parse(st.section(text, st.P5)), paras, starts)]
            try:
                beats = st.beats(text)
                out += beat_problems(beats, paras)
                notes += beat_style(beats, paras)
            except SystemExit as e:
                out.append(str(e))
        notes += style_notes(paras)
        size = f"{words} words, about {words / WPM:.0f} min, {len(paras)} paragraphs"
    if len(st.title(text)) > 60:
        out.append(f"title has {len(st.title(text))} characters, aim for 50, at most 60")
    if not re.search(r"[가-힣]", os.path.basename(path)):
        out.append("the file name has no Korean title")
    return out, notes, size


def not_ready(notes):
    """of the style notes, the ones that keep a script from being filmed"""
    beats = [n for n in notes if n.startswith("no 비트")]
    misses = [n for n in notes if ", wanted " in n]
    return beats + ([f"{len(misses)} style misses, at most {MISSES}: " + "; ".join(misses)] if len(misses) > MISSES else [])


def check(path):
    return read(path)[0]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    files = [a for a in sys.argv[1:] if not a.startswith("--")] or sys.exit(__doc__)
    bad = 0
    for p in files:
        problems, notes, size = read(p)
        if "--strict" in sys.argv:
            problems += not_ready(notes)
        bad += bool(problems)
        print(f"{os.path.basename(p)}: {size}")
        print("\n".join([f"  PROBLEM {x}" for x in problems] + [f"  STYLE   {x}" for x in notes]) or "  OK")
    sys.exit(bool(bad))
