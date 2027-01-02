"""Reads a script file (docs/guideline/14-script-txt.md): narration paragraphs, chapters, description, beats, where it lives."""
import glob
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "scripts", "daily")
P1, P2, P3, P4 = "=== 1부: TTS 입력용 전문 ===", "=== 2부: 사실 확인 표 (한국어) ===", "=== 3부: 장 제목 (영어) ===", "=== 4부: 영상 설명 (영어) ==="
P5 = "=== 5부: 훅 지도 (한국어) ==="
SUMMARY = "=== 한국어 요약 (전체 번역이 아닌 요약본) ==="


def section(text, head):
    if head not in text:
        return ""
    return re.split(r"^=== .* ===$", text.split(head, 1)[1], maxsplit=1, flags=re.M)[0].strip()


def read(path):
    return open(path, encoding="utf-8").read()


def paragraphs(text):
    """Only part 1 is ever spoken."""
    body = section(text, P1)
    if not body:
        raise SystemExit(f"the script has no '{P1}' part")
    return [b.strip().replace("\n", " ") for b in re.split(r"\n\s*\n", body) if b.strip()]


def chapters(text):
    """[(first paragraph number, title)]"""
    return [(int(m[1]), m[2].strip()) for m in re.finditer(r"^(\d+)\s*\|\s*(.+)$", section(text, P3), re.M)]


def header(text, name):
    """The value of a line like '제목: ...' or '[영상 제목]: ...'; '' when there is none."""
    m = re.search("^" + re.escape(name) + r":[ \t]*(.+)$", text, re.M)
    return m[1].strip() if m else ""


def title(text):
    return header(text, "[영상 제목]") or header(text, "제목")


def turns(text):
    """{paragraph: (kind, what changes)} from the 전환 lines of part 5"""
    return {int(m[1]): (m[2], m[3].strip()) for m in re.finditer(r"^전환 \| (\d+) \| (\S+) \|(.*)$", section(text, P5), re.M)}


BEATS = ("startle", "dread", "reveal", "relief")  # BEATS of pixelcore/sets/director.js


def beats(text):
    """The scares of a script, part 5, one line each (qa/study/SCRIPT.md, "How a scare reaches the screen"):
      비트 | paragraph | exact words of the hit | startle 1-3 / dread / reveal / relief | who | threat | emote | sound        '-' = nothing
    -> [{p, words, beat, strength, who, threat, emote, sound}] in the order of the film. One line makes the row of the scene and the line of sound.txt."""
    out = []
    for line in section(text, P5).splitlines():
        if not line.startswith("비트"):
            continue
        c = [x.strip() for x in line.split("|")]
        if len(c) != 8 or not c[1].isdigit():
            raise SystemExit(f"비트 line with {len(c)} fields, expected 비트 | paragraph | words | beat | who | threat | emote | sound: {line}")
        kind, _, k = c[3].partition(" ")
        none = [None if x in ("", "-") else x for x in c]
        out.append({"p": int(c[1]), "words": c[2], "beat": kind, "strength": int(k) if k.strip().isdigit() else None, "who": none[4], "threat": none[5], "emote": none[6], "sound": none[7]})
    return sorted(out, key=lambda b: b["p"])


def used(slug):
    return sorted(glob.glob(os.path.join(SCRIPTS, "used", glob.escape(slug) + "__*.txt")))


def for_video(video):
    """The script a video folder is made from: video.json "script" (samples) or scripts/daily/used/<slug>__*.txt."""
    cfg = os.path.join(video, "video.json")
    own = json.load(open(cfg, encoding="utf-8")).get("script") if os.path.exists(cfg) else None
    if own:
        return os.path.join(video, own)
    slug = os.path.basename(os.path.abspath(video))
    found = used(slug)
    if len(found) != 1:
        raise SystemExit(f"{slug}: expected one script in scripts/daily/used/{slug}__*.txt, found {len(found)}")
    return found[0]
