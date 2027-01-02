// @ts-check
// creatures — WHAT LIVES HERE AND IS NOT A PERSON: on the engine's bodies (four legs, wings, many legs, none), dressed in rows of their own, in the dots of the sets.
//
//   CREATURE_ACTORS[kind].make(ctx, opts) → { reset(), update(dt, t, shot, wind), draw(r, t, shot), at(t, shot) }
//     four legs   dog hound wolf goat cow bull horse deer bear cat sheep      wings  crow raven bird owl gull bat · flock (many of one kind in the air)
//     others      snake spider eel · fish shoal · giant (something far too large, slow, in the deep or behind the trees) · rats
//   opts  x, y, depth, scale, seed, silhouette, haze (physics.js laneOf) · dir 1 | -1 · t0 t1
//     clear  true: no haze and the light of the people however far behind them it stands (up to 0.9 m it is so by itself)
//     pose   what it does when it goes nowhere: stand sit graze look crouch and the postures below; birds: perch preen peck look call sleep
//     to     where it goes: x, or a list of [t, x, gait?] in seconds of the chapter · gait walk trot gallop sneak · speed px/s
//     cues   the engine's own cues of take() (t from the start of the chapter), for everything else · eyes: true: they shine · colors
//     acts   what startles, [[t, act, …], …], in seconds of the chapter. Before it let the thing stand still for a second or two: the stillness makes the start.
//       four legs  alert {hold, shine}: the head snaps to the lens, ears up, then nothing moves · stare: the same, slowly · bolt x: it stiffens, then flees to x ·
//                  lunge x: it drops, rushes to x and digs its feet in short of it · growl {hold} · bark n · flinch · stomp · shake · rear (horse) · arch (cat)
//       postures   [t, name]: it takes it and keeps it till the next one (CREATURE_ACTS[kind] lists what each kind can do; `pose` takes the same words)
//                  stand · sit · lie (down, head up) · rest (head on its paws, eyes open) · sleep (breathing, eyes shut) · cower (flat, ears back, tail in)
//       what stories say of them  hackles {hold}: hair on end, head low, teeth · barkAt x {n, secs}: it turns to x and barks in bursts · backAway px {look}: backwards, its eyes on
//                  the thing, feet planted · howl {hold} · call {hold}: bleat, moo, neigh, mew · scratch {hold}: a fore paw at a door · whine {hold} · wag {hold} · hiss (cat)
//                  One that lies growls, pricks its ears and whines lying down; to bark at a thing, howl or back away it gets up first, and lies down again after it.
//       birds      alert · burst x y: it goes up all at once, to there · `flying` ones have none     flock  burst: t: all sit at `perch` (a row) till then
//       snake      alert: it draws its neck up · strike: and shoots forward     spider  rush x: it runs at x and stops dead; drop y0 y1: it falls on its thread, stops short, swings
//       eel fish giant  dart dx dy: gone from there in a blink · lunge dx dy: to there, where it hangs until its way has caught up · eye {hold}: (giant) a lid opens in the dark flank
//       shoal      burst: [t, x, y]: it flies apart from that place and closes again     rats  scatter: t: out of a heap, each its own way
//
// FEET stay where they are put: a way is played once through the engine's gaits and read back by time, so any second can be asked in any order.
// A cow walks, one foot after the other; a dog trots; only what flees gallops. Nobody glides.

import { Z, hash1, hash2 } from '../engine/pixelcore.js';
import { createBody } from '../engine/body.js';
import { materialId } from '../engine/gfx/material.js';
import { onFour } from '../engine/body/onFour.js';
import { QV } from '../engine/anim/quad-poses.js';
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
/** the ramps of fur, hide and feather, dark to light: three or four flat tones of each are drawn, or a small body is a mosaic */
export const COATS = Object.freeze(Object.fromEntries(Object.entries({
  black:  [0x08090d, 0x10121a, 0x1b1f2a, 0x2b303d, 0x434a5a, 0x626b7c],
  grey:   [0x0e1014, 0x1a1d22, 0x2a2e35, 0x3d434a, 0x565b62, 0x707478],
  brown:  [0x17100d, 0x2c1e18, 0x493226, 0x6b4c38, 0x8e6b50, 0xb4906e],
  tawny:  [0x24170f, 0x432b1b, 0x69472c, 0x916a44, 0xb78f60, 0xd8b684],
  rust:   [0x22100d, 0x421d16, 0x6c3221, 0x964c31, 0xbb6f48, 0xd99a6c],
  cream:  [0x39342c, 0x5f5749, 0x8b806b, 0xb3a78d, 0xd2c8ae, 0xe8e1cc],
  white:  [0x42464d, 0x6a7078, 0x969da3, 0xbdc2c4, 0xd9dbd8, 0xeeede6],
  bone:   [0x3c362c, 0x655c4a, 0x93876c, 0xbcb092, 0xdcd2b6],
  hoof:   [0x0c0a0c, 0x171316, 0x262025, 0x3a3238, 0x52484e, 0x6e646a],
  scale:  [0x0c110c, 0x172014, 0x27311e, 0x3b472c, 0x54613e, 0x737f5a, 0x939a7a],
  bay:    [0x120d0c, 0x221713, 0x37251d, 0x4f372a, 0x6a4e3c, 0x877056],
  roe:    [0x1a120c, 0x322218, 0x4e3826, 0x6b4f38, 0x87694d, 0xa28767],
  fawn:   [0x14100d, 0x261d15, 0x3e2f21, 0x554330, 0x6c5842, 0x826f58],
  ash:    [0x201f1f, 0x343232, 0x4c4947, 0x64605b, 0x7a766e, 0x908b82],
  bayard: [0x2a1d12, 0x4f3823, 0x7a5938, 0x9a7449, 0xb58d5e, 0xcfa877],
  saddle: [0x191410, 0x30271f, 0x473a2e, 0x5b4b3c, 0x74624f, 0x917d66],
  soot:   [0x0b0a0a, 0x131110, 0x1c1917, 0x272321, 0x38322e, 0x4c443e],
  sable:  [0x100c0a, 0x1f1813, 0x31261d, 0x463728, 0x5c4936, 0x766048],
  adder:  [0x0b0b0a, 0x171613, 0x25231e, 0x4b463b, 0x686253, 0x857d69, 0x9f967f],
  wool:   [0x24211d, 0x3d3830, 0x59524a, 0x777064, 0x918979, 0xa79f8d],
  night:  [0x0c0b0d, 0x161417, 0x232023, 0x343032, 0x494445, 0x635c5a],
  pelt:   [0x0f0e0e, 0x1c1a19, 0x2e2a28, 0x454039, 0x5f574c, 0x7c7263],
  deep:   [0x04070c, 0x070d15, 0x0c1620, 0x13202d, 0x1b2c3b, 0x263b4c, 0x35505f],
  silver: [0x131c24, 0x23323d, 0x394f5b, 0x556f7b, 0x799099, 0x9daeaf, 0xb9c2c0],
}).map(([n, R]) => [n, R.length === 6 && n !== 'bone' ? [R[0], R[1], R[1], R[3], R[3], R[4]] : R])));
const C = COATS;
/** Fur takes little of the lamps and lives on the fill, with a coat one tone lighter for it: so it is as dark as it should be beside a lamp and can still be read under a table */
const DULL = { small: () => materialId({ receive: 0.26, rim: false }), large: () => materialId({ receive: 0.38, rim: false }), plain: () => materialId({ receive: 0.52, rim: false }), lane: () => materialId({ receive: 0.06, rim: false }) };
/** @type {WeakMap<any, any>} */ const MIRRORS = new WeakMap();
/** The wet ground of the place, for what is no person: one mirror a chapter, or null where the ground is dry. Ask for it while drawing (before that the place is not built): wetOf(ctx)?.stand(x, y, w, h, z). @param {any} ctx */
export function wetOf(ctx) { if (!ctx.life || !ctx.space?.reflect) return null; let m = MIRRORS.get(ctx.life); if (!m && (m = ctx.space.reflect(ctx.life, { alpha: 0.82, tint: 0xbccadb }) ?? null)) MIRRORS.set(ctx.life, m); return m; }
/** (the style of a batch is sticky: who sets a material takes it off again) @param {any} r */
const plain = (r) => r.batch.style({ mat: 0 });
const dog = [FOX, { metres: 0.6, length: 1.14, colors: { coat: C.bayard, pale: C.bayard, dark: C.saddle, edge: [0xd8b684] }, neck: { at: [0.9, 0.8], len: 0.36, a: [50, 38], r: [[0, 0.19], [0.5, 0.155], [1, 0.135]], half: 0.8 },
  head: { r: [0.168, 0.145, 0.14], pitch: -12, muzzle: { len: 0.17, r: [0.088, 0.062], up: 0.0, drop: 0.012, half: 0.85 }, cheek: [-0.02, -0.05, 0.05, 0.1], eye: [0.085, 0.03, 0.1] },
  ear: { at: [-0.05, 0.1, 0.085], len: 0.2, r: 0.08, tip: 0.015, back: 10, out: 18 }, tail: { at: [0.02, 0.86], len: 0.72, r: [[0, 0.055], [0.4, 0.085], [0.75, 0.085], [1, 0.025]], carry: -66, curl: 36 }, marks: [{ on: 'trunk', b: [0, 0.34], ramp: 'dark' }, { on: 'trunk', s: [0.06, 0.94], b: [0, 0.5], ramp: 'dark' }, { on: 'neck', b: [0, 0.4], ramp: 'dark' }, { on: 'muzzle', ramp: 'dark' }, { on: 'ear', ramp: 'dark' }, { on: 'tail', b: [0, 0.6], ramp: 'dark' }], eyeColor: 0x06070a, noseColor: 0x050508 }];
const cow = [HORSE, { metres: 1.35, length: 1.24, colors: { coat: C.soot, pale: C.wool, dark: C.hoof, bone: C.bone },
  trunk: [[0, 0.93, 0.6, 0.14], [0.06, 0.99, 0.52, 0.19], [0.2, 0.98, 0.45, 0.22], [0.45, 0.94, 0.4, 0.24], [0.65, 0.95, 0.41, 0.23], [0.82, 1.0, 0.42, 0.2], [0.93, 0.95, 0.47, 0.16], [1, 0.84, 0.56, 0.12]],
  neck: { at: [0.93, 0.8], len: 0.4, a: [12, 8], r: [[0, 0.22], [0.5, 0.17], [1, 0.13]], half: 0.6 }, head: { r: [0.15, 0.125, 0.11], pitch: -42, muzzle: { len: 0.17, r: [0.1, 0.082], up: 0, drop: 0, half: 0.9 }, cheek: [-0.01, -0.04, 0.03, 0.09], eye: [0.05, 0.04, 0.1] },
  ear: { at: [-0.08, 0.05, 0.1], len: 0.13, r: 0.045, tip: 0.02, back: 20, out: 76 }, mane: null, horns: [{ path: [[-0.04, 0.11, 0.05], [-0.02, 0.17, 0.13], [0.05, 0.25, 0.13]], r: [0.03, 0.012], ramp: 'bone' }],
  tail: { at: [-0.01, 0.95], len: 0.68, r: [[0, 0.035], [0.75, 0.02], [0.85, 0.05], [1, 0.03]], carry: -84, curl: -4 }, lumps: [{ of: 'trunk', from: [0.2, 0.43], to: [0.34, 0.41], r: [0.09, 0.07], half: 0.9, ramp: 'pale' }],
  marks: [{ on: 'trunk', spots: { size: 0.3, share: 0.5, seed: 11 }, ramp: 'pale' }, { on: 'trunk', b: [0.84, 2], ramp: 'pale' }, { on: 'head', s: [0.3, 2], b: [0, 0.34], ramp: 'pale' }, { on: 'muzzle', s: [0.5, 2], ramp: 'pale' }, { on: 'legs', s: [1.5, 2.7], ramp: 'pale' }, { on: 'tail', s: [0.8, 2], ramp: 'pale' }], gaits: { walk: { nod: 4 } } }];
const goat = [HORSE, { metres: 0.75, length: 1.14, colors: { coat: C.ash, pale: C.cream, dark: C.hoof, bone: C.bone }, neck: { at: [0.9, 0.82], len: 0.4, a: [52, 58], r: [[0, 0.17], [0.4, 0.13], [1, 0.1]], half: 0.65 },
  head: { r: [0.14, 0.11, 0.095], pitch: -34, muzzle: { len: 0.16, r: [0.08, 0.055], up: 0, drop: 0, half: 0.85 }, cheek: [-0.01, -0.03, 0.03, 0.08], eye: [0.06, 0.035, 0.09] }, ear: { at: [-0.07, 0.05, 0.08], len: 0.18, r: 0.045, tip: 0.02, back: 30, out: 66 }, mane: null,
  horns: [{ path: [[-0.03, 0.1, 0.035], [-0.1, 0.25, 0.06], [-0.23, 0.33, 0.1], [-0.34, 0.29, 0.13]], r: [0.04, 0.014], ramp: 'bone' }], lumps: [{ of: 'head', from: [0.12, -0.1], to: [0.09, -0.27], r: [0.04, 0.015], half: 0.8, ramp: 'pale' }],
  tail: { at: [0, 0.96], len: 0.16, r: [[0, 0.05], [1, 0.03]], carry: 34, curl: 10 }, marks: [{ on: 'trunk', b: [0, 0.16], ramp: 'dark', step: 1 }, { on: 'legs', s: [1.6, 3.2], ramp: 'dark', step: 1 }] }];
const deer = [HORSE, { metres: 1.1, length: 1.0, colors: { coat: C.roe, pale: C.tawny, dark: C.hoof, bone: C.bone }, mane: null, neck: { at: [0.9, 0.84], len: 0.56, a: [58, 64], r: [[0, 0.16], [0.4, 0.105], [1, 0.08]], half: 0.65 },
  head: { r: [0.125, 0.09, 0.08], pitch: -24, muzzle: { len: 0.15, r: [0.062, 0.042], up: 0, drop: 0, half: 0.85 }, cheek: [-0.01, -0.02, 0.03, 0.06], eye: [0.045, 0.025, 0.075] }, ear: { at: [-0.06, 0.07, 0.065], len: 0.18, r: 0.05, tip: 0.015, back: 24, out: 46 },
  tail: { at: [0, 0.93], len: 0.14, r: [[0, 0.05], [1, 0.03]], carry: -40, curl: 10 }, marks: [{ on: 'trunk', b: [0.78, 2], ramp: 'pale' }, { on: 'tail', b: [0.5, 2], ramp: 'pale' }, { on: 'neck', b: [0.8, 2], ramp: 'pale' }, { on: 'trunk', s: [0, 0.07], ramp: 'pale' }, { on: 'foot', ramp: 'dark' }],
  horns: [{ path: [[-0.03, 0.09, 0.03], [-0.12, 0.27, 0.12], [-0.05, 0.46, 0.2], [0.05, 0.56, 0.19]], r: [0.022, 0.01], ramp: 'bone' }, { path: [[-0.06, 0.14, 0.06], [0.08, 0.25, 0.09]], r: [0.014, 0.008], ramp: 'bone' }, { path: [[-0.11, 0.3, 0.13], [0.03, 0.39, 0.15]], r: [0.014, 0.008], ramp: 'bone' }, { path: [[-0.07, 0.42, 0.19], [-0.18, 0.55, 0.2]], r: [0.014, 0.008], ramp: 'bone' }] }];
const wolf = [FOX, { metres: 0.8, length: 1.14, colors: { coat: C.pelt, pale: C.fawn, dark: C.soot, edge: [0x908b82] },
  trunk: [[0, 0.88, 0.7, 0.06], [0.07, 0.945, 0.63, 0.1], [0.18, 0.97, 0.585, 0.115], [0.36, 0.955, 0.565, 0.11], [0.56, 0.955, 0.525, 0.12], [0.74, 0.985, 0.475, 0.135], [0.88, 1.0, 0.475, 0.14], [1, 0.9, 0.58, 0.1]],
  neck: { at: [0.9, 0.79], len: 0.36, a: [38, 26], r: [[0, 0.225], [0.45, 0.21], [1, 0.155]], half: 0.85 }, head: { r: [0.15, 0.125, 0.125], pitch: -14, muzzle: { len: 0.19, r: [0.078, 0.05], up: 0.005, drop: 0.012, half: 0.85 }, cheek: [-0.03, -0.07, 0.07, 0.12], eye: [0.08, 0.025, 0.09] },
  ear: { at: [-0.05, 0.09, 0.075], len: 0.16, r: 0.07, tip: 0.01, back: 8, out: 16 }, tail: { at: [0.02, 0.86], len: 0.56, r: [[0, 0.055], [0.3, 0.085], [0.7, 0.095], [1, 0.035]], carry: -78, curl: 4 },
  marks: [{ on: 'trunk', b: [0, 0.26], ramp: 'dark' }, { on: 'neck', b: [0, 0.3], ramp: 'dark' }, { on: 'trunk', b: [0.72, 2], ramp: 'pale' }, { on: 'neck', b: [0.55, 2], ramp: 'pale' }, { on: 'head', b: [0.5, 2], ramp: 'pale', step: 1 }, { on: 'muzzle', b: [0, 0.4], ramp: 'dark', step: 1 }, { on: 'muzzle', b: [0.58, 2], ramp: 'pale', step: 1 }, { on: 'legs', s: [0.9, 3], ramp: 'pale' }, { on: 'tail', b: [0, 0.4], ramp: 'dark' }, { on: 'tail', s: [0.8, 2], ramp: 'dark' }] }];
const cat = [FOX, { metres: 0.27, length: 1.34, colors: { coat: C.black, pale: C.grey, dark: C.black }, head: { r: [0.19, 0.17, 0.17], pitch: -8, muzzle: { len: 0.04, r: [0.09, 0.06], up: -0.02, drop: 0.01, half: 0.9 }, cheek: [0, -0.05, 0.06, 0.1], eye: [0.11, 0.02, 0.1] }, ear: { at: [-0.03, 0.12, 0.1], len: 0.15, r: 0.08, tip: 0.01, back: 4, out: 18 },
  tail: { at: [0.02, 0.88], len: 0.95, r: [[0, 0.05], [1, 0.035]], carry: 48, curl: 40 }, marks: [], eyeSize: 1.6 }];
/** locks of wool along the back, the breast, the breech and the ragged hem under the belly: none the size of the next @type {any[]} */
const wool = [[0.0, 0.74, 0.1], [0.03, 0.93, 0.1], [0.13, 1.01, 0.075], [0.25, 1.05, 0.1], [0.42, 1.045, 0.07], [0.54, 1.05, 0.09], [0.71, 1.06, 0.07], [0.84, 1.03, 0.1], [0.95, 0.94, 0.085], [1.0, 0.76, 0.1], [0.97, 0.58, 0.08], [0.08, 0.53, 0.075], [0.2, 0.45, 0.06], [0.33, 0.43, 0.085], [0.5, 0.41, 0.06], [0.62, 0.43, 0.08], [0.79, 0.45, 0.07]].map(([x, y, r], i) => ({ of: 'trunk', from: [x, y], to: [x + (i % 2 ? 0.05 : 0.02), y - (y > 0.7 ? -0.02 : 0.045)], r: [r, r * 0.6], half: 1.7, ramp: 'coat' }));
const sheep = [goat[0], goat[1], { length: 1.16, horns: null, lumps: wool, colors: { coat: C.wool, pale: C.wool, dark: C.soot, bone: C.bone }, neck: { at: [0.92, 0.82], len: 0.34, a: [44, 40], r: [[0, 0.2], [0.55, 0.17], [1, 0.1]], half: 0.75 },
  trunk: [[0, 0.88, 0.56, 0.14], [0.07, 0.97, 0.49, 0.19], [0.25, 1.01, 0.45, 0.23], [0.5, 1.0, 0.43, 0.24], [0.75, 1.01, 0.45, 0.22], [0.92, 0.96, 0.5, 0.18], [1, 0.84, 0.6, 0.12]],
  marks: [{ on: 'trunk', b: [0.7, 2], ramp: 'coat', step: -1 }, { on: 'neck', s: [0.72, 2], ramp: 'dark' }, { on: 'head', ramp: 'dark' }, { on: 'muzzle', ramp: 'dark' }, { on: 'legs', s: [0.5, 3.2], ramp: 'dark' }, { on: 'foot', ramp: 'dark' }, { on: 'ear', ramp: 'dark' }] }];
/** a hump over the shoulder, a rump lower than it, a broad low head on a neck as thick as the head */
const bear = [BEAR, { length: 1.22, colors: { coat: C.sable, pale: C.fawn, dark: C.soot },
  trunk: [[0, 0.8, 0.52, 0.13], [0.08, 0.89, 0.4, 0.2], [0.2, 0.935, 0.34, 0.24], [0.42, 0.92, 0.31, 0.25], [0.6, 0.945, 0.31, 0.25], [0.76, 1.02, 0.35, 0.23], [0.86, 1.01, 0.39, 0.21], [1, 0.84, 0.52, 0.14]],
  neck: { at: [0.9, 0.79], len: 0.25, a: [2, -8], r: [[0, 0.3], [0.5, 0.26], [1, 0.21]], half: 0.85 }, head: { r: [0.215, 0.19, 0.19], pitch: -16, muzzle: { len: 0.13, r: [0.11, 0.075], up: 0.0, drop: 0.02, half: 0.9 }, cheek: [-0.03, -0.06, 0.09, 0.14], eye: [0.13, 0.03, 0.1] },
  lumps: [{ of: 'trunk', from: [0.2, 0.38], to: [0.34, 0.33], r: [0.1, 0.07], half: 1.2, ramp: 'coat' }, { of: 'trunk', from: [0.5, 0.33], to: [0.62, 0.3], r: [0.08, 0.06], half: 1.2, ramp: 'coat' }, { of: 'trunk', from: [0.02, 0.66], to: [-0.01, 0.5], r: [0.1, 0.07], half: 1.2, ramp: 'coat' }],
  marks: [{ on: 'muzzle', ramp: 'pale', step: 1 }, { on: 'trunk', s: [0.64, 0.84], b: [0, 0.3], ramp: 'coat', step: 1 }, { on: 'legs', s: [0.5, 2], ramp: 'dark' }, { on: 'foot', ramp: 'dark' }] }];
/** height at the withers beside a person of 62 px, the row, the gait it takes by itself and its speed in px/s */
const FOUR = {
  dog: { h: 23, row: dog, gait: 'trot', speed: 46, idle: ['sit', 'look'] }, hound: { h: 27, row: [...dog, { colors: { coat: C.black, pale: C.black, dark: C.black, edge: [C.black[5]] } }], gait: 'walk', speed: 22, idle: ['look'], eyes: RED[3] }, wolf: { h: 29, row: wolf, gait: 'trot', speed: 50, idle: ['look'] },
  goat: { h: 27, row: goat, gait: 'walk', speed: 18, idle: ['graze', 'look'] }, sheep: { h: 26, row: sheep, gait: 'walk', speed: 14, idle: ['graze'] }, cow: { h: 47, row: cow, gait: 'walk', speed: 18, idle: ['graze', 'look'] },
  bull: { h: 51, row: [...cow, { colors: { coat: C.black, pale: C.black, dark: C.hoof, bone: C.bone }, lumps: [{ of: 'trunk', from: [0.74, 0.96], to: [0.88, 0.94], r: [0.12, 0.1], half: 0.8 }], marks: [] }], gait: 'walk', speed: 18, idle: ['look'] },
  horse: { h: 56, row: HORSE_ROW(), gait: 'walk', speed: 26, idle: ['graze', 'look'] }, deer: { h: 38, row: deer, gait: 'walk', speed: 22, idle: ['graze', 'look'] }, doe: { h: 34, row: [...deer, { horns: null }], gait: 'walk', speed: 22, idle: ['graze', 'look'] },
  bear: { h: 42, row: bear, gait: 'walk', speed: 20, idle: ['look'] }, cat: { h: 11, row: cat, gait: 'walk', speed: 14, idle: ['sit', 'look'] },
};
function HORSE_ROW() { return [HORSE, { colors: { coat: C.bay, pale: C.ash, dark: C.hoof }, tail: { at: [-0.025, 0.9], len: 0.72, r: [[0, 0.035], [0.25, 0.05], [0.6, 0.07], [0.85, 0.06], [1, 0.015]], carry: -80, curl: -6 } }]; }
/** how fast each flees, px/s (a deer 13 m/s would be 460: gone in a blink; it is held to what the eye can follow) @type {Record<string, number>} */
const RUN = { dog: 210, hound: 200, wolf: 215, goat: 150, sheep: 110, cow: 120, bull: 170, horse: 290, deer: 270, doe: 270, bear: 190, cat: 150 };
const STAND = [[0.02, 0], [-0.1, 0], [-0.05, 0], [0.09, 0]];
/** poses only a fright makes */
const DIP = { hip: 0.82, chest: 0.76, neck: -8 }, REAR = { hip: 0.86, chest: 1.5, shift: -0.14, neck: 8, head: -6, ear: -0.9, tail: 14, jaw: 0.5, feet: [[0.3, 0.62], [0.12, 0.44], [-0.02, 0], [0.16, 0]], fold: 0.7 }, ARCH = { hip: 1.12, chest: 1.0, arch: 0.2, neck: -4, head: -8, ear: -1, jaw: 0.8, tail: 34, feet: [[-0.06, 0], [-0.12, 0], [0.08, 0], [0.16, 0]] }, STOMP = { feet: [[0.1, 0.3], [-0.1, 0], [-0.05, 0], [0.09, 0]], fold: 0.5 };
/** postures it stays in, over those of the engine (../engine/anim/quad-poses.js): a dog, a cat, and what has hoofs, which folds its fore legs under itself */
const PAWS = [[0.36, 0, 0.03], [0.3, 0], [0.34, 0, 0.05], [0.42, 0]], UNDER = [[-0.02, 0], [0.02, 0], [0.34, 0, 0.05], [0.42, 0]], BED = { hip: 0, chest: 0, heel: 1, drop: 1 };
const POSTURES = /** @type {Record<string, Record<string, any>>} */ ({
  paws: { lie: 'lie', rest: { ...BED, feet: PAWS, nose: 0.1, steep: 40, face: -4, arc: -4, ear: -0.15 }, sleep: { ...BED, feet: PAWS, nose: 0.07, steep: 42, face: -2, arc: -4, eye: 1, ear: -0.6 },
    cower: { ...BED, feet: [[0.2, 0], [0.12, 0], [0.3, 0, 0.05], [0.38, 0]], chest: 0.06, arch: 0.05, nose: 0.24, steep: 24, face: 4, arc: 0, look: 26, ear: -1, tail: -30, wrap: 1 }, hackles: { hip: 1.02, chest: 0.84, shift: 0.05, arch: 0.05, neck: -30, head: 10, ear: -0.9, tail: 58, feet: [[0.16, 0], [-0.02, 0], [-0.16, 0], [0, 0]] } },
  cat: { lie: 'loaf', rest: { ...BED, feet: UNDER, fold: 1, neck: -8, head: -4 }, sleep: 'curl', cower: { hip: 0.26, chest: 0.16, neck: -30, head: 6, ear: -1, tail: -30, wrap: 1, look: 30, feet: [[0.1, 0], [-0.02, 0], [0.1, 0], [0.2, 0]], heel: 0.7 }, hackles: ARCH },
  hoof: { lie: 'loaf', rest: { ...BED, feet: UNDER, fold: 1, neck: -4, head: -12, ear: -0.4 }, sleep: 'nap', cower: { ...BED, feet: UNDER, fold: 1, neck: -26, head: -6, ear: -1, look: 24 } },
});
const KIN = (/** @type {string} */ k) => (k === 'cat' ? 'cat' : ['dog', 'hound', 'wolf', 'bear'].includes(k) ? 'paws' : 'hoof');
const STAYS = ['stand', 'sit', 'lie', 'rest', 'sleep', 'cower'], STARTS = ['alert', 'stare', 'bolt', 'flinch', 'shake', 'backAway'];
/** What each kind can be told to do, as `acts` [[t, act, …]] or, for what it stays in, as `pose`: for who binds the words of a script @type {Record<string, string[]>} */
export const CREATURE_ACTS = Object.freeze({
  ...Object.fromEntries(['dog', 'hound', 'wolf'].map((k) => [k, [...STAYS, ...STARTS, 'hackles', 'growl', 'bark', 'barkAt', 'howl', 'whine', 'scratch', 'lunge', 'wag']])),
  cat: [...STAYS, ...STARTS, 'hackles', 'arch', 'hiss', 'call', 'scratch', 'lunge'], bear: ['stand', 'lie', 'rest', 'sleep', ...STARTS, 'growl', 'lunge', 'scratch'],
  ...Object.fromEntries(['goat', 'sheep', 'cow', 'bull', 'horse', 'deer', 'doe'].map((k) => [k, ['stand', 'lie', 'rest', 'sleep', 'cower', ...STARTS, 'stomp', 'call', ...(k === 'horse' ? ['rear'] : [])]])),
});
/** What stories say of an animal and the act that shows it, the first that fits; an act the kind has not is passed over. @type {[RegExp, string][]} */
export const CREATURE_SAYS = [
  [/\b(?:stopped|quit) (?:bark|growl|howl|whin|scratch)\w*|\bwent (?:quiet|silent)\b/, 'alert'], [/\b(?:never|did(?:n't| not)|does(?:n't| not)|no longer) (?:bark|growl|howl|whin|move|make)\w*/, 'stare'],
  [/\b(?:hackles|hair (?:on (?:its|his|her) (?:back|neck) )?(?:stood|standing|was|went|rose|up)|fur (?:stood|standing|bristl\w+|on end)|bristl\w+)/, 'hackles'], [/\bback(?:ed|ing|s)? (?:away|off|up|out|into|from)\b/, 'backAway'], [/\bbark\w* (?:at|toward)/, 'barkAt'], [/\bbark\w*/, 'bark'], [/\b(?:growl|snarl)\w*/, 'growl'], [/\bhowl\w*/, 'howl'], [/\b(?:hiss|spat)\w*/, 'hiss'],
  [/\b(?:whin(?:e|ed|es|ing)|whimper\w*)\b/, 'whine'], [/\b(?:scratch|claw|paw(?:ed|ing))\w* (?:at|on)\b/, 'scratch'], [/\b(?:meow|mew|miaow|bleat|moo(?:ed|ing)|low(?:ed|ing)|neigh|whinn|bellow|scream)\w*/, 'call'], [/\b(?:ears? (?:flat|back|down|pinned)|tail (?:\w+ )?(?:between|tucked|under|in)|cower\w*|cring\w*|hid|hiding|hides?|would(?:n't| not) come out|shak(?:ing|en)|trembl\w*|shiver\w*)\b/, 'cower'],
  [/\b(?:slept|asleep|sleeping|sleeps)\b/, 'sleep'], [/\b(?:head|chin|nose) (?:down )?(?:on|between) (?:its|his|her) (?:\w+ )?(?:paws|legs)\b/, 'rest'], [/\b(?:lay|lying|lies|laid|curled)\b/, 'lie'], [/\b(?:sat|sits|sitting)\b/, 'sit'], [/\b(?:bolted|ran|fled|took off|shot (?:out|off|past|under))\b/, 'bolt'], [/\b(?:flinched|jumped back|yelped|started)\b/, 'flinch'],
  [/\b(?:lifted|raised|pricked|cocked|turned) (?:up )?(?:its|his|her) (?:head|ears?)\b|\blooked up\b|\bwent (?:still|rigid|stiff)\b/, 'alert'], [/\b(?:stared|staring|stares|watched|watching|looked|looking)\b/, 'stare'], [/\b(?:reared)\b/, 'rear'], [/\b(?:stamped|stomped|pawed the ground)\b/, 'stomp'], [/\bwagg\w*/, 'wag'], [/\b(?:stood|standing|stands)\b/, 'stand'], [/\b(?:under|underneath|beneath) the \b/, 'rest']];
/** the act in what is said of an animal of this kind, or '' @param {string} kind @param {string} words */
export function actSaid(kind, words) { const can = CREATURE_ACTS[kind] ?? [], low = words.toLowerCase().replace(/\u2019/g, "'"); for (const [re, act] of CREATURE_SAYS) if (re.test(low)) { if (can.includes(act)) return act; if (act === 'barkAt' && can.includes('call')) return 'call'; } return ''; }
/** a pose by the word it is asked for @param {string} kind @param {any} p */
const postureOf = (kind, p) => (typeof p !== 'string' ? p : POSTURES[KIN(kind)][p] ?? POSE_OF[/** @type {'graze'} */ (p)] ?? p);

/** acts as cues of the engine, when its eyes throw the light back, its hair stands, and it goes backwards @param {any} o @param {string} kind @param {number} x0 */
function fright(o, kind, x0) {
  /** @type {any[]} */ const cues = [], shine = [], busy = [], up = [], back = []; let x = x0, rest = STAYS.includes(o.pose) ? o.pose : 'stand'; const flag = kind === 'deer' || kind === 'doe', run = RUN[kind], ears = { ear: 1 }, can = CREATURE_ACTS[kind];
  const at = (/** @type {string} */ p) => postureOf(kind, p), isDown = () => rest !== 'stand' && rest !== 'sit';
  const acts = [...(o.acts ?? [])].sort((a, b) => a[0] - b[0]);
  for (let n = 0; n < acts.length; n++) {
    const [t, act, a, b] = acts[n]; if (!can.includes(act)) throw new Error(`${kind}: act "${act}"? (${can.join(' ')})`);
    const q = typeof a === 'object' && a ? a : b ?? {}, hold = q.hold ?? 2.4, quick = act === 'alert', low = isDown(), to = (/** @type {number} */ X, /** @type {number} */ T0, /** @type {number} */ v) => { const D = Math.abs(X - x), sec = D / v + 0.3; cues.push({ t: T0, gait: 'gallop', speed: v, accel: v * 5, to: X }); x = X; rest = 'stand'; return T0 + sec; }; let end = t + hold;
    /** up on its legs first, if it lies @type {(q?: number) => number} */ const rise = (q = 0.5) => { if (rest === 'stand') return t; cues.push({ t, pose: 'stand', in: q }); return t + q + 0.1; }, settle = (/** @type {number} */ T1, s = 0.9) => { if (rest !== 'stand' && !(acts[n + 1]?.[0] < T1 + 0.5)) cues.push({ t: T1, pose: at(rest), in: s }); };
    if (STAYS.includes(act)) { const deep = act === 'cower'; cues.push({ t, pose: at(act), in: q.in ?? (deep ? 0.35 : act === 'stand' ? 0.6 : 1.1) }); rest = act; end = 1e9; if (q.hold) { cues.push({ t: t + hold, pose: 'stand', in: 0.8 }); rest = 'stand'; end = t + hold; } else if (acts[n + 1]) end = acts[n + 1][0]; if (deep && q.shine !== false) shine.push([t + 0.4, Math.min(end, t + 9)]); }
    else if (act === 'alert' || act === 'stare') { if (!low && rest !== 'sit') cues.push({ t, pose: 'stand', in: quick ? 0.16 : 1.1 }); else if (rest === 'rest' || rest === 'sleep' || rest === 'cower') { cues.push({ t, pose: at('lie'), in: quick ? 0.14 : 0.9 }); settle(t + hold + 0.4); } cues.push({ t: t + (quick ? 0.02 : 0.3), add: { look: q.look ?? 80, neck: 9, ...ears, ...(flag && quick ? { tail: 70 } : {}) }, in: quick ? 0.1 : 1.3, hold, out: 0.5 }); if (q.shine !== false) shine.push([t + (quick ? 0.1 : 1.2), t + hold + (quick ? 0 : 1)]); }
    else if (act === 'bolt') { cues.push({ t, pose: 'stand', in: low ? 0.2 : 0.12 }, { t: t + 0.01, add: { look: 60, neck: 8, ear: 1 }, in: 0.08, hold: 0.28, out: 0.12 }, { t: t + 0.26, add: DIP, in: 0.1, hold: 0.06, out: 0.2 }); if (flag) cues.push({ t: t + 0.3, add: { tail: 95 }, in: 0.1, hold: 3, out: 0.3 }); end = to(typeof a === 'number' ? a : x + 500, t + 0.4, run); }
    else if (act === 'lunge') { cues.push({ t, pose: 'stand', in: low ? 0.18 : 0.1 }, { t, add: { ...DIP, neck: -16, ear: -1, jaw: 0.3, look: 26 }, in: 0.16, hold: 0.18, out: 0.14 }); const s = to(a, t + 0.34, run); cues.push({ t: s - 0.06, pose: 'drag', in: 0.1 }, { t: s - 0.04, add: { jaw: 1, ear: -1, look: 34, neck: 12 }, in: 0.08, hold: 0.7, out: 0.3 }, { t: s + 0.9, pose: 'stand', in: 0.5 }); shine.push([s, s + 0.8]); end = s + 1.4; }
    else if (act === 'growl') { if (low) { cues.push({ t, pose: at('lie'), in: 0.3 }, { t, add: { jaw: 0.5, ear: -0.8, look: 26, neck: -14, head: 6 }, in: 0.3, hold, out: 0.3 }); settle(t + hold + 0.4); } else { cues.push({ t, pose: 'brace', in: 0.4 }, { t, add: { jaw: 0.5, ear: -0.35, look: 26, neck: 16, tail: 30 }, in: 0.3, hold, out: 0.3 }, { t: t + hold, pose: at(rest), in: 0.5 }); } up.push([t + 0.3, t + hold + 0.2]); shine.push([t + 0.2, t + hold]); }
    else if (act === 'hackles' || act === 'arch' || act === 'hiss') { const cat = kind === 'cat'; cues.push({ t, pose: cat ? ARCH : at('hackles'), in: cat ? 0.09 : 0.3 }, { t, add: cat ? { look: 56, jaw: act === 'hiss' ? 0.3 : -0.5 } : { look: 20, jaw: 0.35 }, in: cat ? 0.07 : 0.3, hold, out: 0.4 }, { t: t + hold, pose: at(rest), in: 0.8 }); up.push([t + (cat ? 0.05 : 0.2), t + hold + 0.3]); shine.push([t + 0.05, t + hold]); }
    else if (act === 'bark' || act === 'barkAt') {
      let T0 = act === 'bark' && low && !q.up ? t : rise(0.35), n1 = act === 'bark' ? (typeof a === 'number' ? a : q.n ?? 3) : q.n ?? 7; if (act === 'barkAt' && typeof a === 'number') { cues.push({ t: T0, face: a < x ? -1 : 1, in: 0.3 }); T0 += 0.3; } else if (!low) cues.push({ t, pose: 'stand', in: 0.2 });
      if (q.secs) n1 = Math.max(1, Math.round(q.secs / 0.52)); let u = T0 + 0.15; for (let i = 0; i < n1; i++) { const gap = 0.34 + 0.14 * hash1(i, 5) + (i % 3 === 2 ? 0.45 : 0); cues.push({ t: u, add: low && act === 'bark' ? { jaw: 1, neck: 16, head: 8, ear: -0.4 } : { jaw: 1, neck: 12, head: 8, shift: 0.05, ear: -0.4, chest: 1.06, tail: 12 }, in: 0.05, hold: 0.07, out: 0.12 }); u += gap; }
      end = u + 0.1; if (act === 'barkAt') { up.push([T0, end]); settle(end + 0.5); }
    }
    else if (act === 'howl') { const T0 = rest === 'sit' ? t : rise(), L = q.hold ?? 3; cues.push({ t: T0, add: { neck: 34, curve: 10, head: 62, jaw: 0.6, ear: -1, tail: -8 }, in: 0.7, hold: L, out: 0.6 }); end = T0 + L + 1.3; settle(end); }
    else if (act === 'call') { const L = q.hold ?? 0.9; cues.push({ t, add: { neck: kind === 'horse' ? 12 : 4, head: 20, jaw: kind === 'cat' ? 0.7 : 1, ear: -0.3, shift: low ? 0 : 0.03 }, in: 0.16, hold: L, out: 0.3 }); end = t + L + 0.5; }
    else if (act === 'whine') { const L = q.hold ?? 2; for (let i = 0; i * 0.9 < L; i++) cues.push({ t: t + i * 0.9, add: { neck: 7, head: 12, jaw: 0.2, ear: -0.8, look: 24 }, in: 0.14, hold: 0.3, out: 0.3 }); end = t + L + 0.3; }
    else if (act === 'wag') { cues.push({ t, wag: 34, hz: 2.6 }, { t: t + hold, wag: 0 }); }
    else if (act === 'scratch') { const T0 = rise(), L = q.hold ?? 2.2; if (typeof a === 'number') cues.push({ t: T0, face: a < x ? -1 : 1, in: 0.3 }); cues.push({ t: T0 + 0.3, pose: { chest: 1.1, hip: 0.9, shift: -0.06, neck: 16, head: 6, ear: 0.5, feet: [[0.46, 0.62], [0.06, 0], [-0.05, 0], [0.09, 0]] }, in: 0.3 });
      for (let i = 0; i * 0.34 < L; i++) cues.push({ t: T0 + 0.7 + i * 0.34, pose: { chest: 1.1, hip: 0.9, shift: -0.06, neck: 16, head: 6, ear: 0.5, feet: [[i % 2 ? 0.46 : 0.42, i % 2 ? 0.66 : 0.34], [0.06, 0], [-0.05, 0], [0.09, 0]] }, in: i % 2 ? 0.2 : 0.11 }); end = T0 + 0.8 + L; cues.push({ t: end, pose: at(rest), in: 0.5 }); }
    else if (act === 'backAway') { const T0 = rise(0.35), D = typeof a === 'number' ? Math.abs(a) : q.by ?? (q.hold ? q.hold * 14 : 44), v = q.speed ?? (kind === 'cat' ? 13 : 20) * (RUN[kind] > 250 ? 1.3 : 1); back.push({ t: T0 + 0.1, D, v, look: q.look ?? 18, kin: KIN(kind) }); end = T0 + 0.6 + D / v + 0.5; up.push(KIN(kind) === 'paws' ? [T0, end] : [0, 0]); settle(end + 0.3); if (rest !== 'stand' && acts[n + 1]?.[0] < end + 0.8) rest = 'stand'; }
    else if (act === 'flinch') { if (low) { cues.push({ t, add: { look: 62, ear: -1, neck: 14, shift: -0.06 }, in: 0.07, hold: 0.5, out: 0.4 }); } else cues.push({ t, pose: 'drag', in: 0.1 }, { t, add: { look: 62, ear: -1, neck: 14 }, in: 0.07, hold: 0.5, out: 0.4 }, { t: t + 0.7, pose: at(rest), in: 0.5 }); end = t + 1.3; }
    else if (act === 'stomp') { cues.push({ t, pose: STOMP, in: 0.22 }, { t: t + 0.3, pose: 'stand', in: 0.07 }, { t, add: { look: 70, ear: 1 }, in: 0.1, hold: 1, out: 0.3 }); end = t + 1.2; }
    else if (act === 'shake') { for (let i = 0; i < 6; i++) cues.push({ t: t + i * 0.09, add: { tilt: i % 2 ? 20 : -20, ear: -0.6 }, in: 0.04, hold: 0.01, out: 0.05 }); end = t + 0.8; }
    else if (act === 'rear') { cues.push({ t, add: { chest: 0.9, neck: -8, ear: -1 }, in: 0.12, hold: 0.02, out: 0.16 }, { t: t + 0.16, pose: REAR, in: 0.34 }, { t: t + 1.1, pose: 'stand', in: 0.28 }); end = t + 1.6; }
    busy.push([t - 1.2, rest !== 'stand' ? 1e9 : end + 1.5]);
  }
  return { cues, shine, busy, up, back };
}
const POSE_OF = { graze: 'drink', watch: 'look' };

/** The take of one that may also go backwards: a walk to where it stands, read from its end to its start, so every foot comes down and carries as in any walk, and the next take goes on from there.
 *  @param {any} body @param {any} o of take() @param {any[]} back @param {number} k */
function takeRound(body, o, back, k) {
  const T = o.T, tail = (/** @type {number} */ S) => o.cues.filter((/** @type {any} */ c) => c.t >= S - 1e-6).map((/** @type {any} */ c) => ({ ...c, t: c.t - S }));
  /** @type {any[]} */ const parts = []; let S = 0, x = 0, yaw = o.heading, pose = o.pose;
  for (const b of back) {
    if (b.t >= T - 2) break;
    const main = body.take({ ...o, T: Math.max(0.1, b.t - S + 0.05), x, heading: yaw, pose, cues: tail(S).filter((/** @type {any} */ c) => c.t < b.t - S) }); parts.push({ a: S, b: b.t, take: main, rev: 0 });
    main.at(Math.max(0, b.t - S - 0.02)); const X = main.x, dir = Math.cos(body.pose.yaw) < 0 ? -1 : 1, D = Math.round(b.D * k), sec = b.D / b.v + 1.3, from = X - dir * D;
    const rev = body.take({ T: sec, x: from, y: 0, heading: dir < 0 ? Math.PI : 0, pose: 'stand', life: 0, seed: o.seed, cues: [{ t: 0.25, gait: 'walk', speed: b.v * k, to: X }, { t: 0.1, add: { look: b.look, ...(b.kin === 'hoof' ? { neck: 8, ear: 0.6 } : { neck: -12, hip: -0.1 + 1, chest: 0.92, ear: -1, tail: -14 }) }, in: 0.35, hold: sec - 0.95, out: 0.35 }] });
    parts.push({ a: b.t, b: b.t + sec, take: rev, rev: 1 }); S = b.t + sec; x = from; yaw = dir < 0 ? Math.PI : 0; pose = 'stand';
  }
  if (S < T) parts.push({ a: S, b: 1e9, take: body.take({ ...o, T: T - S, x, heading: yaw, pose, cues: tail(S) }), rev: 0 });
  let p = parts[0]; if (parts.length === 1) return p.take;
  return { get x() { return p.take.x; }, at(/** @type {number} */ t) { p = parts.find((q) => t < q.b) ?? parts[parts.length - 1]; const n = p.take.T - 0.02; p.take.at(clamp(p.rev ? p.b - t : t - p.a, 0, n)); return this; } };
}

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
/** What stands up to a pace behind the people belongs to their plane: their lamps and no haze. Behind it the engine takes it for background, and a dog under a table or in ground fog is gone. (`clear`: from further away too) @param {any} o */
const NEAR = (o) => { const d = o.depth ?? 0; return o.z === undefined && d > 0 && (d <= 0.9 || o.clear) ? { ...o, z: 0.4 + 0.02 * Math.min(1, d / 4) } : o; };
/** hair on end, over the shoulder and down the back; of a cat the tail too @param {number[][]} at */
const ridge = (at) => at.map(([x, y, h]) => ({ of: 'trunk', from: [x, y - 0.03], to: [x - 0.05, y + h], r: [0.045, 0.006], half: 0.5, ramp: 'dark' }));
const BRISTLE = /** @type {Record<string, any>} */ ({ dog: { lumps: ridge([[0.96, 0.98, 0.13], [0.86, 1.0, 0.15], [0.76, 0.99, 0.13], [0.65, 0.97, 0.1], [0.53, 0.96, 0.09], [0.4, 0.96, 0.08], [0.26, 0.97, 0.09], [0.13, 0.95, 0.08]]) }, cat: { tail: { at: [0.02, 0.88], len: 0.95, r: [[0, 0.06], [0.3, 0.13], [0.7, 0.13], [1, 0.04]], carry: 48, curl: 40 }, lumps: ridge([[0.8, 1.0, 0.13], [0.6, 1.0, 0.16], [0.4, 1.0, 0.16], [0.2, 0.98, 0.12]]) } });
BRISTLE.hound = BRISTLE.wolf = BRISTLE.dog;
/** the colour of a calm eye in a dark head */
const GLINT = /** @type {Record<string, number>} */ ({ dog: 0xb58d5e, wolf: 0xd8b684, cat: 0x93876c, bear: 0x916a44, bull: 0x6a4e3c, cow: 0x6a4e3c, horse: 0x6a4e3c });
/** One on four legs. */
function four(/** @type {string} */ kind) {
  const q = /** @type {any} */ (FOUR)[kind];
  return { high: Math.round(q.h * 1.3), make(/** @type {any} */ ctx, /** @type {any} */ o) {
    const L = laneOf(ctx, NEAR(o)), H = Math.max(8, Math.round(q.h * L.scale)), k = H / q.h, T = Math.max(8, o.T ?? 240), x = o.track ? o.track(0).x : o.x ?? 240, y = o.y ?? L.ground, d = L.dye, dyeRamp = (/** @type {any} */ R) => (d ? Array.from(R, d) : R);
    const row = [].concat(q.row, o.colors ? [{ colors: o.colors }] : []), merged = Object.assign({}, .../** @type {any[]} */ (row).map((/** @type {any} */ R) => R.colors ?? {}));
    const make = (/** @type {any[]} */ more) => createBody({ built: onFour(), row: [...row, ...more, { colors: Object.fromEntries(Object.entries(merged).map(([n, R]) => [n, dyeRamp(R)])) }], size: H, z: L.z, shadow: !d, ...(d || kind === 'sheep' ? {} : { edge: [{ color: merged.edge?.[0] ?? merged.coat[merged.coat.length - 1], light: [-0.35, -1] }] }), mat: DULL[o.depth === undefined || Math.abs(o.depth) < 0.35 ? 'lane' : ['dog', 'hound', 'wolf', 'cat', 'bull', 'sheep'].includes(kind) ? (H < 30 ? 'small' : 'large') : H < 30 ? 'large' : 'plain']() });
    // (it is played in its own px round 0: a lane of its own scrolls by itself, its steps stay whole)
    const F = fright(o, kind, o.track ? x : [].concat(o.to ?? []).length && !Array.isArray(o.to) ? o.to : Array.isArray(o.to) && o.to.length ? o.to[o.to.length - 1][1] : x);
    const cues = [...wayOf(o, q).filter((/** @type {any} */ c) => c.to !== undefined || !F.busy.some(([a, b]) => c.t > a && c.t < b)), ...F.cues].map((/** @type {any} */ c) => ({ ...c, ...(c.to !== undefined ? { to: Math.round((c.to - x) * k) } : {}), ...(c.speed !== undefined ? { speed: c.speed * k } : {}) })).sort((/** @type {any} */ a, /** @type {any} */ b) => a.t - b.t).filter((/** @type {any} */ c) => c.t < T);
    const start = { T, x: 0, y: 0, heading: (o.dir ?? 1) < 0 ? Math.PI : 0, pose: postureOf(kind, o.pose ?? 'stand'), cues, life: o.life ?? 1, seed: o.seed ?? 1 }, body = make([]), take = takeRound(body, start, F.back, k);
    // its hair on end: the same body in a rougher coat, moved by the same cues
    const hair = BRISTLE[kind] && F.up.length ? make([BRISTLE[kind]]) : null, rough = hair && takeRound(hair, start, F.back, k), glint = GLINT[kind];
    const eyes = o.eyes === true ? q.eyes ?? GLOW[3] : o.eyes ?? (kind === 'hound' ? q.eyes : null), E = new Float64Array(3);
    return { body, take, reset() {}, update() {}, at(/** @type {number} */ t, /** @type {any} */ shot) { take.at(clamp(t, 0, T - 0.02)); return L.at(x + take.x / k, y, shot); },
      draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
        const up = rough && F.up.some(([a, b]) => t > a && t < b), on = up ? rough : take, B = /** @type {any} */ (up ? hair : body);
        on.at(clamp(t, 0, T - 0.02)); const u = on.x, p = L.at(x, y, shot, r); if (!L.sees(p.x + u, H * 1.6, shot, r)) return;
        B.draw(r, p.x + Math.round(u), p.y, L.z); plain(r); if (!d) wetOf(ctx)?.stand(p.x + Math.round(u), p.y, Math.round(H * 2), Math.round(H * 1.5), L.z); const shine = F.shine.some(([a, b]) => t > a && t < b); if ((!eyes && !shine && (!glint || d)) || !B.eye.on || B.vec[QV.EYE] > 0.5) return;
        // the light in its eyes: a dot that is shut with the eye; a faint one always, so that a dark head has a face
        B.joint('eye')(0, E); r.batch.style({ z: L.z - 0.006, occ: 0, emis: eyes || shine ? 190 : 42 }).rect(Math.round(E[0]), Math.round(E[1]), Math.max(1, Math.round(k)), 1, eyes ?? (shine ? GLOW[3] : glint)); plain(r);
      } };
  } };
}

// ---------------------------------------------------------------------------------------------------------------- wings
/** feathers of a crow at rest: a level back, a deep breast, legs one sees */
const CORVID = { colors: { coat: C.black, bill: [0x0c0b0e, 0x17151a, 0x25232a, 0x3a3740] }, trunk: [[0, 0.07, -0.07, 0.08], [0.22, 0.19, -0.2, 0.18], [0.52, 0.23, -0.29, 0.22], [0.8, 0.21, -0.26, 0.21], [1, 0.12, -0.13, 0.13]], ground: { pitch: 17, neck: [58, 58, 22], head: -4, tail: -4 }, legs: { at: [0.44, -0.18, 0.08], len: [0.27, 0.29], r: 0.034, thigh: [0.13, 0.06], toes: [0.19, 0.11], foot: [0.06, 0.1], stand: 0.99 } };
const WINGS = {
  crow: { s: 38, row: [CROW, CORVID] }, raven: { s: 48, row: [CROW, CORVID, { head: { r: [0.19, 0.16, 0.15], eye: [0.08, 0.03, 0.1], beak: { len: 0.31, r: [0.085, 0.03], drop: 0.05 } } }] },
  bird: { s: 20, row: [CROW, { colors: { coat: C.roe, bill: C.bone }, trunk: [[0, 0.07, -0.07, 0.08], [0.22, 0.19, -0.22, 0.18], [0.52, 0.24, -0.33, 0.23], [0.8, 0.22, -0.28, 0.22], [1, 0.14, -0.14, 0.15]], slots: 0, beat: { like: 'bound', hz: 6 } }] },
  // a barrel with a round head as broad as itself, no neck, short tail, dark eyes in a pale disc
  owl: { s: 62, row: [CROW, { colors: { coat: C.brown, bill: C.bone, pale: C.fawn }, trunk: [[0, 0.1, -0.1, 0.12], [0.2, 0.25, -0.27, 0.25], [0.5, 0.31, -0.34, 0.31], [0.8, 0.3, -0.33, 0.3], [1, 0.24, -0.24, 0.25]], head: { r: [0.31, 0.28, 0.3], eye: [0.19, 0.04, 0.12], beak: { len: 0.07, r: [0.05, 0.02], drop: 0.06 } }, neck: { at: [0.9, 0.02], len: 0.05, r: [[0, 0.27], [1, 0.27]] },
    ground: { pitch: 72, neck: [84, 84, 60], head: -4, tail: -14 }, tail: { len: 0.42, half: 0.1, tent: 8, fan: [6, 26], shape: [[0, 1], [1, 0.9]], feathers: 6 }, legs: { at: [0.16, -0.14, 0.1], len: [0.14, 0.14], r: 0.05, thigh: [0.14, 0.08], toes: [0.14, 0.08], foot: [0.06, 0.08], stand: 0.96 },
    marks: [{ on: 'trunk', b: [0.45, 2], ramp: 'pale', step: 1 }, { on: 'trunk', bars: { every: 0.16, duty: 0.35 }, step: -1 }, { on: 'feathers', bars: { every: 0.2, duty: 0.3 }, step: -1 }], eyeColor: 0x07060a, eyeSize: 1.5 }] },
  gull: { s: 44, row: [CROW, { ...CORVID, colors: { coat: C.ash, bill: C.tawny, dark: C.soot, pale: C.cream }, marks: [{ on: 'trunk', b: [0.4, 2], ramp: 'pale', step: -1 }, { on: 'head', ramp: 'pale', step: -1 }, { on: 'neck', ramp: 'pale', step: -1 }], beat: { like: 'deep', hz: 2 } }] }, bat: { s: 30, row: [BAT, { colors: { coat: C.night, skin: [0x0c080d, 0x171017, 0x241a20, 0x35282d, 0x4a3a3d], pink: [0x2c2024, 0x49373a, 0x69504f] } }] },
};
/** A bat on the wing, drawn: a hand of long fingers with skin between them, its hem in bows; the near wing larger than the far one. Four places of the beat. @param {number} size from tip to tip */
function batArts(/** @type {number} */ size) {
  const h = size / 2, W = Math.ceil(size * 1.15) + 2, H = Math.ceil(size * 1.1) + 2, S = [0x0c080d, 0x171017, 0x261b21, 0x3a2b30, 0x524042], F = C.night;
  return [[58, 34], [18, 2], [-26, -58], [8, 52]].map(([a, b], f) => createArt(W, H, W / 2, H / 2, (/** @type {any} */ A) => {
    const R = Math.PI / 180, at = (/** @type {number[]} */ p) => [W / 2 + p[0] * h, H / 2 - p[1] * h];
    for (const [sg, k] of [[-1, 0.86], [1, 1]]) {
      const w = [0.06 + 0.4 * Math.cos(a * R), 0.1 + 0.4 * Math.sin(a * R)], fan = (/** @type {number} */ d, /** @type {number} */ l) => [w[0] + l * Math.cos((b - d) * R), w[1] + l * Math.sin((b - d) * R)], T = fan(0, 0.56), F1 = fan(44, 0.5), F2 = fan(84, 0.42), hip = [0.05, -0.2], mid = (/** @type {number[]} */ p, /** @type {number[]} */ q, /** @type {number} */ u) => [p[0] + (q[0] - p[0]) * 0.5 + (w[0] - (p[0] + q[0]) / 2) * u, p[1] + (q[1] - p[1]) * 0.5 + (w[1] - (p[1] + q[1]) / 2) * u];
      const P = [[0.04, 0.1], w, T, mid(T, F1, 0.3), F1, mid(F1, F2, 0.3), F2, mid(F2, hip, 0.32), hip].map(([x, y]) => at([sg * x * k, y * (k * 0.5 + 0.5)]));
      A.poly(P, S, sg < 0 ? 1 : 2, { grain: 0 }); const J = (/** @type {number[]} */ p) => at([sg * p[0] * k, p[1] * (k * 0.5 + 0.5)]), ln = (/** @type {number[]} */ p, /** @type {number[]} */ q, /** @type {number} */ c) => A.line(...J(p), ...J(q), 1, c); ln([0.04, 0.1], w, S[sg < 0 ? 3 : 4]); ln(w, T, S[sg < 0 ? 3 : 4]); if (size > 18) { ln(w, F1, S[0]); ln(w, F2, S[0]); }
    }
    const by = f === 2 ? 0.05 : f === 0 ? -0.05 : 0, B = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ rx, /** @type {number} */ ry, /** @type {number} */ c) => A.disc(W / 2 + x * h, H / 2 - (y + by) * h, Math.max(1, rx * h), Math.max(1, ry * h), [c], 0, { grain: 0 });
    B(0, -0.05, 0.1, 0.2, F[2]); B(0.03, 0.15, 0.1, 0.1, F[3]); for (const e of [-0.05, 0.11]) A.line(W / 2 + e * h, H / 2 - (0.2 + by) * h, W / 2 + e * 1.3 * h, H / 2 - (0.34 + by) * h, 1, F[3]);
  }, f + 1));
}
for (const w of Object.values(WINGS)) for (const R of w.row) delete (/** @type {any} */ (R).slots);
function bird(/** @type {string} */ kind) {
  const q = /** @type {any} */ (WINGS)[kind];
  /** to: [[t, x, y, seconds?], …]: it takes off, flies there, lands · flying: it is only ever in the air, passes from x to `to` and comes again after `every` s */
  return { make(/** @type {any} */ ctx, /** @type {any} */ o) {
    const L = laneOf(ctx, o), size = Math.max(10, Math.round(q.s * L.scale)), k = size / q.s, d = L.dye, row = d ? [...q.row, { colors: Object.fromEntries(Object.entries(Object.assign({}, ...q.row.map((/** @type {any} */ R) => R.colors ?? {}))).map(([n, R]) => [n, Array.from(/** @type {any} */ (R), d)])) }] : q.row;
    const body = createBody({ built: winged(), row, size, z: L.z, mat: DULL[kind === 'gull' ? 'large' : 'small']() }), wing = kind === 'bat' ? batArts(size) : null, T = Math.max(8, o.T ?? 240), x = o.x ?? 240, y = o.y ?? L.ground, s = o.seed ?? 1;
    if (o.flying) {
      const x1 = o.to ?? x + (o.dir ?? 1) * 560, v = o.speed ?? 62, long = Math.abs(x1 - x) / v, every = Math.max(long + 1, o.every ?? long + 6), dir = x1 < x ? -1 : 1, face = kind === 'bat' ? 1.05 : 0.6, hz = kind === 'bat' ? 7 : 3.1;
      const at = (/** @type {number} */ t) => { const c = (t - (o.t0 ?? 0)) % every, u = c / long, n = Math.floor((t - (o.t0 ?? 0)) / every); return u < 0 || u > 1 ? null : { x: x + (x1 - x) * u, y: y + (o.rise ?? -14) * Math.sin(u * Math.PI) + 5 * Math.sin(c * 1.3 + s) + (kind === 'bat' ? 9 * Math.sin(c * 4.1 + s) + 6 * Math.sin(c * 6.7) : 0) + 20 * (hash1(n, s) - 0.5), c }; };
      return { body, reset() {}, update() {}, at(/** @type {number} */ t, /** @type {any} */ shot) { const p = at(t); return p ? L.at(p.x, p.y, shot) : L.at(x, y, shot); }, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { const p = at(t); if (!p || t < (o.t0 ?? 0)) return; const P = L.at(p.x, p.y, shot, r); if (!L.sees(P.x, size, shot, r)) return; if (wing) { const f = Math.floor((p.c * hz + 0.13 * Math.sin(p.c * 9)) * 4) & 3; wing[f].draw(r, P.x, P.y + [1, 0, -1, 0][f], { dir, z: L.z, dye: d }); return; } const glide = p.c % 5 > 3.4; body.heading = dir < 0 ? Math.PI - face : face; body.set(glide ? 'soar' : 'glide', glide ? 0 : p.c * hz); body.build(); body.draw(r, P.x, P.y, L.z); plain(r); } };
    }
    /** @type {any[]} */ const cues = o.cues ? [...o.cues] : []; const way = Array.isArray(o.to) ? o.to : [];
    for (const [t, a, b, sec] of way) cues.push({ t, fly: [Math.round((a - x) * k), Math.round((b - y) * k)], in: sec ?? clamp(Math.hypot(a - x, b - y) / 70, 1.2, 6) });
    /** @type {number[][]} */ const busy = []; for (const [t, act, a, b] of o.acts ?? []) { if (act === 'alert') { cues.push({ t, pose: 'look', in: 0.07 }); busy.push([t - 1.5, t + 3]); } else if (act === 'burst') { cues.push({ t, pose: 'crouch', in: 0.08 }, { t: t + 0.1, fly: [Math.round((a - x) * k), Math.round((b - y) * k)], in: Math.max(0.5, Math.hypot(a - x, b - y) / 190) }); busy.push([t - 1.5, t + 60]); } else throw new Error(`${kind}: act "${act}"? (alert burst)`); }
    if (!o.cues && kind !== 'bat') for (let i = 0, t = 0.8 + 2 * hash1(0, s); t < T - 1; i++) { const clear = busy.every(([a, b]) => t < a || t > b) && way.every((/** @type {any} */ c) => t < c[0] - 1.4 || t > c[0] + 7); if (clear) { if (hash1(i, s + 2) < 0.14) cues.push({ t, face: hash1(i, s + 7) < 0.5 ? -1 : 1 }); else cues.push({ t, pose: ['perch', 'look', 'preen', 'look', 'perch', 'call'][Math.floor(hash1(i, s + 1) * 6)], in: 0.25 }); } t += 1.2 + 3.4 * hash1(i, s + 3); }
    cues.sort((a, b) => a.t - b.t); const take = body.take({ T, x: 0, y: 0, face: o.dir ?? 1, pose: o.pose ?? 'perch', cues: cues.filter((c) => c.t < T), life: 1, seed: s });
    return { body, take, reset() {}, update() {}, at(/** @type {number} */ t, /** @type {any} */ shot) { take.at(clamp(t, 0, T - 0.02)); const p = L.at(x, y, shot); return { x: p.x + take.x, y: p.y + take.y }; },
      draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { take.at(clamp(t, 0, T - 0.02)); const ux = Math.round(take.x), uy = Math.round(take.y), p = L.at(x, y, shot, r); if (L.sees(p.x + ux, size, shot, r)) { body.draw(r, p.x + ux, p.y + uy, L.z); plain(r); if (!d && uy > -size) wetOf(ctx)?.stand(p.x + ux, p.y, Math.round(size * 0.9), Math.round(size * 0.8 - uy), L.z); } } };
  } };
}
/** Many in the air, far off: each a few dots whose wings beat, in a loose band that turns as one and never crosses itself the same way. */
const flock = { make(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, { depth: undefined, ...o }), n = o.n ?? 22, x = o.x ?? 240, y = o.y ?? 60, s = o.seed ?? 1, w = o.w ?? 90, h = o.h ?? 26, v = o.speed ?? 16, dir = o.dir ?? 1, c = o.color ?? SLATE[0], d = L.dye ?? ((/** @type {number} */ q) => q), around = o.around !== false, z = o.z ?? (o.depth === undefined ? Z.WALL + 0.02 : L.z);
  return { reset() {}, update() {}, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const b = r.batch.style({ z, occ: 0, emis: 0 });
    for (let i = 0; i < n; i++) {
      const a = hash1(i, s), e = hash1(i, s + 1), q = hash1(i, s + 2), lag = q * 1.4, T = t - lag, sp = TAU / (o.period ?? 17);
      let X = around ? x + Math.cos(T * sp) * w * (0.8 + 0.4 * a) + (a - 0.5) * 34 : x + dir * v * t + (a - 0.5) * w, Y = y + (around ? Math.sin(T * sp) * h * (0.7 + 0.5 * e) : 0) + (e - 0.5) * 20 + 3 * Math.sin(t * 0.9 + i); let fast = 1;
      if (o.burst !== undefined) { const go = o.burst + 0.28 * e * e + (i % 7 === 3 ? 0.35 : 0), sx = x + (a - 0.5) * (o.wide ?? w * 1.1), sy = (o.perch ?? y + 60) + Math.round(hash1(i, s + 5) * (o.drop ?? 5)); if (t < go) { const p = L.at(sx, sy, shot, r), g = Math.max(1, Math.round((o.size ?? 2) * L.scale)); b.rect(p.x, p.y - g, g, g + 1, d(c)); if (hash1(Math.floor(t * 1.3 + q * 9), i) > 0.6) b.rect(p.x + (e > 0.5 ? g : -1), p.y - g, 1, 1, d(c)); continue; } const u = clamp((t - go) / (1.5 + q), 0, 1), m = u * u * (3 - 2 * u); X = sx + (X - sx) * m + (a - 0.5) * 70 * Math.sin(u * Math.PI); Y = sy + (Y - sy) * (1 - (1 - u) ** 2.4); fast = 1 + 2.2 * (1 - u); }
      const way = around ? -Math.sin(T * sp) : dir, p = L.at(X, Y, shot, r), f = (t * (2.6 + e) * (fast > 1.05 ? 2.6 : 1) + q * 9) % 1, up = f < 0.3 ? -1 : f < 0.5 ? 0 : f < 0.8 ? 1 : 0, big = (o.size ?? 2) * L.scale;
      const g = Math.max(1, Math.round(big)); b.rect(p.x, p.y, Math.max(1, g), 1, d(c)); if (Math.abs(way) < 0.25) continue; b.rect(p.x - g, p.y + up, g, 1, d(c)).rect(p.x + g, p.y + up, g, 1, d(c));
    }
  } };
} };

// ---------------------------------------------------------------------------------------------------------------- without legs, with too many
/** It crawls: the body lies along one winding line on the floor and slips through it, each part where the part before it was. Its neck stands off the floor. */
const snake = { make(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), k = L.scale, len = (o.len ?? 96) * k, x = o.x ?? 240, y = (o.y ?? L.ground) - 1, dir = o.dir ?? 1, v = o.speed ?? 12, R = o.ramp ?? C.adder, d = L.dye ?? ((/** @type {number} */ c) => c), frozen = o.frozen, thick = (o.width ?? 5.4) * k, acts = o.acts ?? [], still = acts.length ? Math.min(...acts.map((/** @type {any[]} */ a) => a[0])) - 0.8 : Infinity;
  const gone = (/** @type {number} */ t) => { if (frozen) return 0; const u = Math.max(0, Math.min(t, still) - (o.t0 ?? 0)); return u * v + 2.2 * Math.sin(u * 1.9); }, line = (/** @type {number} */ u) => [u * 0.86, (Math.sin(u * 0.16 / k) * 4.4 + Math.sin(u * 0.061 / k + 1) * 2.2) * k];
  /** how far its neck is up (1: as it always is), how far its head has shot out */
  const mood = (/** @type {number} */ t) => { let up = 1, out = 0, gape = 0; for (const [a, act] of acts) { const u = t - a; if (u < 0) continue; if (act !== 'alert' && act !== 'strike') throw new Error(`snake: act "${act}"? (alert strike)`); const w = smooth(u / (act === 'strike' ? 0.5 : 0.22)) * (1 - smooth((u - 4) / 1.5)); up = Math.max(up, 1 + 2.1 * w); if (act === 'strike') { const s = u - 0.95; out = Math.max(out, s < 0 ? 0 : s < 0.09 ? s / 0.09 : s < 0.2 ? 1 : 1 - smooth((s - 0.2) / 0.5)); gape = Math.max(gape, s > -0.05 && s < 0.3 ? 1 : 0); } } return { up, out, gape }; };
  return { reset() {}, update() {}, at: (/** @type {number} */ t, /** @type {any} */ shot) => L.at(x + dir * gone(t) * 0.86, y, shot), draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const g = gone(t) * k, p = L.at(x, y, shot, r), M = mood(t), rise = (o.rear ?? 6) * k * M.up * (1 - 0.45 * M.out), neck = (16 + 9 * (M.up - 1)) * k, b = r.batch.style({ z: L.z, occ: 0, emis: 0, mat: DULL.small() }), sway = Math.sin(t * 1.3) * (M.up - 1) * 1.1 * k;
    /** the spine s px behind the head: [x forward, y down the floor, height, girth] */
    const at = (/** @type {number} */ s) => { const u = s / len, e = clamp(1 - s / neck, 0, 1), [X, Y] = line(g - s), W = thick * (s < 5 * k ? 0.92 : s < 10 * k ? 0.56 + (s / k - 5) * 0.03 : Math.min(1, 0.62 + s / (34 * k))) * (u > 0.55 ? 1 - ((u - 0.55) / 0.45) ** 1.4 * 0.88 : 1); return [X + e * e * (4 * k + M.out * 26 * k) - Math.sin(e * Math.PI) * (M.up - 1) * 3.4 * k * (1 - M.out) + e * sway, Y * 0.52 * (1 - e * 0.6), rise * smooth(e), Math.max(1, W)]; };
    const N = Math.ceil(len); for (let s = N; s >= 0; s--) { const [X, Y, hi, W] = at(s), w = Math.round(W), X0 = p.x + Math.round(dir * X) - (w >> 1), Y0 = p.y + Math.round(Y - hi) - w, up = hi > 2 * k, q = (g - s) / k + 2.2 * Math.sin((g - s) / k * 0.11), n = Math.floor(q / 4.6), turn = Math.abs(q / 4.6 - n - 0.5) * 2, zig = n % 2 ? turn : 1 - turn, wide = 0.8 + 0.7 * hash1(n, 9);
      // (the band of an adder: a dark zigzag down the back, on a hide that is lit from above and dark under the belly)
      if (!up) b.rect(X0 - 1, p.y + Math.round(Y) - 1, w + 1, 2, d(0x07080a)); b.rect(X0, Y0 + 1, w, w, d(R[1])).rect(X0, Y0, w, Math.max(1, w - 1), d(R[3])); if (w > 2) b.rect(X0, Y0, Math.max(1, w - 1), 1, d(R[4])); if (s > 7 * k && w > 1) b.rect(X0, Y0 + Math.round(zig * Math.max(0, w - 3)), Math.max(1, w - 1), Math.max(1, Math.round(wide * w * 0.26)), d(R[1])); if (up && w > 2) b.rect(X0 + (dir > 0 ? w - 1 : 0), Y0 + 1, 1, w - 1, d(R[5])); }
    // the head: a wedge, broad at the jaws, an eye with a light in it
    const [hx0, hy0, hh, hw] = at(0), W = Math.max(3, Math.round(hw)), hx = p.x + Math.round(dir * hx0), hy = p.y + Math.round(hy0 - hh) - W, lx = (/** @type {number} */ a, /** @type {number} */ w) => hx + (dir > 0 ? a : -a - w + 1), n = Math.max(4, Math.round(8 * k));
    b.rect(lx(-1, n), hy, n, Math.max(2, W - 2), d(R[3])).rect(lx(0, n - 2), hy - 1, n - 2, 1, d(R[4])).rect(lx(n - 1, 2), hy + 1, 2, Math.max(1, W - 4), d(R[3])).rect(lx(0, n), hy + W - 2 + M.gape * 2, n, 1, d(R[5])); if (M.gape) b.rect(lx(n - 4, 4), hy + W - 2, 4, 2, d(RED[1])).rect(lx(n - 1, 1), hy + W - 2, 1, 2, d(R[6] ?? R[5])); b.rect(lx(0, Math.max(2, n - 4)), hy + W - 3, Math.max(2, n - 4), 1, d(R[1]));
    b.rect(lx(n - 4, 1), hy, 1, 1, d(M.up > 1.5 ? GLOW[2] : 0x07080a)); if (!frozen && !M.gape && (t * (M.up > 1.5 ? 1.6 : 0.7)) % 2.3 < 0.24) { const q = Math.round(3 * k); b.rect(lx(n + 1, q), hy + 2, q, 1, d(RED[2])).rect(lx(n + 1 + q, 1), hy + (Math.floor(t * 16) % 2 ? 1 : 3), 1, 1, d(RED[2])); } plain(r);
  } };
} };
/** On eight legs, over the floor; `hang: [y0, y1]`: it lets itself down on its thread instead. */
const spider = { make(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), size = Math.max(4, Math.round((o.size ?? 7) * L.scale)), d = L.dye, D = d ?? ((/** @type {number} */ c) => c), big = size >= 15, COAT = SPIDER.colors.coat, row = { ...SPIDER, eyes: { ...SPIDER.eyes, color: 0x8a6a4c } }, body = big ? createBody({ built: onMany(), row: d ? [row, { outline: d(0x0a080a), colors: { coat: COAT.map(d) } }] : row, size, z: L.z, shadow: false, mat: DULL.large() }) : null, x = o.x ?? 240, y = o.y ?? L.ground, v = o.speed ?? 20, k = size / 24, dir = o.dir ?? 1, stride = 7.2 * k / 0.6, s = o.seed ?? 1, acts = [...(o.acts ?? [])].sort((a, b) => a[0] - b[0]), sg = o.to !== undefined ? Math.sign(o.to - x) || 1 : dir;
  for (const a of acts) if (a[1] !== 'rush' && a[1] !== 'drop') throw new Error(`spider: act "${a[1]}"? (rush drop)`);
  // it goes in bursts and stops dead: place as a function of time
  const went = (/** @type {number} */ t) => { let g = 0; const u = Math.max(0, t - (o.t0 ?? 0)); const m = Math.floor(u / 2.2); for (let i = 0; i < m; i++) g += 0.5 + 0.9 * hash1(i, s); g += Math.min(u - m * 2.2, 0.5 + 0.9 * hash1(m, s)); return o.to !== undefined ? Math.min(Math.abs(o.to - x), g * v) : g * v; };
  const rush = acts.filter((a) => a[1] === 'rush'), drop = acts.find((a) => a[1] === 'drop');
  /** where it is and how far its legs have gone @param {number} t */
  const place = (t) => { const first = rush.length ? rush[0][0] : Infinity, quiet = Math.max(0, first - 1.3); let X = x + sg * went(Math.min(t, quiet)), way = went(Math.min(t, quiet)), side = sg; for (const [a, , to] of rush) { if (t < a) break; const D0 = to - X, u = clamp((t - a) / Math.max(0.12, Math.abs(D0) / (o.run ?? 190)), 0, 1); side = Math.sign(D0) || side; X += D0 * u; way += Math.abs(D0) * u; } return { X, way, side }; };
  const t0 = (/** @type {any} */ r) => r.time ?? 0, small = (/** @type {any} */ r, /** @type {number} */ cx, /** @type {number} */ cy, /** @type {number} */ side, /** @type {number} */ ph, /** @type {boolean} */ hung) => { const b = r.batch.style({ z: L.z, occ: 0, emis: 0, mat: DULL.small() }), q = size / 7, c0 = D(COAT[0]), c1 = D(COAT[2]), c2 = D(COAT[3]), by = Math.round(cy - 2.6 * q);
    if (hung) { const X = Math.round(cx), Y = Math.round(cy - size * 0.5); for (let i = 0; i < 4; i++) for (const f of [-1, 1]) { const a = [-1.0, -0.4, 0.35, 0.95][i] + 0.06 * Math.sin(t0(r) * 2.2 + i), kx = X + f * Math.cos(a) * 3.4 * q, ky = Y + Math.sin(a) * 3.2 * q - q, fx = X + f * Math.cos(a) * 4.6 * q - f * (i === 0 || i === 3 ? 1.6 * q : 0), fy = Y + (i < 2 ? -3.6 + i * 2 : 1.4 + (i - 2) * 2.6) * q; b.line(X, Y, Math.round(kx), Math.round(ky), 1, c1); b.line(Math.round(kx), Math.round(ky), Math.round(fx), Math.round(fy), 1, c0); } const w = Math.max(2, Math.round(3.2 * q)); b.rect(X - (w >> 1), Y - w + 1, w, Math.max(1, w - 2), D(COAT[1])).rect(X - (w >> 1) + 1, Y - w, Math.max(1, w - 2), w, D(COAT[1])).rect(X - (w >> 1) + 1, Y - w, Math.max(1, w - 2), 1, c2).rect(X - Math.max(1, Math.round(q)), Y, Math.max(2, Math.round(2 * q)), Math.max(1, Math.round(1.6 * q)), c1); return; }
    for (let i = 0; i < 4; i++) for (const f of [0, 1]) { const lift = (ph + (i + f) * 0.5) % 1, up = lift < 0.35 ? 1 : 0, sw = (lift < 0.35 ? lift / 0.35 - 0.5 : 0.5 - (lift - 0.35) / 0.65) * 2.4 * q, hx = (i - 1.5) * 0.9 * q, fx = ((i - 1.5) * 3.2 + (f ? 0.7 : -0.5)) * q + sw, kx = hx + (fx - hx) * 0.55, ky = by - (2.6 - f * 0.6) * q; b.line(Math.round(cx + side * hx), by, Math.round(cx + side * kx), Math.round(ky), 1, f ? c1 : c0); b.line(Math.round(cx + side * kx), Math.round(ky), Math.round(cx + side * fx), Math.round(cy - up - f), 1, f ? c1 : c0); }
    const w = Math.max(2, Math.round(3.6 * q)), h = Math.max(2, Math.round(2.9 * q)), ax = Math.round(cx - side * 2.6 * q - w / 2), ay = by - Math.round(h * 0.7); b.rect(ax, ay + 1, w, Math.max(1, h - 1), D(COAT[1])).rect(ax + 1, ay, Math.max(1, w - 2), h + 1, D(COAT[1])).rect(ax + 1, ay + 1, Math.max(1, w - 3), 1, c2); const t2 = Math.max(2, Math.round(2.4 * q)); b.rect(Math.round(cx + side * 0.6 * q - t2 / 2), by - 1, t2, Math.max(1, Math.round(1.8 * q)), c1); };
  return { body, reset() {}, update() {}, at: (/** @type {number} */ t, /** @type {any} */ shot) => (drop || o.hang ? L.at(x, drop ? drop[3] : o.hang[1], shot) : L.at(place(t).X, y, shot)), draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    if (o.hang || drop) {
      let a = 0, Y = 0, sw = Math.sin(t * 1.3) * 2; if (drop) { const u = t - drop[0]; a = drop[2]; if (u < 0) return; const H = drop[3] - a, T = 0.3, q = u - T; Y = u < T ? a + H * (u / T) ** 2 : drop[3] + H * 0.16 * Math.exp(-2.6 * q) * Math.sin(q * 11); sw *= clamp(u - 1, 0, 1); } else { a = o.hang[0]; const u = smooth(((t - (o.t0 ?? 0)) % 14) / 5) - smooth((((t - (o.t0 ?? 0)) % 14) - 9) / 4); Y = a + (o.hang[1] - a) * clamp(u, 0, 1); }
      const p = L.at(x, a, shot, r), q = L.at(x + sw, Y, shot, r); r.batch.style({ z: Math.max(L.z + 0.004, 0.62), occ: 0, emis: 0 }).line(p.x, p.y, q.x, q.y, 1, D(SLATE[3])); if (!body) { small(r, q.x, q.y + Math.round(size * 0.5), 1, 0, true); plain(r); return; } body.heading = 0; body.set('crouch', 0.5 + 0.1 * Math.sin(t * 2)); body.build(); body.draw(r, q.x, q.y + Math.round(size * 0.6), L.z); plain(r); return; }
    const P = place(t), g = P.way * L.scale, p = L.at(P.X, y, shot, r); if (!L.sees(p.x, size * 3, shot, r)) return; if (!body) { small(r, p.x, p.y, P.side, (g / stride) % 1, false); plain(r); return; } body.heading = P.side < 0 ? Math.PI : 0; body.set('walk', (g / stride) % 1); body.build(); body.draw(r, p.x, p.y, L.z); plain(r);
  } };
} };
/** A long fish or a fish near the eye, along its own winding way. */
const swim = (/** @type {any} */ row, /** @type {number} */ size0, /** @type {number} */ v0) => ({ make(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), size = Math.max(8, Math.round((o.size ?? size0) * L.scale)), d = L.dye, R = o.colors ? { ...row, colors: { ...row.colors, ...o.colors } } : row, born = () => createBody({ built: bending(), row: d ? { ...R, colors: Object.fromEntries(Object.entries(R.colors).map(([n, q]) => [n, Array.from(/** @type {any} */ (q), d)])) } : R, size, z: L.z }), x = o.x ?? 240, y = o.y ?? 130, v = o.speed ?? v0, s = o.seed ?? 1, w = o.w ? Math.max(o.w, size / L.scale * 2.2) : 0, dir = o.dir ?? 1, acts = o.acts ?? []; let T = -1, body = born();
  for (const a of acts) if (!['dart', 'lunge', 'eye'].includes(a[1])) throw new Error(`swim: act "${a[1]}"? (dart lunge eye)`);
  const way = (/** @type {number} */ t) => { const p = calm(t); for (const [a, act, dx, dy] of acts) { const u = t - a; if (u < 0 || act === 'eye') continue; const q = act === 'dart' ? 1 - (1 - clamp(u / 0.55, 0, 1)) ** 3 : (1 - (1 - clamp(u / 0.3, 0, 1)) ** 2) * (1 - clamp(((u - 0.7) * v * 0.85) / Math.max(1, Math.hypot(dx, dy ?? 0)), 0, 1)); p[0] += dx * q; p[1] += (dy ?? 0) * q; } return p; };
  const calm = (/** @type {number} */ t) => { const u = t - (o.t0 ?? 0) + s * 3; return w ? [x + Math.sin((u * v) / w) * w, y + Math.cos((u * v) / w) * (o.h ?? w * 0.42)] : [x + dir * v * (t - (o.t0 ?? 0)), y + Math.sin(u * 0.42) * (o.h ?? 10)]; };
  // (a body that bends keeps the track it has swum: a second run begins with a new one)
  const fresh = () => { if (T >= 0) body = born(); T = -1; };
  return { get body() { return body; }, reset: fresh, at: (/** @type {number} */ t, /** @type {any} */ shot) => { const [a, b] = way(t); return L.at(a, b, shot); },
    update(/** @type {number} */ dt, /** @type {number} */ t) { if (T < 0) { const [a, b] = way(0), [c] = way(0.1); body.heading = c < a ? Math.PI : 0; body.x = a * L.scale; body.y = b * L.scale; T = 0; } if (dt > 0) { const [a, b] = way(t); /** @type {any} */ (body).step(dt, a * L.scale, b * L.scale); } },
    draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { const p = L.at(0, 0, shot, r); if (!L.sees(p.x + body.x, size * 1.2, shot, r)) return; const q = { batch: shiftBatch(r.batch, p.x, p.y), time: r.time, fx: r.fx, camera: r.camera }; body.draw(q);
      for (const [a, act, h] of acts) { if (act !== 'eye') continue; const u = t - a, open = smooth(u / 0.5) * (1 - smooth((u - (h?.hold ?? 3)) / 0.35)) * (u > 1.6 && u < 1.72 ? 0.15 : 1); if (open <= 0) continue; const J = new Float64Array(3); body.joint('eye')(0, J); eyeOf(r, p.x + Math.round(J[0]), p.y + Math.round(J[1]), Math.max(5, size * (o.eye ?? 0.045)), open, L.z - 0.004); } } };
} });
/** An eye as large as a door: the lid draws back, a slit in a dull amber ball that gives a little light of its own. */
function eyeOf(/** @type {any} */ r, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ R, /** @type {number} */ open, /** @type {number} */ z) {
  const A = [0x15100c, 0x3a2812, 0x6e4c1c, 0xa37a2c, 0xc9a24a], W = Math.round(R * 1.5), H = R * 0.8;
  for (let j = -Math.ceil(H) - 1; j <= Math.ceil(H) + 1; j++) for (let i = -W - 1; i <= W + 1; i++) { const lid = H * open * Math.sqrt(Math.max(0, 1 - (i / W) ** 2)) * (j < 0 ? 1 : 0.8), e = Math.hypot(i, j) / (R * 0.82); if (Math.abs(j) > lid + 1.2) continue; const inside = Math.abs(j) <= lid, slit = Math.abs(i) < Math.max(0.6, R * 0.13 * (1 - (j / H) ** 2)), c = !inside ? 0x020305 : slit ? 0x050505 : e > 1 ? A[0] : e > 0.86 ? A[1] : e > 0.58 ? A[2] : e > 0.34 ? A[3] : A[j < 0 ? 4 : 3]; const glint = inside && i === -Math.round(R * 0.3) && j === -Math.round(R * 0.34); r.batch.style({ z, occ: 0, emis: inside && !slit && e < 1 ? 70 : 0 }).rect(x + i, y + j, 1, 1, glint ? 0xd8d4c0 : c); }
}
/** a batch whose places are moved by whole px @param {any} b @param {number} dx @param {number} dy */
function shiftBatch(b, dx, dy) {
  if (!dx && !dy) return b; /** @type {any} */ const S = Object.create(b);
  S.rect = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {number} */ c, /** @type {number} */ a) => { b.rect(x + dx, y + dy, w, h, c, a); return S; }; S.style = (/** @type {any} */ s) => { b.style(s); return S; }; S.pinZ = (/** @type {any[]} */ ...a) => { b.pinZ(...a); return S; };
  S.line = (x0, y0, x1, y1, w, c) => { b.line(x0 + dx, y0 + dy, x1 + dx, y1 + dy, w, c); return S; }; S.circle = (x, y, q, c) => { b.circle(x + dx, y + dy, q, c); return S; }; S.pixel = (x, y, c) => { b.pixel(x + dx, y + dy, c); return S; };
  S.facet = (x, y, w, h, c, n) => { b.facet(x + dx, y + dy, w, h, c, n); return S; }; S.capsule = (x0, y0, x1, y1, r0, r1, c) => { b.capsule(x0 + dx, y0 + dy, x1 + dx, y1 + dy, r0, r1, c); return S; }; S.ellipse = (x, y, rx, ry, a, c) => { b.ellipse(x + dx, y + dy, rx, ry, a, c); return S; };
  S.rectAt = (x, y, w, h, c, mx, my) => { b.rectAt(x + dx, y + dy, w, h, c, mx, my); return S; }; S.tri = (a, e, c, d, f, g, h) => { b.tri(a + dx, e + dy, c + dx, d + dy, f + dx, g + dy, h); return S; }; S.quad = (a, e, c, d, f, g, h, i, j) => { b.quad(a + dx, e + dy, c + dx, d + dy, f + dx, g + dy, h + dx, i + dy, j); return S; };
  return S;
}
/** the picture of a small fish, its tail in four places: a dark back, a light flank, a white belly; a thin root of the tail */
function fishes(/** @type {number} */ l, /** @type {ArrayLike<number>} */ R) {
  const h = Math.max(3, Math.round(l * 0.36)), W = l + 2, H = h + 4, m = H / 2, half = (/** @type {number} */ u) => (h / 2) * (u < 0.3 ? 0.22 + ((u / 0.3) ** 2) * 0.5 : u > 0.8 ? Math.sqrt(Math.max(0, 1 - ((u - 0.8) / 0.22) ** 2)) * 0.95 : 0.72 + 0.28 * Math.sin(((u - 0.3) / 0.5) * Math.PI * 0.8));
  return [0, 1, 0, -1].map((k, i) => createArt(W, H, W / 2, m, (/** @type {any} */ a) => {
    const X = Math.max(1, Math.round(l * 0.22)); for (let x = X; x < l; x++) { const u = (x - X) / (l - X), q = Math.max(0.5, half(u)), b = u < 0.35 ? k * (1 - u / 0.35) * 0.6 : 0; for (let y = Math.round(m + b - q); y < Math.max(Math.round(m + b - q) + 1, Math.round(m + b + q)); y++) { const v = (y + 0.5 - (m + b - q)) / (2 * q); a.px(x, y, R[v < 0.32 ? 1 : v < 0.5 ? 3 : v < 0.8 ? 4 : 5]); } }
    for (let x = 0; x < X; x++) { const q = ((X - x) / X) * h * 0.46, c = m + k * (1 + ((X - x) / X) * 0.7); a.px(x, Math.round(c - q), R[2]); a.px(x, Math.round(c + q) - 1, R[2]); if (x > X * 0.5) a.px(x, Math.round(c) - 1, R[2]); }
    if (l > 7) { a.px(l * 0.84, m - 1, R[0]); a.px(l * 0.7, m, R[2]); if (l > 9) { const t = Math.round(m - half(0.45)); a.rect(l * 0.46, t - 1, Math.max(2, l * 0.16), 1, R[1]); a.px(l * 0.6, m + 1, R[2]); } }
  }, i));
}
/** A shoal: each fish has its place in it, and the whole of it bends, opens and closes round who comes near (avoid: () => [x, y]). */
const shoal = { make(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), n = o.n ?? 26, x = o.x ?? 240, y = o.y ?? 120, w = o.w ?? 120, h = o.h ?? 46, s = o.seed ?? 1, v = o.speed ?? 15, l = Math.max(4, Math.round((o.size ?? 10) * L.scale)), R = o.ramp ?? C.silver, near = fishes(l, R), far = fishes(Math.max(4, Math.round(l * 0.7)), R), span = o.span ?? (ctx.worldW ?? 960) + 160, dir = o.dir ?? 1;
  return { reset() {}, update() {}, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const A = o.avoid ? o.avoid(t) : null;
    for (let i = 0; i < n; i++) {
      const a = hash1(i, s) - 0.5, e = hash1(i, s + 1) - 0.5, q = hash1(i, s + 2), back = i % 3 === 0, turn = o.stay ? Math.sin(t * 0.22 + a * 0.7 + s) : 0, c = o.stay ? x + turn * w : ((((x + dir * v * t) + 80) % span) + span) % span - 80;
      let flee = 0, X = c + a * w + 5 * Math.sin(t * 0.7 + i), Y = y + e * h * (1 + 0.25 * Math.sin(t * 0.31)) + 8 * Math.sin(t * 0.5 + a * 4) + 2 * Math.sin(t * 1.7 + i * 2.1); if (o.burst) { const [T0, bx, by] = o.burst, u = t - T0 - 0.12 * q; if (u > 0) { const dx = X - bx, dy = Y - by, D = Math.hypot(dx, dy) || 1, k = (1 - Math.exp(-u * 7)) * (1 - smooth((u - 1.4) / 3)) * (46 + 40 * q); X += (dx / D) * k; Y += (dy / D) * k * 0.7; if (u < 1.5) flee = dx < 0 ? -1 : 1; } } if (A) { const dx = X - A[0], dy = Y - A[1], D = Math.hypot(dx, dy) || 1, k = Math.max(0, 1 - D / 46) * 26; X += (dx / D) * k; Y += (dy / D) * k; }
      const p = L.at(X, Y, shot, r); if (!L.sees(p.x, l, shot, r)) continue; const look = flee || (o.stay ? (Math.cos(t * 0.22 + a * 0.7 + s) < 0 ? -1 : 1) : dir); (back ? far : near)[Math.floor(t * (5 + 2 * q) + q * 4) % 4].draw(r, p.x, p.y, { dir: look, z: L.z + (back ? 0.02 : 0) + q * 0.003, dye: L.dye });
    }
  } };
} };
/** Far too large: a whale of a shape in the dark of the water, or behind the fog, that takes half a minute to pass. It is never lit. */
const giant = { make: (/** @type {any} */ ctx, /** @type {any} */ o) => swim({ ...WHALE, eyes: { u: 0.285, b: 0.43, size: 0.016 }, colors: { coat: o.ramp ?? C.deep.map((_, i) => C.deep[Math.min(4, (i + 1) >> 1)]), pale: (o.ramp ?? C.deep).map((/** @type {number} */ _, /** @type {number} */ i, /** @type {number[]} */ A) => A[Math.min(3, (i + 1) >> 1)]) } }, 340, 11).make(ctx, { z: Z.WALL - 0.02, ...o }) };
/** Small ones along the foot of a wall: they run, stop, and run on. */
const rats = { make(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), n = o.n ?? 3, x = o.x ?? 60, to = o.to ?? x + 360, s = o.seed ?? 1, y = o.y ?? L.ground, k = L.scale, d = L.dye ?? ((/** @type {number} */ c) => c), every = o.every ?? 9;
  const K = Math.max(0.7, k), F = C.sable, TAILS = [0x2e2422, 0x4b3a36, 0x6d5650], art = [0, 1, 2].map((f) => createArt(22 * K, 9 * K, 11 * K, 9 * K, (/** @type {any} */ a) => { const P = (/** @type {number[][]} */ q, /** @type {number} */ c) => a.poly(q.map(([X, Y]) => [X * K, Y * K]), [c], 0, { grain: 0 }), up = f === 1 ? 1 : 0;
    a.line(0, (7 - up * 2) * K, 4 * K, (7.4 - up) * K, 1, TAILS[1]); a.line(4 * K, (7.4 - up) * K, 7 * K, 6 * K, 1, TAILS[0]); P([[6, 7.6], [6.4, 4.6 - up], [8.6, 3 - up], [12, 3], [15, 4], [18, 5.4], [20.4, 6.8], [20, 7.4], [16, 7.8], [8, 8]], F[3]); P([[6.6, 4.8 - up], [8.8, 3 - up], [12, 3], [14, 3.8], [12, 4.4], [8.6, 4.4]], F[4]); P([[7, 7], [15, 6.8], [15, 8], [8, 8]], F[2]);
    a.rect(15.2 * K, 2.8 * K, 2 * K, 2 * K, TAILS[1]); a.px(18 * K, 5.4 * K, 0x050508); a.px(20.2 * K, 6.8 * K, TAILS[2]); for (const u of f === 2 ? [9, 15] : f ? [6, 17] : [10.5, 13]) a.rect(u * K, 8 * K, Math.max(1, 1.4 * K), 1, TAILS[1]); }));
  return { reset() {}, update() {}, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { for (let i = 0; i < n; i++) {
    if (o.scatter !== undefined) { const u = t - o.scatter - 0.22 * hash1(i, s + 3), side = i % 2 ? -1 : 1, hx = x + (hash1(i, s + 1) - 0.5) * n * 5, X = hx + side * Math.max(0, u) * (120 + 60 * hash1(i, s + 2)), P = L.at(X, y - (i % 3), shot, r); if (!L.sees(P.x, 20, shot, r)) continue; const nib = u < 0 && hash1(Math.floor(t * 3 + i), i) > 0.5 ? 1 : 0; art[u < 0 ? 2 : Math.floor(u * 13 + i) % 2].draw(r, P.x, P.y - nib, { dir: u < 0 ? (hash1(i, 9) > 0.5 ? 1 : -1) : side, z: L.z + 0.01 - (i % 3) * 0.001, dye: L.dye }); continue; }
    const c = t - (o.t0 ?? 0) - i * 0.5 - 2 * hash1(i, s); if (c < 0) continue; const m = Math.floor(c / every), u = c - m * every, e = u * 1.15, run = Math.floor(e) + smooth((e % 1) * 1.7), D = Math.abs(to - x), q = Math.min(D, run * 70), dir = (to < x ? -1 : 1) * (m % 2 ? -1 : 1), X = (m % 2 ? to : x) + dir * q; if (q >= D) continue; const p = L.at(X, y - (i % 2), shot, r), go = (e % 1) * 1.7 < 1; art[go ? Math.floor(q / 6) % 2 : 2].draw(r, p.x, p.y, { dir, z: L.z + 0.01, dye: L.dye }); } void d; } };
} };

export const CREATURE_ACTORS = {
  ...Object.fromEntries(Object.keys(FOUR).map((k) => [k, four(k)])), ...Object.fromEntries(Object.keys(WINGS).map((k) => [k, bird(k)])), flock, snake, spider,
  eel: swim(EEL, 120, 26), fish: swim({ ...FISH, colors: { coat: C.silver, pale: C.silver } }, 30, 20), shoal, giant, rats,
};
export const CREATURE_RAMPS = Object.freeze([...Object.values(COATS), SPIDER.colors.coat, ...Object.values(BAT.colors), EEL.colors.coat, EEL.colors.pale, CROW.colors.bill]);
