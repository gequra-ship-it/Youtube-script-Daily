#!/usr/bin/env python3
"""All sounds of Miya's Exit Interview by name, synthesized here (zero third-party samples).
usage: sfx.py <out dir> [name ...]   -> previews. tools/soundscape.py places and mixes them.

SHOTS   one-shots: the 102 effects of sfx_catalog.py (rules and levels: docs/guideline/09-audio.md), what the pictures ask for by
        name, and the older ones below that the catalogue has nothing for. SAME: older names that are now one of the catalogue.
ROOMS   ten older loops below and the twelve place beds of sfx_places.py
one()   gives a sound whose loudest 21 ms step is 0 dB. How loud it is heard is LEVEL[name], in dB against the V90 of the voice (soundscape.py):
        never a fixed gain, never the peak (a bang has 11 dB between the two, a hum 3).
Spoken radio/tape/intercom/phone audio is made from the voice itself in soundscape.py, not by laying noise over it.
"""
import functools
import os
import sys
import zlib

import numpy as np
from scipy.signal import butter, fftconvolve, resample_poly, sosfilt, sosfiltfilt

import sfx_catalog
import sfx_places

SR = 24000


def _t(d):
    return np.arange(int(d * SR)) / SR


def noise(rng, d, lo, hi):
    n = max(64, int(d * SR))
    f = np.fft.rfftfreq(n, 1 / SR)
    s = np.fft.rfft(rng.standard_normal(n)) / (1 + (lo / (f + 1e-9)) ** 4) / (1 + (f / hi) ** 4)
    x = np.fft.irfft(s, n)
    return x / (np.abs(x).max() + 1e-9)


def _lp(x, cutoff=3600, order=3):
    if len(x) < 32:
        return x
    sos = butter(order, min(cutoff, SR * 0.45), "low", fs=SR, output="sos")
    return sosfiltfilt(sos, x)


def modes(d, rows):
    """Struck resonant body: rows of (Hz, amplitude, decay seconds)."""
    t = _t(d)
    return sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / q) for f, a, q in rows)


def room(x, rng, size=1.2, wet=0.32, cutoff=3200):
    """Warm air-absorbed impulse response with subtle early reflections."""
    n_ir = int(size * 1.8 * SR)
    t_ir = np.arange(n_ir) / SR
    ir = noise(rng, size * 1.8, 90, cutoff) * np.exp(-t_ir / (size / 2.8))
    # Subtle early stone/wall reflections
    for delay, amp in ((0.017, 0.35), (0.031, 0.22), (0.053, 0.14)):
        idx = int(delay * SR)
        if idx < n_ir:
            ir[idx] += amp * (1 if rng.random() > 0.5 else -1)
    y = fftconvolve(x, ir / (np.sqrt((ir ** 2).sum()) + 1e-9))
    y[:len(x)] = y[:len(x)] * wet + x
    y[len(x):] *= wet
    return _lp(y, cutoff + 800, order=2)


def lay(d, *events):
    out = np.zeros(int(d * SR) + SR * 2)
    for at, x in events:
        i = max(0, int(at * SR))
        x = x[:len(out) - i]
        out[i:i + len(x)] += x
    return out


def env(x, a, r):
    n = len(x)
    t = np.arange(n) / SR
    return x * np.minimum(1, t / max(a, 1e-4)) * np.minimum(1, (n / SR - t) / max(r, 1e-4))


# One-shots (organic, dark-room friendly, warm low-pass rolloff) ---------


def knock_stone(r):  # deep subterranean bedrock knock (never hollow/beepy)
    body = modes(.75, ((48, 1.0, .12), (86, .75, .085), (148, .35, .045), (290, .12, .02)))
    grit = .32 * noise(r, .75, 110, 950) * np.exp(-_t(.75) / .018)
    near = .5 * modes(.75, ((262, 1.0, .05), (540, .4, .025))) + .45 * noise(r, .75, 900, 5000) * np.exp(-_t(.75) / .006)  # (a phone plays nothing below 150 Hz)
    x = room(_lp(body * r.uniform(.8, 1) + grit, 1250), r, 2.2, .45, 1400)
    x[:len(near)] += near * r.uniform(.8, 1.2)
    return x


def metal(r):  # damped iron pipe / rail clank (no piercing ring)
    body = modes(2.2, ((156, 1.0, .55), (362, .6, .35), (690, .32, .20), (1120, .14, .10)))
    hit = .3 * noise(r, 2.2, 450, 3000) * np.exp(-_t(2.2) / .008)
    return room(_lp(body + hit, 2600), r, 2.0, .38, 2400)


def gravel(r):
    ev = [(i * .56, env(noise(r, .28, 650, 3200), .04, .16) * r.uniform(.45, .85)) for i in range(5)]
    return _lp(lay(2.8, *ev), 3000)


def splash(r):
    x = noise(r, 1.4, 240, 3200) * np.exp(-_t(1.4) / .28) + .55 * noise(r, 1.4, 55, 320) * np.exp(-_t(1.4) / .14)
    b = [(r.uniform(.18, .95), .18 * modes(.10, ((r.uniform(420, 980), 1, .024),))) for _ in range(10)]
    return room(lay(1.6, (0, x), *b), r, 1.0, .28, 2800)


def bell(r):
    f = 262
    return room(modes(4.8, ((f / 2, .5, 2.2), (f, 1.0, 1.6), (f * 1.19, .5, 1.1), (f * 1.5, .32, .85), (f * 2, .42, .7))), r, 2.6, .35, 2600)


def small_bell(r):
    return room(lay(1.5, *[(i * .14, .55 * modes(1.1, ((1660, 1.0, .24), (2640, .4, .14)))) for i in range(3)]), r, 1.1, .3, 3200)


def click(r):  # crisp mechanical switch / shutter
    c = noise(r, .06, 1100, 4800) * np.exp(-_t(.06) / .0045) + modes(.06, ((1250, .45, .007),))
    return lay(.25, (0, c), (.085, .65 * c))


def static(r):  # brief muted radio squelch tail (0.45s; for spoken radio lines use '| radio' DSP!)
    t = _t(.45)
    x = noise(r, .45, 500, 2600) * np.exp(-t / .16)
    pop = noise(r, .02, 800, 3200) * np.exp(-_t(.02) / .004)
    return _lp(lay(.5, (0, pop * .7), (.015, env(x, .01, .2) * .45)), 2600)


def beeps(r):  # muted telemetry instrument tones
    t = _t(.14)
    return room(lay(1.3, *[(i * .42, .4 * env(np.sin(2 * np.pi * 880 * t), .012, .025)) for i in range(3)]), r, .7, .2, 2200)


def siren(r):  # distant muffled facility klaxon
    t = _t(4.8)
    f = 280 + 150 * np.sin(np.pi * t / 4.8) ** .7
    p = 2 * np.pi * np.cumsum(f) / SR
    return room(_lp(env(np.sin(p) + .3 * np.sin(2 * p), 1.1, 1.8) * .35, 1500), r, 3.2, .65, 1600)


def horn(r):  # low distant brass / foghorn
    t = _t(2.6)
    x = sum(a * np.sin(2 * np.pi * f * t + .2 * np.sin(2 * np.pi * 4.5 * t)) for f, a in ((78, 1.0), (116, .75), (156, .48), (234, .25)))
    return room(_lp(env(np.tanh(x * .85), .22, .85), 1400), r, 3.2, .55, 1600)


def thunder(r):
    t = _t(4.8)
    x = noise(r, 4.8, 22, 145) * np.exp(-t / 1.6) * (.6 + .4 * np.abs(noise(r, 4.8, .5, 4.5)))
    return _lp(x + lay(2.8, (0, .25 * noise(r, .8, 160, 1400) * np.exp(-_t(.8) / .14)))[:len(x)], 1200)


def crack(r):  # stone/timber stress fracture
    ev = [(r.uniform(0, .65) if i else 0, r.uniform(.3, .95) * noise(r, .18, 420, 3600) * np.exp(-_t(.18) / r.uniform(.005, .022))) for i in range(8)]
    return room(lay(.95, *ev, (0, modes(.45, ((78, .85, .08), (148, .35, .05))))), r, 1.5, .38, 2600)


def rumble(r):
    return _lp(env(noise(r, 4.2, 22, 85), 1.0, 1.7), 160)


def paper(r):
    x = noise(r, .68, 1100, 4800) * (.18 + np.abs(noise(r, .68, 2, 18)))
    return _lp(env(x, .08, .28) * .75, 4200)


def keys(r):
    ev = [(x, r.uniform(.5, .85) * (noise(r, .09, 750, 4200) * np.exp(-_t(.09) / .008) + modes(.09, ((380, .45, .014),)))) for x in np.cumsum(r.uniform(.11, .23, 8))]
    return room(lay(2.0, *ev), r, .5, .18, 3400)


def match(r):
    return _lp(lay(1.4, (0, noise(r, .3, 950, 4800) * np.exp(-_t(.3) / .07)), (.18, env(noise(r, 1.0, 420, 2800), .15, .7) * .4)), 3800)


def breath(r):
    a, b = (env(noise(r, d, lo, hi), .35, .5) for d, lo, hi in ((.95, 420, 2100), (1.3, 280, 1500)))
    return _lp(lay(2.6, (0, .55 * a), (1.2, .75 * b)), 2200)


def whisper(r):
    x = noise(r, 2.2, 850, 3400) * np.clip(np.abs(noise(r, 2.2, 2, 6.5)) * 1.5, 0, 1) ** 1.6
    return room(env(x, .25, .65), r, 2.0, .65, 2600)


def hum_voice(r):
    ev = []
    for i, f in enumerate((196, 233.1, 185)):
        t = _t(1.1)
        p = 2 * np.pi * f * t + .2 * np.sin(2 * np.pi * 5.0 * t)
        ev.append((i * 1.0, env(np.sin(p) + .3 * np.sin(2 * p), .22, .38)))
    return room(_lp(lay(3.2, *ev), 1600), r, 3.2, .85, 1800)


def howl(r):
    t = _t(3.2)
    f = 260 + 135 * np.sin(np.pi * np.minimum(t / 2.1, 1) * .5) - 75 * np.maximum(0, t - 2.2)
    p = 2 * np.pi * np.cumsum(f + 4 * np.sin(2 * np.pi * 4.5 * t)) / SR
    return room(_lp(env(np.sin(p) + .25 * np.sin(2 * p), .55, 1.0), 1600), r, 3.6, 1.1, 1600)


def crow(r):
    def caw():
        t = _t(.32)
        p = 2 * np.pi * np.cumsum(580 - 220 * t) / SR
        return _lp(env(np.tanh(2.4 * np.sin(p) * (1 + .65 * np.sin(2 * np.pi * 66 * t))), .035, .12), 2400)
    return room(lay(1.5, (0, caw()), (.48, .82 * caw())), r, 2.4, .65, 2200)


def engine(r):
    t = _t(3.0)
    f = 24 + 14 * np.minimum(t / 1.4, 1)
    p = np.cumsum(f) / SR
    x = np.exp(-((p % 1) * 7)) * 2 - .3
    return _lp(env(np.convolve(x, np.ones(25) / 25, "same") + .3 * noise(r, 3.0, 55, 420), .4, 1.2), 680)


def ears(r):  # subtle tinnitus ring (attenuated so it doesn't hurt headphones)
    t = _t(4.2)
    f = r.uniform(3900, 4400)
    return env((np.sin(2 * np.pi * f * t) + .4 * np.sin(2 * np.pi * (f + 50) * t)) * np.exp(-t / 1.8), .08, 2.0) * .28


def chime(r):  # three calm warm bronze notes (D4-F4-C4)
    return room(_lp(lay(3.6, *[(i * .82, modes(2.6, ((f, 1.0, .85), (f * 2.0, .25, .4), (f * 2.98, .10, .18)))) for i, f in enumerate((293.7, 349.2, 261.6))]), 2400), r, 3.0, .55, 2200)


def organ(r):  # distant deep hydraulic pipe chord
    t = _t(3.8)
    sig = sum(a / k * np.sin(2 * np.pi * f * k * t) for f, a in ((87.3, 1.0), (103.8, .75), (130.8, .65), (174.6, .45)) for k in (1, 2, 3))
    return room(_lp(env(sig, .55, 1.4) * .38, 1300), r, 3.4, .65, 1500)


def wheel_squeak(r):  # one bad wheel of a trolley or a bucket, down a long corridor: a chirp a turn, the other wheels roll under it
    turn, top = r.uniform(.55, .7), r.uniform(2300, 2900)
    ev, at = [], .05
    for i in range(int(r.integers(5, 8))):
        d = r.uniform(.09, .16)
        u = np.linspace(0, 1, len(_t(d)))
        f = top * r.uniform(.95, 1.06) * (1 + .16 * np.sin(np.pi * u) - .05 * u)
        p = 2 * np.pi * np.cumsum(f) / SR
        ev.append((at, r.uniform(.6, 1) * env((np.sin(p) + .35 * np.sin(2.02 * p)) * (.8 + .2 * np.sin(2 * np.pi * 42 * _t(d))), .018, .05)))
        at += turn * r.uniform(.92, 1.08)
    roll = env(noise(r, at, 120, 300), .4, .5) * (.7 + .3 * np.sin(2 * np.pi * _t(at) / turn))[:max(64, int(at * SR))]
    return room(lay(at, (0, .22 * roll), *ev), r, 2.6, .5, 3400)


def brass_can(r):  # a brass can falls into a wire basket: the knock, and the wire that goes on shaking
    hit = modes(1.1, ((310, .8, .10), (740, 1.0, .16), (1650, .6, .09), (2480, .2, .05))) + .7 * noise(r, 1.1, 300, 4200) * np.exp(-_t(1.1) / .012)
    ev, at, k = [(0, hit)], .09, .6
    while at < .75:
        ev.append((at, k * r.uniform(.7, 1.1) * (modes(.2, ((740 * r.uniform(.97, 1.03), .7, .04), (2100 * r.uniform(.9, 1.1), .6, .02))) + .5 * noise(r, .2, 1200, 4600) * np.exp(-_t(.2) / .005))))
        at, k = at + r.uniform(.05, .11), k * .78
    return room(lay(1.2, *ev), r, .9, .22, 4200)


def string_snap(r):  # a string that is loose and then tight: the crack of it, the desk it jerks
    x = noise(r, .5, 1500, 5000) * np.exp(-_t(.5) / .016) + .35 * modes(.5, ((196, 1.0, .09), (392, .5, .05), (590, .3, .04)))
    desk = .8 * modes(.5, ((118, 1.0, .07), (232, .6, .05))) + .3 * noise(r, .5, 250, 1500) * np.exp(-_t(.5) / .02)
    return room(lay(.7, (0, x), (.02, desk)), r, .7, .2, 4600)


OLD = {f.__name__: (f, lev, kind) for lev, kind, fs in (
    (-3, "story", (brass_can, string_snap, knock_stone, metal, splash, bell, siren, horn, crack, howl, organ, chime, crow)),
    (-6, "story", (thunder, rumble, engine, hum_voice, whisper, breath, small_bell, match, wheel_squeak)),
    (-8, "small", (click, static, beeps, ears)),
    (-12, "move", (gravel, paper, keys)),
) for f in fs}
# older name -> the effect of the catalogue that took its place, with what to ask of it
SAME = {"knock": "knock_one", "shot": "gunshot", "boom": "slow_boom", "slam": "door_slam", "lock": "key_lock", "glass": "glass_break", "heart": "heartbeat", "scream": "scream_far", "phone": "phone_bell", "rise": "riser_noise", "window_break": "glass_break",
        "thud_above": "deep_thud", "door_creak": "door_wood_open", "wind_gust": "gust", "footsteps": "steps", "ui_select": "ui_ok", "beep": "scanner_beep", "flicker": "tube_flicker", "lights_out": "breaker_down", "sting": "sting_hit", "notice": "emote_pop", "ask": "emote_q", "step": "step_concrete"}
SHOTS = {**{k: v[0] for k, v in OLD.items()}, **{k: v.make for k, v in sfx_catalog.CATALOG.items()}}
SHOTS.update({k: SHOTS[v] for k, v in SAME.items()})
LEVEL = {**{k: v[1] for k, v in OLD.items()}, **{k: v.lev for k, v in sfx_catalog.CATALOG.items()}}
LEVEL.update({k: LEVEL[v] for k, v in SAME.items()})
KIND = {**{k: v[2] for k, v in OLD.items()}, **{k: v.kind for k, v in sfx_catalog.CATALOG.items()}}
KIND.update({k: KIND[v] for k, v in SAME.items()})
# the mixing table of the study, part 4: the true peak of each class (dBTP when the voice has V90 = -17), and that of the whole file
PEAK = {"scare": -3, "act": -3, "jolt": -4, "screech": -6, "story": -6, "alert": -6, "small": -9, "move": -12, "beat": -9, "drone": -9, "rise": -6}
V90 = -17


# Room ambiences: 40 s loops (warmly filtered so they sit quietly under narration)
def _swell(r, d, lo=.35, hz=6):
    x = np.abs(noise(r, d, 1 / d, 1 / hz))
    return lo + (1 - lo) * x / (x.max() + 1e-9)


def rain(r, d):
    x = .75 * noise(r, d, 500, 3800) * _swell(r, d, .72)
    for at in r.uniform(0, d - 1, int(d * 7)):
        i, s = int(at * SR), r.uniform(.08, .35) * modes(.045, ((r.uniform(1200, 3000), 1, .006),))
        x[i:i + len(s)] += s
    return _lp(x, 3600)


def wind(r, d):
    return _lp(noise(r, d, 95, 520) * _swell(r, d, .2, 7) + .25 * noise(r, d, 320, 440) * _swell(r, d, 0, 9) ** 2, 1200)


def sea(r, d):
    t = _t(d)
    w = .5 + .5 * np.sin(2 * np.pi * round(d / 8) * t / d)
    return _lp(noise(r, d, 80, 720) * (.22 + .78 * w ** 2) + .28 * noise(r, d, 900, 3200) * w ** 5, 2600)


def river(r, d):
    x = .7 * noise(r, d, 180, 1900)
    for at in r.uniform(0, d - 1, int(d * 10)):
        i, s = int(at * SR), r.uniform(.04, .18) * modes(.09, ((r.uniform(320, 880), 1, .024),))
        x[i:i + len(s)] += s
    return _lp(x, 2200)


def cave(r, d):
    x = .55 * noise(r, d, 32, 220)
    for at in np.arange(3, d - 5, 6.5):
        s = sfx_catalog.drip(r)[:int(2.8 * SR)] * r.uniform(.18, .42)
        i = int((at + r.uniform(0, 2)) * SR)
        s = s[:len(x) - i]
        x[i:i + len(s)] += s
    return _lp(x, 2200)


def night(r, d):
    t = _t(d)
    x = .3 * noise(r, d, 90, 420)
    for f, k, a in ((3600, 12, .14), (4100, 16, .10)):
        x += a * np.sin(2 * np.pi * f * t) * np.clip(np.sin(2 * np.pi * k * t), 0, 1) * _swell(r, d, .3)
    return _lp(x, 4200)


def machine(r, d):
    t = _t(d)
    return _lp(sum(a * np.sin(2 * np.pi * f * t) for f, a in ((50, 1), (100, .55), (150, .2))) * .45 + .35 * noise(r, d, 65, 620) * (.85 + .15 * np.sin(2 * np.pi * 1.8 * t)), 900)


def train(r, d):
    x = .8 * noise(r, d, 38, 340)
    k = modes(.16, ((82, 1, .035), (320, .25, .014))) + .25 * noise(r, .16, 220, 1400) * np.exp(-_t(.16) / .016)
    for at in np.arange(0, d - 1, 1.35):
        for o, a in ((0, 1), (.18, .75)):
            i = int((at + o) * SR)
            x[i:i + len(k)] += .85 * a * k
    return _lp(x, 1600)


def fire(r, d):
    x = .35 * noise(r, d, 75, 580) * _swell(r, d, .6)
    for at in r.uniform(0, d - 1, int(d * 6)):
        s = r.uniform(.1, .85) ** 2 * noise(r, .04, 750, 4200) * np.exp(-_t(.04) / .005)
        i = max(0, int(at * SR))
        x[i:i + len(s)] += s
    return _lp(x, 3600)


def hall(r, d):
    t = _t(d)
    x = .55 * noise(r, d, 55, 420) + .18 * np.sin(2 * np.pi * 100 * t)
    for at in np.arange(8, d - 6, 14):
        s = .32 * knock_stone(r)
        i = int((at + r.uniform(0, 4)) * SR)
        x[i:i + len(s)] += s[:len(x) - i]
    return _lp(x, 1400)


LOOPS = {f.__name__: f for f in (rain, wind, sea, river, cave, night, machine, train, fire, hall)}
ROOMS = {**LOOPS, **sfx_places.PLACES}


STEP = 504  # 21 ms: every level in the study is the RMS of such a step


def steps_db(x):
    """RMS in dB of every 21 ms step; stereo = both ears together"""
    x = np.asarray(x, np.float64)
    p = (x ** 2).mean(1) if x.ndim > 1 else x ** 2
    p = np.pad(p, (0, -len(p) % STEP)).reshape(-1, STEP).mean(1)
    return 10 * np.log10(p + 1e-12)


def loudest(x):
    """the loudest 21 ms, wherever they begin, in dB"""
    x = np.asarray(x, np.float64)
    p = np.cumsum(np.r_[np.zeros(STEP), (x ** 2).mean(1) if x.ndim > 1 else x ** 2, np.zeros(STEP)])
    return 10 * np.log10(max((p[STEP:] - p[:-STEP]).max() / STEP, 1e-12))


def kweight(x):
    """as the ear weighs it (ITU-R BS.1770), mono or stereo (n, 2), at 24 kHz"""
    def shelf():
        a, w, q = 10 ** (3.99984385397 / 40), 2 * np.pi * 1681.9744509555319 / SR, .7071752369554193
        al, c, s = np.sin(w) / (2 * q), np.cos(w), 2 * np.sqrt(a) * np.sin(w) / (2 * q)
        b = np.array([a * ((a + 1) + (a - 1) * c + s), -2 * a * ((a - 1) + (a + 1) * c), a * ((a + 1) + (a - 1) * c - s), (a + 1) - (a - 1) * c + s, 2 * ((a - 1) - (a + 1) * c), (a + 1) - (a - 1) * c - s])
        return b / b[3] if al else b
    low = butter(2, 38.1, "high", fs=SR, output="sos")
    return sosfilt(np.vstack([shelf()[None], low]), np.asarray(x, np.float64), axis=0)


def momentary(x, step=.02):
    """LUFS of every 400 ms (the needle of a level meter), one value each `step` s, as if mono went to both ears"""
    y = kweight(x)
    p = (y ** 2).sum(1) if y.ndim > 1 else 2 * y ** 2
    n, k = int(.4 * SR), int(step * SR)
    c = np.cumsum(np.r_[0, p, np.zeros(n)])
    at = np.arange(0, max(1, len(p)), k)
    return -.691 + 10 * np.log10((c[at + n] - c[at]) / n + 1e-12)


def true_peak(x):
    """dBTP: the peak between the samples too (4 x)"""
    x = np.asarray(x, np.float64)
    i = int((np.abs(x).max(1) if x.ndim > 1 else np.abs(x)).argmax())
    near = x[max(0, i - 2000):i + 2000]
    return 20 * np.log10(max(np.abs(resample_poly(near, 4, 1, axis=0)).max(), np.abs(x).max(), 1e-9))


def fit(x, crest):
    """loudest step to 0 dB with the true peak at most `crest` dB over it: the top is bent, not cut (R27)"""
    for _ in range(12):
        x = x / 10 ** (loudest(x) / 20)
        over = true_peak(x) - crest
        if over <= 0.05:
            break
        top = np.abs(x).max() * 10 ** (-min(over, 3) / 20)
        knee = .6 * top
        big = np.abs(x) > knee
        x = np.where(big, np.sign(x) * (knee + (top - knee) * np.tanh((np.abs(x) - knee) / (top - knee))), x)
    return x


@functools.lru_cache(maxsize=96)
def _one(name, seed, how):
    real = SAME.get(name, name)
    x = np.asarray(SHOTS[name](np.random.default_rng([zlib.crc32(real.encode()), seed]), **dict(how)), np.float64)
    x = sosfilt(butter(2, 35, "high", fs=SR, output="sos"), np.concatenate([x, np.zeros((240, *x.shape[1:]))]), axis=0)  # no DC, nothing that only shakes a headphone
    mono = np.abs(x).max(1) if x.ndim > 1 else np.abs(x)
    loud = np.nonzero(mono > mono.max() * .0006)[0]
    x = x[:loud[-1] + 1]
    k = min(len(x) // 3, int(.03 * SR))  # never a cut tail: 30 ms at least
    x[:12] = x[:12] * np.linspace(0, 1, 12).reshape(-1, *([1] * (x.ndim - 1)))  # half a millisecond: an edge, not a click
    x *= np.r_[np.ones(len(x) - k), np.linspace(1, 0, k) ** 2].reshape(-1, *([1] * (x.ndim - 1)))
    x = fit(x, PEAK[KIND[name]] - V90 - LEVEL[name]).astype(np.float32)
    x.setflags(write=False)
    return x


def one(name, seed=0, **how):
    """One take of a one-shot, mono (n,) or stereo (n, 2), loudest step 0 dB. Another seed is another take (R25); `how`: options of its maker."""
    if name not in SHOTS:
        raise KeyError(f"no sound '{name}' (have: {' '.join(sorted(SHOTS))})")
    return _one(name, int(seed), tuple(sorted(how.items())))


def bed(name, n, seed=0):
    """n samples of a place, stereo, RMS 1: what is the same in both ears, and a little that is not (R28)"""
    if name in LOOPS:
        d, f = 40, 3 * SR
        x = LOOPS[name](np.random.default_rng(zlib.crc32(name.encode())), d)
        ramp = np.linspace(0, 1, f)
        loop = x[:-f].copy()
        loop[:f] = loop[:f] * np.sqrt(ramp) + x[-f:] * np.sqrt(1 - ramp)
        loop = (loop - loop.mean()) / (np.sqrt(np.mean(loop ** 2)) + 1e-9)
        long = np.tile(loop, n // len(loop) + 2).astype(np.float32)
        mid, side = long[:n], long[11 * SR:11 * SR + n]
    else:
        mid, side = sfx_places.render(name, np.random.default_rng([zlib.crc32(name.encode()), int(seed)]), n)
    return np.stack([mid + .45 * side, mid - .45 * side], 1)


if __name__ == "__main__":
    import soundfile as sf
    os.makedirs(sys.argv[1], exist_ok=True)
    for name in sys.argv[2:] or [*SHOTS, *ROOMS]:
        if name in SHOTS:
            sf.write(os.path.join(sys.argv[1], f"{name}.wav"), np.clip(one(name) * 10 ** ((V90 + LEVEL[name]) / 20), -1, 1), SR)
        else:
            sf.write(os.path.join(sys.argv[1], f"room_{name}.wav"), np.clip(bed(name, 30 * SR) * .03, -1, 1), SR)
