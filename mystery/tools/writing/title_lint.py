#!/usr/bin/env python3
"""title_lint.py - lint a title (and optional thumbnail text) against guideline 16-6 / 17-3.

    python3 tools/writing/title_lint.py --title "..." [--thumb "..."]
    python3 tools/writing/title_lint.py titles.txt [--thumb "..."]    # one title per line

Adapted from title.py in Jakeschincariol/youtube-agent-skill (MIT), with this channel's limits:
title <= 50 chars (mobile feed shows ~40), Title Case, no emoji, no all-caps words, no vague hype,
thumbnail 2-4 words and no word shared with the title. Advisory only; numbers must come from the script.
"""
import os as _o, sys as _s; _T = _o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))); _s.path[:0] = [_T] + [_T + '/' + _d for _d in ('build', 'check', 'fix', 'preview', 'writing')]   # tools root (libraries) + sibling folders, 2026-11-14 layout
import re, sys, os

MAX, MOBILE = 50, 40   # 2026-10-24: titles shorter (miya), was 70
VAGUE = {"amazing", "incredible", "insane", "crazy", "huge", "massive", "ultimate", "best", "powerful",
         "secret", "revolutionary", "mindblowing", "epic", "perfect", "everything"}
STOP = {"the", "a", "an", "of", "for", "to", "in", "on", "and", "or", "is", "are", "with", "your", "you",
        "my", "i", "this", "that", "it", "how", "what", "why", "at", "by", "as"}
SMALL = STOP | {"vs", "but", "from", "into", "not"}
ACRO = {"DNA", "NASA", "AI", "US", "UK", "UV", "TV", "CEO", "PhD", "IQ", "CO2"}
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿]")

def words(t): return re.findall(r"[a-z0-9']+", t.lower())

def check(title, thumb=None):
    t, issues = title.strip(), []
    n = len(t)
    if n > MAX: issues.append(f"{n} chars (limit {MAX})")
    if EMOJI.search(t): issues.append("emoji")
    if re.search(r"[가-힣]", t): issues.append("Korean text (English only)")
    caps = [w for w in t.split() if len(w) > 1 and w.isupper() and not re.search(r"\d", w) and re.sub(r"^[^A-Za-z0-9]+|[^A-Za-z0-9]+$", "", w) not in ACRO]
    if caps: issues.append(f"all-caps: {', '.join(caps)}")
    low = [w for i, w in enumerate(t.split()) if w[:1].islower() and (i == 0 or w.lower() not in SMALL)]
    if low: issues.append(f"not Title Case: {', '.join(low)}")
    v = sorted({w for w in words(t) if w in VAGUE})
    if v: issues.append(f"vague hype: {', '.join(v)}")
    if re.match(r"(what it (truly )?means|the meaning of|understanding|an introduction|a guide to)", t.lower()): issues.append("abstract explainer opener (use paradox/danger/concrete scene, 17-3)")
    if not [w for w in words(t)[:3] if w not in STOP]: issues.append("first 3 words are filler")
    if thumb:
        shared = (set(words(t)) - STOP) & (set(words(thumb)) - STOP)
        if shared: issues.append(f"thumbnail repeats title: {', '.join(sorted(shared))}")
        k = len(words(thumb))
        if not 2 <= k <= 4: issues.append(f"thumbnail has {k} words (2-4)")
    return n, issues

def main():
    a = sys.argv[1:]
    thumb = None
    if "--thumb" in a:
        idx = a.index("--thumb")
        if idx + 1 >= len(a): print("error: --thumb requires a value", file=sys.stderr); sys.exit(1)
        thumb = a[idx + 1]; del a[idx:idx + 2]
    if "--title" in a:
        idx = a.index("--title")
        if idx + 1 >= len(a): print("error: --title requires a value", file=sys.stderr); sys.exit(1)
        titles = [a[idx + 1]]
    elif a:
        if not os.path.exists(a[0]): print(f"error: file not found: {a[0]}", file=sys.stderr); sys.exit(1)
        titles = [l for l in open(a[0], encoding="utf-8").read().splitlines() if l.strip()]
    else:
        print(__doc__); sys.exit(1)
    for t in titles:
        n, issues = check(t, thumb)
        print(f'{"OK " if not issues else "FIX"} [{n}] {t}')
        if not re.search(r"\d", t): print("      (note) no number/year - add one only if the script has it")
        if n > MOBILE: print(f'      (note) mobile feed shows ~"{t[:MOBILE].rsplit(" ", 1)[0]}..."')
        for i in issues: print(f"      - {i}")

if __name__ == "__main__":
    main()
