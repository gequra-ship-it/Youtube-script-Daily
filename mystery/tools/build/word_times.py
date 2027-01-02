"""When every word of the narration is spoken, from the sound itself: the recogniser of the voice check is told the sentence and says where each word lies in it.

  words_of(paras, voice, spans, cues, sr, models, device)   [[[word, from, to], ...] for each paragraph], the words as the script writes them, seconds of the narration
Without the recogniser the words share the time of their sentence by their letters (render.py says so): the sentences themselves are always exact.
Runs its second half, main(), in the recogniser's own Python:   word_times.py <faster-whisper folder> <cpu|cuda> <in.npz> <out.json>"""
import json
import os
import subprocess
import sys

import numpy as np

TOOLS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RATE = 16000


def sentence_spans(paras, spans, cues, split):
    """[(paragraph from 0, sentence, from, to)]: the caption lines are cut from the sentences, in order"""
    out, at = [], 0
    for p, par in enumerate(paras):
        for sentence in split(par):
            first, text = at, ""
            want = " ".join(sentence.split())
            while len(text) < len(want) and at < len(cues):
                text = f"{text} {cues[at][2]}".strip()
                at += 1
            if text != want:
                raise SystemExit(f"word_times: the captions of paragraph {p + 1} are not its sentences: '{text[:60]}' for '{want[:60]}'")
            out.append((p, want, float(cues[first][0]), float(cues[at - 1][1])))
    return out


def loud(x, sr):
    """(from, to) in seconds: the part of a sentence in which something is heard"""
    step = sr // 100
    e = np.sqrt(np.mean(x[:len(x) // step * step].reshape(-1, step) ** 2, 1)) if len(x) >= step else np.zeros(1)
    on = np.flatnonzero(e > max(1e-4, e.max() * 0.02))
    return (float(on[0]) / 100, (on[-1] + 1) / 100) if len(on) else (0.0, len(x) / sr)


def by_letters(words, lo, hi):
    size = np.cumsum([0] + [len(w) + 1 for w in words])
    return [[w, float(lo + (hi - lo) * a / size[-1]), float(lo + (hi - lo) * (b - 1) / size[-1])] for w, a, b in zip(words, size, size[1:])]


def words_of(paras, voice, spans, cues, sr, models, device, split):
    """-> (words of each paragraph, how: 'heard' or 'shared')"""
    from scipy.signal import resample_poly
    import store
    said, home = sentence_spans(paras, spans, cues, split), os.path.join(models, "asr")
    python = next((p for p in (os.path.join(home, "venv", *q) for q in (("Scripts", "python.exe"), ("bin", "python"))) if os.path.exists(p)), None)
    takes = [np.asarray(voice[int(a * sr):int(b * sr)], np.float32) for _, _, a, b in said]
    edge, found = [loud(x, sr) for x in takes], None
    if python and os.path.isdir(os.path.join(home, "small.en")):
        base = os.path.join(store.tmp(), f"words_{os.getpid()}")
        os.makedirs(os.path.dirname(base), exist_ok=True)
        try:
            np.savez(base + ".npz", text=np.array([s for _, s, _, _ in said]), n=np.array([len(resample_poly(x, 2, 3)) for x in takes]),
                     x=np.concatenate([resample_poly(x, 2, 3).astype(np.float32) for x in takes]))
            done = subprocess.run([python, os.path.abspath(__file__), os.path.join(home, "small.en"), device, base + ".npz", base + ".json"], capture_output=True, text=True, encoding="utf-8", errors="replace")
            if done.returncode == 0:
                with open(base + ".json", encoding="utf-8") as f:
                    found = json.load(f)
            else:
                print(f"::warning::word_times: the recogniser stopped, the words share the time of their sentence: {done.stderr.strip()[-300:]}", flush=True)
        finally:
            for end in (".npz", ".json"):
                if os.path.exists(base + end):
                    os.remove(base + end)
    out = [[] for _ in paras]
    for i, (p, sentence, a, _) in enumerate(said):
        words, (lo, hi) = sentence.split(), edge[i]
        got = found and found[i]
        if got and len(got) == len(words):
            t, row = lo, []
            for n, (x, y) in enumerate(got):  # inside what is heard, one after the other
                x = lo if n == 0 else min(max(x, t), hi)
                t = hi if n == len(got) - 1 else min(max(y, x), hi)
                row.append([words[n], float(x), float(t)])
        else:
            row = by_letters(words, lo, hi)
        out[p] += [[w, round(a + x, 3), round(a + y, 3)] for w, x, y in row]
    for p, par in enumerate(paras):
        if [w for w, _, _ in out[p]] != par.split():
            raise SystemExit(f"word_times: paragraph {p + 1} has other words than its sentences")
    return out, "heard" if found else "shared"


def main():
    """for every sentence [[from, to] of every word] in seconds of the sentence, null where the model gave nothing"""
    sys.path.insert(0, os.path.join(TOOLS, "check"))
    import asr_worker
    folder, device, src, dst = sys.argv[1:]
    if device == "cuda":
        asr_worker.nvidia()
    w = asr_worker.load(folder, device)
    from faster_whisper.audio import pad_or_trim
    from faster_whisper.tokenizer import Tokenizer
    tok = Tokenizer(w.hf_tokenizer, w.model.is_multilingual, task="transcribe", language="en")
    q, out, at = np.load(src), [], 0
    sound = q["x"]
    for text, n in zip(q["text"].tolist(), q["n"].tolist()):
        x, at = sound[at:at + n], at + n
        f = w.feature_extractor(x)
        ids = tok.encode(" " + text)
        r = w.model.align(w.encode(pad_or_trim(f)), tok.sot_sequence, [ids], [min(f.shape[-1], 3000)], median_filter_width=7)[0]
        parts, tokens = tok.split_to_word_tokens(ids + [tok.eot])
        edge = np.cumsum([0] + [len(t) for t in tokens])
        ti, fr = np.array([a for a, _ in r.alignments]), np.array([b for _, b in r.alignments])
        jump = fr[np.concatenate([[True], np.diff(ti) > 0])] / 50  # when each token begins
        if n > 30 * RATE or len(jump) < edge[-2] + 1:
            out.append(None)
            continue
        # the model cuts off the punctuation: its pieces are laid over the words of the script letter by letter
        ends, size = [], 0
        for part in parts[:-1]:
            size += len("".join(part.split()))
            ends.append(size)
        words, row, i, size = text.split(), [], 0, 0
        for word in words:
            first = i
            size += len(word)
            while i < len(ends) and ends[i] < size:
                i += 1
            last = min(i, len(ends) - 1)
            # (a stop or a comma after the word lasts as long as the pause: the word ends before it)
            spoken = next((k for k in range(last, first - 1, -1) if any(c.isalnum() for c in parts[k])), last)
            row.append([float(jump[edge[min(first, len(ends) - 1)]]), float(jump[edge[spoken + 1]])])
            if i < len(ends) and ends[i] == size:
                i += 1
        out.append(row)
    with open(dst, "w", encoding="utf-8") as f:
        json.dump(out, f)


if __name__ == "__main__":
    main()
