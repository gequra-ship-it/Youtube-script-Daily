#!/usr/bin/env python3
"""Where the large files go: caches, temporary files and finished films live on the work drive, never on C: when D: can be written.
  cache   $MYSTERY_CACHE,  else D:\\Mystery-Work\\cache,  else videos/<slug>/.cache   (one folder per video)
  tmp     <cache>/_tmp: browser profiles and other scratch of a render; else the system's temp folder
  out     $MYSTERY_OUT,    else D:\\Mystery-Work\\out,    else mystery/out           (staging; the films are kept on Google Drive)
  models  $MYSTERY_MODELS, else D:\\Mystery-Work\\models when the voice model is there, else <home>/tts
  gpu()   one job at a time on the graphics card: the folder $MYSTERY_GPU_LOCK, else D:\\Mystery-Work\\qa\\gpu.lock. Whoever can make it has the card, and removes it
usage: store.py cache <slug> | tmp | out | models      prints the folder (tools/build/store.mjs follows the same rule for cache and out)
"""
import contextlib
import os
import shutil
import sys
import tempfile
import time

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


_held = 0


def _owner(lock):
    """who has the card: a line beside the lock (the lock itself stays an empty folder, so that rmdir frees it)"""
    try:
        with open(lock + ".txt", encoding="utf-8") as f:
            return f.read().strip()
    except OSError:
        return "somebody who left no name"


def gpu_lock():
    """the folder that says "the graphics card is taken"; '' where nobody shares it (no work drive)"""
    return os.environ.get("MYSTERY_GPU_LOCK", "").strip() or (os.path.join(WORK, "qa", "gpu.lock") if os.path.isdir(os.path.join(WORK, "qa")) else "")


@contextlib.contextmanager
def gpu(what):
    """with store.gpu("narration"): ...   waits until the card is free, and always gives it back (an error, Ctrl+C and sys.exit too; not a killed process).
    MYSTERY_GPU_LOCK=held: whoever started this process has the lock already."""
    global _held
    lock = gpu_lock()
    if _held or lock in ("", "held"):
        yield
        return
    since = said = time.time()
    while True:
        try:
            os.mkdir(lock)
            break
        except (FileExistsError, PermissionError) as e:  # (Windows says "no permission" while the folder is just being removed)
            if not os.path.isdir(lock) and time.time() - since > 10:
                raise SystemExit(f"cannot make {lock}: {e}")
        now = time.time()
        if now - since >= 1 and (said == since or now - said > 60):
            said = now
            with contextlib.suppress(OSError):
                print(f"[gpu] {what} waits for the graphics card: {lock} belongs to {_owner(lock)}, since {(now - os.path.getmtime(lock)) / 60:.0f} min, waited {(now - since) / 60:.0f} min. "
                      "Is it your own? Then start this with MYSTERY_GPU_LOCK=held. Left behind by a job that was killed? Then remove it by hand.", flush=True)
        time.sleep(0.5)
    _held = 1
    with contextlib.suppress(OSError), open(lock + ".txt", "w", encoding="utf-8") as f:
        f.write(f"process {os.getpid()} ({what}, {os.path.basename(os.getcwd())}, {time.strftime('%d %b %H:%M')})\n")
    try:
        yield
    finally:
        _held = 0
        with contextlib.suppress(OSError):
            os.remove(lock + ".txt")
        with contextlib.suppress(FileNotFoundError):
            os.rmdir(lock)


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
