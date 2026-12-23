#!/usr/bin/env python3
"""Sound effects and room sounds for Miya's Exit Interview, synthesized here (no samples, no third-party audio).
usage: sfx.py <out dir>   -> previews. tools/soundscape.py places them."""
import os
import sys
import zlib

import numpy as np
from scipy.signal import fftconvolve

SR = 24000


def _t(d):
    return np.arange(int(d * SR)) / SR


def noise(rng, d, lo, hi):
    n = int(d * SR)
    f = np.fft.rfftfreq(n, 1 / SR)
    s = np.fft.rfft(rng.standard_normal(n)) / (1 + (lo / (f + 1e-9)) ** 4) / (1 + (f / hi) ** 4)
    x = np.fft.irfft(s, n)
    return x / (np.abs(x).max() + 1e-9)


def modes(d, rows):
    """struck body: rows of (Hz, amplitude, decay seconds)"""
    t = _t(d)
    return sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / q) for f, a, q in rows)


def room(x, rng, size=1.2, wet=0.35):
    n = noise(rng, size * 2, 120, 4200) * np.exp(-_t(size * 2) / (size / 2.6))
    y = fftconvolve(x, n / np.sqrt((n ** 2).sum()))
    y[:len(x)] = y[:len(x)] * wet + x
    y[len(x):] *= wet
    return y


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
    return x * np.minimum(1, t / a) * np.minimum(1, (n / SR - t) / r)


# one shots -------------------------------------------------------------
def knock(r):  # one knock on wood
    return room(modes(.5, ((118, 1, .05), (212, .7, .035), (386, .4, .02), (740, .2, .012))) + .5 * noise(r, .5, 300, 2500) * np.exp(-_t(.5) / .006), r, .8, .3)


def knock_stone(r):
    return room(modes(.6, ((64, 1, .09), (131, .6, .05), (540, .15, .015))) + .35 * noise(r, .6, 200, 1400) * np.exp(-_t(.6) / .012), r, 2.4, .5)


def door(r):  # creak, then it shuts
    t = _t(1.3)
    f = 210 + 90 * np.sin(2 * np.pi * .7 * t) + 25 * np.sin(2 * np.pi * 9 * t)
    saw = 2 * ((np.cumsum(f) / SR) % 1) - 1
    creak = np.convolve(saw * (.4 + .6 * (np.sin(2 * np.pi * 13 * t) > .2)), np.ones(9) / 9, "same") * np.sin(np.pi * t / 1.3) * .22
    shut = modes(.7, ((72, 1, .09), (143, .7, .06), (310, .35, .03))) + .5 * noise(r, .7, 200, 1800) * np.exp(-_t(.7) / .02)
    return room(lay(2.2, (0, creak), (1.35, shut)), r, 1.1, .35)


def slam(r):
    return room(modes(1.2, ((49, 1, .2), (97, .8, .12), (233, .35, .05))) + .7 * noise(r, 1.2, 120, 2600) * np.exp(-_t(1.2) / .035), r, 2.0, .5)


def lock(r):
    c = lambda f, a: a * (modes(.25, ((f, 1, .02), (f * 1.62, .7, .014), (f * 2.41, .4, .01))) + .5 * noise(r, .25, 1500, 7000) * np.exp(-_t(.25) / .004))  # noqa: E731
    return room(lay(.8, (0, c(900, .6)), (.13, c(1250, .5)), (.42, c(620, 1))), r, .6, .25)


def metal(r):  # hit on a pipe or a rail
    return room(modes(3, ((187, 1, .7), (451, .8, .5), (873, .55, .35), (1407, .3, .2), (2110, .18, .1))) + .4 * noise(r, 3, 800, 6000) * np.exp(-_t(3) / .006), r, 2.2, .4)


def steps(r, low=95, n=5, gap=.56, bright=1500):
    ev = [(i * gap + r.uniform(-.02, .02), r.uniform(.7, 1) * (modes(.2, ((low, 1, .03), (low * 2.1, .4, .02))) + .55 * noise(r, .2, 300, bright) * np.exp(-_t(.2) / .025))) for i in range(n)]
    return room(lay(n * gap, *ev), r, 1.0, .3)


def heavy_steps(r):
    return steps(r, 44, 4, .85, 700)


def gravel(r):
    ev = [(i * .55, env(noise(r, .3, 900, 5000), .03, .15) * r.uniform(.5, .9) * (.5 + .5 * (r.random(int(.3 * SR)) > .8))) for i in range(5)]
    return lay(2.9, *ev)


def drip(r):
    def one():
        t = _t(.18)
        f = r.uniform(900, 1500) * (1 + 1.6 * t)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .03)
    return room(lay(3.2, *[(x, a * one()) for x, a in ((0, 1), (1.15, .7), (2.5, .85))]), r, 2.6, .6)


def splash(r):
    x = noise(r, 1.6, 350, 5200) * np.exp(-_t(1.6) / .3) + .5 * noise(r, 1.6, 60, 400) * np.exp(-_t(1.6) / .12)
    b = [(r.uniform(.2, 1.1), .3 * modes(.12, ((r.uniform(500, 1300), 1, .03),))) for _ in range(14)]
    return room(lay(1.8, (0, x), *b), r, .9, .25)


def bell(r):
    f = 311
    return room(modes(5.5, ((f / 2, .5, 2.4), (f, 1, 1.8), (f * 1.19, .6, 1.3), (f * 1.5, .4, 1.0), (f * 2, .6, .9), (f * 2.74, .3, .5), (f * 4.1, .15, .25))), r, 2.8, .35)


def small_bell(r):
    return lay(1.6, *[(i * .13, .7 * modes(1.2, ((2093, 1, .28), (3350, .5, .16), (5230, .25, .08)))) for i in range(3)])


def phone(r):
    t = _t(1.9)
    ring = (np.sin(2 * np.pi * 1320 * t) + .8 * np.sin(2 * np.pi * 1580 * t) + .3 * np.sin(2 * np.pi * 3950 * t)) * (.55 + .45 * np.sign(np.sin(2 * np.pi * 21 * t)))
    return room(env(ring, .01, .3) * .5, r, .7, .3)


def click(r):  # shutter, switch
    c = noise(r, .08, 1500, 8000) * np.exp(-_t(.08) / .005) + modes(.08, ((1700, .6, .008),))
    return lay(.3, (0, c), (.09, .7 * c))


def static(r):
    x = noise(r, 1.7, 700, 4200) * (.35 + .65 * np.repeat(r.random(18) > .35, int(1.7 * SR) // 18 + 1)[:int(1.7 * SR)])
    return env(x, .02, .25) * .7


def beeps(r):
    t = _t(.16)
    return lay(1.5, *[(i * .42, .5 * env(np.sin(2 * np.pi * 988 * t), .01, .02)) for i in range(3)])


def siren(r):
    t = _t(6)
    f = 330 + 210 * np.sin(np.pi * t / 6) ** .7
    p = 2 * np.pi * np.cumsum(f) / SR
    return room(env(np.sin(p) + .4 * np.sin(2 * p) + .2 * np.sin(3 * p), 1.2, 2) * .4, r, 3.5, .7)


def horn(r):
    t = _t(2.4)
    x = sum(a * np.sin(2 * np.pi * f * t + .3 * np.sin(2 * np.pi * 5 * t)) for f, a in ((87, 1), (110, .8), (174, .6), (220, .4), (350, .2)))
    return room(env(np.tanh(x), .12, .6), r, 3.2, .55)


def thunder(r):
    t = _t(5)
    x = noise(r, 5, 25, 170) * np.exp(-t / 1.5) * (.6 + .4 * np.abs(noise(r, 5, .5, 5)))
    return x + lay(3, (0, .35 * noise(r, .9, 200, 2500) * np.exp(-_t(.9) / .12)))[:len(x)]


def shot(r):
    return room(noise(r, .6, 90, 4800) * np.exp(-_t(.6) / .035) + modes(.6, ((70, 1, .07),)), r, 2.6, .5)


def crack(r):  # ice, wood, stone giving way
    ev = [(r.uniform(0, .7) if i else 0, r.uniform(.3, 1) * noise(r, .2, 500, 5500) * np.exp(-_t(.2) / r.uniform(.004, .02))) for i in range(9)]
    return room(lay(1.0, *ev, (0, modes(.5, ((85, .9, .08), (160, .4, .05))))), r, 1.6, .4)


def rumble(r):
    return env(noise(r, 4.5, 22, 95), 1.0, 1.8)


def glass(r):
    ev = [(r.uniform(0, .5) if i else 0, r.uniform(.2, .8) * modes(.6, ((r.uniform(2300, 6500), 1, r.uniform(.03, .12)), (r.uniform(3000, 8000), .5, .05)))) for i in range(16)]
    return room(lay(1.1, (0, .8 * noise(r, .3, 2000, 9000) * np.exp(-_t(.3) / .02)), *ev), r, .8, .25)


def paper(r):
    x = noise(r, .75, 1600, 8000) * (.15 + np.abs(noise(r, .75, 2, 22)))
    return env(x, .08, .3) * .8


def pencil(r):
    return lay(1.7, *[(i * .21 + r.uniform(0, .05), env(noise(r, .15, 2200, 7000), .02, .05) * r.uniform(.3, .6)) for i in range(7)])


def keys(r):  # typewriter
    ev = [(x, r.uniform(.5, .9) * (noise(r, .1, 900, 6000) * np.exp(-_t(.1) / .008) + modes(.1, ((420, .5, .015),)))) for x in np.cumsum(r.uniform(.11, .24, 9))]
    return room(lay(2.1, *ev), r, .5, .2)


def match(r):
    return lay(1.6, (0, noise(r, .35, 1200, 7000) * np.exp(-_t(.35) / .08)), (.2, env(noise(r, 1.2, 500, 4200), .15, .8) * .45))


def heart(r):
    b = modes(.4, ((48, 1, .07), (74, .5, .05)))
    return lay(3.4, *[(i * .95 + o, a * b) for i in range(4) for o, a in ((0, 1), (.27, .65))])


def breath(r):
    a, b = (env(noise(r, d, lo, hi), .35, .5) for d, lo, hi in ((1.0, 500, 2600), (1.4, 300, 1700)))
    return lay(2.9, (0, .6 * a), (1.25, .8 * b))


def whisper(r):
    x = noise(r, 2.4, 1100, 5200) * np.clip(np.abs(noise(r, 2.4, 2, 7)) * 1.6, 0, 1) ** 1.5
    return room(env(x, .2, .6), r, 2.0, .7)


def hum_voice(r):  # somebody humming three notes far away
    ev = []
    for i, f in enumerate((196, 233.1, 185)):
        t = _t(1.1)
        p = 2 * np.pi * f * t + .25 * np.sin(2 * np.pi * 5.2 * t)
        ev.append((i * 1.0, env(np.sin(p) + .35 * np.sin(2 * p) + .12 * np.sin(3 * p), .2, .35)))
    return room(lay(3.2, *ev), r, 3.4, 1.0)


def growl(r):
    t = _t(2.0)
    f = 58 + 9 * noise(r, 2.0, 1, 7)
    x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (.6 + .4 * np.sin(2 * np.pi * 27 * t)) + .8 * noise(r, 2.0, 90, 600)
    return env(np.convolve(x, np.ones(31) / 31, "same"), .5, .7)


def howl(r):
    t = _t(3.4)
    f = 300 + 170 * np.sin(np.pi * np.minimum(t / 2.2, 1) * .5) - 90 * np.maximum(0, t - 2.3)
    p = 2 * np.pi * np.cumsum(f + 5 * np.sin(2 * np.pi * 5 * t)) / SR
    return room(env(np.sin(p) + .3 * np.sin(2 * p), .5, 1.0), r, 3.8, 1.3)


def scream(r):  # metal, far off, never a human one
    t = _t(1.8)
    f = 1150 + 420 * np.sin(np.pi * t / 1.8) + 60 * noise(r, 1.8, 5, 40)
    p = 2 * np.pi * np.cumsum(f) / SR
    return room(env(np.sin(p + 2.2 * np.sin(1.41 * p)) + .3 * noise(r, 1.8, 900, 5000), .15, .7) * .5, r, 3.6, 1.2)


def crow(r):
    def caw():
        t = _t(.34)
        p = 2 * np.pi * np.cumsum(620 - 260 * t) / SR
        return env(np.tanh(3 * np.sin(p) * (1 + .8 * np.sin(2 * np.pi * 71 * t))), .03, .12)
    return room(lay(1.6, (0, caw()), (.5, .85 * caw())), r, 2.4, .7)


def engine(r):
    t = _t(3.2)
    f = 24 + 16 * np.minimum(t / 1.4, 1)
    p = np.cumsum(f) / SR
    x = np.exp(-((p % 1) * 7)) * 2 - .3
    return env(np.convolve(x, np.ones(25) / 25, "same") + .3 * noise(r, 3.2, 60, 500), .4, 1.2)


def ears(r):  # ringing ears
    t = _t(5)
    return env((np.sin(2 * np.pi * 5230 * t) + .5 * np.sin(2 * np.pi * 5310 * t)) * np.exp(-t / 2.2), .04, 2) * .5


def boom(r):  # low hit after a silence
    t = _t(3.2)
    return room(np.sin(2 * np.pi * np.cumsum(62 * np.exp(-t / .5) + 33) / SR) * np.exp(-t / .75), r, 3, .3)


def rise(r):  # swell that stops dead
    t = _t(3.0)
    return (noise(r, 3.0, 120, 1400) * .7 + np.sin(2 * np.pi * np.cumsum(70 + 40 * t ** 2 / 3) / SR)) * (t / 3) ** 3


def chime(r):  # three notes, the channel's own: used where a script has three knocks answered by a tune
    return room(lay(3.6, *[(i * .8, modes(2.6, ((f, 1, .8), (f * 2.76, .3, .35), (f * 5.4, .12, .15)))) for i, f in enumerate((392, 466.2, 349.2))]), r, 3.2, .6)


def organ(r):
    t = _t(4)
    return room(env(sum(a / k * np.sin(2 * np.pi * f * k * t) for f, a in ((98, 1), (116.5, .8), (138.6, .7), (196, .5)) for k in (1, 2, 3, 4)), .4, 1.2) * .4, r, 3.6, .7)


SHOTS = {f.__name__: f for f in (knock, knock_stone, door, slam, lock, metal, steps, heavy_steps, gravel, drip, splash, bell, small_bell, phone, click, static, beeps, siren, horn,
                                 thunder, shot, crack, rumble, glass, paper, pencil, keys, match, heart, breath, whisper, hum_voice, growl, howl, scream, crow, engine, ears, boom, rise, chime, organ)}


# rooms: 40 s loops ------------------------------------------------------
def _swell(r, d, lo=.3, hz=6):
    x = np.abs(noise(r, d, 1 / d, 1 / hz))
    return lo + (1 - lo) * x / x.max()


def rain(r, d):
    x = .8 * noise(r, d, 900, 6500) * _swell(r, d, .7)
    for at in r.uniform(0, d - 1, int(d * 9)):
        i, s = int(at * SR), r.uniform(.1, .5) * modes(.05, ((r.uniform(1500, 4200), 1, .006),))
        x[i:i + len(s)] += s
    return x


def wind(r, d):
    return noise(r, d, 120, 620) * _swell(r, d, .15, 7) + .35 * noise(r, d, 420, 520) * _swell(r, d, 0, 9) ** 2


def sea(r, d):
    t = _t(d)
    w = .5 + .5 * np.sin(2 * np.pi * round(d / 8) * t / d)
    return noise(r, d, 90, 900) * (.2 + .8 * w ** 2) + .4 * noise(r, d, 1200, 5000) * w ** 5


def river(r, d):
    x = .7 * noise(r, d, 250, 2600)
    for at in r.uniform(0, d - 1, int(d * 14)):
        i, s = int(at * SR), r.uniform(.05, .22) * modes(.1, ((r.uniform(350, 1100), 1, .025),))
        x[i:i + len(s)] += s
    return x


def cave(r, d):
    x = .5 * noise(r, d, 35, 260)
    for at in np.arange(2, d - 5, 5.5):
        s = drip(r)[:int(3 * SR)] * r.uniform(.25, .6)
        i = int((at + r.uniform(0, 2)) * SR)
        s = s[:len(x) - i]
        x[i:i + len(s)] += s
    return x


def night(r, d):  # insects
    t = _t(d)
    x = .25 * noise(r, d, 100, 500)
    for f, k, a in ((4100, 13, .22), (4630, 17, .16), (3720, 9, .12)):
        x += a * np.sin(2 * np.pi * f * t) * np.clip(np.sin(2 * np.pi * k * t), 0, 1) * (np.sin(2 * np.pi * round(d / (2 + k / 9)) * t / d) > -.2) * _swell(r, d, .3)
    return x


def machine(r, d):
    t = _t(d)
    return sum(a * np.sin(2 * np.pi * f * t) for f, a in ((50, 1), (100, .7), (150, .3), (300, .12))) * .5 + .35 * noise(r, d, 80, 900) * (.8 + .2 * np.sin(2 * np.pi * 2 * t))


def train(r, d):
    x = .8 * noise(r, d, 40, 420)
    k = modes(.16, ((92, 1, .03), (410, .3, .012))) + .3 * noise(r, .16, 300, 2200) * np.exp(-_t(.16) / .015)
    for at in np.arange(0, d - 1, 1.25):
        for o, a in ((0, 1), (.17, .8)):
            i = int((at + o) * SR)
            x[i:i + len(k)] += 1.1 * a * k
    return x


def fire(r, d):
    x = .35 * noise(r, d, 80, 700) * _swell(r, d, .6)
    for at in r.uniform(0, d - 1, int(d * 7)):
        s = r.uniform(.1, .9) ** 2 * noise(r, .04, 900, 7000) * np.exp(-_t(.04) / .004)
        i = max(0, int(at * SR))
        x[i:i + len(s)] += s
    return x


def hall(r, d):  # empty building: air, mains, far thuds
    t = _t(d)
    x = .5 * noise(r, d, 60, 500) + .25 * np.sin(2 * np.pi * 100 * t) + .1 * np.sin(2 * np.pi * 200 * t)
    for at in np.arange(6, d - 6, 12):
        s = .5 * knock_stone(r)
        i = int((at + r.uniform(0, 4)) * SR)
        x[i:i + len(s)] += s[:len(x) - i]
    return x


ROOMS = {f.__name__: f for f in (rain, wind, sea, river, cave, night, machine, train, fire, hall)}


def _norm(x, peak):
    x = x - x.mean()
    return (x / (np.abs(x).max() + 1e-9) * peak).astype(np.float32)


def one(name, seed=0):
    """a one shot with peak 1"""
    x = SHOTS[name](np.random.default_rng(zlib.crc32(name.encode()) + seed))
    end = np.nonzero(np.abs(x) > np.abs(x).max() * .002)[0][-1] + 1
    x = x[:end].copy()
    k = min(len(x), int(.03 * SR))
    x[-k:] *= np.linspace(1, 0, k)
    return _norm(x, 1.0)


def bed(name, n):
    """n samples of a room at RMS 1, looped with a 3 s crossfade"""
    d, f = 40, 3 * SR
    x = ROOMS[name](np.random.default_rng(zlib.crc32(name.encode())), d)
    ramp = np.linspace(0, 1, f)
    loop = x[:-f].copy()
    loop[:f] = loop[:f] * np.sqrt(ramp) + x[-f:] * np.sqrt(1 - ramp)
    loop = loop - loop.mean()
    return np.tile(loop / np.sqrt(np.mean(loop ** 2)), n // len(loop) + 1)[:n].astype(np.float32)


if __name__ == "__main__":
    import soundfile as sf
    os.makedirs(sys.argv[1], exist_ok=True)
    for name in SHOTS:
        sf.write(os.path.join(sys.argv[1], f"{name}.wav"), one(name) * .7, SR)
    for name in ROOMS:
        sf.write(os.path.join(sys.argv[1], f"room_{name}.wav"), np.clip(bed(name, 12 * SR) * .1, -1, 1), SR)
