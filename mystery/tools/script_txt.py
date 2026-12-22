"""Reads a script file (docs/guideline/14-script-txt.md): narration paragraphs, chapters, description, where it lives."""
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
