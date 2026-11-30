# -*- coding: utf-8 -*-
# Miya's Note composition builder v3 (new look: one picture per meaning unit, focus camera, 5 transitions, synced SFX).
# usage: SLUG=x python3 build3.py [OUTDIR]
# env: PLAN=1   only write videos/<slug>/plan.json (unit split) and exit
#      SEL="1,2" build a partial test;  VERT=1  vertical 1080x1920 (Shorts, no logo)
#      FALLBACK=1  a unit without art3/<uid>.svg reuses the scene picture art/<id>.svg (tests only)
import os as _o, sys as _s; _T = _o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))); _s.path[:0] = [_T] + [_T + '/' + _d for _d in ('build', 'check', 'fix', 'preview', 'writing')]   # tools root (libraries) + sibling folders, 2026-11-14 layout
import os, re, sys, json, html, shutil, subprocess, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import *
import numpy as np
import scalefix, palettes, labels_lib, caption_hl, frog, frog_rig, motions
SCENES = load_scenes()
CFG = load_config()
B = wdir() + '/build'
VERT = os.environ.get('VERT') == '1'
W, H = (1080, 1920) if VERT else (1920, 1080)
CX, CY = (540, 860) if VERT else (960, 500)          # centre object position (zoom-through / match pivot)
OUT = sys.argv[1] if len(sys.argv) > 1 else f'{REPO}/render/{SLUG}'
SEL = [int(x) for x in os.environ.get('SEL', '').split(',') if x] or list(range(1, len(SCENES) + 1))
LEAD, GAP, TAIL = (0.3, 0.5, 1.2) if VERT else (1.0, 0.8, 2.5)
OUTRO = SCENES[-1][0] == 'OUTRO' and not VERT      # fixed outro scene appended by paths.load_scenes (2026-10-24)
if OUTRO: TAIL = 4.0                                 # narration ~6.4 s (am_michael, 2026-10-26) + 4 s = the last ~10 s of every long form
# 2026-10-22 (owner): camera tracking + object motions carry the picture, so cuts are 1.5x longer than before.
# PACE multiplies maxu/slow/minu of the default AND of any config HOOK; config PACE = 1 rebuilds an old plan unchanged.
PACE = getattr(CFG, 'PACE', 1.5)
MAXU = 6.2 * PACE     # target max seconds per unit (narration part); +gap keeps every unit <= 7 s * PACE
# 2026-10-16 (learned in the cine experiment, guideline 20-2): the first minutes must change picture more often.
# config HOOK = dict(until=300, maxu=4.5): scenes that START before `until` seconds split at maxu instead of MAXU (more pictures).
# Shorts: HOOK = dict(until=999, maxu=4.8). Extra keys (2026-10-16): minu (min on-screen s, default 5.667 before PACE), minu_slow (6.667), slow (fewer pictures in slow scenes; changes uids).
# 2026-10-17 defaults (guideline 20-2/21, used for left-handed-ten-percent and desert-oasis remakes): a config WITHOUT HOOK gets
# long = dict(until=300, maxu=5.5), Shorts (VERT) = dict(until=999, maxu=6.0, slow=7.5); min on-screen 8.5 s (slow scenes 10 s) since 2026-10-25.
# `HOOK = None` in config.py turns pacing off (old unit split, needed only to rebuild an old plan.json unchanged).
# (2026-10-25, miya: scene changes felt too fast once object motions went in) minu / minu_slow = 5.667 / 6.667 before PACE = 8.5 s / 10 s minimum on screen
# whenever a scene is long enough for its pictures; a scene too short for them shares its time evenly (no picture is ever dropped).
HOOK_DEFAULT = dict(until=999, maxu=6.0, slow=7.5, minu=5.667, minu_slow=6.667) if VERT else dict(until=300, maxu=5.5, minu=5.667, minu_slow=6.667)
HOOK = getattr(CFG, 'HOOK', HOOK_DEFAULT)
if HOOK: HOOK = {**{k: v for k, v in HOOK_DEFAULT.items() if k in ('minu', 'minu_slow')}, **HOOK}   # a config HOOK without minu keeps the default minimum
if HOOK: HOOK = {k: (v * PACE if k in ('maxu', 'slow', 'minu', 'minu_slow') else v) for k, v in HOOK.items()}
timing = json.load(open(B + '/timing_base.json')); D = timing['D']
BGMODE = getattr(CFG, 'BG', {})
ART3 = f'{vdir()}/art3'


def run(*a):
    return subprocess.run(a, capture_output=True, text=True)


def dur(f):
    return float(run('ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f).stdout)


# ---------- scene start times ----------
starts = {}; t = LEAD
for i in SEL:
    starts[i] = t; t += D[i - 1] + GAP
TOTAL = round(starts[SEL[-1]] + D[SEL[-1] - 1] + TAIL, 3)
# 2026-10-16 user decision (after watching the Shorts): cuts were all too fast. Explanations, numbers/graphs and key
# moments stay on one picture longer; energy comes from motion inside the picture, not only from cuts (guideline 20-2).
# Slow scenes: config SLOW = [scene numbers] plus, automatically, scenes with 2+ numbers or an explanation cue.
# They split at SLOWU seconds (config HOOK['slow'], default 8.5) and get the calm transitions (fade/match/eye/iris/slide).
SLOWU = (HOOK or {}).get('slow', 8.5 * PACE)
SLOW_RE = re.compile(r"\b(because|which means|that means|in other words|the reason|imagine|think of|picture this|for example|compared|times (?:more|less|faster|bigger|smaller)|percent|equation|formula)\b", re.I)
def is_slow_scene(i):
    if i in set(getattr(CFG, 'SLOW', [])): return True
    if i in set(getattr(CFG, 'NOT_SLOW', [])): return False
    if SCENES[i - 1][2] == 'chalk': return False
    t = SCENES[i - 1][4]
    return len(re.findall(r'\d[\d,.]*', t)) >= 2 or bool(SLOW_RE.search(t))
SLOW_SC = {i for i in SEL if is_slow_scene(i)}
def MX(i):   # max narration seconds per unit for scene i (HOOK pacing)
    if i in SLOW_SC and 'slow' in (HOOK or {}): return max(SLOWU, MAXU)   # only when the config asks for fewer, longer pictures
    return HOOK['maxu'] if HOOK and starts.get(i, 1e9) < HOOK.get('until', 300) else MAXU


# ---------- sentence timing model (narration time of every character) ----------
def sentences(text):
    out = []
    for piece in re.split(r'(?<=[.?!])\s+', text.strip()):
        if out and (re.search(r'(?:^|\s)(?:[A-Z][a-z]*|[A-Z]\.)\s[A-Z]\.$', out[-1])
                    or (re.search(r'(?:^|\s)[A-Z]\.$', out[-1]) and re.match(r'[A-Z]\.(?:\s|$)', piece))):   # "C. M. Kosemen   # a middle initial ("George W. Bush", "H. W.") is not a sentence end; "vitamin A." is
            out[-1] += ' ' + piece
        else:
            out.append(piece)
    return out


def pauses(i):
    r = run('ffmpeg', '-nostats', '-i', f'{B}/s{i:02d}.wav', '-af', 'silencedetect=noise=-35dB:d=0.12', '-f', 'null', '-')
    s = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r.stderr)]
    e = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r.stderr)]
    d = D[i - 1]
    return [((a + b) / 2, b - a) for a, b in zip(s, e) if a > 0.2 and b < d - 0.2]


# Word times come from tools/build/align.py (speech recognition on the real narration), never from a character-count estimate.
WORDS = {}; _wj = f'{B}/words.json'
if os.path.exists(_wj):
    _wd = json.load(open(_wj))['scenes']
    for i in SEL:
        _e = _wd.get(f'{i:02d}')
        if _e and len(_e['words']) == len(SCENES[i - 1][4].split()):
            WORDS[i] = _e
_bad = [(i, round(WORDS[i]['cov'], 2)) if i in WORDS else (i, 'no words') for i in SEL if i not in WORDS or WORDS[i]['cov'] < 0.9]
if _bad and not os.environ.get('ALIGN_LOOSE'):
    sys.exit(f'ALIGN: {len(_bad)} scene(s) without usable word times (run `SLUG={SLUG} python3 tools/build/align.py`): {_bad[:12]} '
             '- scene text edited since alignment, or < 90 % of the words recognised in the narration')
TOK = {i: [(m.start(), m.end()) for m in re.finditer(r'\S+', SCENES[i - 1][4])] for i in SEL}


def tchar(i, idx):
    """scene-relative narration time of character index idx (inside a word: interpolated within that word)"""
    tk = TOK[i]; w = WORDS[i]['words'] if i in WORDS else None
    if w is None:   # ALIGN_LOOSE only: old estimate, sentence-proportional
        text = SCENES[i - 1][4]; pos = 0
        for n, (s, a, b) in enumerate(model[i]):
            j = text.find(s, pos)
            if j <= idx < j + len(s) + 1 or n == len(model[i]) - 1:
                return a + (b - a) * min(max((idx - j) / max(len(s), 1), 0), 1)
            pos = j + len(s)
        return D[i - 1]
    prev = None
    for k, (a, b) in enumerate(tk):
        if idx <= b:
            if idx >= a:
                return w[k][0] + (w[k][1] - w[k][0]) * (idx - a) / max(b - a, 1)
            e0 = w[k - 1][1] if k else 0.0                      # in the gap before word k
            pe = tk[k - 1][1] if k else 0
            return e0 + (w[k][0] - e0) * (idx - pe) / max(a - pe, 1)
    return min(w[-1][1], D[i - 1])


model = {}; snap_report = {}
for i in SEL:
    text = SCENES[i - 1][4]; ss = sentences(text); d = D[i - 1]
    offs = []; pos = 0
    for x in ss:
        j = text.find(x, pos); offs.append(j); pos = j + len(x)
    if i in WORDS:
        bounds = [0.0] + [tchar(i, j) for j in offs[1:]] + [d]
        snap_report[i] = 'words'
    else:
        ch = [len(x) + 1 for x in ss]; tot = sum(ch); prop = [0.0]; c = 0
        for x in ch[:-1]:
            c += x; prop.append(d * c / tot)
        prop.append(d); bounds = prop; snap_report[i] = 'prop'
    model[i] = [(ss[k], bounds[k], bounds[k + 1]) for k in range(len(ss))]


# ---------- unit split: sentence/clause atoms merged to <= MAXU seconds ----------
def split_atom(i, c0, c1):
    text = SCENES[i - 1][4]
    if tchar(i, c1) - tchar(i, c0) <= MX(i):
        return [(c0, c1)]
    seg = text[c0:c1]
    pts = [c0 + m.end() for m in re.finditer(r'[,;:](?=\s)|\s—\s', seg) if 0 < m.end() < len(seg) - 6]
    if not pts:
        pts = [c0 + m.end() for m in re.finditer(r'\s', seg) if 8 < m.end() < len(seg) - 8]
    if not pts:
        return [(c0, c1)]
    half = (tchar(i, c0) + tchar(i, c1)) / 2
    p = min(pts, key=lambda q: abs(tchar(i, q) - half))
    return split_atom(i, c0, p) + split_atom(i, p, c1)


def units_of(i):
    text = SCENES[i - 1][4]; atoms = []; pos = 0
    for (s, a, b) in model[i]:
        j = text.find(s, pos); atoms += split_atom(i, j, j + len(s)); pos = j + len(s)
    # snap every atom start to the real first character (skip whitespace)
    atoms = [(a + (len(text[a:]) - len(text[a:].lstrip())), b) for a, b in atoms]
    us = []; cur = [atoms[0][0], atoms[0][1]]
    for (a, b) in atoms[1:]:
        if tchar(i, b) - tchar(i, cur[0]) <= MX(i):
            cur[1] = b
        else:
            us.append(tuple(cur)); cur = [a, b]
    us.append(tuple(cur))
    if len(us) > 1 and tchar(i, us[-1][1]) - tchar(i, us[-1][0]) < 2.0:
        # first try to move trailing atoms of the previous unit into the short last unit (keeps both <= MX(i))
        span = lambda a, b: tchar(i, b) - tchar(i, a)
        inner = [a for (a, b) in atoms if us[-2][0] < a < us[-2][1]]
        fixed = False
        for cut in reversed(inner):
            if span(cut, us[-1][1]) > MX(i): break
            if span(cut, us[-1][1]) >= 2.0 and span(us[-2][0], cut) >= 2.0:
                us = us[:-2] + [(us[-2][0], cut), (cut, us[-1][1])]; fixed = True; break
        if not fixed and span(us[-2][0], us[-1][1]) <= MX(i) + 0.8:
            us = us[:-2] + [(us[-2][0], us[-1][1])]
    # a very short unit (< 1.6 s of narration, e.g. "Start with the hunter.") is merged into its neighbour
    # (the 2026-10-16 minimum on-screen time is applied later by moving cut times, see MINU, so no drawn picture is lost)
    k = 0
    while len(us) > 1 and k < len(us):
        a, b = us[k]
        if tchar(i, b) - tchar(i, a) < 1.6:
            j = k + 1 if k + 1 < len(us) else k - 1
            lo, hi = min(us[k][0], us[j][0]), max(us[k][1], us[j][1])
            us = [u for m, u in enumerate(us) if m not in (k, j)]; us.insert(min(k, j), (lo, hi)); k = 0; continue
        k += 1
    return us


# Re-timing keeps the unit split of an existing plan.json (the pictures are drawn per unit uid); only the times change.
# UNITS=new forces a fresh split (tools/build/remake.py does that; so does a video without a plan.json).
_plan0 = f'{vdir()}/plan.json'
FIXED = os.path.exists(_plan0) and os.environ.get('UNITS') != 'new' and not os.environ.get('SEL')


def fixed_units(i):
    text = SCENES[i - 1][4]
    if SCENES[i - 1][0] == 'OUTRO': return [(0, len(text))]      # one fixed picture, not in plan.json
    pj = [p['text'] for p in json.load(open(_plan0)) if p['scene'] == i]; pos = 0; st = []
    for t in pj:
        j = text.find(t, pos)
        assert j >= 0, (f'scene {i}: unit text of plan.json not found in the scene text (script edited? run with UNITS=new)', t[:50])
        st.append(j); pos = j + len(t)
    st[0] = 0 if text[:st[0]].strip() == '' else st[0]
    return [(st[k], st[k + 1] if k + 1 < len(st) else len(text)) for k in range(len(st))]


units = []; n = 0
for i in SEL:
    kind = SCENES[i - 1][2]; text = SCENES[i - 1][4]
    last_scene = (i == SEL[-1])
    s1_scene = TOTAL if last_scene else starts[SEL[SEL.index(i) + 1]]
    if kind == 'chalk':
        n += 1
        units.append(dict(n=n, uid=f'U{n:03d}', scene=i, kind='chalk', c0=0, c1=len(text), text=text, t0=0.0 if i == SEL[0] else starts[i], t1=s1_scene))
        continue
    us = units_of(i) if not FIXED else fixed_units(i)
    for k, (a, b) in enumerate(us):
        n += 1
        t0 = (0.0 if i == SEL[0] else starts[i]) if k == 0 else starts[i] + tchar(i, a)
        t1 = s1_scene if k == len(us) - 1 else starts[i] + tchar(i, us[k + 1][0])
        units.append(dict(n=n, uid=f'U{n:03d}', scene=i, kind='ill', c0=a, c1=b, text=text[a:b].strip(), t0=t0, t1=t1))
# partial test (SEL without scene 1): numbering restarts at 1, so take each picture's uid from the full plan.json instead
_plan = f'{vdir()}/plan.json'
if os.environ.get('SEL') and os.environ.get('PLAN') != '1' and os.path.exists(_plan):
    _map = {(p['scene'], p['text']): p['uid'] for p in json.load(open(_plan))}
    for u in units:
        if u['kind'] == 'ill':
            u['uid'] = _map.get((u['scene'], u['text']), u['uid'])
# ---------- minimum on-screen time (2026-10-16 user: "cuts after only 2-3 s feel too fast", and "use every picture
# we drew"): cut times inside a scene move so every picture stays >= MINU s (slow scenes >= MINU_SLOW), keeping each
# cut as close as possible to its word. No picture is dropped; if a scene is too short for all of its pictures at the
# minimum, they share the scene time evenly. config HOOK['minu'] (default 5.667 before PACE), HOOK["minu_slow"] (6.667).
MINU = (HOOK or {}).get('minu', 4.0 * PACE if HOOK else 0); MINU_SLOW = (HOOK or {}).get('minu_slow', MINU + 1.0 * PACE if MINU else 0)
retimed = 0
if MINU:
    for i in SEL:
        us_ = [u for u in units if u['scene'] == i and u['kind'] == 'ill']
        if len(us_) < 2: continue
        m = MINU_SLOW if i in SLOW_SC else MINU
        b = [us_[0]['t0']] + [u['t0'] for u in us_[1:]] + [us_[-1]['t1']]
        nseg = len(us_); m = min(m, (b[-1] - b[0]) / nseg)
        for k in range(1, nseg):                     # forward: each piece at least m
            b[k] = max(b[k], b[k - 1] + m)
        for k in range(nseg - 1, 0, -1):             # backward: leave room for the pieces after it
            b[k] = min(b[k], b[k + 1] - m)
        for k, u in enumerate(us_):
            if abs(u['t0'] - b[k]) > 1e-6 and k: retimed += 1
            u['t0'], u['t1'] = (u['t0'] if k == 0 else b[k]), (u['t1'] if k == nseg - 1 else b[k + 1])
for u in units:
    assert u['t1'] - u['t0'] > 1.5, ('unit too short', u)

# ---------- transitions (word rule may repeat, word-less cuts avoid only the previous type; hard around chalk; match only inside a scene) ----------
TR_WORDS = [   # a word in the unit text picks a transition that shows the same idea (70 % of the time, if allowed here)
    ('push', r'\b(fall\w*|fell|drop\w*|sink\w*|sank|plung\w*|descend\w*|rising|climb\w*|ascend\w*)\b'),
    ('whip', r'\b(speed\w*|race\w*|racing|rush\w*|sudden\w*|instant\w*|flash\w*)\b'),
    ('tilt', r'(\bimagine\b|\bwhat if\b|\bsurpris\w*|\btwist\w*)'),
    ('eye',  r'\b(open\w*|wake|woke|awake\w*|realis\w*|realiz\w*|discover\w*|reveal\w*)\b'),
    ('wave', r'\b(water\w*|ocean\w*|sea|seas|wave\w*|flood\w*|tide\w*|liquid\w*|flow\w*)\b'),
    ('page', r'\b(chapter\w*|story|stories|history|book\w*|page\w*|record\w*)\b'),
    ('seam', r'\b(because|cause\w*|result\w*|therefore|consequence\w*|lead\w* to)\b'),
    ('zigzag', r'\b(break\w*|broke\w*|split\w*|tear\w*|tore|crack\w*|rip\w*|shatter\w*)\b'),
    ('diamond', r'\b(gem\w*|diamond\w*|crystal\w*|secret\w*|unlock\w*)\b'),
]
from motions import NEW_TR
rng = random.Random(20261009)
last2 = []; TR_COUNT = {}
for k, u in enumerate(units):
    if k == 0:
        u['tr'] = 'hard'; continue
    p = units[k - 1]
    if u['kind'] == 'chalk' or p['kind'] == 'chalk':
        u['tr'] = 'hard'; last2 = []; continue
    # 12 types (7 added 2026-10-14, user decision; the mosaic 'dots' was tried and dropped the same day): not every cut grows out of the centre object any more
    pool = ['zoom', 'fade', 'slide', 'match', 'wash', 'wipe', 'iris', 'eye', 'push', 'whip', 'tilt'] + NEW_TR   # 5 more 2026-10-22: seam, diamond, page, zigzag, wave
    if u['scene'] != p['scene']:
        pool.remove('match'); pool += ['zoom', 'wash', 'eye']   # scene change: favour the big covering cuts
    # (2026-10-22) pictures without a round centre object: 'match' (circle from the centre) and 'zoom' (into the centre) have nothing to grow from
    def _core(x):
        try: return bool(re.search(r'mv-(core|glint-core)', open(f'{ART3}/{x["uid"]}.svg', encoding='utf-8').read()))
        except OSError: return True
    if not (_core(u) and _core(p)): pool = [x for x in pool if x not in ('match', 'zoom')]
    # 'blinds' (colour bars dropping down) removed for all videos, user decision 2026-10-16
    if u['scene'] in SLOW_SC:   # slow scene: calm transitions only
        pool = [x for x in pool if x in ('fade', 'match', 'eye', 'iris', 'slide', 'zoom')] or ['fade']
    # (miya 2026-10-27) no blanket 'not the same as the last two': a transition whose word is in the narration is used whenever it is under
    # its fair share, even on consecutive cuts (the situation repeats); cuts without a word spread over the types by count (least used first,
    # ties by unit index) and only those avoid the previous cut's type
    fair = (sum(TR_COUNT.values()) + 1) / 16
    kw = [t for t, rx in TR_WORDS if t in pool and TR_COUNT.get(t, 0) <= fair * 1.3 and re.search(rx, u['text'], re.I)]
    if kw: u['tr'] = kw[0]
    else:
        rest = [x for x in pool if x not in last2[-1:]] or pool
        u['tr'] = sorted(rest, key=lambda x: (TR_COUNT.get(x, 0), (pool.index(x) + k) % len(pool)))[0]
    last2.append(u['tr']); TR_COUNT[u['tr']] = TR_COUNT.get(u['tr'], 0) + 1
TIN = {'hard': 0.0, 'zoom': 0.5, 'fade': 0.6, 'slide': 0.7, 'match': 0.9, 'wash': 0.0,
       'wipe': 0.8, 'iris': 0.9, 'eye': 0.8, 'blinds': 0.65, 'push': 0.7, 'whip': 0.45, 'tilt': 0.8,
       'seam': 1.0, 'diamond': 0.9, 'page': 0.8, 'zigzag': 0.9, 'wave': 1.0}

# fixed outro: every long form uses the same picture (tools/assets/outro.svg, no text; the words come from the captions); never drawn by agents
for u in units:
    if SCENES[u['scene'] - 1][0] == 'OUTRO':
        os.makedirs(ART3, exist_ok=True)
        for ext in ('svg', 'json'):
            if os.path.exists(f'{ASSETS}/outro.{ext}'): shutil.copy(f'{ASSETS}/outro.{ext}', f'{ART3}/{u["uid"]}.{ext}')
# ---------- sidecars / art ----------
def side(u):
    f = f'{ART3}/{u["uid"]}.json'
    return json.load(open(f)) if os.path.exists(f) else {}


OPT = {}   # original art path -> svgo-optimized copy (filled before the facing pass, tools/build/svg_opt.py, 2026-10-29)
def art_path(u):
    f = f'{ART3}/{u["uid"]}.svg'
    if os.path.exists(f): return OPT.get(f, f), False
    assert os.environ.get('FALLBACK') == '1', ('missing art', u['uid'])
    return f'{vdir()}/art/{SCENES[u["scene"] - 1][3]}.svg', True



# ---------- mascot frog explainer (2026-10-24, guideline 7-2): sidecar "frog" on a picture, automatic on chalkboard scenes ----------
FROG_ON = getattr(CFG, 'FROG', True)


def unit_words(u):
    """absolute (start, end) of the spoken words of a unit (mouth sync)"""
    i = u['scene']
    if i not in WORDS: return []
    w = WORDS[i]['words']; c0, c1 = u.get('c0', 0), u.get('c1', 10 ** 9)
    return [(starts[i] + w[k][0], starts[i] + w[k][1]) for k, (a, b) in enumerate(TOK[i]) if a >= c0 and b <= c1 and k < len(w)]


def unit_wordlist(u):
    """[(word text, start, end)] of the spoken words of a unit (the frog's points / moods / moves are keyed by words)"""
    i = u['scene']
    if i not in WORDS: return []
    w = WORDS[i]['words']; c0, c1 = u.get('c0', 0), u.get('c1', 10 ** 9); tx = SCENES[i - 1][4]
    return [(tx[a:b], starts[i] + w[k][0], starts[i] + w[k][1]) for k, (a, b) in enumerate(TOK[i]) if a >= c0 and b <= c1 and k < len(w)]


def frog_of(u):
    if not FROG_ON or u['kind'] == 'chalk': return None
    return frog.spec(side(u), VERT)


def adj_focus(u, f):
    """(2026-10-24, miya) the frog is part of the picture: a zoom must never push it (or its hop targets) out of the frame -> lower the zoom, or drop it (None)"""
    if not f: return None
    fg = frog_of(u)
    if not fg: return f
    pts = [(fg['x'], fg['y'] - 45 * fg['s'])] + [(m.get('x', fg['x']), m.get('y', fg['y']) - 45 * m.get('s', fg['s'])) for m in (fg.get('moves') or [])]
    fx, fy, fs = float(f[0]), float(f[1]), float(f[2])
    while fs > 1.0:
        cx_ = min(max(fx, W / 2 / fs), W - W / 2 / fs); cy_ = min(max(fy, H / 2 / fs), H - H / 2 / fs)
        if all(abs(px - cx_) * fs < W / 2 * .86 and abs(py - cy_) * fs < H / 2 * .86 for px, py in pts): break
        fs = round(fs - .1, 2)
    return [fx, fy, fs] if fs >= 1.15 else None


CHALK_FROG = dict(x=190, y=H - 32, s=2.6, flip=1, point=None, delay=0.3)   # bottom-left on the chalkboard (vertical: same corner)


# which units should carry the explainer frog (suggestion for the picture agents): explanation scenes, every other unit, at most ~22 % of all units
FROG_HINT = {}
if FROG_ON:
    # 2026-10-25 (miya: the frog should appear more and more varied): 2026-10-26 (miya: still too few): about every 2nd picture unit (cap 50 %), any scene kind, not in the first 4 s
    _gap = 9; _cap = max(1, int(.5 * len([x for x in units if x['kind'] != 'chalk'])))
    for u_ in units:
        if u_['kind'] == 'chalk' or SCENES[u_['scene'] - 1][0] == 'OUTRO': _gap = 9; continue
        _gap += 1
        if len(FROG_HINT) < _cap and _gap >= 2 and u_['t0'] > 4: FROG_HINT[u_['uid']] = True; _gap = 0

if FROG_ON and os.environ.get('PLAN') != '1':   # frog sidecar lint (guideline 7-2)
    for u_ in units:
        f_ = frog_of(u_) if u_['kind'] != 'chalk' else None
        for m_ in (frog.lint(f_, VERT) if f_ else []): print('WARNING: frog', u_['uid'], m_)

if os.environ.get('PLAN') == '1':
    if not getattr(CFG, 'PAL_DEFAULT', None): print('WARNING: config.py has no PAL_DEFAULT -> legacy purple/peach palette. Choose palettes from tools/palettes.py for this topic.')
    plan = []
    for k, u in enumerate(units):
        if u['kind'] == 'chalk' or SCENES[u['scene'] - 1][0] == 'OUTRO': continue   # the outro picture is fixed (tools/assets/outro.svg)
        sc = SCENES[u['scene'] - 1]
        plan.append(dict(uid=u['uid'], scene=u['scene'], title=sc[1], art_theme=sc[3], bg=BGMODE.get(sc[3], 'paper'), pal=palettes.describe(palettes.for_theme(CFG, sc[3])), text=u['text'],
                         dur=round(u['t1'] - u['t0'], 2), transition_in=u['tr'], prev=units[k - 1]['text'] if k and units[k - 1]['scene'] == u['scene'] else '',
                         nxt=units[k + 1]['text'] if k + 1 < len(units) and units[k + 1]['scene'] == u['scene'] else '', frog_hint=bool(FROG_HINT.get(u['uid']))))
    os.makedirs(vdir(), exist_ok=True)
    json.dump(plan, open(f'{vdir()}/plan.json', 'w'), ensure_ascii=False, indent=1)
    d = [p['dur'] for p in plan]
    print('units', len(plan), 'avg', round(sum(d) / len(d), 2), 'max', max(d), 'min', min(d), 'total', TOTAL)
    sys.exit(0)

os.makedirs(OUT, exist_ok=True)
import sfx_lib, sfx_pick, bgm_lib, facing, picev, fxlib, svg_opt
if os.path.islink(f'{OUT}/gsap'): os.unlink(f'{OUT}/gsap')
os.makedirs(f'{OUT}/gsap', exist_ok=True)
for name in ['Fredoka-700.woff2', 'PatrickHand-400.woff2', 'logo.png', 'grain.png'] + fxlib.COPY:   # 2026-10-29: gsap 3.15 + 14 plugins + anime.js
    dst = f'{OUT}/{name}'
    if os.path.islink(dst): os.unlink(dst)
    shutil.copy(f'{ASSETS}/{name}', dst)
sfx_lib.make_all(OUT)
# music style for the whole video (2026-10-27, guideline 9-4): config STYLE, else palette + script words (bgm_lib.style_for); 'cosmic' also switches
# the transition sounds, speed streaks and the sfx word table to the space family
BGM_STYLE = bgm_lib.style_for(CFG, [sc[4] for sc in SCENES], getattr(CFG, 'PAL_DEFAULT', None) or palettes.DEFAULT)
COSMIC = BGM_STYLE == 'cosmic'
print('music style', BGM_STYLE, '(config)' if getattr(CFG, 'STYLE', None) else '(auto)')
sfx_lib.make_chalk(f'{OUT}/chalk.wav') if hasattr(sfx_lib, 'make_chalk') else None

# ---------- caption lines ----------
LMAX, WMAX, CHARMAX = (22, 4, 30) if VERT else (30, 7, 46)


def split_lines(sent):
    words = sent.split(); lines = []; cur = []
    def clen(ws): return len(' '.join(ws))
    for w in words:
        if cur and clen(cur + [w]) > LMAX + 6:   # a long word would overflow the line: break before it
            lines.append(cur); cur = []
        cur.append(w)
        if clen(cur) >= LMAX or len(cur) >= WMAX:
            lines.append(cur); cur = []
        elif len(cur) >= (3 if VERT else 4) and re.search(r'[,;:]$', w):
            lines.append(cur); cur = []
    if cur:
        if lines and (len(cur) < 3 or clen(cur) < 12) and clen(lines[-1]) + 1 + clen(cur) <= CHARMAX and len(lines[-1]) + len(cur) <= WMAX + 2:
            lines[-1] += cur
        else:
            lines.append(cur)
    return [' '.join(l) for l in lines]


caps = []
for i in SEL:
    s0 = starts[i]; sc = []; text = SCENES[i - 1][4]; pos = 0
    for (s, a, b) in model[i]:
        j = text.find(s, pos); pos = j + len(s); lp = 0
        for ltxt in split_lines(s):
            k = s.find(ltxt, lp); lp = k + len(ltxt)
            sc.append([ltxt, s0 + tchar(i, j + k), s0 + tchar(i, j + k + len(ltxt))])
    for k, cp in enumerate(sc):
        end = sc[k + 1][1] if k + 1 < len(sc) else s0 + D[i - 1] + 0.25
        caps.append({'text': cp[0], 't0': cp[1], 't1': end, 'sp1': min(cp[2], end), 'scene': i})
prev = -1
for c in caps:
    assert c['t0'] < c['t1'] - 0.3, ('short/reversed caption', c)
    assert c['t0'] >= prev, ('non-monotonic', c); prev = c['t0']
assert max(len(c['text']) for c in caps) <= CHARMAX, max(caps, key=lambda c: len(c['text']))


# ---------- SVG inlining ----------
FACE = {}; FACEFIX = []; DIRC = {}; PIC = {}; PICPATH = {}   # direction sanity (2026-10-27, miya: fish swam backwards): travelling creatures must move the way they face (tools/facing.py)
def load_svg(n, path, world=None):
    s = open(path, encoding='utf-8').read()
    s = re.sub(r'<\?xml[^>]*\?>', '', s).strip()
    if path in FACE:
        s, fx_ = facing.apply(s, FACE[path], ctx=DIRC.get(n)); FACEFIX.extend((os.path.basename(path), g, w) for g, w in fx_)
    pre = f'u{n}_'
    ids = set(re.findall(r'\bid="([^"]+)"', s))
    def mv(m):
        tag = m.group(0); name = re.search(r'\bid="(mv-[^"]+)"', tag).group(1)
        tag = re.sub(r'\s*\bid="mv-[^"]+"', '', tag)
        if re.search(r'\bclass="', tag):
            tag = re.sub(r'\bclass="([^"]*)"', lambda mm: f'class="{mm.group(1)} mv {name}"', tag, 1)
        else:
            tag = tag[:-1].rstrip('/') + f' class="mv {name}"' + ('/>' if tag.endswith('/>') else '>')
        return tag
    s = re.sub(r'<[a-zA-Z][^>]*\bid="mv-[^"]+"[^>]*>', mv, s)
    ids = {x for x in ids if not x.startswith('mv-')}
    for x in ids:
        s = s.replace(f'id="{x}"', f'id="{pre}{x}"').replace(f'url(#{x})', f'url(#{pre}{x})').replace(f'href="#{x}"', f'href="#{pre}{x}"')
    s = re.sub(r'<svg\b[^>]*>', lambda m: re.sub(rf'\swidth="{W}"\s+height="{H}"', '', m.group(0)), s, count=1)   # only the root tag (a rect of the same size must keep its size)
    if world:   # (2026-10-24) one big picture (sidecar "world": [w, h]): the svg is w x h px, the camera travels across it (guideline 4-1B)
        s = re.sub(r'<svg\b', f'<svg style="width:{int(world[0])}px;height:{int(world[1])}px"', s, count=1)
    return s


# ---------- chalkboard (unchanged from v2) ----------
CHALK = CFG.CHALK
ROW_Y = [294, 459, 630]


def obj_timing(nn, u, t0, v0):
    """(2026-10-29, frog_rig contact acts) {group id: {kind, at, g, st, du, v0}} for every motion group of the unit's picture: the JS expression
    build3 tweens (same class + index as the motion loop) and the start / duration of its one-shot motion (frog_rig.obj_span, the numbers of
    motions.core_js / obj_js after the round-4 sanity), so a frog can be hit / splashed / bumped exactly when the object lands."""
    p, fb = art_path(u); svg = open(p, encoding='utf-8').read(); cnt = {}; out = {}
    for m in re.finditer(r'<g\b[^>]*\bid="(mv-[A-Za-z0-9-]+)"[^>]*>', svg):
        gid = m.group(1); kk = cnt.get(gid, 0); cnt[gid] = kk + 1
        at = dict(re.findall(r'(data-[a-z]+)="([^"]*)"', m.group(0)))
        if gid.startswith('mv-core-'):
            kind = 'core-' + motions.core_sanitize(gid[8:].split('-')[0], gid, keep=at.get('data-keep') == '1')
        elif gid.count('-') >= 2 and gid.split('-')[1] in motions.OBJ_KINDS:
            kind = motions.obj_sanitize(gid.split('-')[1], gid, keep=at.get('data-keep') == '1')
        else: continue
        sp_ = frog_rig.obj_span(kind, at)
        out[gid] = dict(kind=kind, at=at, g=f'gsap.utils.toArray("#w{nn} .{gid}")[{kk}]', st=(t0 + sp_[0]) if sp_ else None, du=sp_[1] if sp_ else None, v0=v0)
    return out


def frog_inject(svgtxt, u):
    d = frog_of(u)
    return frog.inject(svgtxt, frog.markup(f'u{u["n"]}', d), d.get('ride'), d.get('behind')) if d else svgtxt


def chalk_frog(i):
    if not FROG_ON: return ''
    return (f'<svg id="fgk{i}svg" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" style="position:absolute;left:0;top:0;pointer-events:none">'
            + frog.markup(f'k{i}', CHALK_FROG) + '</svg>')


CSRC_ST = ' style="left:340px"' if FROG_ON else ''


def chalk_html(i):
    c = CHALK[i]; out = [f'<div class="chalk" id="k{i}">']
    out.append(f'<div class="ct">{motions.chalk_title_html(c["title"])}</div><div class="cs">{html.escape(c["sub"])}</div>')   # round 4: written on letter by letter
    out.append(f'<div class="csrc"{CSRC_ST}>{html.escape(c["src"])}</div><div class="csig">Talking in class:<br>Miya</div>')
    for r, (lab, val, info, col, key) in enumerate(c['rows']):
        out.append(f'<div class="ph" id="k{i}ph{r}" style="top:{ROW_Y[r]}px"></div>')
        out.append(f'<div class="row {col}" id="k{i}r{r}" style="top:{ROW_Y[r]}px"><span class="l">{html.escape(lab)}</span>'
                   f'<span class="v">{html.escape(val)}</span><span class="n">{html.escape(info)}</span></div>')
    out.append(f'<div class="cc" id="k{i}cc">{html.escape(c["concl"][0])}</div><div class="cul" id="k{i}ul"></div>')   # round 4: chalk underline under the conclusion
    out.append(('<div class="chalks" style="left:430px">' if FROG_ON else '<div class="chalks">') + '<i style="background:#f4f1e8"></i><i style="background:#efca69"></i><i style="background:#e5826b"></i><i style="background:#9fd0e6"></i></div>')
    out.append('<div class="erasers"><b></b><b></b></div>' + chalk_frog(i) + '</div>')
    return '\n'.join(out)


# ---------- html ----------
WASHC = {'paper': '#ece4d1', 'night': '#14122b', 'dusk': '#5a4562'}      # old default; the palette of each scene overrides it (tools/palettes.py)
def washc(u):
    th = SCENES[u['scene'] - 1][3]; w = palettes.PALETTES[palettes.for_theme(CFG, th)]['wash']
    return dict(zip(('paper', 'night', 'dusk'), w))
import colorsys
def _hex(c): c = c.lstrip('#'); return [int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)]
def scene_tones(u, n):
    """n muted tones of ONE colour family from the scene's own palette (user decision 2026-10-14: blinds must not
    bring in contrasting colours). Base = the scene background colour for its mode; partner = the palette accent closest in hue;
    tones step between them, then saturation is cut by a third."""
    th = SCENES[u['scene'] - 1][3]; P = palettes.PALETTES[palettes.for_theme(CFG, th)]; bg = BGMODE.get(th, 'paper')
    base = {'night': P['night'][1], 'dusk': P['dusk'][1], 'paper': P['paper'][0]}.get(bg, P['paper'][0])
    hb = colorsys.rgb_to_hls(*_hex(base))[0]
    acc = min(P['accents'], key=lambda c: min(abs(colorsys.rgb_to_hls(*_hex(c))[0] - hb), 1 - abs(colorsys.rgb_to_hls(*_hex(c))[0] - hb)))
    a, b = _hex(base), _hex(acc); out = []
    lo, hi = (.15, .5) if bg != 'paper' else (.12, .38)
    for i in range(n):
        t = lo + (hi - lo) * i / max(n - 1, 1)
        r, g, bl = [a[j] + (b[j] - a[j]) * t for j in range(3)]
        H_, L_, S_ = colorsys.rgb_to_hls(r, g, bl); r, g, bl = colorsys.hls_to_rgb(H_, L_, S_ * .66)
        out.append('#%02x%02x%02x' % tuple(int(round(v * 255)) for v in (r, g, bl)))
    return out
h = ['<!doctype html><html lang="en"><head><meta charset="UTF-8">', f'<meta name="viewport" content="width={W}, height={H}">']
h.append(fxlib.script_tags() + '<style>')
capcss = (".cap{position:absolute;left:0;width:%dpx;bottom:%dpx;display:flex;justify-content:center;opacity:0;z-index:1002}"
          ".cap span{font-family:Fredoka,sans-serif;font-weight:700;font-size:%dpx;line-height:%dpx;color:#fff;background:rgba(0,0,0,.62);border-radius:12px;padding:20px;%s}"
          % ((W, 360, 60, 68, 'white-space:normal;max-width:900px;text-align:center') if VERT else (W, 60, 58, 54, 'white-space:nowrap'))
          + caption_hl.CSS)
h.append('''@font-face{font-family:Fredoka;src:url(Fredoka-700.woff2) format("woff2");font-weight:700}
@font-face{font-family:Patrick;src:url(PatrickHand-400.woff2) format("woff2");font-weight:400}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:%dpx;height:%dpx;overflow:hidden;background:#000}
#root{position:relative;width:%dpx;height:%dpx;overflow:hidden}
.t{position:absolute;left:0;top:0;width:%dpx;height:%dpx;display:none;overflow:hidden}
.w{position:absolute;left:0;top:0;width:%dpx;height:%dpx}
.w svg{position:absolute;left:0;top:0;width:%dpx;height:%dpx}
#wash{position:absolute;left:0;top:0;width:%dpx;height:%dpx;opacity:0;z-index:1000;pointer-events:none}
#tredge{position:absolute;left:0;top:0;width:%dpx;height:%dpx;z-index:999;pointer-events:none;display:none}
#trfx{position:absolute;left:0;top:0;width:%dpx;height:%dpx;z-index:999;pointer-events:none;display:none}
.trb{position:absolute;top:0;height:%dpx;z-index:999;transform:scaleY(0);transform-origin:top;pointer-events:none}
.trs{position:absolute;left:0;height:6px;border-radius:3px;background:#fff;z-index:999;opacity:0;pointer-events:none}
''' % ((W, H) * 8 + (H,)))
h.append(capcss); h.append(labels_lib.CSS)
h.append('''#logo{position:absolute;left:1799px;top:40px;width:81px;height:81px;z-index:1003}
#grain{position:absolute;left:0;top:0;width:@Wpx;height:@Hpx;z-index:1001;opacity:.35;pointer-events:none;object-fit:cover}
.chalk{position:absolute;left:0;top:0;width:1920px;height:1080px;display:none;background:
 radial-gradient(ellipse at 22% 30%,rgba(255,255,255,.05),transparent 45%),radial-gradient(ellipse at 70% 65%,rgba(255,255,255,.045),transparent 50%),
 radial-gradient(ellipse at 45% 90%,rgba(255,255,255,.04),transparent 40%),#2D4F40}
.chalk:after{content:"";position:absolute;left:0;bottom:0;width:1920px;height:28px;background:#9E7246}
.ct{position:absolute;left:135px;top:70px;font:700 66px/80px Fredoka,sans-serif;color:#fff}
.cs{position:absolute;left:137px;top:152px;font:400 28px/34px Patrick,sans-serif;color:#d9dccf}
.csrc{position:absolute;left:135px;top:858px;font:400 24px/30px Patrick,sans-serif;color:#9fb0a5}
.csig{position:absolute;left:1500px;top:836px;width:300px;font:400 24px/30px Patrick,sans-serif;color:#9fb0a5;text-align:right}
.ph{position:absolute;left:234px;width:1452px;height:140px;border:2px dashed rgba(255,255,255,.22);border-radius:6px}
.row{position:absolute;left:234px;width:1452px;height:140px;background:#364236;border:3px solid;border-radius:6px;opacity:0;display:flex;align-items:center}
.row.y{border-color:#EFCA69}.row.c{border-color:#E5826B}
.row .l{width:430px;padding-left:36px;font:400 30px/34px Patrick,sans-serif;color:#d9dccf}
.row .v{width:560px;text-align:center;font:700 78px/90px Fredoka,sans-serif}
.row.y .v{color:#EFCA69}.row.c .v{color:#E5826B}
.row .n{width:462px;padding-right:30px;text-align:right;font:400 26px/32px Patrick,sans-serif;color:#d9dccf}
.cc{position:absolute;left:0;width:1920px;top:790px;text-align:center;font:700 38px/46px Fredoka,sans-serif;color:#fff;opacity:0}
.cul{position:absolute;left:760px;width:400px;top:842px;height:4px;border-radius:2px;background:#efca69;opacity:0}
.ct i{display:inline-block;font-style:normal}
.chalks{position:absolute;left:70px;top:1032px;display:flex;gap:18px}.chalks i{display:block;width:56px;height:14px;border-radius:5px}
.erasers{position:absolute;left:1722px;top:1022px;display:flex;gap:14px}.erasers b{display:block;width:70px;height:26px;border-radius:4px;background:#5b4a38;border-bottom:8px solid #c9b79a}
'''.replace('@W', str(W)).replace('@H', str(H)))
h.append('.ss{position:absolute;left:0;top:0;width:%dpx;height:%dpx;pointer-events:none;opacity:0}' % (W, H))   # round 3: one shooting star in some night-sky pictures (guideline 4-4)
h.append('.spd{position:absolute;left:0;top:0;width:%dpx;height:%dpx;pointer-events:none;overflow:hidden;opacity:0}.spd i{position:absolute;left:0;top:0;width:0;height:0}.spd b{position:absolute;left:0;top:-2px;width:210px;height:4px;border-radius:2px;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.85));transform-origin:0 50%%;opacity:0}' % (W, H))
h.append('</style></head><body>')
h.append(f'<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">')
# speed streaks (2026-10-16, learned in the cine experiment; guideline 20-3). Cosmic videos get them on speed words; any video can force
# them with sidecar "speed": true (or turn them off with false).
SPEED_RE = re.compile(r"\b(speed\w*|fast\w*|accelerat\w*|racing|races?|rush\w*|launch\w*|rocket\w*|warp\w*|hurtl\w*|flying|flee\w*|fled|reced\w*|expand\w*|explod\w*|burst\w*|blast\w*|stream\w*|zoom\w*)\b", re.I)
NSPD = 30
def is_cosmic(u):
    """a night-sky picture of a space palette: gets the occasional shooting star (round 3, 2026-10-26; deterministic by unit index, no randomness)"""
    if u['kind'] == 'chalk': return False
    th = SCENES[u['scene'] - 1][3]
    return BGMODE.get(th, 'paper') == 'night' and palettes.for_theme(CFG, th) in ('space', 'deepfield')
def is_speed(u, sc0):
    if 'speed' in sc0: return bool(sc0['speed'])
    return COSMIC and bool(SPEED_RE.search(u['text']))
DRIFT = getattr(CFG, 'DRIFT', True)   # slow continuous camera move on every picture without a focus target (guideline 20-1)
_af = subprocess.run([sys.executable, tool('armfix.py'), SLUG], capture_output=True, text=True)   # (2026-11-01 miya) a raised arm curves down (elbow low), repaired before anything reads the art
if _af.returncode != 0: print('WARNING: armfix failed (exit', _af.returncode, '):', _af.stderr.strip()[-200:])
print('armfix:', (_af.stdout.strip().splitlines() or [_af.stderr.strip()[-200:]])[-1])
_cf = subprocess.run([sys.executable, tool('corefix.py'), SLUG], capture_output=True, text=True)   # 2026-11-05 (miya) event centre motions (heartbeat / swell / tremble / ping ...) only with a word or name, <= 15 % of the units; else the least-used calm kind
if _cf.returncode != 0: print('WARNING: corefix failed (exit', _cf.returncode, '):', _cf.stderr.strip()[-200:])
print('corefix:', (_cf.stdout.strip().splitlines() or [_cf.stderr.strip()[-200:]])[-1])
_ax = subprocess.run([sys.executable, tool('axisfix.py'), SLUG], capture_output=True, text=True)   # axis catalogue (2026-10-29): missing data-pivot written from the thing's name before anything reads the art
if _ax.returncode != 0: print('WARNING: axisfix failed (exit', _ax.returncode, '):', _ax.stderr.strip()[-200:])
print('axisfix:', (_ax.stdout.strip().splitlines() or [_ax.stderr.strip()[-200:]])[-1], '| problems:', [l for l in _ax.stdout.splitlines() if 'PROBLEM' in l][:6] if 'PROBLEM' in _ax.stdout else 'none')
_gf = subprocess.run([sys.executable, tool('galaxyfix.py'), SLUG], capture_output=True, text=True)   # (2026-10-30 miya) tilted galaxies spin in their own plane about the centre axis (galaxyfix.py -> mv-disc-galaxy, motions 'disc')
if _gf.returncode != 0: print('WARNING: galaxyfix failed (exit', _gf.returncode, '):', _gf.stderr.strip()[-200:])
print('galaxyfix:', (_gf.stdout.strip().splitlines() or [_gf.stderr.strip()[-200:]])[-1])
OPT, SVGO_STAT = svg_opt.optimize_dir(ART3, B, names=[f'{u["uid"]}.svg' for u in units if u['kind'] != 'chalk' and os.path.exists(f'{ART3}/{u["uid"]}.svg')])
print('svgo', f"{SVGO_STAT['files']} files {SVGO_STAT['before'] // 1024} -> {SVGO_STAT['after'] // 1024} KB" if SVGO_STAT['files'] else 'skipped', SVGO_STAT.get('reason', ''))
FACE = facing.compute(sorted({art_path(u)[0] for u in units if u['kind'] != 'chalk'}), W, H, cache=f'{B}/facing.json')
fallback_used = []; label_errors = []; label_items = {}; BADGES = []; FXU = {}; FXPREV = []
for k, u in enumerate(units):   # k = unit index (round 4 effects are keyed on it)
    nn = u['n']
    if u['kind'] == 'chalk':
        h.append(f'<div class="t" id="t{nn}" style="z-index:{nn}"><div class="w" id="w{nn}">{chalk_html(u["scene"])}</div></div>')
    else:
        p, fb = art_path(u)
        if fb: fallback_used.append(u['uid'])
        PICPATH[nn] = p
        PIC[nn] = picev.evidence(FACE.get(p, {}).get('boxes', {}) if isinstance(FACE.get(p), dict) else {}, W, H)   # picture evidence tags (2026-10-27): what the picture shows, for fx / sfx / text effects
        sc0 = side(u); th = SCENES[u['scene'] - 1][3]
        lerr = labels_lib.check(sc0, u['text'], W, H, VERT)
        if lerr: label_errors.append(f'{u["uid"]}: ' + '; '.join(lerr))
        lin, lout, litems = ('', '', []) if lerr else labels_lib.html_for(nn, sc0, BGMODE.get(th, 'paper'), palettes.PALETTES[palettes.for_theme(CFG, th)], W, H, VERT)
        label_items[nn] = litems
        spot = ''
        fz = adj_focus(u, sc0.get('focus'))
        if fz and sc0.get('spot', True):   # focus spotlight: the rest of the picture dims while the camera pushes in (guideline 4-1)
            fx, fy, fs = float(fz[0]), float(fz[1]), max(float(fz[2]), 1.0)
            spot = (f'<div class="spot" id="sp{nn}" style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;pointer-events:none;opacity:0;'
                    f'background:radial-gradient(circle at {fx:.0f}px {fy:.0f}px,rgba(0,0,0,0) {.30 * W / fs:.0f}px,rgba(0,0,0,.5) {.62 * W / fs:.0f}px)"></div>')
        spd = ''
        if is_speed(u, sc0):   # speed streaks (guideline 20-3): radial lines that accelerate out of frame and keep respawning
            ox, oy = (float(fz[0]), float(fz[1])) if fz else (CX, CY)
            spd = (f'<div class="spd" id="spd{nn}"><div style="position:absolute;left:{ox:.0f}px;top:{oy:.0f}px">'
                   + ''.join(f'<i style="transform:rotate({(k * 137.508) % 360:.1f}deg)"><b></b></i>' for k in range(NSPD)) + '</div></div>')
        ss = (f'<svg class="ss" id="ss{nn}" viewBox="0 0 {W} {H}"><g id="ssl{nn}"><line x1="0" y1="0" x2="230" y2="108" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".22"/><line x1="0" y1="0" x2="230" y2="108" stroke="#fff" stroke-width="3.5" stroke-linecap="round" opacity=".95"/><circle cx="230" cy="108" r="5" fill="#fff"/></g></svg>') if is_cosmic(u) else ''
        _fx = motions.fx_for(u['text'], (u.get('pal') or {}).get('palette') if isinstance(u.get('pal'), dict) else palettes.for_theme(CFG, SCENES[u['scene'] - 1][3]), BGMODE.get(SCENES[u['scene'] - 1][3], 'paper'), k, u['t1'] - u['t0'], cosmic=is_cosmic(u), prev=FXPREV, pic=PIC.get(nn))
        FXPREV.append(_fx[0][0] if _fx else None)
        DIRC[nn] = facing.context(FACE.get(p, {}), open(p, encoding='utf-8').read(), sc0) if p in FACE else dict(travel=0, wind=1, attractor=None)   # picture direction context (2026-10-27)
        FXU[nn] = _fx; fxm = ''.join(motions.fx_markup(nn, kd, W, H, BGMODE.get(SCENES[u['scene'] - 1][3], 'paper'), wind=DIRC[nn]['wind'], travel=DIRC[nn]['travel']) for kd, _ in _fx)   # round 4 background effects (rain / snow / embers / flash / bubbles)
        h.append(f'<div class="t" id="t{nn}" style="z-index:{nn}"><div class="w" id="w{nn}">{frog_inject(load_svg(nn, p, sc0.get('world')), u)}{spot}{lin}</div>{spd}{ss}{fxm}</div>')
        BADGES.append(lout)   # number badges live on their own layer so they do not vanish with the cut (user 2026-10-16)
if label_errors: raise SystemExit('on-screen text (labels) problems, fix the sidecars:\n  ' + '\n  '.join(label_errors))
h.append('<div id="badges" style="position:absolute;left:0;top:0;width:0;height:0;z-index:998">' + ''.join(BADGES) + '</div>')
h.append('<div id="wash"></div><img id="grain" src="grain.png">' + ('' if VERT else '<img id="logo" src="logo.png">'))
# shared overlays for the 2026-10-14 transitions (cuts never overlap: units are at least 1.5 s apart)
h.append(f'<svg id="tredge" viewBox="0 0 {W} {H}"><line id="treline" x1="0" y1="0" x2="0" y2="0" stroke="#ffd54a" stroke-width="10" stroke-linecap="round"/></svg>')
h.append(f'<svg id="trfx" viewBox="0 0 {W} {H}"><polygon id="trpd" points="0,0 0,0 0,0" fill="none" stroke="#ffd54a" stroke-width="10" opacity="0"/><path id="trpz" d="M0 0" fill="none" stroke-width="10" stroke-linejoin="round" opacity="0"/><line id="trl1" x1="0" y1="0" x2="0" y2="0" stroke="#ffd54a" stroke-width="10" stroke-linecap="round" opacity="0"/><line id="trl2" x1="0" y1="0" x2="0" y2="0" stroke="#ffd54a" stroke-width="10" opacity="0"/></svg>')
NB = 6; h.append(''.join(f'<div class="trb" id="trb{i}" style="left:{i * W // NB}px;width:{W // NB + 2}px"></div>' for i in range(NB)))
h.append(''.join(f'<div class="trs" id="trs{i}" style="top:{int(H * (.1 + .09 * i))}px;width:{int(W * (.26 + ((i * 37) % 36) / 100))}px"></div>' for i in range(9)))
for k, c in enumerate(caps):
    h.append(f'<div class="cap" id="c{k}"><span>{caption_hl.words_html(k, c["text"])}</span></div>')   # one <i> per word for the highlight

# ---------- sound cues ----------
import rhythm
cues = []   # dict(name, t, vol, pri)
TRSND = {'zoom': ('swish', -0.85, 0.9), 'slide': ('swish', -0.6, 0.6), 'match': ('hush', -0.7, 0.8), 'wash': ('rustle', -0.5, 0.7),
         'wipe': ('swish', -0.7, 0.6), 'iris': ('hush', -0.9, 0.7), 'eye': ('hush', -0.7, 0.6), 'blinds': ('rustle', -0.6, 0.6),
         'push': ('swish', -0.6, 0.6), 'whip': ('swish', -0.4, 0.8), 'tilt': ('pop', -0.7, 0.6),
         'seam': ('swish', -0.7, 0.6), 'diamond': ('hush', -0.8, 0.7), 'page': ('rustle', -0.6, 0.6), 'zigzag': ('swish', -0.6, 0.6), 'wave': ('hush', -0.8, 0.7),
         'dip': ('hush', -0.5, 0.55), 'flash': ('hush', -0.4, 0.7)}
if COSMIC:   # cosmic videos: no swish/hush (guideline 3-7)
    TRSND = {'zoom': ('warp', -0.45, 0.8), 'slide': ('warp', -0.35, 0.5), 'match': ('glimmer', -0.5, 0.7), 'wash': ('sparkle', -0.4, 0.6),
             'wipe': ('warp', -0.6, 0.5), 'iris': ('glimmer', -0.8, 0.6), 'eye': ('glimmer', -0.6, 0.6), 'blinds': ('sparkle', -0.5, 0.5),
             'push': ('warp', -0.5, 0.5), 'whip': ('warp', -0.35, 0.7), 'tilt': ('pop', -0.7, 0.5),
             'seam': ('warp', -0.5, 0.5), 'diamond': ('glimmer', -0.8, 0.6), 'page': ('sparkle', -0.5, 0.5), 'zigzag': ('warp', -0.5, 0.5), 'wave': ('glimmer', -0.7, 0.6),
             'dip': ('glimmer', -0.45, 0.55), 'flash': ('bloom', -0.35, 0.7)}
focus_cam = {}; label_t = []; label_full = []; UTXT = {}; SFXPREV = []; SFXAUTO = {}
UIDX = {u['n']: i for i, u in enumerate(units)}
for u in units:
    nn = u['n']
    if u['kind'] == 'chalk': continue
    sc = side(u) if os.path.exists(f'{ART3}/{u["uid"]}.json') else {}
    text = SCENES[u['scene'] - 1][4]; base = starts[u['scene']]
    def tword(word):
        if not word: return None
        j = text.find(word, u['c0'])
        if j < 0 or j >= u['c1']: return None
        return base + tchar(u['scene'], j)
    if u['tr'] in TRSND:
        nm, off, vol = TRSND[u['tr']]
        cues.append(dict(name=nm, t=max(u['t0'] + off, 0.05), vol=vol, pri=2, unit=u['uid']))
    f = sc.get('focus')
    if f:
        tf = tword(sc.get('focus_word')) or (u['t0'] + 1.5)
        a = max(u['t0'] + 0.9, tf - 0.5); a = min(a, u['t1'] - 0.3 - 1.4)
        f = adj_focus(u, f)
        if f and a > u['t0'] + 0.5:
            focus_cam[nn] = (a, f)
            if sc.get('focus_tick', True): cues.append(dict(name='tick', t=a + 0.35, vol=0.6, pri=1, unit=u['uid']))
    for k2, (ty, lid, gid, l) in enumerate(label_items.get(nn, [])):
        tl_ = tword(l.get('word')) or (u['t0'] + 0.4 + 0.5 * k2)
        # (2026-10-22, user: the cut came before the text could be read) the label must be fully visible for its reading time before the NEXT
        # picture's transition starts (that starts TIN[tr] before this cut ends); if the narration word comes too late it pops earlier
        ni = UIDX[nn] + 1; nt = TIN.get(units[ni]['tr'], 0) if ni < len(units) and units[ni]['kind'] != 'chalk' else 0
        need = max(1.5, .45 * len(str(l.get('text', '')).split()) + .7)
        label_t.append((nn, ty, lid, gid, max(min(max(tl_ - 0.1, u['t0'] + 0.15), u['t1'] - nt - need), u['t0'] + 0.1)))
        label_full.append(label_t[-1] + (l,)); UTXT[nn] = u['text']
    # scene-event sounds (2026-10-27, guideline 9-3): sfx_pick chooses from the narration words (anchored to the matched word), else the picture
    # agent's sidecar `sfx`, else a quiet palette ambient on every third unit; sidecar `sfx_lock: true` keeps the agent's cue as is
    upal = (u.get('pal') or {}).get('palette') if isinstance(u.get('pal'), dict) else palettes.for_theme(CFG, SCENES[u['scene'] - 1][3])
    for e in sfx_pick.sfx_for(u['text'], upal, UIDX[nn], u['t1'] - u['t0'], cosmic=COSMIC, prev=SFXPREV, side=sc.get('sfx'), lock=bool(sc.get('sfx_lock')), pic=PIC.get(nn)):
        te = tword(e.get('word'))
        if te is None: te = u['t0'] + e.get('at', 1.0)
        te = min(max(te + e.get('offset', 0.0), u['t0'] + 0.3), u['t1'] - 0.6)
        cues.append(dict(name=e['name'], t=te, vol=e.get('vol', 0.8), pri=3, unit=u['uid'], auto=e.get('auto', 'agent')))
        SFXPREV.append(sfx_lib.ALIAS.get(e['name'], e['name'])); SFXAUTO[e.get('auto', 'agent')] = SFXAUTO.get(e.get('auto', 'agent'), 0) + 1
print('direction sanity:', sum(len(facing.groups(v)) for v in FACE.values()), 'travelling groups,', len(FACEFIX), 'changed', FACEFIX if FACEFIX else '', '| wind left on', sum(1 for c in DIRC.values() if c['wind'] < 0), 'pictures, attractor on', sum(1 for c in DIRC.values() if c['attractor']))
cues.sort(key=lambda c: c['t'])
kept = []
for c in sorted(cues, key=lambda c: -c['pri']):
    if all(abs(c['t'] - k['t']) >= 0.9 for k in kept): kept.append(c)
cues = sorted(kept, key=lambda c: c['t'])
print('sfx auto', SFXAUTO, '| kept events', sum(1 for c in cues if c['pri'] == 3), 'kinds', len({c['name'] for c in cues}))
SFXLEN = {}
vcount = {}
for c in cues:      # alias old names, cycle the 3 recorded variants of each sound
    nm = sfx_lib.ALIAS.get(c['name'], c['name'])
    if nm not in sfx_lib.LIB: raise SystemExit(f'unknown sfx name {nm} in {c["unit"]}')
    k = vcount.get(nm, 0); vcount[nm] = k + 1; v = k % sfx_lib.VARIANTS + 1
    c['file'] = f'sfx_{nm}{"" if v == 1 else "_" + str(v)}.wav'
    if c['file'] not in SFXLEN: SFXLEN[c['file']] = dur(f'{OUT}/{c["file"]}')

audio = []
for i in SEL:
    run('ffmpeg', '-y', '-v', 'error', '-i', f'{B}/n{i:02d}.wav', '-c:a', 'aac', '-b:a', '192k', f'{OUT}/n{i:02d}.m4a')
    audio.append((f'n{i:02d}.m4a', starts[i], dur(f'{OUT}/n{i:02d}.m4a'), 0, 1))
chalk_t = []
for i in SEL:
    if i in CHALK:
        s0 = starts[i]; c = CHALK[i]; ts = [s0 + 0.05]; text = SCENES[i - 1][4]
        for r in (1, 2):
            idx = text.find(c['rows'][r][4]); assert idx >= 0
            ts.append(s0 + tchar(i, idx))
        idx = text.find(c['concl'][1]); assert idx >= 0
        ts.append(s0 + tchar(i, idx)); CHALK[i]['pop'] = ts
        for tt in ts: chalk_t.append(tt); audio.append(('chalk.wav', tt, 0.38, 1, 1))
tracks_end = {}
for c in cues:
    d = SFXLEN[c['file']]; tr = 2
    while tracks_end.get(tr, -1) > c['t'] + 1e-6: tr += 1
    tracks_end[tr] = c['t'] + d
    audio.append((c['file'], c['t'], d, tr, c['vol']))
# ---------- background music (synthesised, ducked under the narration; SFX bgm off with NOBGM=1) ----------
BGM_REPORT = None
if os.environ.get('NOBGM') != '1':
    ACC = rhythm.accent_times(units, TIN) if os.environ.get('NOACCENT') != '1' else []   # chord-tone accents on the big picture changes (guideline 9-5)
    MOODS = bgm_lib.scene_moods([SCENES[i - 1][4] for i in SEL], [starts[i] for i in SEL])   # per-scene mood -> progression pool + pluck density (guideline 9-4)
    print('bgm moods', [(round(t), m) for t, m in MOODS if m != 'calm'] or 'all calm')
    BGM_REPORT = bgm_lib.make_bgm(f'{B}/bgm.wav', TOTAL, [(f'{B}/n{i:02d}.wav', starts[i]) for i in SEL], below_db=float(os.environ.get('BGM_BELOW', '13')), style=BGM_STYLE, accents=ACC, moods=MOODS)
    run('ffmpeg', '-y', '-v', 'error', '-i', f'{B}/bgm.wav', '-c:a', 'aac', '-b:a', '96k', f'{OUT}/bgm.m4a')
    audio.append(('bgm.m4a', 0.0, TOTAL, 20, 1))
    print('bgm', {k: round(v, 1) for k, v in BGM_REPORT.items()})
# ---------- one pre-mixed audio file (2026-10-11): the renderer's own mix of ~400 <audio> tracks hit its 300 s ffmpeg timeout
# on the server ("audio_processing_failed: ffmpeg_timeout", paleozoic-chronicles run #21/#22). The same sum (start, length, volume)
# is now done here with numpy and the page carries a single track. SEPARATE_AUDIO=1 keeps the old per-track layout.
if os.environ.get('SEPARATE_AUDIO') == '1':
    for (src, st, dd, tr, vol) in audio:
        h.append(f'<audio src="{src}" data-start="{st:.3f}" data-duration="{dd:.3f}" data-track-index="{tr}" data-volume="{vol}"></audio>')
else:
    SR = 48000; mixbuf = np.zeros((int(TOTAL * SR) + SR, 2), dtype=np.float32); cache = {}
    SIL = [] if os.environ.get('NOSILENCE') == '1' else rhythm.silence_windows(CFG, SEL, starts, D, GAP, TOTAL, TAIL)   # near-silences: music and sfx off, narration stays (guideline 9-5)
    SILM = rhythm.gain_mask(len(mixbuf), SR, SIL)
    for (src, st, dd, tr, vol) in audio:
        if src not in cache:
            raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{OUT}/{src}', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True).stdout
            cache[src] = np.frombuffer(raw, dtype=np.float32).reshape(-1, 2)
        a = cache[src][:int(dd * SR)]; i0 = int(round(st * SR)); a = a[:max(0, len(mixbuf) - i0)]
        if SIL and (src.startswith('sfx_') or src == 'bgm.m4a'): a = a * SILM[i0:i0 + len(a), None]
        mixbuf[i0:i0 + len(a)] += a * float(vol)
    print('rhythm: accents', len(ACC) if os.environ.get('NOBGM') != '1' else 0, '| near-silences', [(round(a, 1), round(b, 1)) for a, b in SIL])
    mixbuf = mixbuf[:int(TOTAL * SR)]
    peak = float(np.abs(mixbuf).max()) if len(mixbuf) else 0.0
    if peak > 0.98: mixbuf *= 0.98 / peak
    import wave
    wf = wave.open(f'{B}/mix.wav', 'wb'); wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes((np.clip(mixbuf, -1, 1) * 32767).astype('<i2').tobytes()); wf.close()
    run('ffmpeg', '-y', '-v', 'error', '-i', f'{B}/mix.wav', '-c:a', 'aac', '-b:a', '192k', f'{OUT}/mix.m4a')
    used = {x[0] for x in audio}
    for f in used:                          # the separate pieces are no longer needed in the render folder
        if f != 'mix.m4a' and os.path.exists(f'{OUT}/{f}'): os.remove(f'{OUT}/{f}')
    h.append(f'<audio src="mix.m4a" data-start="0" data-duration="{TOTAL:.3f}" data-track-index="0" data-volume="1"></audio>')
    print('audio premix', len(audio), 'pieces -> mix.m4a, peak', round(20 * math.log10(max(peak, 1e-9)), 1), 'dBFS')
# ---------- timeline ----------
import motions  # centre-object motions (guideline 4-1)
js = ['<script>' + fxlib.REGISTER_JS + motions.WRAP_JS + motions.MOTION_JS + motions.CHALK_FIT_JS + f'miyaWrapCores({CX},{CY});const tl=gsap.timeline({{paused:true}});']
ORG = f'{CX}px {CY}px'
MV = {'flame': ('pulse', .30), 'lamp': ('glow', 1.2), 'lantern': ('glow', 1.3), 'beacon': ('glow', 1.5), 'glint': ('glow', 1.4),
      'spark': ('pulse', .25), 'smoke': ('drift', 1.6), 'steam': ('drift', 1.3), 'stink': ('drift', 1.1), 'cells': ('drift', 1.8),
      'antenna': ('sway', .35), 'blink': ('blink', 3.1), 'breathe': ('breathe', 2.2), 'nod': ('nod', 1.8), 'lean': ('lean', 3.0), 'arm': ('arm', 1.4),
      'walk': ('walk', 3.5), 'hand': ('hand', 1.0), 'rain': ('drift', .9), 'bell': ('swing', .8), 'knot': ('swing', 1.2), 'key': ('drift', .8),
      # cosmic mode (guideline 3-7)
      'drift-nebula': ('nebula', 10.0), 'orbit': ('orbit', 24.0), 'pulse': ('glow', 1.6), 'drift': ('drift', 6.0)}   # 2026-11-05: 'drift' (agents' slow drifting haze/web) = calm 6 s drift; an unknown name used to fall to a 0.5 s scaleY 1.14 throb (dark-matter U040+: miya 4:03) -> now a calm glow, `NEBULA` ids with a -uNNN suffix keep the nebula motion
import pivots   # shoulder/wrist pivots for arm and hand groups (arms used to swing off the body)
PIV = pivots.compute(sorted({art_path(u)[0] for u in units if u['kind'] != 'chalk'}), W, H, cache=f'{B}/pivots.json')
UST0 = {u['n']: u['t0'] for u in units}   # picture start: where moving objects still stand as drawn (label follow measures its offset from there)
TRACKED = []   # pictures with a tracking camera
CORE_UIDS = []   # unit number per CORE_USED entry (for the repeat warning)
CORE_USED = []   # centre-motion type per picture, in order (checked after the loop)
PIVFIX = []   # (uid, group, change) centre motions replaced by the name-based sanity rule (round 4); printed after the loop
for k, u in enumerate(units):
    nn = u['n']; t0, t1 = u['t0'], u['t1']; tr = u['tr']; T = f'#t{nn}'; Wq = f'#w{nn}'
    v0 = t0 - TIN[tr]
    nxt = units[k + 1] if k + 1 < len(units) else None
    js.append(f'tl.set("{T}",{{display:"block"}},{v0:.3f});tl.set("{T}",{{display:"none"}},{t1:.3f});')
    if u['kind'] == 'chalk':
        i = u['scene']; ts = CHALK[i]['pop']
        js.append(f'tl.set("#k{i}",{{display:"block"}},{t0:.3f});tl.set("#k{i}",{{display:"none"}},{t1:.3f});')
        js.append(f'tl.set("#k{i}r0",{{opacity:1}},{t0:.3f});tl.set("#k{i}ph0",{{opacity:0}},{t0:.3f});')
        for r, tt in ((1, ts[1]), (2, ts[2])):
            js.append(f'tl.set("#k{i}ph{r}",{{opacity:0}},{tt:.3f});tl.set("#k{i}r{r}",{{opacity:1}},{tt:.3f});tl.fromTo("#k{i}r{r}",{{opacity:1,scale:.96}},{{scale:1.02,duration:.05,ease:"power1.out",immediateRender:false}},{tt:.3f});tl.to("#k{i}r{r}",{{scale:1,duration:.05,ease:"power1.in"}},{tt + .05:.3f});')
        js.append(f'tl.set("#k{i}cc",{{opacity:1}},{ts[3]:.3f});tl.fromTo("#k{i}cc",{{opacity:1,scale:.96}},{{scale:1.02,duration:.05,immediateRender:false}},{ts[3]:.3f});tl.to("#k{i}cc",{{scale:1,duration:.05}},{ts[3] + .05:.3f});')
        js.append(f'tl.set("#k{i}r1",{{opacity:0}},{t0:.3f});tl.set("#k{i}r2",{{opacity:0}},{t0:.3f});tl.set("#k{i}cc",{{opacity:0}},{t0:.3f});tl.set("#k{i}ph1",{{opacity:1}},{t0:.3f});tl.set("#k{i}ph2",{{opacity:1}},{t0:.3f});')
        js.extend(motions.chalk_life_js(i, t0, t1, ts, FROG_ON)); js.extend(motions.chalk_title_js(i, t0)); js.extend(motions.chalk_concl_js(i, ts[3]))   # round 4 text effects   # round 3 chalk life (slot breathe, value pulse + arm tap in long gaps), see motions.chalk_life_js
        if FROG_ON:   # the frog stands bottom-left and points at each row / the conclusion as it is spoken
            _tg = [(ts[0], (700, ROW_Y[0] + 70)), (ts[1], (700, ROW_Y[1] + 70)), (ts[2], (700, ROW_Y[2] + 70)), (ts[3], (960, 800))]
            js.extend(frog.js(f'k{i}', CHALK_FROG, t0, t1, unit_words(u), _tg))
        continue
    # resting state of wrapper + camera
    js.append(f'tl.set("{T}",{{scale:1,x:0,y:0,opacity:1,clipPath:"none",transformOrigin:"{ORG}"}},{v0:.3f});')
    js.append(f'tl.set("{Wq}",{{scale:1,x:0,y:0,transformOrigin:"0px 0px"}},{v0:.3f});')
    # --- entry transition ---
    if tr == 'zoom':
        js.append(f'tl.fromTo("{T}",{{scale:2.4,opacity:0}},{{scale:1,duration:1.7,ease:"power3.out",immediateRender:false}},{v0:.3f});')
        js.append(f'tl.to("{T}",{{opacity:1,duration:.5,ease:"none"}},{v0:.3f});')
    elif tr == 'fade':
        js.append(f'tl.fromTo("{T}",{{opacity:0}},{{opacity:1,duration:.6,ease:"power1.inOut",immediateRender:false}},{v0:.3f});')
    elif tr == 'slide':
        js.append(f'tl.fromTo("{T}",{{x:{W}}},{{x:0,duration:.7,ease:"power2.out",immediateRender:false}},{v0:.3f});')
    elif tr == 'match':
        js.append(f'tl.fromTo("{T}",{{clipPath:"circle(120px at {CX}px {CY}px)"}},{{clipPath:"circle({int(max(W, H) * .95)}px at {CX}px {CY}px)",duration:.9,ease:"power2.inOut",immediateRender:false}},{v0:.3f});')
        js.append(f'tl.set("{T}",{{clipPath:"none"}},{t0 + .002:.3f});')
    elif tr == 'wash':
        bg = BGMODE.get(SCENES[u['scene'] - 1][3], 'paper')
        js.append(f'tl.set("#wash",{{background:"{washc(u).get(bg, washc(u)["paper"])}"}},{t0 - .5:.3f});')
        js.append(f'tl.fromTo("#wash",{{opacity:0}},{{opacity:1,duration:.45,ease:"power1.in",immediateRender:false}},{t0 - .45:.3f});')
        js.append(f'tl.to("#wash",{{opacity:0,duration:.45,ease:"power1.out"}},{t0:.3f});')
    elif tr == 'wipe':   # diagonal wipe led by a thin light edge; direction alternates
        m = nn % 2
        a0, a1 = ('polygon(0px 0px,0px 0px,0px 0px)', f'polygon(0px 0px,{W * 2.6:.0f}px 0px,0px {W * 2.6:.0f}px)') if not m else \
                 (f'polygon({W}px 0px,{W}px 0px,{W}px 0px)', f'polygon({W}px 0px,{W - W * 2.6:.0f}px 0px,{W}px {W * 2.6:.0f}px)')
        e0 = (0, 0, 0, 0) if not m else (W, 0, W, 0); e1 = (W * 2.6, 0, 0, W * 2.6) if not m else (W - W * 2.6, 0, W, W * 2.6)
        js.append(f'tl.fromTo("{T}",{{clipPath:"{a0}"}},{{clipPath:"{a1}",duration:.8,ease:"power2.inOut",immediateRender:false}},{v0:.3f});')
        js.append(f'tl.set("{T}",{{clipPath:"none"}},{v0 + .81:.3f});')
        js.append(f'tl.set("#tredge",{{display:"block"}},{v0:.3f});tl.set("#tredge",{{display:"none"}},{v0 + .8:.3f});')
        js.append(f'tl.fromTo("#treline",{{attr:{{x1:{e0[0]},y1:{e0[1]},x2:{e0[2]},y2:{e0[3]}}}}},{{attr:{{x1:{e1[0]:.0f},y1:{e1[1]},x2:{e1[2]},y2:{e1[3]:.0f}}},duration:.8,ease:"power2.inOut",immediateRender:false}},{v0:.3f});')
    elif tr == 'iris':   # circle opens from a subject at the side (sidecar "iris" [x,y], else an off-centre focus, else left/right)
        sc_ = side(u); ip = sc_.get('iris') or (sc_['focus'][:2] if sc_.get('focus') and abs(sc_['focus'][0] - CX) > W * .13 else None) \
              or ((W * .22, H * .52) if nn % 2 else (W * .78, H * .52))
        ix, iy = float(ip[0]), float(ip[1]); R = int(((max(ix, W - ix)) ** 2 + (max(iy, H - iy)) ** 2) ** .5) + 20
        js.append(f'tl.fromTo("{T}",{{clipPath:"circle(0px at {ix:.0f}px {iy:.0f}px)"}},{{clipPath:"circle({R}px at {ix:.0f}px {iy:.0f}px)",duration:.9,ease:"power2.in",immediateRender:false}},{v0:.3f});')
        js.append(f'tl.set("{T}",{{clipPath:"none"}},{v0 + .91:.3f});')
    elif tr == 'eye':    # opens from a horizontal line like an eye
        js.append(f'tl.fromTo("{T}",{{clipPath:"inset(50% 0% 50% 0%)"}},{{clipPath:"inset(0% 0% 0% 0%)",duration:.8,ease:"power3.inOut",immediateRender:false}},{v0:.3f});')
        js.append(f'tl.set("{T}",{{clipPath:"none"}},{v0 + .81:.3f});')
    elif tr == 'blinds': # bars in muted tones of the scene's own colour family drop over the old picture, then lift off the new one
        acc = scene_tones(u, NB)
        js.append(f'tl.set("{T}",{{opacity:0}},{v0:.3f});tl.set("{T}",{{opacity:1}},{v0 + .62:.3f});')
        for i in range(NB):
            js.append(f'tl.set("#trb{i}",{{background:"{acc[i]}",transformOrigin:"50% 0%"}},{v0:.3f});')
            js.append(f'tl.fromTo("#trb{i}",{{scaleY:0}},{{scaleY:1,duration:.34,ease:"power2.in",immediateRender:false}},{v0 + i * .05:.3f});')
            js.append(f'tl.set("#trb{i}",{{transformOrigin:"50% 100%"}},{v0 + .64:.3f});')
            js.append(f'tl.to("#trb{i}",{{scaleY:0,duration:.34,ease:"power2.out"}},{v0 + .65 + i * .05:.3f});')
    elif tr == 'push':   # vertical push: the old picture leaves upwards (see exit), the new one comes up from below
        js.append(f'tl.fromTo("{T}",{{y:{H}}},{{y:0,duration:.7,ease:"power3.inOut",immediateRender:false}},{v0:.3f});')
    elif tr == 'whip':   # very fast sideways pass with speed streaks
        js.append(f'tl.fromTo("{T}",{{x:{W}}},{{x:0,duration:.45,ease:"expo.out",immediateRender:false}},{v0:.3f});')
        for i in range(9):
            js.append(f'tl.fromTo("#trs{i}",{{x:{W + 80},opacity:.85}},{{x:{-int(W * .75)},opacity:0,duration:.45,ease:"power1.out",immediateRender:false}},{v0 + i * .015:.3f});')
    elif tr == 'tilt':   # the new picture tips in like a card
        js.append(f'tl.fromTo("{T}",{{rotation:-8,scale:1.25,opacity:0,transformOrigin:"50% 120%"}},{{rotation:0,scale:1,opacity:1,duration:.8,ease:"back.out(1.4)",immediateRender:false}},{v0:.3f});')
        js.append(f'tl.set("{T}",{{transformOrigin:"{ORG}"}},{v0 + .81:.3f});')
    elif tr in motions.NEW_TR:   # (2026-10-22) seam / diamond / page / zigzag / wave, see tools/motions.py
        js.extend(motions.tr_js(tr, T, v0, W, H))
    # --- exit (depends on how the NEXT unit comes in) ---
    if nxt and nxt['kind'] != 'chalk':
        if nxt['tr'] == 'zoom':
            st = max(t1 - 1.1, t0 + 1.4); js.append(f'tl.to("{T}",{{scale:2.6,duration:{t1 - st:.3f},ease:"power2.in"}},{st:.3f});')
        elif nxt['tr'] == 'slide':
            st = max(t1 - .7, t0 + .8); js.append(f'tl.to("{T}",{{x:{-int(W * .18)},duration:{t1 - st:.3f},ease:"power2.in"}},{st:.3f});')
        elif nxt['tr'] == 'push':
            st = t1 - .7; js.append(f'tl.to("{T}",{{y:{-H},duration:.7,ease:"power3.inOut"}},{st:.3f});')
        elif nxt['tr'] == 'page':   # folds away to the left while the next picture is revealed from the right
            st = t1 - .8; js.append(f'tl.to("{T}",{{scaleX:0,transformOrigin:"0% 50%",duration:.8,ease:"power2.inOut"}},{st:.3f});')
        elif nxt['tr'] == 'whip':
            st = t1 - .45; js.append(f'tl.to("{T}",{{x:{-W},duration:.45,ease:"expo.out"}},{st:.3f});')
    trk = motions.track_spec(open(art_path(u)[0], encoding='utf-8').read(), side(u))
    _fd = frog_of(u)
    if _fd:
        # 2026-11-05 (miya: the frog should move WITH the camera work, the transitions and the background effects, not copy the object): the camera
        # context goes to frog.js — entrance by this cut's transition, exit pose by the next one, a glance toward the focus zoom, a reaction to the
        # background effect (flash / rain / wind), whether a tracking camera follows the picture (guideline 7-2 L)
        _fxl = []
        for kd, _ in FXU.get(nn, []):
            _mf = motions.FLASHW.search(u['text']) if kd == 'flash' else None
            _fxl.append((kd, frog.find_word(_mf.group(0), unit_wordlist(u), t0, t1) if _mf else None))
        cam = dict(tr=u['tr'], nxt=(nxt['tr'] if nxt and nxt['kind'] != 'chalk' else None), focus=None if trk else focus_cam.get(nn), fx=_fxl, track=bool(trk), v0=v0,
                   wind=motions.dir_sign('windlines', DIRC.get(nn, {}).get('wind', 1), DIRC.get(nn, {}).get('travel', 0)))
        js.extend(frog.js(f'u{nn}', _fd, t0, t1, unit_words(u), wt=unit_wordlist(u), objt=obj_timing(nn, u, t0, v0), k=k, cam=cam))   # 2026-10-29: object timings for the contact acts (frog_rig), unit index for the life layer phases
    # --- tracking camera (2026-10-22): a long travelling motion (path object, dominoes) is followed; it replaces focus and drift ---
    if trk:
        _wd = side(u).get('world') or (W, H); js.append(motions.track_js(trk, Wq, t0, t1 - v0 + 0.2, W, H, _wd[0], _wd[1])); TRACKED.append(u['uid'])
    # --- focus camera (only when the picture has a focus target) ---
    elif nn in focus_cam:
        a, (fx, fy, s) = focus_cam[nn]
        cxm = min(max(fx, W / 2 / s), W - W / 2 / s); cym = min(max(fy, H / 2 / s), H - H / 2 / s)
        _ez = f'expoScale(1,{s})' if fxlib.ZOOM_W.search(u['text']) else 'power2.inOut'   # 2026-10-29: a zoom sentence gets the exponential-scale ease (steady visual speed)
        if _ez != 'power2.inOut': fxlib.LOG['expoScale'] += 1
        js.append(f'tl.to("{Wq}",{{scale:{s},x:{W / 2 - cxm * s:.1f},y:{H / 2 - cym * s:.1f},duration:1.4,ease:"{_ez}"}},{a:.3f});')
        js.append(f'if(document.getElementById("sp{nn}"))tl.fromTo("#sp{nn}",{{opacity:0}},{{opacity:1,duration:1.4,ease:"power2.inOut",immediateRender:false}},{a:.3f});')
    elif DRIFT and u['kind'] != 'chalk':   # --- drift camera: one smooth eased move per picture (push / pan / pull), never a jump ---
        mv = k % 4; d = t1 - v0; s0, s1 = (1.0, 1.06) if mv != 3 else (1.06, 1.0)
        dx = {0: 0, 1: -W * .025, 2: W * .025, 3: 0}[mv]
        if DIRC.get(nn, {}).get('travel') and mv in (1, 2): dx = -DIRC[nn]['travel'] * W * .025   # the pan follows the travelling object (its world slides the other way), never against it (2026-10-27)
        _rz = 'rough({strength:.6,points:30,template:sine.inOut,taper:both,randomize:false,clamp:true})' if fxlib.ROUGH_W.search(u['text']) else 'sine.inOut'   # 2026-10-29 RoughEase: the camera itself shakes on earthquake / rough sentences (randomize off: chunks must agree)
        if _rz != 'sine.inOut': fxlib.LOG['rough'] += 1
        js.append(f'tl.fromTo("{Wq}",{{scale:{s0},x:0,y:0,transformOrigin:"{ORG}"}},{{scale:{s1},x:{dx:.1f},y:0,duration:{d:.3f},ease:"{_rz}",immediateRender:false}},{v0:.3f});')
    if u['kind'] != 'chalk' and is_speed(u, side(u)):   # --- speed streaks: each line accelerates outward (power3.in) and respawns ---
        R = (W * W + H * H) ** .5; d = t1 - v0
        js.append(f'tl.fromTo("#spd{nn}",{{opacity:0}},{{opacity:1,duration:.5,immediateRender:false}},{v0:.3f});')
        for q in range(NSPD):
            per = 0.9 + 0.5 * ((q * 7) % 5) / 4; off = (q * 0.61803) % 1 * per
            rep = max(0, int(math.ceil((d - off) / per)) - 1)
            js.append(f'tl.fromTo("#spd{nn} i:nth-child({q + 1}) b",{{x:{R * .04:.0f},scaleX:.15,opacity:0}},{{x:{R * .62:.0f},scaleX:1.6,opacity:.9,duration:{per:.2f},ease:"power3.in",repeat:{rep},immediateRender:false}},{v0 + off:.3f});')
    for kd, _ in FXU.get(nn, []):   # --- round 4 background effects; the flash lands on the trigger word when it is spoken ---
        ft = None
        if kd == 'flash':
            mfl = motions.FLASHW.search(u['text']); ft = frog.find_word(mfl.group(0), unit_wordlist(u), t0, t1) if mfl else None
        js.extend(motions.fx_js(nn, kd, v0, t1, H, flash_t=ft, W=W, wind=DIRC.get(nn, {}).get('wind', 1), travel=DIRC.get(nn, {}).get('travel', 0)))
    if is_cosmic(u) and (t1 - v0) > 6 and k % 3 == 1:   # --- shooting star (round 3 fun rule): one streak across the upper sky, once, at a unit-indexed moment; never over the first 1.5 s or the last 1.5 s ---
        d = t1 - v0; sx = W * (.12 + .55 * ((k * .618) % 1)); sy = H * (.06 + .22 * ((k * .382) % 1)); ts = v0 + 1.5 + ((k * .73) % 1) * max(d - 3.2, .1)
        js.append(f'tl.set("#ss{nn}",{{opacity:1}},{ts:.3f});tl.fromTo("#ssl{nn}",{{x:{sx:.0f},y:{sy:.0f},opacity:0,scaleX:.2,svgOrigin:"0 0"}},{{x:{sx + 520:.0f},y:{sy + 245:.0f},opacity:.9,scaleX:1,duration:.55,ease:"power2.in",immediateRender:false}},{ts:.3f});'
                  f'tl.to("#ssl{nn}",{{opacity:0,duration:.25,ease:"power1.out"}},{ts + .55:.3f});tl.set("#ss{nn}",{{opacity:0}},{ts + .85:.3f});')
    # --- motion groups (finite, seek-safe) ---
    p, fb = art_path(u); svg = load_svg(nn, p); cnt = {}
    sp = t1 - v0 + 0.2
    JT = {}; JDEP = {}   # joint / chain groups in document order (outer first): their data-pivot / data-amp / data-per / data-phase
    for mt in re.finditer(r'<g\b[^>]*>', svg):
        cm = re.search(r'class="[^"]*\bmv (mv-(?:chain|joint|limb|rotor|core|' + '|'.join(motions.OBJ_KINDS) + ')-[A-Za-z0-9-]+)', mt.group(0))
        if cm:
            at = dict(re.findall(r'(data-[a-z]+)="([^"]*)"', mt.group(0)))
            base = re.sub(r'-\d+$', '', cm.group(1)); at['_dep'] = JDEP.get(base, 0); JDEP[base] = at['_dep'] + 1   # depth = order of the link in its chain (outer first)
            JT.setdefault(cm.group(1), []).append(at)
    _scn = []; _sc_seen = {}
    for nm in re.findall(r'class="[^"]*\bmv (mv-[A-Za-z0-9-]+)', svg):   # balance scales (2026-11-01): classify the picture once, beam-only motion below
        _k2 = _sc_seen.get(nm, 0); _sc_seen[nm] = _k2 + 1
        if scalefix.is_scale(nm): _scn.append((nm, _k2))
    SCP = scalefix.plan(svg, W, H, _scn) if _scn else {}
    for nm in re.findall(r'class="[^"]*\bmv (mv-[A-Za-z0-9-]+)', svg):
        kind, per = MV.get(nm[3:], MV.get(nm[3:].split('-')[0], ('glow', 1.6))); kk = cnt.get(nm, 0); cnt[nm] = kk + 1
        if nm.startswith('mv-drift-nebula'): kind, per = 'nebula', 10.0
        if re.match(r'mv-glint-s\d', nm): kind, per = 'twinkle', {'1': 1.6, '2': 2.1, '3': 2.7}.get(nm[10:11], 2.0)   # cosmic star tiers (3-7)
        g = f'gsap.utils.toArray("#w{nn} .{nm}")[{kk}]'
        _sp = SCP.get((nm, kk))
        if _sp:   # only the beam turns about the hub, pans hang upright from the beam ends, hook / stand stay (guideline 4-1 balance scale)
            _at = (JT.get(nm) or [{}])[min(kk, len(JT.get(nm) or [{}]) - 1)]
            _P = json.dumps({k2: _sp[k2] for k2 in ('cx', 'cy', 'beam', 'L', 'R', 'rl', 'rr')}, separators=(',', ':'))
            try: _amp = float(_at.get('data-amp') or 7)
            except ValueError: _amp = 7.0
            try: _per = float(_at.get('data-per') or 3.2)
            except ValueError: _per = 3.2
            js.append(f'tl.set({g},{{}},{v0:.3f});miyaScaleP(tl,{g},{_P},{v0:.3f},{sp:.3f},{min(_amp, 12):.1f},{_per:.2f},{(kk * .21) % 1:.2f}); /*miyaPv( scale*/')
            fxlib.LOG['scale'] = fxlib.LOG.get('scale', 0) + 1
            continue
        if nm == 'mv-glint-core' or nm.startswith('mv-core-'):    # the round centre object: one of 13 motions, never the same twice in a row
            ct = nm[8:].split('-')[0] if nm.startswith('mv-core-') else motions.legacy_core_type(len(CORE_USED))
            _at = (JT.get(nm) or [{}])[0]; ct2 = motions.core_sanitize(ct, nm, keep=_at.get('data-keep') == '1')   # round 4: name-based sanity (tree sways from the base, no spinning clocks, no bouncing whales)
            if ct2 != ct: PIVFIX.append((u['uid'], nm, f'{ct}->{ct2}')); ct = ct2
            js.extend(motions.core_js(ct, g, t0, v0, sp, ring=f'gsap.utils.toArray("#w{nn} .mv-ring")[{kk}]', pivot=motions.pivot_of(nm), pv=_at.get('data-pivot', '').replace(',', ' ').split(), at=_at)); CORE_USED.append(ct); CORE_UIDS.append(nn)
            continue
        if nm.split('-')[1] in motions.OBJ_KINDS and nm.count('-') >= 2:   # (2026-10-22) object motions anywhere in the picture (guideline 4-1)
            at = (JT.get(nm) or [{}])[min(kk, len(JT.get(nm) or [{}]) - 1)]
            ok = nm.split('-')[1]; ok2 = motions.obj_sanitize(ok, nm, keep=at.get('data-keep') == '1')   # round 4 axis sanity (no spinning trees / rolling whales)
            if ok2 != ok: PIVFIX.append((u['uid'], nm, f'{ok}->{ok2}'))
            if ok2 == 'path' and 'data-ease' not in at and fxlib.path_ease(u['text']): at = dict(at, **{'data-ease': fxlib.path_ease(u['text'])}); fxlib.LOG['slowmo'] += 1   # 2026-10-29 SlowMo ramp on fast sentences
            js.extend(motions.obj_js(ok2, g, at, t0, v0, sp, name=nm, spring=fxlib.spring_params(u['text'], k)))
            if ok2 in ('draw', 'morph', 'toss', 'skid', 'coast', 'regroup'): fxlib.LOG[ok2] += 1
            js.extend(motions.settle_js(ok2, g, at, t0, v0, sp))   # round 3: a one-shot motion that ends early is followed by a soft breathe, never a frozen object
            continue
        def _pv_org(pv_, fallback_):
            if len(pv_) == 2:
                try: return f'svgOrigin:miyaPv({g},{float(pv_[0]):g},{float(pv_[1]):g}),smoothOrigin:false'
                except ValueError: pass
            return fallback_
        if nm.startswith('mv-rotor-'):  # (2026-10-19) a part that turns round and round about data-pivot (clock hand, turbine blades, fan, wheel); data-per = seconds per turn, data-dir = 1 / -1
            at = (JT.get(nm) or [{}])[min(kk, len(JT.get(nm) or [{}]) - 1)]
            pv = at.get('data-pivot', '').replace(',', ' ').split()
            org = _pv_org(pv, 'transformOrigin:"50% 50%"')
            pr = max(float(at.get('data-per', 8)), 0.5); dr = -1 if at.get('data-dir', '1').startswith('-') else 1
            js.append(f'tl.fromTo({g},{{rotation:0,{org}}},{{rotation:{dr * 360 * sp / pr:.1f},duration:{sp:.3f},ease:"none",immediateRender:false}},{v0:.3f});')
            continue
        if nm.startswith('mv-limb-'):   # human arm/leg links from tools/body.py (2026-10-17): small, IN STEP, no growth toward the tip
            at = (JT.get(nm) or [{}])[min(kk, len(JT.get(nm) or [{}]) - 1)]
            pv = at.get('data-pivot', '').replace(',', ' ').split()
            org = _pv_org(pv, 'transformOrigin:"50% 0%"')
            dep = at.get('_dep', 0)
            amp = min(float(at.get('data-amp', 2.5 if dep == 0 else 2.0)), 6.0)
            pj = max(float(at.get('data-per', 2.4)), 0.1); lag = float(at.get('data-phase', 0.12 * dep)) * pj / math.pi
            st = max(0.0, v0 - lag); rj = max(0, int(math.ceil((t1 + 0.2 - st) / pj)) - 1)
            js.append(f'tl.fromTo({g},{{rotation:{-amp:.2f},{org}}},{{rotation:{amp:.2f},duration:{pj:.3f},ease:"sine.inOut",yoyo:true,repeat:{rj},immediateRender:false}},{st:.3f});')
            continue
        if nm.startswith('mv-chain-') or nm.startswith('mv-joint-'):   # creature joints (guideline 20-6): hinge rotation about data-pivot
            at = (JT.get(nm) or [{}])[min(kk, len(JT.get(nm) or [{}]) - 1)]; chain = nm.startswith('mv-chain-')
            pv = at.get('data-pivot', '').replace(',', ' ').split()
            org = _pv_org(pv, 'transformOrigin:"0% 50%"')
            dep = at.get('_dep', kk) if chain else 0
            amp = float(at.get('data-amp', 7 if chain else 12)) * (1 + 0.35 * dep)   # the tip of a chain bends more
            pj = max(float(at.get('data-per', 1.5 if chain else 1.1)), 0.1)
            lag = float(at.get('data-phase', 0.55 * dep)) * pj / math.pi             # each link lags its parent -> travelling wave
            st = max(0.0, v0 - lag); rj = max(0, int(math.ceil((t1 + 0.2 - st) / pj)) - 1)
            js.append(f'tl.fromTo({g},{{rotation:{-amp:.2f},{org}}},{{rotation:{amp:.2f},duration:{pj:.3f},ease:"sine.inOut",yoyo:true,repeat:{rj},immediateRender:false}},{st:.3f});')
            continue
        per = per * (1 + 0.13 * (kk % 3)); rep = max(0, int(math.ceil(sp / per)) - 1)
        ease = f'ease:"sine.inOut",yoyo:true,repeat:{rep},immediateRender:false'
        if kind == 'pulse': js.append(f'tl.fromTo({g},{{scaleY:1,scaleX:1,transformOrigin:"50% 100%"}},{{scaleY:1.14,scaleX:.92,duration:{per:.3f},{ease}}},{v0:.3f});')
        elif kind == 'drift': js.append(f'tl.fromTo({g},{{y:0,x:0}},{{y:-14,x:6,duration:{per:.3f},{ease}}},{v0:.3f});')
        elif kind == 'blink':   # (round 3) eyes close for a tenth of a second at an irregular rhythm (eyelid = the group squashes from its middle)
            tb_ = v0 + .9 + .4 * (kk % 3); jb = 0
            while tb_ < t1 - .3:
                js.append(f'tl.to({g},{{scaleY:.08,duration:.07,yoyo:true,repeat:1,ease:"none",transformOrigin:"50% 50%"}},{tb_:.3f});'); tb_ += (per, per + 1.1, .35, per - .6)[jb % 4]; jb += 1
            continue
        elif kind == 'breathe': js.append(f'tl.fromTo({g},{{scaleY:1,transformOrigin:"50% 100%"}},{{scaleY:1.03,duration:{per:.3f},{ease}}},{v0:.3f});')
        elif kind == 'nod': js.append(f'tl.fromTo({g},{{rotation:-3,transformOrigin:"50% 100%"}},{{rotation:3,duration:{per:.3f},{ease}}},{v0:.3f});')
        elif kind == 'lean': js.append(f'tl.fromTo({g},{{rotation:-2,transformOrigin:"50% 100%"}},{{rotation:2,duration:{per:.3f},{ease}}},{v0:.3f});')
        elif kind == 'arm':     # gentle swing around the shoulder (pivot from pivots.py, in SVG units)
            pv = PIV.get(p, {}).get(nm)
            org = f'transformOrigin:"{pv[0]:.1f}px {pv[1]:.1f}px"' if pv else 'transformOrigin:"50% 0%"'
            js.append(f'tl.fromTo({g},{{rotation:-7,{org}}},{{rotation:7,duration:{per:.3f},{ease}}},{v0:.3f});')
        elif kind == 'hand':    # small turn around the hand's own centre, no lift, so it stays on the wrist
            js.append(f'tl.fromTo({g},{{rotation:-5,transformOrigin:"50% 50%"}},{{rotation:5,duration:{per:.3f},{ease}}},{v0:.3f});')
        elif kind == 'walk':
            pb = 0.5; rb = max(0, int(math.ceil(sp / pb)) - 1)
            js.append(f'tl.fromTo({g},{{x:-60}},{{x:60,duration:{per:.3f},{ease}}},{v0:.3f});')
            js.append(f'tl.fromTo({g},{{y:0}},{{y:-9,duration:{pb},ease:"sine.inOut",yoyo:true,repeat:{rb},immediateRender:false}},{v0:.3f});')
        elif kind == 'twinkle': js.append(f'tl.fromTo({g},{{opacity:1}},{{opacity:.35,duration:{per:.3f},{ease}}},{v0:.3f});')
        elif kind == 'nebula': js.append(f'tl.fromTo({g},{{x:-25}},{{x:25,duration:{per:.3f},{ease}}},{v0:.3f});')
        elif kind == 'glow': js.append(f'tl.fromTo({g},{{scale:1,opacity:.85,transformOrigin:"50% 50%"}},{{scale:1.06,opacity:1,duration:{per:.3f},{ease}}},{v0:.3f});')
        elif kind == 'orbit':   # one-way turn around the group's centre (the group holds an invisible full orbit circle so its centre is the orbit centre)
            js.append(f'tl.fromTo({g},{{rotation:0,transformOrigin:"50% 50%"}},{{rotation:{360 * sp / per:.1f},duration:{sp:.3f},ease:"none",immediateRender:false}},{v0:.3f});')
        elif kind == 'sway': js.append(f'tl.fromTo({g},{{rotation:-7,transformOrigin:"{"50% 0%" if motions.pivot_of(nm) == "top" else "50% 100%"}"}},{{rotation:7,duration:{per:.3f},{ease}}},{v0:.3f});')   # round 4: hanging things from the top
        else: js.append(f'tl.fromTo({g},{{rotation:-5,transformOrigin:"{"50% 100%" if motions.pivot_of(nm) == "bottom" else "50% 0%"}"}},{{rotation:5,duration:{per:.3f},{ease}}},{v0:.3f});')   # round 4: standing things from the base
if PIVFIX: print('motion sanity (round 4): replaced', len(PIVFIX), 'centre motions by object name:', PIVFIX)
if CORE_USED:
    from collections import Counter
    cc = Counter(CORE_USED); rep_pairs = sum(1 for a, b in zip(CORE_USED, CORE_USED[1:]) if a == b)
    print('centre motions:', dict(cc), '| distinct', len(cc), '| same type twice in a row:', rep_pairs)
    if len(cc) < min(10, len(CORE_USED)): print('WARNING: fewer than 10 centre-motion types used (guideline 4-1)')
    if max(cc.values()) > .15 * len(CORE_USED) + 1: print('WARNING: one centre motion is over 15% of the pictures')
UEND = {u['n']: u['t1'] for u in units}; USC = {u['n']: u['scene'] for u in units}
SCEND = {i: (starts[SEL[SEL.index(i) + 1]] if i != SEL[-1] else TOTAL) for i in SEL}
NUMT = sorted(tt for (_n, ty, _l, _g, tt) in label_t if ty == 'num')
for (nn, ty, lid, gid, tt) in label_t:          # on-screen text pops in when its words are spoken (guideline 3-6)
    if ty == 'num':
        # stays at least 4.5 s and 2.5 s past its own picture, but leaves before the next badge and at the end of its scene
        nb = next((x for x in NUMT if x > tt + 0.01), 1e9)
        te = min(max(UEND[nn] + 2.5, tt + 4.5), nb - 0.25, SCEND[USC[nn]] - 0.1, TOTAL)
        _lab = next((l for (_n, _ty, _l, _g, _tt, l) in label_full if _l == lid), {})
        js.extend(labels_lib.badge_js(lid, tt, NUMT.index(tt), UTXT.get(nn, ''), str(_lab.get('text', ''))))   # round 4: entrance style rotates by badge order; pictogram draws in (2026-10-29)
        js.append(f'tl.to("#{lid}",{{opacity:0,x:-20,duration:.35,ease:"power1.in"}},{max(te - .35, tt + .4):.3f});')
        js.append(labels_lib.count_js(lid, tt))      # the number counts up from 0 as the badge comes in (guideline 3-6)
        js.extend(motions.badge_bounce_js(lid, tt))   # round 4: lands with a small bounce
        continue
    _lab = next((l for (_n, _ty, _l, _g, _tt, l) in label_full if _l == lid), {}); _u = UTXT.get(nn, '')
    js.extend(labels_lib.label_js(ty, lid, tt, nn, int(lid.rsplit('_', 1)[1]), str(_lab.get('text', '')), _u, te=UEND[nn], pic=PIC.get(nn)))   # round 4 text effects (style by unit number / punctuation / unit words)
    if gid: js.append(f'tl.set("#{gid}",{{opacity:1}},{tt:.3f});')
    if nn in focus_cam:       # keep the text the same size while the camera zooms in (it still follows its subject)
        a, (fx, fy, s) = focus_cam[nn]
        js.append(f'tl.fromTo("#{lid}",{{scale:1,transformOrigin:"0px 0px"}},{{scale:{1 / s:.4f},duration:1.4,ease:"power2.inOut",immediateRender:false}},{a:.3f});')
# ---- labels follow moving objects (miya 2026-10-27): a name label / speech bubble whose target point (`to`, else its own x,y) lies on a group
# that translates (path, swim, rollby, slide, sink, rise, magnet ... or a glide/orbit/drop centre) is moved with it by miyaFollow (modifier tween, seek-safe)
MOVING = {'path', 'scroll', 'rise', 'slide', 'bob', 'hover', 'rollby', 'float', 'swim', 'hop', 'drip', 'circle', 'bouncing', 'creep', 'sink', 'ascend', 'magnet'}
MOVING_CORE = {'glide', 'orbit', 'drop', 'pop'}
# 2026-11-05: slide-in ENTERS from the side and ends at the drawn pose too (neptune-mysteries U051: the labels sat 420 px off, miya 5:50) -> same pop-time reference as rise
# 2026-10-30: a rise ENTERS from below and ends at the drawn pose, so the label's point is the final pose: reference = the label's pop time, not the unit start (stolen-time U087 label was lifted 140 px and cut off at the top)
FOLLOWED = []; UID_OF = {u['n']: u['uid'] for u in units}
for (nn, ty, lid, gid, tt) in label_t:
    if ty == 'num': continue
    _l = next((l for (_n, _ty, _l_, _g, _tt, l) in label_full if _l_ == lid), None)
    if not _l: continue
    _pt = _l.get('to') or (_l.get('x'), _l.get('y'))
    try: px_, py_ = float(_pt[0]), float(_pt[1])
    except Exception: continue
    _fe = FACE.get(PICPATH.get(nn)); _boxes = _fe.get('boxes', {}) if isinstance(_fe, dict) else {}
    best = None
    for g_, b_ in _boxes.items():
        parts = g_.split('-')
        if parts[0] != 'mv' or len(parts) < 2: continue
        kd = parts[1]; ct = parts[2] if kd == 'core' and len(parts) > 2 else ''
        if not (kd in MOVING or (kd == 'core' and ct in MOVING_CORE)): continue
        if b_[0] - 12 <= px_ <= b_[1] + 12 and b_[2] - 12 <= py_ <= b_[3] + 12:
            area = (b_[1] - b_[0]) * (b_[3] - b_[2])
            if best is None or area < best[0]: best = (area, g_)
    if not best:   # 2026-11-05 (dark-matter U032, miya 3:14): the label points where the object WILL be (mid-path), not where it is drawn: take the moving group whose name shares a word stem with the label text
        _words = {w_.rstrip('s') for w_ in re.findall(r'[a-z]+', str(_l.get('text', '')).lower()) if len(w_) > 3}
        for g_, b_ in _boxes.items():
            parts = g_.split('-')
            if parts[0] != 'mv' or len(parts) < 3 or not (parts[1] in MOVING or (parts[1] == 'core' and parts[2] in MOVING_CORE)): continue
            if _words & {w_.rstrip('s') for w_ in parts[2:]}: best = (0, g_); break
    if best:
        js.append(f'miyaFollow(tl,"#w{nn} .{best[1]}",{json.dumps(["#" + lid] + (["#" + gid] if gid else []))},{px_:.0f},{py_:.0f},{tt:.3f},{UEND[nn]:.3f},{UST0[nn]:.3f},{(('%.3f' % tt) if best[1].split('-')[1] in ('rise', 'slide') else 'null')});'); FOLLOWED.append((UID_OF.get(nn, nn), lid, best[1]))
print('labels follow moving objects:', len(FOLLOWED), FOLLOWED[:10])
print('library fx (2026-10-29):', dict(fxlib.LOG) or 'none', '| bg burst', sum(1 for v in FXU.values() for kd, _ in v if kd == 'burst'))
for k, c in enumerate(caps):
    js.append(f'tl.set("#c{k}",{{opacity:1}},{c["t0"]:.3f});tl.set("#c{k}",{{opacity:0}},{c["t1"]:.3f});')
    js.append(caption_hl.highlight_js(k, c['text'], c['t0'], c['sp1']))   # spoken word turns yellow (guideline 5)
# 2026-10-29: tweens that turn about a data-pivot (svgOrigin:miyaPv) are added AFTER miyaFollowInit. Its measuring seeks render the whole timeline once while every picture is display:none:
# GSAP initialises a tween at its first render and, for a hidden picture, froze the bbox corner as the svgOrigin (windmill, gears, frog legs, tails, neck, clock hand all turned about the wrong point).
# Tweens created after the measuring are first rendered during real playback, when the picture is shown. tools/check/pivotlive.py proves it on the built page.
# 2026-10-29 (2): the same freeze hit every tween that turns about a PERCENT origin (transformOrigin:"50% 50%", core spin/turn/roll, obj spin/coast/flip): short3 U009 black hole turned about the bbox corner and swung across the frame. They are deferred too.
_PCT_ORG = re.compile(r'transformOrigin:"-?[\d.]+% -?[\d.]+%"')
HINGE_JS = [l for l in js if l.startswith('tl.') and ('miyaPv(' in l or 'miyaBO(' in l or _PCT_ORG.search(l))]; _hid = {id(l) for l in HINGE_JS}; js = [l for l in js if id(l) not in _hid]
js.append('miyaFollowInit(tl);'); js.extend(HINGE_JS); print('hinge tweens added after the follow measuring:', len(HINGE_JS))
js.append('window.__timelines=window.__timelines||{};window.__timelines["main"]=tl;</script>')
h.append('\n'.join(js)); h.append('</div></body></html>')
open(f'{OUT}/index.html', 'w', encoding='utf-8').write(fxlib.plain_wiggles('\n'.join(h)))

for f in os.listdir(OUT):          # drop sfx files that no cue uses (keep the repo small)
    if f.startswith('sfx_') and f not in SFXLEN and os.path.exists(f'{OUT}/{f}'): os.remove(f'{OUT}/{f}')
data = dict(slug=SLUG, total=TOTAL, lead=LEAD, gap=GAP, tail=TAIL, starts={str(k): v for k, v in starts.items()}, D={str(i): D[i - 1] for i in SEL},
            cuts=[dict(id=u['uid'], scene=u['scene'], kind=u['kind'], t0=u['t0'], t1=u['t1'], tr=u['tr'], text=u['text']) for u in units],
            caps=caps, sfx=cues, chalk=chalk_t, snap=snap_report, chalk_pop={str(k): v.get('pop') for k, v in CHALK.items() if 'pop' in v})
json.dump(data, open(B + ('/build_data.json' if len(SEL) == len(SCENES) else '/build_data_partial.json'), 'w'), ensure_ascii=False, indent=1)
dd = [u['t1'] - u['t0'] for u in units]
from collections import Counter
print('slow scenes', sorted(SLOW_SC), '| cuts moved for min time', retimed, f'(min {MINU}/{MINU_SLOW} s) |', 'labels', len(label_t), 'total', TOTAL, 'units', len(units), 'avg', round(sum(dd) / len(dd), 2), 'min', round(min(dd), 2), 'max', round(max(dd), 2), 'caps', len(caps), 'sfx cues', len(cues), 'fallback art', len(fallback_used))
print('transitions', dict(Counter(u['tr'] for u in units)), 'focus cams', len(focus_cam), 'tracking cams', len(TRACKED))

# 2026-10-29 (miya): every build ends with the static attachment check, so a detached tail / floating hinge / unmeshed gear is printed right here (not found by the owner in the MP4).
# Skip with NOCHECK=1 (partial SEL= builds do). The main session's final gate is tools/check/final_check.py (adds the live pivot check on this page).
if not os.environ.get('NOCHECK') and not os.environ.get('SEL'):
    import subprocess
    _r = subprocess.run([sys.executable, tool('attachcheck.py'), SLUG], capture_output=True, text=True)
    print('attachcheck:', _r.stdout.strip().splitlines()[-1] if _r.stdout.strip() else _r.stderr[-200:])
    for _l in _r.stdout.strip().splitlines()[:-1][:30]: print('   ATTACH PROBLEM', _l)
