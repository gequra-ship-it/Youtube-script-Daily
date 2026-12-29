#!/usr/bin/env python3
"""Pixelcore Local GPU Continuous-Film Renderer for Miya's Exit Interview (Plan B).

Usage:
  render.py <video dir> <out.mp4> [--models DIR] [--voice voice.npz] [--voice-only]
            [--height 1080] [--fps 24] [--bgm NAME] [--quality high|med|low]
            [--gpu d3d11|hardware|vulkan|gl|metal|swiftshader] [--allow-software]
            [--chapters 0 1 ...] [--force] [--no-intro-outro] [--no-captions]
            [--deliver OUT_DIR] [--preview]

<video dir> holds film.json (chapter list covering paragraphs 1..N once, in order)
and one or more pixelcore chapter pages (e.g. index.html + scene.js).
Narration is part 1 of the script in scripts/daily/used/ (or video.json["script"] for samples).
Needs: Node.js 22+, Chrome/Edge (hardware WebGL2), ffmpeg, Python 3 + kokoro-onnx, soundfile, numpy.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import webbrowser

import numpy as np
import soundfile as sf
from PIL import ImageFont

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bgm  # noqa: E402
import say  # noqa: E402
import script_txt  # noqa: E402
import soundscape  # noqa: E402

VOICE, SPEED, PAUSE, SR = "bm_george", 0.85, 0.75, 24000
FPS, XFADE = 24, 1.5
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
    import glob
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


def load_chapters(video_dir, paras, spans, total, use_intro):
    film_path = os.path.join(video_dir, "film.json")
    if not os.path.exists(film_path):
        raise SystemExit(f"Missing {film_path}: every pixelcore video folder needs film.json")
    cfg = json.load(open(film_path, encoding="utf-8"))
    chapters = cfg.get("chapters") or []
    covered = [i for c in chapters for i in range(c["paras"][0], c["paras"][1] + 1)]
    if covered != list(range(1, len(paras) + 1)):
        raise SystemExit(f"film.json chapters must cover paragraphs 1..{len(paras)} once, in order (got {covered})")

    cut, intro_len = intro_cut(spans) if use_intro and os.path.exists(INTRO + ".json") else (0.0, 0.0)
    starts = [0.0] + [spans[c["paras"][0] - 1][0] for c in chapters[1:]]
    if use_intro:
        starts = [cut if c["paras"][0] == 2 else t for c, t in zip(chapters, starts)]
    ends = starts[1:] + [total]

    resolved = []
    for idx, (ch, lo, hi) in enumerate(zip(chapters, starts, ends)):
        resolved.append({
            "index": idx,
            "id": ch.get("id") or f"ch{idx + 1:02d}",
            "page": os.path.join(video_dir, ch.get("page", "index.html")),
            "paras": ch["paras"],
            "start": lo,
            "end": hi,
            "seconds": max(0.5, hi - lo),
            "extra": ch.get("extra", ""),
        })
    return resolved, cut, intro_len


def render_chapter(ch, out_mp4, w, h, fps, args):
    rel_page = os.path.relpath(ch["page"], MYSTERY_ROOT)
    cmd = [
        "node", CAPTURE_JS, rel_page,
        "--out", out_mp4,
        "--seconds", f"{ch['seconds']:.3f}",
        "--fps", str(fps),
        "--width", str(w),
        "--height", str(h),
    ]
    if args.quality:
        cmd += ["--quality", args.quality]
    if args.gpu:
        cmd += ["--gpu", args.gpu]
    if args.allow_software:
        cmd += ["--allow-software"]
    if ch["extra"]:
        cmd += ["--extra", ch["extra"]]
    print(f"[chapter {ch['index'] + 1}] {ch['id']} (paras {ch['paras'][0]}..{ch['paras'][1]}, {ch['seconds']:.1f}s)")
    subprocess.run(cmd, check=True)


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
    ap.add_argument("video", help="video directory (e.g. videos/knock-sample)")
    ap.add_argument("out", nargs="?", default="", help="output MP4 path (omit with --preview)")
    ap.add_argument("--models", default=".", help="folder holding kokoro-v1.0.onnx and voices-v1.0.bin")
    ap.add_argument("--bgm", choices=bgm.NAMES, help="default: video.json bgm or least used")
    ap.add_argument("--height", type=int, default=1080)
    ap.add_argument("--fps", type=int, default=FPS)
    ap.add_argument("--voice", help="narration cache (.npz); made when missing")
    ap.add_argument("--voice-only", action="store_true", help="make the narration cache and stop")
    ap.add_argument("--quality", choices=("high", "med", "low"), default="", help="pixelcore GI quality override")
    ap.add_argument("--gpu", default="", help="Chrome GPU backend (d3d11, hardware, vulkan, gl, metal, swiftshader)")
    ap.add_argument("--allow-software", action="store_true", help="allow slow software WebGL2 fallback")
    ap.add_argument("--chapters", type=int, nargs="+", help="render only these 0-based chapter indices into .cache/")
    ap.add_argument("--force", action="store_true", help="re-render cached chapter MP4s")
    ap.add_argument("--no-intro-outro", action="store_true", help="skip splicing brand/intro and brand/outro")
    ap.add_argument("--no-captions", action="store_true", help="do not burn subtitles into video")
    ap.add_argument("--deliver", help="also copy MP4, SRT, thumbnail, metadata into this folder (deliver.py)")
    ap.add_argument("--preview", action="store_true", help="serve and open live interactive preview in browser")
    a = ap.parse_args()

    video = os.path.abspath(a.video)
    if a.preview:
        return preview_video(video)
    if not a.out and not a.voice_only:
        raise SystemExit("Specify <out.mp4> (or --voice-only / --preview)")

    w, h = a.height * 16 // 9, a.height
    script = script_txt.read(script_txt.for_video(video))
    paras = script_txt.paragraphs(script)
    soundscape.check(video, paras)

    voice_path = a.voice or os.path.join(video, ".cache", "voice.npz")
    if os.path.exists(voice_path):
        saved = np.load(voice_path, allow_pickle=True)
        voice, spans, cues = saved["voice"], saved["spans"].tolist(), saved["cues"].tolist()
    else:
        os.makedirs(os.path.dirname(os.path.abspath(voice_path)), exist_ok=True)
        voice, spans, cues = narrate(paras, a.models, soundscape.pauses(video, script, paras, say.sentences))
        np.savez(voice_path, voice=voice, spans=np.array(spans), cues=np.array(cues, dtype=object))

    total = len(voice) / SR
    if a.voice_only:
        return print(f"{voice_path}: {total:.1f}s, {len(paras)} paragraphs")

    vmeta = json.load(open(os.path.join(video, "video.json"), encoding="utf-8"))
    is_sample = "script" in vmeta
    use_intro = (not a.no_intro_outro) and (not is_sample) and os.path.exists(INTRO + ".mp4") and os.path.exists(OUTRO + ".mp4")
    bed = a.bgm or vmeta.get("bgm") or bgm.pick(os.path.basename(video), os.path.join(os.path.dirname(video), "bgm_log.txt"))

    chapters, cut, intro_len = load_chapters(video, paras, spans, total, use_intro)
    cache_dir = os.path.join(video, ".cache")
    os.makedirs(cache_dir, exist_ok=True)

    # Render requested (or missing) chapters via hardware GPU
    selected = set(a.chapters) if a.chapters is not None else set(range(len(chapters)))
    chapter_files = []
    for ch in chapters:
        ch_mp4 = os.path.join(cache_dir, f"{ch['id']}_{w}x{h}_{a.fps}fps.mp4")
        chapter_files.append(ch_mp4)
        if ch["index"] in selected and (a.force or not os.path.exists(ch_mp4)):
            render_chapter(ch, ch_mp4, w, h, a.fps, a)

    if a.chapters is not None:
        return print(f"Rendered chapters {sorted(selected)} into {cache_dir}")

    # Assemble continuous master video + subtitles + soundscape + optional intro/outro
    with tempfile.TemporaryDirectory() as tmp:
        raw_list = os.path.join(tmp, "chapters.txt")
        with open(raw_list, "w", encoding="utf-8") as f:
            for p in chapter_files:
                f.write(f"file '{os.path.abspath(p)}'\n")

        body_mp4 = os.path.join(tmp, "body.mp4")
        vf_parts = [f"fade=t=in:st=0:d=1.5", f"fade=t=out:st={max(0.0, total - 2.0):.3f}:d=2.0"]
        if not a.no_captions:
            ass_path = os.path.join(tmp, "body.ass")
            write_ass(ass_path, cues, w, h)
            vf_parts.append(f"ass='{ffmpeg_escape_path(ass_path)}'")

        bt709 = ["-color_primaries", "bt709", "-colorspace", "bt709", "-color_trc", "bt709"]
        enc = _video_enc_args(crf=20, preset="veryfast")
        subprocess.run([
            "ffmpeg", "-loglevel", "error", "-y",
            "-f", "concat", "-safe", "0", "-i", raw_list,
            "-vf", ",".join(vf_parts),
            "-t", f"{total:.3f}",
            *enc,
            "-maxrate", "6000k", "-bufsize", "12000k", "-pix_fmt", "yuv420p", *bt709, "-an",
            body_mp4,
        ], check=True)

        wav = os.path.join(tmp, "mix.wav")
        both = soundscape.mix(video, script, paras, voice, spans, cues, bed)

        if use_intro:
            at = round(cut * SR)
            sound = np.concatenate([
                both[:at],
                fixed(INTRO, bed),
                both[at:round(int(total * a.fps) / a.fps * SR)],
                fixed(OUTRO, bed),
            ])
            for edge in (at, at + round(intro_len * SR)):
                k = np.abs(np.arange(-1200, 1200)) / 1200
                sound[edge - 1200:edge + 1200] *= k[:, None].astype(np.float32)
            sf.write(wav, np.clip(sound, -1, 1), SR)

            n = round(cut * a.fps)
            halves = [os.path.join(tmp, "a.mp4"), os.path.join(tmp, "b.mp4")]
            for trim, half in zip((f"end_frame={n}", f"start_frame={n}"), halves):
                subprocess.run([
                    "ffmpeg", "-loglevel", "error", "-y", "-i", body_mp4,
                    "-vf", f"trim={trim},setpts=PTS-STARTPTS",
                    *enc,
                    "-maxrate", "6000k", "-bufsize", "12000k", "-pix_fmt", "yuv420p", *bt709, "-an",
                    half,
                ], check=True)
            final_list = os.path.join(tmp, "final.txt")
            with open(final_list, "w", encoding="utf-8") as f:
                for p in (halves[0], INTRO + ".mp4", halves[1], OUTRO + ".mp4"):
                    f.write(f"file '{os.path.abspath(p)}'\n")
            subprocess.run([
                "ffmpeg", "-loglevel", "error", "-y",
                "-f", "concat", "-safe", "0", "-i", final_list,
                "-i", wav, "-c:v", "copy", *bt709,
                "-af", level(wav), "-ar", "48000", "-c:a", "aac", "-b:a", "160k",
                "-movflags", "+faststart", a.out,
            ], check=True)

            said = [(x + cut, y + cut, line) for x, y, line in json.load(open(INTRO + ".json"))["cues"]]
            final_cues = [c for c in cues if c[0] < cut] + said + [(x + intro_len, y + intro_len, line) for x, y, line in cues if x >= cut]
        else:
            sf.write(wav, np.clip(both, -1, 1), SR)
            subprocess.run([
                "ffmpeg", "-loglevel", "error", "-y",
                "-i", body_mp4, "-i", wav, "-c:v", "copy", *bt709,
                "-af", level(wav), "-ar", "48000", "-c:a", "aac", "-b:a", "160k",
                "-shortest", "-movflags", "+faststart", a.out,
            ], check=True)
            final_cues = cues

        write_srt(os.path.splitext(a.out)[0] + ".srt", final_cues)

    # Verify A/V stream parity (nano-code2video defensive floor)
    durs = [float(x) for x in subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "stream=duration", "-of", "csv=p=0", a.out],
        text=True,
    ).split()]
    if len(durs) >= 2 and abs(durs[0] - durs[1]) > 0.45:
        raise SystemExit(f"A/V duration mismatch in {a.out}: video={durs[0]:.2f}s audio={durs[1]:.2f}s")

    if a.deliver:
        subprocess.run([sys.executable, os.path.join(BUILD_DIR, "deliver.py"), video, voice_path, a.out, a.deliver], check=True)

    print(f"OK {a.out}: {total:.1f}s ({len(chapters)} pixelcore chapter(s), bgm {bed}, intro/outro={'yes' if use_intro else 'no'})")


if __name__ == "__main__":
    main()
