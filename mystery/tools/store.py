#!/usr/bin/env python3
"""Where the large files go: caches, temporary files and finished films live on the work drive, never on C: when D: can be written.
  cache   $MYSTERY_CACHE,  else D:\\Mystery-Work\\cache,  else videos/<slug>/.cache   (one folder per video)
  tmp     <cache>/_tmp: browser profiles and other scratch of a render; else the system's temp folder
  out     $MYSTERY_OUT,    else D:\\Mystery-Work\\out,    else mystery/out           (staging; the films are kept on Google Drive)
  models  $MYSTERY_MODELS, else D:\\Mystery-Work\\models when the voice model is there, else <home>/tts
usage: store.py cache <slug> | tmp | out | models      prints the folder (tools/build/store.mjs follows the same rule for cache and out)
"""
import os
import shutil
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = "D:\\Mystery-Work"
VOICE_MODEL = "kokoro-v1.0.onnx"


def _base(env, name):
    """the folder named by the environment (used as given), else the one on the work drive when it can be made, else ''"""
    given = os.environ.get(env, "").strip()
    if given:
        return given
    folder = os.path.join(WORK, name)
    try:
        if os.name == "nt" and os.path.isdir(WORK[:3]):
            os.makedirs(folder, exist_ok=True)
            return folder
    except OSError:  # an empty card reader or a read-only disc can be D: too
        pass
    return ""


def cache(slug):
    base = _base("MYSTERY_CACHE", "cache")
    return os.path.join(base, slug) if base else os.path.join(ROOT, "videos", slug, ".cache")


def tmp():
    base = _base("MYSTERY_CACHE", "cache")
    return os.path.join(base, "_tmp") if base else tempfile.gettempdir()


def out():
    return _base("MYSTERY_OUT", "out") or os.path.join(ROOT, "out")


def models():
    given, work = os.environ.get("MYSTERY_MODELS", "").strip(), os.path.join(WORK, "models")
    return given or (work if os.path.exists(os.path.join(work, VOICE_MODEL)) else os.path.join(os.path.expanduser("~"), "tts"))


def use_tmp():
    """temporary files of this process and of everything it starts go to tmp()"""
    folder = os.path.abspath(tmp())
    os.makedirs(folder, exist_ok=True)
    os.environ.update(TEMP=folder, TMP=folder, TMPDIR=folder)
    tempfile.tempdir = folder


def need_room(folder, gb):
    """stop before a long render, not in the middle of it"""
    os.makedirs(folder, exist_ok=True)
    free = shutil.disk_usage(folder).free / 2 ** 30
    if free < gb:
        raise SystemExit(f"{folder}: {free:.0f} GB free, {gb:.0f} GB needed")


if __name__ == "__main__":
    if sys.argv[1:] in (["out"], ["tmp"], ["models"]):
        print({"out": out, "tmp": tmp, "models": models}[sys.argv[1]]())
    elif len(sys.argv) == 3 and sys.argv[1] == "cache":
        print(cache(sys.argv[2]))
    else:
        sys.exit(__doc__)
