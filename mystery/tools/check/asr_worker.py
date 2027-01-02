"""Speech recogniser behind voice_check.listener(). Runs in the recogniser's own Python (venv), so that the system Python needs nothing.

started by voice_check.py:  <venv python> asr_worker.py <faster-whisper model folder> [cpu|cuda]
stdin   one request after the other: a json line {"n": samples, "text": the sentence that should have been said}, then n float32 at 16 kHz
stdout  one json line each: {"heard": "...", "sure": [[word, probability], ...], "twice": [[place, word, log probability], ...], "quiet": probability that nobody speaks}
  heard  what the model writes down without knowing the sentence
  twice  words that fit the sound a second time right after themselves ("of of"): the plain transcript leaves such doubles out
  sure   how well each word of the sentence itself fits the sound (forced reading). A word that was said has nearly 1, a missing one nearly 0"""
import glob
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8", newline="\n")


def nvidia():
    """the CUDA libraries that pip put beside us"""
    for d in glob.glob(os.path.join(sys.prefix, "Lib", "site-packages", "nvidia", "*", "bin")):
        os.add_dll_directory(d)
        os.environ["PATH"] = d + os.pathsep + os.environ["PATH"]


def load(folder, device):
    import numpy as np
    from faster_whisper import WhisperModel
    w = WhisperModel(folder, device=device, compute_type="int8_float16" if device == "cuda" else "int8", cpu_threads=8, local_files_only=True)
    w.encode(w.feature_extractor(np.zeros(16000, np.float32))[:, :3000])  # a missing CUDA library shows only here
    return w


def doubled(w, tok, heard, frames, words, size=24):
    """[(place, what, log probability that it is said once more right there)] for every word and every run of 2 to 4 words.
    Good speech stays under -6, a doubled word is over -4"""
    import ctranslate2
    import numpy as np
    plain = [x.strip(".,;:!?\"") for x in words]
    rows = []
    for i in range(len(words)):
        head = tok.encode(" " + " ".join(words[:i] + [plain[i]]))
        for n in range(1, 5):
            if n <= i + 1:  # of a longer run its first two words are enough
                rows.append((i, " ".join(plain[i + 1 - n:i + 1]), head, tok.encode(" " + " ".join(plain[i + 1 - n:i + 1][:2]))))
    if w.model.device != "cuda":  # 12 rows at once overflow the stack of the processor version
        size = 4
    once = np.array(heard.to_device(ctranslate2.Device.cpu))
    out = []
    for at in range(0, len(rows), size):
        some = rows[at:at + size]
        many = ctranslate2.StorageView.from_array(np.ascontiguousarray(np.repeat(once, len(some), 0)))
        for r, (i, what, head, copy) in zip(w.model.align(many, tok.sot_sequence, [q[2] + q[3] for q in some], [frames] * len(some)), some):
            out.append((i, what, float(np.log(max(1e-9, min(r.text_token_probs[len(head):len(head) + len(copy)]))))))
    return out


def main():
    import numpy as np
    folder, device = sys.argv[1], (sys.argv[2:] or ["cuda"])[0]
    if device == "cuda":
        nvidia()
        try:
            w = load(folder, "cuda")
        except Exception as e:  # noqa: BLE001
            print(f"asr_worker: no GPU ({e}); using the CPU", file=sys.stderr)
            w = load(folder, "cpu")
    else:
        w = load(folder, "cpu")
    from faster_whisper.audio import pad_or_trim
    from faster_whisper.tokenizer import Tokenizer
    tok = Tokenizer(w.hf_tokenizer, w.model.is_multilingual, task="transcribe", language="en")
    print(json.dumps({"ready": w.model.device}), flush=True)
    while line := sys.stdin.buffer.readline():
        q = json.loads(line)
        x = np.frombuffer(sys.stdin.buffer.read(q["n"] * 4), np.float32)
        parts, _ = w.transcribe(x, language="en", beam_size=5, temperature=[0., .4], condition_on_previous_text=False, without_timestamps=True)
        parts = list(parts)
        out = {"heard": " ".join(p.text.strip() for p in parts), "quiet": max([p.no_speech_prob for p in parts] or [1.]), "sure": [], "twice": []}
        if q.get("text"):
            f = w.feature_extractor(x)
            n = min(f.shape[-1], 3000)
            ids = tok.encode(" " + q["text"].strip())
            sound = w.encode(pad_or_trim(f))
            r = w.model.align(sound, tok.sot_sequence, [ids], [n], median_filter_width=7)[0]
            words, spans = tok.split_to_word_tokens(ids + [tok.eot])
            said = q["text"].split()
            out["twice"] = [[i, x, round(p, 1)] for i, x, p in doubled(w, tok, sound, n, said) if p > -9]
            at = 0
            for word, t in zip(words, spans):
                p = r.text_token_probs[at:at + len(t)]
                at += len(t)
                if word.strip() and len(p):
                    out["sure"].append([word.strip(), round(float(min(p)), 3)])
        print(json.dumps(out), flush=True)


if __name__ == "__main__":
    main()
