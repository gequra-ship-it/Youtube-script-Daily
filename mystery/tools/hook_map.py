"""Hook map of a script (docs/guideline/10-script-voice.md, 10-2C): what keeps a listener after minute 5.
Part 5 of the script file, one line each (paragraph numbers of part 1):
  중심 | <opens> | <pays> | <question>          the one question that runs through the episode
  고리 | <opens> | <answers> | <question>        answers = partial answers and the full one last, "40,55"; "40,0" or "0" = left open
  전환 | <paragraph> | <kind> | <what changes>   kind: 사건 발견 위험 선택 상실 반전(=major reversal)
"""
import re

GAP = 450  # words between two turns, about 3.5 minutes at 129 words a minute
PAY = 1400  # words a question may wait for its next (partial or full) answer, about 11 minutes
START = 650  # the first five minutes have their own rules
KINDS = ("사건", "발견", "위험", "선택", "상실", "반전")


def parse(section):
    central, loops, turns = None, [], []
    for ln in section.splitlines():
        c = [x.strip() for x in ln.split("|", 3)]
        if len(c) < 4 or c[0] not in ("중심", "고리", "전환"):
            continue
        if c[0] == "전환":
            turns.append((int(c[1]), c[2], c[3]))
        elif c[0] == "중심":
            central = (int(c[1]), int(c[2]), c[3])
        else:
            loops.append((int(c[1]), [int(x) for x in str(c[2]).split(",")], c[3]))
    return central, sorted(loops), sorted(turns)


def dump(central, loops, turns):
    return "\n".join([f"중심 | {central[0]} | {central[1]} | {central[2]}"] + [f"고리 | {a} | {','.join(map(str, b))} | {q}" for a, b, q in sorted(loops)]
                     + [f"전환 | {p} | {k} | {w}" for p, k, w in sorted(turns)])


def problems(central, loops, turns, paras, chapter_starts):
    """[(message, first paragraph, last paragraph)] of the places that let a listener go."""
    n = len(paras)
    end = [0]
    for p in paras:
        end.append(end[-1] + len(p.split()))
    total, out = end[-1], []
    share = lambda p: end[p] / total
    pts = [x for a, b, _ in loops for x in (a, *b)] + list(central[:2] if central else ())
    if not central or any(not 0 <= x <= n for x in pts) or any(b != sorted(b) and b[-1] or min(b[:-1] or [1]) < 1 for _, b, _ in loops) or any(not 1 <= t[0] <= n for t in turns):
        return [("the hook map has no central question or points outside the script", 1, n)]
    marks = [0] + [t[0] for t in turns] + [n]
    for a, b in zip(marks, marks[1:]):
        if end[b] - end[a] > GAP:
            out.append((f"{end[b] - end[a]} words without a turn (at most {GAP})", a + 1, b))
    if share(central[1]) < .82:
        out.append((f"the central question is answered at {share(central[1]):.0%}, not before 82%", central[1], central[1]))
    if len(loops) < 6:
        out.append((f"{len(loops)} smaller questions, at least 6", 1, n))
    for a, b, q in loops:
        for x, y in zip([a, *b], b):
            if y and end[y] - end[x] > PAY:
                out.append((f"'{q}' waits {end[y] - end[x]} words for its next answer (at most {PAY}); give a partial answer on the way", x, y))
    if sum(1 for lp in loops if not lp[1][-1]) > 1:
        out.append(("more than one question is never answered", 1, n))
    thin = [p for p in range(1, n + 1) if end[p] > START and share(p) < .85 and sum(1 for a, b in [central[:2], *((lp[0], lp[1][-1]) for lp in loops)] if a <= p and (b == 0 or b > p)) < 2]
    if thin:
        out.append((f"fewer than 2 open questions in paragraphs {thin[0]}-{thin[-1]}", thin[0], thin[-1]))
    big = [share(p) for p, k, _ in turns if k == "반전"]
    for lo, hi in ((.38, .62), (.68, .90)):
        if not any(lo <= s <= hi for s in big):
            out.append((f"no major reversal between {lo:.0%} and {hi:.0%}", next(p for p in range(1, n + 1) if share(p) >= lo), next(p for p in range(1, n + 1) if share(p) >= hi)))
    events = {t[0] for t in turns} | {lp[0] for lp in loops}
    for s, nxt in zip(chapter_starts, chapter_starts[1:] + [n + 1]):
        last = nxt - 1
        if last < n and not events & {last - 1, last}:
            out.append(("the chapter does not end on an event or a new question", max(s, last - 1), last))
        if s > 1 and not any(s - 1 <= e and end[e] - end[s - 1] <= 260 for e in events if e >= s):
            out.append(("nothing happens in the first 2 minutes of the chapter", s, min(s + 2, last)))
    return out
