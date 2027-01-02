#!/usr/bin/env python3
"""10 original horror beds for Miya's Exit Interview, synthesized here (no samples, no third-party audio).
usage: bgm.py <out dir> [--seconds 30]   -> previews. render.py imports make()/pick()."""
import argparse
import os

import numpy as np

SR = 24000
LOOP = 96  # seconds; each bed is one seamless loop, tiled to the video length


def _t(n):
    return np.arange(n) / SR


def _noise(rng, n, lo, hi):
    """Band-limited noise (FFT filter, so it loops cleanly)."""
    f = np.fft.rfftfreq(n, 1 / SR)
    s = np.fft.rfft(rng.standard_normal(n))
    s *= (1 / (1 + (lo / (f + 1e-9)) ** 4)) * (1 / (1 + (f / hi) ** 4))
    x = np.fft.irfft(s, n)
    return x / (np.abs(x).max() + 1e-9)


def _sine(n, freq):
    """Sine snapped to a whole number of cycles per loop."""
    return np.sin(2 * np.pi * round(freq * n / SR) * np.arange(n) / n)


def _lfo(n, period, phase=0.0):
    return 0.5 + 0.5 * np.sin(2 * np.pi * (max(1, round(n / SR / period)) * np.arange(n) / n + phase))


def _add(x, at, sig):
    """Add an event at time `at`, wrapping around the loop end."""
    i = (int(at * SR) + np.arange(len(sig))) % len(x)
    np.add.at(x, i, sig)


def _ping(freq, dur, decay, partials=((1, 1.0),)):
    t = _t(int(dur * SR))
    s = sum(a * np.sin(2 * np.pi * freq * m * t) for m, a in partials)
    return s * np.exp(-t / decay) * np.minimum(1, t / 0.02)


def drone(n, rng):
    return _sine(n, 49) + 0.8 * _sine(n, 52) + 0.4 * _sine(n, 98.5) * _lfo(n, 19) + 0.6 * _noise(rng, n, 30, 200)


def _voice(n, rng, x):
    """one tone at 150 to 400 Hz, 8 dB under the bass x that it is laid on: a phone plays nothing of the rest"""
    y = sum(a * _sine(n, f) * (.35 + .65 * _lfo(n, p, q)) for f, a, p, q in ((174.6, 1, 23, 0), (207.7, .6, 31, .4), (261.6, .4, 37, .7))) + .3 * _noise(rng, n, 180, 380) * _lfo(n, 17)
    return x + y * 10 ** (-8 / 20) * np.sqrt(np.mean(x ** 2) / (np.mean(y ** 2) + 1e-12))


def heartbeat(n, rng):
    x = _voice(n, rng, 0.5 * _sine(n, 46) + 0.4 * _noise(rng, n, 30, 150))
    beat = _ping(52, 0.5, 0.09) + 0.3 * _ping(235, 0.5, 0.05)
    for at in np.arange(0, LOOP, 1.6):
        _add(x, at, 1.6 * beat)
        _add(x, at + 0.34, 1.0 * beat)
    return x


def vents(n, rng):
    wind = _noise(rng, n, 180, 700) * (0.25 + 0.75 * _lfo(n, 13) * _lfo(n, 31, 0.3))
    howl = _noise(rng, n, 420, 480) * _lfo(n, 24, 0.6) ** 3
    return 1.4 * wind + 0.9 * howl + 0.4 * _sine(n, 61)


def music_box(n, rng):
    x = 0.35 * _sine(n, 65) + 0.25 * _noise(rng, n, 40, 300)
    notes = [659.3, 622.3, 493.9, 523.3, 440, 415.3]
    at = 2.0
    while at < LOOP:
        f = notes[rng.integers(len(notes))] * (1 + rng.uniform(-0.012, 0.012))
        _add(x, at, 0.45 * _ping(f, 4, 1.1, ((1, 1), (2.76, 0.25))))
        at += rng.uniform(1.4, 4.2)
    return x


def radio(n, rng):
    x = 0.55 * _noise(rng, n, 900, 3200) * (0.2 + 0.8 * _lfo(n, 7) ** 2) * 0.5 + 0.5 * _sine(n, 58)
    x += 0.16 * _sine(n, 1011) * _lfo(n, 11) ** 6 + 0.12 * _sine(n, 743) * _lfo(n, 17, 0.5) ** 6
    for at in np.arange(5, LOOP, 12):
        for k in range(int(rng.integers(3, 6))):
            _add(x, at + 0.55 * k, 0.25 * _ping(620, 0.3, 0.2))
    return x


def cave(n, rng):
    x = 0.6 * _noise(rng, n, 30, 220) + 0.35 * _sine(n, 43)
    at = 1.0
    while at < LOOP:
        f, a = rng.uniform(700, 1500), rng.uniform(0.2, 0.6)
        for k in range(4):  # echo
            _add(x, at + 0.29 * k, a * 0.5 ** k * _ping(f, 0.25, 0.05))
        at += rng.uniform(0.8, 3.5)
    return x


def choir(n, rng):
    x = 0.3 * _noise(rng, n, 200, 900) * _lfo(n, 21)
    for i, f in enumerate([110, 116.5, 164.8, 220, 233.1]):
        for d in (-0.6, 0.0, 0.7):
            x += 0.16 * _sine(n, f + d) * (0.2 + 0.8 * _lfo(n, 16 + 5 * i, i * 0.23))
            x += 0.05 * _sine(n, 3 * f + d) * _lfo(n, 12 + 3 * i, i * 0.41)
    return x


def clock(n, rng):
    x = _voice(n, rng, 0.8 * _sine(n, 55) + 0.5 * _sine(n, 58.3) * _lfo(n, 27) + 0.3 * _noise(rng, n, 40, 250))
    tick = _noise(rng, int(0.03 * SR), 1500, 4500) * np.exp(-_t(int(0.03 * SR)) / 0.006)
    for i in range(LOOP):
        _add(x, i, (0.7 if i % 2 else 0.5) * tick)
    return x


def deep(n, rng):
    x = _voice(n, rng, 0.7 * _noise(rng, n, 25, 120) + 0.4 * _sine(n, 37))
    at = 4.0
    while at < LOOP:
        t = _t(int(7 * SR))
        f = rng.uniform(70, 150) * (1 - 0.35 * t / 7)
        groan = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * np.sin(4 * np.pi * np.cumsum(f) / SR)
        _add(x, at, 0.8 * groan * np.sin(np.pi * t / 7) ** 2)
        at += rng.uniform(10, 17)
    return x


def metal(n, rng):
    x = 0.6 * _sine(n, 51) + 0.4 * _noise(rng, n, 40, 180)
    at = 3.0
    while at < LOOP:
        swell = _ping(rng.uniform(180, 320), 8, 2.4, ((1, 1), (2.41, 0.6), (3.93, 0.35), (5.2, 0.2)))[::-1]
        _add(x, at, 0.4 * swell)
        at += rng.uniform(11, 19)
    return x


BEDS = [drone, heartbeat, vents, music_box, radio, cave, choir, clock, deep, metal]
NAMES = [f.__name__ for f in BEDS]


def make(name, n):
    """n samples of the bed at about -32 dBFS RMS, with 3 s fades."""
    loop_n = LOOP * SR
    x = BEDS[NAMES.index(name)](loop_n, np.random.default_rng(100 + NAMES.index(name)))
    x = x / (np.sqrt(np.mean(x ** 2)) + 1e-9) * 0.025
    x = np.tanh(x / 0.2) * 0.2  # soft ceiling: no sudden peaks
    out = np.tile(x, n // loop_n + 1)[:n]
    t = _t(n)
    return (out * np.minimum(1, np.minimum(t / 3, (t[-1] - t) / 3))).astype(np.float32)


def pick(video, log_path):
    """Least-used bed, never the previous one; a re-render of the same video keeps its bed."""
    rows = [r.split() for r in open(log_path)] if os.path.exists(log_path) else []
    for v, b in rows:
        if v == video:
            return b
    used = [b for _, b in rows]
    name = min((b for b in NAMES if b != (used[-1] if used else None)), key=lambda b: (used.count(b), NAMES.index(b)))
    with open(log_path, "a") as f:
        f.write(f"{video} {name}\n")
    return name


if __name__ == "__main__":
    import soundfile as sf
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--seconds", type=int, default=30)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    for i, name in enumerate(NAMES, 1):
        # previews are louder than in the mix so they can be judged on their own
        sf.write(os.path.join(a.out, f"{i:02d}_{name}.wav"), np.clip(make(name, a.seconds * SR) * 3, -1, 1), SR)
