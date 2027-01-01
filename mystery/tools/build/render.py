#!/usr/bin/env python3
"""One film of Miya's Exit Interview on the local GPU: narration, chapter pictures, sound, captions, one final encode.

Usage:
  render.py <video dir> [<out.mp4>] [--models DIR] [--voice voice.npz] [--voice-only]
            [--height 1080] [--fps 24] [--bgm NAME] [--quality high|med|low]
            [--gpu d3d11|hardware|vulkan|gl|metal|swiftshader] [--allow-software]
            [--chapters 0 1 ...] [--force] [--no-intro-outro] [--no-captions]
            [--deliver OUT_DIR] [--build-id] [--preview]

<video dir> holds film.json (chapter list covering paragraphs 1..N once, in order) and the chapter page (index.html + scene.js).
Narration is part 1 of the script in scripts/daily/used/ (or video.json["script"] for samples).

The page of a chapter gets ?ch=N&duration=S&p0=<first paragraph>&pt=<second each paragraph starts, inside the chapter>.
Cache (tools/store.py: $MYSTERY_CACHE/<slug>): voice_<key>.npz and <chapter>_..._<key>.mp4. The key is a hash of everything the
file was made from, so a changed script, sound or scene is never answered with an old file, and an interrupted render goes on
where it stopped. timing.json there holds the real chapter seconds for contact_sheet.mjs.
Needs: Node.js 22+, Chrome/Edge (hardware WebGL2), ffmpeg, Python 3 + kokoro-onnx, soundfile, numpy.
"""
import argparse
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import webbrowser

import numpy as np
import soundfile as sf
from PIL import ImageFont

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bgm  # noqa: E402
import say  # noqa: E402
import script_txt  # noqa: E402
import soundscape  # noqa: E402
import store  # noqa: E402

VOICE, SPEED, PAUSE, SR = "bm_george", 0.85, 0.75, 24000
FPS = 24
DIP = 0.25  # the dark moment on each side of a chapter join
LEAD, TAIL = 1.5, 4.0
SENT_PAUSE = 0.3

BUILD_DIR = os.path.dirname(os.path.abspath(__file__))
MYSTERY_ROOT = os.path.dirname(os.path.dirname(BUILD_DIR))
CAPTURE_JS = os.path.join(BUILD_DIR, "capture_pixelcore.mjs")
OUTRO = os.path.join(MYSTERY_ROOT, "brand", "outro", "outro")
INTRO = os.path.join(MYSTERY_ROOT, "brand", "intro", "intro")


def captions(sentence, start, dur):
    """Split a spoken sentence into screen-sized lines; time is shared by character count."""
    parts, line = [], ""
    for word in sentence.split():
        if line and len(line) + len(word) >= 70:
            parts.append(line)
            line = ""
        line = f"{line} {word}".strip()
    parts.append(line)
    total, out = sum(map(len, parts)), []
    for part in parts:
        d = dur * len(part) / total
        out.append((start, start + d, part))
        start += d
    return out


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
                   "tools/build/capture_pixelcore.mjs", "tools/build/page_server.mjs", "tools/build/zoom.mjs") + \
        sorted(f for end in ("*.js", "*.html") for f in glob.glob(os.path.join(glob.escape(video), end)))


def voice_key(paras, holds):
    return digest(json.dumps(paras), json.dumps(sorted((list(k), list(v)) for k, v in holds.items())),
                  VOICE, SPEED, PAUSE, SENT_PAUSE, LEAD, TAIL, sources("tools/say.py"))


def build_id(video, script):
    """Changes with anything that changes the finished film; <slug>_build.txt on Drive holds the one it was made from."""
    own = [os.path.join(video, f) for f in ("film.json", "video.json", "sound.txt") if os.path.exists(os.path.join(video, f))]
    own += sorted(glob.glob(os.path.join(glob.escape(video), "deliver", "*")))
    return digest(script, own, picture_sources(video), sources(
        "tools/build/render.py", "tools/build/deliver.py", "tools/say.py", "tools/sfx.py", "tools/bgm.py", "tools/soundscape.py", "tools/script_txt.py", "brand/intro/intro.json", "brand/intro/intro.mp4", "brand/outro/outro.mp4"))


def intro_cut(spans):
    """(second where the fixed intro goes in: the pause after paragraph 1, its length)"""
    return round((spans[0][1] - PAUSE / 2) * FPS) / FPS, json.load(open(INTRO + ".json"))["seconds"]


def write_srt(path, cues):
    def ts(x):
        ms = int(round(x * 1000))
        return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    with open(path, "w", encoding="utf-8") as f:
        for i, (a, b, text) in enumerate(cues, 1):
            f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{text}\n\n")


def write_ass(path, cues, w, h):
    """Write styled ASS subtitles matching Miya's Exit Interview warm parchment serif look."""
    font_name = "Georgia" if os.name == "nt" else "DejaVu Serif"
    font_size = round(h * 0.037)
    margin_v = round(h * 0.065)
    outline = max(2, h // 360)

    def ts(x):
        cs = int(round(max(0.0, x) * 100))
        return f"{cs // 360000}:{cs // 6000 % 60:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}"

    def esc(s):
        return s.replace("\\", "\\\\").replace("{", "\\{").replace("}", "\\}")

    # ASS colour format is &HAABBGGRR — warm parchment RGB(226, 214, 186) -> &H00BAD6E2
    header = (
        "[Script Info]\n"
        "ScriptType: v4.00+\n"
        f"PlayResX: {w}\n"
        f"PlayResY: {h}\n"
        "ScaledBorderAndShadow: yes\n\n"
        "[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
        "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, "
        "Alignment, MarginL, MarginR, MarginV, Encoding\n"
        f"Style: Default,{font_name},{font_size},&H00BAD6E2,&H00BAD6E2,&H00060403,&H90030406,"
        f"0,0,0,0,100,100,0,0,1,{outline},1,2,80,80,{margin_v},1\n\n"
        "[Events]\n"
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
    )
    with open(path, "w", encoding="utf-8") as f:
        f.write(header)
        for a, b, text in cues:
            f.write(f"Dialogue: 0,{ts(a)},{ts(b)},Default,,0,0,0,,{esc(text)}\n")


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


def narrate(paras, models, holds=()):
    _register_nvidia_dlls()
    import onnxruntime as ort
    from kokoro_onnx import Kokoro
    onnx_path = os.path.join(models, "kokoro-v1.0.onnx")
    voices_path = os.path.join(models, "voices-v1.0.bin")
    if hasattr(ort, "preload_dlls"):
        try:
            ort.preload_dlls()
        except Exception as e:
            print(f"[tts] preload_dlls note: {e}", flush=True)
    k = None
    avail = ort.get_available_providers()
    want = [p for p in ("CUDAExecutionProvider", "DmlExecutionProvider", "CPUExecutionProvider") if p in avail]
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
    chunks, spans, cues, t = [np.zeros(int(LEAD * SR), np.float32)], [], [], LEAD
    holds = dict(holds)
    for i, p in enumerate(paras, 1):
        before = holds.get((i, 0), (0, 0))[0]
        if before:
            chunks.append(np.zeros(int(before * SR), np.float32))
            t += int(before * SR) / SR
            spans[-1] = (spans[-1][0], t)
        start, sentences = t, say.sentences(p)
        for n, sentence in enumerate(sentences):
            before, after = holds.get((i, n), (0, 0))
            if n and before:
                chunks.append(np.zeros(int(before * SR), np.float32))
                t += int(before * SR) / SR
            audio, sr = k.create(say.spoken(sentence), voice=VOICE, speed=SPEED, lang="en-gb")
            assert sr == SR
            short = min(len(sentence.split()), 14) / 14
            gap = np.zeros(int(((PAUSE if n == len(sentences) - 1 else SENT_PAUSE - .06 + .14 * short) + after) * SR), np.float32)
            cues += captions(sentence, t, len(audio) / SR)
            t += (len(audio) + len(gap)) / SR
            chunks += [audio.astype(np.float32), gap]
        spans.append((start, t))
        if i == 1 or i % 10 == 0 or i == len(paras):
            print(f"[tts] paragraph {i}/{len(paras)} ({t / 60:.1f} min spoken)", flush=True)
    chunks.append(np.zeros(int(TAIL * SR), np.float32))
    return np.concatenate(chunks), spans, cues


def fixed(clip, bed):
    """intro or outro voice over the video's own bed, stereo"""
    x = sf.read(clip + ".wav", dtype="float32")[0]
    return np.repeat((x + bgm.make(bed, len(x)))[:, None], 2, 1)


def level(wav):
    """One gain for the whole video, so that silences stay silent (loudnorm alone would lift them)."""
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", wav, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    now = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1])
    return f"volume={-18 - now:.2f}dB,alimiter=limit=0.79:level=disabled"


def ffmpeg_escape_path(p):
    """Escape file path for ffmpeg filtergraph (handles Windows drive colons and backslashes)."""
    return os.path.abspath(p).replace("\\", "/").replace(":", "\\:")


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


def load_chapters(video_dir, paras, spans, total, use_intro, fps=FPS):
    """Chapters with their place on the film's frame grid, so that the joined pictures are exactly as long as the sound."""
    film_path = os.path.join(video_dir, "film.json")
    if not os.path.exists(film_path):
        raise SystemExit(f"Missing {film_path}: every pixelcore video folder needs film.json")
    with open(film_path, encoding="utf-8") as f:
        chapters = json.load(f).get("chapters") or []
    covered = [i for c in chapters for i in range(c["paras"][0], c["paras"][1] + 1)]
    if covered != list(range(1, len(paras) + 1)):
        raise SystemExit(f"film.json chapters must cover paragraphs 1..{len(paras)} once, in order (got {covered})")

    cut, intro_len = intro_cut(spans) if use_intro else (0.0, 0.0)
    starts = [0.0] + [cut if use_intro and c["paras"][0] == 2 else spans[c["paras"][0] - 1][0] for c in chapters[1:]]
    edge = [round(t * fps) for t in starts] + [int(total * fps)]

    resolved = []
    for idx, ch in enumerate(chapters):
        lo, frames = edge[idx] / fps, edge[idx + 1] - edge[idx]
        if frames < 1:
            raise SystemExit(f"film.json: chapter {idx + 1} has no length")
        first, last = ch["paras"]
        pt = ",".join(f"{max(0.0, spans[p - 1][0] - lo):.2f}".rstrip("0").rstrip(".") for p in range(first, last + 1))
        resolved.append({
            "index": idx,
            "id": ch.get("id") or f"ch{idx + 1:02d}",
            "page": os.path.join(video_dir, ch.get("page", "index.html")),
            "paras": ch["paras"],
            "start": lo,
            "frames": frames,
            "seconds": frames / fps,
            "extra": "&".join(x for x in (ch.get("extra", ""), f"p0={first}", f"pt={pt}") if x),
        })
    return resolved, cut, intro_len


def write_json(path, data):
    with open(path + ".part", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1)
    os.replace(path + ".part", path)


def final_encode(out, chapters, files, cut, total_frames, wav, tmp, w, h, fps, use_intro, cues):
    """Chapters, captions, intro, outro and sound in ONE encode. The chapter files are only an intermediate (see capture_pixelcore.mjs)."""
    joined = os.path.join(tmp, "chapters.txt")
    with open(joined, "w", encoding="utf-8") as f:
        for p in files:
            f.write("file '%s'\n" % os.path.abspath(p).replace("\\", "/").replace("'", "'\\''"))
    length = total_frames / fps
    film = [f"setpts=N/({fps}*TB)", "fade=t=in:st=0:d=1.5"]
    joins = {c["frames_from"] / fps for c in chapters[1:]} | ({cut} if use_intro else set())
    for t in sorted(joins):  # a short dip where one place ends and the next begins
        film += [f"fade=t=out:st={t - DIP:.4f}:d={DIP}:enable='between(t,{t - DIP:.4f},{t - 0.001:.4f})'",
                 f"fade=t=in:st={t:.4f}:d={DIP}:enable='between(t,{t:.4f},{t + DIP:.4f})'"]
    film.append(f"fade=t=out:st={max(0.0, length - 2.0):.3f}:d=2.0")
    if cues is not None:
        ass = os.path.join(tmp, "body.ass")
        write_ass(ass, cues, w, h)
        film.append(f"ass='{ffmpeg_escape_path(ass)}'")
    film = ",".join(film)
    body = ["-f", "concat", "-safe", "0", "-i", joined]
    same = f"scale={w}:{h}:flags=neighbor,setsar=1,format=yuv420p"
    if use_intro:
        n = round(cut * fps)
        inputs = [*body, *body, "-i", INTRO + ".mp4", "-i", OUTRO + ".mp4", "-i", wav]
        graph = (f"[0:v]{film},trim=end_frame={n},setpts=PTS-STARTPTS,{same}[a];"
                 f"[1:v]{film},trim=start_frame={n}:end_frame={total_frames},setpts=PTS-STARTPTS,{same}[b];"
                 f"[2:v]setpts=PTS-STARTPTS,{same}[i];[3:v]setpts=PTS-STARTPTS,{same}[o];"
                 "[a][i][b][o]concat=n=4:v=1:a=0[v]")
        sound = "4:a"
    else:
        inputs, sound = [*body, "-i", wav], "1:a"
        graph = f"[0:v]{film},trim=end_frame={total_frames},{same}[v]"
    part = os.path.splitext(out)[0] + ".part.mp4"
    subprocess.run([
        "ffmpeg", "-loglevel", "error", "-y", *inputs, "-filter_complex", graph, "-map", "[v]", "-map", sound, "-r", str(fps),
        *_video_enc_args(crf=20, preset="veryfast"), "-maxrate", "6000k", "-bufsize", "12000k", "-pix_fmt", "yuv420p",
        "-color_primaries", "bt709", "-colorspace", "bt709", "-color_trc", "bt709",
        "-af", level(wav), "-ar", "48000", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", part,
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
    """[(chapter, file)]: all of them in one browser, because only its first page waits for the shaders. A finished file stays."""
    for ch, _ in todo:
        print(f"[chapter {ch['index'] + 1}] {ch['id']} (paras {ch['paras'][0]}..{ch['paras'][1]}, {ch['seconds']:.1f}s)", flush=True)
    for attempt in (1, 2):
        jobs = os.path.join(tmp_dir, "jobs.json")
        write_json(jobs, [{"page": os.path.relpath(ch["page"], MYSTERY_ROOT), "out": f, "seconds": ch["seconds"], "extra": ch["extra"]}
                          for ch, f in todo if not os.path.exists(f)])
        cmd = ["node", CAPTURE_JS, "--jobs", jobs, "--fps", str(args.fps), "--width", str(w), "--height", str(h)]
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
    ap.add_argument("--models", default=".", help="folder holding kokoro-v1.0.onnx and voices-v1.0.bin")
    ap.add_argument("--bgm", choices=bgm.NAMES, help="default: video.json bgm or least used")
    ap.add_argument("--height", type=int, default=1080)
    ap.add_argument("--fps", type=int, default=FPS)
    ap.add_argument("--voice", help="use this narration file (.npz) instead of the cached one; made when missing")
    ap.add_argument("--voice-only", action="store_true", help="make the narration cache and stop")
    ap.add_argument("--quality", choices=("high", "med", "low"), default="", help="pixelcore GI quality override")
    ap.add_argument("--gpu", default="", help="Chrome GPU backend (d3d11, hardware, vulkan, gl, metal, swiftshader)")
    ap.add_argument("--allow-software", action="store_true", help="allow slow software WebGL2 fallback")
    ap.add_argument("--chapters", type=int, nargs="+", help="render only these 0-based chapter indices into the cache")
    ap.add_argument("--force", action="store_true", help="make the narration and every chapter again, even when nothing changed")
    ap.add_argument("--no-intro-outro", action="store_true", help="skip splicing brand/intro and brand/outro")
    ap.add_argument("--no-captions", action="store_true", help="do not burn subtitles into video")
    ap.add_argument("--deliver", help="also copy MP4, SRT, thumbnail, metadata into this folder (deliver.py)")
    ap.add_argument("--build-id", action="store_true", help="print the id of what this render would be made from, and stop")
    ap.add_argument("--preview", action="store_true", help="serve and open live interactive preview in browser")
    a = ap.parse_args()

    video = os.path.abspath(a.video)
    if a.preview:
        return preview_video(video)
    slug = os.path.basename(video)
    w, h = a.height * 16 // 9, a.height
    script = script_txt.read(script_txt.for_video(video))
    if a.build_id:
        return print(build_id(video, script))
    paras = script_txt.paragraphs(script)
    soundscape.check(video, paras)
    with open(os.path.join(video, "video.json"), encoding="utf-8") as f:
        vmeta = json.load(f)
    took, clock = {}, time.time()

    def stage(name):
        nonlocal clock
        took[name], clock = round(time.time() - clock, 1), time.time()

    # Narration
    cache_dir = store.cache(slug)
    os.makedirs(cache_dir, exist_ok=True)
    holds = soundscape.pauses(video, script, paras, say.sentences)
    voice_path = a.voice or os.path.join(cache_dir, f"voice_{voice_key(paras, holds)}.npz")
    if os.path.exists(voice_path) and not (a.force and not a.voice):
        saved = np.load(voice_path, allow_pickle=True)
        voice, spans, cues = saved["voice"], saved["spans"].tolist(), saved["cues"].tolist()
        if len(spans) != len(paras):
            raise SystemExit(f"{voice_path}: {len(spans)} paragraphs, the script has {len(paras)}")
    else:
        voice, spans, cues = narrate(paras, a.models, holds)
        part = os.path.splitext(voice_path)[0] + ".part.npz"
        np.savez(part, voice=voice, spans=np.array(spans), cues=np.array(cues, dtype=object))
        os.replace(part, voice_path)
    total = len(voice) / SR
    stage("voice")

    is_sample = "script" in vmeta
    use_intro = not a.no_intro_outro and not is_sample
    if use_intro:
        gone = [f for f in (INTRO + ".mp4", INTRO + ".wav", INTRO + ".json", OUTRO + ".mp4", OUTRO + ".wav") if not os.path.exists(f)]
        if gone:
            raise SystemExit(f"missing {gone[0]} (git sparse-checkout add mystery/brand, or --no-intro-outro)")
    chapters, cut, intro_len = load_chapters(video, paras, spans, total, use_intro, a.fps)
    at = 0
    for ch in chapters:
        ch["frames_from"], at = at, at + ch["frames"]
    total_frames = at
    write_json(os.path.join(cache_dir, "timing.json"), {
        "script": hashlib.sha1("\n".join(paras).encode()).hexdigest(),
        "chapters": [{k: c[k] for k in ("id", "paras", "seconds", "extra")} for c in chapters]})
    if a.voice_only:
        return print(f"{voice_path}: {total:.1f}s, {len(paras)} paragraphs")

    # Pictures, one file per chapter
    made_from = digest(picture_sources(video))
    selected = set(a.chapters) if a.chapters is not None else set(range(len(chapters)))
    chapter_files = []
    for ch in chapters:
        key = digest(ch["seconds"], ch["extra"], a.quality, made_from)
        ch_mp4 = os.path.join(cache_dir, f"{ch['id']}_{w}x{h}_{a.fps}fps_{key}.mp4")
        chapter_files.append(ch_mp4)
        if a.force and ch["index"] in selected and os.path.exists(ch_mp4):
            os.remove(ch_mp4)
    todo = [(ch, f) for ch, f in zip(chapters, chapter_files) if ch["index"] in selected and not os.path.exists(f)]
    print(f"{len(selected) - len(todo)} chapter(s) from the cache, {len(todo)} to render", flush=True)
    if todo:
        render_chapters(todo, w, h, a, cache_dir)
    stage("pictures")
    if a.chapters is not None:
        return print("\n".join(chapter_files[i] for i in sorted(selected)))

    # Sound, then everything in one encode
    bed = a.bgm or vmeta.get("bgm")
    if not bed:
        raise SystemExit(f"{slug}: video.json has no bgm (new_episode.py picks one)")
    out = os.path.abspath(a.out or os.path.join(store.out(), slug + ".mp4"))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with tempfile.TemporaryDirectory(dir=cache_dir, prefix="tmp_") as tmp:
        wav = os.path.join(tmp, "mix.wav")
        sound = soundscape.mix(video, script, paras, voice, spans, cues, bed)[:round(total_frames / a.fps * SR)]
        seconds, final_cues = total_frames / a.fps, cues
        if use_intro:
            at = round(cut * SR)
            sound = np.concatenate([sound[:at], fixed(INTRO, bed), sound[at:], fixed(OUTRO, bed)])
            for edge in (at, at + round(intro_len * SR)):
                k = np.abs(np.arange(-1200, 1200)) / 1200
                sound[edge - 1200:edge + 1200] *= k[:, None].astype(np.float32)
            seconds = len(sound) / SR
            with open(INTRO + ".json", encoding="utf-8") as f:
                said = [(x + cut, y + cut, line) for x, y, line in json.load(f)["cues"]]
            final_cues = [c for c in cues if c[0] < cut] + said + [(x + intro_len, y + intro_len, line) for x, y, line in cues if x >= cut]
        sf.write(wav, np.clip(sound, -1, 1), SR)
        stage("sound")
        part = final_encode(out, chapters, chapter_files, cut, total_frames, wav, tmp, w, h, a.fps, use_intro, None if a.no_captions else cues)
        verify(part, seconds)
        os.replace(part, out)
        write_srt(os.path.splitext(out)[0] + ".srt", final_cues)
        stage("encode")

    for old in glob.glob(os.path.join(glob.escape(cache_dir), "*.mp4")) + glob.glob(os.path.join(glob.escape(cache_dir), "voice_*.npz")):
        if os.path.abspath(old) not in {os.path.abspath(f) for f in [*chapter_files, voice_path]}:
            os.remove(old)  # made from an older version of the episode

    if a.deliver:
        subprocess.run([sys.executable, os.path.join(BUILD_DIR, "deliver.py"), video, voice_path, out, a.deliver,
                        "--build-id", build_id(video, script)] + ([] if use_intro else ["--no-intro"]), check=True)
        stage("deliver")

    print("timing " + json.dumps({"slug": slug, "film_seconds": round(seconds, 1), **took}))
    print(f"OK {out}: {seconds:.1f}s ({len(chapters)} chapter(s), bgm {bed}, intro/outro={'yes' if use_intro else 'no'})")


if __name__ == "__main__":
    main()
