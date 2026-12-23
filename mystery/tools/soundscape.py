"""Sound of one video: narration + beds that change with the chapters + rooms + effects + tape voices + silences (guideline 15-6).
videos/<slug>/sound.txt, one cue a line, '#' = comment:
  12 | knocked on the wall | knock_stone x3        effect right after these words (several: 'door, lock')
  12 | knocked on the wall | knock_stone x3 !      the narration stops and the effect is heard alone (5 to 9 a video)
  12 | he said, stay in your rooms | tape          the sentence holding these words sounds like a loudspeaker or an old tape
  12 | ears went | ears L                          ringing, and the left side goes dull for some seconds (L or R)
  40 | They were all looking at me | pause 1.5     silence before that sentence
  21 | | room cave                                 room sound from this paragraph on (none = stop)
  21 | | bed deep                                  another bed from this paragraph on (otherwise chosen per chapter)
Names: tools/sfx.py, tools/bgm.py. Turns marked 반전/위험/상실 in part 5 of the script shape the rest by themselves.
"""
import os
import re
import zlib

import numpy as np
from scipy.signal import butter, sosfiltfilt

import bgm
import script_txt
import sfx

SR = bgm.SR
TURN_PAUSE, CHAPTER_PAUSE, RISK_PAUSE = 1.3, 0.9, 0.5  # added to the normal gap before the paragraph


def load(video):
    """[(paragraph, words, action, extra)] of sound.txt; [] when there is none"""
    path, rows = os.path.join(video, "sound.txt"), []
    if not os.path.exists(path):
        return rows
    for n, line in enumerate(open(path, encoding="utf-8"), 1):
        if not line.strip() or line.startswith("#"):
            continue
        try:
            par, words, act = (x.strip() for x in line.split("|"))
            rows.append((int(par), words, act))
        except ValueError:
            raise SystemExit(f"{path}:{n}: not 'paragraph | words | action': {line.strip()}")
    return rows


def effects(act):
    """'door, knock x3 ! L' -> ([(name, times)], alone, side)"""
    alone, side = "!" in act, {"L": -.7, "R": .7}.get((re.findall(r"\b[LR]\b", act) or [""])[0])
    out = []
    for part in re.sub(r"!|\b[LR]\b", "", act).split(","):
        m = re.fullmatch(r"\s*([a-z_]+)(?:\s*x(\d+))?\s*", part)
        if not m or m[1] not in sfx.SHOTS:
            raise SystemExit(f"sound.txt: unknown effect '{part.strip()}'")
        out.append((m[1], int(m[2] or 1)))
    return out, alone, side


def render_effect(names):
    parts, seed = [], 0
    for name, times in names:
        gap = {"knock": .62, "knock_stone": .8}.get(name, .5)
        one = [sfx.one(name, seed + i) for i in range(times)]
        n = int(gap * SR) * (times - 1) + max(map(len, one))
        x = np.zeros(n, np.float32)
        for i, o in enumerate(one):
            x[int(gap * SR) * i:int(gap * SR) * i + len(o)] += o
        parts.append(x)
    return np.concatenate([p[:int(4 * SR)] if i < len(parts) - 1 else p for i, p in enumerate(parts)])


def check(video, paras):
    for par, words, act in load(video):
        if not 1 <= par <= len(paras) or words not in paras[par - 1]:
            raise SystemExit(f"sound.txt: paragraph {par} has no '{words}'")
        kind = act.split()[0]
        if kind == "room":
            assert act.split()[1] in [*sfx.ROOMS, "none"], act
        elif kind == "bed":
            assert act.split()[1] in bgm.NAMES, act
        elif kind == "pause":
            float(act.split()[1])
        elif kind != "tape":
            effects(act)


def turns(script):
    return {int(m[1]): m[2] for m in re.finditer(r"^전환 \| (\d+) \| (\S+)", script_txt.section(script, script_txt.P5), re.M)}


def pauses(video, script, paras, split):
    """{(paragraph, sentence): (seconds before, seconds after)} used while the narration is made"""
    out, chapter = {}, {n for n, _ in script_txt.chapters(script)}

    def add(p, s, before=0.0, after=0.0):
        a, b = out.get((p, s), (0, 0))
        out[p, s] = (max(a, before), max(b, after))
    for p, kind in turns(script).items():
        if p > 2 and kind in ("반전", "위험"):
            add(p, 0, TURN_PAUSE if kind == "반전" else RISK_PAUSE)
    for p in chapter:
        if p > 2:
            add(p, 0, CHAPTER_PAUSE)
    for par, words, act in load(video):
        if act.startswith("pause") or "!" in act:
            sents = split(paras[par - 1])
            s = next((i for i, x in enumerate(sents) if words[:60] in x), None)
            if s is None:
                raise SystemExit(f"sound.txt: '{words}' of paragraph {par} runs over two sentences")
            if act.startswith("pause"):
                add(par, s, before=float(act.split()[1]))
            else:
                add(par, s, after=min(3.4, len(render_effect(effects(act)[0])) / SR * .8))
    return out


def _find(cues, spans, par, words):
    """(start, end) in seconds of the words, from the caption lines of the paragraph"""
    lo, hi = spans[par - 1]
    mine, text, at = [c for c in cues if lo - .01 <= c[0] < hi], "", []
    for a, b, line in mine:
        for i in range(len(line) + 1):
            at.append(a + (b - a) * i / (len(line) + 1))
        text += line + " "
    i = text.find(words)
    if i < 0:
        raise SystemExit(f"sound.txt: '{words}' not found in the captions of paragraph {par}")
    return at[i], at[min(i + len(words), len(at) - 1)]


def _ramp(n, points):
    t, v = zip(*sorted(points))
    return np.interp(np.arange(n) / SR, t, v).astype(np.float32)


def tape(x, rng):
    sos = butter(3, [420, 2700], "bandpass", fs=SR, output="sos")
    y = np.tanh(sosfiltfilt(sos, x) * 5) * .32
    n = len(x)
    y = y * (1 + .05 * np.sin(2 * np.pi * 5.1 * np.arange(n) / SR)) + .011 * sfx.noise(rng, n / SR + .01, 700, 5000)[:n]
    pops = (rng.random(n) > 1 - 7 / SR) * rng.uniform(-.12, .12, n)
    y = y + np.convolve(pops, np.exp(-np.arange(60) / 9), "same")
    k = min(n // 2, int(.02 * SR))
    e = np.ones(n)
    e[:k], e[-k:] = np.linspace(0, 1, k), np.linspace(1, 0, k)
    return (x * (1 - e) + y * e).astype(np.float32)


def mix(video, script, paras, voice, spans, cues, base):
    """stereo float32 (n, 2) on the timeline of the narration, without intro and outro"""
    n, rng, rows = len(voice), np.random.default_rng(zlib.crc32(os.path.basename(os.path.abspath(video)).encode())), load(video)
    voice, end = voice.copy(), n / SR
    starts = [a for a, _ in spans]
    last = [max([c[1] for c in cues if a - .01 <= c[0] < b] or [b]) for a, b in spans]  # end of the speech of each paragraph
    kinds, chap = turns(script), [p for p, _ in script_txt.chapters(script)] or [1]

    # beds: the video's own one opens and closes, others in between
    beds = {p: act.split()[1] for p, _, act in rows if act.startswith("bed ")}
    if not beds:
        rest = [b for b in bgm.NAMES if b != base]
        rng.shuffle(rest)
        beds = {p: base if i in (0, len(chap) - 1) or i % 3 == 0 else rest.pop() for i, p in enumerate(chap)}
    beds.setdefault(1, base)
    bed = np.zeros((n, 2), np.float32)
    order = sorted(beds)
    for i, p in enumerate(order):
        a, b = 0 if p == 1 else starts[p - 1] - 2.5, end if i == len(order) - 1 else starts[order[i + 1] - 1] + 2.5
        x, y = int(max(0, a) * SR), min(n, int(b * SR))
        if y - x < SR * 8:
            continue
        loop = bgm.make(beds[p], y - x + 7 * SR)
        fade = np.minimum(1, np.minimum(np.arange(y - x), np.arange(y - x)[::-1]) / (5 * SR)).astype(np.float32) ** .5
        bed[x:y] += np.stack([loop[:y - x], loop[7 * SR:]], 1) * fade[:, None]

    # loudness of the bed follows the turns
    pts = [(0, 1.0), (end, 1.0)]
    out = np.zeros((n, 2), np.float32)

    def put(x, at, gain, side):
        i = max(0, int(at * SR))
        x = x[:n - i] * gain
        out[i:i + len(x), 0] += x * np.sqrt((1 - side) / 2) * 1.41
        out[i:i + len(x), 1] += x * np.sqrt((1 + side) / 2) * 1.41
    for p, kind in sorted(kinds.items()):
        if not 2 < p <= len(spans):
            continue
        a, b, quiet = starts[p - 1], last[p - 1], last[p - 2]
        if kind == "반전":
            pts += [(quiet - 6, 1.0), (quiet - .1, 1.7), (quiet + .05, .06), (a - .05, .06), (a + .8, 1.5), (b, 1.35), (b + 6, 1.0)]
            put(sfx.one("rise"), quiet - 3.0, .13, 0)
            put(sfx.one("boom"), a - .12, .3, 0)
        elif kind == "위험":
            pts += [(a - 2, 1.0), (a + 2, 1.45), (b, 1.45), (b + 5, 1.0)]
        elif kind == "상실":
            pts += [(a - 2, 1.0), (a + 1, .55), (b, .55), (b + 4, 1.0)]

    left = right = None
    room_at = []
    for par, words, act in rows:
        kind = act.split()[0]
        if kind == "room":
            room_at.append((par, act.split()[1]))
        elif kind in ("bed",):
            pass
        elif kind == "pause":
            s, _ = _find(cues, spans, par, words)
            before = max([c[1] for c in cues if c[1] <= s + .01] or [0])
            pts += [(before - .5, 1.0), (before + .05, .12), (s - .05, .12), (s + 1.5, 1.0)]
        elif kind == "tape":
            s, e = _find(cues, spans, par, words)
            j = next(k for k, c in enumerate(cues) if c[1] > s + .001)
            while j and cues[j][0] > starts[par - 1] + .01 and not re.search(r"[.!?]$", cues[j - 1][2]):
                j -= 1
            s = cues[j][0]
            e = min([c[1] for c in cues if c[1] >= e - .01 and re.search(r"[.!?]$", c[2])] or [e])
            i, j = int((s - .02) * SR), int((e + .05) * SR)
            said = re.search(r"\b(?:said|says|announced|repeated)\b,? ", " ".join(c[2] for c in cues if s - .01 <= c[0] < e))
            if said:  # keep the narrator's own 'it said' clean
                whole = " ".join(c[2] for c in cues if s - .01 <= c[0] < e)
                if said.end() < .6 * len(whole):
                    i = int((s + (e - s) * said.end() / len(whole)) * SR)
            voice[i:j] = tape(voice[i:j], rng)
        else:
            names, alone, side = effects(act)
            s, e = _find(cues, spans, par, words)
            x = render_effect(names)
            if alone:
                e = min([c[1] for c in cues if c[1] >= e - .01 and re.search(r"[.!?]$", c[2])] or [e]) + .12
            if side is None:
                side = 0 if alone else float(rng.uniform(-.45, .45))
            put(x, e - (0 if alone else .05), .42 if alone else .17, side)
            if names[0][0] == "ears":
                t = np.arange(n) / SR
                dull = np.clip(np.minimum((t - e) / .3, (e + 9 - t) / 4), 0, 1).astype(np.float32)
                low = sosfiltfilt(butter(3, 420, "low", fs=SR, output="sos"), voice).astype(np.float32) * .5
                one = voice * (1 - dull) + low * dull
                left, right = (one, voice.copy()) if side <= 0 else (voice.copy(), one)
                pts += [(e, 1.0), (e + .1, .3), (e + 5, .5), (e + 9, 1.0)]
    # overlapping turns: keep the points in time order
    bed *= _ramp(n, [(min(max(t, 0), end), v) for t, v in pts])[:, None]

    room_at.sort()
    for i, (p, name) in enumerate(room_at):
        if name == "none":
            continue
        a, b = starts[p - 1] - 1.5, starts[room_at[i + 1][0] - 1] + 1.5 if i + 1 < len(room_at) else end
        x, y = int(max(0, a) * SR), min(n, int(b * SR))
        loop = sfx.bed(name, y - x + 11 * SR)
        fade = np.minimum(1, np.minimum(np.arange(y - x), np.arange(y - x)[::-1]) / (3 * SR)).astype(np.float32)
        out[x:y] += np.stack([loop[:y - x], loop[11 * SR:11 * SR + y - x]], 1) * (fade * .011)[:, None]
    return np.stack([voice if left is None else left, voice if right is None else right], 1) + bed + out


def candidates(paras):
    """places where the words may be worth an effect; the choice is made by reading them"""
    pat = re.compile(r"\b(knock\w*|door|gate|hatch|lock\w*|bolt\w*|latch|slam\w*|bang\w*|thud\w*|footstep\w*|steps|boots|walk\w* (?:up|down|in|out|behind)|rain\w*|thunder\w*|wind|bell\w*|chime\w*|whistle\w*|siren\w*|alarm\w*|drip\w*|splash\w*|"
                     r"shot|fired|gun\w*|scream\w*|smash\w*|shatter\w*|broke|crack\w*|static|crackl\w*|whisper\w*|hum\w*|sang|sing\w*|tune|engine\w*|motor|recording|loudspeaker|speaker|intercom|radio|tape|telephone|phone|rang|ringing|howl\w*|growl\w*|bark\w*|"
                     r"beep\w*|click\w*|switch\w*|match|heart|breath\w*|typed|typewriter|paper|page|pencil|wrote|scratch\w*|scrap\w*|rumbl\w*|shook|shak\w*|roar\w*|boom\w*|explo\w*|horn|crow\w*|gull\w*|waves?|river|water|train|lift|elevator|fire|burn\w*|organ|chains?|creak\w*|tapp\w*|ears?)\b", re.I)
    for n, p in enumerate(paras, 1):
        hits, last = [], -99
        for m in pat.finditer(p):
            if m.start() - last > 45:
                hits.append(p[max(0, m.start() - 38):m.end() + 34].strip())
                last = m.start()
        if hits:
            print(n, "~ " + " ~ ".join(hits))


if __name__ == "__main__":  # soundscape.py <video dir>: check sound.txt; --find: list places for effects
    import sys
    text = script_txt.read(script_txt.for_video(sys.argv[1]))
    ps = script_txt.paragraphs(text)
    if "--find" in sys.argv:
        print("chapters", script_txt.chapters(text), "\nturns", " ".join(f"{p}{k}" for p, k in turns(text).items() if k in ("반전", "위험", "상실")))
        candidates(ps)
    else:
        import say
        check(sys.argv[1], ps)
        pauses(sys.argv[1], text, ps, say.sentences)
        print("OK", len(load(sys.argv[1])), "cues")
