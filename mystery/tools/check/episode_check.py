#!/usr/bin/env python3
"""Is this episode ready to be rendered? One cheap look at everything (half a minute, no GPU, no voice model), before hours of work.
usage: episode_check.py <slug | folder> [--draft] [--no-film] [--old-script]
--draft       in the middle of the work: what is still to be made (TODO, thumbnail) is listed and does not count
--no-film     without film_check.mjs (the slow part)
--old-script  a script from before the 비트 lines: its style is not counted (the three films of 2026)
exit 1 when something must be changed. NOTE lines are for a person to read.

Looks at: the script and its place in used/, video.json, music log, film.json, index.html, scene.js (film_check.mjs), sound.txt, metadata, the title beside
all others, thumbnail, words the voice does not know, intro and outro.
"""
import argparse
import collections
import contextlib
import io
import json
import os
import re
import struct
import subprocess
import sys
import tempfile

TOOLS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [TOOLS, os.path.join(TOOLS, "check"), os.path.join(TOOLS, "build"), os.path.join(TOOLS, "publish")]
import script_txt as st  # noqa: E402

VIDEOS = os.path.join(st.ROOT, "videos")
WPS = 2.15


def short(rows, most=3):
    """of one chapter the first few are enough: [(chapter, text)] -> lines"""
    out = []
    for c in dict.fromkeys(c for c, _ in rows):
        mine = [x for k, x in rows if k == c]
        out += [f"{c}: {x}" for x in mine[:most]] + ([f"{c}: and {len(mine) - most} more like these (film_check.mjs --chapter {c.split()[-1]})"] if len(mine) > most else [])
    return out


class Check:
    """what was found about one episode: bad (must change), todo (not made yet), note (read it)"""
    def __init__(self, folder, old=False):
        self.dir, self.slug, self.old = folder, os.path.basename(folder), old
        self.bad, self.todo, self.note, self.fine = [], [], [], []
        self.home = os.path.dirname(folder)
        self.trial = self.home != os.path.abspath(VIDEOS)
        self.script, self.paras, self.meta = None, [], {}

    def path(self, *p):
        return os.path.join(self.dir, *p)

    def text(self, *p):
        return st.read(self.path(*p))

    # ---- one area each; whatever one of them throws is a finding, not the end
    def the_script(self):
        import script_check
        if os.path.exists(self.path("video.json")):
            self.meta = json.loads(self.text("video.json"))
        if not self.meta.get("script"):
            import used_check
            self.bad += used_check.problems(self.slug)
        where = st.for_video(self.dir)
        self.script = st.read(where)
        self.paras = st.paragraphs(self.script)
        problems, notes, size = script_check.read(where)
        if self.old:  # (they have no part 5)
            problems = [p for p in problems if "5부" not in p]
        if self.meta.get("short"):
            import new_episode
            problems, notes = [p for p in problems if not new_episode.of_length(p)], []
            self.note.append("a short piece to try the tools with (video.json short): its length does not count, yt_upload.py refuses it")
        self.bad += problems
        style = script_check.not_ready(notes)
        if self.old:
            self.note += ["old script, its style does not count: " + "; ".join(style)[:160] + " ..."] if style else []
        else:
            self.bad += style
        return size

    def video_json(self):
        import bgm
        import new_episode
        m = self.meta
        dest = new_episode.DEST.match(m.get("dest", ""))
        if not dest or dest[2] != self.slug:
            self.bad.append(f"dest must be \"Miya's Exit Interview/NN_{self.slug}\", it is {m.get('dest')!r}")
        else:
            for folder in {self.home, os.path.abspath(VIDEOS)}:
                for d in sorted(os.listdir(folder)):
                    cfg = os.path.join(folder, d, "video.json")
                    if d == self.slug or not os.path.exists(cfg):
                        continue
                    other = new_episode.DEST.match(json.loads(st.read(cfg)).get("dest", ""))
                    if other and int(other[1]) == int(dest[1]):
                        self.bad.append(f"number {dest[1]} belongs to {d} too")
        extra = set(m) - {"dest", "bgm", "script", "intro_after", "voice_ok", "short"}
        if extra:
            self.bad.append(f"fields nobody reads: {', '.join(sorted(extra))}")
        after = m.get("intro_after", 1)
        if not isinstance(after, int) or not 1 <= after < max(2, len(self.paras)):
            self.bad.append(f"intro_after {after!r}: the number of the paragraph after which the intro comes")
        said = " ".join(self.paras)
        self.bad += [f"voice_ok: this sentence is not in the script: {x}" for x in m.get("voice_ok", []) if x not in said]
        if m.get("bgm") not in bgm.NAMES:
            self.bad.append(f"bgm {m.get('bgm')!r} is not one of {' '.join(bgm.NAMES)}")
            return None
        log = os.path.join(self.home, "bgm_log.txt")
        rows = [x.split() for x in st.read(log).splitlines() if x.strip()] if os.path.exists(log) else []
        at = next((i for i, r in enumerate(rows) if r[0] == self.slug), None)
        if at is None or rows[at][-1] != m["bgm"]:
            self.bad.append(f"bgm_log.txt has {rows[at][-1] if at is not None else 'no line'} for this film, video.json {m['bgm']}")
        elif at and rows[at - 1][-1] == m["bgm"]:
            self.bad.append(f"the film before ({rows[at - 1][0]}) has the same music, {m['bgm']}")
        return f"number {dest and dest[1]}, music {m['bgm']}"

    def film_json(self):
        film = json.loads(self.text("film.json"))
        ch, want = film["chapters"], st.chapters(self.script)
        if film.get("engine") != "pixelcore" or film.get("resolution") != [480, 270]:
            self.bad.append("engine pixelcore, resolution [480, 270]")
        covered = [n for c in ch for n in range(c["paras"][0], c["paras"][1] + 1)]
        if covered != list(range(1, len(self.paras) + 1)):
            self.bad.append(f"the chapters must cover paragraphs 1-{len(self.paras)} once and in order")
        if [c["paras"][0] for c in ch] != [n for n, _ in want]:
            self.bad.append(f"chapters start at {[c['paras'][0] for c in ch]}, in the script at {[n for n, _ in want]}")
        for c, (_, title) in zip(ch, want):
            if c.get("title", title) != title:
                self.bad.append(f"chapter title \"{c.get('title')}\", in the script \"{title}\"")
        if len({c["id"] for c in ch}) != len(ch):
            self.bad.append("two chapters have one id")
        for i, c in enumerate(ch, 1):
            if f"ch={i}" not in c.get("extra", "").split("&"):
                self.bad.append(f"chapter {i}: extra must have ch={i}")
            if not os.path.exists(self.path(c.get("page", "index.html"))):
                self.bad.append(f"chapter {i}: no page {c.get('page')}")
        page = self.text("index.html")
        if 'id="view"' not in page or "scene.js" not in page:
            self.bad.append('index.html needs <canvas id="view"> and scene.js')
        return f"{len(ch)} chapters"

    def scene(self, film=True):
        src = self.text("scene.js")
        todo = [i for i, x in enumerate(src.splitlines(), 1) if re.search(r"\bTODO\b|DRAFT of new_episode", x)]
        if todo:
            self.todo.append(f"scene.js is still a draft: {len(todo)} lines to decide ({', '.join(map(str, todo[:12]))}{' ...' if len(todo) > 12 else ''})")
        if re.search(r"Math\.random|Date\.now|new Date", src):
            self.bad.append("scene.js: Math.random or the clock: every frame must come out the same twice")
        where = os.path.relpath(os.path.join(st.ROOT, "pixelcore"), self.dir).replace(os.sep, "/")
        wrong = [x for x in re.findall(r"from '([^']+)'", src) if "pixelcore" in x and not x.startswith(where)]
        if wrong:
            self.bad.append(f"scene.js takes {wrong[0]} from another checkout, here it is {where}/...")
        # (node --check <file>.js says yes to a broken module when no package.json calls it one; told on stdin that it is a module, it looks)
        r = subprocess.run(["node", "--input-type=module", "--check"], input=src, capture_output=True, text=True, encoding="utf-8")
        if r.returncode:
            self.bad.append("scene.js does not parse: " + " ".join(r.stderr.split())[:300])
            return None
        places = re.findall(r"biomes?: \[?\{ kind: '(\w+)'", src)
        if len(places) > 3 and len(set(places)) < 3:
            self.note.append(f"all {len(places)} chapters are in {' and '.join(sorted(set(places)))}: the same picture for the whole film")
        if not film:
            return "not planned (--no-film)"
        self.leads()
        import store
        store.use_tmp()
        heard = os.path.join(tempfile.gettempdir(), f"episode_check_{os.getpid()}.json")
        r = subprocess.run(["node", os.path.join(TOOLS, "check", "film_check.mjs"), self.dir, "--cues", heard], capture_output=True, text=True, encoding="utf-8", timeout=300)
        if os.path.exists(heard):
            self.beds(json.loads(st.read(heard))["chapters"])
            os.remove(heard)
        said, chapter, shots, beats, wrong, odd = r.stdout.splitlines(), "", 0, src.count("beat: '"), [], []
        for x in said:
            m = re.match(r"(?:FAIL|ok)\s+(\d+) \S+ (.*?, (\d+) shots.*)", x)
            if m:
                chapter, shots = f"chapter {m[1]}", shots + int(m[3])
            elif re.match(r"FAIL\s+\d+", x):
                chapter = "chapter " + x.split()[1]
            elif x.startswith("     x "):
                lib = "   (scene.js itself parses: a file of pixelcore/sets/ is broken)" if re.search(r"(?:Unexpected|Invalid or unexpected) (?:token|end|identifier|string)", x) else ""
                wrong.append((chapter, x[7:] + lib))
            elif x.startswith("     - "):
                odd.append((chapter, x[7:]))
        self.bad, self.note = self.bad + short(wrong), self.note + short(odd, 2)
        if r.returncode and not any(x.startswith("     x ") for x in said):
            self.bad.append("film_check.mjs: " + (" ".join(r.stderr.split()) or "failed")[:300])
        return f"{shots} shots, {beats} beats"

    def leads(self):
        """every chapter says whose story it is, and has the beats of the script in their paragraphs"""
        import new_episode
        about = new_episode.about(self.dir)
        if not about:
            return self.bad.append("no runEpisode({ ..., chapters }) in it: a page of the old kind, or node tools/build/chapter_keys.mjs --about says what is wrong")
        row, n = new_episode.cast_row(st.title(self.script), st.for_video(self.dir)), new_episode.DEST.match(self.meta.get("dest", ""))
        keep = new_episode.cast_table()["reserved"]["roles"]
        mine = sorted({r for c in about.values() for r in [c.get("lead"), *c["roles"]] if r in keep})
        if mine and not (row and row["role"] in keep):
            self.bad.append(f"role {', '.join(mine)}: the raincoat outline belongs to film 1 alone (scripts/cast.json, reserved)")
        if row and not {row["role"], row["role_wanted"]} & {r for c in about.values() for r in c["roles"]}:
            self.note.append(f"scripts/cast.json chose {row['role_wanted']} as the lead ({row['lead'][:80]}), nobody here has that role")
        self.note += new_episode.like_next(int(n[1]), self.slug, new_episode.main_mood(about), row, self.home, VIDEOS) if n else []
        silent = [n for n, c in about.items() if "lead" not in c]
        if silent:
            self.bad.append(f"chapter {', '.join(silent)}: no lead. Whose story is it? lead: '<role>', or null for a chapter of places, things and papers (never Miya, who tells it)")
        blows = ("startle", "reveal")
        want, have = collections.Counter((b["p"], b["beat"]) for b in st.beats(self.script)), collections.Counter((p, beat) for c in about.values() for p, beat in c["beats"])
        for (p, beat), k in sorted((want - have).items()):
            self.bad.append(f"paragraph {p}: the script has a {beat} here (비트), scene.js has none")
        for (p, beat), k in sorted((have - want).items()):
            if want or beat in blows:
                (self.bad if beat in blows else self.note).append(f"paragraph {p}: a {beat} that the script does not know (no 비트 line)" + (": the voice would speak into it" if beat in blows else ""))

    def beds(self, chapters):
        """every place brings what is heard in it: its bed comes with the cues of the film"""
        import soundscape
        import sfx_places
        for c in chapters:
            for q in c["cues"]:                                                     # a sound that does not exist would stop the render after an hour
                try:
                    soundscape.know(q)
                except KeyError as e:
                    self.bad.append(f"chapter {c['chapter']}, {q['t']:.0f} s: {e.args[0]}")
            loops = [q for q in c["cues"] if q["kind"] == "loop" and not q.get("who")]
            for name in sorted({q["name"] for q in loops} - set(sfx_places.OF_PLACE)):
                self.bad.append(f"chapter {c['chapter']}: the place {name} has no bed and no floor in tools/sfx_places.py (OF_PLACE)")
            if sum(q["dur"] for q in loops) < c["seconds"] - 0.5:
                self.bad.append(f"chapter {c['chapter']}: no bed of its place for {c['seconds'] - sum(q['dur'] for q in loops):.0f} of {c['seconds']:.0f} s (a loop among the cues, film_check.mjs --cues)")

    def sound(self):
        import say
        import soundscape
        rows = soundscape.load(self.dir)
        if not rows:
            self.todo.append("sound.txt has no line")
            return None
        for row in rows:  # each by itself, so that all of them are named at once
            fake = type("One", (), {"load": staticmethod(lambda _, row=row: [row])})
            real, soundscape.load = soundscape.load, fake.load
            try:
                soundscape.check(self.dir, self.paras)
                soundscape.pauses(self.dir, self.script, self.paras, say.sentences)
            except (SystemExit, AssertionError, IndexError, ValueError, KeyError) as e:
                self.bad.append(f"{e or type(e).__name__}   ({' | '.join(map(str, row))})".replace("sound.txt: ", ""))
            finally:
                soundscape.load = real
        if re.search(r"^# TODO", self.text("sound.txt"), re.M):
            self.todo.append("sound.txt: a beat asks for a sound that does not exist (# TODO)")
        have, minutes = {n: k for n, _, k in rows}, sum(len(p.split()) for p in self.paras) / WPS / 60
        hits = [r for r in rows if r[2].split()[0] not in ("room", "bed")]
        loud = [r for r in hits if "!" in r[2]]
        first = [n for n, _ in st.chapters(self.script)]
        rooms = [p for p, _, k in rows if k.startswith("room")]
        if rooms:
            self.note.append(f"room lines at paragraph {', '.join(map(str, rooms))}: with one of them the places of scene.js are silent in the whole film, and only these rooms are heard"
                             + (f"; the chapters that begin at {', '.join(str(n) for n in first if n not in rooms)} keep the one before" if set(first) - set(rooms) else ""))
        if len(hits) < minutes / 3:
            self.todo.append(f"{len(hits)} sounds in {minutes:.0f} minutes: the offers in sound.txt are still comments")
        if len(loud) > 12:
            self.note.append(f"{len(loud)} sounds stop the narration (!): the more there are, the less each one frightens")
        return f"{len(have)} paragraphs with sound, {len(hits)} sounds, {len(loud)} of them alone"

    def metadata(self):
        import yt_upload
        text = self.text("deliver", self.slug + "_metadata.txt")
        self.bad += yt_upload.metadata_problems(text, final=False)
        title = (yt_upload.parts(text) or ("", ""))[0]
        if title != st.title(self.script):
            self.bad.append(f"title \"{title}\", in the script \"{st.title(self.script)}\"")
        for folder in {self.home, os.path.abspath(VIDEOS)}:
            for d in sorted(os.listdir(folder)):
                other = os.path.join(folder, d, "deliver", d + "_metadata.txt")
                if d != self.slug and os.path.exists(other) and yt_upload.same_title([(d, (yt_upload.parts(st.read(other)) or ("",))[0], None)], title):
                    self.bad.append(f"{d} has the same title")
        desc = (yt_upload.parts(text) or ("", ""))[1]
        if len(desc.split("\n")[0]) < 80:
            self.note.append("the first line of the description is short: it is what people see under the title")
        return f"\"{title}\""

    def thumbnail(self):
        path = self.path("deliver", self.slug + "_thumbnail.png")
        if not os.path.exists(path):
            self.todo.append("no thumbnail: tools/thumbs/make_thumb.py " + (self.dir if self.trial else f"videos/{self.slug}"))
            return None
        with open(path, "rb") as f:
            head = f.read(24)
        if head[:8] != b"\x89PNG\r\n\x1a\n":
            self.bad.append("not a PNG")
            return None
        (w, h), mb = struct.unpack(">II", head[16:24]), os.path.getsize(path) / 1e6
        if w < 1280 or h < 720 or abs(w / h - 16 / 9) > 0.01 or mb >= 2:
            self.bad.append(f"{w}x{h}, {mb:.2f} MB: 1280x720 or larger, 16:9, under 2 MB")
        return f"{w}x{h}, {mb:.2f} MB"

    def voice(self):
        import say
        import tts_text
        new = [f"{w} ({k})" if k != "new word" else w for k, w in tts_text.scan(self.paras, say.SAYS, say.ABBR)]
        if new:
            self.note.append(f"{len(new)} words nobody has listened to: {', '.join(new[:25])}{' ...' if len(new) > 25 else ''}   (tools/tts_text.py)")
        return f"{len(new)} unknown words"

    def brand(self):
        gone = [f for f in ("intro/intro.mp4", "intro/intro.wav", "intro/intro.json", "outro/outro.mp4", "outro/outro.wav") if not os.path.exists(os.path.join(st.ROOT, "brand", *f.split("/")))]
        if gone:
            self.bad.append(f"missing in brand/: {', '.join(gone)}")
        return None if gone else "intro and outro are there"

    def all(self, film=True):
        steps = [("script", self.the_script), ("video.json", self.video_json), ("film.json", self.film_json), ("scene.js", lambda: self.scene(film)), ("sound.txt", self.sound),
                 ("metadata", self.metadata), ("thumbnail", self.thumbnail), ("voice", self.voice), ("brand", self.brand)]
        for name, step in steps:
            if not self.script and name not in ("script", "video.json", "thumbnail", "brand"):
                continue
            marks = [len(x) for x in (self.bad, self.todo, self.note)]
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    size = step()
            except (Exception, SystemExit) as e:
                size = None
                self.bad.append(f"{type(e).__name__}: {e}"[:400] if not isinstance(e, SystemExit) else str(e))
            for box, k in zip((self.bad, self.todo, self.note), marks):
                box[k:] = [f"{name}: {x}" for x in box[k:]]
            if len(self.bad) == marks[0] and len(self.todo) == marks[1]:
                self.fine.append(f"{name}: {size}")
        return self


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    for o in ("--draft", "--no-film", "--old-script"):
        ap.add_argument(o, action="store_true")
    a = ap.parse_args()
    folder = os.path.abspath(a.video if os.path.isdir(a.video) else os.path.join(VIDEOS, a.video))
    if not os.path.isdir(folder):
        sys.exit(f"no such episode: {folder}")
    c = Check(folder, a.old_script).all(not a.no_film)
    for mark, rows in (("ok  ", c.fine), ("NOTE", c.note), ("TODO", c.todo), ("BAD ", c.bad)):
        for x in rows:
            print(f"{mark} {x}")
    stop = len(c.bad) + (0 if a.draft else len(c.todo))
    print(f"episode_check {c.slug}: " + (f"{stop} to change, not ready" if stop else f"OK, {len(c.todo)} still to make" if c.todo else "READY"))
    sys.exit(bool(stop))


if __name__ == "__main__":
    main()
