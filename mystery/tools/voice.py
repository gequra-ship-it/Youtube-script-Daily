"""The narrator: which voice, how fast, how long it waits, how it is mastered. render.py and the intro/outro ask here and nowhere else.

  k = voice.load(models)                 the engine, on the GPU when there is one (hold store.gpu() then; MYSTERY_VOICE_ON=cpu keeps it on the processor)
  make = voice.maker(k)                  make(sentence) -> audio at voice.SR; fits voice_check.guard()
  voice.gap(sentences, n, mood)          seconds of silence after sentence n of a paragraph
  voice.master(x)                        the whole narration, last step: cleans the low end, evens the level a little. Same length, no added noise
  voice.key()                            goes into the cache key of the narration

mood: None, or what script_txt calls the beat of the paragraph: 'dread', 'reveal', 'startle', 'relief'. Tense paragraphs are slower and wait longer.
The same text always gives the same sound: what varies, varies by the words, not by chance. It is the same voice for a whole film: the blend is a constant."""
import glob
import hashlib
import inspect
import os
import re
import sys

import numpy as np

import say

SR = 24000
MIX = {"bm_george": 1.}  # Kokoro-82M (Apache-2.0). More names with weights make a blend; measured 2027-01: with bm_lewis .3 no better, .5 clicks
SPEED = .85
NAME = "+".join(f"{v}:{w:g}" for v, w in MIX.items())  # for keys and logs
TENSE = {"dread": .96, "reveal": .95, "startle": .97}
MODEL, VOICES = "kokoro-v1.0.onnx", "voices-v1.0.bin"


def _chance(text, what):
    """0..1, always the same for the same words"""
    return int(hashlib.md5((what + text).encode()).hexdigest()[:8], 16) / 0xffffffff


# ---------- speaking ----------
def _nvidia():
    """the CUDA libraries that pip put into site-packages (Windows does not find them by itself)"""
    if os.name != "nt":
        return
    import site
    for root in dict.fromkeys(site.getsitepackages() + [site.getusersitepackages()]):
        for d in glob.glob(os.path.join(root, "nvidia", "*", "bin")) + glob.glob(os.path.join(root, "nvidia", "*", "bin", "x64")):
            os.add_dll_directory(d)
            os.environ["PATH"] = d + os.pathsep + os.environ.get("PATH", "")


def load(models, gpu=True):
    import onnxruntime as ort
    from kokoro_onnx import Kokoro
    paths = [os.path.join(models, f) for f in (MODEL, VOICES)]
    gone = [p for p in paths if not os.path.exists(p)]
    if gone:
        raise SystemExit(f"missing {gone[0]} (setup_win.ps1 fetches the voice model)")
    o = ort.SessionOptions()
    o.log_severity_level = 3
    if gpu and os.environ.get("MYSTERY_VOICE_ON") != "cpu":
        _nvidia()
        if hasattr(ort, "preload_dlls"):
            try:
                ort.preload_dlls()
            except Exception as e:  # noqa: BLE001
                print(f"[voice] preload_dlls: {e}", file=sys.stderr)
        try:
            return Kokoro.from_session(ort.InferenceSession(paths[0], o, providers=[p for p in ("CUDAExecutionProvider", "CPUExecutionProvider") if p in ort.get_available_providers()]), paths[1])
        except Exception as e:  # noqa: BLE001
            print(f"[voice] no GPU ({e}); using the CPU", file=sys.stderr)
    o.intra_op_num_threads = max(1, (os.cpu_count() or 2) // 2)
    return Kokoro.from_session(ort.InferenceSession(paths[0], o, providers=["CPUExecutionProvider"]), paths[1])


def speed(text, mood=None):
    """A person does not keep one pace: long sentences run a little, short ones are set down"""
    n = len(text.split())
    return SPEED * TENSE.get(mood, 1.) * (.975 + .05 * _chance(text, "pace") + (.02 if n > 16 else -.02 if n < 5 else 0))


def maker(k, moods=None):
    """make(text, factor, variant): variant 0 exact phonemes, 1 respelled words (voice_check.retake tries both). moods: {sentence: mood}"""
    style = sum(w * k.get_voice_style(v) for v, w in MIX.items()).astype(np.float32)

    def make(text, factor=1., variant=0):
        words, exact = (say.spoken(text), False) if variant else (say.phonemes(text), True)
        return np.asarray(k.create(words, voice=style, speed=speed(text, (moods or {}).get(text)) * factor, lang="en-gb", is_phonemes=exact)[0], np.float32)
    return make


# ---------- waiting ----------
def gap(sentences, n, mood=None):
    """Seconds after sentence n of its paragraph. What was said decides: a question hangs, a short blow rings, a list of facts runs on"""
    text = sentences[n]
    words, tense = len(text.split()), 1.3 if mood in TENSE else 1.
    wander = .75 + .5 * _chance(text, "wait")
    if n == len(sentences) - 1:
        return round((.85 + (.2 if words < 6 else 0)) * tense * wander, 3)
    after = sentences[n + 1]
    wait = .26 + .008 * min(words, 20)
    if re.search(r"\?[\"']?$", text):
        wait += .18
    elif words <= 4:
        wait += .12
    if len(after.split()) <= 4:  # room before a short one
        wait += .1
    if re.match(r"(Then|But|And then|So|Now)\b", after):
        wait += .07
    if re.search(r"(\.\.\.|…|[-–—])[\"']?$", text):
        wait += .2
    return round(wait * tense * wander, 3)


# ---------- mastering ----------
def _shelfless(kind, f, db, q):
    """one band of an equaliser (RBJ cookbook) -> second order section"""
    a, w = 10 ** (db / 40), 2 * np.pi * f / SR
    al, c = np.sin(w) / (2 * q), np.cos(w)
    if kind == "bell":
        b, d = [1 + al * a, -2 * c, 1 - al * a], [1 + al / a, -2 * c, 1 - al / a]
    else:  # low cut
        b, d = [(1 + c) / 2, -(1 + c), (1 + c) / 2], [1 + al, -2 * c, 1 - al]
    return np.array(b + d) / d[0]


def master(x):
    """Low cut 65 Hz, a little less box (280 Hz), a little more voice (3 kHz), hard s held back, 2:1 over the speech level. Silence stays silence."""
    from scipy.ndimage import maximum_filter1d, uniform_filter1d
    from scipy.signal import butter, sosfilt, sosfiltfilt
    x = np.asarray(x, np.float64)
    talk = np.abs(x) > 1e-3
    if not talk.any():
        return x.astype(np.float32)
    was = np.sqrt(np.mean(x[talk] ** 2))
    y = sosfilt(np.stack([_shelfless("cut", 65, 0, .71), _shelfless("bell", 280, -1.5, 1.), _shelfless("bell", 3000, 2., .9)]), x)
    # s and sh: only the band over 5 kHz, only when it is louder than usual
    high = sosfiltfilt(butter(2, 5000, "high", fs=SR, output="sos"), y)
    env = np.sqrt(uniform_filter1d(high ** 2, SR // 100) + 1e-12)
    limit = 2.2 * np.sqrt(np.mean(high[talk] ** 2))
    y -= high * uniform_filter1d(1 - np.minimum(1, (limit / env) ** .6), SR // 200)
    # slow 2:1 over the usual level, at most 4 dB
    env = np.sqrt(uniform_filter1d(y ** 2, SR // 20) + 1e-12)
    usual = np.sqrt(np.mean(y[talk] ** 2))
    gain = np.clip((usual / np.maximum(maximum_filter1d(env, SR // 20), usual)) ** .5, .63, 1)
    y *= uniform_filter1d(gain, SR // 8)
    y *= was / np.sqrt(np.mean(y[talk] ** 2))
    return (y * min(1, .89 / np.abs(y).max())).astype(np.float32)


def key():
    return "|".join([repr(sorted(MIX.items())), str(SPEED), inspect.getsource(sys.modules[__name__])])
