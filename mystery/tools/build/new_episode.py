#!/usr/bin/env python3
"""Starts an episode: everything a video folder needs, made from one script.
usage: new_episode.py <script.txt> [slug] [--bgm NAME] [--number NN] [--dry-run]
       new_episode.py <script.txt> [slug] --out <folder>     a trial outside videos/: the script is copied, nothing else is touched
slug: from the English title when it is not given.

videos/<slug>/ gets
  video.json    Drive folder with the next free number, music bed (the least used one, written to videos/bgm_log.txt too)
  film.json     one film chapter per script chapter, its paragraphs
  index.html    the page
  scene.js      a DRAFT in the EPISODE format (pixelcore/sets/episode.js): a row about every 13 s, cut at the sentences, each with the words
                spoken over it; places, things and people that the words name and the libraries have; the beats of the script (비트 lines)
  sound.txt     a room per chapter, the sounds of the beats, and as comments what the words suggest
  deliver/<slug>_metadata.txt
and the script moves to scripts/daily/used/<slug>__<its name>.txt (git sees a rename). Nothing is half done: the folder appears when all of it is ready.

What stays to be done by hand is everything that makes it a film. scene.js says "TODO" where a choice is a guess; episode_check.py refuses it until
those words are gone. Then: tools/check/episode_check.py <slug>
"""
import argparse
import collections
import functools
import glob
import html
import json
import math
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time

TOOLS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, TOOLS)
import bgm  # noqa: E402
import script_txt as st  # noqa: E402

VIDEOS = os.path.join(st.ROOT, "videos")
CHANNEL = "Miya's Exit Interview"
DEST = re.compile(r"^Miya's Exit Interview/(\d{2,3})_(.+)$")
WPS = 2.15  # words a second of the narrator (film_check.mjs has the same)
# Seconds the shots aim at. Uneven on purpose: in the narrated films that were measured (qa/study/VISUAL.md) a quarter of the shots is under 3 s and a tenth
# over 9 to 16 s. Here every shot is a place of its own to draw and 4 s is the shortest that the director keeps, so: many of 6 to 9 s, now and then a long look.
AIMS = [7, 11, 6, 15, 8, 9, 6, 18, 7, 12]
TAGS = "#MiyasExitInterview #SCP #HorrorStories #ScaryStories"
FICTION = "This is a work of fiction based on the SCP Foundation (https://scp-wiki.wikidot.com/), licensed CC BY-SA 3.0 (https://creativecommons.org/licenses/by-sa/3.0/). Unofficial; not affiliated with the SCP wiki."
LICENCE = "This video's script is released under CC BY-SA 3.0. Narration is synthetic (AI voice)."


def slug_of(title):
    words = re.sub(r"[^a-z0-9]+", "-", re.sub(r"['’.]", "", title.lower())).strip("-").split("-")
    while len("-".join(words)) > 60:
        words.pop()
    return "-".join(words)


def numbers(*folders):
    """{number: slug} of the episodes that have one"""
    out = {}
    for folder in dict.fromkeys(map(os.path.abspath, folders)):
        for d in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
            cfg = os.path.join(folder, d, "video.json")
            if os.path.exists(cfg):
                with open(cfg, encoding="utf-8") as f:
                    m = DEST.match(json.load(f).get("dest", ""))
                if m:
                    out[int(m[1])] = d
    return out


def paper_words():
    """{kind: its options}: what can be written on each of the paper close-ups, from the list at the head of closeups/papers.js"""
    path = os.path.join(st.ROOT, "pixelcore", "sets", "closeups", "papers.js")
    if not os.path.exists(path):
        return {}
    head = st.read(path).split("HOW ONE IS MADE")[0].split("KINDS", 1)[-1]
    return {m[1]: re.split(r"\s{3,}", m[2])[0].strip() for m in re.finditer(r"^//   ([a-z]+_[a-z]+)\s{2,}(.+)$", head, re.M)}


def library():
    """what the sets can draw, asked from the sets themselves; None when they do not load at the moment"""
    js = """
const at = (q) => import(new URL(q, process.argv[1]).href);
(await at('pixelcore/scripts/node-run.mjs')).installDomShim('?');
const e = await at('pixelcore/sets/episode.js'), keys = (k) => Object.keys(e[k] ?? {}), outside = {};
for (const q of ['indoor', 'institution', 'outdoor', 'industry']) for (const k of Object.keys((await at(`pixelcore/sets/things/${q}.js`)).THINGS ?? {})) outside[k] = q === 'outdoor' ? 1 : q === 'industry' ? 0 : -1;
console.log(JSON.stringify({ biomes: Object.fromEntries(keys('BIOMES').map((k) => [k, Boolean(e.BIOMES[k].outdoor)])), objects: Object.fromEntries(keys('OBJECTS').map((k) => [k, [...(e.OBJECTS[k].size ?? [40, 40]), outside[k] ?? 0]])),
  inserts: keys('INSERTS'), actors: keys('ACTORS'), effects: keys('EFFECTS'), roles: keys('ROLES') }));
process.exit(0);"""
    try:
        r = subprocess.run(["node", "--input-type=module", "-e", js, pathlib.Path(st.ROOT).as_uri() + "/"], capture_output=True, text=True, encoding="utf-8", timeout=120)
    except (OSError, subprocess.TimeoutExpired) as e:
        print(f"NOTE the sets were not asked what they have: {e}")
        return None
    if r.returncode:
        print("NOTE the sets do not load, so the draft names no things: " + next((x for x in r.stderr.splitlines() if "Error" in x), "?")[:200])
        return None
    return json.loads(r.stdout.splitlines()[-1])


# ---- reading the story ---------------------------------------------------------------------------------------------------------
NEAR = r"\b(?:the|a|an|his|her|my|our|their|your|its|one|two|three|that|this|some|every|each|no|old|big|little|small|black|white|red|wooden|iron|brass|open|locked|empty)\s+(?:[a-z'-]+\s+)?"
# the last word of these kinds alone says nothing: they count only in full ("warning sign", not "sign")
VAGUE = set("pole rack post stand run wall case panel heap stack trolley block blocks display press till fan light cart steps props horn track switch milk hat props chest locker lockers counter shelf machine well cross line lines changes held dark points cable drawing board stall fork tag book letter truck".split())
PLACES = {  # word in the name of a biome: words of a story that mean it
    "forest": "forest forests wood woods tree trees pines jungle reeds", "farm": "farm barn cattle cows ranch farmhouse goats sheep", "field": "field fields meadow grass crops prairie", "snow": "snow snowed frozen sled drifts",
    "mountain": "mountain mountains ridge summit cliff peak climbers", "harbour": "harbour harbor dock docks pier quay jetty", "ship": "ship ships vessel deck hull captain crew", "ocean": "ocean sea waves", "bridge": "helm wheelhouse",
    "cabin": "cabin bunk", "factory": "factory foundry plant", "warehouse": "warehouse crates storeroom", "forge": "forge anvil smith horseshoe", "workshop": "workshop bench tools", "ice": "ice", "tunnel": "tunnel tunnels shaft sewer",
    "sewer": "sewer drain", "corridor": "corridor corridors hallway", "cell": "cell cells containment locked", "block": "", "lab": "lab laboratory researchers samples", "office": "office desk", "archive": "archive records files folder", "ward": "ward hospital nurse patients",
    "operating": "operating surgeon", "room": "", "street": "street pavement shop houses", "village": "village villagers houses town", "town": "town", "kitchen": "kitchen table stove", "house": "upstairs downstairs", "home": "", "bedroom": "bedroom bed", "living": "sofa armchair",
    "church": "church priest chapel altar pews", "chapel": "chapel nuns convent", "school": "school teacher classroom", "shop": "shop shelves counter customers", "store": "store shelves", "station": "station platform train", "train": "train carriage", "river": "river canoe", "lake": "lake shore",
    "beach": "beach sand tide", "shore": "shore tide", "underwater": "underwater divers drowned seabed", "sea": "sea waves boat", "cave": "cave cavern", "mine": "mine miners coal", "road": "road truck highway", "highway": "highway truck", "motel": "motel", "hotel": "hotel lobby guests", "inn": "inn innkeeper guests",
    "graveyard": "grave graves cemetery", "cemetery": "grave graves cemetery", "desert": "desert sand dunes", "swamp": "swamp marsh", "lighthouse": "lighthouse", "dam": "dam", "pool": "pool", "theatre": "theatre stage seats", "museum": "museum", "library": "library books", "bakery": "bakery bread oven", "zoo": "zoo cage keeper", "aquarium": "aquarium tank fish",
    "bar": "bar bartender pub", "diner": "diner waitress", "cafeteria": "cafeteria canteen", "camp": "tent tents camp campfire", "classroom": "classroom desks pupils lesson", "convent": "convent nuns sisters", "department": "department escalator",
    "gallery": "gallery exhibits painting", "gas": "pump petrol gasoline", "interview": "interview deputy transcript questions", "jungle": "jungle rainforest", "island": "island", "morgue": "morgue bodies autopsy coroner", "opera": "opera orchestra",
    "power": "turbine reactor plant substation", "radio": "broadcast microphone transmitter", "stairs": "stairs staircase stairwell landing", "theater": "theater theatre stage audience curtain",
    "space": "orbit spacecraft", "pass": "", "yard": "yard", "railway": "railway rails track", "control": "console operators screens",
}
ROLE_WORDS = {  # who the words call somebody
    "researcher": "researcher", "scientist": "scientist biologist chemist professor physicist geologist", "archivist": "archivist librarian clerk", "guard": "guard warden watchman", "policeman": "policeman constable officer sheriff", "soldier": "soldier corporal lieutenant", "doctor": "doctor physician vet",
    "nurse": "nurse midwife", "surgeon": "surgeon", "worker": "worker carpenter plumber welder painter lineman cleaner", "miner": "miner", "engineer": "engineer mechanic inspector surveyor", "sailor": "sailor deckhand ferryman whaler", "captain": "captain skipper", "fisherman": "fisherman", "farmer": "farmer rancher goatherd shepherd hunter",
    "priest": "priest pastor vicar", "nun": "nun abbess", "monk": "monk abbot", "baker": "baker cook chef", "blacksmith": "blacksmith smith farrier", "driver": "driver trucker", "operator": "operator announcer telegraphist", "diver": "diver", "astronaut": "astronaut", "patient": "patient",
    "child": "boy", "girl": "girl", "businessman": "salesman manager director businessman",
}
NOT_NAMES = set("""The And But She They There Then That This What When Where Who Why How You Your His Her Our Monday Tuesday Wednesday Thursday Friday Saturday Sunday January February March April May June July August September October November December Foundation Site Mrs Miss
One Two Three Four Five Six Seven Eight Nine Ten Eleven Twelve Thirteen Fourteen Fifteen Sixteen Seventeen Eighteen Nineteen Twenty Thirty Forty Fifty Sixty Hundred Thousand
English French Spanish German American British Christmas Easter God Sir Madam Mister Doctor Captain Sergeant Father Sister Brother Professor Nurse Officer Director Station Street Road River Lake Island Office House Number Sector Level Room North South East West Not Yes Well Now Just Everybody Nobody Somebody""".split())


def sentences(par):
    import say
    return say.sentences(par)


def cast_of(paras):
    """[(name, times, role)] of the people the story speaks of most, the teller not among them"""
    text = " ".join(paras)
    said = r"(?:said|says|told|asked|was|had|looked|went|took|put|got|came|stood|nodded|shook|smiled|laughed|held|opened|walked|called|wrote|knew|wanted|'d)"
    hits = collections.Counter(m[1] or m[2] for m in re.finditer(rf"\b([A-Z][a-zé]{{2,}})(?= {said}\b|'d\b)|\b(?:said|asked|told|with|and|called|named|was) ([A-Z][a-zé]{{2,}})\b", text))
    out = []
    for name, _ in hits.most_common(40):
        if any(re.search(rf"\b{n} {name}\b", text) for n, _, _ in out) and name not in NOT_NAMES:  # (the surname of somebody we have)
            continue
        if name in NOT_NAMES or len(re.findall(rf"(?<![.!?] ){name}\b", text)) < 3:
            continue
        # "Ercilia, the midwife" / "Ercilia was a midwife" / "the midwife, Ercilia" / "a teacher called Nelida"
        says = lambda w: re.search(rf"\b{name},? (?:was |is |who was )?(?:a|an|the|our|my|their) (?:\w+ )?{w}\b|\b(?:a|an|the|our|my|their) (?:\w+ )?{w},? (?:was )?(?:called |named )?{name}\b", text, re.I)  # noqa: E731, B023
        role = next((r for r, words in ROLE_WORDS.items() if any(says(w) for w in words.split())), None)
        after = " ".join(text[m.end():m.end() + 140] for m in re.finditer(rf"\b{name}\b", text)).lower()
        she = len(re.findall(r"\b(?:she|her)\b", after)) > len(re.findall(r"\b(?:he|his|him)\b", after))
        if not role:
            role = next((r for r, words in ROLE_WORDS.items() if any(re.search(rf"\b{'she' if she else 'he'} was (?:a|an) (?:\w+ )?{w}\b", after[:4000]) for w in words.split())), None)
        if not role:  # nobody says what they do: no two of them alike
            role = ("oldWoman" if she else "oldMan") if re.search(r"\b(?:sixty|seventy|eighty|ninety)[ -]?\w* (?:years|and)|\bwas (?:sixty|seventy|eighty|ninety)", after) else None
            pool = ["woman", "girl", "nurse", "oldWoman"] if she else ["man", "worker", "fisherman", "driver", "farmer", "businessman", "oldMan"]
            taken = [q for _, _, q in out]
            role = role or min(pool, key=lambda q: (taken.count(q), pool.index(q)))
        out.append((name, hits[name], role))
    return out


def nouns(kinds, whole_only=VAGUE):
    """[(pattern, kind)] in the order of the table: first the full names, then the head word"""
    full, head = [], []
    for k in kinds:
        words = re.sub(r"([a-z])([A-Z])", r"\1 \2", k).lower().split("_")
        full.append((re.compile(r"\b" + r"[ -]?".join(map(re.escape, words)) + r"s?\b", re.I), k)) if len(words) > 1 else None
        if words[-1] not in whole_only or len(words) == 1:
            head.append((re.compile(NEAR + re.escape(words[-1]) + r"(?:s|es)?\b", re.I), k))
    return full + head


INSERT_WORDS = {  # kind: the word in the text that calls for it (the kinds are named for what happens in them)
    "letter_written": "letter", "report_stamped": "report", "ledger_struck": "ledger", "map_marked": "map", "typewriter_line": "typewriter", "photo_held": "photograph|photo", "photo_changes": "", "newspaper_ringed": "newspaper", "badge_turns": "badge",
    "telegram_pasted": "telegram", "calendar_torn": "calendar", "notebook_pencil": "notebook|pencil", "child_drawing": "drawing", "chalkboard_line": "blackboard|chalkboard|chalk", "ticket_clipped": "ticket", "book_underlined": "book", "envelope_opened": "envelope", "punch_card": "punch card", "xray_box": "x-ray",
    "wanted_poster": "poster", "evidence_tag": "tag|label", "checklist_ticked": "checklist|list", "plan_room": "blueprint|plans", "pocket_watch": "watch", "rotary_phone": "telephone|phone", "key_lock": "key|lock", "eye_dark": "", "wall_switch": "switch", "door_handle": "handle|knob", "pressure_gauge": "gauge|dial", "cctv_screen": "screen",
    "valve_wheel": "valve", "radio_dial": "radio", "tape_reel": "tape|recorder", "cup_tremble": "cup|glass", "elevator_dial": "elevator|lift", "water_surface": "", "rain_window": "window", "hand_glass": "", "hand_rail": "rail|railing", "warning_lamp": "warning light", "darkroom_print": "negative",
}


def close_ups(kinds):
    out = []
    for k in kinds:
        words = INSERT_WORDS.get(k, k.split("_")[0])
        if words:
            out.append((re.compile(NEAR + rf"(?:{words})s?\b", re.I), k))
    return out


def find(patterns, text, have=()):
    """kinds the text names, in the order it names them; what the chapter has already comes before its relatives"""
    got = {}
    for rx, k in patterns:
        m = rx.search(text)
        if m and k not in got.values() and (m.end() not in got or (k in have and got[m.end()] not in have)):
            got[m.end()] = k
    return [got[i] for i in sorted(got)]


@functools.cache
def rare():
    """{word: how much it says}: a word that is in every story ("home", "table") says little about where this one is"""
    seen, paras = collections.Counter(), 0
    for f in glob.glob(os.path.join(st.SCRIPTS, "**", "*.txt"), recursive=True):
        text = st.read(f)
        for p in st.paragraphs(text) if st.P1 in text else []:
            seen.update(set(re.findall(r"[a-z]+", p.lower())))
            paras += 1
    return {w: math.log(paras / k) ** 2 for w, k in seen.items()}


def places_for(text, biomes):
    """the places of the library, the likeliest first"""
    low, says = collections.Counter(re.findall(r"[a-z]+", text.lower())), rare()
    def score(kind):  # noqa: E306
        words = {w for t in kind.split("_") for w in {t, *PLACES.get(t, "").split()}} - {"room"}
        hits = sorted((min(low[w], 6) * says.get(w, 20) for w in words if low[w]), reverse=True)
        return sum(hits) * (1 if len(hits) > 1 else 0.6)  # (one word alone may be a figure of speech)
    return sorted(biomes, key=lambda k: -score(k))[:4]


def mood(text, outdoor):
    low = text.lower()
    if outdoor:
        for name, rx in (("storm", r"\b(?:storm|rain(?:ed|ing)?|thunder)\b"), ("blizzard", r"\bblizzard\b"), ("dawn", r"\b(?:dawn|sunrise)\b"), ("dusk", r"\b(?:dusk|sunset|evening)\b")):
            if len(re.findall(rx, low)) > 1:
                return name
        return "night"
    years = [int(y) for y in re.findall(r"\b(1[89]\d\d|20\d\d)\b", text)]
    y = max(set(years), key=years.count) if years else 0
    return "e1890s" if 0 < y < 1915 else "e1930s" if 0 < y < 1950 else "e1960s" if 0 < y < 1978 else "e1980s" if 0 < y < 2000 else "modern" if y else ""


# ---- the files -------------------------------------------------------------------------------------------------------------------
def film_json(chapters, count):
    out = []
    for i, (first, title) in enumerate(chapters):
        last = chapters[i + 1][0] - 1 if i + 1 < len(chapters) else count
        out.append({"id": f"ch{i + 1:02d}_{slug_of(title).replace('-', '_')[:32].strip('_')}", "title": title, "page": "index.html", "extra": f"ch={i + 1}", "paras": [first, last]})
    return out


def film_text(chapters):
    rows = ",\n".join("    " + json.dumps(c, ensure_ascii=False) for c in chapters)
    return f'{{\n  "engine": "pixelcore",\n  "resolution": [480, 270],\n  "chapters": [\n{rows}\n  ]\n}}\n'


def page(title):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} - {html.escape(CHANNEL)}</title>
<style>
  html, body {{ margin: 0; height: 100%; background: #05070b; overflow: hidden; }}
  canvas {{ display: block; width: 100vw; height: 100vh; outline: none; image-rendering: pixelated; image-rendering: crisp-edges; }}
  #err {{ position: fixed; left: 8px; bottom: 8px; color: #e66; font: 12px/1.4 monospace; white-space: pre-wrap; }}
</style>
</head>
<body>
<canvas id="view" tabindex="0" aria-label="{html.escape(title)}"></canvas>
<pre id="err"></pre>
<script>
  addEventListener('error', (e) => {{ document.getElementById('err').textContent = String(e.message || e); }});
  addEventListener('unhandledrejection', (e) => {{ document.getElementById('err').textContent = String(e.reason && e.reason.stack || e.reason); }});
</script>
<script type="module" src="./scene.js"></script>
</body>
</html>
"""


def metadata(title, part4):
    blocks = [b.strip() for b in re.split(r"\n\s*\n", part4) if b.strip()]
    lines = [x.strip().lstrip("-").strip() for b in blocks for x in b.splitlines()]
    at = next((i for i, x in enumerate(lines) if x.startswith("This is a work of fiction")), len(lines))
    story, sources = " ".join(lines[:at]), [x for x in lines[at:] if x and not x.startswith("#")]
    if not any("CC BY-SA 3.0" in x and "SCP Foundation" in x for x in sources):
        sources.insert(0, FICTION)
    if not any("Narration is synthetic" in x for x in sources):
        sources.append(LICENCE)
    return f"=== TITLE ===\n{title}\n\n=== DESCRIPTION ===\n{story}\n\nTIMELINE\n[[CHAPTERS]]\n\nSOURCES\n" + "\n".join("- " + x for x in sources) + f"\n\n{TAGS}\n"


class Dice:
    """the same uneven numbers every time for the same slug"""
    def __init__(self, seed):
        self.s = seed & 0xFFFFFFFF or 1

    def __call__(self, lo, hi):
        self.s ^= (self.s << 13) & 0xFFFFFFFF
        self.s ^= self.s >> 17
        self.s ^= (self.s << 5) & 0xFFFFFFFF
        return lo + self.s % (hi - lo + 1)


def parts_of(par, k=0):
    """[(share of the paragraph where it starts, words)]: sentences joined to pieces of about AIMS seconds (k: where to begin in it), none under 5 s"""
    total, out, gone, now = len(par.split()), [], 0, []
    count = lambda q: sum(len(x.split()) for x in q)  # noqa: E731
    for s in sentences(par):
        if count(now) > 5 * WPS and count(now) + len(s.split()) / 2 > AIMS[(k + len(out)) % len(AIMS)] * WPS:
            out.append((gone / total, " ".join(now)))
            gone, now = gone + count(now), []
        now.append(s)
    if out and count(now) < 5 * WPS:
        out[-1] = (out[-1][0], out[-1][1] + " " + " ".join(now))
    else:
        out.append((gone / total, " ".join(now)))
    return out


js = lambda v: json.dumps(v, ensure_ascii=False).replace('"', "'") if not isinstance(v, str) or "'" not in v else json.dumps(v, ensure_ascii=False)  # noqa: E731
rec = lambda d: "{ " + ", ".join(f"{k}: {v if isinstance(v, Raw) else js(v)}" for k, v in d.items() if v is not None) + " }"  # noqa: E731
ident = lambda s: re.sub(r"[^a-z0-9]", "", s.lower().replace("é", "e")) or "x"  # noqa: E731


class Raw(str):
    """written as it is"""


def first_word(s):
    return re.split(r"[\s,]", s)[0]


# the shots a paragraph of each kind of turn likes first; then the plain ones in turn
SHOTS = {"사건": [("truck", None)], "발견": [("hand", "medium")], "위험": [("push", None)], "선택": [("hand", "close")], "상실": [("hold", "wide")], "반전": [("push", None)]}
PLAIN = [("drift", "medium"), ("truck", None), ("hand", "full"), ("drift", "close"), ("hold", "wide"), ("hand", "medium")]
PLACE_AT = ["right3", "left3", None, "edgeR", "left3", "right3", "edgeL"]


def scene(slug, title, text, chapters, lib, folder):
    paras, turns, beats = st.paragraphs(text), st.turns(text), st.beats(text)
    people = cast_of(paras)
    paper = paper_words()
    seed = sum(ord(c) * (i + 7) for i, c in enumerate(slug)) * 31 % 90000 + 1000
    names = {ident(n): (n, role) for n, _, role in people[:12]}
    for b in beats:  # whoever a beat names is in the cast
        if b["who"] and ident(b["who"]) not in names and b["who"] not in ("hero", "host"):
            names[ident(b["who"])] = (b["who"], "man")
    objects, inserts = nouns({k: s for k, s in lib["objects"].items() if s[1] >= 20}) if lib else [], close_ups(lib["inserts"]) if lib else []
    where = os.path.relpath(os.path.join(st.ROOT, "pixelcore", "sets", "episode.js"), folder).replace(os.sep, "/")
    o = [f"// {title}", "// DRAFT of new_episode.py. The words over each row are what is spoken there. Where it says TODO the line is a guess from single words: look at the",
         "// paragraph, decide what the picture tells, change it, take the TODO away. film_check.mjs draws it: node tools/check/film_check.mjs <folder> --chapter 1 --sheet x.png",
         "", f"import {{ runEpisode }} from '{where}';", "", "// who they are, the same in every chapter. TODO roles (names as the script has them; how often they act or speak)",
         "const CAST = {", "  hero: { id: 'hero', role: 'researcher' },"]
    times = {ident(n): k for n, k, _ in people}
    o += [f"  {k}: {rec({'id': k, 'role': role})},".ljust(52) + f"// {n}{f', {times[k]}' if k in times else ''}" for k, (n, role) in names.items()]
    o += ["};", "", "const EPISODE = {", f"  slug: {js(slug)}, seed: {seed},", "  chapters: {"]
    for c, film in enumerate(chapters, 1):
        a, b = film["paras"]
        mine = paras[a - 1:b]
        body, dice = " ".join(mine), Dice(seed * 97 + c * 1009)
        o += ["", f"    // {'=' * 8} {c}. {film['title']}   paragraphs {a}-{b}, about {len(body.split()) / WPS / 60:.1f} min"]
        best = places_for(body, lib["biomes"]) if lib else ["corridor"]
        outdoor = bool(lib and lib["biomes"][best[0]])
        grade = mood(body, outdoor)
        width = 480 * max(3, min(5, round((b - a + 1) / 3)))
        # things: what is named most, unevenly along the way; no canoe in an office
        fits = [(rx, k) for rx, k in objects if lib["objects"][k][2] * (1 if outdoor else -1) >= 0]
        said = collections.Counter(k for p in mine for k in find(fits, p))
        things, x = {}, dice(60, 120)
        for k, _ in said.most_common(9):
            w = lib["objects"][k][0]
            if x + w / 2 > width - 50:
                break
            things[k] = {"id": k, "kind": k, "x": round(x + w / 2), "depth": Raw(f"{dice(8, 22) / 10}") if lib["objects"][k][1] > 58 else None}
            x += w + dice(34, 190)
        near = [k for k, _ in collections.Counter(k for p in mine for k in find(inserts, p)).most_common(6)]
        close = {k: {"id": ("close_" if k in things else "") + k.split("_")[0], "kind": k} for k in near}
        for q in close.values():  # (two close-ups of one word, or one with the name of a thing)
            if sum(r["id"] == q["id"] for r in close.values()) > 1 or q["id"] in things:
                q["id"] = "close_" + q["kind"]
        here = [k for k, (n, _) in names.items() if re.search(rf"\b{re.escape(n)}\b", body, re.I) or any(q["who"] and ident(q["who"]) == k and a <= q["p"] <= b for q in beats)]
        here = sorted(here, key=lambda k: -len(re.findall(rf"\b{re.escape(names[k][0])}\b", body, re.I)))[:3]
        for q in beats:
            k = ident(q["who"] or "")
            if a <= q["p"] <= b and k in names and k not in here:
                here.append(k)
        # from when to when somebody is there: a room in which all of them stand around from the first word to the last says nothing
        span = {}
        for k in here:
            at = [n for n, p in enumerate(mine, a) if re.search(rf"\b{re.escape(names[k][0])}\b", p, re.I)] + [q["p"] for q in beats if q["who"] and ident(q["who"]) == k and a <= q["p"] <= b]
            span[k] = (min(at), max(at))
        actors = []
        for q in beats:  # what a beat shows, when the library has it: there only for that paragraph
            it = q["threat"]
            if lib and it and a <= q["p"] <= b and it in lib["actors"] + lib["effects"] and not any(v["id"] == ident(it) for _, v in actors):
                actors.append(("actors" if it in lib["actors"] else "effects", {"id": ident(it), "kind": it, "x": None, "p": (lambda at: at[0] if at[0] == at[-1] else [at[0], at[-1]])([z["p"] for z in beats if z["threat"] == it and a <= z["p"] <= b])}))
        hx = round(width * 0.3) + dice(-40, 40)
        o += [f"    {c}: {{", f"      biome: {rec({'kind': best[0]})}," + f"   // TODO place; the words also fit: {', '.join(best[1:]) or '-'}"]
        if len(body.split()) / WPS > 300:
            o.append("      // TODO over five minutes in one place: a second one beside it?   biomes: [{ kind, x1: 960 }, { kind, x0: 960 }]  instead of biome, and people who go there (path)")
        o += [f"      grade: {js(grade)},"] if grade else []
        o += [f"      worldW: {width}, paras: [{a}, {b}],", "      people: [", f"        {{ ...CAST.hero, x: {hx} }},"]
        for i, k in enumerate(here):
            px = min(width - 60, hx + dice(74, 100)) if not i else round(width * [0.66, 0.1, 0.86, 0.5][(i - 1) % 4]) + dice(-50, 50)
            p = None if span[k] == (a, b) else span[k][0] if span[k][0] == span[k][1] else list(span[k])
            o.append(f"        {{ ...CAST.{k}, x: {max(50, min(width - 50, px))}, dir: {-1 if px > hx else 1}{f', p: {p}' if p else ''} }},")
        o += ["      ],"]
        for kind in ("actors", "effects"):
            have = [v for k, v in actors if k == kind]
            named = collections.Counter(k for k in (lib or {}).get(kind, []) if k not in ("person", "crowd") for _ in re.findall(rf"\b(?:a|an|the|my|his|her|our|of|in|two|three)\s(?:\w+\s)?{re.escape(k)}s?\b" if "_" not in k and k.islower() else r"(?!)", body, re.I))
            hint = ", ".join(f"{k} {n}" for k, n in named.most_common(6) if k not in {v["kind"] for v in have})
            for v in have:
                v["x"] = min(width - 60, hx + dice(150, 240))
            if have or hint:
                o.append(f"      {kind}: [{', '.join(rec(v) for v in have)}]," + (f"   // TODO the words also name: {hint}" if hint else "   // TODO where"))
        o += ["      objects: [   // TODO what stands there, what has been used, the one thing that is odd" if things else "      objects: [],   // TODO: no thing of the library is named here"]
        o += [f"        {rec(t)}," for t in things.values()] + (["      ],"] if things else [])
        if close:
            o += ["      inserts: ["]
            o += [f"        {rec(q)}," + (f"   // TODO its words, out of the story: {paper[q['kind']]}" if q["kind"] in paper else "") for q in close.values()]
            o += ["      ],"]
        o += ["      rows: ["]
        shown = set()
        last, seen, turn, walked, used_close = None, None, dice(0, 5), 0, collections.Counter()
        for n, p in enumerate(mine, a):
            kind, what = turns.get(n, ("", ""))
            o.append(f"        // ---- {n}{f' · {kind}: {what}' if kind else ''} ({len(p.split()) / WPS:.0f} s)")
            lines = []
            for i, (f, words) in enumerate(parts_of(p, turn)):
                cu = [k for k in find(inserts, words, close) if k in close and close[k]["id"] != last and used_close[k] < 3]
                ob = [k for k in find(fits, words, things) if k in things and k != last]
                who = [k for k in here if k != last and span[k][0] <= n <= span[k][1] and re.search(rf"\b{re.escape(names[k][0])}\b", words, re.I)]
                row = {"p": n, "f": Raw(f"{f:.2f}".rstrip("0")) if f else None}
                if cu and turn % 2:
                    row |= {"type": "insert", "on": close[cu[0]]["id"]}
                    used_close[cu[0]] += 1
                elif i == 0 and kind == "사건" and walked < 2 and n > a and last != "hero":
                    row |= {"type": "follow", "who": "hero"}
                    walked += 1
                else:
                    on = (ob + who if turn % 3 else who + ob) or [next((k for k in [*things, *here][turn % 5:] + [*things, *here] if k != last and (k in things or span[k][0] <= n <= span[k][1])), "hero") if last == "hero" else "hero"]
                    t, size = SHOTS[kind][0] if i == 0 and kind in SHOTS else PLAIN[turn % len(PLAIN)]
                    while (size or "wide") == seen:
                        turn += 1
                        t, size = PLAIN[turn % len(PLAIN)]
                    row |= {"type": t, "on": on[0], "size": size, "at": ["right3", "left3"][turn % 2] if t == "push" else PLACE_AT[turn % len(PLACE_AT)]}
                last, seen = row.get("on") or row.get("who"), None if row["type"] in ("insert", "follow") else row.get("size") or "wide"
                turn += 1
                lines.append((f, row, words))
            for q in (q for q in beats if q["p"] == n):
                i = p.find(q["words"])
                f = len(p[:i].split()) / len(p.split()) if i >= 0 else 0
                who, it = ident(q["who"] or "hero"), ident(q["threat"] or "")
                threat = next((m for m in [*(v["id"] for _, v in actors), *things, *(r["id"] for r in close.values()), *here, "hero"] if it and (ident(m) == it or ident(m).startswith(it))), None)
                strength = {"strength": q["strength"]} if q["strength"] else {}
                row = {"p": n, "f": Raw(f"{f:.3f}".rstrip("0").rstrip(".")) if f else None, "beat": q["beat"], "who": who if who in here else "hero", "threat": threat, **strength, "appear": Raw("true") if threat in {v["id"] for _, v in actors} and q["beat"] in ("startle", "reveal") and threat not in shown else None}
                shown.add(threat)  # (appear: unseen from the start of the chapter until this beat, so only the first beat may say it)
                row["emote"] = q["emote"] if q["beat"] != "dread" or q["emote"] != "!" else None
                if q["beat"] in ("startle", "reveal") and threat is None and it:
                    lines.append((f, None, f"TODO the beat {q['beat']} wants to see '{q['threat']}': give it an actor, effect or object with that id, then: {rec({**row, 'threat': it})}"))
                    if q["beat"] == "reveal":
                        continue
                lines = [x for x in lines if x[1] is None or "beat" in x[1] or abs(x[0] - f) * len(p.split()) > 4 * WPS]
                lines.append((f, row, f"THE WORD: {q['words']}"))
            for f, row, words in sorted(lines, key=lambda x: (x[0], x[1] is not None)):
                o.append(f"        // {words}" if row is None else f"        {rec(row)},".ljust(92) + f" // {words}")
            if kind == "반전" and not any(q["p"] == n for q in beats):
                o.append("        // TODO a reversal and no beat in the script: a reveal or a startle here?")
        o += ["      ],", "    },"]
    o += ["  },", "};", "", "await runEpisode(EPISODE);", ""]
    return "\n".join(o)


# what a word of the narration may sound like; only what tools/sfx.py has is offered
SOUNDS = [(r"knock(?:ed|ing|s)?", "knock x3"), (r"slam(?:med|s)?", "slam !"), (r"doors? (?:opened|closed|swung|shut|creaked)|(?:opened|closed|shut) (?:the|my|his|her|a) door", "door"), (r"(?:un)?locked|bolted|latch", "lock"), (r"footsteps?|walked (?:up|down|over|in|out)|boots", "steps"),
          (r"gravel", "gravel"), (r"drip(?:ped|ping|s)?", "drip"), (r"splash(?:ed)?", "splash"), (r"bells?", "bell"), (r"(?:tele)?phone rang|rang (?:me|him|her|them)", "phone"), (r"click(?:ed|ing|s)?", "click"), (r"static", "static"), (r"siren|alarm", "siren"), (r"horn", "horn"),
          (r"thunder", "thunder"), (r"(?:the|a|one) shots?|fired", "shot !"), (r"crack(?:ed|ing)", "crack"), (r"rumbl(?:e|ed|ing)|trembled|shook (?!his|her|my|hands)", "rumble"), (r"glass broke|smashed|shattered", "glass"), (r"turned the page|unfolded|tore|envelope", "paper"), (r"wrote|pencil", "pencil"),
          (r"the keys|bunch of keys", "keys"), (r"(?:struck|lit) a match", "match"), (r"heart (?:was|went|beat|pound)\w*|heartbeat", "heart"), (r"breath(?:ed|ing)", "breath"), (r"whisper(?:ed|ing)?", "whisper"), (r"humm(?:ed|ing)", "hum_voice"), (r"growl(?:ed|ing)?", "growl"),
          (r"howl(?:ed|ing)?", "howl"), (r"scream(?:ed|ing)?", "scream !"), (r"crows?", "crow"), (r"engine|started the (?:truck|car)", "engine"), (r"clang(?:ed)?|hit the (?:pipe|rail)", "metal")]
ROOMS = [(r"forest|farm|field|village|street|yard|road", "night"), (r"snow|mountain|desert", "wind"), (r"ocean|ship|harbour|beach|sea", "sea"), (r"river|lake|water", "river"), (r"tunnel|cave|mine|sewer|shaft", "cave"), (r"factory|boiler|control|lab", "machine"), (r"train|rail", "train"), (r"forge|hearth", "fire")]


def sound(paras, beats, places, chapters):
    import sfx
    import soundscape
    o = ["# paragraph | words | action   (tools/soundscape.py says what there is). DRAFT of new_episode.py",
         "# The lines with # are offers, taken from single words: keep those that the picture or the story wants, drop the rest."]
    for c, place in zip(chapters, places):
        a, b = c["paras"]
        room = next((r for rx, r in ROOMS if re.search(rx, place) and r in sfx.ROOMS), "hall")
        o += ["", f"# ---- {c['title']} ({place})", f"{a} | | room {room}"]
        for n in range(a, b + 1):
            p, got = paras[n - 1], 0
            for q in (q for q in beats if q["p"] == n and q["sound"]):
                act = q["sound"]
                try:
                    if first_word(act) not in ("room", "bed", "pause", *soundscape.VOCAL_MODES):
                        soundscape.effects(act)
                    o.append(f"{n} | {'' if first_word(act) in ('room', 'bed') else q['words']} | {act}")
                except SystemExit as e:
                    o.append(f"# TODO {n} | {q['words']} | {act}      ({e})")
            for s in sentences(p):
                for rx, act in SOUNDS:
                    m = re.search(rf"\b(?:{rx})\b", s, re.I)
                    if not m or first_word(act) not in sfx.SHOTS or got >= 2:
                        continue
                    words = " ".join(s[:m.start()].split(" ")[-3:]) + s[m.start():m.end()]
                    if p.count(words) == 1:
                        o.append(f"# {n} | {words.strip()} | {act}")
                        got += 1
                    break
    return "\n".join(o) + "\n"


# ---- all of it -------------------------------------------------------------------------------------------------------------------
def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def settle(src, dst):
    """rename; on Windows a virus scanner or the indexer holds new files for a moment"""
    for wait in (0.2, 0.5, 1, 2, 4, None):
        try:
            return os.rename(src, dst)
        except PermissionError:
            if wait is None or os.path.exists(dst):
                raise
            time.sleep(wait)


def unknown_words(paras):
    """names and words nobody has checked the pronunciation of"""
    try:
        import say
        import tts_text
        return [w for _, w in tts_text.scan(paras, say.SAYS, say.ABBR)]
    except Exception as e:  # the voice tools are being worked on: this is only a hint
        return [f"(not asked: {type(e).__name__} {e})"]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("script"), ap.add_argument("slug", nargs="?")
    ap.add_argument("--out", default=VIDEOS), ap.add_argument("--bgm", choices=bgm.NAMES), ap.add_argument("--number", type=int), ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    sys.path.insert(0, os.path.join(TOOLS, "check"))
    import script_check
    text, out = st.read(a.script), os.path.abspath(a.out)
    trial = out != os.path.abspath(VIDEOS)
    problems, notes, size = script_check.read(a.script)
    if problems:
        sys.exit("script_check: " + "\n  ".join(["the script is not ready", *problems]))
    title = st.title(text)
    slug = a.slug or slug_of(title)
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
        sys.exit(f"slug: small letters, digits and single hyphens, got {slug}")
    folder = os.path.join(out, slug)
    if os.path.exists(folder):
        sys.exit(f"{folder} is there already: nothing was changed")
    if not trial and (st.used(slug) or os.path.dirname(os.path.abspath(a.script)) != os.path.abspath(st.SCRIPTS)):
        sys.exit(f"the script must wait in scripts/daily/, and {slug} must not have one in scripts/daily/used/")
    taken = numbers(VIDEOS, out)
    nn = a.number or max(taken, default=0) + 1
    if nn in taken:
        sys.exit(f"number {nn:02d} belongs to {taken[nn]}")

    paras = st.paragraphs(text)
    chapters, lib, beats = film_json(st.chapters(text), len(paras)), library(), st.beats(text)
    places = [places_for(" ".join(paras[c["paras"][0] - 1:c["paras"][1]]), lib["biomes"])[0] if lib else "corridor" for c in chapters]
    print(f"{slug}: number {nn:02d}, {size}, {len(chapters)} chapters, {len(beats)} beats")
    if a.dry_run:
        return print("dry run: nothing was written")

    os.makedirs(out, exist_ok=True)
    log = os.path.join(out, "bgm_log.txt")
    if trial and not os.path.exists(log) and os.path.exists(os.path.join(VIDEOS, "bgm_log.txt")):
        shutil.copy(os.path.join(VIDEOS, "bgm_log.txt"), log)
    part = tempfile.mkdtemp(prefix=f".{slug}.", dir=out)
    before = open(log, encoding="utf-8").read() if os.path.exists(log) else None
    try:
        if a.bgm:
            with open(log, "a", encoding="utf-8", newline="\n") as f:
                f.write(f"{slug} {a.bgm}\n")
        bed = a.bgm or bgm.pick(slug, log)
        meta = {"dest": f"{CHANNEL}/{nn:02d}_{slug}", "bgm": bed}
        if trial:
            meta["script"] = os.path.basename(a.script)
            shutil.copy(a.script, os.path.join(part, meta["script"]))
        write(os.path.join(part, "video.json"), json.dumps(meta, indent=1, ensure_ascii=False) + "\n")
        write(os.path.join(part, "film.json"), film_text(chapters))
        write(os.path.join(part, "index.html"), page(title))
        write(os.path.join(part, "scene.js"), scene(slug, title, text, chapters, lib, folder))
        write(os.path.join(part, "sound.txt"), sound(paras, beats, places, chapters))
        write(os.path.join(part, "deliver", f"{slug}_metadata.txt"), metadata(title, st.section(text, st.P4)))
        os.chmod(part, 0o755)
        settle(part, folder)
    except BaseException:
        shutil.rmtree(part, ignore_errors=True)
        if before is not None:
            write(log, before)
        raise
    if not trial:
        settle(a.script, os.path.join(st.SCRIPTS, "used", f"{slug}__{os.path.basename(a.script)}"))

    new = unknown_words(paras)
    print(f"made {folder} (music: {bed})")
    print(f"names and words the voice has not been checked for ({len(new)}): {', '.join(new) or '-'}" + ("\n  -> python tools/tts_text.py --scan <script>, then tools/say.py" if new else ""))
    for n in script_check.not_ready(notes):
        print("the script itself: " + n)
    print("by hand now: scene.js (every TODO), 1-3 things of its own (EPISODE.objects, EPISODE.effects), sound.txt, the thumbnail (tools/thumbs/make_thumb.py)")
    print(f"then: python tools/check/episode_check.py {folder if trial else slug}")


if __name__ == "__main__":
    main()
