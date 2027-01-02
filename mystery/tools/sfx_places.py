"""The 12 place beds of qa/study/SOUND.md 2.8 and which place of pixelcore/sets/places sounds like which bed.
A bed is two layers of different length, so that it does not come round as one loop, and something single every 8 to 25 s (R19, R20, R22).
PLACES[name](r, seconds) -> (layers [(mono, weight)], event(r) -> mono or None, (least, most) seconds between events, event level over the bed in dB)."""
import numpy as np

import sfx_catalog as c
from sfx_catalog import E, M, N, R, S, SR, bp, lay, lp, n_of, slow, t_of

PLACES = {}


def place(f):
    PLACES[f.__name__] = f
    return f


def hum(s, hz, amps=(1, .55, .2)):
    """mains hum that fits the loop"""
    t = np.arange(int(s * SR)) / SR
    return sum(a * np.sin(2 * np.pi * round(hz * (i + 1) * s) / s * t) for i, a in enumerate(amps))


def air(r, s, lo, hi, least=.75, hz=.15):
    return N(r, s * 1000, lo, hi) * slow(r, s * 1000, hz, least, 1)


def dots(r, s, rate, make):
    """many small things: rate a second"""
    x = np.zeros(int(s * SR))
    for a in r.uniform(0, s - .6, max(1, int(s * rate))):
        y = make()
        i = int(a * SR)
        x[i:i + len(y)] += y[:len(x) - i]
    return x


@place
def office(r):
    return [(hum(41, 60), .5), (air(r, 41, 150, 700), .8), (air(r, 53, 300, 1800, .6), .22)], lambda: lp(c.phone_bell(r, 1, 1400), 900) if r.random() < .4 else lp(c.page_flip(r), 2500), (12, 25), 5


@place
def corridor(r):
    return [(air(r, 43, 90, 520, .7), 1), (hum(43, 50), .3), (air(r, 53, 400, 1600, .4, .1), .15)], lambda: R(lp(c.door_wood_close(r), 700), r, 2.6, .8, 900), (14, 25), 4


@place
def cell(r):  # containment: a low tone one feels, a tube, water in the wall
    tube = hum(41, 120, (1, .8, .6, .5, .4, .3)) * slow(r, 41000, 1.2, .5, 1)
    return [(hum(41, 38, (1, .3)), 1), (tube, .14), (air(r, 53, 60, 260), .6)], lambda: lp(N(r, 1800, 250, 1400) * c.bell(1800, .3), 1100), (11, 25), 4


@place
def server(r):
    whine = np.sin(2 * np.pi * np.round(210 * 41) / 41 * np.arange(41 * SR) / SR)
    return [(air(r, 41, 300, 2500, .92), 1), (whine, .25), (air(r, 53, 80, 300, .9), .5)], lambda: lay(*[(a, .6 * N(r, 40, 1200, 5000) * E(40, 1, 6)) for a in np.cumsum(r.uniform(40, 160, 7))]), (8, 20), 3


@place
def medical(r):
    s = 40
    q = np.arange(s * SR) / SR
    pump = N(r, s * 1000, 180, 1300) * np.clip(np.sin(2 * np.pi * .3 * q), 0, 1) ** 1.5
    beeps = np.zeros(s * SR)
    for a in np.arange(.4, s - .5, 1.0):
        y = S(110, 900) * c.ease(110, 12, 30)
        beeps[int(a * SR):int(a * SR) + len(y)] += y
    return [(air(r, 53, 120, 600, .85), .8), (pump, .5), (lp(beeps, 1800), .22)], lambda: lp(c.cloth(r), 2400), (12, 25), 3


@place
def sewer(r):  # a big pipe: the water lies under the voice, 150 to 600 Hz
    flow = air(r, 41, 150, 600, .6, .4)
    return [(flow, .9), (air(r, 53, 40, 180), .7)], lambda: R(lay((0, c.drop(r)), (c.u(r, 200, 900), .6 * c.drop(r))), r, 2.6, .8, 2600), (3, 11), 6


@place
def duct(r):  # one crawls in it: near walls, dry, next to no water
    return [(air(r, 41, 70, 260, .8, .2), 1), (air(r, 53, 260, 520, .3, .15), .2)], lambda: lay((0, .8 * lp(c.drop(r), 1400)), (c.u(r, 90, 240), .3 * M(120, ((410, 1, 30), (620, .5, 18))))), (9, 19), 3


@place
def shaft(r):  # a tall tunnel: water falls somewhere at the far end, and it goes up a long way
    fall = air(r, 47, 180, 650, .75, .5) * slow(r, 47000, .07, .45, 1)
    return [(fall, .8), (air(r, 53, 35, 140), .9)], lambda: R(lay((0, c.drop(r)), (c.u(r, 500, 1400), .5 * c.drop(r))), r, 4.2, 1, 1800), (6, 14), 5


@place
def forest(r):
    return [(c.crickets(r, 41000, 4), .5), (air(r, 53, 900, 4200, .15, .25), .35), (air(r, 53, 70, 320, .4), .6)], lambda: lp(c.step_leaves(r), 2600) if r.random() < .5 else owl(r), (10, 25), 6


@place
def town(r):
    return [(air(r, 41, 60, 300, .5, .1), 1), (air(r, 53, 300, 900, .3, .12), .2)], lambda: dog(r), (18, 25), 5


@place
def house(r):
    tick = np.zeros(40 * SR)
    for i in range(40):
        y = (.7 if i % 2 else 1) * (N(r, 30, 1500, 4500) * E(30, .5, 4) + .5 * M(30, ((900, 1, 6),)))
        tick[i * SR:i * SR + len(y)] += y
    return [(hum(41, 50, (1, .8, .1)) * slow(r, 41000, .1, .55, 1), .8), (air(r, 53, 90, 500, .8), .6), (tick, .25)], lambda: lp(c.wood_creak(r), 900), (14, 25), 4


@place
def car(r):
    s = 41
    f = 90 * (1 + .03 * slow(r, s * 1000, .3, -1, 1))
    motor = c.saw(f, 6, 1.2)
    tick = np.zeros(53 * SR)
    for a in np.arange(20, 26, .68):  # the indicator, for a while
        for o, k in ((0, 1), (.34, .7)):
            y = k * (N(r, 25, 1200, 4000) * E(25, .5, 4))
            i = int((a + o) * SR)
            tick[i:i + len(y)] += y
    return [(air(r, s, 40, 250, .8, .4), 1), (motor[:s * SR], .35), (air(r, 53, 300, 1500, .6, .3), .18), (tick, .15)], lambda: S(260, 75, 48, 40) * E(260, 6, 55) + .2 * N(r, 260, 100, 500) * E(260, 6, 40), (8, 20), 4


@place
def rig(r):
    s = 40
    swell = .5 + .5 * np.sin(2 * np.pi * .1 * np.arange(s * SR) / SR)
    return [(N(r, s * 1000, 50, 600) * (.35 + .65 * swell), 1), (N(r, s * 1000, 800, 3000) * swell ** 4, .15), (hum(41, 50), .25)], lambda: groan(r), (12, 18), 3


@place
def line(r):  # telephone or tape: nothing of a room
    return [(bp(N(r, 41000, 300, 3400), 300, 3400), 1), (hum(41, 60, (1, .3, .25)), .35)], lambda: .5 * N(r, 20, 700, 3000) * E(20, .5, 3), (4, 14), 3


def owl(r):
    f = c.u(r, 340, 420)
    note = lambda ms: np.sin(c.ph(f * (1 - .06 * np.linspace(0, 1, n_of(ms)) ** 2))) * c.ease(ms, 50, 120)  # noqa: E731
    return R(lay((0, .7 * note(260)), (420, note(520))), r, 2, .6, 1500)


def dog(r):
    def bark():
        ms = 170
        f = np.interp(np.linspace(0, 1, n_of(ms)), [0, .3, 1], [330, 520, 300]) * c.semi(r, 1)
        return c.reson(c.saw(f, 14, .7), [(650, 2, 1), (1250, 3, .5)]) * c.ease(ms, 8, 90)
    return R(lp(lay(*[(a, bark()) for a in c.times(r, int(r.integers(2, 5)), 420, .25)]), 1100), r, 2, .7, 1200)


def groan(r):
    ms, f = c.u(r, 1800, 3200), c.u(r, 70, 120)
    x = c.saw(f * (1 + .06 * slow(r, ms, .8, -1, 1)), 20, 1.1)
    return R(c.reson(x, [(210, 6, 1), (490, 8, .7), (1130, 9, .3)]) * c.bell(ms, .4, 1.4), r, 2.5, .5, 1500)


def render(name, r, n):
    """n samples, mono pair (middle, side): the side is the same bed from another moment, for a little width (R28)"""
    layers, event, every, over = PLACES[name](r)
    out = np.zeros((2, n + 2 * SR))
    for x, k in layers:
        f = 2 * SR
        x = x / (np.sqrt(np.mean(x ** 2)) + 1e-12)
        ramp = np.linspace(0, 1, f)
        loop = x[:-f].copy()
        loop[:f] = loop[:f] * np.sqrt(ramp) + x[-f:] * np.sqrt(1 - ramp)
        long = np.tile(loop, (n + 2 * SR) // len(loop) + 2)
        for i, off in enumerate((0, int(len(loop) * .43))):
            out[i] += k * long[off:off + n + 2 * SR]
    out /= np.sqrt(np.mean(out[0] ** 2)) + 1e-12
    t = c.u(r, 4, 9)
    while t < n / SR:
        y = event()
        if y.ndim > 1:
            y = y.mean(1)
        step = np.sqrt(np.convolve(y ** 2, np.ones(504) / 504, "same").max()) + 1e-12
        y = y / step * 10 ** ((over + c.u(r, -3, 1)) / 20) * c.ease(len(y) * 1000 / SR, .5, 30)[:len(y)]
        i, side = int(t * SR), c.u(r, -.4, .4)
        y = y[:n + 2 * SR - i]
        out[0, i:i + len(y)] += y
        out[1, i:i + len(y)] += side * y
        t += c.u(r, *every)
    return lp(out, 6000)[:, :n].astype(np.float32)


def size_of(bed, high):
    """the bed of a place that is built in several sizes: high: metres (the place's own `high` in scene.js)"""
    return bed if bed != "sewer" or not high else "duct" if high < 2.3 else "shaft" if high > 3.8 else bed


# kinds of pixelcore/sets/places (and a few words of a script) -> (bed, what one walks on when the place does not say)
OF_PLACE = {
    "ward": ("medical", "lino"), "operating_room": ("medical", "tile"), "lab": ("server", "lino"), "office": ("office", "carpet"), "archive": ("office", "concrete"),
    "corridor": ("corridor", "concrete"), "cell_block": ("cell", "concrete"), "cafeteria": ("office", "lino"), "control_room": ("server", "lino"), "interview_room": ("cell", "concrete"), "morgue": ("cell", "tile"),
    "home_kitchen": ("house", "plank"), "living_room": ("house", "carpet"), "bedroom": ("house", "plank"), "inn": ("house", "plank"), "shop_store": ("office", "plank"), "department_store": ("office", "marble"),
    "church_convent": ("hall", "slate"), "bakery_kitchen": ("house", "tile"), "bar_diner": ("house", "plank"), "school_classroom": ("office", "plank"), "theater_opera": ("hall", "carpet"), "museum_gallery": ("corridor", "marble"), "radio_station": ("office", "carpet"),
    "forest": ("forest", "leaves"), "farm": ("night", "soil"), "field": ("night", "grass"), "snow": ("wind", "snow"), "mountain_pass": ("wind", "gravel"), "desert": ("wind", "sand"), "jungle_island": ("forest", "leaves"),
    "mine_cave": ("cave", "gravel"), "swamp": ("forest", "mud"), "graveyard": ("night", "grass"), "camp": ("forest", "soil"),
    "harbour": ("sea", "plank"), "ocean_ship": ("rig", "metal"), "ship_bridge": ("rig", "metal"), "ship_cabin": ("rig", "plank"), "lake": ("night", "gravel"), "river": ("river", "gravel"), "river_bridge": ("river", "plank"), "beach": ("sea", "sand"),
    "aquarium": ("server", "tile"), "underwater": ("rig", "metal"), "lighthouse": ("sea", "slate"), "canoe_river": ("river", "gravel"),
    "factory": ("machine", "concrete"), "warehouse": ("corridor", "concrete"), "forge_workshop": ("fire", "concrete"), "ice_house": ("cave", "ice"), "tunnel_sewer": ("sewer", "wet"), "power_station": ("machine", "metal"), "stairs": ("corridor", "concrete"),
    "highway": ("town", "asphalt"), "gas_station": ("town", "asphalt"), "railway": ("town", "gravel"), "train_car": ("train", "lino"), "bus_inside": ("car", "lino"), "rooftop": ("town", "gravel"), "space_station": ("server", "metal"), "void_space": ("none", "concrete"),
}
# what the places, actors and effects of a film may name as `sound` of their own (kind: 'loop') beside the beds themselves
OF_THING = {"rain": "rain", "drizzle": "rain", "blizzard": "wind", "snow": "wind", "fire": "fire", "embers": "fire", "steam": "line", "car": "car", "pickup": "car", "van": "car", "truck": "car", "bus": "car", "policecar": "car", "ambulance": "car", "train": "train", "railcar": "train",
            "ship": "rig", "ferry": "rig", "helicopter": "machine", "cablecar": "machine", "phone": "line", "tape": "line"}
FLOORS = {"concrete": "concrete", "asphalt": "concrete", "paving": "concrete", "slate": "concrete", "marble": "concrete", "tile": "concrete", "lino": "concrete", "stone": "concrete", "brick": "concrete", "ice": "concrete",
          "plank": "wood", "wood": "wood", "parquet": "wood", "metal": "metal", "steel": "metal", "grating": "metal", "gravel": "gravel", "ballast": "gravel", "rubble": "gravel", "soil": "leaves", "earth": "leaves", "grass": "leaves", "leaves": "leaves", "forest": "leaves", "hay": "leaves",
          "sand": "snow", "snow": "snow", "mud": "water", "wet": "water", "water": "water", "carpet": "carpet", "rug": "carpet", "plankDark": "wood", "tileFloor": "concrete"}  # (the last two: names of textures)
