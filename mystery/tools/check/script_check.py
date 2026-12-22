#!/usr/bin/env python3
"""Script against guideline chapters 10 (with the hook map of 10-2C), 14 and 17. usage: script_check.py <script.txt> ...   exit 1 when something is wrong."""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import hook_map  # noqa: E402
import script_txt as st  # noqa: E402

WPM = 129  # Kokoro bm_george 0.85 with pauses, measured on a full 55:52 video
MIN_WORDS, MAX_WORDS = 5500, 7600  # 40 minutes is 5,160 words
FIRST5 = WPM * 5
BANNED = ("welcome back", "subscribe", "like button", "have you ever wondered", "did you know", "here is a puzzle", "what if i told you", "smash that")
NUMBER = re.compile(r"\b(\d[\d,.]*|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|\w+teen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|billion)\b", re.I)


def narration_problems(paras):
    out, body = [], "\n\n".join(paras)
    n, first = len(body.split()), " ".join(body.split()[:FIRST5])
    if not MIN_WORDS <= n <= MAX_WORDS:
        out.append(f"{n} words, expected {MIN_WORDS}-{MAX_WORDS}")
    if paras and paras[0].split(".")[0].endswith("?"):
        out.append("opens with a question")
    if first.count("?") > 3:
        out.append(f"{first.count('?')} questions in the first 5 minutes, at most 3")
    if len(NUMBER.findall(first)) < 4:
        out.append("fewer than 4 concrete numbers in the first 5 minutes")
    out += [f"banned phrase: {b}" for b in BANNED if b in body.lower()]
    if re.search(r"[가-힣]", body):
        out.append("Korean text in the narration")
    if re.search(r"^\s*(#|\[|<!--)|\*\*", body, re.M):
        out.append("headings, notes or markdown in the narration")
    out += [f"paragraph {i} has {len(p.split())} words, at most 120" for i, p in enumerate(paras, 1) if len(p.split()) > 120]
    return out


def check(path):
    text = st.read(path)
    out = [f"missing: {h}" for h in (st.SUMMARY, st.P1, st.P2, st.P3, st.P4, st.P5) if not st.section(text, h)]
    out += [f"missing header: {h}" for h in ("날짜:", "제목:", "레퍼런스 영상:", "원본 활용:", "[영상 제목]:") if not re.search("^" + re.escape(h), text, re.M)]
    if st.section(text, st.P1):
        paras, ch = st.paragraphs(text), st.chapters(text)
        out += narration_problems(paras)
        starts = [n for n, _ in ch]
        if starts and (starts[0] != 1 or starts != sorted(set(starts)) or starts[-1] > len(paras)):
            out.append("part 3: chapter paragraph numbers must start at 1 and rise")
        if not 5 <= len(ch) <= 10:
            out.append(f"{len(ch)} chapters, expected 5-10")
        if st.section(text, st.P5):
            out += [f"hook map: {m} [paragraphs {a}-{b}]" for m, a, b in hook_map.problems(*hook_map.parse(st.section(text, st.P5)), paras, starts)]
        print(f"{os.path.basename(path)}: {sum(len(p.split()) for p in paras)} words, about {sum(len(p.split()) for p in paras) / WPM:.0f} min, {len(paras)} paragraphs")
    title = re.search(r"^\[영상 제목\]:\s*(.+)$", text, re.M)
    if title and len(title[1]) > 60:
        out.append(f"title has {len(title[1])} characters, aim for 50, at most 60")
    if not re.search(r"[가-힣]", os.path.basename(path)):
        out.append("the file name has no Korean title")
    return out


if __name__ == "__main__":
    bad = 0
    for p in sys.argv[1:] or sys.exit(__doc__):
        problems = check(p)
        bad += bool(problems)
        print("\n".join(f"  PROBLEM {x}" for x in problems) or "  OK")
    sys.exit(bool(bad))
