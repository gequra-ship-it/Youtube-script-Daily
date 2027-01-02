#!/usr/bin/env python3
"""Is every sound that the pictures and the episodes name one that exists, and does each effect measure as qa/study/SOUND.md wants it?
usage: sound_check.py                 names only: pixelcore/sets, videos/*/scene.js, videos/*/sound.txt (1 s). Exit 1 on an unknown name.
       sound_check.py --cues x.json   the names in what `film_check.mjs <film> --cues x.json` wrote
       sound_check.py --measure [name ...] [--takes 3] [--json out.json]   attack, fall, spectrum, peak, clicks, DC and how much takes differ. Exit 1 on a miss.
Nothing here can say whether a sound is good: a person has to listen."""
import argparse
import concurrent.futures as cf
import glob
import json
import os
import re
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))
import sfx  # noqa: E402
import sfx_catalog  # noqa: E402
import sfx_places  # noqa: E402
import soundscape  # noqa: E402


# ---- names -----------------------------------------------------------------------------------------------------------------------
def value(text, i):
    """the source of one value from i on: up to the comma or bracket that ends it"""
    deep, quote, j = 0, "", i
    while j < len(text):
        c = text[j]
        if quote:
            j += c == "\\"
            quote = "" if c == quote else quote
        elif c in "'\"`":
            quote = c
        elif c in "([{":
            deep += 1
        elif c in ")]}" or c == ",":
            if not deep:
                break
            deep -= c != ","
        j += 1
    return text[i:j]


def literals(code):
    return [a or b for a, b in re.findall(r"'([^'\n]*)'|\"([^\"\n]*)\"", code)]


def uncomment(text):
    """comments blanked, line numbers kept"""
    text = re.sub(r"/\*.*?\*/", lambda m: re.sub(r"[^\n]", " ", m[0]), text, flags=re.S)
    return re.sub(r"(^|[\s;,{}()])//[^\n]*", r"\1", text)


def named(path):
    """[(line, name, what)] of a source file: sound: '..', cue: '..', kind of a cue, floor: '..', names of places"""
    text, out = uncomment(open(path, encoding="utf-8").read()), []
    line = lambda i: text.count("\n", 0, i) + 1  # noqa: E731
    for m in re.finditer(r"(?<![\w.])(sound|cue)\s*:\s*", text):
        code = value(text, m.end())
        names = literals(code)
        if code.strip().startswith("{"):
            names = [n for k in ("kind", "name") for q in re.finditer(rf"\b{k}\s*:\s*", code) for n in literals(value(code, q.end()))]
        out += [(line(m.start()), n, "cue") for n in names]
    for m in re.finditer(r"(?<![\w.])cues\s*:\s*\[|\bcues\.push\(", text):  # [{ t, sound }] of a kit, [{ p, kind }] of a chapter; poses of creatures have neither
        code = value(text, m.end())
        for q in re.finditer(r"\{[^{}]*\}", code):
            if re.search(r"\b(pose|gait|fly|add)\s*:", q[0]):
                continue
            k = re.search(r"\bkind\s*:\s*", q[0])
            out += [(line(m.start()), n, "cue") for n in (literals(value(q[0], k.end())) if k else [])]
    for m in re.finditer(r"(?<![\w.])floor\s*:\s*(?=['\"])", text):
        out += [(line(m.start()), n, "floor") for n in literals(value(text, m.end()))]
    if path.endswith("director.js"):
        out += [(line(m.start()), n, "cue") for m in re.finditer(r"\bcue\(", text) for n in cue_call(text, m.end())]
        out += [(line(m.start()), n, "emote") for m in re.finditer(r"\bemote\s*\?\?\s*", text) for n in literals(value(text, m.end()))]
    if path.endswith("emotes.js"):
        m = re.search(r"EMOTES\s*=[^{]*\{", text)
        body = value(text, m.end()) if m else ""
        flat, deep = "", 0
        for c in body:
            deep -= c in "}])"
            flat += c if not deep else " "
            deep += c in "{[("
        out += [(line(m.start()), a or b, "emote") for a, b in re.findall(r"(?:^|,)\s*(?:'([^']+)'|([A-Za-z_]\w*))\s*[:(,]", flat)]
    return out


def cue_call(text, i):
    """kind and name of cue(t, 'kind', { name: ... }) in director.js"""
    parts, j = [], i
    while j < len(text) and len(parts) < 3:
        v = value(text, j)
        parts.append(v)
        j += len(v) + 1
        if text[j - 1] != ",":
            break
    if len(parts) < 2 or "kind" in parts[1].split(":")[0] and not literals(parts[1]):
        return []
    kind = literals(parts[1])
    names = [n for q in re.finditer(r"\bname\s*:\s*", "" if kind == ["ambience"] else parts[2] if len(parts) > 2 else "") for n in literals(value(parts[2], q.end()))]
    return kind + names


def known(name, what):
    if what == "floor":
        return name in sfx_places.FLOORS
    if what == "emote":
        return name in soundscape.EMOTES
    return name in soundscape.BEATS or name in sfx.SHOTS or soundscape.room_of(name) is not None


def names(cues=None):
    bad, seen = [], set()
    if cues:
        got = json.load(open(cues, encoding="utf-8"))
        for q in (got if isinstance(got, list) else [c for ch in got["chapters"] for c in ch["cues"]]):
            try:
                soundscape.know(q)
            except KeyError as e:
                bad.append(f"{cues} {q.get('t')}: {e.args[0]}")
            seen.add(q["kind"])
    else:
        files = glob.glob(os.path.join(ROOT, "pixelcore", "sets", "**", "*.js"), recursive=True) + glob.glob(os.path.join(ROOT, "videos", "*", "scene.js")) + glob.glob(os.path.join(ROOT, "tools", "check", "foundation_lab", "*.js"))
        for path in files:
            for n, name, what in named(path):
                seen.add(name)
                if not known(name, what):
                    bad.append(f"{os.path.relpath(path, ROOT)}:{n}: {what} '{name}'")
        kinds = place_kinds()
        if kinds is None:
            bad.append("pixelcore/sets/biomes.js does not load: its places were not checked")
        for kind in kinds or []:
            seen.add(kind)
            if kind not in sfx_places.OF_PLACE:
                bad.append(f"the place '{kind}' has no bed (sfx_places.OF_PLACE)")
        for path in glob.glob(os.path.join(ROOT, "videos", "*", "sound.txt")):
            for par, _, act in soundscape.load(os.path.dirname(path)):
                try:
                    soundscape.read(act)
                except SystemExit as e:
                    bad.append(f"{os.path.relpath(path, ROOT)} paragraph {par}: {e}")
    return bad, seen


def place_kinds():
    """the kinds of places there are, asked from the library itself (some files make their table in a loop)"""
    url = "file:///" + os.path.join(ROOT, "pixelcore", "sets", "biomes.js").replace(os.sep, "/").lstrip("/")
    done = subprocess.run(["node", "--input-type=module", "-e", f"const m = await import({json.dumps(url)}); console.log('KINDS ' + Object.keys(m.BIOMES).join(' '))"], capture_output=True, text=True, encoding="utf-8")
    got = re.search(r"^KINDS (.*)", done.stdout, re.M)
    return got[1].split() if got else None


# ---- measures --------------------------------------------------------------------------------------------------------------------
def centre(x):
    f, p = np.fft.rfftfreq(len(x), 1 / sfx.SR), np.abs(np.fft.rfft(x)) ** 2
    return float((f * p).sum() / (p.sum() + 1e-12)), float(10 * np.log10(p[f > 2500].sum() / (p.sum() + 1e-12) + 1e-9))


def measure(name, seed=0):
    x = sfx.one(name, seed)
    lv, m = sfx.steps_db(x), (x.mean(1) if x.ndim > 1 else x)
    top = int(lv.argmax())
    on = int(np.nonzero(lv > lv[top] - 20)[0][0])
    off = np.nonzero(lv > lv[top] - 20)[0][-1]
    mid, high = centre(m)
    return {"rise": (top - on) * 21, "d20": round((off + 1 - top) * .021, 2), "centre": round(mid), "high": round(high, 1), "step": round(sfx.loudest(x), 2), "crest": round(sfx.true_peak(x) - sfx.loudest(x), 1),
            "seconds": round(len(x) / sfx.SR, 2), "dc": float(abs(m.mean()) / np.sqrt(np.mean(m ** 2))), "edge": float(max(np.abs(x[:2]).max(), np.abs(x[-2:]).max()) / np.abs(x).max()), "finite": bool(np.isfinite(x).all())}


def alike(a, b):
    """how much two takes are the same sound: best correlation over all shifts, 1 = a copy"""
    a, b = (q.mean(1) if q.ndim > 1 else q for q in (a, b))
    n = 1 << int(np.ceil(np.log2(len(a) + len(b))))
    c = np.fft.irfft(np.fft.rfft(a, n) * np.conj(np.fft.rfft(b, n)), n)
    return float(np.abs(c).max() / np.sqrt((a ** 2).sum() * (b ** 2).sum()))


def judge(job):
    name, takes = job
    want, rows, miss = sfx_catalog.CATALOG.get(name), [measure(name, i) for i in range(takes)], []
    med = {k: float(np.median([q[k] for q in rows])) for k in ("rise", "d20", "centre", "high", "crest", "seconds")}
    if want:
        if med["rise"] > want.rise:
            miss.append(f"rise {med['rise']:.0f} ms, {want.rise} at most")
        if not want.d20[0] <= med["d20"] <= want.d20[1]:
            miss.append(f"falls in {med['d20']:.2f} s, wanted {want.d20[0]} to {want.d20[1]}")
        if not want.centre[0] <= med["centre"] <= want.centre[1]:
            miss.append(f"centre {med['centre']:.0f} Hz, wanted {want.centre[0]} to {want.centre[1]}")
    most = sfx.PEAK[sfx.KIND[name]] - sfx.V90 - sfx.LEVEL[name]
    for i, q in enumerate(rows):
        if not q["finite"] or abs(q["step"]) > .2:
            miss.append(f"take {i}: loudest step {q['step']} dB, not 0")
        if q["crest"] > most + .3:
            miss.append(f"take {i}: true peak {q['crest']} dB over the step, {most} allowed")
        if q["dc"] > .02:
            miss.append(f"take {i}: DC {q['dc']:.3f}")
        if q["edge"] > .12:
            miss.append(f"take {i}: begins or ends with a click ({q['edge']:.2f} of the peak)")
    same = max([alike(sfx.one(name, 0), sfx.one(name, i)) for i in range(1, takes)], default=0)
    if same > .985:
        miss.append(f"takes are copies ({same:.3f})")
    return name, {**med, "alike": round(same, 3)}, miss


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("names", nargs="*")
    ap.add_argument("--cues")
    ap.add_argument("--measure", action="store_true")
    ap.add_argument("--takes", type=int, default=3)
    ap.add_argument("--json")
    a = ap.parse_args()
    if not a.measure:
        bad, seen = names(a.cues)
        print("\n".join(f"UNKNOWN {b}" for b in bad) or f"OK {len(seen)} names of sounds, emotes, floors and places are known")
        return 1 if bad else 0
    with cf.ProcessPoolExecutor(4) as pool:
        got = list(pool.map(judge, [(n, a.takes) for n in a.names or [n for n in sfx.SHOTS if n not in sfx.SAME]], chunksize=4))
    for name, q, miss in got:
        print(f"{name:18} rise {q['rise']:5.0f} ms  d20 {q['d20']:5.2f} s  centre {q['centre']:5.0f} Hz  >2.5k {q['high']:6.1f} dB  crest {q['crest']:4.1f}  {q['seconds']:5.2f} s  alike {q['alike']:.2f}" + "".join(f"\n    MISS {m}" for m in miss))
    if a.json:
        json.dump({n: {**q, "miss": m} for n, q, m in got}, open(a.json, "w"), indent=1)
    n = sum(bool(m) for *_, m in got)
    print(f"{len(got)} effects, {n} with a miss")
    return 1 if n else 0


if __name__ == "__main__":
    sys.exit(main())
