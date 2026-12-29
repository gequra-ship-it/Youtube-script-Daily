#!/usr/bin/env python3
"""Restrained, organic sound effects and room beds for Miya's Exit Interview (synthesized, zero third-party samples).
usage: sfx.py <out dir>   -> previews. tools/soundscape.py places and mixes them.

Design rules:
  - Warm low-pass air absorption (no harsh digital high-frequency fizz).
  - RMS-aware normalization so sustained sounds never blast louder than short transients.
  - Spoken radio/tape/intercom/phone audio is processed directly on the TTS voice in soundscape.py
    rather than overlaying raw static noise.
"""
import os
import sys
import zlib

import numpy as np
from scipy.signal import butter, fftconvolve, sosfiltfilt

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
def knock(r):  # muted wood knock
    body = modes(.48, ((112, 1.0, .048), (198, .55, .032), (345, .25, .018)))
    tap = .38 * noise(r, .48, 220, 1600) * np.exp(-_t(.48) / .007)
    return room(body + tap, r, .85, .28, 2200)


def knock_stone(r):  # deep subterranean bedrock knock (never hollow/beepy)
    body = modes(.75, ((48, 1.0, .12), (86, .75, .085), (148, .35, .045), (290, .12, .02)))
    grit = .32 * noise(r, .75, 110, 950) * np.exp(-_t(.75) / .018)
    return room(_lp(body + grit, 1250), r, 2.2, .45, 1400)


def door(r):  # damped heavy wooden/iron door creak and soft latch
    t = _t(1.1)
    f = 165 + 48 * np.sin(2 * np.pi * .6 * t) + 12 * np.sin(2 * np.pi * 6.5 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR
    creak = _lp((np.sin(ph) + .45 * np.sin(2 * ph) + .2 * np.sin(3 * ph)) * (.45 + .55 * np.sin(2 * np.pi * 8 * t) ** 2), 1400) * np.sin(np.pi * t / 1.1) * .16
    shut = modes(.65, ((62, 1.0, .10), (124, .55, .06), (250, .22, .025))) + .35 * noise(r, .65, 140, 1200) * np.exp(-_t(.65) / .022)
    return room(lay(2.0, (0, creak), (1.15, shut)), r, 1.2, .35, 2200)


def slam(r):  # distant heavy containment door thud
    body = modes(1.3, ((42, 1.0, .24), (84, .7, .14), (178, .28, .055)))
    air = .5 * noise(r, 1.3, 80, 1400) * np.exp(-_t(1.3) / .04)
    return room(_lp(body + air, 1700), r, 2.2, .45, 1800)


def lock(r):  # brass bolt sliding into seat
    c = lambda f, a: a * (modes(.22, ((f, 1.0, .018), (f * 1.54, .5, .012))) + .35 * noise(r, .22, 900, 3800) * np.exp(-_t(.22) / .005))  # noqa: E731
    return room(lay(.75, (0, c(680, .55)), (.14, c(940, .45)), (.42, c(480, .9))), r, .65, .25, 3200)


def metal(r):  # damped iron pipe / rail clank (no piercing ring)
    body = modes(2.2, ((156, 1.0, .55), (362, .6, .35), (690, .32, .20), (1120, .14, .10)))
    hit = .3 * noise(r, 2.2, 450, 3000) * np.exp(-_t(2.2) / .008)
    return room(_lp(body + hit, 2600), r, 2.0, .38, 2400)


def steps(r, low=82, n=5, gap=.58, bright=1100):
    ev = [
        (i * gap + r.uniform(-.025, .025),
         r.uniform(.65, 1.0) * (modes(.22, ((low, 1.0, .035), (low * 1.9, .35, .022)))
                                + .45 * noise(r, .22, 180, bright) * np.exp(-_t(.22) / .028)))
        for i in range(n)
    ]
    return room(lay(n * gap, *ev), r, 1.1, .32, 1800)


def heavy_steps(r):
    return steps(r, 42, 4, .88, 620)


def gravel(r):
    ev = [(i * .56, env(noise(r, .28, 650, 3200), .04, .16) * r.uniform(.45, .85)) for i in range(5)]
    return _lp(lay(2.8, *ev), 3000)


def drip(r):  # natural cavern water drop (subtle pitch rise + wide dark reverb)
    def one():
        t = _t(.14)
        f = r.uniform(760, 1220) * (1 + 1.1 * t)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .024)
    return room(lay(3.0, *[(x, a * one()) for x, a in ((0, .9), (1.18, .62), (2.45, .75))]), r, 2.6, .55, 2400)


def splash(r):
    x = noise(r, 1.4, 240, 3200) * np.exp(-_t(1.4) / .28) + .55 * noise(r, 1.4, 55, 320) * np.exp(-_t(1.4) / .14)
    b = [(r.uniform(.18, .95), .18 * modes(.10, ((r.uniform(420, 980), 1, .024),))) for _ in range(10)]
    return room(lay(1.6, (0, x), *b), r, 1.0, .28, 2800)


def bell(r):
    f = 262
    return room(modes(4.8, ((f / 2, .5, 2.2), (f, 1.0, 1.6), (f * 1.19, .5, 1.1), (f * 1.5, .32, .85), (f * 2, .42, .7))), r, 2.6, .35, 2600)


def small_bell(r):
    return room(lay(1.5, *[(i * .14, .55 * modes(1.1, ((1660, 1.0, .24), (2640, .4, .14)))) for i in range(3)]), r, 1.1, .3, 3200)


def phone(r):  # muffled distant rotary bell (use 'phone' vocal DSP for speech!)
    t = _t(1.5)
    ring = (np.sin(2 * np.pi * 1120 * t) + .7 * np.sin(2 * np.pi * 1380 * t)) * (.55 + .45 * np.sign(np.sin(2 * np.pi * 19 * t)))
    return room(_lp(env(ring, .02, .28) * .45, 2600), r, .8, .3, 2400)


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


def shot(r):  # distant muffled report in a stone shaft
    return room(_lp(noise(r, .55, 75, 2800) * np.exp(-_t(.55) / .035) + modes(.55, ((62, 1.0, .08),)), 2200), r, 2.5, .5, 1800)


def crack(r):  # stone/timber stress fracture
    ev = [(r.uniform(0, .65) if i else 0, r.uniform(.3, .95) * noise(r, .18, 420, 3600) * np.exp(-_t(.18) / r.uniform(.005, .022))) for i in range(8)]
    return room(lay(.95, *ev, (0, modes(.45, ((78, .85, .08), (148, .35, .05))))), r, 1.5, .38, 2600)


def rumble(r):
    return _lp(env(noise(r, 4.2, 22, 85), 1.0, 1.7), 160)


def glass(r):
    ev = [(r.uniform(0, .45) if i else 0, r.uniform(.2, .75) * modes(.5, ((r.uniform(1900, 4400), 1, r.uniform(.025, .10)),))) for i in range(14)]
    return room(lay(1.0, (0, .6 * noise(r, .25, 1600, 5600) * np.exp(-_t(.25) / .018)), *ev), r, .8, .25, 4200)


def paper(r):
    x = noise(r, .68, 1100, 4800) * (.18 + np.abs(noise(r, .68, 2, 18)))
    return _lp(env(x, .08, .28) * .75, 4200)


def pencil(r):
    return _lp(lay(1.5, *[(i * .20 + r.uniform(0, .05), env(noise(r, .14, 1600, 4600), .02, .05) * r.uniform(.3, .55)) for i in range(7)]), 4200)


def keys(r):
    ev = [(x, r.uniform(.5, .85) * (noise(r, .09, 750, 4200) * np.exp(-_t(.09) / .008) + modes(.09, ((380, .45, .014),)))) for x in np.cumsum(r.uniform(.11, .23, 8))]
    return room(lay(2.0, *ev), r, .5, .18, 3400)


def match(r):
    return _lp(lay(1.4, (0, noise(r, .3, 950, 4800) * np.exp(-_t(.3) / .07)), (.18, env(noise(r, 1.0, 420, 2800), .15, .7) * .4)), 3800)


def heart(r):
    b = modes(.38, ((46, 1.0, .075), (72, .45, .05)))
    return _lp(lay(3.2, *[(i * .95 + o, a * b) for i in range(4) for o, a in ((0, 1.0), (.27, .62))]), 260)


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


def growl(r):
    t = _t(1.9)
    f = 54 + 8 * noise(r, 1.9, 1, 6)
    x = np.tanh(2.2 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * (.6 + .4 * np.sin(2 * np.pi * 24 * t)) + .65 * noise(r, 1.9, 80, 480)
    return _lp(env(x, .5, .7), 620)


def howl(r):
    t = _t(3.2)
    f = 260 + 135 * np.sin(np.pi * np.minimum(t / 2.1, 1) * .5) - 75 * np.maximum(0, t - 2.2)
    p = 2 * np.pi * np.cumsum(f + 4 * np.sin(2 * np.pi * 4.5 * t)) / SR
    return room(_lp(env(np.sin(p) + .25 * np.sin(2 * p), .55, 1.0), 1600), r, 3.6, 1.1, 1600)


def scream(r):  # distant resonant pressure/pipe groan (organic, never a harsh FM siren)
    t = _t(2.2)
    f = 420 + 165 * np.sin(np.pi * t / 2.2) + 28 * noise(r, 2.2, 3, 18)
    p = 2 * np.pi * np.cumsum(f) / SR
    tone = np.tanh((np.sin(p) + .45 * np.sin(1.498 * p) + .25 * np.sin(2.01 * p)) * 1.4)
    steam = .55 * noise(r, 2.2, 550, 2400)
    return room(_lp(env((tone * .65 + steam) * .55, .28, .85), 2200), r, 3.4, .9, 2000)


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
    return env((np.sin(2 * np.pi * 4180 * t) + .4 * np.sin(2 * np.pi * 4230 * t)) * np.exp(-t / 1.8), .08, 2.0) * .28


def boom(r):  # deep soft sub-impact
    t = _t(3.0)
    return room(_lp(np.sin(2 * np.pi * np.cumsum(56 * np.exp(-t / .5) + 31) / SR) * np.exp(-t / .72), 260), r, 2.8, .3, 400)


def rise(r):  # restrained atmospheric swell
    t = _t(2.8)
    return _lp((noise(r, 2.8, 95, 920) * .65 + np.sin(2 * np.pi * np.cumsum(64 + 34 * t ** 2 / 2.8) / SR)) * (t / 2.8) ** 3, 1200)


def chime(r):  # three calm warm bronze notes (D4-F4-C4)
    return room(_lp(lay(3.6, *[(i * .82, modes(2.6, ((f, 1.0, .85), (f * 2.0, .25, .4), (f * 2.98, .10, .18)))) for i, f in enumerate((293.7, 349.2, 261.6))]), 2400), r, 3.0, .55, 2200)


def organ(r):  # distant deep hydraulic pipe chord
    t = _t(3.8)
    sig = sum(a / k * np.sin(2 * np.pi * f * k * t) for f, a in ((87.3, 1.0), (103.8, .75), (130.8, .65), (174.6, .45)) for k in (1, 2, 3))
    return room(_lp(env(sig, .55, 1.4) * .38, 1300), r, 3.4, .65, 1500)


SHOTS = {f.__name__: f for f in (
    knock, knock_stone, door, slam, lock, metal, steps, heavy_steps, gravel, drip, splash,
    bell, small_bell, phone, click, static, beeps, siren, horn, thunder, shot, crack, rumble,
    glass, paper, pencil, keys, match, heart, breath, whisper, hum_voice, growl, howl, scream,
    crow, engine, ears, boom, rise, chime, organ,
)}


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
        s = drip(r)[:int(2.8 * SR)] * r.uniform(.18, .42)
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


ROOMS = {f.__name__: f for f in (rain, wind, sea, river, cave, night, machine, train, fire, hall)}


def _norm(x, peak=0.78, max_rms=0.18):
    """Peak + RMS bounded normalization so sustained cues never overpower short transients."""
    x = x - x.mean()
    mx = float(np.abs(x).max()) + 1e-9
    x = x / mx * peak
    rms = float(np.sqrt(np.mean(x ** 2))) + 1e-9
    if rms > max_rms:
        x = x * (max_rms / rms)
    return x.astype(np.float32)


def one(name, seed=0):
    """Generate one RMS-balanced, warm-filtered one-shot SFX."""
    x = SHOTS[name](np.random.default_rng(zlib.crc32(name.encode()) + seed))
    nz = np.nonzero(np.abs(x) > np.abs(x).max() * .002)[0]
    if len(nz):
        x = x[:nz[-1] + 1].copy()
    k = min(len(x), int(.035 * SR))
    if k > 1:
        x[-k:] *= np.linspace(1, 0, k)
    return _norm(x)


def bed(name, n):
    """n samples of a room bed at RMS 1, looped with a 3 s equal-power crossfade."""
    d, f = 40, 3 * SR
    x = ROOMS[name](np.random.default_rng(zlib.crc32(name.encode())), d)
    ramp = np.linspace(0, 1, f)
    loop = x[:-f].copy()
    loop[:f] = loop[:f] * np.sqrt(ramp) + x[-f:] * np.sqrt(1 - ramp)
    loop = loop - loop.mean()
    return np.tile(loop / (np.sqrt(np.mean(loop ** 2)) + 1e-9), n // len(loop) + 1)[:n].astype(np.float32)


if __name__ == "__main__":
    import soundfile as sf
    os.makedirs(sys.argv[1], exist_ok=True)
    for name in SHOTS:
        sf.write(os.path.join(sys.argv[1], f"{name}.wav"), one(name) * .45, SR)
    for name in ROOMS:
        sf.write(os.path.join(sys.argv[1], f"room_{name}.wav"), np.clip(bed(name, 12 * SR) * .06, -1, 1), SR)
