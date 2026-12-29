"""Sound of one video: narration + chapter beds + subtle rooms + restrained SFX + TTS vocal DSP (radio/tape/intercom/phone) + silences.
videos/<slug>/sound.txt, one cue a line, '#' = comment:
  12 | knocked on the wall | knock_stone x3        subtle effect under narration (optional gain: @0.8)
  12 | knocked on the wall | knock_stone x3 !      narration pauses briefly so the effect lands cleanly (restrained: 4 to 8 per video)
  12 | stay in your rooms | radio                  transforms the TTS voice itself into a walkie-talkie transmission (bandpass + grit + PTT clicks)
  12 | surface biosphere | tape                    transforms the TTS voice itself into an archive reel/brass-horn recording
  12 | all personnel report | intercom             transforms the TTS voice itself into a boxy facility loudspeaker with concrete slapback
  12 | don't open the door | phone                 transforms the TTS voice itself into a telephone handset
  12 | ears went | ears L !                        subtle ear-ringing, left channel goes dull for a few seconds (L or R)
  40 | They were all looking at me | pause 1.4     silence before that sentence
  21 | | room cave                                 subtle room ambience from this paragraph on (none = stop)
  21 | | bed deep                                  change BGM bed from this paragraph on
Names: tools/sfx.py, tools/bgm.py. Turns marked 반전/위험/상실 in part 5 of the script shape the bed dynamics gently.
"""
import os
import re
import zlib

import numpy as np
from scipy.signal import butter, fftconvolve, sosfiltfilt

import bgm
import script_txt
import sfx

SR = bgm.SR
TURN_PAUSE, CHAPTER_PAUSE, RISK_PAUSE = 1.2, 0.85, 0.45
VOCAL_MODES = ("radio", "tape", "intercom", "pa", "phone")

# Restrained cinematic SFX levels (narration always stays clearly in front)
GAIN_UNDER = 0.075
GAIN_ALONE = 0.175
GAIN_ROOM = 0.0075
GAIN_RISE = 0.045
GAIN_BOOM = 0.11


def load(video):
    """[(paragraph, words, action)] of sound.txt; [] when there is none."""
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
    """'door, knock x3 ! L @0.8' -> ([(name, times)], alone, side, mult)"""
    alone = "!" in act
    side = {"L": -0.65, "R": 0.65}.get((re.findall(r"\b[LR]\b", act) or [""])[0])
    m_gain = re.search(r"@(\d+(?:\.\d+)?)", act)
    mult = float(m_gain.group(1)) if m_gain else 1.0
    clean = re.sub(r"!|\b[LR]\b|@\d+(?:\.\d+)?", "", act)
    out = []
    for part in clean.split(","):
        m = re.fullmatch(r"\s*([a-z_]+)(?:\s*x(\d+))?\s*", part)
        if not m or m[1] not in sfx.SHOTS:
            raise SystemExit(f"sound.txt: unknown effect '{part.strip()}'")
        out.append((m[1], int(m[2] or 1)))
    return out, alone, side, mult


def render_effect(names):
    parts, seed = [], 0
    for name, times in names:
        gap = {"knock": 0.62, "knock_stone": 0.82}.get(name, 0.5)
        one = [sfx.one(name, seed + i) for i in range(times)]
        n = int(gap * SR) * (times - 1) + max(map(len, one))
        x = np.zeros(n, np.float32)
        for i, o in enumerate(one):
            x[int(gap * SR) * i:int(gap * SR) * i + len(o)] += o
        parts.append(x)
    return np.concatenate([p[:int(3.8 * SR)] if i < len(parts) - 1 else p for i, p in enumerate(parts)])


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
        elif kind not in VOCAL_MODES:
            effects(act)


def turns(script):
    return {int(m[1]): m[2] for m in re.finditer(r"^전환 \| (\d+) \| (\S+)", script_txt.section(script, script_txt.P5), re.M)}


def pauses(video, script, paras, split):
    """{(paragraph, sentence): (seconds before, seconds after)} used while the narration is made."""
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
                add(par, s, after=min(3.0, len(render_effect(effects(act)[0])) / SR * 0.78))
    return out


def _find(cues, spans, par, words):
    """(start, end) in seconds of the words, from the caption lines of the paragraph."""
    lo, hi = spans[par - 1]
    mine, text, at = [c for c in cues if lo - 0.01 <= c[0] < hi], "", []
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


def _match_rms(src, dst, ratio=0.92):
    r_src = float(np.sqrt(np.mean(src ** 2))) + 1e-9
    r_dst = float(np.sqrt(np.mean(dst ** 2))) + 1e-9
    return dst * (r_src * ratio / r_dst)


def _voice_envelope(x):
    """Smooth speech amplitude envelope (0..1) so radio crackle rides only on the voice."""
    win = max(1, int(0.025 * SR))
    env = np.convolve(np.abs(x), np.ones(win) / win, "same")
    return np.clip(env / (np.percentile(env, 95) + 1e-9), 0.0, 1.0)


def _ptt_click(rng, tail=False):
    """Authentic quiet 24ms handheld radio PTT squelch chirp/click."""
    d = 0.028 if tail else 0.022
    t = np.arange(int(d * SR)) / SR
    burst = sfx.noise(rng, d + 0.01, 650, 2800)[:len(t)] * np.exp(-t / (0.008 if tail else 0.005))
    chirp = np.sin(2 * np.pi * (1420 if tail else 1860) * t) * np.exp(-t / 0.004) * 0.25
    return ((burst * 0.6 + chirp) * 0.14).astype(np.float32)


def process_voice(x, mode, rng):
    """Apply real vocal DSP directly to TTS speech (never dumping loud static over clean voice)."""
    n = len(x)
    if n < 64:
        return x.astype(np.float32)
    t = np.arange(n) / SR
    v_env = _voice_envelope(x)

    if mode == "radio":
        # Walkie-talkie: tight 340-2550Hz bandpass + 1.4kHz presence + transistor grit + voice-modulated RF crackle
        bp = butter(4, [340, 2550], "bandpass", fs=SR, output="sos")
        mid = butter(2, [1100, 1900], "bandpass", fs=SR, output="sos")
        y = sosfiltfilt(bp, x) + 0.45 * sosfiltfilt(mid, x)
        # Asymmetric soft transistor saturation (gives real comms compression & bite)
        y = np.tanh((y * 4.2) + 0.06 * np.abs(y)) * 0.42
        # Subtle voice-gated RF crackle & carrier hiss (rides WITH speech, never a static wall)
        crackle_gate = (rng.random(n) > 1 - 14 / SR).astype(np.float32) * rng.uniform(-0.18, 0.18, n)
        crackle = np.convolve(crackle_gate, np.exp(-np.arange(36) / 6), "same") * (0.35 + 0.65 * v_env)
        hiss = sfx.noise(rng, n / SR + 0.02, 500, 2600)[:n] * (0.005 + 0.014 * v_env)
        y = sosfiltfilt(bp, y + crackle * 0.35 + hiss)
        y = _match_rms(x, y, ratio=0.90)
        # Subtle PTT squelch clicks at start & end
        c_in, c_out = _ptt_click(rng, tail=False), _ptt_click(rng, tail=True)
        y[:min(n, len(c_in))] += c_in[:min(n, len(c_in))]
        y[-min(n, len(c_out)):] += c_out[:min(n, len(c_out))]

    elif mode == "tape":
        # Archive reel tape / brass horn playback: warm 280-3100Hz + gentle wow/flutter + quiet analog hiss
        bp = butter(3, [280, 3100], "bandpass", fs=SR, output="sos")
        y = np.tanh(sosfiltfilt(bp, x) * 3.2) * 0.45
        wow = 1.0 + 0.035 * np.sin(2 * np.pi * 3.7 * t) + 0.018 * np.sin(2 * np.pi * 8.3 * t)
        hiss = sfx.noise(rng, n / SR + 0.02, 450, 3400)[:n] * 0.0045
        pops = (rng.random(n) > 1 - 4 / SR) * rng.uniform(-0.04, 0.04, n)
        y = y * wow + hiss + np.convolve(pops, np.exp(-np.arange(40) / 8), "same")
        y = _match_rms(x, y, ratio=0.92)

    elif mode in ("intercom", "pa"):
        # Facility PA / concrete corridor loudspeaker: boxy bandpass + short stone room slapback
        bp = butter(3, [380, 2850], "bandpass", fs=SR, output="sos")
        y = np.tanh(sosfiltfilt(bp, x) * 3.4) * 0.44
        ir_n = int(0.55 * SR)
        ir = sfx.noise(rng, 0.56, 280, 2400)[:ir_n] * np.exp(-np.arange(ir_n) / (0.14 * SR))
        wet = fftconvolve(y, ir / (np.sqrt((ir ** 2).sum()) + 1e-9))[:n]
        y = _match_rms(x, y * 0.78 + wet * 0.34, ratio=0.92)

    elif mode == "phone":
        # Narrow telephone handset (320-3000Hz), clean compression, zero static spam
        bp = butter(4, [320, 3000], "bandpass", fs=SR, output="sos")
        y = np.tanh(sosfiltfilt(bp, x) * 2.8) * 0.48
        y = _match_rms(x, y, ratio=0.93)

    else:
        return x.astype(np.float32)

    # Smooth 20ms crossfade edges so there is never an audible click entering/leaving DSP
    k = min(n // 2, int(0.02 * SR))
    e = np.ones(n, dtype=np.float32)
    if k > 1:
        e[:k] = np.linspace(0, 1, k)
        e[-k:] = np.linspace(1, 0, k)
    return (x * (1 - e) + y * e).astype(np.float32)


def tape(x, rng):
    """Backwards-compatible alias for process_voice(x, 'tape', rng)."""
    return process_voice(x, "tape", rng)


def mix(video, script, paras, voice, spans, cues, base):
    """Stereo float32 (n, 2) on the timeline of the narration, without intro and outro."""
    n = len(voice)
    rng = np.random.default_rng(zlib.crc32(os.path.basename(os.path.abspath(video)).encode()))
    rows = load(video)
    voice, end = voice.copy(), n / SR
    starts = [a for a, _ in spans]
    last = [max([c[1] for c in cues if a - 0.01 <= c[0] < b] or [b]) for a, b in spans]
    kinds, chap = turns(script), [p for p, _ in script_txt.chapters(script)] or [1]

    # Chapter BGM beds
    beds = {p: act.split()[1] for p, _, act in rows if act.startswith("bed ")}
    if not beds:
        rest = [b for b in bgm.NAMES if b != base]
        rng.shuffle(rest)
        beds = {p: base if i in (0, len(chap) - 1) or i % 3 == 0 else rest.pop() for i, p in enumerate(chap)}
    beds.setdefault(1, base)
    bed = np.zeros((n, 2), np.float32)
    order = sorted(beds)
    for i, p in enumerate(order):
        a = 0 if p == 1 else starts[p - 1] - 2.5
        b = end if i == len(order) - 1 else starts[order[i + 1] - 1] + 2.5
        x, y = int(max(0, a) * SR), min(n, int(b * SR))
        if y - x < SR * 8:
            continue
        loop = bgm.make(beds[p], y - x + 7 * SR)
        fade = np.minimum(1, np.minimum(np.arange(y - x), np.arange(y - x)[::-1]) / (5 * SR)).astype(np.float32) ** 0.5
        bed[x:y] += np.stack([loop[:y - x], loop[7 * SR:]], 1) * fade[:, None]

    pts = [(0, 1.0), (end, 1.0)]
    out = np.zeros((n, 2), np.float32)

    def put(x, at, gain, side):
        """Equal-power stereo placement without +3 dB center over-boost."""
        i = max(0, int(at * SR))
        x = x[:n - i] * gain
        pan_l = np.sqrt((1 - side) * 0.5)
        pan_r = np.sqrt((1 + side) * 0.5)
        out[i:i + len(x), 0] += x * pan_l
        out[i:i + len(x), 1] += x * pan_r

    # Subtle turn dynamics (restrained rise/boom so they support without startling)
    for p, kind in sorted(kinds.items()):
        if not 2 < p <= len(spans):
            continue
        a, b, quiet = starts[p - 1], last[p - 1], last[p - 2]
        if kind == "반전":
            pts += [(quiet - 6, 1.0), (quiet - 0.1, 1.45), (quiet + 0.05, 0.12), (a - 0.05, 0.12), (a + 0.8, 1.3), (b, 1.2), (b + 6, 1.0)]
            put(sfx.one("rise"), quiet - 2.8, GAIN_RISE, 0)
            put(sfx.one("boom"), a - 0.12, GAIN_BOOM, 0)
        elif kind == "위험":
            pts += [(a - 2, 1.0), (a + 2, 1.3), (b, 1.3), (b + 5, 1.0)]
        elif kind == "상실":
            pts += [(a - 2, 1.0), (a + 1, 0.6), (b, 0.6), (b + 4, 1.0)]

    left = right = None
    room_at = []
    for par, words, act in rows:
        kind = act.split()[0]
        if kind == "room":
            room_at.append((par, act.split()[1]))
        elif kind == "bed":
            pass
        elif kind == "pause":
            s, _ = _find(cues, spans, par, words)
            before = max([c[1] for c in cues if c[1] <= s + 0.01] or [0])
            pts += [(before - 0.5, 1.0), (before + 0.05, 0.16), (s - 0.05, 0.16), (s + 1.5, 1.0)]
        elif kind in VOCAL_MODES:
            s, e = _find(cues, spans, par, words)
            j = next(k for k, c in enumerate(cues) if c[1] > s + 0.001)
            while j and cues[j][0] > starts[par - 1] + 0.01 and not re.search(r"[.!?]$", cues[j - 1][2]):
                j -= 1
            s = cues[j][0]
            e = min([c[1] for c in cues if c[1] >= e - 0.01 and re.search(r"[.!?]$", c[2])] or [e])
            i_idx, j_idx = max(0, int((s - 0.02) * SR)), min(n, int((e + 0.05) * SR))
            whole = " ".join(c[2] for c in cues if s - 0.01 <= c[0] < e)
            said = re.search(r"\b(?:said|says|announced|repeated|radioed|crackled|whispered|replied)\b[:,]?\s+", whole)
            if said and said.end() < 0.65 * len(whole):
                i_idx = max(0, int((s + (e - s) * said.end() / len(whole)) * SR))
            voice[i_idx:j_idx] = process_voice(voice[i_idx:j_idx], kind, rng)
        else:
            names, alone, side, mult = effects(act)
            s, e = _find(cues, spans, par, words)
            x = render_effect(names)
            if alone:
                e = min([c[1] for c in cues if c[1] >= e - 0.01 and re.search(r"[.!?]$", c[2])] or [e]) + 0.12
            if side is None:
                side = 0 if alone else float(rng.uniform(-0.38, 0.38))
            base_gain = GAIN_ALONE if alone else GAIN_UNDER
            put(x, e - (0 if alone else 0.04), base_gain * mult, side)
            if names[0][0] == "ears":
                t_arr = np.arange(n) / SR
                dull = np.clip(np.minimum((t_arr - e) / 0.3, (e + 8 - t_arr) / 3.5), 0, 1).astype(np.float32)
                low = sosfiltfilt(butter(3, 420, "low", fs=SR, output="sos"), voice).astype(np.float32) * 0.55
                one = voice * (1 - dull) + low * dull
                left, right = (one, voice.copy()) if side <= 0 else (voice.copy(), one)
                pts += [(e, 1.0), (e + 0.1, 0.35), (e + 4.5, 0.55), (e + 8.0, 1.0)]

    bed *= _ramp(n, [(min(max(t, 0), end), v) for t, v in pts])[:, None]

    room_at.sort()
    for i, (p, name) in enumerate(room_at):
        if name == "none":
            continue
        a = starts[p - 1] - 1.5
        b = starts[room_at[i + 1][0] - 1] + 1.5 if i + 1 < len(room_at) else end
        x, y = int(max(0, a) * SR), min(n, int(b * SR))
        if y <= x:
            continue
        loop = sfx.bed(name, y - x + 11 * SR)
        fade = np.minimum(1, np.minimum(np.arange(y - x), np.arange(y - x)[::-1]) / (3 * SR)).astype(np.float32)
        out[x:y] += np.stack([loop[:y - x], loop[11 * SR:11 * SR + y - x]], 1) * (fade * GAIN_ROOM)[:, None]

    mixed = np.stack([voice if left is None else left, voice if right is None else right], 1) + bed + out
    # Soft safety ceiling so layered cues never clip harshly
    return np.tanh(mixed * 0.95) / 0.95


def candidates(paras):
    """Places where the words may be worth a restrained effect; choose sparingly (12-22 per 40 min video)."""
    pat = re.compile(
        r"\b(knock\w*|door|gate|hatch|lock\w*|bolt\w*|latch|slam\w*|bang\w*|thud\w*|footstep\w*|steps|boots|"
        r"rain\w*|thunder\w*|wind|bell\w*|chime\w*|siren\w*|alarm\w*|drip\w*|splash\w*|shot|fired|scream\w*|"
        r"crack\w*|static|whisper\w*|hum\w*|engine\w*|recording|loudspeaker|speaker|intercom|radio|tape|telephone|phone|"
        r"click\w*|switch\w*|heart|breath\w*|rumbl\w*|boom\w*|horn|water|train|lift|elevator|organ|ears?)\b",
        re.I,
    )
    for n, p in enumerate(paras, 1):
        hits, last = [], -99
        for m in pat.finditer(p):
            if m.start() - last > 45:
                hits.append(p[max(0, m.start() - 38):m.end() + 34].strip())
                last = m.start()
        if hits:
            print(n, "~ " + " ~ ".join(hits))


if __name__ == "__main__":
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
