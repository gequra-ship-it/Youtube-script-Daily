"""The 102 effects of qa/study/SOUND.md part 2, made from sines and noise only: no sample, no recording, nothing downloaded.
CATALOG[name] = Sound(make, lev, kind, rise, d20, centre): make(r, **how) -> mono (n,) or stereo (n, 2), not yet levelled (tools/sfx.py does that);
  lev    loudest 21 ms step against V90, the 90th percentile of the voice (column Lev of the study)
  kind   the class of the mixing table (part 4): scare act jolt screech story alert small move beat drone rise
  rise, d20, centre   what a measurement should find: rise at most (ms), fall by 20 dB between (s), spectrum centre between (Hz).
         From the table of measured prototypes (2.9) and rules R3, R6, R12, R14 where they name the sound, else worked out from the recipe.
r is a seeded generator: another seed is another take, with 2 to 4 things changed (column Vary, rule R25). Numbers in ms unless a name says s."""
from collections import namedtuple

import numpy as np
from scipy.signal import butter, fftconvolve, sosfilt

SR = 24000
Sound = namedtuple("Sound", "make lev kind rise d20 centre")
CATALOG = {}


def add(lev, kind, rise, d20, centre):
    def put(f):
        CATALOG[f.__name__] = Sound(f, lev, kind, rise, d20, centre)
        return f
    return put


# ---- the notation of the study ---------------------------------------------------------------------------------------------------
def n_of(ms):
    return max(16, int(ms * SR / 1000))


def t_of(ms):
    return np.arange(n_of(ms)) / SR


def N(r, ms, lo, hi):
    """band noise, unit RMS"""
    n = n_of(ms)
    x = sosfilt(butter(2, [lo, min(hi, 11500)], "band", fs=SR, output="sos"), r.standard_normal(n + 2000))[2000:]
    return x / (np.sqrt(np.mean(x ** 2)) + 1e-12)


def ph(f):
    return 2 * np.pi * np.cumsum(f) / SR


def glide(ms, f0, f1, tau):
    return f1 + (f0 - f1) * np.exp(-t_of(ms) / (tau / 1000))


def S(ms, f0, f1=None, tau=30):
    return np.sin(ph(np.full(n_of(ms), float(f0)) if f1 is None else glide(ms, f0, f1, tau)))


def E(ms, a, tau):
    t = t_of(ms) * 1000
    return np.minimum(1, t / a) * np.exp(-np.maximum(0, t - a) / tau)


def M(ms, rows, shift=1.0):
    """decaying modes: (Hz, amplitude, decay ms)"""
    t = t_of(ms)
    return sum(a * np.sin(2 * np.pi * f * shift * t) * np.exp(-t * 1000 / d) for f, a, d in rows if f * shift < 11000)


def saw(f, partials=40, roll=1.0):
    """bright periodic tone without aliasing; f = Hz per sample"""
    p, top = ph(f), float(np.max(f))
    return sum(np.sin(k * p) / k ** roll for k in range(1, partials + 1) if k * top < 11000)


def square(f, partials=15):
    p, top = ph(f), float(np.max(f))
    return sum(np.sin(k * p) / k for k in range(1, 2 * partials, 2) if k * top < 11000)


def triangle(f):
    p = ph(f)
    return np.sin(p) - np.sin(3 * p) / 9 + np.sin(5 * p) / 25


def T(x, k):
    """soft drive of a sound brought to peak 1: glues its layers (R27)"""
    return np.tanh(k * x / (np.abs(x).max() + 1e-12)) / np.tanh(k)


def R(x, r, s, wet, cut):
    """noise reverb, s seconds long; the high end dies first, as air does it"""
    n = int(s * SR)
    t = np.arange(n) / SR
    ir = N(r, s * 1000, 120, min(cut, 1200))[:n] * np.exp(-t * 6.9 / s) + (N(r, s * 1000, 1200, cut)[:n] * np.exp(-t * 11 / s) if cut > 1500 else 0)
    ir *= np.minimum(1, t / 0.004)
    ir /= np.sqrt((ir ** 2).sum()) + 1e-12
    return np.r_[x, np.zeros(n - 1)] + wet * fftconvolve(x, ir)


def lay(*parts):
    """(start ms, sound) put together"""
    at = [(max(0, int(a * SR / 1000)), x) for a, x in parts]
    out = np.zeros(max(i + len(x) for i, x in at))
    for i, x in at:
        out[i:i + len(x)] += x
    return out


def lp(x, hz, order=2):
    return sosfilt(butter(order, min(hz, 11500), "low", fs=SR, output="sos"), x)


def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, min(hi, 11500)], "band", fs=SR, output="sos"), x)


def reson(x, rows):
    """resonances in a row of (Hz, Q, gain)"""
    return sum(g * bp(x, f * (1 - .5 / q), f * (1 + .5 / q), 1) for f, q, g in rows)


def slow(r, ms, hz, lo=0.0, hi=1.0):
    """slow random curve between lo and hi, about hz turns a second: random points, joined without corners"""
    n = n_of(ms)
    at = np.arange(n) / SR * hz * 2 + r.random()
    k = at.astype(int)
    p, f = r.random(k[-1] + 2), at - k
    return lo + (hi - lo) * (p[k] + (p[k + 1] - p[k]) * f * f * (3 - 2 * f))


def ease(ms, a, b):
    """fade in over a, out over b (ms), smooth"""
    t = t_of(ms) * 1000
    u = np.clip(np.minimum(t / max(a, .1), (ms - t) / max(b, .1)), 0, 1)
    return u * u * (3 - 2 * u)


def bell(ms, peak, sharp=2.0):
    """swell that is highest at the part `peak` of its length"""
    u = np.linspace(0, 1, n_of(ms))
    return np.where(u < peak, np.sin(np.pi / 2 * u / peak), np.cos(np.pi / 2 * (u - peak) / (1 - peak))) ** sharp


def sweep(r, fc, width=.75, tilt=0.0):
    """noise through a band that moves: fc = middle in Hz per sample, width in octaves; equal power per octave (pink), so it does not hiss"""
    ms, out = len(fc) * 1000 / SR, np.zeros(len(fc))
    for f in np.geomspace(70, 9500, 22):
        w = np.exp(-.5 * (np.log2(fc / f) / width) ** 2)
        if w.max() > .01:
            out += N(r, ms, f * .86, f * 1.16)[:len(fc)] * w * (f / 1000) ** tilt
    return out


def pan(x, side):
    """side -1..1 (number or curve) -> stereo, equal power"""
    side = np.clip(side, -1, 1) * np.ones(len(x))
    return np.stack([x * np.sqrt((1 - side) / 2), x * np.sqrt((1 + side) / 2)], 1) * np.sqrt(2)


def semi(r, n):
    return 2 ** (r.uniform(-n, n) / 12)


def times(r, n, gap, loose=.18):
    """starts of n repeats, gap ms apart, never regular (R19)"""
    return np.r_[0, np.cumsum(gap * r.uniform(1 - loose, 1 + loose, max(0, n - 1)))]


u = lambda r, a, b: float(r.uniform(a, b))  # noqa: E731
db = lambda x: 10 ** (x / 20)  # noqa: E731


# ---- 2.1 scares, hits, tension ---------------------------------------------------------------------------------------------------
@add(5, "scare", 21, (.7, 3.6), (400, 3000))
def sting_hit(r):
    k, air = semi(r, 3), u(r, .4, .55)
    # (a blow is a push of 300 ms, not a tick: bright for 45 ms, a body that a phone can play)
    x = lay((0, 1.5 * N(r, 320, 1200, 8000) * E(320, 1, 45)), (0, 1.4 * S(1400, 300 * k, 110 * k, 120) * E(1400, 2, 180)), (0, air * N(r, 900, 2500, 7500) * E(900, 6, 110)),
            (0, 1.1 * S(2600, 95, 42, 90) * E(2600, 3, 500)),
            *[(0, .18 * S(2200, f * k, f * k * .98, 50) * E(2200, 4, u(r, 290, 370))) for f in (174, 185, 262, 277, 392, 415)])
    return R(T(x, 1.3), r, u(r, 1.4, 1.9), .35, 4500)


@add(4, "scare", 21, (.5, 2.0), (700, 3500))
def sting_scrape(r):
    ms = u(r, 500, 1200)
    x = .6 * N(r, ms, 2500, 7000) * E(ms, 2, 45) + .9 * S(ms, 190, 110, 60) * E(ms, 2, 130)
    for f in np.geomspace(520, 1400, 5) * semi(r, 2):
        x = x + .3 * saw(f * (1 + slow(r, ms, 9, -.04, .04)), 8) * E(ms, 8, ms * .5)
    return R(T(x * ease(ms, .1, 60), 1.8), r, 1.2, .3, 6000)


@add(0, "screech", 42, (.3, .9), (2500, 5000))
def screech(r):  # alone and bright: 15 ms attack at least, 0.6 s at most (part 4, point 3)
    ms, f, v = u(r, 320, 560), u(r, 2200, 3200), u(r, 25, 45)
    w = f * (1 + .06 * np.sin(2 * np.pi * v * t_of(ms)))
    x = np.sin(ph(w)) + .6 * np.sin(1.47 * ph(w)) + .5 * N(r, ms, 3000, 6500)
    return R(T(x, 3) * E(ms, 15, 280) * ease(ms, .1, 40), r, 1.1, .3, 6500)


@add(4, "act", 504, (1.9, 6.5), (55, 170))
def two_hit(r, tail=None):  # the signature of the channel (R7): hole, hit, 0.38 s, lower and louder hit, long tail
    gap, more, tail = u(r, 340, 410), db(u(r, 1, 4)), tail or u(r, 5, 6)
    a = S(900, 150, 70, 40) * E(900, 6, 200) + .25 * N(r, 900, 150, 1800) * E(900, 3, 50)
    b = 1.3 * S(7000, 85, 48, 120) * E(7000, 8, 2500) + .12 * N(r, 7000, 90, 700) * E(7000, 10, 300)
    return R(lay((0, .8 * a), (gap, .9 * more * b)), r, tail, .6, 900)


@add(1, "act", 21, (1.9, 6.5), (60, 230))
def slow_boom(r):
    f = u(r, 120, 210)
    x = S(6000, f, f * .63, 60) * (E(6000, 3, 350) + .9 * E(6000, 2, 30)) + .8 * S(7000, 70, 45, 150)[:n_of(6000)] * E(6000, 10, 2400) + .2 * N(r, 6000, 60, 500) * E(6000, 8, 400)
    return R(x, r, u(r, 3.4, 6), .5, 1200)


@add(-1, "act", 126, (1.0, 3.2), (35, 110))
def sub_drop(r):
    k = u(r, .75, 1.25)
    f = glide(3600 * k, u(r, 84, 98), 34, 700 * k)
    return T((np.sin(ph(f)) + .25 * np.sin(2 * ph(f))) * E(3600 * k, 20, 900 * k), 1.5)


@add(2, "act", 1200, (.9, 3.2), (80, 320))
def braam(r):
    root, drive = u(r, 49, 62) / 55, u(r, 1.4, 2)
    ms = 1130
    def pulse():  # noqa: E306
        bend = 1 - .04 * np.clip(t_of(3000) / .6, 0, 1)
        x = sum(saw(f * root * bend, 13, 1.6) for f in (55, 55.3, 82.5, 110, 110.7, 164.8))  # phases begin together: full at 30 ms
        t = t_of(3000) * 1000
        return x * np.minimum(1, t / 30) * np.exp(-np.maximum(0, t - ms) / 600)
    two = r.random() < .35
    x = lay((0, pulse()), *([(1600, .8 * pulse())] if two else []))
    return R(T(x, drive), r, 2.5, .35, 1800)


@add(-6, "rise", 4000, (0, .15), (500, 5000))
def riser_noise(r, ms=None):  # ends 300 ms before the hit or runs exactly into it (R10)
    ms = ms or u(r, 1500, 3000)
    q = np.linspace(0, 1, n_of(ms))
    x = sweep(r, 400 * (u(r, 2800, 4600) / 400) ** q, 1.0) * q ** 2.2
    return x * (1 - .35 * (.5 + .5 * np.sin(ph(3 + u(r, 7, 10) * q)))) * ease(ms, 1, 10)


@add(-7, "rise", 7000, (0, .15), (150, 1500))
def riser_tone(r, ms=None):
    ms = ms or u(r, 2000, 5000)
    q, k, to = np.linspace(0, 1, n_of(ms)), semi(r, 2), u(r, 1.5, 2)
    f = 110 * k * to ** q
    x = saw(f, 24) + saw(f * 1.003, 24) + saw(f * u(r, 1.012, 1.02), 24)
    lo, hi = lp(x, 400), lp(x, 2500)
    return (lo * (1 - q) + hi * q) * q ** 2.4 * ease(ms, 1, 10)


@add(-5, "rise", 2900, (0, .1), (60, 1500))
def rev_swell(r, of="slow_boom", ms=None):  # the hit it runs into, backwards; its last sample is the hit
    ms = ms or u(r, 800, 2800)
    x = CATALOG["slow_boom" if of == "two_hit" else of].make(r)  # (two hits backwards would end on the small one)
    x = (x.mean(1) if x.ndim > 1 else x)[:n_of(ms)]
    x = np.pad(x, (0, n_of(ms) - len(x)))[::-1] * np.linspace(0, 1, n_of(ms)) ** .7
    return lp(x, u(r, 1800, 4000)) * ease(ms, 30, 6)


@add(-10, "move", 250, (0, .25), (250, 1800))
def suck_out(r, ms=None):
    ms = ms or u(r, 160, 350)
    q = np.linspace(0, 1, n_of(ms))
    return sweep(r, 1600 * (300 / 1600) ** q, .9 - .5 * q) * np.sin(np.pi * q ** .8) ** .8


@add(-3, "story", 130, (.2, 1.1), (60, 260))
def deep_thud(r):
    k = semi(r, 3)
    a = S(700, 130 * k, 62 * k, 30) * E(700, 3, 110) + .3 * N(r, 700, 80, 600) * E(700, 2, 35)
    return R(lay((0, a), *([(u(r, 90, 160), .6 * a)] if r.random() < .5 else [])), r, 1.4, .35, 700)


@add(-2, "act", 21, (.7, 2.0), (70, 260))
def stalk_hit(r, step=0):  # one every 2.8 s, a semitone higher each time; the level goes up in the mixer
    k = 2 ** (step / 12) * semi(r, .15)
    return R(S(1900, 180 * k, 95 * k, 50) * (E(1900, 3, 420) + .7 * E(1900, 2, 25)) + .3 * N(r, 1900, 150, 900) * E(1900, 3, 60), r, 2.2, .4, 1000)


def beat(r, k=1.0, f=46):
    return S(500, 70 * k, (52 if f == 46 else f) * k, 30) * E(500, 12, 90) + .05 * N(r, 500, 120, 400) * E(500, 4, 20) + .2 * S(500, 104 * k) * E(500, 12, 70)


def knuckle(r, k=1.0):
    """the part of a heartbeat that a phone plays: 160 to 320 Hz, there at once"""
    return S(260, 310 * k, 165 * k, 45) * E(260, 5, 55) + .25 * N(r, 260, 160, 420) * E(260, 5, 25)


@add(-6, "beat", 560, (.1, .85), (40, 90))
def heartbeat(r, gap=None, louder=1.0):  # one pair; heart_bed() makes the minutes of it
    k = semi(r, .5)
    return lay((0, beat(r, k)), (gap or u(r, 450, 550), .75 * beat(r, k * .9)))


@add(-12, "beat", 3200, (0, 3.2), (60, 200))
def pulse_bed(r, ms=3000):
    gap, f = u(r, 667, 1000), u(r, 76, 88)
    at = [a for i, a in enumerate(np.arange(0, ms - 300, gap)) if (i + 1) % 8]
    return lay(*[(a, S(500, f) * E(500, 15, 160) + .05 * N(r, 500, 1000, 3000) * E(500, 1, 8)) for a in at])


@add(-14, "drone", 9000, (.1, 9), (120, 400))
def cluster_drone(r, ms=8000):
    c, spread = u(r, 140, 330), u(r, 14, 22)
    x = sum(np.sin(ph(np.full(n_of(ms), c + d)) + u(r, 0, 6)) * slow(r, ms, u(r, .08, .2), .15, 1) for d in np.linspace(-spread, spread, 6) + r.uniform(-2, 2, 6))
    return R(lp(x, 1200) * ease(ms, min(2500, ms * .3), min(2500, ms * .3)), r, 3, .5, 1200)


@add(-16, "drone", 700, (1.0, 4.5), (2500, 3700))
def ring_out(r):  # the mixer muffles the music for it
    f, tau = u(r, 2600, 3600), u(r, 900, 1800)
    return (S(tau * 3.5, f) + S(tau * 3.5, f + 12)) * E(tau * 3.5, 300, tau)


@add(-2, "act", 42, (1.2, 4.0), (70, 200))
def react_low(r):
    k = semi(r, 2)
    return R(S(2800, 130 * k, 98 * k, 80) * (E(2800, 4, 850) + 2 * E(2800, 3, 60)) + .1 * N(r, 2800, 60, 300) * E(2800, 6, 500), r, 3, .25, 700)


@add(-8, "story", 560, (.05, .9), (700, 2600))
def breath_behind(r, side=None):
    hold, trem = u(r, 80, 640), u(r, 8, 12)
    ms = 260 + hold + 160
    t = t_of(ms) * 1000
    x = (N(r, ms, 500, 1400) + .5 * N(r, ms, 2000, 3500)) * np.minimum(1, t / 260) ** 1.5 * np.minimum(1, (ms - t) / 160) * (1 - .25 * (.5 + .5 * np.sin(2 * np.pi * trem * t / 1000)))
    return pan(x, side if side is not None else r.choice([-.5, .5]))


@add(-3, "story", 560, (0, .6), (600, 5000))
def glitch_burst(r):
    parts, at = [], 0
    for _ in range(int(r.integers(4, 10))):
        ms = u(r, 20, 60)
        x = square(np.full(n_of(ms), u(r, 90, 1800))) if r.random() < .5 else N(r, ms, 500, 9000)
        hold = int(SR / u(r, 3000, 6000))
        parts.append((at, x[np.arange(len(x)) // hold * hold] * u(r, .5, 1) * ease(ms, 1, 1)))
        at += ms + u(r, 0, 40)
    return lp(lay(*parts), 8500)


# ---- 2.2 emotes: dry or nearly, and never longer than the sign looks new (R12) ----------------------------------------------------
@add(-2, "alert", 42, (.2, .5), (700, 2200))
def emote_alert(r, root=None):
    f, ratio, tau = root or u(r, 620, 880), r.choice([4 / 3, 1.414, 1.5]), u(r, 110, 200)
    sharp = 1 + .012 * np.exp(-t_of(700) / .03)
    tone = lambda g: sum(np.sin(k * ph(g * sharp)) / k for k in range(1, 6))  # noqa: E731
    x = T(tone(f) + tone(f * ratio), 2.2) * E(700, 4, tau) + .4 * N(r, 700, 2500, 9000) * E(700, 1, 6)
    return R(x, r, .5, .18, 5000)


def pop(r, top, tau=28):
    return S(200, 420 * top / 1250, top, 30) * E(200, 3, tau) + .15 * N(r, 200, 2000, 8000) * E(200, 1, 4)


@add(-8, "small", 130, (.04, .25), (500, 1700))
def emote_pop(r):
    top = u(r, 900, 1600)
    return lay((0, pop(r, top)), *([(90, .8 * pop(r, top * 1.12))] if r.random() < .35 else []))


@add(-5, "alert", 320, (.1, .45), (500, 2000))
def emote_triple(r):
    top, a, b = u(r, 900, 1300), u(r, 110, 150), u(r, 110, 150)
    long = S(420, 420, top * 1.19, 30) * E(420, 3, 120) + .15 * N(r, 420, 2000, 8000) * E(420, 1, 4)
    return lay((0, .8 * pop(r, top)), (a, .85 * pop(r, top)), (a + b, long))


@add(-9, "small", 260, (.05, .3), (500, 1100))
def emote_q(r):
    f, up = u(r, 540, 700), 2 ** (u(r, 3, 7) / 12)
    a = triangle(np.full(n_of(70), f)) * ease(70, 4, 25)
    b = triangle(np.geomspace(f, f * up, n_of(110))) * ease(110, 4, 8)
    c = triangle(np.full(n_of(160), f * up)) * E(160, 1, 45)
    return lay((0, .8 * a), (95, b), (200, .8 * c))


@add(-11, "small", 42, (.05, .3), (600, 1700))
def emote_sweat(r):
    k = semi(r, 3)
    a = S(220, 1500 * k, 700 * k, 45) * E(220, 2, 40)
    return lay((0, a), *([(110, .4 * S(120, 1900 * k, 2300 * k, 20) * E(120, 2, 25))] if r.random() < .6 else []))


@add(-12, "small", 660, (.05, .8), (330, 560))
def emote_dots(r):
    gap, f = u(r, 220, 320), 440 * semi(r, 3)
    return lay(*[(i * gap, triangle(np.full(n_of(220), f * 2 ** (-i / 12))) * E(220, 2, 30)) for i in range(3)])


@add(-7, "small", 340, (.1, .6), (180, 1100))
def emote_anger(r):
    k, n = semi(r, 2), int(r.integers(2, 4))
    a = .5 * (square(np.full(n_of(260), 196 * k)) + square(np.full(n_of(260), 207 * k))) * E(260, 2, 90) + .4 * N(r, 260, 1000, 4000) * E(260, 1, 10)
    return lp(lay(*[(i * 110, a * .92 ** i) for i in range(n)]), 5000)


@add(-12, "small", 130, (.15, .5), (800, 1100))
def emote_shiver(r):
    f, hz = u(r, 850, 1050), u(r, 14, 22)
    return np.sin(ph(np.geomspace(f, f * .89, n_of(420)))) * (.5 - .5 * np.cos(2 * np.pi * hz * t_of(420))) * np.linspace(1, .15, n_of(420)) * ease(420, 3, 30)


@add(-10, "small", 130, (.3, .8), (1000, 2200))
def emote_idea(r):
    f, ratio, tau = 1175 * semi(r, 2), r.choice([4 / 3, 1.5]), u(r, 160, 260)
    tone = lambda g: (S(900, g) + .2 * S(900, 2 * g)) * E(900, 2, tau)  # noqa: E731
    return R(lay((0, .8 * tone(f)), (85, tone(f * ratio))), r, .3, .1, 5000)


@add(0, "alert", 420, (.2, .8), (250, 1700))
def emote_shock(r):
    ms = u(r, 120, 200)
    swell = .5 * N(r, ms, 1000, 6000) * np.linspace(0, 1, n_of(ms)) ** 3
    return lay((0, swell), (ms, emote_alert(r, u(r, 310, 440))), (ms, 1.1 * S(700, 120, 70, 30) * E(700, 3, 150)))


@add(-6, "small", 42, (.05, .45), (300, 1500))
def comic_bonk(r):
    k = semi(r, 3)
    a = M(250, ((310, 1, 50), (720, .5, 35), (1480, .3, 20)), k) + .4 * N(r, 250, 1000, 4000) * E(250, 1, 5)
    return lay((0, a), *([(u(r, 130, 190), .4 * a)] if r.random() < .5 else []))


# ---- 2.3 movement ----------------------------------------------------------------------------------------------------------------
def whoosh(r, ms, lo, top, peak, width=.7):
    q = np.linspace(0, 1, n_of(ms))
    return sweep(r, lo * (top / lo) ** np.where(q < peak, q / peak, (1 - q) / (1 - peak)), width) * bell(ms, peak, 2.2)


@add(-9, "move", 380, (.05, .3), (700, 3600))
def whoosh_fast(r):
    return whoosh(r, u(r, 350, 500), 300, u(r, 2000, 4600), u(r, .5, .7))


@add(-8, "move", 900, (.1, .7), (250, 1700))
def whoosh_big(r):
    ms = u(r, 700, 1300)
    return lay((0, whoosh(r, ms, 120, 1400, u(r, .5, .65)) + .3 * S(ms, 70) * bell(ms, .6)), (150, .4 * whoosh(r, 420, 300, 3000, .6)))


@add(-6, "move", 600, (.1, .6), (80, 650))
def shadow_pass(r, way=None):
    ms, way = u(r, 560, 900), way or r.choice([-1, 1])
    x = lp(whoosh(r, ms, 90, 600, u(r, .45, .6), .9), 900) + .3 * S(ms, 70) * bell(ms, .5)
    return pan(x, way * np.linspace(-.6, .6, len(x)))


@add(-18, "move", 340, (.05, .45), (700, 3800))
def cloth(r):
    lo = u(r, 500, 900)
    return lay(*[(a, N(r, 300, lo, 5000) * E(300, 25, 50) * u(r, .4, 1)) for a in np.sort(r.uniform(0, 300, int(r.integers(3, 6))))])


@add(-13, "move", 210, (.05, .4), (1500, 6500))
def page_flip(r):
    top, gap = u(r, 6000, 9000), u(r, 55, 95)
    flap = lambda ms: N(r, ms, 1500, top) * bell(ms, .4, 1.5) * (.55 + .45 * slow(r, ms, 60))  # noqa: E731
    return lay((0, .7 * flap(60)), (gap, flap(u(r, 95, 140))), (gap + 60, .2 * S(90, 180, 120, 30) * E(90, 2, 20)))


@add(-9, "move", 42, (.05, .45), (120, 2400))
def paper_drop(r):
    k = semi(r, 3)
    x = N(r, 250, 300, 4000) * E(250, 1, 25) + 1.1 * S(250, 140 * k, 90 * k, 15) * E(250, 2, 35)
    return R(lay((0, x), (40, .3 * page_flip(r))), r, .5, .15, 3000)


# ---- 2.4 footsteps: heel, then toe at +60..90 ms ----------------------------------------------------------------------------------
def heel_toe(r, hit, room_s=.9, wet=.22, cut=3200):
    return R(lay((0, hit()), (u(r, 60, 90), .45 * hit())), r, room_s, wet, cut)


@add(-12, "move", 110, (.06, .3), (200, 1600))
def step_concrete(r, k=None):
    k = k or semi(r, 2)
    def hit():
        return S(160, 130 * k, 78 * k, 20) * E(160, 2, 28) + .55 * N(r, 160, 500, 2600) * E(160, 1, 12) + .2 * N(r, 160, 3000, 7000) * E(160, 1, 6)
    return heel_toe(r, hit, u(r, .7, 1.2))


@add(-11, "move", 110, (.15, .6), (300, 2500))
def step_metal(r):
    def hit():
        return M(600, ((190, 1, 90), (410, .6, 130), (870, .5, 160), (1900, .3, 90)), u(r, .92, 1.08)) + .5 * N(r, 600, 1500, 6000) * E(600, 1, 10)
    return lay((0, heel_toe(r, hit, 1.1, .25, 3500)), (40, .25 * N(r, 90, 1800, 5000) * E(90, 2, 18)))


@add(-12, "move", 110, (.06, .9), (120, 900))
def step_wood(r, creak=None):
    k = semi(r, 2)
    def hit():
        return M(260, ((95, 1, 45), (210, .6, 35), (430, .3, 25)), k) + .4 * N(r, 260, 300, 1800) * E(260, 1, 15)
    x = heel_toe(r, hit, .6, .2, 2400)
    return lay((0, x), (u(r, 90, 160), .12 * wood_creak(r))) if (creak if creak is not None else r.random() < 1 / 6) else x


def grains(r, n, spread, lo, hi, tau):
    return lay(*[(a, u(r, .3, 1) * N(r, tau * 7, lo, hi) * E(tau * 7, 1, tau)) for a in np.sort(r.uniform(0, spread, n))])


@add(-12, "move", 190, (.06, .35), (600, 4200))
def step_gravel(r):
    return lay((0, grains(r, int(r.integers(14, 23)), u(r, 110, 160), 1200, 7000, 6)), (0, .4 * N(r, 220, 150, 500) * E(220, 4, 30)), (70, .45 * grains(r, 9, 90, 1200, 7000, 6)))


@add(-10, "move", 130, (.08, .55), (500, 2300))
def step_water(r):
    x = [(0, N(r, 420, 400, 2500) * E(420, 8, 60)), (80, .45 * N(r, 300, 500, 2800) * E(300, 8, 50))]
    for a in r.uniform(20, 180, int(r.integers(2, 5))):
        f = u(r, 400, 620)
        x.append((a, .4 * S(150, f, f * 2.2, 20) * E(150, 3, 25)))
    return R(lay(*x, *[(150 + u(r, 0, 160), .2 * drop(r)) for _ in range(3)]), r, .8, .2, 3000)


@add(-14, "move", 190, (.08, .4), (1200, 4200))
def step_snow(r):
    ms, hz = u(r, 150, 210), u(r, 60, 90)
    return N(r, ms * 2, 900, 4500) * E(ms * 2, 20, 70) * (.35 + .65 * (np.sin(2 * np.pi * hz * t_of(ms * 2) * (1 + slow(r, ms * 2, 12, -.15, .15))) > 0))


@add(-13, "move", 260, (.04, .45), (900, 6000))
def step_leaves(r):
    x = lay((0, grains(r, int(r.integers(16, 26)), 250, 2000, 9000, 6)), (0, .5 * S(200, 90) * E(200, 4, 35)))
    return lay((0, x), (u(r, 60, 180), 1.1 * N(r, 60, 1500, 7000) * E(60, 1, 7))) if r.random() < .25 else x


@add(-17, "move", 110, (.05, .3), (60, 500))
def step_carpet(r):
    k = semi(r, 2)
    hit = lambda: S(180, 95 * k, 65 * k, 20) * E(180, 4, 35) + .2 * N(r, 180, 200, 900) * E(180, 4, 25)  # noqa: E731
    return lay((0, hit()), (u(r, 60, 90), .45 * hit()), (30, .05 * cloth(r)))


SURFACES = {"concrete": step_concrete, "metal": step_metal, "wood": step_wood, "gravel": step_gravel, "water": step_water, "snow": step_snow, "leaves": step_leaves, "carpet": step_carpet}


@add(-8, "move", 3200, (.05, 3.2), (200, 2500))
def step_run(r, on="concrete", n=None):
    at = times(r, n or int(r.integers(6, 10)), u(r, 310, 360), .07)
    parts = [(a, SURFACES[on](r) * db(u(r, -2, 2))) for a in at]
    return lay(*parts, *[(a + 60, .12 * N(r, 300, 800, 2600) * bell(300, .4)) for a in at[3::4]])


@add(-9, "move", 130, (.05, .35), (400, 2400))
def step_bare_wet(r):
    x = N(r, 260, 600, 3000) * E(260, 4, 22) + .6 * N(r, 260, 200, 700) * E(260, 10, 50)
    return R(lay((0, x), (90, .2 * S(90, 300, 650, 30) * E(90, 8, 20))), r, .8, .2, 2600)


@add(-11, "move", 1700, (.05, 1.6), (200, 1400))
def drag(r):
    ms = u(r, 900, 1500)
    x = N(r, ms, 150, 1400) * (.25 + .75 * np.sin(np.pi * np.linspace(0, u(r, 1.6, 2.2), n_of(ms))) ** 2) * ease(ms, 80, 120)
    return R(lay((0, x), *[(a, .9 * N(r, 40, 900, 4000) * E(40, 1, 6)) for a in r.uniform(100, ms, int(r.integers(2, 5)))], (ms + 120, 1.1 * step_concrete(r))), r, .9, .2, 2200)


# ---- 2.5 doors, locks, knocks ----------------------------------------------------------------------------------------------------
def creak(r, ms, lo, hi, gate=(9, 25), rows=((340, 5, 1), (620, 6, .8), (1150, 7, .5), (2100, 8, .3))):
    """stick and slip: a saw whose pulses come in bursts, through the modes of the wood"""
    k, pace = semi(r, 3), slow(r, ms, 2.2)
    f = (lo + (hi - lo) * pace) * k
    g = np.clip(np.sin(ph(gate[0] + (gate[1] - gate[0]) * pace)) * 1.6 + .5, 0, 1)
    return reson(saw(f, 30, .7), [(a * k, q, w) for a, q, w in rows]) * g * (.35 + .65 * slow(r, ms, 3)) * ease(ms, 60, 90)


@add(-6, "story", 2300, (.05, 2.4), (250, 1700))
def door_wood_open(r):
    ms = u(r, 900, 2200)
    x = creak(r, ms, 75, 140)
    return R(lay((0, .5 * N(r, 80, 1500, 6000) * E(80, 1, 10)), (30, M(160, ((230, .5, 30), (540, .3, 18)))), (90, 1.6 * x / np.abs(x).max())), r, .8, .25, 2800)


@add(-4, "jolt", 42, (.12, .7), (90, 1000))
def door_wood_close(r):
    k, late = semi(r, 2), u(r, 25, 60)
    x = S(500, 110 * k, 60 * k, 25) * E(500, 3, 90) + .5 * N(r, 500, 200, 2000) * E(500, 1, 25)
    return R(lay((0, x), (late, .5 * N(r, 60, 1500, 5000) * E(60, 1, 9)), (late, M(90, ((420, .4, 20),)))), r, .7, .25, 2500)


STEEL = ((58, 1, 220), (97, .7, 160), (214, .5, 300), (437, .35, 420), (911, .22, 300), (1730, .12, 180), (2960, .07, 100))


def steel(r, k=None, latch=True):
    k = k or u(r, .9, 1.1)
    x = M(1600, STEEL, k) + .5 * N(r, 1600, 300, 6000) * E(1600, 1, 20)
    return lay((0, x), (u(r, 80, 160), .35 * N(r, 200, 900, 5000) * E(200, 2, 30))) if latch else x


@add(-2, "jolt", 42, (.45, 1.2), (250, 1100))
def door_steel(r):
    return R(steel(r), r, u(r, 1.9, 2.8), .4, 2800)


@add(3, "jolt", 42, (.35, 1.4), (180, 2400))
def door_slam(r):
    k = u(r, .9, 1.12)
    x = steel(r, k)
    parts = [(0, x), (0, S(1400, 75 * k, 40 * k, 60) * E(1400, 2, 260)), (0, .9 * N(r, 150, 1000, 8000) * E(150, 1, 18)), (0, .8 * S(500, 190 * k, 120 * k, 40) * E(500, 2, 110))]
    if r.random() < .35:
        parts.append((120, .4 * x))
    return R(T(lay(*parts), 1.4), r, 2, .4, 3000)


@add(-3, "story", 4700, (.05, 4.5), (45, 900))
def blast_door(r):
    ms, n = u(r, 2000, 3600), int(r.integers(2, 5))
    motor = (.5 * saw(np.full(n_of(ms), 48.0) * (1 + .03 * slow(r, ms, 1)), 14) + .35 * N(r, ms, 200, 900)) * ease(ms, 180, 60)
    clanks = [(a, .5 * steel(r)) for a in np.sort(r.uniform(100, ms - 300, n))]
    return R(lay((0, .6 * motor), *clanks, (ms, .9 * steel(r)), (ms, .5 * sub_drop(r)), (ms - 200, .15 * N(r, 1400, 2000, 8000) * E(1400, 40, 500))), r, 2.6, .35, 2600)


@add(-5, "story", 1400, (.05, 1.4), (800, 3600))
def handle_rattle(r):
    def one():
        return M(160, ((820, 1, 25), (1650, .7, 25), (2900, .4, 25)), u(r, .95, 1.06)) + .6 * N(r, 160, 2000, 7000) * E(160, 1, 8)
    at = np.r_[0, np.cumsum(r.uniform(60, 140, int(r.integers(4, 9))))]
    return R(lay(*[(a, u(r, .55, 1) * one()) for a in at], *([(at[-1] + 900, one())] if r.random() < .5 else [])), r, .8, .25, 4000)


@add(-9, "small", 760, (.02, .7), (250, 5500))
def key_lock(r):
    at = np.r_[0, np.cumsum(r.uniform(40, 130, int(r.integers(3, 6))))]
    k = semi(r, 2)
    return R(lay(*[(a, .5 * u(r, .5, 1) * N(r, 40, 3000, 9000) * E(40, 1, 5)) for a in at], (at[-1] + 130, M(220, ((240, 1, 40), (610, .7, 40)), k) + .3 * N(r, 220, 1000, 4000) * E(220, 1, 7))), r, .5, .2, 4500)


@add(-6, "story", 300, (.05, .6), (200, 2400))
def bolt_slide(r):
    ms = u(r, 140, 260)
    slide = N(r, ms, 900, 5000) * (.4 + .6 * (np.sin(2 * np.pi * 70 * t_of(ms)) > 0)) * ease(ms, 20, 8)
    return R(lay((0, .45 * slide), (ms, M(400, ((180, 1, 70), (420, .8, 70), (1100, .5, 70)), semi(r, 2)) + .6 * N(r, 400, 1200, 6000) * E(400, 1, 9))), r, .9, .25, 3200)


@add(-8, "small", 190, (.04, .35), (1700, 5000))
def card_reader(r, ok=True):  # ok=False: refused
    k = semi(r, 1)
    if not ok:
        x = triangle(np.full(n_of(75), 1900 * k)) * ease(75, 2, 8)
        return lay((0, x), (120, x))
    return lay((0, (S(140, 2800 * k) + .5 * S(140, 5600 * k)) * E(140, 2, 70) * ease(140, .1, 20)))


@add(-7, "small", 42, (.5, 3.0), (400, 2100))
def elevator(r, wrong=False):
    k = semi(r, 1) * (.944 if wrong else 1)
    ding = .5 * (S(1900, 1320 * k) + .8 * S(1900, 1980 * k * (.985 if wrong else 1))) * E(1900, 3, 500)
    doors = .25 * N(r, 900, 200, 1600) * ease(900, 120, 30)
    return R(lay((0, ding), (0, .35 * M(120, ((1320 * k, 1, 30), (3960, .5, 14)))), (700, doors), (1600, .5 * M(260, ((90, 1, 50), (210, .6, 40))))), r, .9, .2, 3500)


def knuckle(r, k=1.0):
    return M(220, ((118, 1, 40), (236, .6, 30), (520, .35, 18)), k * u(r, .97, 1.03)) + .4 * N(r, 220, 500, 3500) * E(220, 1, 7)


@add(0, "story", 800, (.04, 1.1), (110, 900))
def knock_door(r, n=3, far=False):
    k = semi(r, 2)
    at = times(r, n, 320, .12)
    x = R(lay(*[(a, u(r, .8, 1) * knuckle(r, k)) for a in at]), r, 1.6 if far else .7, .45 if far else .25, 1600 if far else 2600)
    return x


@add(3, "jolt", 3400, (.1, 3.4), (80, 700))
def pound(r, n=None):
    n = n or int(r.integers(3, 5))
    at = np.r_[0, np.cumsum(r.uniform(690, 990, n - 1))]
    def one():
        k = u(r, .94, 1.06)
        return S(600, 128 * k, 70 * k, 30) * E(600, 2, 150) + .3 * M(600, ((300, 1, 70), (640, .7, 70)), k) + .35 * N(r, 600, 300, 2500) * E(600, 1, 20)
    return R(lay(*[(a, db(i) * one()) for i, a in enumerate(at)], *([(at[-1] + 20, .9 * grains(r, 9, 160, 900, 6000, 9))] if r.random() < .5 else [])), r, 1.2, .3, 2200)


# ---- 2.6 devices, media, interface -----------------------------------------------------------------------------------------------
@add(-3, "story", 2100, (.05, 2.3), (1000, 2200))
def phone_bell(r, rings=1, ms=2000):
    k = semi(r, 1)
    t = t_of(ms)
    gate = .2 + .8 * np.exp(-((t * 20) % 1) * 2.2)
    bells = (S(ms, 1050 * k) + .8 * S(ms, 1310 * k) + .2 * S(ms, 2630 * k)) * gate
    ham = lay(*[(a, .25 * N(r, 40, 2000, 6000) * E(40, 1, 5)) for a in np.arange(0, ms - 50, 50)])
    one = lay((0, .5 * bells * ease(ms, 4, 15)), (0, ham), (ms - 15, .3 * M(900, ((1050 * k, 1, 260), (1310 * k, .8, 200)))))
    return R(lay(*[(i * 6000, one) for i in range(rings)]), r, .8, .25, 4000)


@add(-5, "story", 900, (.05, .95), (150, 700))
def phone_buzz(r, n=1):
    f, ms = u(r, 150, 185), u(r, 420, 880)
    def one():
        t = t_of(ms)
        flut = .65 + .35 * np.sin(2 * np.pi * 23 * t)
        return (T(S(ms, f) + .5 * S(ms, 2 * f) + .3 * S(ms, 3 * f), 2.5) * flut + .2 * N(r, ms, 1500, 4000) * (np.sin(2 * np.pi * 23 * t) > .2)) * ease(ms, 12, 25)
    return R(lay(*[(i * 2600, one()) for i in range(n)]), r, .4, .15, 2500)


def line(x):
    """what a telephone line lets through"""
    return bp(x, 300, 3400)


@add(-10, "small", 2100, (0, 2.2), (400, 520))
def phone_ringback(r, n=1, ms=None):
    ms, a = ms or u(r, 1300, 2000), u(r, .7, 1)
    return line(.012 * N(r, n * 6000 - 6000 + ms, 300, 3400) + lay(*[(i * 6000, .5 * (S(ms, 440) + a * S(ms, 480)) * ease(ms, 8, 12)) for i in range(n)]))


@add(-9, "small", 3600, (0, 3.6), (450, 660))
def phone_dead(r, n=4):
    ms = u(r, 470, 530)
    return line(lay(*[(i * 2 * ms, .5 * (S(ms, 480) + S(ms, 620)) * ease(ms, 4, 6)) for i in range(n)]))


@add(-9, "small", 42, (.02, .5), (700, 4200))
def phone_pickup(r):
    return lay((0, N(r, 120, 1000, 6000) * E(120, 1, 10) + .6 * M(120, ((380, 1, 14), (900, .5, 10)))), (u(r, 60, 120), .22 * N(r, 150, 500, 3000) * bell(150, .4)), (u(r, 190, 260), .4 * N(r, 60, 900, 4000) * E(60, 1, 8)))


@add(-7, "small", 300, (.05, .5), (900, 3800))
def radio_squelch(r):
    f = u(r, 1600, 1900)
    return lay((0, .8 * S(40, f) * ease(40, 2, 4)), (55, .5 * N(r, 90, 600, 5000) * ease(90, 2, 2)), (145, .5 * N(r, 420, 600, 5000) * E(420, 1, u(r, 70, 120))))


@add(-10, "small", 1500, (.02, 1.6), (600, 3000))
def radio_tune(r):
    ms = u(r, 1100, 1700)
    q = np.linspace(0, 1, n_of(ms))
    f = 300 + 2300 * (.5 - .5 * np.cos(2 * np.pi * (u(r, 1.6, 2.4) * q + u(r, 0, .3))))
    hole = np.ones(len(q))
    for a in r.uniform(.15, .85, 2):
        hole[(q > a) & (q < a + .06)] = .05
    return lp((.35 * N(r, ms, 400, 4000) * (.6 + .4 * slow(r, ms, 8)) + .45 * np.sin(ph(f)) * slow(r, ms, 5, .2, 1)) * np.convolve(hole, np.ones(48) / 48, "same") * ease(ms, 8, 12), 5000)


@add(-8, "small", 42, (.04, .6), (200, 1700))
def tape_start(r):
    k = semi(r, 2)
    whir = np.sin(ph(glide(500, 60, 240 * k, 90))) * ease(500, 40, 250)
    return lay((0, M(200, ((210, 1, 35), (560, .8, 35), (1300, .5, 35)), k) + .4 * N(r, 200, 1500, 6000) * E(200, 1, 6)), (40, .12 * whir), (60, .05 * N(r, 600, 2000, 9000) * ease(600, 200, 200)))


@add(-8, "small", 760, (.03, .4), (150, 1700))
def tape_stop(r):  # the mixer lets music and voice fall with it
    ms = u(r, 200, 700)
    f = 420 * (1 - np.linspace(0, .97, n_of(ms))) ** 1.3
    return lay((0, .35 * saw(f, 8) * ease(ms, 15, 30)), (ms, M(200, ((210, 1, 35), (560, .8, 35), (1300, .5, 35)), semi(r, 2)) + .4 * N(r, 200, 1500, 6000) * E(200, 1, 6)))


@add(-9, "small", 42, (.05, .8), (80, 4200))
def crt_on(r):
    buzz = saw(np.full(n_of(900), 60.0), 12) * E(900, 5, 300)
    return lay((0, .35 * buzz + .8 * N(r, 900, 1000, 9000) * E(900, 1, 40)), (0, .9 * M(200, ((95 * semi(r, 2), 1, 45),))), (20, .08 * S(900, 4000, 9800, 80) * ease(900, 20, 500)))


@add(-8, "small", 42, (.05, .35), (70, 3500))
def crt_off(r):
    return lay((0, .5 * S(350, 9000, 300, 40) * E(350, 1, 90)), (0, u(r, .6, 1) * N(r, 120, 2000, 8000) * E(120, 1, 15)), (0, .9 * S(300, 70) * E(300, 3, 60)))


@add(-4, "story", 900, (0, .9), (2500, 7000))
def static_wall(r, ms=None):
    ms = ms or u(r, 300, 900)
    return lp(N(r, ms, 500, 10000) * (.65 + .35 * slow(r, ms, 30)) * (.8 + .2 * np.sin(2 * np.pi * 30 * t_of(ms))) * ease(ms, 15, 3), 9000)


@add(-12, "small", 1400, (0, 1.6), (150, 3200))
def tube_flicker(r, pop_end=None):
    parts, at = [], 0
    for _ in range(int(r.integers(5, 9))):
        ms = u(r, 30, 140)
        hum = sum(np.sin(2 * np.pi * 120 * k * t_of(ms)) / k ** .8 for k in range(1, 11))
        parts += [(at, .3 * hum * ease(ms, 2, 3)), (at, .5 * M(90, ((2900, 1, 30), (4300, .6, 30)), u(r, .96, 1.04)))]
        at += ms + u(r, 30, 140)
    return lay(*parts, *([(at, .6 * bulb_pop(r))] if (pop_end if pop_end is not None else r.random() < .4) else []))


def clunk(r, k=1.0):
    hum = np.sin(ph(60 * (1 - np.linspace(0, .5, n_of(900))))) * np.linspace(1, 0, n_of(900)) ** 1.5
    return lay((0, M(500, ((85, 1, 110), (190, .8, 110), (430, .5, 110)), k) + .5 * N(r, 500, 800, 5000) * E(500, 1, 10)), (0, .25 * hum))


@add(0, "jolt", 2200, (.1, 2.6), (60, 700))
def breaker_down(r, n=None):  # bank after bank, each nearer; the last is beside us
    n, gap = n or int(r.integers(3, 5)), u(r, 450, 700)
    return R(lay(*[(i * gap, db(-3 * (n - 1 - i)) * lp(clunk(r, u(r, .94, 1.06)), 900 * 3 ** (i / max(1, n - 1)) * 1.6)) for i in range(n)]), r, 2, .35, 2200)


@add(-3, "story", 4200, (.05, 4.5), (350, 1500))
def alarm_klaxon(r, n=4):
    k, ms = semi(r, 2), u(r, 430, 560)
    x = lay(*[(i * ms, T(saw(np.full(n_of(ms), (420 if i % 2 == 0 else 315) * k), 20), 2) * ease(ms, 15, 12)) for i in range(n)])
    return R(lp(x, 3000), r, 2.5, .4, 3000)


@add(-12, "small", 3200, (0, 3.2), (3000, 7000))
def geiger(r, ms=3000, lo=2, hi=40):
    at, t = [], 0
    while t < ms:
        t += r.exponential(1000 / (lo * (hi / lo) ** (t / ms)))
        at.append(t)
    return lay(*[(a, u(r, .6, 1) * N(r, 14, 2000, 9000) * E(14, .5, 2)) for a in at])


@add(-18, "move", 2200, (0, 2.4), (500, 4500))
def keyboard(r, ms=2000):
    at, parts = 0, []
    while at < ms:
        parts.append((at, u(r, .5, 1) * (N(r, 60, 1500, 7000) * E(60, 1, 7) + .7 * M(60, ((190, 1, 15), (420, .6, 15)), u(r, .9, 1.12)))))
        at += 1000 / u(r, 5, 9) if r.random() > .12 else u(r, 260, 480)
    return R(lay(*parts, (at + 60, 1.2 * M(90, ((160, 1, 22), (360, .7, 18))) + N(r, 90, 1000, 5000) * E(90, 1, 9))), r, .3, .1, 4000)


@add(-11, "small", 1100, (.02, 1.2), (3400, 7000))
def scanner_beep(r, n=None, flat=False):
    f, n = u(r, 3500, 6000), n or int(r.integers(3, 6))
    return lay(*[(i * 290, (S(90, f * (.94 if flat and i == n - 1 else 1)) + .3 * S(90, min(f * 1.5, 11000))) * E(90, 1, 35) * ease(90, .1, 15)) for i in range(n)])


@add(-14, "small", 42, (.03, .12), (700, 1200))
def ui_cursor(r):
    return triangle(np.full(n_of(110), 880 * semi(r, 1))) * E(110, 1, 25)


@add(-14, "small", 130, (.05, .3), (600, 1250))
def ui_ok(r):
    k = semi(r, 1)
    return lay((0, triangle(np.full(n_of(90), 660 * k)) * E(90, 1, 40)), (70, triangle(np.full(n_of(220), 990 * k)) * E(220, 1, 60)))


@add(-14, "small", 42, (.15, .4), (200, 600))
def ui_error(r):
    k = semi(r, 1)
    return (triangle(np.full(n_of(420), 220 * k)) + triangle(np.full(n_of(420), 233 * k))) * E(420, 2, 120)


@add(-18, "small", 600, (.02, .8), (350, 1100))
def text_blip(r, letters=9, voice=None):  # every second letter; voice = pitch of who speaks
    f = voice or u(r, 300, 520)
    return lp(lay(*[(i * 66, square(np.full(n_of(60), f * 2 ** (int(r.integers(-1, 2)) / 12)), 6) * E(60, 1, 18)) for i in range(letters)]), 3000)


# ---- 2.7 body, people, creatures -------------------------------------------------------------------------------------------------
@add(-7, "story", 320, (.02, .2), (1200, 4200))
def gasp(r, who=1.0, ms=None):  # who: 1 man, 1.12 woman, 1.3 child
    ms = ms or u(r, 200, 450)
    t, k = t_of(ms) * 1000, who * semi(r, .7)
    a = ms * .48
    shape = np.where(t < a, (t / a) ** 1.5, 1) * np.clip((ms - t) / 20, 0, 1)
    return (N(r, ms, 900 * k, 1700 * k) + .8 * N(r, ms, 2200 * k, 3600 * k) + .35 * N(r, ms, 4500 * k, 7500 * k)) * shape


@add(-13, "move", 3600, (.05, 3.4), (700, 2400))
def breath_pant(r, n=3, who=1.0):
    gap, parts = u(r, 950, 1200), []
    for i in range(n):
        shake = lambda ms: 1 - .2 * (.5 + .5 * np.sin(2 * np.pi * 9 * t_of(ms)))  # noqa: E731
        parts += [(i * gap, N(r, 350, 800 * who, 3000 * who) * bell(350, .6) * shake(350)), (i * gap + 460, .7 * N(r, 450, 400 * who, 1800 * who) * bell(450, .3) * shake(450))]
    return lay(*parts)


@add(-14, "move", 400, (.02, 4), (700, 3000))
def breath_hold(r, who=1.0, ms=None):
    hold = ms or u(r, 1500, 3000)
    out = N(r, 700, 500 * who, 1600 * who) * bell(700, .25) * (.7 + .3 * np.sin(2 * np.pi * 10 * t_of(700)))
    return lay((0, .5 * gasp(r, who)), (300 + hold, .35 * out))


@add(-14, "move", 130, (.05, .3), (130, 900))
def swallow(r):
    gap, k = u(r, 75, 120), semi(r, 2)
    return lay((0, S(180, 260 * k, 140 * k, 25) * E(180, 4, 30) + .15 * N(r, 180, 1000, 3000) * E(180, 3, 20)), (gap, .8 * S(140, 190 * k, 310 * k, 20) * E(140, 4, 25) + .1 * N(r, 140, 1000, 3000) * E(140, 3, 15)))


def snarl(r, ms, f0, size=1.0):
    f = f0 * (1 + .04 * slow(r, ms, 40, -1, 1)) * (1 + .15 * slow(r, ms, 2, -1, 1))
    am = .55 + .45 * np.sin(ph(slow(r, ms, 3, 23, 32)))
    x = reson(saw(f, 60, .6), [(240 * size, 2.2, 1), (620 * size, 2.5, .8), (1400 * size, 3, .45)])
    return T((x / (np.abs(x).max() + 1e-9) + .3 * .35 * N(r, ms, 300, 2000)) * am, 2.5)


@add(-3, "story", 1500, (.05, 1.6), (150, 1100))
def growl(r, size=None):
    ms, size = u(r, 1200, 2000), size or u(r, .8, 1.1)
    return lay((0, snarl(r, ms, u(r, 52, 68) * size, size) * ease(ms, 250, 350)), (ms - 250, .3 * N(r, 420, 400, 1800) * bell(420, .3)))


@add(-5, "story", 900, (.02, 1.3), (700, 2600))
def throat_click(r):
    n, rate, at = int(r.integers(8, 21)), u(r, 24, 35), [0]
    for i in range(n - 1):
        at.append(at[-1] + 1000 / (rate + (18 - rate) * i / n) * u(r, .85, 1.15))
    x = lay(*[(a, u(r, .6, 1) * N(r, 40, 700, 3500) * E(40, 1, 4)) for a in at], (at[-1] + 60, np.zeros(200)))
    return R(reson(x, [(900, 3, 1), (2100, 4, .7)]), r, .6, .2, 3000)


@add(-4, "story", 1900, (.3, 3.5), (100, 700))
def roar_far(r):
    ms, cut = 1800, u(r, 500, 1500)
    q = np.linspace(0, 1, n_of(ms))
    x = sum(reson(saw((140 - 50 * q) * d * (1 + .03 * slow(r, ms, 30, -1, 1)), 40, .6), [(300, 2, 1), (700, 2.4, .8), (1300, 3, .4)]) for d in (1, 1.03, .76))
    x = T(x * (.7 + .3 * np.sin(2 * np.pi * 27 * t_of(ms))) * bell(ms, .3, 1.2), 1.8)
    return R(lp(x, cut), r, 4, .7, cut * 1.1)


@add(-8, "story", 700, (.05, .9), (350, 2300))
def wet_move(r):
    parts = []
    for a in r.uniform(0, 600, int(r.integers(6, 13))):
        f = u(r, 200, 320)
        parts += [(a, u(r, .5, 1) * S(110, f, f * 2.8, 15) * E(110, 3, 18)), (a + u(r, 0, 25), .5 * u(r, .5, 1) * N(r, 160, 500, 2500) * E(160, 6, 30))]
    return R(lay(*parts), r, .6, .2, 2800)


@add(-13, "drone", 3000, (.02, 3.5), (1200, 4200))
def whisper_mass(r, ms=3000):
    out = np.zeros((n_of(ms), 2))
    n = int(r.integers(6, 11))
    for i in range(n):
        hz = u(r, 4, 6)
        gate = np.clip(slow(r, ms, hz * 2) * 2.2 - .6, 0, 1) ** 1.3
        x = (.5 * N(r, ms, 1500, 6000) + 1.2 * sweep(r, slow(r, ms, hz, 900, 2600), .35)) * gate * ease(ms, 400, 500 if i else 60)
        out += pan(x * (1 if i else 1.15), u(r, -.6, .6))
    return out


@add(-5, "story", 420, (.15, .8), (1200, 3600))
def crowd_gasp(r, n=None):
    return R(lay(*[(a, u(r, .5, 1) * gasp(r, r.choice([1, 1, 1.12, 1.12, 1.3]))) for a in r.uniform(0, 130, n or int(r.integers(7, 13)))]), r, 1.2, .35, 3500)


@add(-18, "drone", 5000, (.02, 5), (200, 1100))
def crowd_murmur(r, ms=5000, n=12, stop=False):
    x = np.zeros(n_of(ms))
    for _ in range(n):
        f = u(r, 95, 220) * (1 + slow(r, ms, 3, -.09, .09))
        voiced = reson(saw(f, 24, .9), [(u(r, 350, 750), 3, 1), (u(r, 950, 1900), 4, .5)])
        x += voiced * np.clip(slow(r, ms, u(r, 4, 6) * 1.5) * 2 - .5, 0, 1) * np.clip(slow(r, ms, .5) * 3 - .8, 0, 1)
    return R(lp(x, 2000) * ease(ms, 600, 12 if stop else 800), r, 1, .35, 2000)


@add(-3, "story", 420, (.5, 2.4), (450, 1600))
def scream_far(r, man=False, cut=None):
    ms, k = u(r, 550, 850), (.55 if man else 1) * semi(r, 2)
    q = np.linspace(0, 1, n_of(ms))
    f = np.interp(q, [0, .35, 1], [480, 760, 520]) * k * (1 + .025 * np.sin(2 * np.pi * 7 * t_of(ms)))
    x = (reson(saw(f, 16, .8), [(900, 1.6, 1), (1700, 2.5, .7)]) * 1.2 + .1 * N(r, ms, 1500, 4000)) * ease(ms, 25, 15 if (cut if cut is not None else r.random() < .4) else 180)
    return R(lp(T(x, 1.6), 1800), r, 3, .6, 1800)


# ---- 2.8 the world ---------------------------------------------------------------------------------------------------------------
def shards(r, n, scale=160, lo=2300, hi=8200):
    return lay(*[(min(1500, a), u(r, .1, .5) * S(90 + 4 * d, u(r, lo, hi)) * E(90 + 4 * d, .5, d)) for a, d in zip(r.exponential(scale, n), r.uniform(15, 70, n))])


@add(-2, "jolt", 42, (.15, .9), (2500, 6500))
def glass_break(r):
    k = semi(r, 2)
    return R(lay((0, .9 * N(r, 130, 2000, 10000) * E(130, 1, 12) + .9 * S(130, 210 * k, 120 * k, 30) * E(130, 2, 40)), (4, shards(r, int(r.integers(14, 41))))), r, .7, .2, 7000)


@add(-1, "jolt", 42, (.03, .4), (400, 5500))
def bulb_pop(r):
    k = semi(r, 3)
    return lay((0, .6 * N(r, 90, 1000, 9000) * E(90, 1, 10) + S(90, 420 * k, 160 * k, 15) * E(90, 1, 25)), (8, .6 * shards(r, int(r.integers(4, 9)), 70)))


MATERIAL = {"tray": ((340, 1, 90), (910, .8, 140), (2150, .5, 120), (4100, .25, 70)), "wood": ((150, 1, 45), (380, .6, 30), (900, .25, 15)), "torch": ((420, 1, 40), (1250, .6, 35), (2700, .35, 25)), "cup": ((1150, 1, 40), (2600, .7, 35), (4700, .3, 22)), "book": ((95, 1, 45), (230, .5, 25))}


@add(-3, "story", 42, (.15, 1.1), (100, 3200))
def object_drop(r, of=None):
    rows, n = MATERIAL[of or str(r.choice(["tray", "wood", "torch"]))], int(r.integers(3, 7))
    at, gap = [0], u(r, 180, 240)
    for _ in range(n - 1):
        at.append(at[-1] + gap)
        gap *= .58
    return R(lay(*[(a, .55 ** i * (M(500, rows, u(r, .96, 1.05)) + .5 * N(r, 500, 800, 6000) * E(500, 1, 9))) for i, a in enumerate(at)]), r, .8, .22, 3600)


@add(-3, "story", 42, (.2, .8), (60, 500))
def body_fall(r):
    k = semi(r, 2)
    a = S(600, 95 * k, 50 * k, 40) * E(600, 5, 130) + .5 * N(r, 600, 150, 1000) * E(600, 4, 60)
    return R(lay((0, a), (u(r, 140, 200), .5 * a), (30, .15 * cloth(r))), r, .8, .2, 1600)


@add(-8, "story", 900, (.05, 1.0), (1300, 4600))
def chain(r, n=None):
    at = np.sort(r.uniform(0, u(r, 600, 900), n or int(r.integers(10, 26))))
    x = lay(*[(a, u(r, .3, 1) * (M(200, ((1300, 1, 40), (2300, .7, 40), (3700, .5, 40), (5200, .3, 40)), u(r, .92, 1.1)) + .3 * N(r, 200, 2500, 8000) * E(200, .5, 4))) for a in at])
    return R(x, r, .8, .2, 5000)


def drop(r):
    f = u(r, 600, 820)
    return S(220, f, f * 2.14, 18) * E(220, 2, 40)


@add(-16, "story", 42, (.1, .8), (800, 1900))
def drip(r):
    return R(lay((0, drop(r)), *([(u(r, 90, 160), .3 * drop(r))] if r.random() < .4 else [])), r, 2, .5, 4000)


@add(1, "jolt", 1400, (.3, 4.5), (40, 1500))
def thunder_near(r):
    late, ms = u(r, 120, 260), 4000
    crack = N(r, 300, 1000, 9000) * E(300, 1, 40)
    roll = N(r, ms, 36, 140) * (.3 + .7 * slow(r, ms, 1.3)) * ease(ms, 50, 2200) * np.exp(-t_of(ms) / 2.5) + .25 * N(r, ms, 140, 500) * ease(ms, 30, 3000) * slow(r, ms, 3)
    return lay((0, u(r, .6, 1) * crack), (20, .5 * grains(r, 10, 200, 700, 6000, 16)), (late, 1.3 * roll))


@add(-11, "story", 1500, (.3, 1.8), (200, 1000))
def gust(r):
    ms, f = u(r, 1500, 2300), u(r, 700, 1100)
    return (N(r, ms, 150, 900) * (.7 + .3 * slow(r, ms, 4)) + .1 * 3 * bp(N(r, ms, 300, 3000), f * .96, f * 1.04, 1) * slow(r, ms, 2)) * bell(ms, .45, 1.6)


@add(-14, "drone", 2600, (0, 2.6), (3000, 5200))
def insects_stop(r, ms=2500):  # crickets, then not
    x = crickets(r, ms)
    return np.r_[x * ease(ms, 300, 30), np.zeros(n_of(1200))]


def crickets(r, ms, n=4):
    t = t_of(ms)
    return sum(np.sin(2 * np.pi * u(r, 3800, 4600) * t) * np.clip(np.sin(2 * np.pi * u(r, 15, 30) * t), 0, 1) * (slow(r, ms, .7) > .35) * slow(r, ms, 1.5, .4, 1) for _ in range(n))


@add(3, "jolt", 42, (.15, 1.6), (200, 2800))
def gunshot(r, n=1, outdoor=None):
    far = outdoor if outdoor is not None else r.random() < .5
    def one():
        x = T(N(r, 350, 200, 10000) * E(350, .5, 25) * .5 + S(350, 180, 55, 20) * E(350, 1, 90), 3)
        return lay((0, x), (70, .25 * lp(x, 2500)))
    return R(lay(*[(a, one()) for a in (times(r, n, 260, .25))]), r, 2.5 if far else 1.4, .45, 3000)


COUNT = len(CATALOG) - 2  # ui_cursor, ui_ok and ui_error are one line of the study's table


# ---- what the pictures ask for by name and the table does not have ------------------------------------------------------------------
@add(-10, "story", 900, (.03, 1.1), (250, 1500))
def wood_creak(r):
    ms = u(r, 350, 800)
    return R(creak(r, ms, 60, 120, (12, 34)), r, .5, .2, 2400)


@add(3, "jolt", 21, (.25, 1.2), (150, 1600))
def jolt(r):  # the small scare: bright edge, body that a phone can play, no cluster
    k = semi(r, 3)
    x = .9 * N(r, 90, 1500, 8000) * E(90, 1, 10), S(900, 210 * k, 120 * k, 40) * E(900, 2, 170), .5 * S(900, 297 * k, 170 * k, 40) * E(900, 2, 120), .7 * S(900, 90, 50, 60) * E(900, 3, 200)
    return R(T(lay(*[(0, a) for a in x]), 1.5), r, 1.1, .3, 3500)


@add(2, "jolt", 420, (.4, 2.5), (120, 2600))
def shelf_crash(r):
    bangs = [(0, 1.3 * (S(700, 120, 62, 30) * E(700, 2, 130) + .5 * N(r, 700, 250, 3500) * E(700, 1, 30)))]
    for a in np.sort(r.uniform(20, 700, int(r.integers(8, 15)))):
        bangs.append((a, u(r, .15, .6) * (M(300, MATERIAL[str(r.choice(["book", "wood", "cup", "book"]))], u(r, .85, 1.15)) + .4 * N(r, 300, 600, 5000) * E(300, 1, 10))))
    return R(lay(*bangs, (120, .3 * shards(r, 9, 260))), r, 1, .28, 3600)


@add(-3, "story", 42, (.15, .9), (100, 1300))
def chair_fall(r):
    k = semi(r, 2)
    a = M(300, ((140, 1, 50), (330, .7, 35), (760, .35, 20)), k) + .4 * N(r, 300, 400, 3000) * E(300, 1, 14)
    return R(lay((0, a), (u(r, 90, 140), .55 * a), (u(r, 220, 300), .3 * a)), r, .7, .22, 2800)


@add(-9, "story", 800, (.03, 1.0), (250, 1900))
def chair_scrape(r):
    ms = u(r, 350, 750)
    f = u(r, 150, 230) * (1 + slow(r, ms, 6, -.12, .12))
    return R((.8 * reson(saw(f, 24, .6), [(420, 3, 1), (980, 4, .7), (1900, 5, .4)]) + .25 * N(r, ms, 300, 2200)) * (.5 + .5 * slow(r, ms, 25)) * ease(ms, 30, 60), r, .6, .2, 2800)


@add(-4, "story", 60, (.05, .8), (900, 4600))
def chain_snap(r):
    k = semi(r, 2)
    ping = M(400, ((620, 1, 50), (1480, .9, 90), (2900, .6, 70), (4700, .3, 40)), k) + .9 * N(r, 400, 1500, 9000) * E(400, .5, 9)
    return R(lay((0, ping), (40, .35 * chain(r, 8))), r, .9, .25, 5000)


@add(3, "jolt", 130, (.3, 1.8), (300, 4500))
def chandelier_crash(r):
    body = S(700, 110, 56, 30) * E(700, 2, 150) + .5 * M(700, ((240, 1, 200), (610, .7, 220), (1340, .4, 160)), u(r, .9, 1.1)) + .6 * N(r, 700, 800, 8000) * E(700, 1, 25)
    return R(lay((0, 1.3 * body), (6, .8 * shards(r, 44, 260)), (u(r, 150, 210), .35 * body)), r, 1.6, .32, 6000)


@add(-11, "story", 260, (.05, .5), (400, 2800))
def drawer_open(r, steel_=False):
    ms = u(r, 180, 280)
    x = N(r, ms, 300, 4000 if steel_ else 2000) * (.6 + .4 * slow(r, ms, 40)) * ease(ms, 30, 20)
    end = M(200, ((210, 1, 60), (560, .8, 80), (1420, .5, 70)) if steel_ else ((160, 1, 35), (380, .5, 22)), semi(r, 2))
    return R(lay((0, .35 * x), (ms - 10, end + .3 * N(r, 200, 800, 5000) * E(200, 1, 8))), r, .5, .2, 3200)


@add(-9, "story", 260, (.05, .7), (300, 3200))
def drawer_open_steel(r):
    return drawer_open(r, True)


@add(2, "jolt", 200, (.15, 1.2), (150, 2000))
def drawers_slam(r):
    def one():
        return M(500, ((130, 1, 70), (290, .8, 90), (720, .6, 110), (1650, .3, 80)), u(r, .92, 1.1)) + .7 * N(r, 500, 700, 6000) * E(500, 1, 12)
    return R(lay(*[(a, u(r, .6, 1) * one()) for a in np.sort(np.r_[0, r.uniform(8, 110, 3)])]), r, 1.1, .3, 3500)


@add(-8, "story", 130, (.03, .5), (1800, 6500))
def glass_crack(r):
    at = np.r_[0, np.cumsum(r.exponential(45, int(r.integers(3, 7))))]
    return R(lay(*[(a, (u(r, .3, .75) if a else 1.2) * (N(r, 50, 2000, 9000) * E(50, .5, 6) + .5 * S(50, u(r, 2600, 5200)) * E(50, .5, 12))) for a in at]), r, .5, .18, 7000)


@add(-10, "story", 900, (.05, 1.5), (2500, 7000))
def glass_fall(r):
    return R(shards(r, int(r.integers(12, 24)), 320), r, .7, .2, 7000)


@add(-6, "story", 60, (.15, 1.1), (100, 1100))
def lamp_clunk(r):
    k = semi(r, 2)
    return R(clunk(r, k), r, 1.4, .3, 2400)


@add(-9, "small", 60, (.05, .4), (120, 1500))
def stamp(r):  # a rubber stamp on a desk
    k = semi(r, 2)
    return R(lay((0, S(200, 150 * k, 85 * k, 20) * E(200, 2, 40) + .5 * N(r, 200, 400, 3500) * E(200, 1, 12)), (u(r, 90, 140), .2 * N(r, 60, 800, 3000) * E(60, 4, 15))), r, .4, .15, 2600)


@add(-13, "move", 1500, (0, 1.8), (700, 4800))
def typewriter(r, ms=1400, end=None):
    at, parts = 0, []
    while at < ms:
        parts.append((at, u(r, .6, 1) * (N(r, 70, 1800, 8000) * E(70, .5, 6) + .8 * M(70, ((330, 1, 16), (1250, .6, 12), (2600, .3, 9)), u(r, .95, 1.06)))))
        at += u(r, 110, 210) if r.random() > .1 else u(r, 300, 450)
    if end if end is not None else r.random() < .3:
        parts.append((at + 120, .35 * M(900, ((2350, 1, 260), (4720, .3, 120)))))
    return R(lay(*parts), r, .4, .14, 4500)


@add(-11, "small", 60, (.03, .3), (500, 4600))
def ticket_punch(r):
    return lay((0, N(r, 80, 1500, 8000) * E(80, .5, 6) + .7 * M(80, ((480, 1, 14), (1300, .6, 10)), semi(r, 2))), (u(r, 55, 80), .6 * N(r, 60, 1200, 6000) * E(60, .5, 5)))


@add(-15, "drone", 900, (0, 1.6), (100, 700))
def xray_hum(r, ms=1200):
    return (saw(np.full(n_of(ms), 120.0 * semi(r, .3)), 8) * ease(ms, 90, 40)) + .05 * N(r, ms, 1000, 4000) * ease(ms, 90, 40)


@add(-18, "move", 1300, (0, 1.4), (1200, 5000))
def pencil(r):
    return lay(*[(a, u(r, .4, 1) * N(r, 150, 1300, 6000) * bell(150, u(r, .3, .7), 1)) for a in times(r, int(r.integers(5, 9)), 170, .3)])


@add(-12, "story", 2100, (.03, 2), (300, 3000))
def machine_dial(r):  # a rotary dial, or a wheel that ticks round
    return R(lay(*[(a, N(r, 30, 900, 4500) * E(30, .5, 4) + .5 * M(30, ((420, 1, 9),))) for a in times(r, int(r.integers(5, 10)), 95, .06)]), r, .4, .15, 3000)


@add(-13, "move", 700, (.05, .8), (400, 1800))
def sigh(r, who=1.0):
    ms = u(r, 800, 1200)
    return (N(r, ms, 400 * who, 1600 * who) + .25 * N(r, ms, 2000 * who, 3200 * who)) * bell(ms, .22, 1.3)


@add(0, "story", 60, (.03, .6), (100, 900))
def knock_one(r, far=False):
    return R(knuckle(r, semi(r, 1)), r, 1.6 if far else .7, .45 if far else .25, 1600 if far else 2600)


@add(-5, "small", 42, (.05, .5), (2500, 6500))
def appliance_beep(r, n=1):  # the harmless one that comes before the real one (R9): microwave, oven
    f = u(r, 2600, 5600)
    return lay(*[(i * 420, (S(260, f) + .15 * S(260, min(2 * f, 11000))) * E(260, 15, 260) * ease(260, .1, 40)) for i in range(n)])


@add(-4, "story", 4200, (.05, 1.5), (200, 1700))
def door(r):  # opens slowly, and shuts
    x = door_wood_open(r)
    return lay((0, .6 * x), (len(x) * 1000 / SR - 300, 1.2 * door_wood_close(r)))


@add(-11, "move", 3300, (.05, 3.3), (200, 1600))
def steps(r, n=5, gap=540):
    k = semi(r, 2)
    return lay(*[(a, db(u(r, -3, 0)) * step_concrete(r, k * u(r, .97, 1.03))) for a in times(r, n, gap, .07)])


@add(-8, "move", 3700, (.05, 3.7), (100, 1300))
def heavy_steps(r, n=4):
    k = .62 * semi(r, 1)
    return lay(*[(a, db(u(r, -2, 0)) * (lay((0, lp(step_concrete(r, k), 1800)), (0, .5 * S(260, 72, 44, 30) * E(260, 3, 60))))) for a in times(r, n, 860, .08)])


@add(-3, "story", 200, (.1, .9), (200, 3500))
def cat_knock(r):  # something small goes off a shelf
    return object_drop(r, str(r.choice(["cup", "torch", "wood"])))


@add(-9, "small", 90, (.02, .25), (700, 4500))
def lamp_switch(r):
    k = semi(r, 2)
    return lay((0, .9 * N(r, 50, 1200, 7000) * E(50, .5, 5) + .5 * M(50, ((1250, 1, 8), (420, .6, 12)), k)), (u(r, 40, 65), .7 * N(r, 60, 900, 5000) * E(60, .5, 7) + .4 * M(60, ((640 * k, 1, 12),))))


@add(-16, "move", 300, (.02, .35), (1500, 5500))
def pen_tick(r):  # a mark on paper: short stroke, long stroke
    return lay((0, .6 * N(r, 70, 1400, 6000) * bell(70, .4)), (u(r, 90, 120), N(r, 140, 1700, 7000) * bell(140, .35)))


@add(-14, "move", 500, (.1, .8), (900, 4500))
def paper_slide(r):
    ms = u(r, 480, 700)
    return N(r, ms, 900, 5000) * bell(ms, .3) * (.6 + .4 * slow(r, ms, 14))


@add(-8, "small", 160, (.04, .5), (150, 1500))
def latch(r):
    k = semi(r, 2)
    return R(lay((0, M(260, ((150, 1, 50), (390, .6, 30)), k) + .5 * N(r, 260, 300, 2000) * E(260, 1, 14)), (u(r, 90, 130), .6 * N(r, 60, 1200, 5500) * E(60, .5, 8))), r, .5, .18, 3000)


@add(-12, "story", 300, (.05, .6), (150, 1700))
def door_soft(r):  # closed with care
    return R(lay((0, .5 * N(r, 320, 160, 800) * bell(320, .5)), (u(r, 240, 300), .5 * door_wood_close(r)[:n_of(400)] * ease(400, .1, 120))), r, .6, .2, 2200)


def heart_bed(r, seconds, period=(1.8, 1.3), pair=.5):
    """fear that carries a minute (R21): pairs, the period goes from..to, every beat a little different"""
    t, parts = .05, []
    while t < seconds - .9:
        q = t / seconds
        two = (pair or u(r, .45, .55)) * 1000 * u(r, .96, 1.04)
        y, more = heartbeat(r, two) * db(u(r, -1, 1)), db(-10 + 4 * q) * np.sqrt(2)  # (10 dB under the low one, 4 dB nearer by the end)
        y = lay((0, y), (0, more * knuckle(r)), (two, .75 * more * knuckle(r, .92)))
        parts.append((t * 1000, y))
        t += (period[0] + (period[1] - period[0]) * q) * u(r, .97, 1.03)
    x = lay(*parts) if parts else np.zeros(n_of(seconds * 1000))
    x = np.pad(x, (0, max(0, n_of(seconds * 1000) - len(x))))[:n_of(seconds * 1000)]
    return x * ease(seconds * 1000, min(6000, seconds * 300), min(2000, seconds * 200))
