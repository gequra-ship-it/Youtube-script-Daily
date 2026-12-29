#!/usr/bin/env python3
"""One-call A/V parity, loudness, and BT.709 color QA for Miya's Note (ported from NVlabs/nanolize).

Usage:
  python3 note/tools/check/av_qa.py <video.mp4> [--max-drift 0.35] [--retag-bt709 <out.mp4>]
"""
import argparse
import json
import re
import subprocess


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mp4", help="input MP4 to verify")
    ap.add_argument("--max-drift", type=float, default=0.35, help="max allowed A/V duration difference (seconds)")
    ap.add_argument("--retag-bt709", default="", help="optional remux output path with explicit BT.709 color metadata (lossless copy)")
    a = ap.parse_args()

    probe = json.loads(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", a.mp4],
        text=True,
    ))
    v = next((s for s in probe["streams"] if s.get("codec_type") == "video"), None)
    au = next((s for s in probe["streams"] if s.get("codec_type") == "audio"), None)
    if not v:
        raise SystemExit(f"av_qa: FAIL no video stream in {a.mp4}")

    vd = float(v.get("duration") or probe["format"].get("duration") or 0)
    ad = float(au.get("duration") or 0) if au else 0.0
    drift = abs(vd - ad) if au else 0.0

    mean_db, max_db = None, None
    if au:
        log = subprocess.run(
            ["ffmpeg", "-hide_banner", "-i", a.mp4, "-af", "volumedetect", "-f", "null", "-"],
            capture_output=True, text=True,
        ).stderr
        m1 = re.search(r"mean_volume:\s*(-?[\d.]+)\s*dB", log)
        m2 = re.search(r"max_volume:\s*(-?[\d.]+)\s*dB", log)
        mean_db = float(m1.group(1)) if m1 else None
        max_db = float(m2.group(1)) if m2 else None

    color = v.get("color_space") or "unspecified"
    print(f"av_qa {a.mp4}:")
    print(f"  video: {v.get('width')}x{v.get('height')} @ {v.get('r_frame_rate')} {v.get('codec_name')} {v.get('pix_fmt')} color={color} dur={vd:.2f}s")
    if au:
        print(f"  audio: {au.get('codec_name')} {au.get('sample_rate')}Hz {au.get('channels')}ch dur={ad:.2f}s drift={drift:.3f}s mean={mean_db}dB peak={max_db}dB")

    errs = []
    if au and drift > a.max_drift:
        errs.append(f"A/V drift {drift:.3f}s > {a.max_drift}s")
    if au and mean_db is not None and mean_db < -60.0:
        errs.append(f"audio appears silent (mean {mean_db} dB)")
    if errs:
        raise SystemExit("av_qa: FAIL " + "; ".join(errs))

    if a.retag_bt709:
        subprocess.run([
            "ffmpeg", "-loglevel", "error", "-y", "-i", a.mp4,
            "-c", "copy",
            "-bsf:v", "h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1",
            "-color_primaries", "bt709", "-colorspace", "bt709", "-color_trc", "bt709",
            "-movflags", "+faststart", a.retag_bt709,
        ], check=True)
        print(f"  retagged BT.709 -> {a.retag_bt709}")
    print("av_qa: OK")


if __name__ == "__main__":
    main()
