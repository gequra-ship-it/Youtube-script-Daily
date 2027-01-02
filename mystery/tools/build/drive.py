#!/usr/bin/env python3
"""Films go to Google Drive: "Video & Thumbnail/<dest of video.json>/", files of the same name are replaced.
usage: drive.py push <video dir> <folder> [--to TARGET] [--keep]    copies, compares every file with what arrived, then notes the film in
                                                                   <out>/delivered.json and frees the work drive (cache, film, folder)
       drive.py pull <video dir> <folder> [--to TARGET]            brings the files back (the YouTube step)
       drive.py ready <video dir> [--to TARGET]                    rclone is there and the target answers: asked before hours of work (reads only)
       drive.py state <video dir>                                  prints "same" when this very film was delivered, else "new"
TARGET: gdrive: (default) or a local folder, for a test without Drive.
env RCLONE_CONF: the rclone config (Actions); without it rclone's own config of this PC is used. It is never printed.
Nothing is deleted before the copy has been compared: after a failure the same command, or the whole render, goes on from the cache.
"""
import argparse
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import store  # noqa: E402

ROOT_ID = "1lBexNbmVvKNahw56d-s2rUVR5Qp76V3i"
# the shared rclone app key runs into "requests per minute" at busy hours: wait and go on
PATIENT = ["--retries", "12", "--retries-sleep", "2m", "--low-level-retries", "3", "--timeout", "3m"]
FILES = (".mp4", ".srt", "_metadata.txt", "_thumbnail.png")


def rclone():
    for f in (shutil.which("rclone"), "D:\\Mystery-Work\\bin\\rclone.exe", "C:\\actions-runner\\bin\\rclone.exe"):
        if f and os.path.exists(f):
            return f
    sys.exit("rclone not found (winget install Rclone.Rclone, or rclone.exe in D:\\Mystery-Work\\bin)")


def dest(video):
    with open(os.path.join(video, "video.json"), encoding="utf-8") as f:
        d = json.load(f)["dest"]
    if not re.fullmatch(r"Miya's Exit Interview/\d{2,3}_[a-z0-9-]+", d):
        sys.exit(f"bad dest in video.json: {d}")
    return d


class Target:
    """rclone with the right config; the config file of Actions lives only as long as this block"""

    def __init__(self, to, video):
        self.drive, self.conf = to == "gdrive:", None
        self.path = f"gdrive:{dest(video)}/" if self.drive else os.path.join(os.path.abspath(to), *dest(video).split("/"))

    def __enter__(self):
        secret = os.environ.pop("RCLONE_CONF", "")
        if self.drive and secret:
            fd, self.conf = tempfile.mkstemp(prefix="rclone_", suffix=".conf")
            with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
                f.write(secret)
        return self

    def __exit__(self, *_):
        if self.conf:
            os.remove(self.conf)

    def run(self, *args, quiet=False):
        own = ["--config", self.conf] if self.conf else [] if self.drive else ["--config", ""]
        own += ["--drive-root-folder-id", ROOT_ID, "--drive-chunk-size", "64M", *PATIENT] if self.drive else []
        for wait in (60, 120, 300, 0):  # --retries does not cover a listing: one busy minute of Google must not lose a film
            code = subprocess.run([rclone(), *args, *own], stdout=subprocess.DEVNULL if quiet else None).returncode
            if not code or not self.drive or args[0] not in ("lsf", "lsl") or not wait:
                break
            print(f"rclone {args[0]}: Drive is busy, again in {wait} s", flush=True)
            time.sleep(wait)
        if code:
            sys.exit(f"rclone {args[0]}: exit {code}")


def delivered():
    path = os.path.join(store.out(), "delivered.json")
    if not os.path.exists(path):
        return path, {}
    with open(path, encoding="utf-8") as f:
        return path, json.load(f)


def film_id(video):
    import render  # (needs numpy and the rest: only where films are made)
    import script_txt
    return render.build_id(video, script_txt.read(script_txt.for_video(video)))


def complete(slug, folder):
    gone = [slug + e for e in FILES if not os.path.exists(os.path.join(folder, slug + e)) or not os.path.getsize(os.path.join(folder, slug + e))]
    if gone:
        sys.exit(f"{folder}: missing or empty: {', '.join(gone)}")


def clean(slug, folder):
    """What the film was made from. timing.json stays: contact_sheet.mjs and film_check.mjs use it for the next version."""
    cache, out = glob.escape(store.cache(slug)), os.path.join(store.out(), slug)
    gone = [f for f in glob.glob(os.path.join(cache, "*")) if os.path.basename(f) != "timing.json"]
    gone += [out + ".mp4", out + ".srt", *(os.path.join(folder, slug + e) for e in FILES)]
    freed = 0
    for f in gone:
        if os.path.isdir(f):
            shutil.rmtree(f, ignore_errors=True)
        elif os.path.exists(f):
            freed += os.path.getsize(f) if os.stat(f).st_nlink == 1 else 0
            os.remove(f)
    if os.path.isdir(folder) and not os.listdir(folder):
        os.rmdir(folder)
    print(f"cleaned up: {freed / 2 ** 30:.2f} GB freed")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("what", choices=("push", "pull", "ready", "state"))
    ap.add_argument("video")
    ap.add_argument("folder", nargs="?")
    ap.add_argument("--to", default="gdrive:")
    ap.add_argument("--keep", action="store_true", help="push: leave cache and films on the work drive")
    a = ap.parse_args()
    video = os.path.abspath(a.video)
    slug = os.path.basename(video)
    if a.what == "state":
        return print("same" if delivered()[1].get(slug, {}).get("build") == film_id(video) else "new")
    if a.what == "ready":
        with Target(a.to, video) as t:
            if t.drive:
                t.run("lsf", "gdrive:", "--max-depth", "1", "--dirs-only", quiet=True)
            else:
                rclone(), os.makedirs(a.to, exist_ok=True)
        return print(f"{a.to} answers")
    if not a.folder:
        ap.error("which folder?")
    folder = os.path.abspath(a.folder)
    if a.what == "pull":
        with Target(a.to, video) as t:
            t.run("copy", t.path, folder)
        return complete(slug, folder)

    complete(slug, folder)
    made, size = film_id(video), os.path.getsize(os.path.join(folder, slug + ".mp4"))
    with Target(a.to, video) as t:
        t.run("copy", folder, t.path)
        t.run("check", folder, t.path, "--one-way")
        t.run("lsl", t.path)
    path, notes = delivered()
    notes[slug] = {"build": made, "to": t.path, "bytes": size, "at": time.strftime("%Y-%m-%d %H:%M")}
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path + ".part", "w", encoding="utf-8", newline="\n") as f:
        json.dump(notes, f, indent=1, sort_keys=True)
    os.replace(path + ".part", path)
    print(f"delivered {slug} ({len(notes)} films so far)")
    if not a.keep:
        clean(slug, folder)


if __name__ == "__main__":
    main()
