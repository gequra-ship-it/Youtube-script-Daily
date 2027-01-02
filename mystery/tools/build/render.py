#!/usr/bin/env python3
"""One film of Miya's Exit Interview on the local GPU: narration, chapter pictures, sound, captions, one final encode.

Usage:
  render.py <video dir> [<out.mp4>] [--models DIR] [--voice voice.npz] [--voice-only] [--voice-on cuda|cpu]
            [--height 1080] [--fps 24] [--bgm NAME] [--quality high|med|low]
            [--gpu auto|vulkan|d3d11|hardware|gl|metal|swiftshader] [--allow-software] [--lanes 3]
            [--chapters 0 1 ...] [--force] [--no-intro-outro] [--no-captions]
            [--deliver OUT_DIR] [--preview]

<video dir> holds film.json (chapter list covering paragraphs 1..N once, in order) and the chapter page (index.html + scene.js).
Narration is part 1 of the script in scripts/daily/used/ (or video.json["script"] for samples).

The page of a chapter gets ?ch=N&duration=S&p0=<first paragraph>&pt=<second each paragraph starts, inside the chapter>.
and, where the script has a startle or a reveal, &hits=<paragraph>:<second>,... : the silence the voice leaves, the sound and the picture take that one second.
Cache (tools/store.py: $MYSTERY_CACHE/<slug>): voice_<key>.npz and <chapter>_..._<key>.mp4. The key is a hash of everything the
file was made from, so a changed script, sound or scene is never answered with an old file, and an interrupted render goes on
where it stopped. timing.json there holds the real chapter seconds for contact_sheet.mjs and film_check.mjs, events.json what the
pictures make heard (film_check.mjs --cues), on the clock of the narration, for soundscape.mix(..., events=[...]).
One job at a time on the graphics card: narration, pictures and the last encode each wait for D:\\Mystery-Work\\qa\\gpu.lock (store.gpu) and give it back.
If you hold that lock yourself, start this with MYSTERY_GPU_LOCK=held.
Needs: Node.js 22+, Chrome/Edge (hardware WebGL2), ffmpeg, Python 3 + kokoro-onnx, soundfile, numpy.
"""
import argparse
import contextlib
import functools
import glob
import hashlib
import inspect
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import webbrowser

import numpy as np
import soundfile as sf
from PIL import ImageFont
from scipy.signal import resample_poly

sys.path[:0] = [os.path.dirname(os.path.dirname(os.path.abspath(__file__))), os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "check")]
import bgm  # noqa: E402
import captions as caps  # noqa: E402
import say  # noqa: E402
import script_txt  # noqa: E402
import soundscape  # noqa: E402
import store  # noqa: E402
import voice_check  # noqa: E402
import word_times  # noqa: E402
import voice as narrator  # noqa: E402

VOICE, SPEED, PAUSE, SR = narrator.NAME, narrator.SPEED, 0.75, narrator.SR
FPS = 24
DIP = 0.25  # the dark moment on each side of a chapter join
LEAD, TAIL = 1.5, 4.0
SENT_PAUSE = 0.3
MIX_SR = bgm.SR  # of what soundscape.mix gives back; the narration is SR

captions = caps.captions  # (intro.py and outro.py take it from here)

BUILD_DIR = os.path.dirname(os.path.abspath(__file__))
MYSTERY_ROOT = os.path.dirname(os.path.dirname(BUILD_DIR))
CAPTURE_JS = os.path.join(BUILD_DIR, "capture_pixelcore.mjs")
DELIVER_PY = os.path.join(BUILD_DIR, "deliver.py")
FILM_CHECK_JS = os.path.join(MYSTERY_ROOT, "tools", "check", "film_check.mjs")
WORD_CLOCK_JS = os.path.join(MYSTERY_ROOT, "tools", "build", "word_clock.mjs")
OUTRO = os.path.join(MYSTERY_ROOT, "brand", "outro", "outro")
INTRO = os.path.join(MYSTERY_ROOT, "brand", "intro", "intro")


def caption_font(h):
    """Preserved for intro.py / outro.py compatibility."""
    for f in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
        "C:/Windows/Fonts/georgia.ttf",
        "DejaVuSerif.ttf",
        "Georgia",
    ):
        try:
            return ImageFont.truetype(f, round(h * 0.034))
        except OSError:
            pass
    return ImageFont.load_default(round(h * 0.034))


def digest(*parts):
    """Ten hex digits of everything given: text, numbers, or files as ["path", ...] (line endings do not count)."""
    h = hashlib.sha1()
    for p in parts:
        if isinstance(p, list):
            for f in p:
                h.update(os.path.relpath(f, MYSTERY_ROOT).replace("\\", "/").encode())
                with open(f, "rb") as fh:
                    h.update(fh.read().replace(b"\r\n", b"\n"))
        else:
            h.update(str(p).encode() + b"\0")
    return h.hexdigest()[:10]


def sources(*patterns):
    """files of mystery/ that match, in a fixed order"""
    return sorted(f for p in patterns for f in glob.glob(os.path.join(MYSTERY_ROOT, *p.split("/")), recursive=True) if os.path.isfile(f))


def picture_sources(video):
    """What the pictures are made from: engine, sets, capture, and the page of this video."""
    return sources("pixelcore/engine/**/*.js", "pixelcore/rows/**/*.js", "pixelcore/sets/**/*.js",
                   "tools/build/capture_pixelcore.mjs", "tools/build/zoom.mjs") + \
        sorted(f for end in ("*.js", "*.html") for f in glob.glob(os.path.join(glob.escape(video), end)))


def chapter_sources(video, chapters):
    """{chapter index: what its pictures are made from}. A scene.js that is plain data counts chapter by chapter, any other one as a whole."""
    scene, keys = os.path.join(video, "scene.js"), {}
    if os.path.exists(scene):
        done = subprocess.run(["node", os.path.join(BUILD_DIR, "chapter_keys.mjs"), scene], capture_output=True, text=True, encoding="utf-8")
        keys = json.loads(done.stdout) if done.returncode == 0 and done.stdout.strip() else {}
    files = picture_sources(video)
    every, others = digest(files), digest([f for f in files if os.path.abspath(f) != os.path.abspath(scene)])
    out = {}
    for c in chapters:
        n = dict(x.split("=", 1) for x in c["extra"].split("&") if "=" in x).get("ch")
        out[c["index"]] = digest(others, keys[n]) if n in keys else every
    return out


def moods_of(script):
    """{paragraph: beat} for narrator: the 비트 lines of the script, which scene.js has to have too (episode_check.py). Of several in one paragraph the slowest."""
    out = {}
    for b in script_txt.beats(script):
        p, slow = b["p"], lambda mood: narrator.TENSE.get(mood, 1.)
        if p not in out or slow(b["beat"]) < slow(out[p]):
            out[p] = b["beat"]
    return out


def voice_key(paras, holds, moods):
    return digest(json.dumps(paras), json.dumps(sorted((list(k), list(v)) for k, v in holds.items())), json.dumps(sorted(moods.items())),
                  VOICE, SPEED, PAUSE, SENT_PAUSE, LEAD, TAIL, inspect.getsource(_narrate), narrator.key(), sources("tools/say.py", "tools/tts_text.py", "tools/tts_words.txt", "tools/build/captions.py", "tools/check/voice_check.py", "tools/check/asr_worker.py"))


def build_id(video, script):
    """Changes with anything that changes the finished film: drive.py keeps the one that was delivered."""
    own = [os.path.join(video, f) for f in ("film.json", "video.json", "sound.txt") if os.path.exists(os.path.join(video, f))]
    own += sorted(glob.glob(os.path.join(glob.escape(video), "deliver", "*")))
    return digest(script, own, picture_sources(video), sources(
        "tools/build/render.py", "tools/build/captions.py", "tools/build/deliver.py", "tools/voice.py", "tools/say.py", "tools/tts_text.py", "tools/tts_words.txt", "tools/sfx*.py", "tools/bgm.py", "tools/soundscape.py",
        "tools/script_txt.py", "brand/intro/intro.*", "brand/outro/outro.*"))


@functools.lru_cache(maxsize=None)
def clip(base):
    """A fixed part (intro or outro): its json, if any, and its length in whole frames, as the picture has it."""
    about = {}
    if os.path.exists(base + ".json"):
        with open(base + ".json", encoding="utf-8") as f:
            about = json.load(f)
    length = float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration", "-of", "csv=p=0", base + ".mp4"], text=True).strip())
    return {**about, "seconds": round(length * FPS) / FPS}


def blows_of(script, spans, cues, fps=FPS):
    """[{p, words, t}]: when each startle and reveal of the script strikes, on a frame: in the pause the voice was given for it (soundscape.pauses).
    This one second goes to the page (&hits=) and comes back with its cues to the mixer, so picture, sound and silence cannot drift apart."""
    return [{**b, "t": round(b["t"] * fps) / fps} for b in soundscape.beat_times(script, spans, cues)]


def begins(p, spans, cues, blows):
    """second at which paragraph p begins for the picture: with its first word, or before the silence when a blow comes ahead of that word"""
    start = spans[p - 1][0]
    if p > 1 and any(b["p"] == p and b["t"] < start for b in blows):
        return max(c[1] for c in cues if c[0] < start - 0.01) + PAUSE / 2
    return start


def intro_after(video):
    """the paragraph that the fixed intro follows: `intro_after` of video.json, else `after_paragraph` of intro.json, else the first"""
    with open(os.path.join(video, "video.json"), encoding="utf-8") as f:
        return int(json.load(f).get("intro_after") or clip(INTRO).get("after_paragraph", 1))


def intro_cut(video, spans, cues=(), blows=()):
    """(second where the fixed intro goes in, its length, the paragraph before it): in the pause after intro_after(). The story is back
    soundscape.AFTER_INTRO s before its first word (main() gives the narration that pause)"""
    about, after = clip(INTRO), intro_after(video)
    if not 1 <= after < len(spans):
        raise SystemExit(f"the intro is to follow paragraph {after}, the script has {len(spans)}")
    start, said = begins(after + 1, spans, cues, blows), max([c[1] for c in cues if c[0] < spans[after - 1][1] - 0.01] or [spans[after - 1][1]])
    at = start - soundscape.AFTER_INTRO if start - said > soundscape.AFTER_INTRO + 0.35 else min(spans[after - 1][1] - PAUSE / 2, start)
    return round(at * FPS) / FPS, about["seconds"], after


def _register_nvidia_dlls():
    """Ensure pip-installed CUDA 13 / cuDNN 9 DLLs under site-packages/nvidia/*/bin are visible on Windows."""
    if os.name != "nt":
        return
    import site
    roots = list(dict.fromkeys(site.getsitepackages() + [site.getusersitepackages()]))
    added = []
    for root in roots:
        for pat in ("nvidia/*/bin", "nvidia/*/bin/x64", "nvidia/*/lib"):
            for d in glob.glob(os.path.join(root, pat)):
                if os.path.isdir(d) and d not in added:
                    try:
                        os.add_dll_directory(d)
                    except OSError:
                        pass
                    added.append(d)
    if added:
        os.environ["PATH"] = os.pathsep.join(added) + os.pathsep + os.environ.get("PATH", "")


def listener(models, device="cuda"):
    """speech recogniser for the word for word check, when one lies in <models>/asr (a faster-whisper folder or a whisper.cpp ggml-*.bin)"""
    found = [os.path.dirname(f) for f in glob.glob(os.path.join(glob.escape(models), "asr", "*", "model.bin"))] + glob.glob(os.path.join(glob.escape(models), "asr", "ggml-*.bin"))
    if not found:
        print(f"::warning::[voice] words are not compared: no speech recogniser in {os.path.join(models, 'asr')}", flush=True)
        return None
    try:
        return voice_check.listener(sorted(found)[0], device)
    except OSError as e:
        raise SystemExit(f"[voice] the speech recogniser is there and does not run, so nobody would notice a wrong word: {e}")


def listen(takes, make, report_path, approved, asr):
    """Every sentence is checked and the bad ones are spoken again. One that stays bad stops the film, unless a person has listened to it:
    "voice_ok": ["The sentence."] in video.json"""
    for old in glob.glob(glob.escape(os.path.splitext(report_path)[0]) + "_*.wav"):
        os.remove(old)
    try:
        takes, report = voice_check.guard(takes, make, SR, asr)
    finally:
        getattr(asr, "close", lambda: None)()  # (its place on the graphics card goes to the pictures)
    left = [r for r in report["left"] if r["text"] not in approved]
    write_json(report_path, {k: report[k] for k in ("sentences", "fixed", "left", "warn")})
    print(f"[voice] {report['sentences']} sentences, {len(report['fixed'])} spoken again, {len(left)} still bad, {len(report['warn'])} warnings", flush=True)
    for r in left:
        wav = f"{os.path.splitext(report_path)[0]}_{r['n']:03d}.wav"
        sf.write(wav, takes[r["n"]][1], SR)
        print(f"::error::voice: {'; '.join(r['why'])} | {r['text']} | {wav}", flush=True)
    if left:
        raise SystemExit('the voice is not good enough: change the sentences (or tools/say.py), or put what sounds right into "voice_ok" of video.json')
    return takes


def voice_on():
    """"cuda" or "cpu": --voice-on, else $MYSTERY_VOICE_ON, else the graphics card"""
    on = os.environ.get("MYSTERY_VOICE_ON", "").strip().lower() or "cuda"
    if on not in ("cuda", "cpu"):
        raise SystemExit(f"MYSTERY_VOICE_ON is cuda or cpu, not {on}")
    return on


def narrate(paras, models, holds=(), report_path="voice_report.json", approved=(), moods=()):
    """moods: {paragraph: beat}, see moods_of(). -> (narration, [(start, end) of each paragraph], captions). Waits for the graphics card (store.gpu), or speaks and listens on the processor (voice_on)."""
    with store.gpu("the narration") if voice_on() == "cuda" else contextlib.nullcontext():
        return _narrate(paras, models, holds, report_path, approved, dict(moods))


def _narrate(paras, models, holds, report_path, approved, moods):
    on = voice_on()
    if on == "cuda":
        _register_nvidia_dlls()
    else:
        os.environ["ONNX_PROVIDER"] = "CPUExecutionProvider"  # (kokoro_onnx would take the card by itself)
    import onnxruntime as ort
    from kokoro_onnx import Kokoro
    onnx_path = os.path.join(models, "kokoro-v1.0.onnx")
    voices_path = os.path.join(models, "voices-v1.0.bin")
    gone = [f for f in (onnx_path, voices_path) if not os.path.exists(f)]
    if gone:
        raise SystemExit(f"missing {gone[0]} (setup_win.ps1 fetches the voice model)")
    if on == "cuda" and hasattr(ort, "preload_dlls"):
        try:
            ort.preload_dlls()
        except Exception as e:
            print(f"[tts] preload_dlls note: {e}", flush=True)
    k = None
    avail = ort.get_available_providers()
    want = [p for p in ("CUDAExecutionProvider", "DmlExecutionProvider", "CPUExecutionProvider") if p in avail and (on == "cuda" or p == "CPUExecutionProvider")]
    if hasattr(Kokoro, "from_session") and want:
        try:
            sess_opts = ort.SessionOptions()
            sess_opts.log_severity_level = 3
            sess = ort.InferenceSession(onnx_path, sess_options=sess_opts, providers=want)
            print(f"[tts] active ONNX providers: {sess.get_providers()}", flush=True)
            k = Kokoro.from_session(sess, voices_path)
        except Exception as e:
            print(f"[tts] CUDA session fallback ({e}); using default Kokoro()", flush=True)
    if k is None:
        print(f"[tts] using default Kokoro() (available: {avail})", flush=True)
        k = Kokoro(onnx_path, voices_path)
    script, takes, clock = [say.sentences(p) for p in paras], [], time.time()
    feel = {part: moods[i] for i, lines in enumerate(script, 1) if i in moods for s in lines for part in (s, *(voice_check.halves(s) or ()))}  # (retake() may speak a sentence in two halves)
    make = narrator.maker(k, feel)
    for i, lines in enumerate(script, 1):
        takes += [(sentence, np.asarray(make(sentence), np.float32)) for sentence in lines]
        if i == 1 or i % 10 == 0 or i == len(paras):
            print(f"[tts] paragraph {i}/{len(paras)} ({sum(len(x) for _, x in takes) / SR / 60:.1f} min spoken in {time.time() - clock:.0f} s)", flush=True)
    spoken = iter(listen(takes, make, report_path, approved, listener(models, on)))
    chunks, spans, cues, t = [np.zeros(int(LEAD * SR), np.float32)], [], [], LEAD
    holds = dict(holds)
    for i, sentences in enumerate(script, 1):
        before = holds.get((i, 0), (0, 0))[0]
        so_far, before = sum(map(len, chunks)), int(before * SR)
        before += -(so_far + before) % (SR // FPS)  # every paragraph begins on a frame: a longer sentence moves the chapters after it, it does not change them
        if before:
            chunks.append(np.zeros(before, np.float32))
        start = t = (so_far + before) / SR
        if spans:
            spans[-1] = (spans[-1][0], t)
        for n, sentence in enumerate(sentences):
            before, after = holds.get((i, n), (0, 0))
            if n and before:
                chunks.append(np.zeros(int(before * SR), np.float32))
                t += int(before * SR) / SR
            audio = next(spoken)[1]
            gap = np.zeros(int((narrator.gap(sentences, n, moods.get(i)) + after) * SR), np.float32)
            cues += captions(sentence, t, len(audio) / SR)
            t += (len(audio) + len(gap)) / SR
            chunks += [audio.astype(np.float32), gap]
        spans.append((start, t))
    chunks.append(np.zeros(int(TAIL * SR), np.float32))
    return narrator.master(np.concatenate(chunks)), spans, cues


def fixed(base, bed):
    """Sound of the intro or outro, stereo, exactly as long as its picture: over the video's own bed, or as it is when its json says "music": true."""
    about = clip(base)
    x, rate = sf.read(base + ".wav", dtype="float32", always_2d=True)
    if rate != MIX_SR:
        x = resample_poly(x, MIX_SR // math.gcd(MIX_SR, rate), rate // math.gcd(MIX_SR, rate)).astype(np.float32)
    n = round(about["seconds"] * MIX_SR)
    x = np.pad(x[:n], ((0, max(0, n - len(x))), (0, 0)))
    x = np.repeat(x, 2, 1) if x.shape[1] == 1 else x[:, :2]
    return x if about.get("music") else x + bgm.make(bed, n)[:, None]


def film_events(video, chapters, cache_dir):
    """[{t, kind, ...}] with t and dur in seconds of the narration: what the pictures make heard (steps, hits, emotes, doors)."""
    path = os.path.join(cache_dir, "events.json")
    if os.path.exists(path):
        os.remove(path)
    done = subprocess.run(["node", FILM_CHECK_JS, video, "--timing", os.path.join(cache_dir, "timing.json"), "--cues", path], capture_output=True, text=True, encoding="utf-8")
    if not os.path.exists(path):
        raise SystemExit(f"film_check.mjs gave no events:\n{done.stdout[-1500:]}{done.stderr[-1500:]}")
    with open(path, encoding="utf-8") as f:
        heard = {q["id"]: q["cues"] for q in json.load(f)["chapters"]}
    missing = [c["id"] for c in chapters if c["id"] not in heard]
    if missing:
        raise SystemExit(f"film_check.mjs cannot plan {', '.join(missing)}:\n{done.stdout[-1500:]}")
    out = [{**q, "t": round(c["start"] + q["t"], 3), "chapter": c["index"] + 1} for c in chapters for q in heard[c["id"]]]
    out.sort(key=lambda q: q["t"])
    write_json(path, out)
    return out


def same_moment(blows, events, fps=FPS):
    """Every blow of the script is struck by the pictures on its own frame, and the pictures strike nowhere else. What is wrong, in words."""
    struck, wrong = [q for q in events if q["kind"] in ("hit", "reveal") and q.get("beat")], []
    for b in blows:
        near = min(struck, key=lambda q: abs(q["t"] - b["t"]), default=None)
        if near is None or abs(near["t"] - b["t"]) > 0.5 / fps:
            wrong.append(f"paragraph {b['p']}, '{b['words']}': the voice stops for a blow at {b['t']:.2f} s, scene.js has none there (beat: 'startle' or 'reveal', p: {b['p']})")
        else:
            struck.remove(near)
    return wrong + [f"{q['t']:.2f} s: scene.js has a {q['kind']} that the script does not know (no 비트 line): the voice speaks into it" for q in struck]


def along(n, points):
    """a curve through (second, value), one value a sample, for both ears"""
    t, v = zip(*points)
    return np.interp(np.arange(n) / MIX_SR, t, v).astype(np.float32)[:, None]


def sound_track(wav, video, script, paras, voice, spans, cues, bed, events, cache_dir, seconds, cut, intro_len):
    """The mix of the whole film in a file, intro and outro included (cut: where the intro goes in, None: without both). -> (seconds, captions of the film)"""
    report = []
    sound = soundscape.mix(video, script, paras, voice, spans, cues, bed, events=events, report=report)[:round(seconds * MIX_SR)]
    write_json(os.path.join(cache_dir, "sound_report.json"), report)
    final_cues = cues
    if cut is not None:
        at, dip = round(cut * MIX_SR), MIX_SR // 20
        opening, closing = fixed(INTRO, bed), fixed(OUTRO, bed)
        # the intro lies 0.8 dB over the story as it is made, its first hit 3 dB over what one has just heard
        opening = opening * soundscape.db(along(len(opening), [(0.85, -3), (1.1, -0.8)]))
        # the outro comes up: no click of a recorder at full level into the quiet of the last sentence
        closing = closing * soundscape.db(along(len(closing), [(0, -24), (0.3, -12), (1.2, -10), (1.5, 0)]))
        last = len(sound)
        sound = np.concatenate([sound[:at], opening, sound[at:], closing])
        # the place of the last picture runs on under the join
        tail = soundscape.room_tail(events, 4)
        tail *= along(len(tail), [(0, 0), (1.2, 1), (2, 1), (4, 0)])
        a = last + len(opening) - 2 * MIX_SR
        sound[a:a + len(tail)] += tail[:len(sound) - a]
        back, hole, rise = at + round(intro_len * MIX_SR), MIX_SR // 2, MIX_SR
        sound[at - hole:at] *= np.linspace(1, 0, hole, dtype=np.float32)[:, None] ** 1.5  # the story falls silent, then the intro hits
        rise = min(rise, max(dip, int((min([c[0] for c in cues if c[0] >= cut] or [cut + 1]) - cut - 0.05) * MIX_SR)))  # (never into the first word)
        sound[back:back + rise] *= np.linspace(0, 1, rise, dtype=np.float32)[:, None] ** 1.5
        if not clip(INTRO).get("music"):
            sound[at:at + dip] *= np.linspace(0, 1, dip, dtype=np.float32)[:, None]
            sound[back - dip:back] *= np.linspace(1, 0, dip, dtype=np.float32)[:, None]
        seconds = len(sound) / MIX_SR
        said = [(x + cut, y + cut, line) for x, y, line in clip(INTRO).get("cues", [])]
        final_cues = [c for c in cues if c[0] < cut] + said + [(x + intro_len, y + intro_len, line) for x, y, line in cues if x >= cut]
        end = seconds - clip(OUTRO)["seconds"]
        final_cues += [(x + end, y + end, line) for x, y, line in clip(OUTRO).get("cues", [])]
    sf.write(wav, np.clip(sound, -1, 1), MIX_SR)
    return seconds, final_cues


def level(wav):
    """One gain for the whole video, so that silences stay silent (loudnorm alone would lift them)."""
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", wav, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    now = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1])
    return f"volume={-18 - now:.2f}dB,alimiter=limit=0.79:level=disabled"


_NVENC_CACHE = None


def _video_enc_args(crf=20, preset="veryfast"):
    """Auto-use NVIDIA h264_nvenc when available on the machine, else fall back to libx264."""
    global _NVENC_CACHE
    if _NVENC_CACHE is None:
        forced = os.environ.get("PX_ENCODER", "auto").strip().lower()
        if forced == "libx264":
            _NVENC_CACHE = False
        elif forced == "h264_nvenc":
            _NVENC_CACHE = True
        else:
            p = subprocess.run(
                ["ffmpeg", "-hide_banner", "-loglevel", "error", "-f", "lavfi",
                 "-i", "color=c=black:s=256x144:d=0.04:r=24", "-c:v", "h264_nvenc", "-preset", "p4", "-f", "null", "-"],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
            _NVENC_CACHE = (p.returncode == 0)
        print(f"[encoder] {'h264_nvenc (NVIDIA GPU)' if _NVENC_CACHE else 'libx264 (CPU)'}", flush=True)
    if _NVENC_CACHE:
        return ["-c:v", "h264_nvenc", "-preset", "p4", "-rc", "vbr", "-cq", str(crf), "-b:v", "0"]
    threads = str(max(2, min(4, (os.cpu_count() or 4) // 2)))
    return ["-c:v", "libx264", "-preset", preset, "-crf", str(crf), "-threads", threads]


def load_chapters(video_dir, paras, spans, cues, blows, total, use_intro, fps=FPS):
    """Chapters with their place on the film's frame grid, so that the joined pictures are exactly as long as the sound."""
    film_path = os.path.join(video_dir, "film.json")
    if not os.path.exists(film_path):
        raise SystemExit(f"Missing {film_path}: every pixelcore video folder needs film.json")
    with open(film_path, encoding="utf-8") as f:
        chapters = json.load(f).get("chapters") or []
    covered = [i for c in chapters for i in range(c["paras"][0], c["paras"][1] + 1)]
    if covered != list(range(1, len(paras) + 1)):
        raise SystemExit(f"film.json chapters must cover paragraphs 1..{len(paras)} once, in order (got {covered})")

    cut, intro_len, after = intro_cut(video_dir, spans, cues, blows) if use_intro else (0.0, 0.0, 0)
    starts = [0.0] + [cut if use_intro and c["paras"][0] == after + 1 else begins(c["paras"][0], spans, cues, blows) for c in chapters[1:]]
    edge = [round(t * fps) for t in starts] + [int(total * fps)]

    resolved = []
    for idx, ch in enumerate(chapters):
        lo, frames = edge[idx] / fps, edge[idx + 1] - edge[idx]
        if frames < 1:
            raise SystemExit(f"film.json: chapter {idx + 1} has no length")
        first, last = ch["paras"]
        # the paragraph after the intro begins for the picture where the film goes on: the next shot, not nine frames of the old one
        said = [cut if use_intro and p == after + 1 else spans[p - 1][0] for p in range(first, last + 1)]
        pt = ",".join(f"{math.floor(max(0.0, t - lo) * 100 + 1e-6) / 100:g}" for t in said)
        hits = ",".join(f"{b['p']}:{round(b['t'] - lo, 4):g}" for b in blows if first <= b["p"] <= last)
        resolved.append({
            "index": idx,
            "id": ch.get("id") or f"ch{idx + 1:02d}",
            "page": os.path.join(video_dir, ch.get("page", "index.html")),
            "paras": ch["paras"],
            "start": lo,
            "frames": frames,
            "seconds": frames / fps,
            "extra": "&".join(x for x in (ch.get("extra", ""), f"p0={first}", f"pt={pt}", hits and f"hits={hits}") if x),
        })
    return resolved, cut, intro_len


def spoken_words(paras, voice, spans, cues, models, cache_dir):
    """word_times.words_of, kept beside the narration"""
    path = os.path.join(cache_dir, f"words_{digest(hashlib.sha1(voice.tobytes()).hexdigest(), json.dumps(cues), sources('tools/build/word_times.py'))}.json")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f), path
    with store.gpu("the times of the words") if voice_on() == "cuda" else contextlib.nullcontext():
        words, how = word_times.words_of(paras, voice, spans, cues, SR, models, voice_on(), say.sentences)
    print(f"[words] {sum(map(len, words))} words, times {'from the sound' if how == 'heard' else 'shared by letters inside each sentence: no recogniser'}", flush=True)
    if how == "heard":
        write_json(path, words)
    return words, path


def bind_says(video, chapters, words, timing):
    """The seconds of the words that each chapter's `says` shows: &says=<n>:<from>:<to>,..., and when it names what stands there: &names=<second>:<word>,... (word_clock.mjs). timing.json gets every word, for film_check and contact_sheet."""
    for c in chapters:
        first, last = c["paras"]
        c["words"] = [[[w, round(a - c["start"], 2), round(b - c["start"], 2)] for w, a, b in words[p - 1]] for p in range(first, last + 1)]
    done = subprocess.run(["node", WORD_CLOCK_JS, os.path.join(video, "scene.js"), timing(chapters)], capture_output=True, text=True, encoding="utf-8")
    if done.returncode:
        raise SystemExit(f"word_clock.mjs: {done.stderr[-800:]}")
    got = json.loads(done.stdout)
    lost = [f"chapter {n}: {x}" for n, q in got.items() for x in q["lost"]]
    if lost:
        raise SystemExit("scene.js shows words that the script does not have:\n  " + "\n  ".join(lost))
    for i, c in enumerate(chapters, 1):
        if got[str(i)]["says"]:
            c["extra"] += f"&says={got[str(i)]['says']}"
        if got[str(i)].get("names"):
            c["extra"] += f"&names={got[str(i)]['names']}"
    timing(chapters)


def write_json(path, data):
    with open(path + ".part", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1, default=float)
    os.replace(path + ".part", path)


def final_encode(out, chapters, files, cut, total_frames, wav, tmp, w, h, fps, use_intro, cues):
    """Chapters, captions, intro, outro and sound in ONE encode. The chapter files are only an intermediate (see capture_pixelcore.mjs)."""
    joined = os.path.join(tmp, "chapters.txt")
    with open(joined, "w", encoding="utf-8") as f:
        for p in files:
            f.write("file '%s'\n" % os.path.abspath(p).replace("\\", "/").replace("'", "'\\''"))
    length = total_frames / fps
    film = [f"setpts=N/({fps}*TB)", "fade=t=in:st=0:d=1.5"]
    for t in sorted({c["frames_from"] / fps for c in chapters[1:]} - {cut}):  # a short dip where one place ends and the next begins; the intro is a hard cut
        film += [f"fade=t=out:st={t - DIP:.4f}:d={DIP}:enable='between(t,{t - DIP:.4f},{t - 0.001:.4f})'",
                 f"fade=t=in:st={t:.4f}:d={DIP}:enable='between(t,{t:.4f},{t + DIP:.4f})'"]
    film.append(f"fade=t=out:st={max(0.0, length - 2.0):.3f}:d=2.0")
    film = ",".join(film)
    body, lay = ["-f", "concat", "-safe", "0", "-i", joined], ""
    same = f"scale={w}:{h}:flags=neighbor,setsar=1,format=yuv420p"
    whole = "fps={0},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=1,trim=end_frame={1},setpts=PTS-STARTPTS"
    if cues is not None:  # dots as large as those of the picture
        text = ["-f", "concat", "-safe", "0", "-i", caps.track(os.path.join(tmp, "captions"), cues, length)]
        lay = f",scale={w}:{caps.HEIGHT * h // 270}:flags=neighbor,format=yuva420p,fps={fps}"
    # a picture of the film as often as it is read: twice when the intro goes in between, and its captions with it
    inputs, graph, n = [], "", round(cut * fps)
    spots = [("a", f"end_frame={n}"), ("b", f"start_frame={n}:end_frame={total_frames}")] if use_intro else [("a", f"end_frame={total_frames}")]
    for k, (name, part_of) in enumerate(spots):
        i = k * (2 if lay else 1)
        inputs += [*body, *(text if lay else [])]
        over = f"[f{k}];[{i + 1}:v]{lay[1:]}[t{k}];[f{k}][t{k}]overlay=0:{caps.TOP * h // 270}:format=yuv420:eof_action=pass" if lay else ""
        graph += f"[{i}:v]{film}{over},trim={part_of},setpts=PTS-STARTPTS,{same}[{name}];"
    i = len(spots) * (2 if lay else 1)
    if use_intro:
        inputs += ["-i", INTRO + ".mp4", "-i", OUTRO + ".mp4"]
        graph += (f"[{i}:v]{whole.format(fps, round(clip(INTRO)['seconds'] * fps))},{same}[i];"
                  f"[{i + 1}:v]{whole.format(fps, round(clip(OUTRO)['seconds'] * fps))},{same}[o];[a][i][b][o]concat=n=4:v=1:a=0[v]")
        i += 2
    else:
        graph += "[a]null[v]"
    inputs, sound = [*inputs, "-i", wav], f"{i}:a"
    part = os.path.splitext(out)[0] + ".part.mp4"
    subprocess.run([
        "ffmpeg", "-loglevel", "error", "-y", *inputs, "-filter_complex", graph, "-map", "[v]", "-map", sound, "-r", str(fps),
        *_video_enc_args(crf=20, preset="veryfast"), "-maxrate", "6000k", "-bufsize", "12000k", "-pix_fmt", "yuv420p",
        "-color_primaries", "bt709", "-colorspace", "bt709", "-color_trc", "bt709",
        "-af", level(wav), "-ar", "48000", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", part,
    ], check=True)
    return part


def verify(mp4, seconds):
    """Picture and sound have the length they should have, and the picture is BT.709."""
    found = json.loads(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration,color_space", "-of", "json", mp4], text=True))["streams"]
    kinds = {s["codec_type"]: s for s in found}
    if set(kinds) < {"video", "audio"}:
        raise SystemExit(f"{mp4}: picture or sound is missing")
    v, a = (float(kinds[k]["duration"]) for k in ("video", "audio"))
    if abs(v - a) > 0.1 or abs(v - seconds) > 0.1:
        raise SystemExit(f"{mp4}: video {v:.2f}s, audio {a:.2f}s, expected {seconds:.2f}s")
    if kinds["video"].get("color_space") != "bt709":
        raise SystemExit(f"{mp4}: colour space {kinds['video'].get('color_space')}, expected bt709")


def render_chapters(todo, w, h, args, tmp_dir):
    """[(chapter, file)]: several at a time (--lanes). A finished file stays, whatever happens to the others."""
    for ch, _ in todo:
        print(f"[chapter {ch['index'] + 1}] {ch['id']} (paras {ch['paras'][0]}..{ch['paras'][1]}, {ch['seconds']:.1f}s)", flush=True)
    for attempt in (1, 2):
        jobs = os.path.join(tmp_dir, "jobs.json")
        write_json(jobs, [{"page": os.path.relpath(ch["page"], MYSTERY_ROOT), "out": f, "seconds": ch["seconds"], "extra": ch["extra"]}
                          for ch, f in todo if not os.path.exists(f)])
        cmd = ["node", CAPTURE_JS, "--jobs", jobs, "--fps", str(args.fps), "--width", str(w), "--height", str(h), "--lanes", str(args.lanes)]
        if args.quality:
            cmd += ["--quality", args.quality]
        if args.gpu:
            cmd += ["--gpu", args.gpu]
        if args.allow_software:
            cmd += ["--allow-software"]
        code = subprocess.run(cmd).returncode
        os.remove(jobs)
        if all(os.path.exists(f) for _, f in todo):
            return
        print(f"capture stopped (exit {code})" + (", once more for the chapters that are missing" if attempt == 1 else ""), flush=True)
    raise SystemExit("the pictures are not complete; finished chapters stay in the cache")


def preview_video(video_dir):
    import http.server
    import socketserver

    os.chdir(MYSTERY_ROOT)
    handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("127.0.0.1", 0), handler) as httpd:
        port = httpd.server_address[1]
        rel = os.path.relpath(os.path.join(video_dir, "index.html"), MYSTERY_ROOT).replace("\\", "/")
        url = f"http://127.0.0.1:{port}/{rel}"
        print(f"Previewing {url} (Ctrl+C to stop)")
        webbrowser.open(url)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass


def main():
    ap = argparse.ArgumentParser(description="Miya's Exit Interview — Pixelcore Local GPU Renderer")
    ap.add_argument("video", help="video directory (e.g. videos/what-knocked-beneath-seventh-street)")
    ap.add_argument("out", nargs="?", default="", help="output MP4 path (default: <slug>.mp4 in the output folder of tools/store.py)")
    ap.add_argument("--models", default=store.models(), help="folder holding kokoro-v1.0.onnx and voices-v1.0.bin (default: tools/store.py models)")
    ap.add_argument("--bgm", choices=bgm.NAMES, help="default: video.json bgm or least used")
    ap.add_argument("--height", type=int, default=1080)
    ap.add_argument("--fps", type=int, default=FPS)
    ap.add_argument("--voice", help="use this narration file (.npz) instead of the cached one; made when missing")
    ap.add_argument("--voice-on", choices=("cuda", "cpu"), help="where the narration is made (default: $MYSTERY_VOICE_ON, else cuda, which waits for the GPU lock)")
    ap.add_argument("--voice-only", action="store_true", help="make the narration cache and stop")
    ap.add_argument("--quality", choices=("high", "med", "low"), default="", help="pixelcore GI quality override")
    ap.add_argument("--gpu", default="", help="Chrome GPU backend (default auto: see browser.mjs)")
    ap.add_argument("--lanes", type=int, default=3, help="chapters drawn at the same time, one processor core each")
    ap.add_argument("--allow-software", action="store_true", help="allow slow software WebGL2 fallback")
    ap.add_argument("--chapters", type=int, nargs="+", help="render only these 0-based chapter indices into the cache")
    ap.add_argument("--force", action="store_true", help="make the narration and every chapter again, even when nothing changed")
    ap.add_argument("--no-intro-outro", action="store_true", help="skip splicing brand/intro and brand/outro")
    ap.add_argument("--no-captions", action="store_true", help="do not burn subtitles into video")
    ap.add_argument("--deliver", help="also copy MP4, SRT, thumbnail, metadata into this folder (deliver.py)")
    ap.add_argument("--preview", action="store_true", help="serve and open live interactive preview in browser")
    a = ap.parse_args()

    if a.voice_on:
        os.environ["MYSTERY_VOICE_ON"] = a.voice_on
    video = os.path.abspath(a.video)
    if a.preview:
        return preview_video(video)
    slug = os.path.basename(video)
    w, h = a.height * 16 // 9, a.height
    script = script_txt.read(script_txt.for_video(video))
    paras = script_txt.paragraphs(script)
    soundscape.check(video, paras)
    if a.deliver:
        subprocess.run([sys.executable, DELIVER_PY, video, "--check"], check=True)
    with open(os.path.join(video, "video.json"), encoding="utf-8") as f:
        vmeta = json.load(f)
    took, clock = {}, time.time()

    def stage(name):
        nonlocal clock
        took[name], clock = round(time.time() - clock, 1), time.time()

    # Narration
    cache_dir = os.path.abspath(store.cache(slug))
    store.need_room(cache_dir, 12)
    store.use_tmp()
    for left in glob.glob(os.path.join(glob.escape(cache_dir), "tmp_*")) + glob.glob(os.path.join(glob.escape(cache_dir), "*.part.*")):
        shutil.rmtree(left, ignore_errors=True) if os.path.isdir(left) else os.remove(left)  # of a run that was cut off
    use_intro = not a.no_intro_outro and "script" not in vmeta
    holds = soundscape.pauses(video, script, paras, say.sentences)
    if use_intro:  # after the intro the story is there again for a moment before anybody speaks
        first = (intro_after(video) + 1, 0)
        holds[first] = (holds.get(first, (0, 0))[0] + soundscape.AFTER_INTRO, holds.get(first, (0, 0))[1])
    moods = moods_of(script)
    voice_path = a.voice or os.path.join(cache_dir, f"voice_{voice_key(paras, holds, moods)}.npz")
    if os.path.exists(voice_path) and not (a.force and not a.voice):
        saved = np.load(voice_path, allow_pickle=True)
        voice, spans, cues = saved["voice"], saved["spans"].tolist(), saved["cues"].tolist()
        if len(spans) != len(paras):
            raise SystemExit(f"{voice_path}: {len(spans)} paragraphs, the script has {len(paras)}")
        words, words_path = spoken_words(paras, voice, spans, cues, a.models, cache_dir)
    else:
        with store.gpu("the narration") if voice_on() == "cuda" else contextlib.nullcontext():  # (one wait for both)
            voice, spans, cues = narrate(paras, a.models, holds, os.path.join(cache_dir, "voice_report.json"), vmeta.get("voice_ok", ()), moods)
            part = os.path.splitext(voice_path)[0] + ".part.npz"
            np.savez(part, voice=voice, spans=np.array(spans), cues=np.array(cues, dtype=object))
            os.replace(part, voice_path)
            words, words_path = spoken_words(paras, voice, spans, [list(c) for c in cues], a.models, cache_dir)
    total = len(voice) / SR
    stage("voice")

    if use_intro:
        gone = [f for f in (INTRO + ".mp4", INTRO + ".wav", INTRO + ".json", OUTRO + ".mp4", OUTRO + ".wav") if not os.path.exists(f)]
        if gone:
            raise SystemExit(f"missing {gone[0]} (git sparse-checkout add mystery/brand, or --no-intro-outro)")
    blows = blows_of(script, spans, cues, a.fps)
    chapters, cut, intro_len = load_chapters(video, paras, spans, cues, blows, total, use_intro, a.fps)
    at = 0
    for ch in chapters:
        ch["frames_from"], at = at, at + ch["frames"]
    total_frames = at

    def timing(chapters):
        path = os.path.join(cache_dir, "timing.json")
        with open(path + ".part", "w", encoding="utf-8") as f:
            json.dump({"script": hashlib.sha1("\n".join(paras).encode()).hexdigest(), "chapters": [{k: c[k] for k in ("id", "paras", "seconds", "extra", "words")} for c in chapters]}, f, ensure_ascii=False)
        os.replace(path + ".part", path)
        return path
    bind_says(video, chapters, words, timing)
    if a.voice_only:
        return print(f"{voice_path}: {total:.1f}s, {len(paras)} paragraphs")

    # Sound first: it takes a minute, and what does not fit together (a name nobody knows, a blow beside its silence) shows before hours of pictures
    bed = a.bgm or vmeta.get("bgm")
    if not bed:
        raise SystemExit(f"{slug}: video.json has no bgm (new_episode.py picks one)")
    events = film_events(video, chapters, cache_dir)
    apart = same_moment(blows, events, a.fps)
    if apart:
        raise SystemExit("picture and voice do not meet:\n  " + "\n  ".join(apart))
    wav = os.path.join(cache_dir, "mix.part.wav")
    if a.chapters is None:
        seconds, final_cues = sound_track(wav, video, script, paras, voice, spans, cues, bed, events, cache_dir, total_frames / a.fps, cut if use_intro else None, intro_len)
        stage("sound")

    # Pictures, one file per chapter
    made_from = chapter_sources(video, chapters)
    selected = set(a.chapters) if a.chapters is not None else set(range(len(chapters)))
    chapter_files = []
    for ch in chapters:
        key = digest(ch["seconds"], ch["extra"], a.quality, made_from[ch["index"]])
        ch_mp4 = os.path.join(cache_dir, f"{ch['id']}_{w}x{h}_{a.fps}fps_{key}.mp4")
        chapter_files.append(ch_mp4)
        if a.force and ch["index"] in selected and os.path.exists(ch_mp4):
            os.remove(ch_mp4)
    todo = [(ch, f) for ch, f in zip(chapters, chapter_files) if ch["index"] in selected and not os.path.exists(f)]
    print(f"{len(selected) - len(todo)} chapter(s) from the cache, {len(todo)} to render", flush=True)
    if todo:
        with store.gpu("the pictures"):
            render_chapters(todo, w, h, a, cache_dir)
    stage("pictures")
    if a.chapters is not None:
        return print("\n".join(chapter_files[i] for i in sorted(selected)))

    # Everything in one encode
    out = os.path.abspath(a.out or os.path.join(store.out(), slug + ".mp4"))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with tempfile.TemporaryDirectory(dir=cache_dir, prefix="tmp_") as tmp:
        with store.gpu("the final encode"):
            part = final_encode(out, chapters, chapter_files, cut, total_frames, wav, tmp, w, h, a.fps, use_intro, None if a.no_captions else cues)
        verify(part, seconds)
        os.replace(part, out)
        caps.write_srt(os.path.splitext(out)[0] + ".srt", final_cues)
        stage("encode")
    os.remove(wav)

    for old in glob.glob(os.path.join(glob.escape(cache_dir), "*.mp4")) + glob.glob(os.path.join(glob.escape(cache_dir), "voice_*.npz")) + glob.glob(os.path.join(glob.escape(cache_dir), "words_*.json")):
        if os.path.abspath(old) not in {os.path.abspath(f) for f in [*chapter_files, voice_path, words_path]}:
            os.remove(old)  # made from an older version of the episode

    if a.deliver:
        subprocess.run([sys.executable, DELIVER_PY, video, voice_path, out, a.deliver] + ([] if use_intro else ["--no-intro"]), check=True)
        stage("deliver")

    print("timing " + json.dumps({"slug": slug, "film_seconds": round(seconds, 1), **took}))
    print(f"OK {out}: {seconds:.1f}s ({len(chapters)} chapter(s), bgm {bed}, intro/outro={'yes' if use_intro else 'no'})")


if __name__ == "__main__":
    main()
