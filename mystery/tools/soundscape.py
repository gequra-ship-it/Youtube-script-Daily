"""Sound of one film: narration, music, the place, every effect, silences. All levels are set from the voice itself (docs/guideline/09-audio.md).
What is heard comes from two lists:
1. events = what the pictures make heard (film_check.mjs --cues, times of the film): hits, holes, steps, emotes, doors, heartbeats. See BEATS.
2. videos/<slug>/sound.txt, one cue a line, '#' = comment:
  12 | knocked on the wall | knock_stone x3        under the narration, just after the words (gain: @0.8 · side: L or R)
  12 | knocked on the wall | knock_stone x3 !      the narration stops for it
  12 | the glass | scare glass_break 3             after that sentence: a hole in all sound, the hit, the reaction (strength 1 to 3)
  12 | nobody had signed it | turn                 after that sentence: a hole, then the two hits that are this channel's own (at most 4 a film)
  12 | the last one stopped | heart 75             a heartbeat under the next 75 seconds (2 or 3 a film)
  40 | They were all looking at me | pause 1.4     silence before that sentence, music low · hole 0.8: nothing at all
  12 | stay in your rooms | radio                  the voice itself becomes a walkie-talkie; also tape, intercom (pa), phone
  12 | ears went | ears L !                        ringing, one ear goes dull for some seconds
  1 |  | open slow_boom                            the film begins with this sound, the first word comes 2.2 s later
  21 | | room cave                                 the place, from this paragraph on (none = stop); without any, the places of the film are taken
  21 | | bed deep                                  other music from this paragraph on
Names: tools/sfx.py (SHOTS, ROOMS), tools/bgm.py. Lines 전환 반전/위험/상실 and 비트 in part 5 of the script shape pauses and music.
usage: soundscape.py videos/<slug> [--find]        check sound.txt / list places that may want a sound
Rule numbers R1 to R29 are those of qa/study/SOUND.md."""
import os
import re
import zlib

import numpy as np
from scipy.ndimage import minimum_filter1d, uniform_filter1d
from scipy.signal import butter, fftconvolve, sosfilt, sosfiltfilt

import bgm
import script_txt
import sfx
import sfx_catalog
import sfx_places

SR = bgm.SR
TURN_PAUSE, CHAPTER_PAUSE, RISK_PAUSE = 2.8, 0.85, 0.45  # (a reversal: hole 0.45, two hits, 2.3 s until the voice)
VOCAL_MODES = ("radio", "tape", "intercom", "pa", "phone")
HOLE = {1: 0.35, 2: 0.6, 3: 1.2}  # s of nothing before a hit, as in director.js (R2)
BACK = {1: 0.9, 2: 2.1, 3: 3.6}  # s after the hit until the voice is back (3.1, 3.2; 2 and 3 wait for the black after the blow, director.js)
MUSIC, ROOM, SLEEP = -12, -18, -4  # music and place against V50; what everything loses in the sleep half (part 4)
EAR = {"scare", "act", "jolt", "screech", "rise", "drone", "beat"}  # kinds that are never dulled for the voice

# what a film may say besides the name of a sound (episode.js, cuesOf)
BEATS = {"quiet", "hole", "hit", "react", "gasp", "drone", "stalk", "heartbeat", "swell", "reveal", "breath", "ambience", "emote", "steps", "loop"}
# a sign over somebody's head -> its sound; None: silent on purpose (R13)
EMOTES = {"!": "emote_pop", "!!": "emote_triple", "?": "emote_q", "!?": "emote_alert", "?!": "emote_alert", "...": "emote_dots", "sweat": "emote_sweat", "drop": "emote_sweat", "dots": "emote_dots", "anger": "emote_anger", "angry": "emote_anger",
          "shiver": "emote_shiver", "tremble": "emote_shiver", "cold": "emote_shiver", "idea": "emote_idea", "bulb": "emote_idea", "shock": "emote_shock", "alert": "emote_alert", "question": "emote_q", "exclaim": "emote_pop", "pop": "emote_pop", "bonk": "comic_bonk",
          "gloom": None, "tear": None, "tears": None, "sleep": None, "zzz": None, "heart": None, "note": None, "dizzy": "emote_shiver", "sigh": None, "blank": None, "breath": None, "picture": None, "struck": "comic_bonk"}
HITS = {"sting_hit", "sting_scrape", "screech", "jolt", "two_hit", "emote_shock", "braam", "slow_boom", "sub_drop"}  # a hit by themselves; anything else gets one under it


def load(video):
    """[(paragraph, words, action)] of sound.txt; [] when there is none."""
    path, rows = os.path.join(video, "sound.txt"), []
    if not os.path.exists(path):
        return rows
    for n, line in enumerate(open(path, encoding="utf-8"), 1):
        if not line.strip() or line.startswith("#"):
            continue
        try:
            par, words, act = (x.strip() for x in line.split("|"))
            rows.append((int(par), words, act))
        except ValueError:
            raise SystemExit(f"{path}:{n}: not 'paragraph | words | action': {line.strip()}")
    return rows


def effects(act):
    """'door, knock x3 ! L @0.8' -> ([(name, times)], alone, side, mult)"""
    alone = "!" in act
    side = {"L": -0.6, "R": 0.6}.get((re.findall(r"\b[LR]\b", act) or [""])[0])
    m_gain = re.search(r"@(\d+(?:\.\d+)?)", act)
    mult = float(m_gain.group(1)) if m_gain else 1.0
    clean = re.sub(r"!|\b[LR]\b|@\d+(?:\.\d+)?", "", act)
    out = []
    for part in clean.split(","):
        m = re.fullmatch(r"\s*([a-z_]+)(?:\s*x(\d+))?\s*", part)
        if not m or m[1] not in sfx.SHOTS:
            raise SystemExit(f"sound.txt: unknown effect '{part.strip()}'")
        out.append((m[1], int(m[2] or 1)))
    return out, alone, side, mult


def read(act):
    """one action -> {do, ...}; SystemExit when it is none"""
    word = act.split()
    try:
        if word[0] == "room" and word[1] in [*sfx.ROOMS, "none"]:
            return {"do": "room", "name": word[1]}
        if word[0] == "bed" and word[1] in bgm.NAMES:
            return {"do": "bed", "name": word[1]}
        if word[0] in ("pause", "hole"):
            return {"do": word[0], "seconds": float(word[1])}
        if word[0] == "heart":
            return {"do": "heart", "seconds": float(word[1]) if len(word) > 1 else 75.0}
        if word[0] in VOCAL_MODES and len(word) == 1 and word[0] != "phone" or act.strip() == "phone":
            return {"do": "voice", "mode": word[0]}
        if word[0] == "turn":
            return {"do": "scare", "name": "two_hit", "strength": 2, "act": True}
        if word[0] in ("scare", "open") and word[1] in sfx.SHOTS:
            return {"do": word[0], "name": word[1], "strength": min(3, max(1, int(word[2]))) if len(word) > 2 else 2}
    except (IndexError, ValueError):
        raise SystemExit(f"sound.txt: cannot read '{act}'")
    if word[0] in ("room", "bed", "scare", "open"):
        raise SystemExit(f"sound.txt: unknown name in '{act}'")
    names, alone, side, mult = effects(act)
    return {"do": "sound", "names": names, "alone": alone, "side": side, "mult": mult}


def db(x):
    return 10 ** (x / 20)


def _stereo(x, side=0.0):
    """equal power, the middle stays as loud as it was"""
    if x.ndim > 1:
        return x
    return np.stack([x * np.sqrt(1 - side), x * np.sqrt(1 + side)], 1)


def _level(name, alone):
    """dB against V90 (part 4): what is heard alone stands at the voice, what is heard under it stays under it"""
    lev, small = sfx.LEVEL[name], sfx.KIND[name] in ("small", "move", "drone")
    return max(lev, -8 if small else -3) if alone else min(lev, -5)


def render_effect(names, alone=False, seed=0):
    """the sounds of one line, each at its level against V90 (0 dB = V90); a repeat is never a copy (R19, R25)"""
    parts, at = [], 0.0
    for j, (name, count) in enumerate(names):
        r = np.random.default_rng([seed, j])
        gap = {"knock": 0.34, "knock_one": 0.34, "knock_stone": 0.82, "pound": 0.85, "stalk_hit": 2.8}.get(name, 0.5)
        for i in range(count):
            x = sfx.one(name, seed + 31 * j + i) * db(_level(name, alone) + (r.uniform(-2, 0) if count > 1 else 0))
            parts.append((at, x))
            if i < count - 1:
                at += gap * (r.uniform(.97, 1.03) if name == "stalk_hit" else r.uniform(.82, 1.18))
        at += min(3.8, _ends(parts[-1][1]))
    if any(x.ndim > 1 for _, x in parts):
        parts = [(a, _stereo(x)) for a, x in parts]
    n = max(int(a * SR) + len(x) for a, x in parts)
    out = np.zeros((n, *parts[0][1].shape[1:]), np.float32)
    for a, x in parts:
        out[int(a * SR):int(a * SR) + len(x)] += x
    return out


def _ends(x, fall=24):
    """s until it has fallen by 24 dB: from then on the voice may come"""
    lv = sfx.steps_db(x)
    return float((np.nonzero(lv > lv.max() - fall)[0][-1] + 1) * sfx.STEP / SR)


def _lead(names):
    """a bang that stands alone has its hole as well (3.2)"""
    return 0.4 if sfx.KIND[names[0][0]] in ("scare", "act", "jolt") else 0.12


def _seed(video, i):
    return zlib.crc32(f"{os.path.basename(os.path.abspath(video))} {i}".encode()) % 1000003


def check(video, paras):
    for par, words, act in load(video):
        if not 1 <= par <= len(paras) or words not in paras[par - 1]:
            raise SystemExit(f"sound.txt: paragraph {par} has no '{words}'")
        read(act)


def turns(script):
    return {int(m[1]): m[2] for m in re.finditer(r"^전환 \| (\d+) \| (\S+)", script_txt.section(script, script_txt.P5), re.M)}


def _beats(script):
    """startle and reveal of the 비트 lines: [(paragraph, words, strength, kind)]"""
    return [(b["p"], b["words"], b["strength"] or 2, b["beat"]) for b in script_txt.beats(script) if b["beat"] in ("startle", "reveal")]


def _sentence(par, words, sents):
    s = next((i for i, x in enumerate(sents) if words[:60] in x), None)
    if s is None:
        raise SystemExit(f"sound.txt: '{words}' of paragraph {par} runs over two sentences")
    return s


def pauses(video, script, paras, split):
    """{(paragraph, sentence): (seconds before, seconds after)} used while the narration is made."""
    out, chapter, beats = {}, {n for n, _ in script_txt.chapters(script)}, _beats(script)

    def add(p, s, before=0.0, after=0.0):
        a, b = out.get((p, s), (0, 0))
        out[p, s] = (max(a, before), max(b, after))

    for p, kind in turns(script).items():
        if p > 2 and kind in ("반전", "위험"):
            add(p, 0, TURN_PAUSE if kind == "반전" and not any(b[0] == p for b in beats) else RISK_PAUSE)
    for p in chapter:
        if p > 2:
            add(p, 0, CHAPTER_PAUSE)
    for p, words, k, kind in beats:  # the voice stops for the hole and the blow, and comes back with the sentence of the hit
        if p <= len(paras) and words in paras[p - 1]:
            add(p, _sentence(p, words, split(paras[p - 1])), before=HOLE[k] + BACK[k] if kind == "startle" else 1.6)
    for i, (par, words, act) in enumerate(load(video)):
        q = read(act)
        if q["do"] == "open":
            add(1, 0, before=2.2)
        elif q["do"] in ("pause", "hole"):
            add(par, _sentence(par, words, split(paras[par - 1])), before=q["seconds"])
        elif q["do"] == "scare":
            add(par, _sentence(par, words, split(paras[par - 1])), after=HOLE[q["strength"]] + BACK[q["strength"]] + 0.9 * bool(q.get("act")))
        elif q["do"] == "sound" and q["alone"] and not any(b[0] == par and b[1] == words for b in beats):
            add(par, _sentence(par, words, split(paras[par - 1])), after=_lead(q["names"]) + min(3.0, 0.15 + _ends(render_effect(q["names"], True, _seed(video, i)))))
    return out


def beat_times(script, spans, cues):
    """[{p, words, t}]: the second of the film at which each startle or reveal of the script strikes: in the pause that pauses() left for it.
    For the clock of the pictures, so that the blow is seen where the voice has stopped for it."""
    out = []
    for p, words, k, kind in _beats(script):
        if p <= len(spans):
            s, _ = _find(cues, spans, p, words)
            j = next(i for i, c in enumerate(cues) if c[1] > s + 0.001)
            while j and cues[j][0] > spans[p - 1][0] + 0.01 and not re.search(r"[.!?][\"'”’]?$", cues[j - 1][2]):
                j -= 1
            out.append({"p": p, "words": words, "t": round(cues[j][0] - (BACK[k] if kind == "startle" else 0.9), 3)})
    return out


def _find(cues, spans, par, words):
    """(start, end) in seconds of the words, from the caption lines of the paragraph."""
    lo, hi = spans[par - 1]
    mine, text, at = [c for c in cues if lo - 0.01 <= c[0] < hi], "", []
    for a, b, line in mine:
        for i in range(len(line) + 1):
            at.append(a + (b - a) * i / (len(line) + 1))
        text += line + " "
    i = text.find(words)
    if i < 0:
        raise SystemExit(f"sound.txt: '{words}' not found in the captions of paragraph {par}")
    return at[i], at[min(i + len(words), len(at) - 1)]


def _match_rms(src, dst, ratio=0.92):
    r_src = float(np.sqrt(np.mean(src ** 2))) + 1e-9
    r_dst = float(np.sqrt(np.mean(dst ** 2))) + 1e-9
    return dst * (r_src * ratio / r_dst)


def _voice_envelope(x):
    """Smooth speech amplitude envelope (0..1) so radio crackle rides only on the voice."""
    win = max(1, int(0.025 * SR))
    env = np.convolve(np.abs(x), np.ones(win) / win, "same")
    return np.clip(env / (np.percentile(env, 95) + 1e-9), 0.0, 1.0)


def _ptt_click(rng, tail=False):
    """Authentic quiet 24ms handheld radio PTT squelch chirp/click."""
    d = 0.028 if tail else 0.022
    t = np.arange(int(d * SR)) / SR
    burst = sfx.noise(rng, d + 0.01, 650, 2800)[:len(t)] * np.exp(-t / (0.008 if tail else 0.005))
    chirp = np.sin(2 * np.pi * (1420 if tail else 1860) * t) * np.exp(-t / 0.004) * 0.25
    return ((burst * 0.6 + chirp) * 0.14).astype(np.float32)


def process_voice(x, mode, rng):
    """Apply real vocal DSP directly to TTS speech (never dumping loud static over clean voice)."""
    n = len(x)
    if n < 64:
        return x.astype(np.float32)
    t = np.arange(n) / SR
    v_env = _voice_envelope(x)

    if mode == "radio":
        # Walkie-talkie: tight 340-2550Hz bandpass + 1.4kHz presence + transistor grit + voice-modulated RF crackle
        bp = butter(4, [340, 2550], "bandpass", fs=SR, output="sos")
        mid = butter(2, [1100, 1900], "bandpass", fs=SR, output="sos")
        y = sosfiltfilt(bp, x) + 0.45 * sosfiltfilt(mid, x)
        # Asymmetric soft transistor saturation (gives real comms compression & bite)
        y = np.tanh((y * 4.2) + 0.06 * np.abs(y)) * 0.42
        # Subtle voice-gated RF crackle & carrier hiss (rides WITH speech, never a static wall)
        crackle_gate = (rng.random(n) > 1 - 14 / SR).astype(np.float32) * rng.uniform(-0.18, 0.18, n)
        crackle = np.convolve(crackle_gate, np.exp(-np.arange(36) / 6), "same") * (0.35 + 0.65 * v_env)
        hiss = sfx.noise(rng, n / SR + 0.02, 500, 2600)[:n] * (0.005 + 0.014 * v_env)
        y = sosfiltfilt(bp, y + crackle * 0.35 + hiss)
        y = _match_rms(x, y, ratio=0.90)
        # Subtle PTT squelch clicks at start & end
        c_in, c_out = _ptt_click(rng, tail=False), _ptt_click(rng, tail=True)
        y[:min(n, len(c_in))] += c_in[:min(n, len(c_in))]
        y[-min(n, len(c_out)):] += c_out[:min(n, len(c_out))]

    elif mode == "tape":
        # Archive reel tape / brass horn playback: warm 280-3100Hz + gentle wow/flutter + quiet analog hiss
        bp = butter(3, [280, 3100], "bandpass", fs=SR, output="sos")
        y = np.tanh(sosfiltfilt(bp, x) * 3.2) * 0.45
        wow = 1.0 + 0.035 * np.sin(2 * np.pi * 3.7 * t) + 0.018 * np.sin(2 * np.pi * 8.3 * t)
        hiss = sfx.noise(rng, n / SR + 0.02, 450, 3400)[:n] * 0.0045
        pops = (rng.random(n) > 1 - 4 / SR) * rng.uniform(-0.04, 0.04, n)
        y = y * wow + hiss + np.convolve(pops, np.exp(-np.arange(40) / 8), "same")
        y = _match_rms(x, y, ratio=0.92)

    elif mode in ("intercom", "pa"):
        # Facility PA / concrete corridor loudspeaker: boxy bandpass + short stone room slapback
        bp = butter(3, [380, 2850], "bandpass", fs=SR, output="sos")
        y = np.tanh(sosfiltfilt(bp, x) * 3.4) * 0.44
        ir_n = int(0.55 * SR)
        ir = sfx.noise(rng, 0.56, 280, 2400)[:ir_n] * np.exp(-np.arange(ir_n) / (0.14 * SR))
        wet = fftconvolve(y, ir / (np.sqrt((ir ** 2).sum()) + 1e-9))[:n]
        y = _match_rms(x, y * 0.78 + wet * 0.34, ratio=0.92)

    elif mode == "phone":
        # Narrow telephone handset (320-3000Hz), clean compression, zero static spam
        bp = butter(4, [320, 3000], "bandpass", fs=SR, output="sos")
        y = np.tanh(sosfiltfilt(bp, x) * 2.8) * 0.48
        y = _match_rms(x, y, ratio=0.93)

    else:
        return x.astype(np.float32)

    # Smooth 20ms crossfade edges so there is never an audible click entering/leaving DSP
    k = min(n // 2, int(0.02 * SR))
    e = np.ones(n, dtype=np.float32)
    if k > 1:
        e[:k] = np.linspace(0, 1, k)
        e[-k:] = np.linspace(1, 0, k)
    return (x * (1 - e) + y * e).astype(np.float32)


def tape(x, rng):
    """Backwards-compatible alias for process_voice(x, 'tape', rng)."""
    return process_voice(x, "tape", rng)


def voice_levels(voice):
    """(V50, V90): median and 90th percentile of the 21 ms steps in which somebody speaks, dBFS"""
    lv = sfx.steps_db(voice)
    lv = lv[lv > np.percentile(lv, 99) - 32]
    return float(np.percentile(lv, 50)), float(np.percentile(lv, 90))


def room_of(name):
    """the bed of a place, a thing or a bed's own name; 'none' = no sound of its own; None = unknown"""
    if name in sfx.ROOMS or name == "none":
        return name
    return sfx_places.OF_PLACE.get(name, (sfx_places.OF_THING.get(name),))[0]


def know(q):
    """KeyError when an event of the film names a sound that does not exist"""
    kind, name = q["kind"], q.get("name")
    if kind == "emote":
        if name not in EMOTES:
            raise KeyError(f"no sound for the emote '{name}' (soundscape.EMOTES: {' '.join(EMOTES)})")
    elif kind == "loop":
        if room_of(name) is None:
            raise KeyError(f"no bed for '{name}' (sfx_places.OF_PLACE, OF_THING)")
    elif kind == "steps":
        if q.get("floor") and q["floor"] not in sfx_places.FLOORS:
            raise KeyError(f"no footsteps for the floor '{q['floor']}' (sfx_places.FLOORS: {' '.join(sfx_places.FLOORS)})")
    elif kind in BEATS:
        if name and name not in sfx.SHOTS and kind != "ambience":
            raise KeyError(f"no sound '{name}' for {kind} (sfx.SHOTS)")
    elif kind not in sfx.SHOTS:
        raise KeyError(f"no sound '{kind}' (sfx.SHOTS)")


class Board:
    """The mix while it is put together. Curves (music, room) live at 100 Hz; a hole stops all that began before it, and ends on the hit."""
    HZ = 100

    def __init__(self, n, voice):
        self.n, self.end, self.out = n, n / SR, np.zeros((n, 2), np.float32)
        self.v50, self.v90 = voice_levels(voice)
        m = n * self.HZ // SR + 2
        self.t = np.arange(m) / self.HZ
        self.music, self.room = np.ones(m, np.float32), np.ones(m, np.float32)
        k = SR // self.HZ
        lv = np.pad(voice, (0, (m * k - n) % (m * k)))[:m * k].reshape(m, k)
        self.speaks = uniform_filter1d((10 * np.log10((lv ** 2).mean(1) + 1e-12) > self.v50 - 15).astype(np.float32), 9) > .2
        self.holes, self.blind, self.log, self.scares, self.sleep = [], [], [], [], np.inf

    def spoken(self, a, b):
        """part of a..b in which the voice is heard"""
        i, j = int(max(0, a) * self.HZ), int(max(0, b) * self.HZ) + 1
        return float(self.speaks[i:j].mean()) if j > i and i < len(self.speaks) else 0.0

    def curve(self, which, points):
        """times a curve through (second, gain)"""
        t, v = zip(*sorted(points))
        which *= np.interp(self.t, t, v).astype(np.float32)

    def hole(self, a, hit, k=2, after=False):
        """nothing at all from a to hit (R2): the fall takes 0.12 to 0.25 s, the end is the sample of the hit. after: the black that follows a blow"""
        a = max(0.0, a)
        fall = min(0.25, max(0.12, (hit - a) * .35))
        self.holes.append((a, a + fall, hit))
        self.blind += [hit] * after
        rest, slow = {1: (.3, 1.5), 2: (1.2, 3.0), 3: (2.5, 4.0)}[k]
        self.curve(self.music, [(a, 1), (a + fall, .03), (hit + rest, .03), (hit + rest + slow, 1)])
        self.curve(self.room, [(a, 1), (a + fall, .05), (hit + .4, .05), (hit + 2, 1)])

    def put(self, x, at, lev, side=0.0, name="", kind="", under=None, note=""):
        """x (loudest step 0 dB) from second `at` on, `lev` dB against V90"""
        i = int(round(at * SR))
        if i >= self.n or i + len(x) <= 0:
            return
        if at >= self.sleep:
            lev += SLEEP
        under = self.spoken(at, at + min(1.0, len(x) / SR)) > .3 if under is None else under
        if under and kind not in EAR:  # speech keeps its own band (R16): 4 dB less between 800 and 2500 Hz
            x = x - .37 * sosfilt(butter(1, [800, 2500], "band", fs=SR, output="sos"), x, axis=0)
        x = _stereo(x, float(np.clip(side, -.6, .6))) * db(self.v90 + lev)
        for a, b, hit in self.holes:
            if at < hit - .004 and at + len(x) / SR > a:
                x = x * np.interp(np.arange(len(x)) / SR + at, [a, b, hit - .01, hit], [1, .02, .02, 0])[:, None]
        if i < 0:
            x, i = x[-i:], 0
        x = x[:self.n - i]
        self.out[i:i + len(x)] += x.astype(np.float32)
        self.log.append({"t": round(at, 3), "name": name, "kind": kind, "lev": round(float(lev), 1), "under": bool(under), **({"note": note} if note else {})})

    def add(self, name, at, seed, side=0.0, more=0.0, **how):
        """a one-shot at its own level; while the voice speaks it stays 3 dB under it, in the minute after a scare it is small (part 4, point 6)"""
        lev = sfx.LEVEL[name] + more
        speaks = self.spoken(at, at + .5) > .5
        if speaks:
            lev = min(lev, -3)
        if any(1.5 < at - s < 60 for s in self.scares) and sfx.KIND[name] in ("jolt", "story", "act"):
            lev = min(lev - 4, -6)
        self.put(sfx.one(name, seed, **how), at, lev, side, name, sfx.KIND[name], speaks)


def _hit(name, k, seed):
    """the blow: a hit by itself, or the real sound with a hit under it on the same sample (3.1) -> (sound, dB against V90, class)"""
    big = k > .5
    base = name if name in HITS else "sting_hit" if big else "jolt"
    lev = sfx.LEVEL[base] + (0 if k > .9 or base != "sting_hit" else -1)
    if name == base:
        return sfx.one(name, seed), lev, sfx.KIND[base]
    a, b = sfx.one(base, seed), sfx.one(name, seed + 1)
    b = b.mean(1) if b.ndim > 1 else b
    x = np.zeros(max(len(a), len(b)))
    x[:len(a)] += a
    x[:len(b)] += b * db(-1)
    return sfx.fit(x, sfx.PEAK[sfx.KIND[base]] - sfx.V90 - lev).astype(np.float32), lev, sfx.KIND[base]


def _long(x, kind, lev):
    return sfx.fit(x, sfx.PEAK[kind] - sfx.V90 - lev).astype(np.float32)


def _heart(b, at, seconds, period, pair, seed):
    """a slow double beat that carries one fear (R21); music 4 dB down meanwhile"""
    seconds = min(seconds, b.end - at)
    if seconds > 4:
        b.put(_long(sfx_catalog.heart_bed(np.random.default_rng(seed), seconds, period, pair), "beat", sfx.LEVEL["heartbeat"]), at, sfx.LEVEL["heartbeat"], 0, "heartbeat", "beat", True, f"{seconds:.0f} s")
        b.curve(b.music, [(at, 1), (at + min(4, seconds / 3), db(-4)), (at + seconds, db(-4)), (at + seconds + 4, 1)])


def film_events(b, events, seed, place=()):
    """what the pictures make heard, onto the board. place: [(second, kind of the place)] for floors that are not said"""
    events = sorted((dict(q) for q in events), key=lambda q: q["t"])
    for q in events:
        know(q)
    hits = [q for q in events if q["kind"] in ("hit", "reveal")]
    b.scares += [q["t"] for q in hits if q["kind"] == "hit" and q.get("k", .67) > .9 and not q.get("soft")]
    alerts, plain, stalk, last = 0, 0, 0, -99.0
    for q in events:  # holes first: whatever began before them is cut by them
        t, k, dur = q["t"], q.get("k", .67), q.get("dur", 0)
        strength = 3 if k > .9 else 2 if k > .5 else 1
        if q["kind"] == "hole":
            b.hole(t, t + dur, strength, bool(q.get("after")))
        elif q["kind"] == "quiet" and dur:
            b.curve(b.music, [(t - (38 if strength == 3 else 4), 1), (t, .55), (t + dur, .4), (t + dur + 6, 1)])
        elif q["kind"] == "ambience":
            b.curve(b.room, [(t, 1), (t + 1, db(4)), (t + max(dur, 2), db(4)), (t + max(dur, 2) + 4, 1)])
    for i, q in enumerate(events):
        t, kind, name, k, dur, s = q["t"], q["kind"], q.get("name"), q.get("k", .67), q.get("dur", 0), seed + 7 * i
        side = float(np.clip(q.get("pan") or 0, -1, 1)) * .6
        if kind in ("quiet", "hole", "ambience", "loop"):
            continue
        if kind == "hit" and q.get("soft") and name:  # a small scare is its own sound and nothing under it
            b.add(name, t, s, side * .5)
        elif kind in ("hit", "reveal"):
            x, lev, cls = _hit(name or ("sting_hit" if kind == "hit" else "slow_boom"), k if kind == "hit" else .67, s) if kind == "hit" or name in HITS else _hit(name or "slow_boom", .67, s)
            b.put(x, t, lev, 0, name or kind, cls, False, kind)
            if kind == "hit" and k > .9:
                b.put(sfx.one("ring_out", s), next((h for h in b.blind if t < h < t + 6), t + 1.2), sfx.LEVEL["ring_out"], 0, "ring_out", "drone", False)
        elif kind == "react":
            b.put(sfx.one(name or "react_low", s), t, sfx.LEVEL[name or "react_low"], 0, name or "react_low", "act", False)
        elif kind == "gasp":
            b.add("gasp", t, s, side * .5, 0, **({"who": q["voice"]} if q.get("voice") else {}))
        elif kind == "drone":
            b.put(_long(sfx_catalog.cluster_drone(np.random.default_rng(s), 1000 * max(2, dur)), "drone", -14), t, -14, 0, "cluster_drone", "drone", True)
        elif kind == "stalk":
            stalk = stalk + 1 if t - last < 5 else 0
            last = t
            b.put(sfx.one("stalk_hit", s, step=stalk), t, sfx.LEVEL["stalk_hit"] - 3 + min(stalk, 5), 0, "stalk_hit", "act")
        elif kind == "heartbeat":
            _heart(b, t, dur or 60, q.get("period", (1.8, 1.3)), q.get("pair", .5), s)
        elif kind == "swell":  # the coming hit backwards, joined to it
            to = next((h.get("name") or "slow_boom" for h in hits if abs(h["t"] - t - dur) < .05), "slow_boom")
            x = sfx.one("rev_swell", s, of=to if to in HITS and to != "rev_swell" else "slow_boom", ms=1000 * max(.4, dur))
            b.put(x, t + dur - len(x) / SR, sfx.LEVEL["rev_swell"], 0, "rev_swell", "rise", False)
        elif kind == "breath":
            b.add("sigh", t + .2, s, side * .5)
        elif kind == "emote":
            sound = EMOTES[name]
            if sound == "emote_pop" and k > .5 and q.get("beat") and alerts < 4:
                sound, alerts = "emote_alert", alerts + 1
            if not q.get("beat"):  # of the signs that only comment, every second one is silent (R13)
                plain += 1
                sound = sound if plain % 2 else None
            if sound:
                b.add(sound, t, s, side * .5)
        elif kind == "steps":
            floor = q.get("floor") or next((sfx_places.OF_PLACE[p][1] for a, p in reversed(list(place)) if a <= t + .01 and p in sfx_places.OF_PLACE), "concrete")
            what, rate, r, at = "step_" + sfx_places.FLOORS[floor], float(np.clip(q.get("rate") or 1.8, .8, 3.4)), np.random.default_rng(s), t
            run, j, more = rate > 2.5, 0, float(np.clip(20 * np.log10(max(k, .05) / .5), -8, 3))
            while at < t + dur - .1:
                b.add(what, at, s + 1000 + j, side + .06 * (-1) ** j, more + 4 * run + r.uniform(-2, 1) - (j % 2))
                if run and j % 4 == 3:
                    b.add("breath_pant", at + .05, s + j, side, -2, n=1)
                at, j = at + r.uniform(.93, 1.07) / rate, j + 1
        else:
            b.add(kind, t, s, side, float(np.clip(20 * np.log10(max(k, .05) / .67), -6, 3)))


def mix(video, script, paras, voice, spans, cues, base, events=None, report=None):
    """Stereo float32 (n, 2) on the timeline of the narration, without intro and outro.
    events: [{t, kind, ...}] of the film in seconds of the narration (render.py). report: a list that gets what was placed and how it measures (see gate)."""
    n = len(voice)
    rng = np.random.default_rng(zlib.crc32(os.path.basename(os.path.abspath(video)).encode()))
    rows, seed, events = [(*q, read(q[2])) for q in load(video)], _seed(video, "film"), list(events or [])
    voice, end = voice.astype(np.float32).copy(), n / SR
    starts = [a for a, _ in spans]
    last = [max([c[1] for c in cues if a - 0.01 <= c[0] < b] or [b]) for a, b in spans]
    kinds, chap = turns(script), [p for p, _ in script_txt.chapters(script)] or [1]
    b = Board(n, voice)
    film_hits = [q["t"] for q in events if q["kind"] in ("hit", "reveal")]

    def near(t, d=6):
        return any(abs(t - h) < d for h in film_hits)

    # the sleep half: after the last great scare, or after minute 35 (part 4, point 5)
    great = [q["t"] for q in events if q["kind"] == "hit" and q.get("k", 0) > .9]
    b.sleep = max(great) + 60 if great else 35 * 60
    b.curve(b.music, [(0, 1), (max(0, min(b.sleep, end)), 1), (min(b.sleep + 30, end + 31), db(-2))])

    # turns of the story: a hole and the two hits (first, middle and last reversal), a low tone at the others (R6, R7)
    back = [p for p, kind in sorted(kinds.items()) if kind == "반전" and 2 < p <= len(spans) and not any(x[0] == p for x in _beats(script))]
    mark = {back[0], back[len(back) // 2], back[-1]} if back else set()
    fears = 0
    for p, kind in sorted(kinds.items()):
        if not 2 < p <= len(spans):
            continue
        a, e, quiet = starts[p - 1], last[p - 1], last[p - 2]
        if kind == "반전" and p in back and not near(a):
            b.curve(b.music, [(quiet - 8, 1), (quiet - .2, 1.35), (quiet + 1, 1)])
            b.hole(quiet + .05, quiet + .5, 2)
            name = "two_hit" if p in mark else "react_low"
            b.put(sfx.one(name, seed + p), quiet + .5, sfx.LEVEL[name], 0, name, "act", False, "turn")
        elif kind == "위험":
            b.curve(b.music, [(a - 2, 1.0), (a + 2, 1.25), (e, 1.25), (e + 5, 1.0)])
            if fears < 2 and not any(q["kind"] in ("heartbeat", "hit") and a - 20 < q["t"] < a + 90 for q in events) and not any(q["do"] == "heart" for *_, q in rows):
                fears += 1
                _heart(b, a + 1.5, min(70, max(25, e - a + 20)), (1.8, 1.4), .5, seed + p)
        elif kind == "상실":
            b.curve(b.music, [(a - 2, 1.0), (a + 1, 0.6), (e, 0.6), (e + 4, 1.0)])

    # sound.txt: first what makes silence, then what is heard
    left = right = None
    room_at, later = [], []
    for i, (par, words, act, q) in enumerate(rows):
        do = q["do"]
        if do == "room":
            room_at.append((starts[par - 1], q["name"]))
        elif do in ("pause", "hole"):
            s, _ = _find(cues, spans, par, words)
            before = max([c[1] for c in cues if c[1] <= s + 0.01] or [0])
            if do == "hole":
                b.hole(before + .05, s - .05, 1)
            else:
                b.curve(b.music, [(before - 0.5, 1.0), (before + 0.05, 0.16), (s - 0.05, 0.16), (s + 1.5, 1.0)])
        elif do == "voice":
            s, e = _find(cues, spans, par, words)
            j = next(k for k, c in enumerate(cues) if c[1] > s + 0.001)
            while j and cues[j][0] > starts[par - 1] + 0.01 and not re.search(r"[.!?]$", cues[j - 1][2]):
                j -= 1
            s = cues[j][0]
            e = min([c[1] for c in cues if c[1] >= e - 0.01 and re.search(r"[.!?]$", c[2])] or [e])
            i_idx, j_idx = max(0, int((s - 0.02) * SR)), min(n, int((e + 0.05) * SR))
            whole = " ".join(c[2] for c in cues if s - 0.01 <= c[0] < e)
            said = re.search(r"\b(?:said|says|announced|repeated|radioed|crackled|whispered|replied)\b[:,]?\s+", whole)
            if said and said.end() < 0.65 * len(whole):
                i_idx = max(0, int((s + (e - s) * said.end() / len(whole)) * SR))
            voice[i_idx:j_idx] = process_voice(voice[i_idx:j_idx], q["mode"], rng)
            if q["mode"] in ("phone", "tape"):  # a call or a tape has a floor of its own (R22)
                b.curve(b.music, [(s - .6, 1), (s, .3), (e, .3), (e + 2, 1)])
        elif do == "open":
            later.append((.15, i, q))
        elif do != "bed":
            s, e = _find(cues, spans, par, words)
            if do in ("scare", "heart") or q.get("alone"):
                e = min([c[1] for c in cues if c[1] >= e - 0.01 and re.search(r"[.!?]$", c[2])] or [e])
            if do == "scare":
                e += HOLE[q["strength"]] + .05
                b.hole(e - HOLE[q["strength"]], e, q["strength"])
                if q["strength"] == 3:
                    b.scares.append(e)
            elif do == "sound":
                shown = any(h["kind"] in ("hit", "reveal") and h.get("p") == par and h.get("name") == q["names"][0][0] for h in events)
                if shown:
                    continue  # the film has this one, on its own frame
                if q["alone"]:
                    lead = _lead(q["names"])
                    if lead > .3:
                        b.hole(e + .04, e + lead, 1)
                    e += lead
                else:
                    e += .08  # in the breath after the noun (R17)
            later.append((e, i, q))
    film_events(b, events, seed, [(q["t"], q["name"]) for q in events if q["kind"] == "loop" and q.get("name") in sfx_places.OF_PLACE])
    for at, i, q in later:
        s = _seed(video, i)
        if q["do"] == "heart":
            _heart(b, at, q["seconds"], (1.8, 1.3), .5, s)
        elif q["do"] == "open":
            b.put(sfx.one(q["name"], s), at, min(sfx.LEVEL[q["name"]], 1), 0, q["name"], sfx.KIND[q["name"]], False, "open")
        elif q["do"] == "scare":
            k = q["strength"] / 3
            x, lev, cls = _hit(q["name"], k, s)
            b.put(x, at, lev, 0, q["name"], cls, False, "turn" if q.get("act") else "hit")
            if not q.get("act"):
                b.put(sfx.one("react_low", s), at + 1.1, sfx.LEVEL["react_low"] - 2, 0, "react_low", "act", False) if k > .5 else b.add("gasp", at + .15, s)
        else:
            names = q["names"]
            x, side = render_effect(names, q["alone"], s), q["side"]
            if side is None:
                side = 0 if q["alone"] else float(rng.uniform(-0.3, 0.3))
            b.put(x, at, 20 * np.log10(max(q["mult"], .05)), side, "+".join(w for w, _ in names), sfx.KIND[names[0][0]], not q["alone"], "alone" if q["alone"] else "")
            if b.log and b.log[-1]["t"] == round(at, 3):  # (the sounds of a line carry their levels already)
                b.log[-1]["lev"] = round(b.log[-1]["lev"] + _level(names[0][0], q["alone"]), 1)
            if names[0][0] == "ears":
                t_arr = np.arange(n) / SR
                dull = np.clip(np.minimum((t_arr - at) / 0.3, (at + 8 - t_arr) / 3.5), 0, 1).astype(np.float32)
                low = sosfiltfilt(butter(3, 420, "low", fs=SR, output="sos"), voice).astype(np.float32) * 0.55
                one = voice * (1 - dull) + low * dull
                left, right = (one, voice.copy()) if side <= 0 else (voice.copy(), one)
                b.curve(b.music, [(at, 1.0), (at + 0.1, 0.35), (at + 4.5, 0.55), (at + 8.0, 1.0)])

    def slide(curve, x, y):
        return np.interp(np.arange(x, y) / SR, b.t, curve).astype(np.float32)[:, None]

    # music: 12 dB under the middle of the voice, 3 dB less while it speaks (150 ms down, 700 ms up), a little room for it at 1 to 3 kHz
    duck, g = np.empty(len(b.t), np.float32), 1.0
    for i, on in enumerate(b.speaks):
        want = .708 if on else 1.0
        g += (want - g) * (.0645 if want < g else .0142)
        duck[i] = g
    b.music *= duck * 1.19
    beds = {p: q["name"] for p, _, _, q in rows if q["do"] == "bed"}
    if not beds:
        rest = [x for x in bgm.NAMES if x != base]
        rng.shuffle(rest)
        beds = {p: base if i in (0, len(chap) - 1) or i % 3 == 0 or not rest else rest.pop() for i, p in enumerate(chap)}
    beds.setdefault(1, base)
    order, dip = sorted(beds), butter(1, [1000, 3000], "band", fs=SR, output="sos")
    for i, p in enumerate(order):
        a = 0 if p == 1 else starts[p - 1] - 2.5
        e = end if i == len(order) - 1 else starts[order[i + 1] - 1] + 2.5
        x, y = int(max(0, a) * SR), min(n, int(e * SR))
        if y - x < SR * 8:
            continue
        loop = bgm.make(beds[p], y - x + 7 * SR) * (db(b.v50 + MUSIC) / .025)
        loop = (loop - .29 * sosfilt(dip, loop)).astype(np.float32)
        fade = np.minimum(1, np.minimum(np.arange(y - x), np.arange(y - x)[::-1]) / (5 * SR)).astype(np.float32) ** 0.5
        b.out[x:y] += np.stack([loop[:y - x], loop[7 * SR:]], 1) * fade[:, None] * slide(b.music, x, y)

    # the place: 18 dB under the middle of the voice, always there (R20, R22)
    loops = [(q["t"], q["t"] + (q.get("dur") or end), room_of(q["name"]), bool(q.get("who"))) for q in events if q["kind"] == "loop"]
    if not room_at:
        room_at = [(t, name) for t, _, name, thing in loops if not thing]
    room_at = [x for i, x in enumerate(sorted(room_at)) if i == 0 or x[1] != sorted(room_at)[i - 1][1]]
    parts = [(t, room_at[i + 1][0] if i + 1 < len(room_at) else end, name, 0) for i, (t, name) in enumerate(room_at)] + [(t, e, name, -2) for t, e, name, thing in loops if thing]
    for i, (t, e, name, more) in enumerate(parts):
        x, y = int(max(0, t - 1) * SR), min(n, int((e + 1) * SR))
        if name == "none" or y - x < SR:
            continue
        loop = sfx.bed(name, y - x, seed + i) * db(b.v50 + ROOM + more)
        fade = np.minimum(1, np.minimum(np.arange(y - x), np.arange(y - x)[::-1]) / (2 * SR)).astype(np.float32)
        b.out[x:y] += loop * fade[:, None] * slide(b.room, x, y)

    b.out[:, 0] += voice if left is None else left
    b.out[:, 1] += voice if right is None else right
    _ceiling(b.out, db(b.v90 - sfx.V90 - 2.5))
    found = gate(b)
    for line in found:
        print("[sound] " + line, flush=True)
    if report is not None:
        report += [{"v50": b.v50, "v90": b.v90}, *b.log, *({"problem": x} for x in found)]
    return b.out


def _ceiling(x, top):
    """no sample over `top`: the gain goes down 3 ms before the peak and comes back in 20 ms"""
    k = SR // 1000
    m = len(x) // k + 1
    peak = np.pad(np.abs(x).max(1), (0, m * k - len(x))).reshape(m, k).max(1)
    if peak.max() <= top:
        return
    need = minimum_filter1d(np.minimum(1, top / (peak + 1e-9)), 23)
    need = np.minimum(uniform_filter1d(need, 9), minimum_filter1d(np.minimum(1, top / (peak + 1e-9)), 3))
    for i in range(0, len(x), SR * 60):
        j = min(len(x), i + SR * 60)
        x[i:j] *= np.interp(np.arange(i, j) / k - .5, np.arange(m), need).astype(np.float32)[:, None]


def gate(b):
    """What the finished mix breaks of the mixing table (part 4, point 8). Writes step, jump and peak of every hit into the log."""
    bad, last = [], -1e9
    for q in sorted(b.log, key=lambda q: q["t"]):
        if q["kind"] not in ("scare", "act", "jolt") or q.get("note") not in ("hit", "reveal", "turn", "alone"):
            continue
        i = int(q["t"] * SR)
        now, before = b.out[i:i + SR // 2], b.out[max(0, i - int(.213 * SR)):i]
        if len(now) < 1000 or len(before) < 1000:
            continue
        q["step"], q["peak"] = round(float(sfx.loudest(now)) - b.v90, 1), round(float(sfx.true_peak(now)) - b.v90 + sfx.V90, 1)
        q["jump"] = round(float(sfx.loudest(now)) - float(sfx.steps_db(before).mean()), 1)
        if q["kind"] == "scare" and q["jump"] < 24 and q["note"] == "hit":
            bad.append(f"{q['t']:.1f} s: {q['name']} jumps {q['jump']} dB, a scare needs 24" + (" (the voice speaks into it: no pause there)" if b.spoken(q["t"] - .3, q["t"] + .3) > .1 else ""))
        if q["peak"] > -2:
            bad.append(f"{q['t']:.1f} s: {q['name']} peaks at {q['peak']} dBTP")
        if q["kind"] == "scare" and q["t"] - last < 60:
            bad.append(f"{q['t']:.1f} s: a second scare {q['t'] - last:.0f} s after the first (60 s at least)")
        last = q["t"] if q["kind"] == "scare" else last
    for _, _, hit in b.holes:
        if hit not in b.blind and b.spoken(hit - .25, hit - .02) > .2:
            bad.append(f"{hit:.1f} s: the voice speaks into the hole before the hit (R10)")
    acts = [q for q in b.log if q["name"] == "two_hit"]
    if len(acts) > 4:
        bad.append(f"two_hit is heard {len(acts)} times, 4 at most (R7)")
    return bad


def candidates(paras):
    """Places where the words may be worth a restrained effect; choose sparingly (12-22 per 40 min video)."""
    pat = re.compile(
        r"\b(knock\w*|door|gate|hatch|lock\w*|bolt\w*|latch|slam\w*|bang\w*|thud\w*|footstep\w*|steps|boots|"
        r"rain\w*|thunder\w*|wind|bell\w*|chime\w*|siren\w*|alarm\w*|drip\w*|splash\w*|shot|fired|scream\w*|"
        r"crack\w*|static|whisper\w*|hum\w*|engine\w*|recording|loudspeaker|speaker|intercom|radio|tape|telephone|phone|"
        r"click\w*|switch\w*|heart|breath\w*|rumbl\w*|boom\w*|horn|water|train|lift|elevator|organ|ears?)\b",
        re.I,
    )
    for n, p in enumerate(paras, 1):
        hits, last = [], -99
        for m in pat.finditer(p):
            if m.start() - last > 45:
                hits.append(p[max(0, m.start() - 38):m.end() + 34].strip())
                last = m.start()
        if hits:
            print(n, "~ " + " ~ ".join(hits))


if __name__ == "__main__":
    import sys
    text = script_txt.read(script_txt.for_video(sys.argv[1]))
    ps = script_txt.paragraphs(text)
    if "--find" in sys.argv:
        print("chapters", script_txt.chapters(text), "\nturns", " ".join(f"{p}{k}" for p, k in turns(text).items() if k in ("반전", "위험", "상실")))
        candidates(ps)
    else:
        import say
        check(sys.argv[1], ps)
        pauses(sys.argv[1], text, ps, say.sentences)
        print("OK", len(load(sys.argv[1])), "cues")
