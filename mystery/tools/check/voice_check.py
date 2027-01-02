"""Listens to a narration sentence by sentence and names the sentences that must be spoken again. Works for any voice.

usage: python tools/check/voice_check.py <voice.wav> <sentences.json> [--json report.json] [--asr <model>] [--warn]
  sentences.json  [{"text": "...", "start": 1.5, "end": 3.9}, ...]   seconds in the wav; "text" in the original spelling
  exit code       0 fine, 1 sentences to speak again, 2 bad input
  --asr           also compares word for word: a faster-whisper model FOLDER, or a whisper.cpp ggml-*.bin FILE. Nothing is ever downloaded

inside the renderer:
  takes = [(sentence, audio), ...]
  takes, report = voice_check.guard(takes, voice_check.kokoro_maker(k, VOICE, SPEED))     # speaks the bad ones again, keeps the best take

AGAIN (speak it again): length, silence, repeat, clip, click, dc, hiss, loud, pitch, buzz, cut, empty, words
WARN  (listen once):     flat, tune (neighbours with the same melody), breath (long sentence without a pause),
                         heard (a word that sounds like another one in every take: the recogniser's ear or ours, a person decides)"""
import argparse
import atexit
import difflib
import functools
import importlib.util
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import say  # noqa: E402
import store  # noqa: E402
import tts_text  # noqa: E402

WARN_ONLY = {"flat", "tune", "breath", "heard"}
# seconds = weights x (1, vowels, long vowels, stresses, consonants, commas); fitted on 261 sentences of bm_george at 0.85.
# Another voice or speed only needs one factor, which is the median of the file itself.
WEIGHTS = np.array([.4584, .1082, .0404, .0978, .06, .0473])
LIMIT = dict(gap=.85, gap_plain=.45, repeat=.91, loud=6., pitch=5., floor=-40., dc=.01, edge=.02, cut=-26., click=10., corr=.94)


def expected(text):
    p = say.phonemes(text)
    count = lambda pat: len(re.findall(pat, p))  # noqa: E731
    return float(np.dot(WEIGHTS, [1, count(r"[aɑɒɔəɛɜɪiʊuʌAIQWYeoæᵊ]"), count("ː|[AIQWY]"), count("[ˈˌ]"), count(r"[bdfhjklmnpstvwzðŋɡɹʃʒʤʧθ]"), count("[,;:]")]))


# ---------- measurements ----------
def frames(x, size, hop):
    if len(x) < size:
        x = np.pad(x, (0, size - len(x)))
    return np.lib.stride_tricks.sliding_window_view(x, size)[::hop]


def levels(x, sr):
    f = frames(x, sr // 100, sr // 100)
    return 10 * np.log10((f.astype(np.float64) ** 2).mean(1) + 1e-12)


def pitch(x, sr):
    """Hz for every 10 ms, nan where there is no voice"""
    q = max(1, sr // 8000)
    if q > 1:
        x = np.convolve(x, np.ones(q) / q, "same")[::q]
        sr //= q
    f = frames(np.pad(x, (sr // 50, sr // 50)), sr // 25, sr // 100) * np.hanning(sr // 25)
    n = 1 << int(math.ceil(math.log2(2 * f.shape[1])))
    ac = np.fft.irfft(np.abs(np.fft.rfft(f, n)) ** 2)[:, :sr // 55]
    w = np.fft.irfft(np.abs(np.fft.rfft(np.hanning(sr // 25), n)) ** 2)[:sr // 55]
    ac = ac / (ac[:, :1] + 1e-9) / (w / w[0])
    lo = sr // 400
    best = ac[:, lo:].argmax(1) + lo
    val = ac[np.arange(len(ac)), best]
    for div in (2, 3):  # a half or a third of the lag that is nearly as good is the real one
        b = np.maximum(best // div, lo)
        v = np.stack([ac[np.arange(len(ac)), np.clip(b + d, lo, ac.shape[1] - 1)] for d in (-1, 0, 1)]).max(0)
        best, val = np.where((best // div >= lo) & (v > .9 * val), b, best), np.where(v > .9 * val, v, val)
    lv = 10 * np.log10((f ** 2).mean(1) + 1e-12)
    out = sr / best.astype(float)
    out[(val < .55) | (lv < np.percentile(lv, 95) - 30)] = np.nan
    return out


_bank = {}


def mel(x, sr, bands=32):
    size = sr // 40
    if sr not in _bank:
        hz = np.linspace(0, sr / 2, size // 2 + 1)
        m = np.linspace(2595 * np.log10(1 + 100 / 700), 2595 * np.log10(1 + 7000 / 700), bands + 2)
        e = 700 * (10 ** (m / 2595) - 1)
        _bank[sr] = np.maximum(0, np.minimum((hz - e[:-2, None]) / (e[1:-1] - e[:-2])[:, None], (e[2:, None] - hz) / (e[2:] - e[1:-1])[:, None]))
    return 10 * np.log10(np.abs(np.fft.rfft(frames(x, size, sr // 100) * np.hanning(size))) ** 2 @ _bank[sr].T + 1e-7)


def longest(mask):
    best = run = end = 0
    for i, v in enumerate(mask):
        run = run + 1 if v else 0
        if run > best:
            best, end = run, i
    return best, end - best + 1


def echo(m, loud, window=28):
    """How alike the best two different moments of the sentence are, by the shape of the spectrum: 1.0 is the same sound twice
    -> (likeness, first second, second second). Clean speech stays under .91, a stutter or a doubled phrase is over it."""
    n = min(len(m), len(loud))
    x, on = m[:n] - m[:n].mean(1, keepdims=True), loud[:n].astype(float)
    if on.sum() < window:
        return 0., 0., 0.
    x = x - x[loud[:n]].mean(0)
    x = x / (np.linalg.norm(x, axis=1, keepdims=True) + 1e-6) * on[:, None]
    best = (0., 0., 0.)
    for lag in range(window, min(n - window, 400)):
        c = np.concatenate([[0], np.cumsum((x[:-lag] * x[lag:]).sum(1))])
        both = np.concatenate([[0], np.cumsum(on[:-lag] * on[lag:])])
        r = (c[window:] - c[:-window]) / window * (both[window:] - both[:-window] > .8 * window)
        i = int(r.argmax())
        if r[i] > best[0]:
            best = (float(r[i]), i / 100, (i + lag) / 100)
    return best


def says_twice(text):
    w = re.findall(r"[a-z]+", say.spoken(text).lower())
    return any(len(a) > 2 and a[:4] == b[:4] for i, a in enumerate(w) for b in w[i + 1:i + 12])


def measure(text, x, sr):
    """Everything that can be known about one sentence by itself"""
    x = np.asarray(x, np.float32)
    m = {"sec": len(x) / sr}
    if len(x) < sr // 10 or np.abs(x).max() < 1e-3:
        return {**m, "empty": True}
    lv = levels(x, sr)
    top = np.percentile(lv, 90)
    rel = lv - top
    talk = np.flatnonzero(rel > -38)
    a, b = talk[0], talk[-1] + 1
    m["talk"] = (b - a) / 100
    m["level"] = 10 * math.log10(np.mean(10 ** (lv[rel > -20] / 10)))
    gap, at = longest(rel[a:b] < -38)
    m["gap"], m["gap_at"] = gap / 100, (a + at) / 100
    peak = np.abs(x).max()
    flat = np.abs(x) >= peak * .995
    m["clip"] = longest(flat)[0] if peak > .08 else 0
    step = sr // 1000
    d = np.abs(np.diff(x, 4))
    d = d[:len(d) // step * step].reshape(-1, step).max(1)
    near = np.median(np.lib.stride_tricks.sliding_window_view(np.pad(d, 4, mode="edge"), 9), 1)
    spike = d / (near + 1.6e-3)
    m["click"], m["click_at"] = float(spike.max()), int(spike.argmax()) / 1000
    zero, at = longest(np.abs(x[a * (sr // 100):b * (sr // 100)]) < 1e-6)  # samples lost in the middle of a sound
    k = a + at // (sr // 100)
    m["hole"] = zero * 1000 / sr if zero < sr // 20 and max(rel[max(0, k - 2):k + 1].max(), -99) > -22 and rel[k:k + 7].max() > -22 else 0.
    m["edge"] = float(max(abs(x[0]), abs(x[-1])))
    m["dc"] = float(abs(x.mean()))
    m["floor"] = float(np.percentile(rel, 3))
    quiet = rel < np.percentile(rel, 6) + .5
    m["hiss"] = float(np.median(rel[quiet])) if quiet.any() else -99.
    m["cut"] = float(rel[-2:].max())
    # a tail that neither speaks nor fades
    end = lv[max(0, len(lv) - 45):]
    m["buzz"] = 0.
    run = 0
    for i in range(len(end) - 1, 0, -1):
        if abs(end[i] - end[max(0, i - 3)]) < 1.2 and -42 < end[i] - top < -6:
            run += 1
            m["buzz"] = max(m["buzz"], run / 100)
        else:
            run = 0
    f0 = pitch(x, sr)
    ok = f0[~np.isnan(f0)]
    st = 12 * np.log2(ok / 100) if len(ok) else np.zeros(1)
    m["pitch"], m["spread"] = float(np.median(st)), float(np.percentile(st, 90) - np.percentile(st, 10))
    # a stretch of voice far from the sentence's own pitch
    away = np.zeros(len(f0), bool)
    away[~np.isnan(f0)] = np.abs(st - np.median(st)) > 11
    m["break"] = longest(away)[0] / 100
    good = np.flatnonzero(~np.isnan(f0))
    m["tune"] = np.interp(np.linspace(good[0], good[-1], 24), good, st).tolist() if len(good) > 20 else None
    m["echo"], m["echo_a"], m["echo_b"] = echo(mel(x, sr), rel > -30)
    return m


# ---------- judgement ----------
def reference(measures, want):
    """What is normal for this voice: taken from the take itself, so that no voice needs its own numbers"""
    ok = [i for i, m in enumerate(measures) if "empty" not in m]
    med = lambda k: float(np.median([measures[i][k] for i in ok])) if ok else 0.  # noqa: E731
    pace = float(np.median([measures[i]["sec"] / want[i] for i in ok])) if ok else 1.
    off = [abs(measures[i]["sec"] / want[i] / pace - 1) for i in ok]
    return {"loose": max(1., float(np.percentile(off, 90)) / .09) if ok else 1., "pace": pace, "level": med("level"), "pitch": med("pitch"), "hiss": med("hiss"), "break": med("break"), "click": med("click")}


def judge(text, m, want, ref):
    """[(kind, what is wrong)] for one sentence"""
    if "empty" in m:
        return [("empty", "no sound")]
    out, L = [], LIMIT
    pace = m["sec"] / want / ref["pace"]
    slack = min(.26, .08 + .34 / want) * ref["loose"]  # a short sentence varies more
    if pace < 1 - slack:
        out.append(("length", f"{pace:.0%} of the expected length: words are missing"))
    if pace > 1 + slack:
        out.append(("length", f"{pace:.0%} of the expected length: something is said twice, or added"))
    inner = re.search(r"[,;:.!?]\s", text)
    if m["gap"] > (L["gap"] if inner else L["gap_plain"]):
        out.append(("silence", f"{m['gap']:.2f} s of silence at {m['gap_at']:.1f} s"))
    if m["sec"] - m["talk"] > .8:
        out.append(("silence", f"{m['sec'] - m['talk']:.2f} s of silence around the words"))
    if m["echo"] > L["repeat"] and not says_twice(text):
        out.append(("repeat", f"the sound at {m['echo_a']:.1f} s comes again at {m['echo_b']:.1f} s"))
    if m["clip"] >= 4:
        out.append(("clip", f"{m['clip']} samples stuck at the peak"))
    if m["click"] > max(L["click"], 1.75 * ref["click"]):
        out.append(("click", f"a click at {m['click_at']:.2f} s"))
    if m["hole"] > 2.5:
        out.append(("click", f"{m['hole']:.0f} ms of sound are missing"))
    if m["edge"] > L["edge"]:
        out.append(("click", "starts or stops in the middle of a wave"))
    if m["dc"] > L["dc"]:
        out.append(("dc", f"the wave sits {m['dc']:.3f} off the middle"))
    if m["hiss"] > max(L["floor"], ref["hiss"] + 8) and m["sec"] > 1.2:
        out.append(("hiss", f"noise only {-m['hiss']:.0f} dB under the voice"))
    if abs(m["level"] - ref["level"]) > L["loud"]:
        out.append(("loud", f"{m['level'] - ref['level']:+.0f} dB against the rest"))
    if abs(m["pitch"] - ref["pitch"]) > L["pitch"]:
        out.append(("pitch", f"{m['pitch'] - ref['pitch']:+.0f} half tones against the rest"))
    if m["break"] > max(.22, 2.5 * ref["break"]):
        out.append(("pitch", f"the voice breaks for {m['break']:.2f} s"))
    if m["buzz"] >= .16:
        out.append(("buzz", f"a steady tone of {m['buzz']:.2f} s at the end"))
    if m["cut"] > L["cut"]:
        out.append(("cut", "the last sound is cut off"))
    words = len(text.split())
    if m["spread"] < 1.6 and words >= 6:
        out.append(("flat", f"melody of only {m['spread']:.1f} half tones"))
    if words >= 28 and m["gap"] < .05:
        out.append(("breath", f"{words} words without a pause"))
    return out


def same_tune(a, b):
    if not a.get("tune") or not b.get("tune") or not .75 < a["sec"] / b["sec"] < 1.33:
        return 0.
    x, y = np.array(a["tune"]), np.array(b["tune"])
    if x.std() < .3 or y.std() < .3 or np.abs((x - x.mean()) - (y - y.mean())).mean() > 1.:
        return 0.
    return float(np.corrcoef(x, y)[0, 1])


def check(takes, sr=24000, asr=None, ref=None):
    """takes: [(sentence, audio)] -> report {"again": [...], "warn": [...], "ref": ..., "measures": [...]}"""
    want = [expected(t) for t, _ in takes]
    ms = [measure(t, x, sr) for t, x in takes]
    ref = ref or reference(ms, want)
    found = [judge(t, m, w, ref) for (t, _), m, w in zip(takes, ms, want)]
    for i in range(2, len(ms)):  # three in a row with one melody is what people hear as a machine
        if same_tune(ms[i - 2], ms[i - 1]) > LIMIT["corr"] and same_tune(ms[i - 1], ms[i]) > LIMIT["corr"]:
            found[i].append(("tune", "third sentence in a row with the same melody"))
    if ref["hiss"] > LIMIT["floor"] - 10:
        print(f"voice_check: the whole voice has noise {-ref['hiss']:.0f} dB under it; speaking again will not help")
    if asr:
        for (t, x), f in zip(takes, found):
            add_words(f, misheard(t, asr(np.asarray(x, np.float32), sr, t)))
    row = lambda i, keep: {"n": i, "text": takes[i][0], "why": [f"{k}: {w}" for k, w in found[i] if (k in WARN_ONLY) != keep]}  # noqa: E731
    return {"sentences": len(takes), "ref": ref, "measures": ms,
            "again": [row(i, True) for i, f in enumerate(found) if any(k not in WARN_ONLY for k, _ in f)],
            "warn": [row(i, False) for i, f in enumerate(found) if any(k in WARN_ONLY for k, _ in f)]}


# ---------- word for word, when a speech recogniser is present ----------
def _worker(model, device):
    """faster-whisper in its own Python (asr_worker.py beside this file)"""
    from scipy.signal import resample_poly
    python = next((p for p in (os.path.join(os.path.dirname(os.path.abspath(model)), "venv", *q) for q in (("Scripts", "python.exe"), ("bin", "python"))) if os.path.exists(p)), None)
    if not python:
        if not importlib.util.find_spec("faster_whisper"):
            raise OSError(f"no Python with faster-whisper: wanted a venv beside {model}")
        python = sys.executable
    p = subprocess.Popen([python, os.path.join(os.path.dirname(os.path.abspath(__file__)), "asr_worker.py"), model, device], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    atexit.register(p.kill)
    first = p.stdout.readline()
    if not first:
        raise OSError("the speech recogniser did not start")

    def hear(x, sr, text=""):
        g = math.gcd(sr, 16000)
        y = resample_poly(np.asarray(x, np.float32), 16000 // g, sr // g).astype("<f4") if sr != 16000 else np.asarray(x, "<f4")
        p.stdin.write(json.dumps({"n": len(y), "text": say.spoken(text) if text else ""}).encode() + b"\n" + y.tobytes())
        p.stdin.flush()
        line = p.stdout.readline()
        if not line:
            raise RuntimeError("the speech recogniser stopped")
        return json.loads(line)
    hear.device = json.loads(first)["ready"]
    hear.close = p.kill
    return hear


ASR_HOME = os.path.join(store.models(), "asr")  # small.en/ and the venv that runs it


def listener(model=None, device="cuda"):
    """A function (audio, sr, sentence) -> what the recogniser made of it, for misheard().
    model: a faster-whisper folder (default: small.en on the D drive) or a whisper.cpp .bin file, both already on disk."""
    model = model or os.path.join(ASR_HOME, "small.en")
    if not os.path.exists(model):
        raise OSError(f"no speech model at {model}; nothing is downloaded from here")
    if os.path.isdir(model):
        return _worker(model, device)
    exe = os.environ.get("WHISPER_CLI") or shutil.which("whisper-cli")
    if not exe:
        raise OSError("this model needs whisper-cli (whisper.cpp); put its path into WHISPER_CLI")

    def hear(x, sr, text=""):
        import soundfile as sf
        from scipy.signal import resample_poly
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "a.wav")
            sf.write(p, resample_poly(x, 2, 3) if sr == 24000 else x, 16000, subtype="PCM_16")
            r = subprocess.run([exe, "-m", model, "-f", p, "-l", "en", "-nt", "-np"], capture_output=True, text=True, encoding="utf-8")
            return " ".join(r.stdout.split())
    return hear


NO = re.compile(r"n't$|^(?:no|not|never|none|nobody|nothing|nor)$")


def compare(text, heard, sure=()):  # heard may also be the whole reply of listener()
    """[(expected, heard)] where the two differ for the ear: spelling, homophones and close names count as the same.
    sure: [[word, probability], ...] of the recogniser; with it a word that only sounds close (back / black, had / has) is found too"""
    if isinstance(heard, dict):
        heard, sure = heard["heard"], heard["sure"]

    def split(t):
        return re.findall(r"[a-z']+", say.spoken(t).lower().replace("-", " "))
    a = split(text)
    clock = [heard, re.sub(r"\b(\d{1,2})\.(\d\d)\b", r"\1:\2", heard), re.sub(r"\b(\d{1,2}?)([0-5]\d)\b", r"\1:\2", heard),
             re.sub(r"\d{2,}", lambda m: " ".join(m[0]), heard)]  # two fourteen is written 2:14, 2.14 or 214; SS-114 is one one four
    b = max(map(split, clock), key=lambda q: difflib.SequenceMatcher(None, a, q, autojunk=False).ratio())
    fit = [(w, p) for word, p in sure for w in re.findall(r"[a-z']+", word.lower())]
    fit = [p for _, p in fit] if [w for w, _ in fit] == a else None
    known, written = _known(), set(re.findall(r"[A-Za-z']+", text.replace("’", "'")))
    sound = lambda ws: re.sub(r"[ˈˌː ]", "", "".join(say.ipa([" ".join(ws)])))  # noqa: E731
    out = []
    for tag, i, j, k, n in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == "equal":
            continue
        if {*a[i:j]} | {*b[k:n]} == {"a", "one"} and j - i == n - k == 1 and a[j:j + 1] and re.match(r"(?:hundred|thousand|million|billion|dozen)$", a[j]):  # a hundred is written 100 and read back as one hundred
            continue
        x, y = sound(a[i:j]) if j > i else "", sound(b[k:n]) if n > k else ""
        like = difflib.SequenceMatcher(None, x, y, autojunk=False).ratio() if x and y else 0
        if like >= .66:
            plain = [q for q in range(i, j) if a[q] in known and a[q] in written]  # a name is never written the way it was respelled
            if x == y or not (sum(bool(NO.search(w)) for w in a[i:j]) != sum(bool(NO.search(w)) for w in b[k:n]) or fit and any(fit[q] < .035 for q in plain)):
                continue
        elif fit and not y and min(fit[i:j]) > .05:  # left out in writing, but the sound has it (a word that is not there gets under .02)
            continue
        elif {*a[i:j], *b[k:n]} <= {"a", "the", "an", "and", "of"}:  # recognisers drop these themselves
            continue
        out.append((" ".join(a[i:j]), " ".join(b[k:n])))
    return out


@functools.lru_cache(1)
def _known():
    with open(tts_text.WORDS_FILE, encoding="utf-8") as f:
        return {w.lower() for w in f.read().split()}


def misheard(text, reply):
    """reply: what listener() gave back for this sentence -> [(expected, heard)]"""
    if isinstance(reply, str):
        return compare(text, reply)
    words = [re.sub(r"[^a-z']", "", w) for w in say.spoken(text).lower().split()]
    twice, written = [], set(re.findall(r"[a-z']+", text.replace("’", "'").lower()))
    for i, what, p in sorted(reply["twice"], key=lambda q: -q[2]):
        run = [re.sub(r"[^a-z']", "", w) for w in what.lower().split()]
        after = words[i + 1:i + 1 + len(run)]
        if p < -4.5 or twice or after[:1] == run[:1] or not {*run} <= written:  # the sentence itself may double a word (had had); respelled ones (eh I for AI) fit nowhere well
            continue
        if after and (after[0] not in _known() or after[0][:2] == run[0][:2] and p < -2):  # or go on with a like sound: her Hefa, that there
            continue
        twice.append(" ".join(run))
    found = compare(text, reply["heard"], reply["sure"])
    return found + [(w, f"{w} {w}") for w in twice if not any(w in b for _, b in found)]


def add_words(faults, wrong):
    """puts what the recogniser found into the faults of a sentence, in place"""
    if wrong:
        faults.append(("words", "; ".join(f"'{a or '-'}' heard as '{b or '-'}'" for a, b in wrong[:6])))
    elif not any(k == "length" for k, _ in faults):  # every word once and in order: two alike sounds are the sentence itself (didn't even / sound sad)
        faults[:] = [q for q in faults if q[0] != "repeat"]


def alike(a, b):
    """do two pieces of text nearly sound the same? quarry / query"""
    x, y = (re.sub(r"[ˈˌː ]", "", say.ipa([w])[0]) if w else "" for w in (a, b))
    return bool(x and y) and difflib.SequenceMatcher(None, x, y, autojunk=False).ratio() >= .5


# ---------- speaking again ----------
def halves(text):
    """[first part, second part] at the pause nearest the middle, or None"""
    spots = [m.end() for m in re.finditer(r"[,;:](?=\s)", text)] or [m.start() for m in re.finditer(r"\s(?=(?:and|but|because|when|who|that|which|with)\b)", text)]
    spots = [s for s in spots if len(text[:s].split()) > 2 and len(text[s:].split()) > 2]
    if not spots:
        return None
    s = min(spots, key=lambda s: abs(s - len(text) / 2))
    return [text[:s].strip(), text[s:].strip()]


def kokoro_maker(k, voice, speed, exact=True):
    """make(text, factor, variant) for guard(): variant 0 exact phonemes, variant 1 respelled text"""
    def make(text, factor=1., variant=0):
        if exact and not variant:
            return k.create(say.phonemes(text), voice=voice, speed=speed * factor, lang="en-gb", is_phonemes=True)[0]
        return k.create(say.spoken(text), voice=voice, speed=speed * factor, lang="en-gb")[0]
    return make


def retake(make, text, ref, sr=24000, asr=None, first=None, tries=6):
    """Speaks one sentence in other ways until nothing is wrong -> (best audio, its faults, how it was made)"""
    want = expected(text)
    plans = [("speed 0.98", lambda: make(text, .98, 0)), ("speed 1.02", lambda: make(text, 1.02, 0)), ("respelled", lambda: make(text, 1., 1)), ("speed 0.95", lambda: make(text, .95, 0))]
    two = halves(text)
    if two:
        plans.insert(2, ("two halves", lambda: np.concatenate([make(two[0], 1., 0), np.zeros(int(.12 * sr), np.float32), make(two[1], 1., 0)])))
    plans.append(("speed 1.05", lambda: make(text, 1.05, 0)))
    best, paces, ears = None, [], []
    for name, go in ([("as it was", lambda: first)] if first is not None else []) + plans[:tries]:
        x = np.asarray(go(), np.float32)
        faults = judge(text, measure(text, x, sr), want, ref)
        if name != "as it was":
            paces.append(len(x) / sr * (float(name[6:]) if name.startswith("speed") else 1))
        if len(paces) > 2 and max(paces) / min(paces) < 1.06 and [k for k, _ in faults] == ["length"]:
            faults = []  # three different ways all take this long: the sentence is like that
        if asr:
            wrong = misheard(text, asr(x, sr, text))
            ears.append({w for w, h in wrong if alike(w, h)})
            always = set.intersection(*ears) if len(ears) > 3 else set()
            if wrong and all(w in always for w, _ in wrong):  # spoken four times in different ways, always heard so
                faults.append(("heard", "; ".join(f"'{a}' sounds like '{b}'" for a, b in wrong)))
            else:
                add_words(faults, wrong)
        cost = sum(1 if k in WARN_ONLY else 10 for k, _ in faults)
        if best is None or cost < best[0]:
            best = (cost, x, faults, name)
        if not cost:
            break
    return best[1:]


def guard(takes, make, sr=24000, asr=None, tries=6):
    """Checks all takes, speaks the bad ones again. report["left"] holds what no attempt could repair: the film must not go out with those."""
    takes = list(takes)
    report = check(takes, sr, asr)
    report["left"], report["fixed"] = [], []
    for row in report["again"]:
        text, old = takes[row["n"]]
        x, faults, how = retake(make, text, report["ref"], sr, asr, old, tries)
        takes[row["n"]] = (text, x)
        hard = [f"{k}: {w}" for k, w in faults if k not in WARN_ONLY]
        soft = [f"{k}: {w}" for k, w in faults if k == "heard"]
        if soft:
            report["warn"].append({"n": row["n"], "text": text, "why": soft})
        report["left" if hard else "fixed"].append({"n": row["n"], "text": text, "was": row["why"], "how": how, **({"why": hard} if hard else {})})
    return takes, report


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("wav")
    ap.add_argument("sentences")
    ap.add_argument("--json")
    ap.add_argument("--asr")
    ap.add_argument("--warn", action="store_true", help="also print the warnings")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        import soundfile as sf
        x, sr = sf.read(a.wav, dtype="float32", always_2d=True)
        rows = json.load(open(a.sentences, encoding="utf-8"))
        takes = [(r["text"], x[int(r["start"] * sr):int(r["end"] * sr), 0]) for r in rows]
        asr = listener(a.asr) if a.asr else None
        assert takes and all(len(t[1]) for t in takes), "no sentences, or a time outside the audio"
    except (OSError, ValueError, KeyError, AssertionError, RuntimeError) as e:
        print("voice_check:", e)
        return 2
    rep = check(takes, sr, asr)
    for i in range(1, len(rows)):  # the pause between two sentences
        pause = rows[i]["start"] - rows[i - 1]["end"]
        if pause < .05 or pause > 2.5 and not rows[i].get("hold"):
            rep["warn"].append({"n": i, "text": rows[i]["text"], "why": [f"pause: {pause:.2f} s before this sentence"]})
    for kind in ("again", "warn") if a.warn else ("again",):
        for r in rep[kind]:
            print(f"{kind.upper():5} {r['n']:4} {rows[r['n']]['start']:8.2f}s  {'; '.join(r['why'])}  | {r['text'][:80]}")
    print(f"{rep['sentences']} sentences, {len(rep['again'])} to speak again, {len(rep['warn'])} warnings, pace {rep['ref']['pace']:.2f}" + ("" if a.asr else ", words not compared (no --asr)"))
    if a.json:
        json.dump({k: v for k, v in rep.items() if k != "measures"}, open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return bool(rep["again"])


if __name__ == "__main__":
    sys.exit(main())
