#!/usr/bin/env python3
"""Calm renderer for Miya's Exit Interview. Uses nothing from the Note pipeline.
usage: render.py <video dir> <out.mp4> [--models DIR] [--height 1080]
<video dir> holds shots.json and art/*.svg; the narration is part 1 of its script in scripts/daily/used/ (tools/script_txt.py). Needs kokoro-onnx, soundfile, numpy, pillow, playwright, ffmpeg.
"""
import argparse
import json
import multiprocessing as mp
import os
import re
import subprocess
import sys
import tempfile

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bgm  # noqa: E402
import motion  # noqa: E402
import say  # noqa: E402
import script_txt  # noqa: E402
import soundscape  # noqa: E402

VOICE, SPEED, PAUSE, SR = "bm_george", 0.85, 0.75, 24000
FPS, XFADE, ZOOM = 24, 3.0, 0.08
LEAD, TAIL = 1.5, 4.0
SENT_PAUSE = 0.3
OUTRO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "brand", "outro", "outro")  # .mp4 and .wav, tools/build/outro.py
INTRO = os.path.join(os.path.dirname(OUTRO), "..", "intro", "intro")  # .mp4, .wav and .json (captions), tools/build/intro.py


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
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", "DejaVuSerif.ttf"):
        try:
            return ImageFont.truetype(f, round(h * 0.034))
        except OSError:
            pass
    return ImageFont.load_default(round(h * 0.034))


def intro_cut(spans):
    """(second where the fixed intro goes in: the pause after the first paragraph, its length)"""
    return round((spans[0][1] - PAUSE / 2) * FPS) / FPS, json.load(open(INTRO + ".json"))["seconds"]


def write_srt(path, cues):
    def ts(x):
        ms = int(round(x * 1000))
        return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    with open(path, "w", encoding="utf-8") as f:
        for i, (a, b, text) in enumerate(cues, 1):
            f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{text}\n\n")


def narrate(paras, models, holds=()):
    from kokoro_onnx import Kokoro
    k = Kokoro(os.path.join(models, "kokoro-v1.0.onnx"), os.path.join(models, "voices-v1.0.bin"))
    chunks, spans, cues, t = [np.zeros(int(LEAD * SR), np.float32)], [], [], LEAD
    holds = dict(holds)
    for i, p in enumerate(paras, 1):
        before = holds.get((i, 0), (0, 0))[0]
        if before:  # the silence belongs to the picture of the paragraph before
            chunks.append(np.zeros(int(before * SR), np.float32))
            t += int(before * SR) / SR
            if spans:  # before the very first sentence there is only the lead-in
                spans[-1] = (spans[-1][0], t)
        start, sentences = t, say.sentences(p)
        for n, sentence in enumerate(sentences):
            before, after = holds.get((i, n), (0, 0))
            if n and before:
                chunks.append(np.zeros(int(before * SR), np.float32))
                t += int(before * SR) / SR
            audio, sr = k.create(say.spoken(sentence), voice=VOICE, speed=SPEED, lang="en-gb")
            assert sr == SR
            short = min(len(sentence.split()), 14) / 14  # short sentences follow each other faster
            gap = np.zeros(int(((PAUSE if n == len(sentences) - 1 else SENT_PAUSE - .06 + .14 * short) + after) * SR), np.float32)
            cues += captions(sentence, t, len(audio) / SR)
            t += (len(audio) + len(gap)) / SR
            chunks += [audio.astype(np.float32), gap]
        spans.append((start, t))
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


def rasterize(files, w, h):
    from playwright.sync_api import sync_playwright
    exe = "/opt/pw-browsers/chromium"
    out = []
    with sync_playwright() as p:
        browser = p.chromium.launch(**({"executable_path": exe} if os.path.exists(exe) else {}))
        page = browser.new_page(viewport={"width": w, "height": h})
        for f in files:
            src = open(f, encoding="utf-8").read().replace('width="1920" height="1080"', f'width="{w}" height="{h}"')
            out.append(motion.rasterize(page, src, w, h))
        browser.close()
    return out


def frame(img, move, u):
    """Sub-pixel slow camera move; u runs 0..1 over the shot."""
    w, h = img.size
    z = 1 + ZOOM * {"in": u, "out": 1 - u}.get(move, 0.75)
    cw, ch = w / z, h / z
    x, y = (w - cw) / 2, (h - ch) / 2
    if move == "right":
        x = (w - cw) * u
    elif move == "left":
        x = (w - cw) * (1 - u)
    elif move == "down":
        y = (h - ch) * u
    return img.transform((w, h), Image.AFFINE, (cw / w, 0, x, 0, ch / h, y), Image.BILINEAR)


SCENE = {}


def compose(n):
    images, shots, starts, ends, total = (SCENE[k] for k in ("images", "shots", "starts", "ends", "total"))
    t = n / FPS
    i = 0
    while i + 1 < len(shots) and t >= ends[i]:
        i += 1

    def shot(j):
        u = (t - starts[j] + XFADE / 2) / (ends[j] - starts[j] + XFADE)
        u = min(max(u, 0), 1)
        return frame(motion.scene(images[j], t - starts[j] + XFADE / 2, u), shots[j]["move"], u)
    im = shot(i)
    cut = SCENE["cut"]
    if i and t < starts[i] + XFADE / 2 and starts[i] != cut:
        im = Image.blend(shot(i - 1), im, (t - starts[i]) / XFADE + 0.5)
    elif i + 1 < len(shots) and t > ends[i] - XFADE / 2 and ends[i] != cut:
        im = Image.blend(im, shot(i + 1), (t - ends[i]) / XFADE + 0.5)
    for start, end, text in SCENE["cues"]:
        if start <= t < end:
            im = im.copy()
            w, h = im.size
            ImageDraw.Draw(im).text((w / 2, h * 0.92), text, font=SCENE["font"], anchor="mm", fill=(226, 214, 186),
                                    stroke_width=max(2, h // 360), stroke_fill=(3, 4, 6))
            break
    edge = min(t / 2, (total - t) / 2, abs(t - cut))  # dark on both sides of the intro
    if edge < 1:
        im = Image.blend(Image.new("RGB", im.size), im, max(edge, 0))
    return im.tobytes()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("out")
    ap.add_argument("--models", default=".")
    ap.add_argument("--bgm", choices=bgm.NAMES, help="default: least used (videos/bgm_log.txt)")
    ap.add_argument("--height", type=int, default=1080)
    ap.add_argument("--voice", help="narration cache (.npz); made when missing")
    ap.add_argument("--voice-only", action="store_true", help="make the narration cache and stop")
    ap.add_argument("--part", type=float, nargs=2, metavar=("FROM", "TO"), help="render only these seconds, picture only")
    ap.add_argument("--join", nargs="+", metavar="MP4", help="join rendered parts with the intro and the outro, add the sound")
    a = ap.parse_args()
    w, h = a.height * 16 // 9, a.height
    script = script_txt.read(script_txt.for_video(a.video))
    paras = script_txt.paragraphs(script)
    soundscape.check(a.video, paras)
    if a.voice and os.path.exists(a.voice):
        saved = np.load(a.voice, allow_pickle=True)
        voice, spans, cues = saved["voice"], saved["spans"].tolist(), saved["cues"].tolist()
    else:
        voice, spans, cues = narrate(paras, a.models, soundscape.pauses(a.video, script, paras, say.sentences))
        if a.voice:
            np.savez(a.voice, voice=voice, spans=np.array(spans), cues=np.array(cues, dtype=object))
    total = len(voice) / SR
    if a.voice_only:
        return print(f"{a.voice}: {total:.1f}s, {len(paras)} paragraphs")
    shots = json.load(open(os.path.join(a.video, "shots.json")))
    covered = [i for s in shots for i in range(s["paras"][0], s["paras"][1] + 1)]
    if covered != list(range(1, len(paras) + 1)):
        raise SystemExit(f"shots.json must cover paragraphs 1..{len(paras)} once, in order")
    video = os.path.abspath(a.video)
    bed = a.bgm or "drone" if a.part else a.bgm or bgm.pick(os.path.basename(video), os.path.join(os.path.dirname(video), "bgm_log.txt"))
    starts = [0.0] + [spans[s["paras"][0] - 1][0] for s in shots[1:]]
    cut, intro_len = intro_cut(spans)
    starts = [cut if s["paras"][0] == 2 else t for s, t in zip(shots, starts)]
    # a list of pictures shares its paragraphs' time equally
    cuts = []
    for s, lo, hi in zip(shots, starts, starts[1:] + [total]):
        arts = s["art"] if isinstance(s["art"], list) else [s["art"]]
        cuts += [(dict(s, art=art), lo + (hi - lo) * i / len(arts)) for i, art in enumerate(arts)]
    shots, starts = [s for s, _ in cuts], [t for _, t in cuts]
    ends = starts[1:] + [total]
    if a.join:
        with tempfile.TemporaryDirectory() as tmp:
            wav, lst = os.path.join(tmp, "mix.wav"), os.path.join(tmp, "list.txt")
            at = round(cut * SR)
            both = soundscape.mix(a.video, script, paras, voice, spans, cues, bed)
            sound = np.concatenate([both[:at], fixed(INTRO, bed), both[at:round(int(total * FPS) / FPS * SR)], fixed(OUTRO, bed)])
            for edge in (at, at + round(intro_len * SR)):  # no click at the two cuts
                k = np.abs(np.arange(-1200, 1200)) / 1200
                sound[edge - 1200:edge + 1200] *= k[:, None].astype(np.float32)
            sf.write(wav, np.clip(sound, -1, 1), SR)
            # the first part is cut in two (encoded again), the intro goes between
            n, halves = round(cut * FPS), [os.path.join(tmp, f"{x}.mp4") for x in "ab"]
            for trim, half in zip((f"end_frame={n}", f"start_frame={n}"), halves):
                subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", a.join[0], "-vf", f"trim={trim},setpts=PTS-STARTPTS", "-c:v", "libx264", "-preset", "veryfast",
                                "-crf", "21", "-maxrate", "6000k", "-bufsize", "12000k", "-pix_fmt", "yuv420p", "-an", half], check=True)
                if not float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", half]) or 0):
                    raise SystemExit("the intro does not fall inside the first part")
            with open(lst, "w") as f:
                f.writelines(f"file '{os.path.abspath(p)}'\n" for p in [halves[0], INTRO + ".mp4", halves[1], *a.join[1:], OUTRO + ".mp4"])
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav, "-c:v", "copy",
                            "-af", level(wav), "-ar", "48000", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", a.out], check=True)
        said = [(x + cut, y + cut, line) for x, y, line in json.load(open(INTRO + ".json"))["cues"]]
        cues = [c for c in cues if c[0] < cut] + said + [(x + intro_len, y + intro_len, line) for x, y, line in cues if x >= cut]
        write_srt(os.path.splitext(a.out)[0] + ".srt", cues)
        return print(f"{a.out}: {total:.1f}s + intro + outro, {len(shots)} stills, bgm {bed}")
    lo, hi = a.part or (0.0, total)
    need = [i for i in range(len(shots)) if starts[i] - XFADE < hi and ends[i] + XFADE > lo]
    images = dict(zip(need, rasterize([os.path.join(a.video, "art", shots[i]["art"]) for i in need], w, h)))
    with tempfile.TemporaryDirectory() as tmp:
        wav = os.path.join(tmp, "mix.wav")
        sound = ["-i", wav, "-af", "loudnorm=I=-18:TP=-2", "-ar", "48000", "-c:a", "aac", "-b:a", "160k", "-shortest"]
        if a.part:
            sound = ["-an"]  # parts are joined later, see --join
        else:
            sf.write(wav, np.clip(soundscape.mix(a.video, script, paras, voice, spans, cues, bed), -1, 1), SR)
        ff = subprocess.Popen(
            ["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}",
             "-r", str(FPS), "-i", "-", *sound[:2 if sound[0] == "-i" else 0], "-c:v", "libx264", "-preset", "veryfast",
             "-crf", "25", "-maxrate", "4000k", "-bufsize", "8000k", "-pix_fmt", "yuv420p",
             *sound[2 if sound[0] == "-i" else 0:], a.out], stdin=subprocess.PIPE)
        write_srt(os.path.splitext(a.out)[0] + ".srt", cues)
        SCENE.update(cues=cues, font=caption_font(h), images=images, shots=shots, starts=starts, ends=ends, total=total, cut=cut)
        # frames are computed in parallel and written in order
        with mp.get_context("fork").Pool(os.cpu_count()) as pool:
            for raw in pool.imap(compose, range(round(lo * FPS), min(round(hi * FPS), int(total * FPS))), chunksize=8):
                ff.stdin.write(raw)
        ff.stdin.close()
        if ff.wait():
            raise SystemExit("ffmpeg failed")
    print(f"{a.out}: {total:.1f}s, {len(shots)} stills, bgm {bed}")


if __name__ == "__main__":
    main()
