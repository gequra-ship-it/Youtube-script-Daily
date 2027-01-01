// @ts-check
// creatures — WHAT LIVES HERE AND IS NOT A PERSON: on the engine's bodies (four legs, wings, many legs, none), dressed in rows of their own, in the dots of the sets.
//
//   CREATURE_ACTORS[kind].make(ctx, opts) → { reset(), update(dt, t, shot, wind), draw(r, t, shot), at(t, shot) }
//     four legs   dog hound wolf goat cow bull horse deer bear cat sheep      wings  crow raven bird owl gull bat · flock (many of one kind in the air)
//     others      snake spider eel · fish shoal · giant (something far too large, slow, in the deep or behind the trees) · rats
//   opts  x, y, depth, scale, seed, silhouette, haze (physics.js laneOf) · dir 1 | -1 · t0 t1
//     pose   what it does when it goes nowhere (stand sit lie graze look crouch sleep; birds: perch preen peck look call sleep)
//     to     where it goes: x, or a list of [t, x, gait?] in seconds of the chapter · gait walk trot gallop sneak · speed px/s
//     cues   the engine's own cues of take() (t from the start of the chapter), for everything else · eyes: true: they shine · colors
//
// FEET stay where they are put: a way is played once through the engine's gaits and read back by time, so any second can be asked in any order.
// A cow walks, one foot after the other; a dog trots; only what flees gallops. Nobody glides.

import { Z, hash1, hash2 } from '../engine/pixelcore.js';
import { createBody } from '../engine/body.js';
import { onFour } from '../engine/body/onFour.js';
import { onMany } from '../engine/body/onMany.js';
import { winged } from '../engine/body/winged.js';
import { bending } from '../engine/body/bending.js';
import { FOX, HORSE, BEAR } from '../rows/onFour.js';
import { SPIDER } from '../rows/onMany.js';
import { CROW, BAT } from '../rows/winged.js';
import { EEL, WHALE, FISH } from '../rows/bending.js';
import { SLATE, GLOW, RED } from './palette.js';
import { clamp, createArt, laneOf, smooth } from './physics.js';

const TAU = Math.PI * 2;
// ---------------------------------------------------------------------------------------------------------------- coats
/** the ramps of fur, hide and feather, dark to light */
export const COATS = Object.freeze({
  black:  [0x08090d, 0x10121a, 0x1b1f2a, 0x2b303d, 0x434a5a, 0x626b7c],
  grey:   [0x15181e, 0x272c34, 0x3f4650, 0x5d6570, 0x828a94, 0xaab0b6],
  brown:  [0x17100d, 0x2c1e18, 0x493226, 0x6b4c38, 0x8e6b50, 0xb4906e],
  tawny:  [0x24170f, 0x432b1b, 0x69472c, 0x916a44, 0xb78f60, 0xd8b684],
  rust:   [0x22100d, 0x421d16, 0x6c3221, 0x964c31, 0xbb6f48, 0xd99a6c],
  cream:  [0x39342c, 0x5f5749, 0x8b806b, 0xb3a78d, 0xd2c8ae, 0xe8e1cc],
  white:  [0x42464d, 0x6a7078, 0x969da3, 0xbdc2c4, 0xd9dbd8, 0xeeede6],
  bone:   [0x3c362c, 0x655c4a, 0x93876c, 0xbcb092, 0xdcd2b6],
  hoof:   [0x0c0a0c, 0x171316, 0x262025, 0x3a3238, 0x52484e, 0x6e646a],
  scale:  [0x10160f, 0x1e291a, 0x323f27, 0x4c5b38, 0x6c7c50, 0x94a374, 0xbcc69c],
  deep:   [0x04070c, 0x070d15, 0x0c1620, 0x13202d, 0x1b2c3b, 0x263b4c, 0x35505f],
  silver: [0x17222c, 0x2b3d4b, 0x45606f, 0x688796, 0x93b0ba, 0xc0d4d6, 0xe2ecea],
});
const C = COATS;
const dog = [FOX, { metres: 0.6, length: 1.14, colors: { coat: C.black, pale: C.brown, dark: C.black }, neck: { at: [0.9, 0.8], len: 0.38, a: [52, 40], r: [[0, 0.17], [0.5, 0.135], [1, 0.118]], half: 0.8 },
  head: { r: [0.145, 0.125, 0.12], pitch: -14, muzzle: { len: 0.17, r: [0.08, 0.055], up: 0.0, drop: 0.01, half: 0.85 }, cheek: [-0.02, -0.05, 0.05, 0.09], eye: [0.075, 0.025, 0.09] },
  ear: { at: [-0.04, 0.085, 0.075], len: 0.17, r: 0.07, tip: 0.02, back: 26, out: 20 }, tail: { at: [0.02, 0.86], len: 0.66, r: [[0, 0.05], [0.4, 0.05], [1, 0.02]], carry: -48, curl: 34 }, marks: [{ on: 'muzzle', b: [0.5, 2], ramp: 'pale' }, { on: 'foot', ramp: 'pale', step: -1 }], eyeColor: 0x06070a, noseColor: 0x050508 }];
const cow = [HORSE, { metres: 1.35, length: 1.32, colors: { coat: C.brown, pale: C.cream, dark: C.hoof, bone: C.bone },
  trunk: [[0, 0.93, 0.6, 0.14], [0.06, 0.99, 0.52, 0.19], [0.2, 0.98, 0.45, 0.22], [0.45, 0.94, 0.4, 0.24], [0.65, 0.95, 0.41, 0.23], [0.82, 1.0, 0.42, 0.2], [0.93, 0.95, 0.47, 0.16], [1, 0.84, 0.56, 0.12]],
  neck: { at: [0.93, 0.8], len: 0.4, a: [12, 8], r: [[0, 0.22], [0.5, 0.17], [1, 0.13]], half: 0.6 }, head: { r: [0.15, 0.125, 0.11], pitch: -42, muzzle: { len: 0.17, r: [0.1, 0.082], up: 0, drop: 0, half: 0.9 }, cheek: [-0.01, -0.04, 0.03, 0.09], eye: [0.05, 0.04, 0.1] },
  ear: { at: [-0.08, 0.05, 0.1], len: 0.13, r: 0.045, tip: 0.02, back: 20, out: 76 }, mane: null, horns: [{ path: [[-0.04, 0.11, 0.05], [-0.02, 0.17, 0.13], [0.05, 0.25, 0.13]], r: [0.03, 0.012], ramp: 'bone' }],
  tail: { at: [-0.01, 0.95], len: 0.68, r: [[0, 0.035], [0.75, 0.02], [0.85, 0.05], [1, 0.03]], carry: -84, curl: -4 }, lumps: [{ of: 'trunk', from: [0.2, 0.43], to: [0.34, 0.41], r: [0.09, 0.07], half: 0.9, ramp: 'pale' }],
  marks: [{ on: 'trunk', spots: { size: 0.34, share: 0.42, seed: 5 }, ramp: 'pale' }, { on: 'head', s: [0.3, 2], b: [0, 0.34], ramp: 'pale' }, { on: 'muzzle', s: [0.5, 2], ramp: 'pale' }, { on: 'legs', s: [1.5, 2.7], ramp: 'pale' }, { on: 'tail', s: [0.8, 2], ramp: 'pale' }], gaits: { walk: { nod: 4 } } }];
const goat = [HORSE, { metres: 0.75, length: 1.14, colors: { coat: C.cream, pale: C.white, dark: C.hoof, bone: C.bone }, neck: { at: [0.9, 0.82], len: 0.4, a: [52, 58], r: [[0, 0.17], [0.4, 0.13], [1, 0.1]], half: 0.65 },
  head: { r: [0.14, 0.11, 0.095], pitch: -34, muzzle: { len: 0.16, r: [0.08, 0.055], up: 0, drop: 0, half: 0.85 }, cheek: [-0.01, -0.03, 0.03, 0.08], eye: [0.06, 0.035, 0.09] }, ear: { at: [-0.07, 0.05, 0.08], len: 0.18, r: 0.045, tip: 0.02, back: 30, out: 66 }, mane: null,
  horns: [{ path: [[-0.03, 0.1, 0.035], [-0.1, 0.25, 0.06], [-0.23, 0.33, 0.1], [-0.34, 0.29, 0.13]], r: [0.04, 0.014], ramp: 'bone' }], lumps: [{ of: 'head', from: [0.12, -0.1], to: [0.09, -0.27], r: [0.04, 0.015], half: 0.8, ramp: 'pale' }],
  tail: { at: [0, 0.96], len: 0.16, r: [[0, 0.05], [1, 0.03]], carry: 34, curl: 10 }, marks: [{ on: 'trunk', b: [0, 0.16], ramp: 'dark', step: 1 }, { on: 'legs', s: [1.6, 3.2], ramp: 'dark', step: 1 }] }];
const deer = [HORSE, { metres: 1.1, length: 1.0, colors: { coat: C.tawny, pale: C.cream, dark: C.hoof, bone: C.bone }, mane: null, neck: { at: [0.9, 0.84], len: 0.56, a: [58, 64], r: [[0, 0.16], [0.4, 0.105], [1, 0.08]], half: 0.65 },
  head: { r: [0.125, 0.09, 0.08], pitch: -24, muzzle: { len: 0.15, r: [0.062, 0.042], up: 0, drop: 0, half: 0.85 }, cheek: [-0.01, -0.02, 0.03, 0.06], eye: [0.045, 0.025, 0.075] }, ear: { at: [-0.06, 0.07, 0.065], len: 0.18, r: 0.05, tip: 0.015, back: 24, out: 46 },
  tail: { at: [0, 0.93], len: 0.14, r: [[0, 0.05], [1, 0.03]], carry: -40, curl: 10 }, marks: [{ on: 'trunk', b: [0.78, 2], ramp: 'pale' }, { on: 'tail', b: [0.5, 2], ramp: 'pale' }, { on: 'neck', b: [0.8, 2], ramp: 'pale' }, { on: 'trunk', s: [0, 0.07], ramp: 'pale' }, { on: 'foot', ramp: 'dark' }],
  horns: [{ path: [[-0.03, 0.09, 0.03], [-0.12, 0.27, 0.12], [-0.05, 0.46, 0.2], [0.05, 0.56, 0.19]], r: [0.022, 0.01], ramp: 'bone' }, { path: [[-0.06, 0.14, 0.06], [0.08, 0.25, 0.09]], r: [0.014, 0.008], ramp: 'bone' }, { path: [[-0.11, 0.3, 0.13], [0.03, 0.39, 0.15]], r: [0.014, 0.008], ramp: 'bone' }, { path: [[-0.07, 0.42, 0.19], [-0.18, 0.55, 0.2]], r: [0.014, 0.008], ramp: 'bone' }] }];
const wolf = [FOX, { metres: 0.8, length: 1.2, colors: { coat: C.grey, pale: C.white, dark: C.black }, neck: { at: [0.9, 0.8], len: 0.34, a: [34, 24], r: [[0, 0.2], [0.5, 0.17], [1, 0.14]], half: 0.8 }, head: { r: [0.15, 0.13, 0.125], pitch: -12, muzzle: { len: 0.19, r: [0.08, 0.05], up: 0.005, drop: 0.012, half: 0.85 }, cheek: [-0.03, -0.06, 0.06, 0.1], eye: [0.08, 0.025, 0.09] },
  ear: { at: [-0.05, 0.085, 0.075], len: 0.15, r: 0.065, tip: 0.01, back: 8, out: 16 }, tail: { at: [0.02, 0.84], len: 0.7, r: [[0, 0.05], [0.3, 0.085], [0.7, 0.09], [1, 0.03]], carry: -66, curl: 14 }, marks: [{ on: 'trunk', b: [0, 0.3], ramp: 'dark', step: 1 }, { on: 'trunk', b: [0.8, 2], ramp: 'pale', step: -1 }, { on: 'muzzle', b: [0.5, 2], ramp: 'pale' }, { on: 'legs', s: [1.2, 3], ramp: 'pale', step: -2 }, { on: 'tail', s: [0.82, 2], ramp: 'dark', step: 1 }] }];
const cat = [FOX, { metres: 0.27, length: 1.34, colors: { coat: C.black, pale: C.grey, dark: C.black }, head: { r: [0.19, 0.17, 0.17], pitch: -8, muzzle: { len: 0.04, r: [0.09, 0.06], up: -0.02, drop: 0.01, half: 0.9 }, cheek: [0, -0.05, 0.06, 0.1], eye: [0.11, 0.02, 0.1] }, ear: { at: [-0.03, 0.12, 0.1], len: 0.15, r: 0.08, tip: 0.01, back: 4, out: 18 },
  tail: { at: [0.02, 0.88], len: 0.95, r: [[0, 0.05], [1, 0.035]], carry: 48, curl: 40 }, marks: [], eyeSize: 1.6 }];
const sheep = [goat[0], goat[1], { length: 1.1, horns: null, lumps: null, colors: { coat: C.cream, pale: C.cream, dark: C.black, bone: C.bone }, trunk: [[0, 0.94, 0.5, 0.16], [0.07, 1.03, 0.42, 0.22], [0.25, 1.07, 0.37, 0.26], [0.5, 1.07, 0.36, 0.27], [0.75, 1.07, 0.38, 0.25], [0.92, 1.0, 0.44, 0.2], [1, 0.88, 0.54, 0.14]], marks: [{ on: 'head', ramp: 'dark' }, { on: 'muzzle', ramp: 'dark' }, { on: 'legs', s: [0.8, 3.2], ramp: 'dark' }, { on: 'ear', ramp: 'dark' }] }];
/** height at the withers beside a person of 62 px, the row, the gait it takes by itself and its speed in px/s */
const FOUR = {
  dog: { h: 23, row: dog, gait: 'trot', speed: 46, idle: ['sit', 'look'] }, hound: { h: 27, row: [...dog, { colors: { coat: C.black, pale: C.black, dark: C.black } }], gait: 'walk', speed: 22, idle: ['look'], eyes: RED[3] }, wolf: { h: 29, row: wolf, gait: 'trot', speed: 50, idle: ['look'] },
  goat: { h: 27, row: goat, gait: 'walk', speed: 18, idle: ['graze', 'look'] }, sheep: { h: 26, row: sheep, gait: 'walk', speed: 14, idle: ['graze'] }, cow: { h: 47, row: cow, gait: 'walk', speed: 18, idle: ['graze', 'look'] },
  bull: { h: 51, row: [...cow, { colors: { coat: C.black, pale: C.black, dark: C.hoof, bone: C.bone }, lumps: [{ of: 'trunk', from: [0.74, 0.96], to: [0.88, 0.94], r: [0.12, 0.1], half: 0.8 }], marks: [] }], gait: 'walk', speed: 18, idle: ['look'] },
  horse: { h: 56, row: HORSE_ROW(), gait: 'walk', speed: 26, idle: ['graze', 'look'] }, deer: { h: 38, row: deer, gait: 'walk', speed: 22, idle: ['graze', 'look'] }, doe: { h: 34, row: [...deer, { horns: null }], gait: 'walk', speed: 22, idle: ['graze', 'look'] },
  bear: { h: 40, row: [BEAR, { colors: { coat: C.brown, pale: C.tawny, dark: C.hoof } }], gait: 'walk', speed: 20, idle: ['look'] }, cat: { h: 11, row: cat, gait: 'walk', speed: 14, idle: ['sit', 'look'] },
};
function HORSE_ROW() { return [HORSE, { colors: { coat: C.rust, pale: C.cream, dark: C.hoof } }]; }
const POSE_OF = { graze: 'drink', rest: 'lie', sleep: 'curl', watch: 'look' };

/** the way of `to` as cues: x, or [[t, x, gait?], …] @param {any} o @param {any} q */
function wayOf(o, q) {
  if (o.cues) return o.cues; /** @type {any[]} */ const cues = [];
  if (o.track) {                                                                // the runtime's path: each stretch of it, as one walk
    for (let t = 0, on = -1, T = o.T ?? 240, was = o.track(0); t < T; t += 0.1) { const p = o.track(t); if (p.walking && on < 0) { on = t; was = p; } if (!p.walking && on >= 0) { const D = Math.abs(p.x - was.x), v = D / Math.max(0.3, t - on); cues.push({ t: Math.max(0.01, on), gait: o.gait ?? (v > q.speed * 1.5 && q.gait !== 'gallop' ? 'trot' : q.gait), speed: v * 1.04, to: p.x }); on = -1; } }
    if (cues.length) return cues;
  }
  const list = o.to === undefined ? [] : Array.isArray(o.to) ? o.to : [[o.t0 ?? 0, o.to]];
  for (const [t, x, g] of list) cues.push({ t, gait: g ?? o.gait ?? q.gait, speed: o.speed ?? q.speed, to: x });
  if (!list.length && !o.pose) {                                                // left alone it grazes, looks up, shifts
    const s = o.seed ?? 1; for (let i = 0, t = 1 + 4 * hash1(0, s); t < (o.T ?? 240); i++) { const p = hash1(i, s + 3) < 0.55 ? q.idle[Math.floor(hash1(i, s + 4) * q.idle.length)] : 'stand'; cues.push({ t, pose: POSE_OF[/** @type {'graze'} */ (p)] ?? p, in: 0.9 }); t += 3 + 5 * hash1(i, s + 5); }
  }
  return cues;
}
/** One on four legs. */
function four(/** @type {string} */ kind) {
  const q = /** @type {any} */ (FOUR)[kind];
  return { high: Math.round(q.h * 1.3), make(/** @type {any} */ ctx, /** @type {any} */ o) {
    const L = laneOf(ctx, o), H = Math.max(8, Math.round(q.h * L.scale)), k = H / q.h, T = Math.max(8, o.T ?? 240), x = o.track ? o.track(0).x : o.x ?? 240, y = o.y ?? L.ground, d = L.dye, dyeRamp = (/** @type {any} */ R) => (d ? Array.from(R, d) : R);
    const row = [].concat(q.row, o.colors ? [{ colors: o.colors }] : []), merged = Object.assign({}, .../** @type {any[]} */ (row).map((/** @type {any} */ R) => R.colors ?? {}));
    const body = createBody({ built: onFour(), row: [...row, { colors: Object.fromEntries(Object.entries(merged).map(([n, R]) => [n, dyeRamp(R)])) }], size: H, z: L.z, shadow: !d });
    // (it is played in its own px round 0: a lane of its own scrolls by itself, its steps stay whole)
    const cues = wayOf(o, q).map((/** @type {any} */ c) => ({ ...c, ...(c.to !== undefined ? { to: Math.round((c.to - x) * k) } : {}), ...(c.speed !== undefined ? { speed: c.speed * k } : {}) })).sort((/** @type {any} */ a, /** @type {any} */ b) => a.t - b.t).filter((/** @type {any} */ c) => c.t < T);
    const take = body.take({ T, x: 0, y: 0, heading: (o.dir ?? 1) < 0 ? Math.PI : 0, pose: POSE_OF[/** @type {'graze'} */ (o.pose)] ?? o.pose ?? 'stand', cues, life: o.life ?? 1, seed: o.seed ?? 1 });
    const eyes = o.eyes === true ? q.eyes ?? GLOW[3] : o.eyes ?? (kind === 'hound' ? q.eyes : null), E = new Float64Array(3);
    return { body, take, reset() {}, update() {}, at(/** @type {number} */ t, /** @type {any} */ shot) { take.at(clamp(t, 0, T - 0.02)); return L.at(x + take.x / k, y, shot); },
      draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
        take.at(clamp(t, 0, T - 0.02)); const u = take.x, p = L.at(x, y, shot, r); if (!L.sees(p.x + u, H * 1.6, shot, r)) return;
        body.draw(r, p.x + Math.round(u), p.y, L.z); if (!eyes) return;
        // the light in its eyes: a dot, shut when it blinks
        if ((t + (o.seed ?? 1)) % 4.3 < 4.12) { body.joint('eye')(0, E); r.batch.style({ z: L.z - 0.006, occ: 0, emis: 190 }).rect(Math.round(E[0]), Math.round(E[1]), Math.max(1, Math.round(k)), 1, eyes); }
      } };
  } };
}

// ---------------------------------------------------------------------------------------------------------------- wings
const WINGS = {
  crow: { s: 34, row: [CROW, { colors: { coat: C.black } }] }, raven: { s: 44, row: [CROW, { colors: { coat: C.black } }] }, bird: { s: 20, row: [CROW, { colors: { coat: C.brown, bill: C.bone }, slots: 0, beat: { like: 'bound', hz: 6 } }] },
  owl: { s: 58, row: [CROW, { colors: { coat: C.tawny, bill: C.bone }, head: { r: [0.25, 0.22, 0.22], eye: [0.13, 0.03, 0.12], beak: { len: 0.08, r: [0.05, 0.02], drop: 0.05 } }, neck: { at: [0.94, 0.07], len: 0.06, r: [[0, 0.2], [1, 0.2]] }, ground: { pitch: 62, neck: [80, 80, 60], head: -4, tail: -50 }, eyeColor: 0xe8b040, eyeSize: 2 }] },
  gull: { s: 42, row: [CROW, { colors: { coat: C.white, bill: C.tawny }, beat: { like: 'deep', hz: 2 } }] }, bat: { s: 26, row: [BAT, {}] },
};
for (const w of Object.values(WINGS)) for (const R of w.row) delete (/** @type {any} */ (R).slots);
function bird(/** @type {string} */ kind) {
  const q = /** @type {any} */ (WINGS)[kind];
  /** to: [[t, x, y, seconds?], …]: it takes off, flies there, lands · flying: it is only ever in the air, passes from x to `to` and comes again after `every` s */
  return { make(/** @type {any} */ ctx, /** @type {any} */ o) {
    const L = laneOf(ctx, o), size = Math.max(10, Math.round(q.s * L.scale)), k = size / q.s, d = L.dye, row = d ? [...q.row, { colors: Object.fromEntries(Object.entries(Object.assign({}, ...q.row.map((/** @type {any} */ R) => R.colors ?? {}))).map(([n, R]) => [n, Array.from(/** @type {any} */ (R), d)])) }] : q.row;
    const body = createBody({ built: winged(), row, size, z: L.z }), T = Math.max(8, o.T ?? 240), x = o.x ?? 240, y = o.y ?? L.ground, s = o.seed ?? 1;
    if (o.flying) {
      const x1 = o.to ?? x + (o.dir ?? 1) * 560, v = o.speed ?? 62, long = Math.abs(x1 - x) / v, every = Math.max(long + 1, o.every ?? long + 6), dir = x1 < x ? -1 : 1, hz = kind === 'bat' ? 7 : 3.1;
      const at = (/** @type {number} */ t) => { const c = (t - (o.t0 ?? 0)) % every, u = c / long, n = Math.floor((t - (o.t0 ?? 0)) / every); return u < 0 || u > 1 ? null : { x: x + (x1 - x) * u, y: y + (o.rise ?? -14) * Math.sin(u * Math.PI) + 5 * Math.sin(c * 1.3 + s) + (kind === 'bat' ? 9 * Math.sin(c * 4.1 + s) + 6 * Math.sin(c * 6.7) : 0) + 20 * (hash1(n, s) - 0.5), c }; };
      return { body, reset() {}, update() {}, at(/** @type {number} */ t, /** @type {any} */ shot) { const p = at(t); return p ? L.at(p.x, p.y, shot) : L.at(x, y, shot); }, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { const p = at(t); if (!p || t < (o.t0 ?? 0)) return; const P = L.at(p.x, p.y, shot, r); if (!L.sees(P.x, size, shot, r)) return; const glide = kind !== 'bat' && p.c % 5 > 3.4; body.heading = dir < 0 ? Math.PI : 0; body.set(glide ? 'soar' : 'glide', glide ? 0 : p.c * hz); body.build(); body.draw(r, P.x, P.y, L.z); } };
    }
    /** @type {any[]} */ const cues = o.cues ? [...o.cues] : []; const way = Array.isArray(o.to) ? o.to : [];
    for (const [t, a, b, sec] of way) cues.push({ t, fly: [Math.round((a - x) * k), Math.round((b - y) * k)], in: sec ?? clamp(Math.hypot(a - x, b - y) / 70, 1.2, 6) });
    if (!o.cues && kind !== 'bat') for (let i = 0, t = 0.8 + 2 * hash1(0, s); t < T - 1; i++) { const clear = way.every((/** @type {any} */ c) => t < c[0] - 1.4 || t > c[0] + 7); if (clear) { if (hash1(i, s + 2) < 0.14) cues.push({ t, face: hash1(i, s + 7) < 0.5 ? -1 : 1 }); else cues.push({ t, pose: ['perch', 'look', 'preen', 'look', 'perch', 'call'][Math.floor(hash1(i, s + 1) * 6)], in: 0.25 }); } t += 1.2 + 3.4 * hash1(i, s + 3); }
    cues.sort((a, b) => a.t - b.t); const take = body.take({ T, x: 0, y: 0, face: o.dir ?? 1, pose: o.pose ?? 'perch', cues: cues.filter((c) => c.t < T), life: 1, seed: s });
    return { body, take, reset() {}, update() {}, at(/** @type {number} */ t, /** @type {any} */ shot) { take.at(clamp(t, 0, T - 0.02)); const p = L.at(x, y, shot); return { x: p.x + take.x, y: p.y + take.y }; },
      draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { take.at(clamp(t, 0, T - 0.02)); const ux = Math.round(take.x), uy = Math.round(take.y), p = L.at(x, y, shot, r); if (L.sees(p.x + ux, size, shot, r)) body.draw(r, p.x + ux, p.y + uy, L.z); } };
  } };
}
/** Many in the air, far off: each a few dots whose wings beat, in a loose band that turns as one and never crosses itself the same way. */
const flock = { make(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, { depth: undefined, ...o }), n = o.n ?? 22, x = o.x ?? 240, y = o.y ?? 60, s = o.seed ?? 1, w = o.w ?? 90, h = o.h ?? 26, v = o.speed ?? 16, dir = o.dir ?? 1, c = o.color ?? SLATE[0], d = L.dye ?? ((/** @type {number} */ q) => q), around = o.around !== false, z = o.z ?? (o.depth === undefined ? Z.WALL + 0.02 : L.z);
  return { reset() {}, update() {}, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const b = r.batch.style({ z, occ: 0, emis: 0 });
    for (let i = 0; i < n; i++) {
      const a = hash1(i, s), e = hash1(i, s + 1), q = hash1(i, s + 2), lag = q * 1.4, T = t - lag, sp = TAU / (o.period ?? 17);
      const X = around ? x + Math.cos(T * sp) * w * (0.8 + 0.4 * a) + (a - 0.5) * 34 : x + dir * v * t + (a - 0.5) * w, Y = y + (around ? Math.sin(T * sp) * h * (0.7 + 0.5 * e) : 0) + (e - 0.5) * 20 + 3 * Math.sin(t * 0.9 + i);
      const way = around ? -Math.sin(T * sp) : dir, p = L.at(X, Y, shot, r), f = (t * (2.6 + e) + q * 9) % 1, up = f < 0.3 ? -1 : f < 0.5 ? 0 : f < 0.8 ? 1 : 0, big = (o.size ?? 2) * L.scale;
      const g = Math.max(1, Math.round(big)); b.rect(p.x, p.y, Math.max(1, g), 1, d(c)); if (Math.abs(way) < 0.25) continue; b.rect(p.x - g, p.y + up, g, 1, d(c)).rect(p.x + g, p.y + up, g, 1, d(c));
    }
  } };
} };

// ---------------------------------------------------------------------------------------------------------------- without legs, with too many
/** It crawls: the body lies along one winding line on the floor and slips through it, each part where the part before it was. */
const snake = { make(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), k = L.scale, len = (o.len ?? 92) * k, n = Math.round(len / 2), x = o.x ?? 240, y = (o.y ?? L.ground) - 1, dir = o.dir ?? 1, v = o.speed ?? 12, R = o.ramp ?? C.scale, d = L.dye ?? ((/** @type {number} */ c) => c), frozen = o.frozen, thick = (o.width ?? 6) * k;
  const gone = (/** @type {number} */ t) => (frozen ? 0 : Math.max(0, t - (o.t0 ?? 0)) * v * (1 + 0) + 2.2 * Math.sin(t * 1.9)), line = (/** @type {number} */ u) => [u * 0.86, Math.sin(u * 0.16) * 4 * k + Math.sin(u * 0.061 + 1) * 2 * k];
  return { reset() {}, update() {}, at: (/** @type {number} */ t, /** @type {any} */ shot) => L.at(x + dir * gone(t) * 0.86, y, shot), draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const g = gone(t) * k, p = L.at(x, y, shot, r), b = r.batch.style({ z: L.z, occ: 0, emis: 0 });
    for (let i = n; i >= 0; i--) { const u = i / n, [X, Y] = line(g - i * 2), w = Math.max(1, Math.round(thick * (u < 0.05 ? 0.95 : u < 0.12 ? 0.68 : 0.74 + 0.3 * Math.sin(Math.min(1, u * 1.4) * Math.PI) - Math.max(0, u - 0.6) * 1.9))), px = p.x + Math.round(dir * X), py = p.y + Math.round(Y * 0.55) - 2, band = Math.floor((i * 2 + 300) / 7) % 3 === 0;
      b.rect(px, py - w, 3, w, d(R[band ? 1 : 3])).rect(px, py - w, 3, 1, d(R[band ? 3 : 5])).rect(px, py - 1, 3, 1, d(R[1])); }
    const [X, Y] = line(g), hx = p.x + Math.round(dir * (X + 3)), hy = p.y + Math.round(Y * 0.55) - 2, up = Math.round((o.rear ?? 4) * k); for (let i = 0; i <= up; i++) b.rect(hx - (dir > 0 ? 2 : 0), hy - 4 - i, 3, 3, d(R[i % 3 ? 3 : 2]));
    b.rect(hx - (dir > 0 ? 2 : 4), hy - up - 6, 7, 3, d(R[4])).rect(hx - (dir > 0 ? 2 : 4), hy - up - 6, 7, 1, d(R[5])).rect(hx - (dir > 0 ? 1 : 3), hy - up - 3, 5, 1, d(R[2])); r.batch.style({ z: L.z - 0.002, occ: 0, emis: 120 }).rect(hx + dir * 2, hy - up - 5, 1, 1, d(GLOW[3]));
    if (!frozen && (t * 0.7) % 2.3 < 0.24) r.batch.style({ z: L.z - 0.002, occ: 0, emis: 0 }).rect(hx + (dir > 0 ? 5 : -7), hy - up - 4, 3, 1, d(RED[3]));
  } };
} };
/** On eight legs, over the floor; `hang: [y0, y1]`: it lets itself down on its thread instead. */
const spider = { make(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), size = Math.max(6, Math.round((o.size ?? 7) * L.scale)), d = L.dye, body = createBody({ built: onMany(), row: d ? [SPIDER, { outline: d(0x0a080a), colors: { coat: SPIDER.colors.coat.map(d) } }] : SPIDER, size, z: L.z, shadow: false }), x = o.x ?? 240, y = o.y ?? L.ground, v = o.speed ?? 20, k = size / 24, dir = o.dir ?? 1, stride = 7.2 * k / 0.6, s = o.seed ?? 1;
  // it goes in bursts and stops dead: place as a function of time
  const went = (/** @type {number} */ t) => { let g = 0; const u = Math.max(0, t - (o.t0 ?? 0)); const m = Math.floor(u / 2.2); for (let i = 0; i < m; i++) g += 0.5 + 0.9 * hash1(i, s); g += Math.min(u - m * 2.2, 0.5 + 0.9 * hash1(m, s)); return o.to !== undefined ? Math.min(Math.abs(o.to - x), g * v) : g * v; };
  return { body, reset() {}, update() {}, at: (/** @type {number} */ t, /** @type {any} */ shot) => L.at(x + (o.to !== undefined ? Math.sign(o.to - x) || 1 : dir) * went(t), y, shot), draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    if (o.hang) { const [a, b] = o.hang, u = smooth(((t - (o.t0 ?? 0)) % 14) / 5) - smooth((((t - (o.t0 ?? 0)) % 14) - 9) / 4), Y = a + (b - a) * clamp(u, 0, 1), sw = Math.sin(t * 1.3) * 2, p = L.at(x, a, shot, r), q = L.at(x + sw, Y, shot, r); r.batch.style({ z: L.z + 0.004, occ: 0, emis: 0 }).line(p.x, p.y, q.x, q.y, 1, d ? d(SLATE[5]) : SLATE[5]); body.heading = 0; body.set('crouch', 0.5 + 0.1 * Math.sin(t * 2)); body.build(); body.draw(r, q.x, q.y + Math.round(size * 0.6), L.z); return; }
    const g = went(t) * L.scale, side = o.to !== undefined ? Math.sign(o.to - x) || 1 : dir, p = L.at(x, y, shot, r); body.heading = side < 0 ? Math.PI : 0; body.set('walk', (g / stride) % 1); body.build(); body.draw(r, p.x + Math.round(side * g), p.y, L.z);
  } };
} };
/** A long fish or a fish near the eye, along its own winding way. */
const swim = (/** @type {any} */ row, /** @type {number} */ size0, /** @type {number} */ v0) => ({ make(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), size = Math.max(8, Math.round((o.size ?? size0) * L.scale)), d = L.dye, R = o.colors ? { ...row, colors: { ...row.colors, ...o.colors } } : row, body = createBody({ built: bending(), row: d ? { ...R, colors: Object.fromEntries(Object.entries(R.colors).map(([n, q]) => [n, Array.from(/** @type {any} */ (q), d)])) } : R, size, z: L.z }), x = o.x ?? 240, y = o.y ?? 130, v = o.speed ?? v0, s = o.seed ?? 1, w = o.w ? Math.max(o.w, size / L.scale * 2.2) : 0, dir = o.dir ?? 1; let T = -1;
  const way = (/** @type {number} */ t) => { const u = t - (o.t0 ?? 0) + s * 3; return w ? [x + Math.sin((u * v) / w) * w, y + Math.cos((u * v) / w) * (o.h ?? w * 0.42)] : [x + dir * v * (t - (o.t0 ?? 0)), y + Math.sin(u * 0.42) * (o.h ?? 10)]; };
  const fresh = () => { T = -1; };
  return { body, reset: fresh, at: (/** @type {number} */ t, /** @type {any} */ shot) => { const [a, b] = way(t); return L.at(a, b, shot); },
    update(/** @type {number} */ dt, /** @type {number} */ t) { if (T < 0) { const [a, b] = way(0), [c] = way(0.1); body.heading = c < a ? Math.PI : 0; body.x = a * L.scale; body.y = b * L.scale; T = 0; } if (dt > 0) { const [a, b] = way(t); /** @type {any} */ (body).step(dt, a * L.scale, b * L.scale); } },
    draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { const p = L.at(0, 0, shot, r); if (!L.sees(p.x + body.x, size * 1.2, shot, r)) return; const q = { batch: shiftBatch(r.batch, p.x, p.y), time: r.time, fx: r.fx, camera: r.camera }; body.draw(q); } };
} });
/** a batch whose places are moved by whole px @param {any} b @param {number} dx @param {number} dy */
function shiftBatch(b, dx, dy) {
  if (!dx && !dy) return b; /** @type {any} */ const S = Object.create(b);
  S.rect = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {number} */ c, /** @type {number} */ a) => { b.rect(x + dx, y + dy, w, h, c, a); return S; }; S.style = (/** @type {any} */ s) => { b.style(s); return S; }; S.pinZ = (/** @type {any[]} */ ...a) => { b.pinZ(...a); return S; };
  S.line = (x0, y0, x1, y1, w, c) => { b.line(x0 + dx, y0 + dy, x1 + dx, y1 + dy, w, c); return S; }; S.circle = (x, y, q, c) => { b.circle(x + dx, y + dy, q, c); return S; }; S.pixel = (x, y, c) => { b.pixel(x + dx, y + dy, c); return S; };
  S.facet = (x, y, w, h, c, n) => { b.facet(x + dx, y + dy, w, h, c, n); return S; }; S.capsule = (x0, y0, x1, y1, r0, r1, c) => { b.capsule(x0 + dx, y0 + dy, x1 + dx, y1 + dy, r0, r1, c); return S; }; S.ellipse = (x, y, rx, ry, a, c) => { b.ellipse(x + dx, y + dy, rx, ry, a, c); return S; };
  S.rectAt = (x, y, w, h, c, mx, my) => { b.rectAt(x + dx, y + dy, w, h, c, mx, my); return S; }; S.tri = (a, e, c, d, f, g, h) => { b.tri(a + dx, e + dy, c + dx, d + dy, f + dx, g + dy, h); return S; }; S.quad = (a, e, c, d, f, g, h, i, j) => { b.quad(a + dx, e + dy, c + dx, d + dy, f + dx, g + dy, h + dx, i + dy, j); return S; };
  return S;
}
/** the picture of a small fish, its tail in four places */
function fishes(/** @type {number} */ l, /** @type {ArrayLike<number>} */ R) {
  const h = Math.max(3, Math.round(l * 0.38)); return [0, 1, 0, -1].map((k, i) => createArt(l + 2, h + 4, (l + 2) / 2, (h + 4) / 2, (/** @type {any} */ a) => { const m = (h + 4) / 2; a.disc(l * 0.62, m, l * 0.4, h * 0.5, R, (/** @type {number} */ u, /** @type {number} */ v) => 1.2 + v * 3.6, { grain: 0.3, cell: [2, 1] }); const X = l * 0.24; for (let j = 0; j <= X; j++) { const q = Math.round(((X - j) / X) * h * 0.42); a.rect(j, m - q + Math.round((k * (X - j)) / X), 1, Math.max(1, q * 2), R[2 + (j % 2)]); } a.px(l * 0.86, m - 1, R[0]); }, i));
}
/** A shoal: each fish has its place in it, and the whole of it bends, opens and closes round who comes near (avoid: () => [x, y]). */
const shoal = { make(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), n = o.n ?? 26, x = o.x ?? 240, y = o.y ?? 120, w = o.w ?? 120, h = o.h ?? 46, s = o.seed ?? 1, v = o.speed ?? 15, l = Math.max(4, Math.round((o.size ?? 10) * L.scale)), R = o.ramp ?? C.silver, near = fishes(l, R), far = fishes(Math.max(4, Math.round(l * 0.7)), R), span = o.span ?? (ctx.worldW ?? 960) + 160, dir = o.dir ?? 1;
  return { reset() {}, update() {}, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const A = o.avoid ? o.avoid(t) : null;
    for (let i = 0; i < n; i++) {
      const a = hash1(i, s) - 0.5, e = hash1(i, s + 1) - 0.5, q = hash1(i, s + 2), back = i % 3 === 0, turn = o.stay ? Math.sin(t * 0.22 + a * 0.7 + s) : 0, c = o.stay ? x + turn * w : ((((x + dir * v * t) + 80) % span) + span) % span - 80;
      let X = c + a * w + 5 * Math.sin(t * 0.7 + i), Y = y + e * h * (1 + 0.25 * Math.sin(t * 0.31)) + 8 * Math.sin(t * 0.5 + a * 4) + 2 * Math.sin(t * 1.7 + i * 2.1); if (A) { const dx = X - A[0], dy = Y - A[1], D = Math.hypot(dx, dy) || 1, k = Math.max(0, 1 - D / 46) * 26; X += (dx / D) * k; Y += (dy / D) * k; }
      const p = L.at(X, Y, shot, r); if (!L.sees(p.x, l, shot, r)) continue; const look = o.stay ? (Math.cos(t * 0.22 + a * 0.7 + s) < 0 ? -1 : 1) : dir; (back ? far : near)[Math.floor(t * (5 + 2 * q) + q * 4) % 4].draw(r, p.x, p.y, { dir: look, z: L.z + (back ? 0.02 : 0) + q * 0.003, dye: L.dye });
    }
  } };
} };
/** Far too large: a whale of a shape in the dark of the water, or behind the fog, that takes half a minute to pass. It is never lit. */
const giant = { make: (/** @type {any} */ ctx, /** @type {any} */ o) => swim({ ...WHALE, colors: { coat: o.ramp ?? C.deep.map((_, i) => C.deep[Math.min(4, (i + 1) >> 1)]), pale: (o.ramp ?? C.deep).map((/** @type {number} */ _, /** @type {number} */ i, /** @type {number[]} */ A) => A[Math.min(3, (i + 1) >> 1)]) } }, 340, 11).make(ctx, { z: Z.WALL - 0.02, ...o }) };
/** Small ones along the foot of a wall: they run, stop, and run on. */
const rats = { make(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), n = o.n ?? 3, x = o.x ?? 60, to = o.to ?? x + 360, s = o.seed ?? 1, y = o.y ?? L.ground, k = L.scale, d = L.dye ?? ((/** @type {number} */ c) => c), every = o.every ?? 9;
  const art = [0, 1].map((f) => createArt(16 * k, 7 * k, 8 * k, 7 * k, (/** @type {any} */ a) => { a.disc(7.5 * k, 4 * k, 5 * k, 2.6 * k, C.brown, (/** @type {number} */ u, /** @type {number} */ v) => 3.6 - v * 3, { cell: [2, 1] }); a.disc(12.5 * k, 4.4 * k, 2.4 * k, 1.8 * k, C.brown, 3); a.line(0, (5 - f) * k, 3 * k, 5 * k, 1, C.rust[3]); a.px(13 * k, 4 * k, 0x050508); a.px(11.6 * k, 2.4 * k, C.brown[4]); for (const u of f ? [5, 10] : [4, 11]) a.px(u * k, 6.4 * k, C.brown[1]); }));
  return { reset() {}, update() {}, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { for (let i = 0; i < n; i++) { const c = t - (o.t0 ?? 0) - i * 0.5 - 2 * hash1(i, s); if (c < 0) continue; const m = Math.floor(c / every), u = c - m * every, e = u * 1.15, run = Math.floor(e) + smooth((e % 1) * 1.7), D = Math.abs(to - x), q = Math.min(D, run * 70), dir = (to < x ? -1 : 1) * (m % 2 ? -1 : 1), X = (m % 2 ? to : x) + dir * q; if (q >= D) continue; const p = L.at(X, y - (i % 2), shot, r), go = (e % 1) * 1.7 < 1; art[go ? Math.floor(q / 5) % 2 : 0].draw(r, p.x, p.y, { dir, z: L.z + 0.01, dye: L.dye }); } void d; } };
} };

export const CREATURE_ACTORS = {
  ...Object.fromEntries(Object.keys(FOUR).map((k) => [k, four(k)])), ...Object.fromEntries(Object.keys(WINGS).map((k) => [k, bird(k)])), flock, snake, spider,
  eel: swim(EEL, 120, 26), fish: swim({ ...FISH, colors: { coat: C.silver, pale: C.white } }, 30, 20), shoal, giant, rats,
};
export const CREATURE_RAMPS = Object.freeze([...Object.values(COATS), SPIDER.colors.coat, ...Object.values(BAT.colors), EEL.colors.coat, EEL.colors.pale, CROW.colors.bill]);
