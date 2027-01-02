// @ts-check
// scene3d — A PLACE WITH REAL DEPTH, still drawn dot by dot. A small software projector: planes, boxes and billboards in metres are
// rasterised on the art grid, textured in whole clusters, lit by a light map that is baked once, and written into ONE engine layer
// (`space`, parallax 1, world size). The part under the camera is drawn again whenever the camera moved, so every row of a floor and every
// object slides at the speed its own distance gives it, and side walls open and close. Engine light, air, bloom, reflections and the palette
// snap then work on it as on any painted layer.
//
//   const space = createSpace({ rig: 'street', worldW, worldH, ground, grade: 'night', seed, hero: 62 });
//   RIGS.street(space, {...});                 // in paintWorld, then space.box(...), space.lamp(...) of your own
//   space.bake(ctx.layers.space);              // last in the stage
//   space.attach(renderer, layer('space'));    // onBaked
//   space.render(r, { camX, camY, t });        // every frame, before the people
//   space.lights(r, { camX, camY, t });
//
// METRES: X right, Y up from the floor, Z away from the camera. The hero walks in the lane Z = space.lane, where 1 m = space.ppm px and one px
// of camera is one px of picture. The camera only slides (X, Y): a point keeps its Z, so its size, its row and its level of detail never change,
// and nothing shimmers. Lines between bricks, boards and tiles are found from px to px: always one px wide, at every distance.
//
// LIGHT: a surface holds albedo (a step of a ramp, tinted by the lamps that reach it) and `emis` (how much baked light falls on it, in steps).
// DRAWN, NOT RENDERED: light falls in a few flat steps with a clean edge, a unit (a stone, a tile) takes one tone, and texture is a motif that is placed
// (a patch of bricks, a crack, a tuft, a pebble) with calm between: most where light falls, hardly any in the dark (qa/study/VISUAL.md D1, D10). No px is
// ever lighter or darker by chance alone.
// Ambient, key and the lamps of addLight come on top. The occluder byte is 1: such a px feeds nothing into the bounce light (gfx/shaders/extract.glsl.js).
// Same numbers in, same px out: no clock and no Math.random.

import { createReflection, hexToLinear, hexToOklab, oklabToHex, materialId, PixelBuf } from '../engine/pixelcore.js';
import { DEPTH } from '../engine/gfx/depth.js';
import { lightModel, shownHex } from '../engine/gfx/shade.js';
import { RAMPS, GRADES, gradeOf, makeDeepStack, lightColor, flickerAt } from './palette.js';

const TAU = Math.PI * 2;
const clamp = (/** @type {number} */ v, /** @type {number} */ a, /** @type {number} */ b) => (v < a ? a : v > b ? b : v);
const S2L = new Float64Array(256);
for (let i = 0; i < 256; i++) { const c = i / 255; S2L[i] = c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); }
const toByte = (/** @type {number} */ c) => (c <= 0 ? 0 : c >= 1 ? 255 : Math.round(255 * (c <= 0.0031308 ? c * 12.92 : 1.055 * Math.pow(c, 1 / 2.4) - 0.055)));
/** the same from a table, for what is worked out per dot @type {Uint8Array} */
const TB = Uint8Array.from({ length: 4097 }, (_, i) => toByte(i / 4096)), Q6 = Uint8Array.from({ length: 4097 }, (_, i) => Math.min(252, Math.round(toByte(i / 4096) / 6) * 6));
const byteOf = (/** @type {number} */ v) => TB[v <= 0 ? 0 : v >= 1 ? 4096 : (v * 4096 + 0.5) | 0];
/** a whole number → 0..1 */
const h1 = (/** @type {number} */ n) => { let x = Math.imul(n | 0, 0x9E3779B1); x ^= x >>> 15; x = Math.imul(x, 0x85EBCA6B); x ^= x >>> 13; x = Math.imul(x, 0xC2B2AE35); return ((x ^ (x >>> 16)) >>> 0) / 4294967296; };
const mixId = (/** @type {number} */ a, /** @type {number} */ b, /** @type {number} */ s) => (Math.imul(a | 0, 73856093) ^ Math.imul(b | 0, 19349663) ^ Math.imul(s | 0, 83492791)) | 0;
const h2 = (/** @type {number} */ a, /** @type {number} */ b, /** @type {number} */ s) => h1(mixId(a, b, s));
/** soft value noise 0..1 */
function noise(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ s) {
  const i = Math.floor(x), j = Math.floor(y), a = x - i, b = y - j, u = a * a * (3 - 2 * a), v = b * b * (3 - 2 * b);
  const p = h2(i, j, s), q = h2(i + 1, j, s), r = h2(i, j + 1, s), t = h2(i + 1, j + 1, s);
  return p + (q - p) * u + (r - p) * v + (p - q - r + t) * u * v;
}

/** noise() that keeps the corners of the cell it was in, one memory per slot: the next dot is nearly always in the same one */
const NM = Array.from({ length: 12 }, () => ({ i: NaN, j: NaN, s: NaN, p: 0, q: 0, r: 0, t: 0 }));
function noiseAt(/** @type {number} */ slot, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ s) {
  const m = NM[slot], i = Math.floor(x), j = Math.floor(y), a = x - i, b = y - j, u = a * a * (3 - 2 * a), v = b * b * (3 - 2 * b);
  if (m.i !== i || m.j !== j || m.s !== s) { m.i = i; m.j = j; m.s = s; m.p = h2(i, j, s); m.q = h2(i + 1, j, s); m.r = h2(i, j + 1, s); m.t = h2(i + 1, j + 1, s); }
  return m.p + (m.q - m.p) * u + (m.r - m.p) * v + (m.p - m.q - m.r + m.t) * u * v;
}

// ---- materials -------------------------------------------------------------------------------------------------------
/**
 * A material: how the dots of a surface are laid. kind = the unit that repeats, ramp = its tones (a name in RAMPS), tone = the step of its body,
 * cw, ch = its unit in metres, vary = how far units differ, joint = steps the line between units is darker, wet = share of mirror.
 * @typedef {{ k: string, ramp: string, tone: number, cw?: number, ch?: number, vary?: number, joint?: number, wet?: number, marks?: number, line?: number,
 *   lit?: number, glow?: string, over?: string, dado?: [number, string], shop?: number, bay?: number, storey?: number, pane?: string, glass?: number, calm?: boolean }} Mat
 */
/** @type {Record<string, Mat>} */
export const MATERIALS = {
  // masonry
  brick:     { k: 'course', ramp: 'BRICK', tone: 3, cw: 0.5, ch: 0.2, vary: 1.3, joint: 1.6 },
  brickDark: { k: 'course', ramp: 'BRICK', tone: 2, cw: 0.5, ch: 0.2, vary: 1.2, joint: 1.2 },
  stone:     { k: 'course', ramp: 'STONE', tone: 2.6, cw: 0.85, ch: 0.42, vary: 1.3, joint: 1.6 },
  slate:     { k: 'course', ramp: 'SLATE', tone: 3, cw: 0.8, ch: 0.36, vary: 1.4, joint: 1.6 },
  shingle:   { k: 'course', ramp: 'SLATE', tone: 2.2, cw: 0.34, ch: 0.3, vary: 1.5, joint: 1.3 },
  rock:      { k: 'rock', ramp: 'SLATE', tone: 2.6, cw: 0.9, ch: 0.7, vary: 1.8, joint: 1.6 },
  // flat walls
  plaster:   { k: 'rough', ramp: 'PLASTER', tone: 3.1, cw: 0.7, ch: 0.5, vary: 0.7, marks: 0.05 },
  cream:     { k: 'rough', ramp: 'CREAM', tone: 3.2, cw: 0.7, ch: 0.5, vary: 0.7, marks: 0.05 },
  green:     { k: 'rough', ramp: 'GREEN', tone: 3.1, cw: 0.7, ch: 0.5, vary: 0.6, marks: 0.04 },
  blue:      { k: 'rough', ramp: 'NAVY', tone: 3.4, cw: 0.7, ch: 0.5, vary: 0.6, marks: 0.04 },
  sepia:     { k: 'rough', ramp: 'SEPIA', tone: 3, cw: 0.7, ch: 0.5, vary: 0.7, marks: 0.05 },
  ceiling:   { k: 'grid', ramp: 'PLASTER', tone: 1.9, cw: 1.2, ch: 1.2, vary: 0.14, joint: 0.9, calm: true },
  concrete:  { k: 'grid', ramp: 'STONE', tone: 2.5, cw: 2.4, ch: 1.4, vary: 0.8, joint: 1, marks: 0.05 },
  panel:     { k: 'grid', ramp: 'SLATE', tone: 3, cw: 1.2, ch: 0.9, vary: 0.8, joint: 1.3 },
  steel:     { k: 'grid', ramp: 'STEEL', tone: 2.7, cw: 1.1, ch: 1.3, vary: 0.7, joint: 1.2, marks: 0.03 },
  ward:      { k: 'rough', ramp: 'CREAM', tone: 3.2, cw: 0.7, ch: 0.5, vary: 0.6, marks: 0.03, dado: [1.35, 'tileGreen'] },
  hallway:   { k: 'rough', ramp: 'PLASTER', tone: 3, cw: 0.7, ch: 0.5, vary: 0.6, marks: 0.03, dado: [1.2, 'green'] },
  cave:      { k: 'rock', ramp: 'IRON', tone: 3.1, cw: 0.85, ch: 0.5, vary: 2, joint: 1.3 },
  // tiles
  tile:      { k: 'grid', ramp: 'TILE', tone: 3.5, cw: 0.45, ch: 0.45, vary: 1, joint: 1.3 },
  tileGreen: { k: 'grid', ramp: 'GREEN', tone: 3.4, cw: 0.34, ch: 0.34, vary: 1, joint: 1.2 },
  tileFloor: { k: 'check', ramp: 'TILE', tone: 2.7, cw: 0.46, ch: 0.46, vary: 0.5, joint: 0.8, wet: 0.22 },
  marble:    { k: 'check', ramp: 'STONE', tone: 3, cw: 1.1, ch: 1.1, vary: 0.6, joint: 0.8, wet: 0.3 },
  lino:      { k: 'check', ramp: 'GREEN', tone: 2.6, cw: 0.62, ch: 0.62, vary: 0.5, joint: 0.6, wet: 0.2 },
  // wood
  plank:     { k: 'board', ramp: 'TIMBER', tone: 3, cw: 0.26, ch: 2.6, vary: 1.5, joint: 1.5 },
  plankDark: { k: 'board', ramp: 'TIMBER', tone: 2, cw: 0.26, ch: 2.6, vary: 1.2, joint: 1.2 },
  deck:      { k: 'board', ramp: 'TIMBER', tone: 2.7, cw: 0.3, ch: 3.4, vary: 1.5, joint: 1.6, wet: 0.16 },
  log:       { k: 'log', ramp: 'TIMBER', tone: 2.9, cw: 3, ch: 0.32, vary: 1, joint: 1.6 },
  wood:      { k: 'plain', ramp: 'TIMBER', tone: 3, vary: 0 },
  // metal
  ribs:      { k: 'rib', ramp: 'SLATE', tone: 2.8, cw: 0.3, ch: 3, vary: 0.8, joint: 1.2 },
  rust:      { k: 'rib', ramp: 'RUST', tone: 2.5, cw: 0.34, ch: 3, vary: 1, joint: 1.1, marks: 0.1 },
  iron:      { k: 'plain', ramp: 'IRON', tone: 2.6 },
  ironLight: { k: 'plain', ramp: 'STEEL', tone: 3.4 },
  hull:      { k: 'grid', ramp: 'SEA', tone: 2.4, cw: 1.6, ch: 0.9, vary: 0.45, joint: 1, marks: 0.05 },
  red:       { k: 'rib', ramp: 'OXBLOOD', tone: 3.3, cw: 0.5, ch: 2.6, vary: 0.7, joint: 1 },
  cloth:     { k: 'plain', ramp: 'CLOTH', tone: 4 },
  blanket:   { k: 'plain', ramp: 'PINE', tone: 3.6 },
  paper:     { k: 'plain', ramp: 'PAPER', tone: 2 },
  black:     { k: 'plain', ramp: 'INK', tone: 1 },
  // ground
  asphalt:   { k: 'rough', ramp: 'IRON', tone: 2.5, cw: 0.34, ch: 0.5, vary: 1.1, marks: 0.07, wet: 0.3 },
  paving:    { k: 'course', ramp: 'STONE', tone: 2.3, cw: 1, ch: 0.7, vary: 1.2, joint: 1.1, wet: 0.24 },
  cobble:    { k: 'course', ramp: 'SLATE', tone: 2.7, cw: 0.36, ch: 0.3, vary: 1.7, joint: 1.3, wet: 0.24 },
  soil:      { k: 'rough', ramp: 'SOIL', tone: 2.6, cw: 0.5, ch: 0.8, vary: 1.7, marks: 0.1 },
  grass:     { k: 'tuft', ramp: 'GRASS', tone: 2.3, cw: 0.4, ch: 0.7, vary: 1.7, marks: 0.16 },
  snow:      { k: 'drift', ramp: 'FIRN', tone: 3.9, cw: 1.6, ch: 1.3, vary: 1.2, marks: 0.03 },
  sand:      { k: 'drift', ramp: 'SAND', tone: 3, cw: 1.4, ch: 1, vary: 1.1, marks: 0.04 },
  gravel:    { k: 'rough', ramp: 'STONE', tone: 2.2, cw: 0.24, ch: 0.3, vary: 2.2, marks: 0.1 },
  foam:      { k: 'plain', ramp: 'SALT', tone: 2.4 },
  water:     { k: 'water', ramp: 'SEA', tone: 1.8, cw: 1.5, ch: 0.8, vary: 1, wet: 0.62 },
  // fronts of houses: window bays in storeys
  tenement:  { k: 'front', ramp: 'BRICK', tone: 2.6, over: 'brick', bay: 1.9, storey: 3.1, lit: 0.3, glow: 'GLOW' },
  tenementB: { k: 'front', ramp: 'SLATE', tone: 2.6, over: 'slate', bay: 2.1, storey: 3.2, lit: 0.26, glow: 'GLOW' },
  office:    { k: 'front', ramp: 'NAVY', tone: 3, bay: 1.4, storey: 3.3, lit: 0.34, glow: 'TAB_GLOW', glass: 0.86 },
  tower:     { k: 'front', ramp: 'SLATE', tone: 2.6, bay: 1.7, storey: 3.2, lit: 0.36, glow: 'GLOW', glass: 0.7 },
  institute: { k: 'front', ramp: 'STONE', tone: 2.8, over: 'stone', bay: 2.6, storey: 3.8, lit: 0.22, glow: 'SALT' },
};
/** tones of this file's own: snow without the blue that moonlight brings anyway */
const OWN = { FIRN: [0x141920, 0x232b34, 0x3a444e, 0x59646d, 0x7f8a92, 0xa9b1b6, 0xd2d6d6] };
/** @param {any} n a name in RAMPS, one of OWN, or the tones themselves @returns {ArrayLike<number>} */
const rampOf = (n) => { const r = typeof n === 'string' ? /** @type {any} */ (RAMPS)[n] ?? /** @type {any} */ (OWN)[n] : n; if (!r) throw new Error(`scene3d: ramp "${n}" is not in RAMPS`); return r; };
const MAT_DEFAULTS = { vary: 0, joint: 0, marks: 0, wet: 0, cw: 1, ch: 1, lit: 0, glass: 0.6, bay: 2, storey: 3 };
/** @param {string | Mat} m */
function matOf(m) {
  const q = typeof m === 'string' ? MATERIALS[m] : m;
  if (!q) throw new Error(`scene3d: no material "${m}" (have: ${Object.keys(MATERIALS).join(' ')})`);
  let c = MAT_CACHE.get(q);
  if (!c) {
    const ramp = rampOf(q.ramp);
    c = { ...MAT_DEFAULTS, ...q, R: ramp, top: ramp.length - 1, G: q.glow ? /** @type {any} */ (RAMPS)[q.glow] : RAMPS.GLOW, O: null, D: null };
    MAT_CACHE.set(q, c);
    if (q.over) c.O = matOf(q.over);
    if (q.dado) c.D = matOf(q.dado[1]);
  }
  return c;
}
/** @type {Map<any, any>} */ const MAT_CACHE = new Map();
/** the ramps a set of materials paints with @param {(string | Mat)[]} names */
export const materialRamps = (names) => [...new Set(names.flatMap((n) => { const m = matOf(n); return [m.R, ...(m.O ? [m.O.R] : []), ...(m.D ? [m.D.R] : [])]; }))];

// what a texel is, written by texel(): cell id, step of the ramp, ramp, own light, joint darkness, and whether it takes joints
let gCell = 0, gJu = true, gJv = true, gFlat = false;
/** (numbers with a fraction stand in one record: a plain `let` of them would be made anew at every dot) */
const TX = { tone: 0.5, glow: 0.5, joint: 0.5, seed: 0.5, pu: 0.5, pv: 0.5 };
/** @type {ArrayLike<number>} */ let gRamp = RAMPS.SLATE;
let gTick = 0;
/** how well lit the dot is, 0 in the dark, 1 half light, 2 in the light; whether its face lies flat; whether its px cover the same metres all over */
let gLit = 2, gDeep = false, gEven = true, gOver = false;
/** a patch of texture shows where the noise is over this: rare in the dark, half of a lit wall */
const SHOW = [0.72, 0.6, 0.5];

/** Motifs of 8 x 4 dots: # a step up, - a step down. A picture of them is laid on a grid and only some places of it are taken. */
const motif = (/** @type {string[][]} */ list) => list.map((g) => Int8Array.from(g.join(''), (c) => (c === '#' ? 1 : c === '-' ? -1 : 0)));
const MOTIFS = {
  chip: motif([['........', '..---...', '........', '........'], ['........', '...---..', '..--....', '........'], ['........', '........', '.--.....', '........'], ['........', '.###....', '.---....', '........']]),
  grass: motif([['..#..#..', '..#.#...', '...##...', '...--...'], ['....#...', '.#..#...', '..#.#...', '...--...'], ['.....#..', '..#.#...', '..##....', '..--....'], ['........', '...#....', '.#.#.#..', '..---...']]),
  stone: motif([['........', '..###...', '.#....-.', '..----..'], ['........', '........', '...##...', '...--...'], ['...##...', '..#...-.', '..#...-.', '...---..'], ['........', '...###..', '...---..', '........']]),
  clod: motif([['........', '..##....', '...---..', '........'], ['........', '........', '..---...', '........'], ['........', '.....#..', '.---....', '........']]),
  sand: motif([['........', '.----...', '.....---', '........'], ['........', '..####..', '........', '........'], ['........', '...---..', '........', '........']]),
  snow: motif([['........', '..###...', '........', '........'], ['........', '..---...', '.....--.', '........']]),
};
/** px a metre covers, in steps of two: on a floor the grid of the motifs stands still over a band of rows instead of shearing from row to row */
const even = (/** @type {number} */ p) => (gEven ? p : Math.pow(2, Math.round(Math.log2(p))));
/** is there a motif at u, v: -1, 0 or 1 step. share = how many places of the grid are taken */
function mark(/** @type {Int8Array[]} */ set, /** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ share, /** @type {number} */ seed) {
  const y = v * TX.pv / 4, b = Math.floor(y), x = u * TX.pu / 8 + h1(b * 5 + seed), a = Math.floor(x), k = h2(a, b, seed);
  if (k >= share) return 0;
  return set[Math.floor((k / share) * set.length)][(3 - Math.floor((y - b) * 4)) * 8 + Math.floor((x - a) * 8)];
}
/** a crack in a wall: one dark line that runs down in short straight pieces, in about one field of three */
function crack(/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ pu, /** @type {number} */ seed) {
  const a = Math.floor(u / 2.6), b = Math.floor(v / 1.7), k = h2(a, b, seed + 31);
  if (k > 0.3 || pu < 12) return false;
  const y = v / 1.7 - b, top = 0.95 - k, low = top - 0.25 - 0.4 * h1(a * 7 + b + seed);
  if (y > top || y < low) return false;
  const n = y * 9, i = Math.floor(n), p = h2(a * 16 + i, b, seed + 32), q = h2(a * 16 + i + 1, b, seed + 32);
  return Math.abs((u / 2.6 - a) * 2.6 - 1.3 - (k - 0.15) * 4 - (p + (q - p) * (n - i) - 0.5) * 0.34) * pu < 0.55;
}

/** One dot of a material at u, v metres. pu, pv = px a metre covers there along u and v. */
function texel(/** @type {any} */ m, /** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ pu, /** @type {number} */ pv, /** @type {number} */ seed) {
  if (m.D && v < m.dado[0]) {
    if (v > m.dado[0] - Math.max(0.07, 1.2 / pv)) { gCell = -5; gRamp = m.R; TX.tone = m.tone - 1.6; TX.glow = 0; TX.joint = 0; TX.seed = 0.5; return; }
    m = m.D; seed += 9;
  }
  gRamp = m.R; TX.glow = 0; TX.joint = m.joint; gJu = gJv = true; gFlat = false; TX.seed = 0.5; TX.tone = m.tone; gCell = 1;
  let a = 0, b = 0, h = 0, cw = m.cw, ch = m.ch;
  switch (m.k) {
    case 'course': {
      if (ch * pv < 1.7 || cw * pu < 3) { TX.joint = 0; return; }                                    // (too small to draw: one flat tone)
      while (ch * pv < 5.6) ch *= 2;
      while (cw * pu < 10) cw *= 2;
      b = Math.floor(v / ch); const w = u / cw + (b & 1) * 0.5 + h1(b * 7 + seed) * 0.22;
      a = Math.floor(w);
      // now and then two units are one long one
      if (h2(a >> 1, b, seed + 3) > 0.72) a = (a >> 1) * 2;
      break;
    }
    case 'grid': {
      if (ch * pv < 2 || cw * pu < 2.4) { TX.joint = 0; return; }
      while (ch * pv < 6.6) ch *= 2;
      while (cw * pu < 7.6) cw *= 2;
      a = Math.floor(u / cw); b = Math.floor(v / ch);
      break;
    }
    case 'check': {
      if (ch * pv < 1.7 || cw * pu < 4) { TX.joint = 0; return; }
      a = Math.floor(u / cw); b = Math.floor(v / ch);
      // (the chequers are laid in patches too, wider ones: where they stop the floor is the darker tile)
      TX.tone = Math.round(m.tone - 0.2);
      if (noiseAt(10, (a * cw) / 2.6, (b * ch) / 2.2, seed + 11) < SHOW[gLit] - 0.1) { if (ch * pv < 4) TX.joint = 0; return; }
      gCell = mixId(a, b, seed); h = h1(gCell);
      TX.tone += ((a + b) & 1 ? 1 : 0) - (h < 0.07 ? 1 : 0);
      if (gLit === 0 || ch * pv < 4) TX.joint = 0;                                                   // (the change of tone is the line)
      else if (h > 0.93 && ch * pv > 7) TX.tone += mark(MOTIFS.chip, u, v, 0.3, seed + 6);
      return;
    }
    case 'board': {
      if (cw * pu < 2) { TX.joint = 0; return; }
      while (cw * pu < (gOver ? 9 : 5)) cw *= 2;
      a = Math.floor(u / cw); b = Math.floor(v / ch + h1(a + seed * 3) * 5);
      if (ch * pv < 9) { b = 0; gJv = false; }
      if (gLit < 2 && noiseAt(10, (a * cw) / 2.3, (b * ch) / 2.6, seed + 11) < (gOver ? 0.7 : gLit ? 0.46 : 0.56)) return;
      gCell = mixId(a, b, seed); h = h1(gCell);
      TX.tone = m.tone + (h < 0.17 ? -0.6 : h > 0.84 ? 0.6 : 0) * m.vary;
      if (gLit === 0) TX.joint *= 0.7;
      // grain: here and there a long dash along the board
      if (gLit > 0 && cw * pu > 6 && h > 0.6) { const g = h2(Math.floor((u / cw - a) * cw * pu / 2), Math.floor(v * 1.7 + h * 9), seed + 5); if (g > 0.9) TX.tone -= 1; }
      return;
    }
    case 'log': {
      while (ch * pv < 4) ch *= 2;
      b = Math.floor(v / ch); a = Math.floor(u / cw + h1(b + seed) * 4);
      gCell = mixId(0, b, seed); h = h2(a, b, seed);
      const r = v / ch - b;
      TX.tone = m.tone + (h < 0.2 ? -0.5 : h > 0.85 ? 0.5 : 0) * m.vary + (r > 0.68 ? 0.9 : r < 0.26 ? -0.9 : 0);
      return;
    }
    case 'rib': {
      if (cw * pu < 2) { TX.joint = 0; return; }
      while (cw * pu < (gOver ? 9 : 5)) cw *= 2;
      a = Math.floor(u / cw); b = Math.floor(v / ch);
      const r = u / cw - a;
      if (gLit === 0 && noiseAt(10, (a * cw) / 2.3, (b * ch) / 2.6, seed + 11) < (gOver ? 0.7 : 0.56)) return;
      gCell = mixId(a, b, seed); h = h1(gCell);
      TX.tone = m.tone + (h < 0.1 ? -0.9 : h > 0.92 ? 0.6 : 0) * m.vary + (r > 0.55 && gLit > 0 ? 0.7 : 0);
      if (gLit === 0) TX.joint *= 0.7;
      if (m.marks && noiseAt(3, u * 1.3, v * 0.7, seed + 4) > 0.74) TX.tone -= 0.8;
      return;
    }
    case 'rock': {
      // jittered cells: irregular stones
      while (ch * pv < 7) { ch *= 2; cw *= 2; }
      const x = u / cw, y = v / ch, i0 = Math.floor(x), j0 = Math.floor(y);
      let best = 9;
      rockAt(i0, j0, seed);
      for (let k = 0; k < 9; k++) { const d = Math.abs(x - rockX[k]) + Math.abs(y - rockY[k]) * 1.15; if (d < best) { best = d; a = k; } }
      b = j0 + Math.floor(a / 3) - 1; a = i0 + (a % 3) - 1;
      break;
    }
    case 'rough': {
      // one calm tone, large worn patches of another, and in them some motifs
      TX.joint = 0;
      const n = noiseAt(4, (u / cw) * 0.5, (v / ch) * 0.5, seed) - 0.5, w = noiseAt(5, u * 0.9, v * 0.9, seed + 3);
      TX.tone = m.tone + (n > 0.24 ? 0.6 : n < -0.24 ? -0.6 : 0) * Math.min(1.4, m.vary);
      if (gDeep) { const far = pv < 1.3 ? 0 : pv < 3 ? 0.5 : 1; if (far && w > SHOW[gLit]) TX.tone += mark(m.vary > 1.5 ? MOTIFS.stone : MOTIFS.clod, u, v, far * (0.14 + m.marks * 1.5), seed + 7); } else if (m.marks) {
        if (gLit > 0 && w > 0.6) TX.tone += mark(MOTIFS.chip, u, v, 0.1 + m.marks, seed + 7);
        if (crack(u, v, pu, seed)) TX.tone -= 1.3;
      }
      return;
    }
    case 'tuft': {
      TX.joint = 0;
      const n = noiseAt(6, (u / cw) * 0.3, (v / ch) * 0.3, seed), far = !gDeep ? 1 : pv < 1 ? 0 : pv < 2.4 ? 0.5 : 1;
      TX.tone = m.tone + (n > 0.68 ? 0.6 : n < 0.34 ? -0.6 : 0) * Math.min(1.4, m.vary);
      if (far && n > SHOW[gLit] - 0.14) TX.tone += mark(MOTIFS.grass, u, v, far * (0.2 + m.marks), seed + 7);
      return;
    }
    case 'drift': {
      const w = v / ch + noiseAt(7, (u / cw) * 0.4, v * 0.3, seed) * 2.2, r = w - Math.floor(w), n = noiseAt(8, (u / cw) * 0.3, (v / ch) * 0.25, seed + 2);
      TX.joint = 0;
      TX.tone = m.tone + (n > 0.7 ? 0.5 : n < 0.3 ? -0.5 : 0) * m.vary;
      // (the edge of a drift: a dark line that runs out, a light one under it)
      if (ch * pv > 5 && n > 0.36) TX.tone += r < 0.16 ? -0.9 : r > 0.84 && gLit > 0 ? 0.7 : 0;
      if (gLit > 0 && pv > 2 && n > 0.5) TX.tone += mark(m.ramp === 'SAND' ? MOTIFS.sand : MOTIFS.snow, u, v, 0.05 + m.marks, seed + 8);
      return;
    }
    case 'water': {
      // dashes that come and go in rows, in fields: between the fields it lies still
      const row = Math.floor(v * pv / 1.01), dx = u + Math.sin(gTick * 0.35 + row * 1.9) * 0.35 + h1(row) * 7;
      const w = Math.floor(dx / Math.max(cw * (0.5 + h1(row + 5)), 7 / pu)), k = h2(w, row, seed + (Math.floor(gTick / 5 + h1(row + 2) * 8))), n = noiseAt(9, u * 0.16 + gTick * 0.01, v * 0.3, seed + 3);
      TX.joint = 0;
      TX.tone = m.tone + (k > (n > 0.5 ? 0.78 : 0.93) ? 1.4 : k < (n < 0.5 ? 0.2 : 0.06) ? -0.8 : 0);
      return;
    }
    case 'front': return front(m, u, v, pu, pv, seed);
    default: TX.joint = 0; gFlat = true; return;
  }
  // a unit is drawn where a patch of texture lies, big ones always; the rest is the calm tone of the wall, and a patch ends along its units
  const big = ch * pv > 24 || gDeep && ch * pv > 9;
  if (!big && noiseAt(10, (a * cw) / 2.3, (b * ch) / 1.5, seed + 11) < SHOW[gLit]) return;
  gCell = mixId(a, b, seed); h = h1(gCell);
  // most units have the body tone, a few stand out by a whole step; near light the edge of a pool follows them
  TX.tone = m.tone + (h < 0.13 ? -0.8 : h > 0.88 ? 0.8 : 0) * Math.min(1.3, m.vary);
  if (!m.calm) TX.seed = h < 0.3 ? 0.3 : h > 0.7 ? 0.7 : 0.5;
  if (gLit === 0 || ch * pv > 60) TX.joint *= 0.65;
  if (m.marks && !gDeep) { if (crack(u, v, pu, seed)) TX.tone -= 1.2; else if (gLit > 0 && h > 0.5) TX.tone += mark(MOTIFS.chip, u, v, 0.05, seed + 7); }
}
/** the stones round cell i0, j0 of a rock face, kept until another cell is asked for */
const rockX = new Float64Array(9), rockY = new Float64Array(9); let rockI = NaN, rockJ = NaN, rockS = NaN;
function rockAt(/** @type {number} */ i0, /** @type {number} */ j0, /** @type {number} */ seed) {
  if (i0 === rockI && j0 === rockJ && seed === rockS) return;
  rockI = i0; rockJ = j0; rockS = seed;
  for (let j = -1, k = 0; j < 2; j++) for (let i = -1; i < 2; i++, k++) { rockX[k] = i0 + i + 0.15 + 0.7 * h2(i0 + i, j0 + j, seed); rockY[k] = j0 + j + 0.15 + 0.7 * h2(i0 + i, j0 + j, seed + 1); }
}

/** The front of a house: bays and storeys, a shop or a base at street level, a cornice. */
function front(/** @type {any} */ m, /** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ pu, /** @type {number} */ pv, /** @type {number} */ seed) {
  const sy = Math.floor(v / m.storey), fy = v / m.storey - sy, a = Math.floor(u / m.bay), fx = u / m.bay - a, id = mixId(a, sy, seed), h = h1(id), g = m.glass;
  const x0 = (1 - g) / 2, far = m.bay * pu < 5;
  // a window
  if (v > m.storey * 0.16 && fx > x0 && fx < 1 - x0 && fy > 0.26 && fy < 0.82) {
    const lit = h < m.lit, px = (fx - x0) / g, py = (fy - 0.26) / 0.56;
    gCell = id ^ 77; TX.joint = far ? 0 : 1; TX.seed = 0.5; gJu = gJv = true;
    if (lit) {
      const G = m.G, n = G.length - 1, warm = h1(id + 5);
      gRamp = G; TX.tone = clamp(Math.round(n - 1.4 - warm * 1.3), 1, n); TX.glow = 0.9 + Math.round(warm * 2) * 0.45;
      if (!far) {
        if (py > 0.6 && h1(id + 9) > 0.5) TX.tone -= 1;                                             // a blind half down
        if (py < 0.34 && h2(Math.floor(px * 3), 1, id) > 0.55) { TX.tone = 0.6; TX.glow *= 0.4; }       // things on the sill
        if (Math.abs(px - 0.5) < 0.6 / (m.bay * pu * g)) { TX.tone = 0; TX.glow = 0.2; }                 // the mullion
      }
    } else { gRamp = RAMPS.NAVY; TX.tone = 1.1 + (py > 0.55 ? 0.8 : 0) + (h > 0.9 ? 0.7 : 0); }
    return;
  }
  if (m.O) { texel(m.O, u, v, pu, pv, seed); TX.tone += m.tone - m.O.tone; } else { gRamp = m.R; TX.tone = m.tone; gCell = 3; TX.joint = 0; TX.seed = 0.5; gJu = gJv = true; }
  if (!far) {
    if (fx > x0 - 0.05 && fx < 1 - x0 + 0.05 && fy > 0.2 && fy <= 0.26) { TX.tone = m.tone + 1.2; gCell = -2; TX.joint = 0; }      // sill
    else if (fy > 0.94) { TX.tone = m.tone + 0.8; gCell = -3; TX.joint = 0; } else if (fy < 0.03 && sy > 0) { TX.tone = m.tone - 1.2; gCell = -4; TX.joint = 0; }
  }
}

// ---- a space -----------------------------------------------------------------------------------------------------------
/** camera presets: f = lens (px), horizon = its row as a share of the frame, hero = px height of a person in the lane, air = [clear to, goes in] metres */
export const VIEWS = Object.freeze({
  street:    { f: 330, horizon: 0.57, hero: 62, air: [16, 40], outdoor: true },
  yard:      { f: 330, horizon: 0.56, hero: 62, air: [15, 26], outdoor: true },
  shore:     { f: 350, horizon: 0.55, hero: 58, air: [18, 50], outdoor: true },
  deck:      { f: 330, horizon: 0.55, hero: 62, air: [18, 45], outdoor: true },
  openLand:  { f: 360, horizon: 0.58, hero: 54, air: [16, 45], outdoor: true },
  hall:      { f: 300, horizon: 0.56, hero: 62, air: [15, 30], outdoor: false },
  room:      { f: 290, horizon: 0.5, hero: 78, air: [12, 22], outdoor: false },
  corridor:  { f: 250, horizon: 0.5, hero: 80, air: [9, 20], outdoor: false },
  tunnel:    { f: 260, horizon: 0.52, hero: 70, air: [9, 17], outdoor: false },
  stairwell: { f: 290, horizon: 0.5, hero: 66, air: [11, 20], outdoor: false },
});
/** metres a person is high */
export const PERSON = 1.75;
const BACK = DEPTH.behind + 0.004, FAR = 0.662, FOG_START = 0.668, FOG_MAX = 0.9, FOG_DENSITY = 1.487;
/** haze share → engine depth */
const zOfHaze = (/** @type {number} */ f) => FOG_START + (1 - FOG_START) * Math.sqrt(-Math.log(1 - clamp(f, 0.004, FOG_MAX)) / (2 * FOG_DENSITY));
/** the haze of a place: where distance goes to */
function hazeOf(/** @type {string} */ grade) {
  const g = gradeOf(grade), a = hexToLinear(g.haze ?? 0x101724), s = g.skyRamp;
  if (!s) return a.map((v) => v * 1.5);
  const b = hexToLinear(s[Math.max(0, s.length - 2)]);
  return a.map((v, i) => v * 0.35 + b[i] * 0.65);
}

/**
 * The planes of a chapter that has a space: makeDeepStack() with the `space` layer and a haze that depends on the depth of each dot.
 * @param {{ grade?: string, haze?: number } & Record<string, any>} [o]
 */
export function spaceStack({ grade = 'night', haze, ...more } = {}) {
  const st = makeDeepStack({ grade, ...more }), h = haze === undefined ? hazeOf(grade) : hexToLinear(haze);
  const layers = [...st.layers, { name: 'space', z: 0.5, parallax: 1, keep: true, brush: { z: 0.5, occ: 1, emis: 0 } }].sort((a, b) => b.z - a.z);
  const fog = { density: FOG_DENSITY, start: FOG_START, near: h, far: h };
  // (a line of light on the upper edge of whoever stands in the lane, cool and a step over the haze, warm where the mood's own key is warm: it lifts
  // him off what is behind. The space itself takes none: its materials say rim: false. An env with a rim of its own keeps it)
  const g = gradeOf(grade), c = hexToLinear(g.key ?? 0x6d84a8), top = Math.max(...c), dir = g.dir ?? [-0.55, 0.78], rim = { line: true, width: 1, dir: [dir[0] < 0 ? -1 : 1, 1], color: c.map((v) => 0.3 + 0.7 * v / top), gain: g.day ? 0.75 : 0.95, solid: 0.24 };
  return { ...st, layers, env: { ...st.env, fog }, apply: (/** @type {any} */ t) => { const e = st.apply(t), had = t?.rim; e.fog = { ...fog }; if (!had || (had.plane && had.width === undefined && had.color === undefined)) e.rim = { ...rim }; return e; } };
}

/** the steps light falls in: few, each half as strong again as the last or more */
const LV = [0, 0.08, 0.17, 0.32, 0.56, 0.92, 1.45, 2.2, 3.2], LVB = LV.map((v) => Math.min(255, Math.round(v * 63.75))), LVN = LV.length - 1;
/** light → place on the ladder of steps, with a fraction */
function stepOf(/** @type {number} */ L) { let i = 0; while (i < LVN && LV[i + 1] <= L) i++; return i >= LVN ? LVN : i + (L - LV[i]) / (LV[i + 1] - LV[i]); }
/** shade table: light 0..3.2 in 1/80 → step @type {Float32Array} */
const STEP_AT = Float32Array.from({ length: 264 }, (_, i) => stepOf(i / 80));
const BAYER = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5].map((v) => (v + 0.5) / 16);

/** @typedef {[number, number, number]} V3 */
const sub = (/** @type {ArrayLike<number>} */ a, /** @type {ArrayLike<number>} */ b) => /** @type {V3} */ ([a[0] - b[0], a[1] - b[1], a[2] - b[2]]);
const dot = (/** @type {ArrayLike<number>} */ a, /** @type {ArrayLike<number>} */ b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const cross = (/** @type {ArrayLike<number>} */ a, /** @type {ArrayLike<number>} */ b) => /** @type {V3} */ ([a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]);
const unit = (/** @type {ArrayLike<number>} */ a) => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return /** @type {V3} */ ([a[0] / l, a[1] / l, a[2] / l]); };

const SPACE_KEYS = ['rig', 'worldW', 'worldH', 'ground', 'grade', 'seed', 'hero', 'f', 'horizon', 'air', 'W', 'H', 'ambient', 'outdoor'];
/** which space drew last into a layer: the other stands of the camera (low, high, door) share one, and what one of them left there is not the picture of another */
const OWNER = new WeakMap();
/**
 * @param {{ rig?: string, worldW: number, worldH?: number, ground?: number, grade?: string, seed?: number, hero?: number, f?: number, horizon?: number,
 *   air?: number[], W?: number, H?: number, ambient?: number[], outdoor?: boolean }} o
 */
export function createSpace(o) {
  for (const k in o) if (!SPACE_KEYS.includes(k)) throw new Error(`createSpace: no option "${k}" (have: ${SPACE_KEYS.join(' ')})`);
  const view = /** @type {any} */ (VIEWS)[o.rig ?? 'street'];
  if (!view) throw new Error(`createSpace: no rig "${o.rig}" (have: ${Object.keys(VIEWS).join(' ')})`);
  const W = o.W ?? 480, H = o.H ?? 270, worldW = o.worldW, worldH = o.worldH ?? H, ground = o.ground ?? Math.round(H * 0.82), seed = o.seed ?? 1;
  const f = o.f ?? view.f, ppm = (o.hero ?? view.hero) / PERSON, lane = f / ppm, hy = Math.round((o.horizon ?? view.horizon) * H), eye0 = (ground - hy) / ppm;
  if (!(eye0 > 0.3)) throw new Error(`createSpace: the floor row ${ground} is too close to the horizon row ${hy}`);
  const grade = o.grade ?? 'night', mood = gradeOf(grade), air = o.air ?? view.air, clear = air[0], thick = air[1], near = lane * 0.13;
  const hazeLin = hazeOf(grade), outdoor = o.outdoor ?? view.outdoor;
  /** light that comes from everywhere, baked (linear) */
  const fill = o.ambient ?? (outdoor ? (mood.far ?? [0.14, 0.18, 0.25]).map((v) => v * 0.5) : (mood.near ?? [0.1, 0.12, 0.17]).map((v) => v * 0.55));
  /** what the engine adds to every px of its own: a guess, for the mirror and the defocused picture */
  const AMB = (mood.near ?? [0.1, 0.12, 0.17]).map((v, i) => v + hexToLinear(mood.key ?? 0x6d84a8)[i] * (mood.keyK ?? 0.5) * 0.9);

  /** @type {any[]} */ const surfs = [];
  /** @type {any[]} */ const lamps = [];
  /** @type {any[]} */ const stands = [];
  /** @type {any} */ let sky = null;
  const skyW = W + Math.ceil(worldW * 0.03) + 2, skyV = new Float64Array(skyW * (hy + 6)).fill(NaN);
  let dirty = true, buf = /** @type {any} */ (null), R = /** @type {any} */ (null), LNAME = 'space', lastKey = '', mirrorMat = 0, plainMat = 0, blurMat = 0, nearMat = 0, laneMat = 0, anim = false, wetAny = false;
  /** @type {Map<string, number>} */ const level = new Map();
  const N = W * H, iz0 = new Float32Array(N), id0 = new Int16Array(N), iz1 = new Float32Array(N), id1 = new Int16Array(N), cell = new Int32Array(N);

  // ---- depth
  /** engine depth 0..1 of a distance */
  const depthOf = (/** @type {number} */ Z) => {
    const q = Z / lane;
    if (q <= 0.85) return clamp(0.2 + ((q - 0.3) / 0.55) * 0.13, 0.19, 0.33);
    if (q < 1) return 0.33 + ((q - 0.85) / 0.15) * 0.05;
    if (q <= 1.03) return 0.38 + ((q - 1) / 0.03) * 0.015;
    const far = Math.max(clear, lane * 1.15);
    // (what stands behind the lane is behind the play plane for the engine too: the hero's edge has something to stand out from)
    if (Z <= far) return BACK + ((Z - lane * 1.03) / (far - lane * 1.03)) * (FAR - BACK);
    // (inside a band of haze the depth still grows a little, so that who stands before a wall of the same band stays before it)
    const x = hazeShare(Z), k = Math.round(x / 0.15) * 0.15;
    return zOfHaze(k + (x - k) * 0.3);
  };
  const hazeShare = (/** @type {number} */ Z) => { const far = Math.max(clear, lane * 1.15); return Z <= far ? 0 : (1 - Math.exp(-(Z - far) / thick)) * FOG_MAX; };
  /** how much of a dot is haze at a distance: in six flat steps, never a gradient */
  const hazeAt = (/** @type {number} */ Z) => Math.round(hazeShare(Z) / 0.15) * 0.15;

  // ---- building: every face is a flat piece with its own u, v in metres
  /**
   * @param {V3} p0 @param {V3} eu @param {V3} ev unit vectors @param {number} U @param {number} V @param {any} q
   *   mat, poly [[u, v] …] (convex), tu, tv: where the texture starts · both: seen from both sides · cut(u, v): is there something · spr: picture
   */
  const face = (p0, eu, ev, U, V, q = {}) => {
    if (!(U > 1e-3 && V > 1e-3)) return null;
    for (const v of [...p0, ...eu, ...ev, U, V]) if (!Number.isFinite(v)) throw new Error(`scene3d: a face with a number that is none (${q.mat ?? 'sprite'})`);
    const n = q.n ?? unit(cross(ev, eu)), m = matOf(q.mat ?? 'iron');
    const s = { p0, eu, ev, U, V, n, m, poly: q.poly ?? [[0, 0], [U, 0], [U, V], [0, V]], tu: q.tu ?? 0, tv: q.tv ?? 0, seed: (q.seed ?? surfs.length * 17 + seed) | 0, cull: !q.both, cut: q.cut ?? null, spr: q.spr ?? null,
      decals: q.decals ?? null, wet: q.wet ?? m.wet, flat: Math.abs(n[1]) > 0.8 && n[1] > 0, shadow: q.shadow ?? (!q.cut && !q.spr), far: !!q.far, keep: !!q.keep, tone: q.tone ?? 0, paint: q.paint ?? null, glow: q.glow ?? 0, sway: 0, lamp: q.lamp ?? null, grp: -1, mix: /** @type {any} */ (null), mixAt: -1, had: /** @type {any} */ (null), /** @type {any} */ P3: null, cx: 0, cy: 0, cz: 0, cr: 0,
      ku: Math.abs(eu[0]) + Math.abs(eu[1]) + Math.abs(eu[2]) * 0.45, kv: Math.abs(ev[1]) + Math.abs(ev[0]) + Math.abs(ev[2]) * 0.45, deep: Math.abs(n[1]) > 0.8,
      nx: Math.round(clamp(n[0] * 0.8, -1, 1) * 127 + 128), ny: Math.round(clamp(-n[1] * 0.8, -1, 1) * 127 + 128), lw: 0, lh: 0, /** @type {any} */ lm: null, /** @type {any} */ lg: null, k: 0, a: 0, b: 0, c: 0, u0: 0, ux: 0, uy: 0, uz: 0, v0: 0, vx: 0, vy: 0, vz: 0 };
    if (s.wet > 0 && s.flat && p0[1] > -0.01 && p0[1] < 0.02) wetAny = true; else if (!(s.flat && p0[1] < 0.02)) s.wet = 0;
    if (m.k === 'water') anim = true;
    if (surfs.length >= 32000) throw new Error('scene3d: more than 32000 faces');
    surfs.push(s); dirty = true; lastKey = '';
    return s;
  };

  /** @type {any} */
  const space = {
    lane, ppm, f, horizon: hy, eye: eye0, W, H, worldW, worldH, ground, grade, seed, outdoor, surfs, lampsList: lamps, clear,
    /** chapter x (px in the hero lane) → metres, and back */
    X: (/** @type {number} */ px) => px / ppm, px: (/** @type {number} */ X) => X * ppm,
    /** what the camera ever sees at distance Z: [left, right] in metres @param {number} Z @param {number} [more] */
    span: (Z, more = 0) => { const half = (W / 2) * (Z / f) + more; return [W / 2 / ppm - half, (worldW - W / 2) / ppm + half]; },
    /** a point in world px as the camera at camX, camY sees it */
    project(/** @type {number} */ X, /** @type {number} */ Y, /** @type {number} */ Z, camX = 0, camY = 0) {
      const z = Math.max(Z, near), k = f / z, eye = eye0 - camY / ppm;
      return { x: Math.round(W / 2 + (X - (camX + W / 2) / ppm) * k) + Math.round(camX), y: Math.round(hy + (eye - Y) * k) + Math.round(camY), scale: lane / z, z: depthOf(z) };
    },
    /** the lane at distance Z: { y: its floor row (world px, camera at camY), scale, parallax, size: px height of a person, z: engine depth } */
    laneAt(/** @type {number} */ Z, camY = 0) {
      const z = Math.max(Z, near), k = f / z;
      return { y: Math.round(hy + (eye0 - camY / ppm) * k + camY), scale: lane / z, parallax: lane / z, size: Math.round(PERSON * k), z: depthOf(z) };
    },
    depthOf, hazeAt,

    /** A wall from [X, Z] to [X, Z], seen from both sides, with holes. */
    wall(/** @type {any} */ q) {
      const a = q.from, b = q.to, y0 = q.y0 ?? 0, y1 = q.y1 ?? 3, L = Math.hypot(b[0] - a[0], b[1] - a[1]), e = /** @type {V3} */ ([(b[0] - a[0]) / L, 0, (b[1] - a[1]) / L]), sd = q.seed ?? surfs.length * 13 + seed;
      const holes = (q.holes ?? []).map((/** @type {any} */ h) => ({ y0: h.kind === 'window' ? 1 : 0, w: 1, h: h.kind === 'window' ? 1.2 : 2.15, depth: 0.22, ...h })).sort((/** @type {any} */ p, /** @type {any} */ r) => p.at - r.at);
      const piece = (/** @type {number} */ u0, /** @type {number} */ u1, /** @type {number} */ v0, /** @type {number} */ v1) => {
        if (u1 - u0 < 1e-3 || v1 - v0 < 1e-3) return;
        const P = /** @type {V3} */ ([a[0] + e[0] * u0, v0, a[1] + e[2] * u0]), D = (q.decals ?? []).filter((/** @type {any} */ d) => d.u1 > u0 && d.u0 < u1 && d.v1 > v0 && d.v0 < v1).map((/** @type {any} */ d) => ({ ...d, u0: d.u0 - u0, u1: d.u1 - u0, v0: d.v0 - v0, v1: d.v1 - v0 }));
        const more = { mat: q.mat, tu: u0, tv: v0 - y0, seed: sd, decals: D.length ? D : null, tone: q.tone, far: q.far, shadow: q.shadow };
        // (the side the camera is on first; each side is hidden from behind and has its own light)
        face(P, e, [0, 1, 0], u1 - u0, v1 - v0, { ...more, n: unit([e[2], 0, -e[0]]) });
        if (q.back !== false) face(P, e, [0, 1, 0], u1 - u0, v1 - v0, { ...more, mat: q.backMat ?? q.mat, decals: null, shadow: false, n: unit([-e[2], 0, e[0]]) });
      };
      let u = 0;
      for (const h of holes) {
        const l = h.at - h.w / 2, r = h.at + h.w / 2, lo = y0 + h.y0, hi = Math.min(y1, lo + h.h), dz = h.depth;
        piece(u, l, y0, y1); piece(l, r, y0, lo); piece(l, r, hi, y1);
        u = r;
        // jambs: the thickness of the wall, away from the camera
        const J = h.jamb ?? q.jamb ?? 'wood', n = unit([-e[2], 0, e[0]]), at = (/** @type {number} */ k) => /** @type {V3} */ ([a[0] + e[0] * k, lo, a[1] + e[2] * k]);
        if (dz > 0) {
          face(at(l), n, [0, 1, 0], dz, hi - lo, { mat: J, n: e, shadow: false });
          face(at(r), n, [0, 1, 0], dz, hi - lo, { mat: J, n: [-e[0], 0, -e[2]], shadow: false });
          const T = at(l); face([T[0], hi, T[2]], e, n, h.w, dz, { mat: J, n: [0, -1, 0], shadow: false });
          if (h.y0 > 0) face(T, e, n, h.w, dz, { mat: J, n: [0, 1, 0], shadow: false });
        }
        const fw = h.frame ?? 0.09;
        if (fw > 0) for (const sgn of [-1, 1]) {                                                       // the frame round it, both sides
          const nn = unit([e[2] * -sgn, 0, e[0] * sgn]), off = /** @type {V3} */ ([nn[0] * 0.02, 0, nn[2] * 0.02]), F = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ hh) =>
            face([a[0] + e[0] * x + off[0], y, a[1] + e[2] * x + off[2]], e, [0, 1, 0], w, hh, { mat: J, n: nn, shadow: false, tone: 0.7 });
          F(l - fw, lo, fw, hi - lo + fw); F(r, lo, fw, hi - lo + fw); F(l, hi, h.w, fw);
          if (h.y0 > 0) F(l - fw * 1.4, lo - fw, h.w + fw * 2.8, fw);
        }
        if (h.kind === 'window') {
          const g = h.lit, P = at(l);
          face(P, e, [0, 1, 0], h.w, hi - lo, { mat: 'black', both: true, shadow: false, n: unit([e[2], 0, -e[0]]), cut: (/** @type {number} */ x, /** @type {number} */ y) => Math.abs(x - h.w / 2) < 0.035 || Math.abs(y - (hi - lo) * 0.62) < 0.035 });
          if (g) face([P[0] + n[0] * dz, P[1], P[2] + n[2] * dz], e, [0, 1, 0], h.w, hi - lo, { mat: 'paper', both: true, shadow: false, n: unit([e[2], 0, -e[0]]), paint: paintPane(g, h.glow ?? 1.4) });
        }
      }
      piece(u, L, y0, y1);
      return space;
    },
    /** A floor: a rectangle x0 x1 z0 z1, or a convex poly of [X, Z]. */
    floor(/** @type {any} */ q) { flat(q, 1); return space; },
    ceiling(/** @type {any} */ q) { flat({ y: 3, mat: 'ceiling', ...q }, -1); return space; },
    /** A piece at any pitch: four corners in turn. */
    slope(/** @type {any} */ q) {
      const a = q.a, u = sub(q.b, a), eu = unit(u), n0 = unit(cross(u, sub(q.d, a))), ev = unit(cross(n0, eu)), at = (/** @type {V3} */ p) => { const d = sub(p, a); return [dot(d, eu), dot(d, ev)]; };
      const P = [a, q.b, q.c, q.d].map(at), u0 = Math.min(...P.map((p) => p[0])), v0 = Math.min(...P.map((p) => p[1])), U = Math.max(...P.map((p) => p[0])) - u0, V = Math.max(...P.map((p) => p[1])) - v0;
      const p0 = /** @type {V3} */ ([0, 1, 2].map((i) => a[i] + eu[i] * u0 + ev[i] * v0)), poly = P.map((p) => [p[0] - u0, p[1] - v0]), up = n0[1] < 0 ? /** @type {V3} */ (n0.map((v) => -v)) : n0;
      face(p0, eu, ev, U, V, { ...q, poly, n: up, tu: u0 }); face(p0, eu, ev, U, V, { ...q, mat: q.under ?? q.mat, poly, n: up.map((v) => -v), shadow: false, tu: u0, tone: -0.6 });
      return space;
    },
    /** A box on the floor: x, z = middle of its footprint. */
    box(/** @type {any} */ q) {
      const { x, z, w, h, d, yaw = 0, mat = 'concrete' } = q, y = q.y ?? 0, c = Math.cos(yaw), s = Math.sin(yaw), ex = /** @type {V3} */ ([c, 0, s]), ez = /** @type {V3} */ ([-s, 0, c]), sd = q.seed ?? surfs.length * 13 + seed;
      const at = (/** @type {number} */ i, /** @type {number} */ k) => /** @type {V3} */ ([x + ex[0] * i * w / 2 + ez[0] * k * d / 2, y, z + ex[2] * i * w / 2 + ez[2] * k * d / 2]), neg = (/** @type {V3} */ v) => /** @type {V3} */ ([-v[0], 0, -v[2]]), D = q.decals ?? {};
      const more = { shadow: q.shadow, far: q.far, tone: q.tone, glow: q.glow };
      face(at(-1, -1), ex, [0, 1, 0], w, h, { ...more, mat: q.front ?? mat, n: neg(ez), seed: sd, decals: D.front });
      face(at(1, 1), neg(ex), [0, 1, 0], w, h, { ...more, mat, n: ez, seed: sd + 1, decals: D.back });
      face(at(1, -1), ez, [0, 1, 0], d, h, { ...more, mat: q.side ?? mat, n: ex, seed: sd + 2, decals: D.right });
      face(at(-1, 1), neg(ez), [0, 1, 0], d, h, { ...more, mat: q.side ?? mat, n: neg(ex), seed: sd + 3, decals: D.left });
      const T = at(-1, -1);
      face([T[0], y + h, T[2]], ex, ez, w, d, { ...more, mat: q.top ?? mat, n: [0, 1, 0], seed: sd + 4, decals: D.top, tone: (q.tone ?? 0) + 0.4 });
      if (y > 0.3) face(T, ex, ez, w, d, { ...more, mat: q.top ?? mat, n: [0, -1, 0], seed: sd + 5 });
      return space;
    },
    /** A round post or tank: eight faces. */
    post(/** @type {any} */ q) {
      const { x, z, r, h, mat = 'iron' } = q, y = q.y ?? 0, n = q.sides ?? 8;
      for (let i = 0; i < n; i++) {
        const a = (i / n) * TAU, b = ((i + 1) / n) * TAU, A = [x + r * Math.cos(a), z + r * Math.sin(a)], B = [x + r * Math.cos(b), z + r * Math.sin(b)], L = Math.hypot(B[0] - A[0], B[1] - A[1]), m = (a + b) / 2;
        face([A[0], y, A[1]], [(B[0] - A[0]) / L, 0, (B[1] - A[1]) / L], [0, 1, 0], L, h, { mat, n: [Math.cos(m), 0, Math.sin(m)], tu: i * L, seed: q.seed ?? 5, shadow: i % 2 === 0, tone: q.tone });
      }
      flat({ poly: Array.from({ length: n }, (_, i) => [x + r * Math.cos((i / n) * TAU), z + r * Math.sin((i / n) * TAU)]), y: y + h, mat: q.top ?? mat, shadow: false }, 1);
      return space;
    },
    /** A picture that stands up and faces the camera: any painter on a PixelBuf of its true px. x = its middle, y = its foot. */
    sprite(/** @type {any} */ q) {
      const s = f / q.z, w = Math.max(1, Math.round(q.w * s)), h = Math.max(1, Math.round(q.h * s)), pb = new PixelBuf(w, h);
      pb.brush({ z: 0.42, occ: 0, emis: 0 });
      q.paint(pb, w, h, s);
      face([q.x - w / s / 2, q.y ?? 0, q.z], [1, 0, 0], [0, 1, 0], w / s, h / s, { spr: { pb, w, h, s }, n: [0, 0, -1], mat: 'black', both: true, cut: true, keep: q.keep, tone: q.tone, lamp: q.lamp });
      return space;
    },
    /** A flat thing with holes in it: a rail, a fence, a net, bars. from, to [X, Z]; kind of the openings. */
    fence(/** @type {any} */ q) {
      const a = q.from, b = q.to, L = Math.hypot(b[0] - a[0], b[1] - a[1]), h = q.h ?? 1, e = /** @type {V3} */ ([(b[0] - a[0]) / L, 0, (b[1] - a[1]) / L]), every = q.every ?? 1.6, t = q.t ?? 0.05, kind = q.kind ?? 'rail';
      const T = (/** @type {number} */ v) => Math.max(t, 0.6 / v);
      const cut = kind === 'bars' ? (/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ p) => u % every < T(p) * 1.2 || v > h - T(p) * 1.5 || Math.abs(v - h * 0.1) < T(p) * 0.7
        : kind === 'picket' ? (/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ p) => (u % 0.24 < 0.15 && v < h - Math.abs((u % 0.24) - 0.075) * 1.2 && p * 0.24 > 2.6) || Math.abs(v - h * 0.72) < T(p) || Math.abs(v - h * 0.25) < T(p)
          : kind === 'mesh' ? (/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ p) => u % every < T(p) || v > h - T(p) * 1.2 || (p > 14 && (Math.floor((u + v) * p) % 5 === 0 || Math.floor((u - v + 90) * p) % 5 === 0))
            : (/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ p) => u % every < T(p) * 1.4 || v > h - T(p) * 1.6 || Math.abs(v - h * 0.52) < T(p) * 0.8;
      face([a[0], q.y ?? 0, a[1]], e, [0, 1, 0], L, h, { mat: q.mat ?? 'ironLight', both: true, n: unit([e[2], 0, -e[0]]), cut, seed: q.seed, tone: q.tone, shadow: false });
      return space;
    },
    /** A wire that hangs between two points [X, Y, Z]: always a whole px, at any angle. */
    wire(/** @type {any} */ q) {
      const a = q.from, b = q.to, U = Math.hypot(b[0] - a[0], b[2] - a[2]), e = /** @type {V3} */ ([(b[0] - a[0]) / U, 0, (b[2] - a[2]) / U]), sag = q.sag ?? U * 0.04, lo = Math.min(a[1], b[1]) - sag - 0.2, hi = Math.max(a[1], b[1]) + 0.2, run = 1 / Math.max(0.12, Math.abs(e[0]));
      face([a[0], lo, a[2]], e, [0, 1, 0], U, hi - lo, { mat: q.mat ?? 'black', both: true, n: unit([e[2], 0, -e[0]]), shadow: false, cut: (/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ p) => { const t = u / U, y = a[1] + (b[1] - a[1]) * t - sag * 4 * t * (1 - t) - lo, sl = Math.abs((b[1] - a[1]) / U - sag * 4 * (1 - 2 * t) / U); return Math.abs(v - y) < (0.5 + 0.5 * sl * run) / p; } });
      return space;
    },
    /** the ramps everything in this place is painted with: for a palette built from ramps */
    ramps() { const out = new Set([RAMPS.GLOW, RAMPS.SALT, RAMPS.IRON]); for (const s of surfs) { out.add(s.m.R); if (s.m.O) out.add(s.m.O.R); if (s.m.D) out.add(s.m.D.R); if (s.m.q?.glow) out.add(s.m.G); for (const d of s.decals ?? []) if (d.mat) out.add(matOf(d.mat).R); } if (sky) out.add(sky.ramp); return [...out]; },
    /**
     * A lamp: baked light with shadows, the same lamp on people, its fixture, its streak in a wet floor.
     * kind: bulb (all round, less upward) · down (a cone) · tube (a line along X or Z: len, along) · pane (a lit opening: dir) · sun (dir: where it goes)
     */
    lamp(/** @type {any} */ q) {
      const kind = q.kind ?? 'bulb', l = { k: 1, r: 9, angle: 56, len: 1.4, along: 'x', dir: null, ...q, kind, rgb: lightColor(q.color, mood.lamp ?? 'lamp'), group: q.group ?? (q.flicker && q.flicker !== 'none' ? `~${lamps.length}` : null), i: lamps.length };
      if (kind !== 'sun' && ![l.x, l.y, l.z].every(Number.isFinite)) throw new Error('scene3d: a lamp needs x, y, z in metres');
      if (kind === 'sun') l.dir = unit(l.dir ?? [0.45, -0.75, 0.48]);
      const top = Math.max(...l.rgb); l.rgb = l.rgb.map((/** @type {number} */ v) => { const k = v / top; return kind === 'sun' || (kind === 'pane' && l.rgb[2] === top) ? k + (1 - k) * 0.68 : k; });
      lamps.push(l); dirty = true; lastKey = '';
      if (kind !== 'sun' && kind !== 'pane' && q.fixture !== false) fixture(l, q.fixture ?? kind);
      return space;
    },
    /** The sky of an outdoor place. stars: share of cells · clouds 0..1 · moon [x, y] in shares of the frame, or false · glow: light over the horizon */
    sky(/** @type {any} */ q = {}) {
      const ramp = q.ramp ?? mood.skyRamp ?? GRADES.night.skyRamp;
      sky = { ramp, stars: q.stars ?? (mood.day ? 0 : 0.012), clouds: q.clouds ?? 0.45, moon: q.moon ?? null, glow: q.glow ?? 0, moonR: q.moonR ?? 9 };
      skyV.fill(NaN); lastKey = '';
      return space;
    },
    /** A far edge of the land: hills, forest or a city of blocks, as a flat piece at distance z. */
    ridge(/** @type {any} */ q) {
      const kind = q.kind ?? 'hills', z = q.z, h = q.h ?? 8, [x0, x1] = space.span(z, 4), s = (q.seed ?? 3) + seed * 7, px = f / z;
      const H1 = (/** @type {number} */ u) => {
        if (kind === 'city') { const w = h * (0.28 + 0.1 * h1(s)), i = Math.floor(u / w), k = h2(i, 1, s), c = u / w - i; return h * (0.35 + 0.65 * k) * (c < 0.1 * h1(i + s) ? 0.3 : 1) + (k > 0.86 && Math.abs(c - 0.5) < 0.06 ? h * 0.2 : 0); }
        const base = h * (0.45 + 0.35 * noise(u / h * 0.28, 0, s) + 0.2 * noise(u / h * 0.9, 0, s + 1));
        if (kind === 'forest') { const w = Math.max(h * 0.16, 5 / px), i = Math.floor(u / w), c = Math.abs(u / w - i - 0.5) * 2, k = 0.7 + 0.5 * h2(i, 2, s); return base * 0.62 + h * 0.4 * k * (1 - c); }
        return base + h * 0.05 * noise(u / h * 5, 0, s + 2);
      };
      const spur = kind !== 'hills' ? null : (/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ U, /** @type {number} */ V, /** @type {number} */ pu) => {
        // spurs that run down slantwise from the edge: a lit flank, a dark one, in whole clusters
        const B = matOf(mat), dt = top[clamp(Math.floor(u * px), 0, n - 1)] - v, x = Math.floor(u * pu / 3) * 3 / pu, y = Math.floor(dt * pu / 2) * 2 / pu, e = noise((x + y * 1.1) / (h * 0.3), y / (h * 1.3), s + 5) * 0.72 + noise((x - y * 0.6) / (h * 0.12), y / (h * 0.5), s + 6) * 0.28;
        TX.joint = 0; TX.glow = 0; gCell = 1; gRamp = B.R; TX.seed = 0.5; TX.tone = B.tone + (h < 6 ? 0.35 : 0.9) * (e > 0.56 ? 1 : e < 0.4 ? -1 : 0) + (dt < 1.2 / pu ? 0.8 : 0) - clamp(dt / h, 0, 1) * 0.5;
      };
      const mat = q.mat ?? (kind === 'city' ? { ...MATERIALS.tower, lit: q.lit ?? 0.3 } : kind === 'forest' ? { k: 'rough', ramp: 'FOLIAGE', tone: 1.6, cw: h * 0.2, ch: h * 0.2, vary: 1.4, marks: 0.05 } : { k: 'rough', ramp: 'SLATE', tone: 2.4, cw: h * 0.5, ch: h * 0.2, vary: 1.6, marks: 0.02 });
      // (its height is worked out once per dot of its own width)
      const n = Math.ceil((x1 - x0) * px) + 2, top = Float32Array.from({ length: n }, (_, i) => Math.round(H1(i / px) * px / 2) * 2 / px);
      face([x0, q.y ?? 0, z], [1, 0, 0], [0, 1, 0], x1 - x0, h * 1.7, { mat, both: true, n: [0, 0, -1], far: true, shadow: false, paint: spur, cut: (/** @type {number} */ u, /** @type {number} */ v) => v < top[Math.min(n - 1, Math.max(0, Math.floor(u * px)))] });
      return space;
    },
    /** Dim or raise the lamps of a group (0..1). Set it every frame from t. */
    level(/** @type {string} */ group, /** @type {number} */ k) { level.set(group, Math.round(clamp(k, 0, 2) * 8) / 8); },
    /** Someone stands here: a dark touch under the feet and the shadow the nearest lamps throw over the floor. Call it per person before render(). */
    stand(/** @type {number} */ X, /** @type {number} */ Z, w = 0.5, h = PERSON) { if (Number.isFinite(X + Z)) stands.push({ X: Math.round(X * ppm) / ppm, Z, w, h }); },

    face, bake, attach, render, lights, reflect, colors,
    /** faces, lamps, ms of the last bake */
    stats: { faces: 0, lamps: 0, bakeMs: 0 },
  };

  function flat(/** @type {any} */ q, /** @type {number} */ up) {
    const P = q.poly ?? [[q.x0, q.z0], [q.x1, q.z0], [q.x1, q.z1], [q.x0, q.z1]], xs = P.map((/** @type {number[]} */ p) => p[0]), zs = P.map((/** @type {number[]} */ p) => p[1]), x0 = Math.min(...xs), z0 = Math.min(...zs), y = q.y ?? 0;
    return face([x0, y, z0], [1, 0, 0], [0, 0, 1], Math.max(...xs) - x0, Math.max(...zs) - z0, { ...q, n: [0, up, 0], poly: P.map((/** @type {number[]} */ p) => [p[0] - x0, p[1] - z0]), tu: x0, tv: z0, seed: q.seed ?? seed + 3 });
  }
  /** a lit pane seen from outside or inside: a blind, a shelf, a shape */
  function paintPane(/** @type {any} */ lit, /** @type {number} */ glow) {
    const G = typeof lit === 'string' ? /** @type {any} */ (RAMPS)[lit] : RAMPS.GLOW, n = G.length - 1;
    return (/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ U, /** @type {number} */ V) => { gRamp = G; TX.glow = glow; TX.joint = 0; gCell = 1; TX.tone = v / V > 0.72 ? n - 2 : v / V < 0.16 && h1(Math.floor(u * 5)) > 0.5 ? 0 : n - 1; if (TX.tone === 0) TX.glow = 0.3; };
  }
  function fixture(/** @type {any} */ l, /** @type {string} */ kind) {
    const C = l.rgb, warm = C[0] > C[2] * 1.15, G = C[1] < 0.5 && C[0] > 0.9 ? RAMPS.RED : warm ? RAMPS.GLOW : RAMPS.SALT, hi = G[G.length - 1], mid = G[G.length - 2], I = RAMPS.IRON;
    l.mark = true;
    if (kind === 'tube') {
      const w = l.along === 'z' ? 0.14 : l.len, d = l.along === 'z' ? l.len : 0.14;
      space.box({ x: l.x, y: l.y + 0.05, z: l.z, w: w + 0.1, h: 0.08, d: d + 0.1, mat: 'ironLight', shadow: false });
      const L = { mat: 'paper', shadow: false, lamp: l, paint: () => { gRamp = G; TX.tone = G.length - 1; TX.glow = 1.5; gCell = 1; TX.joint = 0; } };
      face([l.x - w / 2, l.y, l.z - d / 2], [1, 0, 0], [0, 0, 1], w, d, { ...L, n: [0, -1, 0] });
      face([l.x - w / 2, l.y, l.z - d / 2], [1, 0, 0], [0, 1, 0], w, 0.07, { ...L, n: [0, 0, -1] });
      return;
    }
    const cord = kind === 'bulb' ? l.cord ?? 0.9 : 0, w = kind === 'street' ? 0.5 : 0.46, h = 0.3 + cord;
    space.sprite({ x: l.x, y: l.y - 0.08, z: l.z - 0.01, w, h, lamp: l, paint(/** @type {any} */ pb, /** @type {number} */ W1, /** @type {number} */ H1, /** @type {number} */ s) {
      const c = W1 >> 1, by = H1 - Math.max(2, Math.round(0.1 * s));
      if (cord) pb.vline(c, 0, by - Math.round(0.16 * s), I[1]);
      const sh = Math.max(1, Math.round(0.16 * s));
      for (let i = 0; i < sh; i++) { const hw = Math.round((W1 / 2 - 0.5) * (0.35 + 0.65 * (i + 1) / sh)); pb.hline(c - hw, c + hw, by - sh + i, i === 0 ? I[4] : I[3]); }
      pb.brush({ emis: 150 });
      const hw = Math.max(0, Math.round(W1 * 0.26));
      for (let y = by; y < H1; y++) pb.hline(c - hw + (y - by), c + hw - (y - by), y, y === by ? hi : mid);
      if (hw === 0) pb.put(c, by, hi);
    } });
  }

  // ---- light, baked once per face ------------------------------------------------------------------------------------
  /** the groups of lamps, by number, and how bright each is now */
  /** @type {string[]} */ let groups = [];
  let glev = new Float64Array(1), glevAt = 1;
  function bakeLight() {
    const occ = surfs.filter((s) => s.shadow).map((s) => {
      const lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity];
      for (const [u, v] of [[0, 0], [s.U, 0], [0, s.V], [s.U, s.V]]) for (let i = 0; i < 3; i++) { const c = s.p0[i] + s.eu[i] * u + s.ev[i] * v; lo[i] = Math.min(lo[i], c - 1e-3); hi[i] = Math.max(hi[i], c + 1e-3); }
      return { s, px: s.p0[0], py: s.p0[1], pz: s.p0[2], nx: s.n[0], ny: s.n[1], nz: s.n[2], ux: s.eu[0], uy: s.eu[1], uz: s.eu[2], vx: s.ev[0], vy: s.ev[1], vz: s.ev[2], U: s.U, V: s.V, lo, hi, d: dot(s.n, s.p0), poly: s.poly.length !== 4 || s.poly[0][0] !== 0 || s.poly[0][1] !== 0 || s.poly[2][0] !== s.U ? s.poly : null };
    });
    /** does something stand between P and P + d (0..1)? What was hit last is asked first: the next dot is mostly in the same shadow */
    const blocked = (/** @type {number} */ px, /** @type {number} */ py, /** @type {number} */ pz, /** @type {number} */ dx, /** @type {number} */ dy, /** @type {number} */ dz, /** @type {any[]} */ list, /** @type {number} */ n) => {
      for (let i = 0; i < n; i++) {
        const q = list[i], den = q.nx * dx + q.ny * dy + q.nz * dz;
        if (den > -1e-5 && den < 1e-5) continue;
        const t = (q.d - q.nx * px - q.ny * py - q.nz * pz) / den;
        if (t < 0.004 || t > 0.985) continue;
        const x = px + dx * t - q.px, y = py + dy * t - q.py, z = pz + dz * t - q.pz, u = x * q.ux + y * q.uy + z * q.uz;
        if (u < 0 || u > q.U) continue;
        const v = x * q.vx + y * q.vy + z * q.vz;
        if (v < 0 || v > q.V) continue;
        if (q.poly && !inside(q.poly, u, v)) continue;
        if (i) { list[i] = list[0]; list[0] = q; }
        return true;
      }
      return false;
    };
    // the faces in a tree of boxes: halves of halves along the longest side
    /** @type {(list: any[]) => any} */ const tree = (list) => {
      const lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity];
      for (const q of list) for (let k = 0; k < 3; k++) { lo[k] = Math.min(lo[k], q.lo[k]); hi[k] = Math.max(hi[k], q.hi[k]); }
      if (list.length <= 4) return { lo, hi, list, a: null, b: null };
      const mid = [0, 1, 2].map((k) => list.reduce((v, q) => v + q.lo[k] + q.hi[k], 0) / list.length), dev = [0, 1, 2].map((k) => list.reduce((v, q) => v + Math.abs(q.lo[k] + q.hi[k] - mid[k]), 0)), k = dev[0] >= dev[1] && dev[0] >= dev[2] ? 0 : dev[1] >= dev[2] ? 1 : 2;
      const A = list.filter((q) => q.lo[k] + q.hi[k] < mid[k]), B = list.filter((q) => q.lo[k] + q.hi[k] >= mid[k]);
      return A.length && B.length ? { lo, hi, list: null, a: tree(A), b: tree(B) } : { lo, hi, list, a: null, b: null };
    };
    const root = tree(occ);
    /** does a box miss everything between box a and box b? */
    const misses = (/** @type {number[]} */ lo, /** @type {number[]} */ hi, /** @type {number[]} */ a0, /** @type {number[]} */ a1, /** @type {number[]} */ b0, /** @type {number[]} */ b1) => {
      for (let k = 0; k < 3; k++) if (hi[k] < Math.min(a0[k], b0[k]) || lo[k] > Math.max(a1[k], b1[k])) return true;
      // (seen along each axis: it lies beside the strip from the one to the other)
      for (let i1 = 0; i1 < 3; i1++) {
        const i2 = (i1 + 1) % 3, ax = (a0[i1] + a1[i1]) / 2, ay = (a0[i2] + a1[i2]) / 2, dx = Math.abs((b0[i1] + b1[i1]) / 2 - ax), dy = Math.abs((b0[i2] + b1[i2]) / 2 - ay), sx = (b0[i1] + b1[i1]) / 2 - ax, sy = (b0[i2] + b1[i2]) / 2 - ay;
        const room = Math.max(dy * (a1[i1] - a0[i1]) + dx * (a1[i2] - a0[i2]), dy * (b1[i1] - b0[i1]) + dx * (b1[i2] - b0[i2])) / 2;
        if (Math.abs(sy * ((lo[i1] + hi[i1]) / 2 - ax) - sx * ((lo[i2] + hi[i2]) / 2 - ay)) > (dy * (hi[i1] - lo[i1]) + dx * (hi[i2] - lo[i2])) / 2 + room + 1e-3) return true;
      }
      return false;
    };
    const stack = /** @type {any[]} */ ([]);
    /**
     * What can stand between a tile of dots (box a) and where its rays end (box b): it touches the strip from the one to the other, and something of them lies on
     * either side of its plane. Written into `to`. @param {any[]} to @param {number[]} a0 @param {number[]} a1 @param {number[]} b0 @param {number[]} b1 @param {any} self
     */
    const between = (to, a0, a1, b0, b1, self) => {
      let n = 0; stack.length = 0; stack.push(root);
      while (stack.length) {
        const t = stack.pop();
        if (misses(t.lo, t.hi, a0, a1, b0, b1)) continue;
        if (!t.list) { stack.push(t.a, t.b); continue; }
        for (const q of t.list) {
          if (q.s === self) continue;
          let lo = Infinity, hi = -Infinity;
          for (let k = 0; k < 2; k++) {
            const p = k ? b0 : a0, r = k ? b1 : a1, m = (q.nx * (p[0] + r[0]) + q.ny * (p[1] + r[1]) + q.nz * (p[2] + r[2])) / 2, e = (Math.abs(q.nx) * (r[0] - p[0]) + Math.abs(q.ny) * (r[1] - p[1]) + Math.abs(q.nz) * (r[2] - p[2])) / 2;
            if (m - e < lo) lo = m - e; if (m + e > hi) hi = m + e;
          }
          if (q.d < lo - 1e-3 || q.d > hi + 1e-3 || misses(q.lo, q.hi, a0, a1, b0, b1)) continue;
          to[n++] = q;
        }
      }
      return n;
    };
    groups = [...new Set(lamps.map((l) => l.group).filter(Boolean))]; glev = new Float64Array(groups.length + 1).fill(1); huesOf();
    const spot = lamps.map((l) => { const h = l.kind === 'tube' ? l.len / 2 : 0, x = l.along === 'z' ? 0 : h, z = l.along === 'z' ? h : 0; return l.kind === 'sun' ? null : { lo: [l.x - x, l.y, l.z - z], hi: [l.x + x, l.y, l.z + z] }; });
    const DIRS = [[0.62, 0], [-0.31, 0.54], [-0.31, -0.54], [0.2, 0.9], [0.2, -0.9], [-0.9, 0.1]], TILE = 10, close = /** @type {any[]} */ ([]), lists = lamps.map(() => /** @type {any[]} */ ([])), counts = new Int32Array(lamps.length);
    for (const s of surfs) {
      s.grp = s.lamp?.group ? groups.indexOf(s.lamp.group) : -1;
      const nearZ = Math.max(Math.min(...s.poly.map((/** @type {number[]} */ p) => s.p0[2] + s.eu[2] * p[0] + s.ev[2] * p[1])), lane * 0.4), one = s.far || s.spr;
      let c = Math.max(0.24, 3.2 / (f / nearZ));
      while ((s.U / c + 2) * (s.V / c + 2) > 26000) c *= 1.25;
      const lw = one ? 2 : Math.max(2, Math.min(400, Math.ceil(s.U / c) + 1)), lh = one ? (s.spr ? 4 : 2) : Math.max(2, Math.min(400, Math.ceil(s.V / c) + 1));
      s.lw = lw; s.lh = lh; s.lm = new Float32Array(lw * lh * 3); s.lg = null; s.mix = null; s.mixAt = -1; s.had = null;
      const n = s.n, cen = [0, 1, 2].map((i) => s.p0[i] + s.eu[i] * s.U / 2 + s.ev[i] * s.V / 2), rad = Math.hypot(s.U, s.V) / 2, wrap = s.spr || s.cut ? 0.7 : 0.16;
      const mine = lamps.filter((l) => l.kind === 'sun' || Math.hypot(cen[0] - l.x, cen[1] - l.y, cen[2] - l.z) < l.r + rad);
      const hemi = n[1] > 0.8 ? 1.15 : n[1] < -0.8 ? 0.62 : 1 - 0.18 * Math.abs(n[0]), side = Math.abs(n[0]) > 0.5 ? n[0] : 0;
      for (let g = 0; g < groups.length; g++) if (mine.some((l) => l.group === groups[g])) (s.lg ??= []).push({ g, M: new Float32Array(lw * lh * 3) });
      const into = mine.map((l) => (l.group ? s.lg.find((/** @type {any} */ q) => groups[q.g] === l.group).M : s.lm));
      const at = (/** @type {number} */ i, /** @type {number} */ j, /** @type {number[]} */ out) => { const u = clamp((i / (lw - 1)) * s.U, 0.02, s.U - 0.02), v = clamp((j / (lh - 1)) * s.V, 0.02, s.V - 0.02); for (let k = 0; k < 3; k++) out[k] = s.p0[k] + s.eu[k] * u + s.ev[k] * v + n[k] * 0.02; return out; };
      const P = [0, 0, 0], a0 = [0, 0, 0], a1 = [0, 0, 0], b0 = [0, 0, 0], b1 = [0, 0, 0];
      for (let j0 = 0; j0 < lh; j0 += TILE) for (let i0 = 0; i0 < lw; i0 += TILE) {
        const j1 = Math.min(lh, j0 + TILE), i1 = Math.min(lw, i0 + TILE);
        // the box round this tile, and who can throw a shadow into it
        a0.fill(Infinity); a1.fill(-Infinity);
        for (const [i, j] of [[i0, j0], [i1 - 1, j0], [i0, j1 - 1], [i1 - 1, j1 - 1]]) { at(i, j, P); for (let k = 0; k < 3; k++) { a0[k] = Math.min(a0[k], P[k]); a1[k] = Math.max(a1[k], P[k]); } }
        let nc = 0;
        if (!one) { for (let k = 0; k < 3; k++) { b0[k] = a0[k] - 1.3; b1[k] = a1[k] + 1.3; } nc = between(close, b0, b1, b0, b1, s); counts.fill(-1); }
        for (let j = j0; j < j1; j++) for (let i = i0; i < i1; i++) {
          at(i, j, P);
          const px = P[0], py = P[1], pz = P[2], o = (j * lw + i) * 3;
          // contact: how much of what is near is shut off
          let ao = 1;
          if (nc) {
            let hit = 0;
            for (const q of DIRS) { const a = q[0] * 0.95, b = q[1] * 0.95; if (blocked(px, py, pz, s.eu[0] * a + s.ev[0] * b + n[0] * 0.35, s.eu[1] * a + s.ev[1] * b + n[1] * 0.35, s.eu[2] * a + s.ev[2] * b + n[2] * 0.35, close, nc)) hit++; }
            ao = 1 - 0.13 * hit;
          }
          const key = hemi * ao * (1 + side * 0.14);
          for (let k = 0; k < 3; k++) s.lm[o + k] = fill[k] * key;
          for (let m = 0; m < mine.length; m++) {
            const l = mine[m], T = into[m];
            let dx = 0, dy = 0, dz = 0, A = 0;
            if (l.kind === 'sun') {
              dx = -l.dir[0] * 60; dy = -l.dir[1] * 60; dz = -l.dir[2] * 60;
              A = l.k * clamp((n[0] * dx + n[1] * dy + n[2] * dz) / 60 + (s.spr || s.cut ? 0.5 : 0), 0, 1);
            } else {
              dx = l.x - px; dy = l.y - py; dz = l.z - pz;
              if (l.kind === 'tube') { const h = l.len / 2; if (l.along === 'z') { const t = clamp(-dz, -h, h); dz += t; } else { const t = clamp(-dx, -h, h); dx += t; } }
              const D = Math.hypot(dx, dy, dz) || 1e-3;
              if (D >= l.r) continue;
              const fall = 1 - (D / l.r) * (D / l.r), att = (fall * fall) / (1 + (D * D) / (l.r * l.r * 0.07));
              let cone = 1;
              if (l.kind === 'down') { const c0 = dy / D, e = Math.cos((l.angle * Math.PI) / 180); cone = clamp((c0 - e) / 0.16, 0, 1) * 0.92 + 0.08; } else if (l.kind === 'pane') cone = Math.max(0, -(dx * l.dir[0] + dy * l.dir[1] + dz * l.dir[2]) / D); else if (l.kind === 'bulb' && l.fixture !== false) cone = 0.07 + 0.93 * clamp((dy / D) * 2 + 0.9, 0, 1); else if (l.kind === 'tube') cone = 0.45 + 0.55 * clamp(dy / D + 0.55, 0, 1); else if (dy < 0) cone = clamp(1 + dy / D * 0.85, 0.15, 1);
              const ndl = (n[0] * dx + n[1] * dy + n[2] * dz) / D;
              A = l.k * 2.6 * att * cone * clamp((ndl + wrap) / (1 + wrap), 0, 1);
              // what the room gives back of it
              const back = l.k * 0.16 * fall * fall * ao;
              for (let k = 0; k < 3; k++) T[o + k] += l.rgb[k] * back * (D < l.r * 0.7 || !outdoor ? 1 : 0.5);
            }
            if (A < 0.004) continue;
            if (!one && l.shadow !== false) {
              if (counts[l.i] < 0) {
                const e = spot[l.i];
                if (e) counts[l.i] = between(lists[l.i], a0, a1, e.lo, e.hi, s);
                else { for (let k = 0; k < 3; k++) { b0[k] = a0[k] - l.dir[k] * 60; b1[k] = a1[k] - l.dir[k] * 60; } counts[l.i] = between(lists[l.i], a0, a1, b0, b1, s); }
              }
              if (counts[l.i] && blocked(px, py, pz, dx, dy, dz, lists[l.i], counts[l.i])) continue;
            }
            const w = A * (0.5 + 0.5 * ao);
            for (let k = 0; k < 3; k++) T[o + k] += l.rgb[k] * w;
          }
        }
      }
      // what the raster asks for
      const Q = new Float64Array(s.poly.length * 3); let r = 0;
      s.poly.forEach((/** @type {number[]} */ p, /** @type {number} */ i) => { for (let k = 0; k < 3; k++) Q[i * 3 + k] = s.p0[k] + s.eu[k] * p[0] + s.ev[k] * p[1]; });
      for (let i = 0; i < Q.length; i += 3) r = Math.max(r, Math.hypot(Q[i] - cen[0], Q[i + 1] - cen[1], Q[i + 2] - cen[2]));
      s.P3 = Q; s.cx = cen[0]; s.cy = cen[1]; s.cz = cen[2]; s.cr = r + 1e-3;
      if (Q.length / 3 + 8 > VX.length) { VX = new Float64Array(Q.length); VY = new Float64Array(Q.length); VZ = new Float64Array(Q.length); SX = new Float64Array(Q.length); SY = new Float64Array(Q.length); }
    }
  }
  let VX = new Float64Array(32), VY = new Float64Array(32), VZ = new Float64Array(32), SX = new Float64Array(32), SY = new Float64Array(32);
  const inside = (/** @type {number[][]} */ P, /** @type {number} */ u, /** @type {number} */ v) => {
    let pos = false, neg = false;
    for (let i = 0, j = P.length - 1; i < P.length; j = i++) { const c = (P[i][0] - P[j][0]) * (v - P[j][1]) - (P[i][1] - P[j][1]) * (u - P[j][0]); if (c > 1e-6) pos = true; else if (c < -1e-6) neg = true; if (pos && neg) return false; }
    return true;
  };

  // ---- the projector ---------------------------------------------------------------------------------------------------
  /** everything that faces the camera into iz, id; mir = -1: the picture a level floor shows upside down */
  function raster(/** @type {Float32Array} */ izb, /** @type {Int16Array} */ idb, /** @type {number} */ cx, /** @type {number} */ eye, /** @type {1 | -1} */ mir) {
    izb.fill(0); idb.fill(-1);
    const Oy = mir > 0 ? eye : -eye, ox = W / 2, sg = mir > 0 ? -1 : 1, y0 = mir > 0 ? 0 : Math.max(0, hy), wide = Math.hypot(f, ox), half = ox + 1;
    for (let i = 0; i < surfs.length; i++) {
      const s = surfs[i], p = s.p0, n = s.n, k = n[0] * (p[0] - cx) + n[1] * (p[1] - Oy) + n[2] * p[2];
      s.k = k;
      if (mir < 0 && p[1] < 0.015 && s.flat) continue;
      if ((k > -1e-5 && k < 1e-5) || (s.cull && k >= 0)) continue;
      // (what is beside the picture or behind the lens as a whole)
      const sx = s.cx - cx;
      if (s.cz + s.cr <= near || (sx < 0 ? -sx : sx) * f > half * s.cz + s.cr * (wide + 1)) continue;
      // the part before the lens
      const Q = s.P3, m = Q.length / 3;
      let nv = 0;
      if (s.cz - s.cr > near) { for (let a = 0, o = 0; a < m; a++, o += 3) { VX[a] = Q[o] - cx; VY[a] = Q[o + 1] - Oy; VZ[a] = Q[o + 2]; } nv = m; } else {
        for (let a = 0, o = 0; a < m; a++, o += 3) {
          const e = a + 1 < m ? o + 3 : 0, az = Q[o + 2], bz = Q[e + 2], ia = az > near, ib = bz > near;
          if (ia) { VX[nv] = Q[o] - cx; VY[nv] = Q[o + 1] - Oy; VZ[nv++] = az; }
          if (ia !== ib) { const t = (near - az) / (bz - az); VX[nv] = Q[o] + (Q[e] - Q[o]) * t - cx; VY[nv] = Q[o + 1] + (Q[e + 1] - Q[o + 1]) * t - Oy; VZ[nv++] = near; }
        }
      }
      if (nv < 3) continue;
      let lo = Infinity, hi = -Infinity, le = Infinity, ri = -Infinity;
      for (let a = 0; a < nv; a++) { const x = ox + (VX[a] * f) / VZ[a], y = hy + (sg * VY[a] * f) / VZ[a]; SX[a] = x; SY[a] = y; if (y < lo) lo = y; if (y > hi) hi = y; if (x < le) le = x; if (x > ri) ri = x; }
      if (ri <= 0 || le >= W || hi <= y0 || lo >= H) continue;
      // 1/Z = a x + b y + c on the picture
      const a = n[0] / f / k, b = (sg * n[1]) / f / k, c = (n[2] - (n[0] * (ox - 0.5)) / f - (sg * n[1] * (hy - 0.5)) / f) / k;
      s.a = a; s.b = b; s.c = c;
      const d0 = cx - p[0], d1 = Oy - p[1], d2 = -p[2], eu = s.eu, ev = s.ev;
      s.u0 = d0 * eu[0] + d1 * eu[1] + d2 * eu[2]; s.v0 = d0 * ev[0] + d1 * ev[1] + d2 * ev[2];
      const Y0 = Math.max(y0, Math.ceil(lo - 0.5)), Y1 = Math.min(H - 1, Math.ceil(hi - 0.5) - 1), cut = s.cut, pic = s.spr, flat2 = pic && a === 0 && eu[0] === 1 && ev[1] === 1;
      for (let y = Y0; y <= Y1; y++) {
        const sy = y + 0.5;
        let xl = Infinity, xr = -Infinity;
        for (let e = 0, j = nv - 1; e < nv; j = e++) {
          const ay = SY[j], by = SY[e];
          if ((ay <= sy) === (by <= sy)) continue;
          const x = SX[j] + ((SX[e] - SX[j]) * (sy - ay)) / (by - ay);
          if (x < xl) xl = x; if (x > xr) xr = x;
        }
        const X0 = Math.max(0, Math.ceil(xl - 0.5)), X1 = Math.min(W - 1, Math.ceil(xr - 0.5) - 1);
        let w = a * X0 + b * y + c, q = y * W + X0;
        if (flat2) {
          // a picture that faces the camera: one row of it
          const Z = 1 / w, ty = pic.h - 1 - Math.floor((s.v0 + Z * ((sg * (sy - hy)) / f)) * pic.s + 1e-3);
          if (ty < 0 || ty >= pic.h) continue;
          const aux = pic.pb.aux, row = ty * pic.w, pw = pic.w, ps = pic.s, u0 = s.u0;
          for (let x = X0; x <= X1; x++, q++) {
            if (w <= izb[q]) continue;
            const tx = Math.floor((u0 + Z * ((x + 0.5 - ox) / f)) * ps + 1e-3);
            if (tx < 0 || tx >= pw || aux[(row + tx) * 4] === 0) continue;
            izb[q] = w; idb[q] = i;
          }
          continue;
        }
        if (!cut) { for (let x = X0; x <= X1; x++, q++, w += a) if (w > izb[q]) { izb[q] = w; idb[q] = i; } continue; }
        for (let x = X0; x <= X1; x++, q++, w += a) {
          if (w <= izb[q]) continue;
          const Z = 1 / w, rx = (x + 0.5 - ox) / f, ry = (sg * (sy - hy)) / f;
          const u = s.u0 + Z * (rx * eu[0] + ry * eu[1] + eu[2]), v = s.v0 + Z * (rx * ev[0] + ry * ev[1] + ev[2]);
          if (pic) { const tx = Math.floor(u * pic.s + 1e-3), ty = pic.h - 1 - Math.floor(v * pic.s + 1e-3); if (tx < 0 || ty < 0 || tx >= pic.w || ty >= pic.h || pic.pb.aux[(ty * pic.w + tx) * 4] === 0) continue; } else if (!cut(u, v, f * w)) continue;
          izb[q] = w; idb[q] = i;
        }
      }
    }
  }

  // ---- one dot -----------------------------------------------------------------------------------------------------------
  const LT = { r: 0.5, g: 0.5, b: 0.5 };
  /** the light of a face with its lamps as bright as they are now, and how lit it is when all of them burn: four numbers a texel, made again when a lamp of its own changed */
  function mixOf(/** @type {any} */ s) {
    const n = s.lw * s.lh, L = s.lg ?? [], X = s.mix ??= new Float32Array(n * 4), had = s.had; let same = had !== null;
    s.mixAt = glevAt;
    if (had) for (let g = 0; g < L.length; g++) if (had[g] !== glev[L[g].g]) same = false;
    if (same) return X;
    s.had = Float64Array.from(L, (/** @type {any} */ q) => glev[q.g]);
    for (let i = 0, a = 0, b = 0; i < n; i++, a += 3, b += 4) { X[b] = s.lm[a]; X[b + 1] = s.lm[a + 1]; X[b + 2] = s.lm[a + 2]; X[b + 3] = Math.max(s.lm[a], s.lm[a + 1], s.lm[a + 2]); }
    for (let g = 0; g < L.length; g++) { const M = L[g].M, k = s.had[g]; for (let i = 0, a = 0, b = 0; i < n; i++, a += 3, b += 4) { const r = M[a], e = M[a + 1], h = M[a + 2]; X[b] += k * r; X[b + 1] += k * e; X[b + 2] += k * h; X[b + 3] += r > e ? (r > h ? r : h) : e > h ? e : h; } }
    return X;
  }
  /** baked light at u, v of a face; gLit: how well lit it is when every lamp burns (so the texture stays when one flickers) */
  function lightAt(/** @type {any} */ s, /** @type {number} */ u, /** @type {number} */ v) {
    const M = s.mixAt === glevAt ? s.mix : mixOf(s), lw = s.lw, x = (u <= 0 ? 0 : u >= s.U ? 0.9999 : u / s.U * 0.9999) * (lw - 1), y = (v <= 0 ? 0 : v >= s.V ? 0.9999 : v / s.V * 0.9999) * (s.lh - 1), i = x | 0, j = y | 0, a = x - i, b = y - j, o = (j * lw + i) * 4, d = o + lw * 4;
    const w0 = (1 - a) * (1 - b), w1 = a * (1 - b), w2 = (1 - a) * b, w3 = a * b;
    LT.r = M[o] * w0 + M[o + 4] * w1 + M[d] * w2 + M[d + 4] * w3; LT.g = M[o + 1] * w0 + M[o + 5] * w1 + M[d + 1] * w2 + M[d + 5] * w3; LT.b = M[o + 2] * w0 + M[o + 6] * w1 + M[d + 2] * w2 + M[d + 6] * w3;
    const all = M[o + 3] * w0 + M[o + 7] * w1 + M[d + 3] * w2 + M[d + 7] * w3;
    gLit = all < 0.24 ? 0 : all < 0.62 ? 1 : 2;
  }
  /** the paint of a face at u, v: its texture, then what hangs on it */
  function paintAt(/** @type {any} */ s, /** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ pu, /** @type {number} */ pv) {
    gFlat = false; TX.seed = 0.5;
    if (s.paint) { s.paint(u, v, s.U, s.V, pu, pv); return; }
    gDeep = s.deep;
    texel(s.m, u + s.tu, v + s.tv, pu, pv, s.seed);
    TX.tone += s.tone;
    if (s.glow) TX.glow = Math.max(TX.glow, s.glow);
    if (s.decals) for (const d of s.decals) if (u >= d.u0 && u < d.u1 && v >= d.v0 && v < d.v1) decal(d, u - d.u0, v - d.v0, d.u1 - d.u0, d.v1 - d.v0, pu, pv);
  }
  /** how bright the lamp burns that this glass belongs to */
  const burns = (/** @type {any} */ s) => (s.lamp ? (s.grp >= 0 ? glev[s.grp] : 1) * dimK : 1);

  /** the mirrored world and the streaks of lamps, as light on a wet dot */
  const mR = new Float64Array(3);
  function mirrorAt(/** @type {number} */ x, /** @type {number} */ y) {
    const q = y * W + x, i = id1[q];
    mR[0] = mR[1] = mR[2] = 0;
    if (i < 0) {
      if (sky) { const my = 2 * hy - y; if (my >= 0) { const c = skyAt(x, my, 0, false); mR[0] = S2L[c >> 16] * 0.8; mR[1] = S2L[(c >> 8) & 255] * 0.8; mR[2] = S2L[c & 255] * 0.8; } }
      return;
    }
    const s = surfs[i], Z = 1 / iz1[q], rx = (x + 0.5 - W / 2) / f, ry = (y + 0.5 - hy) / f;
    // (the faces' own numbers hold the mirror pass now: see render)
    const u = s.mu0 + Z * (rx * s.eu[0] + ry * s.eu[1] + s.eu[2]), v = s.mv0 + Z * (rx * s.ev[0] + ry * s.ev[1] + s.ev[2]), fog = hazeAt(Z);
    let e = 0, c = 0;
    if (s.spr) { const P = s.spr, tx = Math.floor(u * P.s + 1e-3), ty = P.h - 1 - Math.floor(v * P.s + 1e-3), o = (clamp(ty, 0, P.h - 1) * P.w + clamp(tx, 0, P.w - 1)) * 4, A = P.pb.albedo; c = (A[o] << 16) | (A[o + 1] << 8) | A[o + 2]; e = P.pb.aux[o + 1] / 63.75; } else {
      // (water shows the wall and its windows, never its bricks)
      if (s.paint || s.decals || s.m.k === 'front') { TX.pu = TX.pv = f / Z; paintAt(s, u, v, f / Z, f / Z); } else { const m = s.m.D && v + s.tv < s.m.dado[0] ? s.m.D : s.m; gRamp = m.R; TX.tone = m.tone + s.tone; TX.glow = s.glow; }
      c = gRamp[clamp(Math.round(TX.tone), 0, gRamp.length - 1)]; e = TX.glow;
    }
    if (s.lamp) e *= burns(s);
    lightAt(s, u, v);
    const r = S2L[c >> 16] * (AMB[0] + LT.r + e), g = S2L[(c >> 8) & 255] * (AMB[1] + LT.g + e), b = S2L[c & 255] * (AMB[2] + LT.b + e);
    const k = fog * (e > 0 ? 0.55 : 1);
    mR[0] = r + (hazeLin[0] - r) * k; mR[1] = g + (hazeLin[1] - g) * k; mR[2] = b + (hazeLin[2] - b) * k;
  }

  /** is most of what lies round a dot of the picture sky? */
  function openAt(/** @type {number} */ x, /** @type {number} */ y) {
    let n = 0;
    for (let j = -4; j <= 4; j += 2) for (let i = -4; i <= 4; i += 2) { const a = x + i, b = y + j; if (a < 0 || b < 0 || a >= W || b >= H || id0[b * W + a] < 0) n++; }
    return n > 19;
  }
  /** the sky at a dot of the frame, 0xRRGGBB */
  function skyAt(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ drift, stars = true, mir = false) {
    const R1 = sky.ramp, n = R1.length, X = x + drift, t = clamp(y / (hy + 2), 0, 1), at = y * skyW + X, mem = X >= 0 && X < skyW && at >= 0 && at < skyV.length;
    // (the clouds are worked out once per dot of the sky and kept: the sky only slides)
    let v = mem ? skyV[at] : NaN;
    if (v !== v) {
      const wob = (noiseAt(0, X / 46, y / 9, seed + 31) - 0.5) * 1.1;
      v = Math.pow(t, 1.35) * (n - 0.6) + wob * 0.55 - 0.3;
      if (sky.clouds > 0) {
        const c = noiseAt(1, X / 92, y / 15, seed + 40) * 0.62 + noiseAt(2, X / 31, y / 7, seed + 41) * 0.38;
        if (c > 1 - sky.clouds * 0.9) v += 0.9 + (c > 1.12 - sky.clouds * 0.9 ? 0.7 : 0);
      }
      if (sky.glow) v += sky.glow * Math.max(0, t - 0.55) * 3;
      if (mem) skyV[at] = v;
    }
    if (stars && sky.moon) {
      const mx = x - sky.moon[0] * W, my = y - sky.moon[1] * H, d = Math.hypot(mx, my), r = sky.moonR;
      // (behind leaves only what is open round it counts: no crumbs of a moon in the holes of a crown)
      if (d < r + 0.5) { if (mir || openAt(Math.round(x), Math.round(y))) return noise(mx / 4 + 9, my / 4, seed + 3) > 0.62 ? 0xb8c2cc : 0xdce2e8; v += 1.1; } else if (d < r * 2.1) v += 1.1; else if (d < r * 3.6) v += 0.5;
    }
    const i = clamp(Math.round(v), 0, n - 1);
    if (stars && sky.stars && i < n - 2) { const k = h2(X, y, seed + 50); if (k < sky.stars * 0.22 * (1 - t)) return k < sky.stars * 0.05 ? RAMPS.RAIN[2] : RAMPS.RAIN[0]; }
    return R1[i];
  }

  // ---- the picture ---------------------------------------------------------------------------------------------------------
  function bake(/** @type {any} */ layerBuf) {
    const t0 = performance.now();
    buf = { albedo: layerBuf.albedo, aux: layerBuf.aux, w: layerBuf.w ?? layerBuf.width, h: layerBuf.h ?? layerBuf.height, mat: layerBuf.needMat ? layerBuf.needMat() : layerBuf.mat };
    plainMat = materialId({ rim: false, cast: false, shafts: false }); nearMat = materialId({ rim: false, cast: false, shafts: false, lamps: 0, key: 0.25 }); laneMat = materialId({ rim: false, cast: false, shafts: false, lamps: 0 }); mirrorMat = materialId({ rim: false, cast: false, shafts: false, reflect: 0.62, receive: 0.8 }); blurMat = materialId({ unlit: true, rim: false, cast: false, shafts: false });
    bakeLight();
    dirty = false; lastKey = '';
    draw(0, 0, 0);
    space.stats = { faces: surfs.length, lamps: lamps.length, bakeMs: Math.round(performance.now() - t0) };
    return space;
  }
  /** after the bake: where the px go @param {any} renderer @param {any} layer the baked layer of that name */
  function attach(renderer, layer) {
    if (!layer) throw new Error('space.attach: no layer: use spaceStack() as cfg.stack, and bake the space into ctx.layers.space');
    R = renderer; LNAME = layer.name ?? 'space';
    buf = { albedo: layer.albedo, aux: layer.aux, w: layer.width ?? layer.w, h: layer.height ?? layer.h, mat: layer.mat };
    lastKey = '';
  }
  function render(/** @type {any} */ r, /** @type {any} */ q) {
    if (dirty) throw new Error('space.render: something was added after space.bake()');
    const cx = Math.round(q.camX ?? 0), cy = Math.round(q.camY ?? 0), t = q.t ?? 0, df = q.defocus ? 1 : 0, dk = Math.round(clamp(q.k ?? 1, 0, 2) * 8) / 8;
    for (const l of lamps) if (l.flicker && l.flicker !== 'none') level.set(l.group, Math.round(flickerAt(l.flicker, t, l.i * 7 + seed) * 6) / 6 * (q.power?.[l.i] ?? 1));
    gTick = Math.floor(t * 6);
    let key = `${cx},${cy},${df},${anim ? gTick : 0},${dk}`;
    for (const [g, k] of level) key += `;${g}${k}`;
    for (const s of stands) key += `/${s.X.toFixed(3)},${s.Z.toFixed(2)}`;
    soft = !!df; dimK = dk;
    if (key !== lastKey || OWNER.get(buf.albedo) !== space) { lastKey = key; OWNER.set(buf.albedo, space); draw(cx, cy, df); (R ?? r).updateLayerRect(LNAME, cx, cy, W, H, false); }
    stands.length = 0;
  }

  /** how much light the place has as a whole (render's k), and a byte under it; what shines by itself (a screen, a window) goes down half as far */
  let dimK = 1, dimHave = NaN;
  const DK = new Uint8Array(256), DG = new Uint8Array(256);
  function draw(/** @type {number} */ cx, /** @type {number} */ cy, /** @type {number} */ df) {
    const CX = (cx + W / 2) / ppm, eye = eye0 - cy / ppm, A = buf.albedo, U8 = buf.aux, M = buf.mat, LW = buf.w, drift = Math.floor(cx * 0.03);
    for (let g = 0; g < groups.length; g++) { const k = Math.max(0, level.get(groups[g]) ?? 1); if (k !== glev[g]) { glev[g] = k; glevAt++; } }
    if (dimHave !== dimK) { dimHave = dimK; for (let i = 0; i < 256; i++) { DK[i] = toByte(S2L[i] * dimK); DG[i] = toByte(S2L[i] * (1 + dimK) / 2); } }
    if (wetAny) { raster(iz1, id1, CX, eye, -1); for (let i = 0; i < surfs.length; i++) { const s = surfs[i]; s.mu0 = s.u0; s.mv0 = s.v0; } }
    raster(iz0, id0, CX, eye, 1);
    const marks = wetAny ? streaksOf(CX, eye) : [], shades = standShades(), row = /** @type {any[]} */ ([]), air1 = (byteOf(hazeLin[0]) << 16) | (byteOf(hazeLin[1]) << 8) | byteOf(hazeLin[2]);
    const A4 = new Uint32Array(A.buffer, A.byteOffset, A.length >> 2), U4 = new Uint32Array(U8.buffer, U8.byteOffset, U8.length >> 2), xs = W / 2;
    /** the face the last dot was of, and its numbers */
    let at = -1, s = surfs[0], su = 0, u1 = 0, u2 = 0, u3 = 0, sv = 0, v1 = 0, v2 = 0, v3 = 0, still = false, sNx = 128, sNy = 128, deep = false, evW = -1, evI = -1, eu = 1, ev = 1, pu = 1, pv = 1;
    let lastW = -1, Z = 1, p = 1, fog = 0, zAt = 0, dim = 1, deepK = 1, overK = 1, overD = 0;
    // pass 1: what each dot is
    for (let y = 0, q = 0; y < H; y++) {
      const wy = y + cy, ry = -(y + 0.5 - hy) / f;
      if (wy < 0 || wy >= buf.h) { q += W; continue; }
      let o = (wy * LW + cx) * 4, prevU = 0, prevS = -1, litS = -1, litU = 0, litV = 0;
      // the streaks that cross this row: [x, half width, strength, rgb]
      row.length = 0;
      for (const m of marks) if (y >= m.y0 && y <= m.y1) { const e = (y - m.y0) / (m.y1 - m.y0); if (h2(y >> 1, m.i, 11) < 0.98 - 0.7 * e) row.push({ x: m.x, w: m.w * (0.5 + h2(y, m.i, 9)), k: m.k * (1 - e * 0.8), rgb: m.rgb }); }
      for (let x = 0; x < W; x++, q++, o += 4) {
        if (x + cx >= LW) { q += W - x; break; }
        const i = id0[q];
        let hex = 0, em = 0, zb = 255, nx = 128, ny = 128, mat = plainMat, ao = 0, own = false;
        if (i < 0) {
          cell[q] = 0;
          hex = sky && y <= hy + 4 ? skyAt(x, y, drift) : air1;
          mat = blurMat;
        } else {
          const w = iz0[q], rx = (x + 0.5 - xs) / f;
          if (i !== at) { at = i; s = surfs[i]; su = s.u0; sv = s.v0; u1 = s.eu[0]; u2 = s.eu[1]; u3 = s.eu[2]; v1 = s.ev[0]; v2 = s.ev[1]; v3 = s.ev[2]; still = s.a === 0 && s.b === 0; sNx = s.nx; sNy = s.ny; deep = s.deep; }
          if (w !== lastW) {
            // (all that only depends on the distance: a row of a floor and a whole wall across have one)
            lastW = w; Z = 1 / w; p = f / Z; fog = hazeAt(Z); zAt = depthOf(Z);
            const far = Z / lane;
            dim = far < 0.9 ? Math.round(clamp((far - 0.3) / 0.6, 0, 1) * 4) / 4 : 1;
            deepK = far < 1 ? Math.round((0.6 + 0.4 * clamp((far - 0.45) / 0.5, 0, 1)) * 10) / 10 : 1;
            overK = Math.round((0.2 + 0.5 * clamp((far - 0.5) / 0.7, 0, 1)) * 10) / 10; overD = Math.round(clamp((1.25 - far) / 0.7, 0, 1) * 3) / 3;
          }
          const u = su + Z * (rx * u1 + ry * u2 + u3), v = sv + Z * (rx * v1 + ry * v2 + v3);
          let z = zAt, glow = 0, tone = 0;
          nx = sNx; ny = sNy; if (z < 0.4) mat = Z < lane * 0.86 && !deep ? nearMat : laneMat;   // (the lamps for people never touch what has its light baked)
          if (s.spr) {
            const P = s.spr, tx = clamp(Math.floor(u * P.s + 1e-3), 0, P.w - 1), ty = clamp(P.h - 1 - Math.floor(v * P.s + 1e-3), 0, P.h - 1), k = (ty * P.w + tx) * 4, a = P.pb.albedo, b = P.pb.aux;
            cell[q] = 0; litS = -1;
            lightAt(s, u, v);
            glow = b[k + 1] / 63.75; nx = b[k + 2]; ny = b[k + 3];
            if (s.lamp) glow *= burns(s);
            if (nx !== 128) { const w1 = 1 + ((nx - 128) / 127) * -0.25; LT.r *= w1; LT.g *= w1; LT.b *= w1; }
            const near1 = s.keep ? 1 : 0.3 + 0.7 * dim, c = (a[k] << 16) | (a[k + 1] << 8) | a[k + 2];
            if (glow > 0) {
              // it shines by itself: its own colour at its own strength, and what falls on it from outside comes on top
              const top1 = Math.max(LT.r, LT.g, LT.b) * near1, r = LT.r * near1 + glow, g = LT.g * near1 + glow, b1 = LT.b * near1 + glow, m = Math.max(r, g, b1);
              stepFor(top1, 0.5);
              hex = glow >= top1 ? c : (byteOf(S2L[c >> 16] * r / m) << 16) | (byteOf(S2L[(c >> 8) & 255] * g / m) << 8) | byteOf(S2L[c & 255] * b1 / m);
              em = Math.max(lastEm, Math.min(255, Math.round(glow * 63.75))); own = !s.lamp;
              if (fog > 0) z = zOfHaze(fog * 0.55);
            } else { hex = lit(c, 0.5, near1); em = lastEm; if (!s.keep) ao = Math.round(150 * (1 - dim)); }
          } else {
            if (w !== evW || i !== evI) {
              evW = w; evI = i;
              pu = Math.max(p * s.ku, 0.5); pv = Math.max(deep ? (p * Math.max(Math.abs(eye - s.p0[1]), 0.25)) / Z : p * s.kv, 0.35);
              gEven = still; TX.pu = even(pu); TX.pv = even(pv); eu = TX.pu / 3; ev = TX.pv / 2;
            }
            // the light of a cluster of 3 x 2 dots: its edges are drawn in clean steps
            const lu = Math.floor(u * eu), lv = Math.floor(v * ev);
            if (litS !== i || lu !== litU || lv !== litV) { litS = i; litU = lu; litV = lv; lightAt(s, (lu + 0.5) / eu, (lv + 0.5) / ev); cM = LT.r > LT.g ? (LT.r > LT.b ? LT.r : LT.b) : LT.g > LT.b ? LT.g : LT.b; cQ = hueQ(cM); cLit = gLit; } else gLit = cLit;
            let Lk = 1, Lm = cM, hue = cQ;
            gOver = deep && s.n[1] < 0; if (gOver) gLit = 0;                                                 // (a ceiling is never what one looks at)
            paintAt(s, u, v, pu, pv);
            // the line between two units: where the unit changes from the dot before or above; now and then the dot under a line catches light
            const id = gCell ^ (i * 131);
            cell[q] = id;
            tone = TX.tone;
            if (TX.joint > 0) {
              const left = gJu && x > 0 && prevS === i && cell[q - 1] !== id && Math.abs(u - prevU) * pu < 2.4, up = gJv && y > 0 && id0[q - W] === i && cell[q - W] !== id;
              if (left || up) tone -= TX.joint; else if (gLit === 2 && TX.seed > 0.6 && gJv && y > 1 && id0[q - 2 * W] === i && cell[q - 2 * W] !== id && pv * s.m.ch > 7) tone += 1;
            }
            prevU = u;
            glow = TX.glow; if (s.lamp) glow *= burns(s);
            const R1 = gRamp, sd = TX.seed;
            let wet = s.wet;
            if (wet > 0 && Z < lane * 9) {
              // (a pool lies where the ground is low, with an edge; between the pools the ground is only dark and damp)
              if (s.m.k === 'water') wet = 0.75; else {
                const lie = noiseAt(0, (u + s.tu) * 0.28, (v + s.tv) * 0.5, s.seed + 61) * 0.7 + noiseAt(1, (u + s.tu) * 0.9, (v + s.tv) * 1.5, s.seed + 62) * 0.3;
                wet = wet >= 0.9 || lie > 0.74 - wet * 0.6 ? 0.3 + wet * 0.75 : 0;
                if (wet === 0) for (let m = 0; m < row.length; m++) { const e = row[m], dx = x - e.x; if (dx <= e.w && -dx <= e.w) { LT.r += e.rgb[0] * e.k * 1.1; LT.g += e.rgb[1] * e.k * 1.1; LT.b += e.rgb[2] * e.k * 1.1; litS = -1; Lm = Math.max(LT.r, LT.g, LT.b); hue = hueQ(Lm); } }
              }
              if (wet > 0) { tone = s.m.k === 'water' ? tone - 0.4 : s.m.tone - 0.9; mat = mirrorMat; }
            } else wet = 0;
            if (shades.length && s.flat && s.p0[1] < 0.02) { const k = Math.round(shadeAt(shades, s.p0[0] + u, s.p0[2] + v) * 5) / 5; if (k < 1) { Lk *= k; ao = Math.round((1 - k) * 120); tone -= (1 - k) * 2.2; } }
            if (deep) { Lk *= s.n[1] < 0 ? overK : deepK; if (s.n[1] < 0) { ao = Math.max(ao, Math.round(110 * overD)); tone -= overD * 0.5; } } else if (dim < 1) { Lk *= 0.25 + 0.75 * dim; tone -= 1.3 * (1 - dim); ao = Math.max(ao, Math.round(150 * (1 - dim))); }
            const st = clamp(Math.round(tone), 0, R1.length - 1);
            if (wet > 0) {
              // a wet dot: the ground dimmed, and the mirrored world over it in broken rows
              const br = h2(y >> 1, (x + cx) >> 4, 7), yy = clamp(y + (br > 0.66 ? 1 : br < 0.2 ? -1 : 0) * (1 + ((y - hy) >> 5)), hy + 1, H - 1), fR = LT.r * Lk, fG = LT.g * Lk, fB = LT.b * Lk;
              mirrorAt(x, yy);
              litS = -1;
              let a = mR[0], b = mR[1], c = mR[2];
              for (let m = 0; m < row.length; m++) { const e = row[m], dx = x - e.x; if (dx <= e.w && -dx <= e.w) { a += e.rgb[0] * e.k; b += e.rgb[1] * e.k; c += e.rgb[2] * e.k; } }
              if (sky && sky.moon && s.m.k === 'water') {
                // the moon's road: broken dashes that widen toward the viewer
                const dx = Math.abs(x - sky.moon[0] * W), wide = 3 + (y - hy) * 0.32, g0 = Math.floor(gTick / 3 + h1(y) * 9);
                if (dx < wide * (0.4 + 0.9 * h2(y, g0, 5)) && h2((x + Math.floor(h1(y) * 8)) >> 3, y, g0 + 6) > 0.52 + 0.4 * dx / wide) { a += 0.22; b += 0.27; c += 0.33; }
              }
              const base = R1[st], k0 = 1 - wet * 0.55;
              a = S2L[base >> 16] * (AMB[0] * 0.5 + fR) * k0 + a * wet; b = S2L[(base >> 8) & 255] * (AMB[1] * 0.5 + fG) * k0 + b * wet; c = S2L[base & 255] * (AMB[2] * 0.5 + fB) * k0 + c * wet;
              // written as albedo under a light of 1, in steps
              const L = Math.max(a, b, c), g = L > 1e-4 ? Math.pow(2, Math.round(Math.log2(L) * 1.7) / 1.7) / L / 1.12 : 0;
              hex = (q6(a * g) << 16) | (q6(b * g) << 8) | q6(c * g); em = 64;
            } else if (glow > 0) { hex = R1[st]; em = clamp(Math.round(glow * 63.75), 0, 255); own = !s.lamp; } else {
              if (R1 !== rowOf) { rowOf = R1; rowHave = tintedRow(R1); }
              hex = tinted(R1, rowHave, st, stepFor(Lm * Lk, sd) ? hue : 2196); em = lastEm;
            }
            if (glow > 0 && fog > 0) z = zOfHaze(fog * 0.55);
            if (s.flat && z < BACK) z = BACK;
          }
          zb = Math.round(z * 255);
        }
        const r = hex >> 16, g = (hex >> 8) & 255, b = hex & 255;
        A4[o >> 2] = dimK !== 1 ? (own ? DG[r] | (DG[g] << 8) | (DG[b] << 16) : DK[r] | (DK[g] << 8) | (DK[b] << 16)) | 0x1000000 : r | (g << 8) | (b << 16) | 0x1000000;
        U4[o >> 2] = (zb | (em << 8) | (nx << 16) | (ny << 24)) >>> 0;
        if (M) { M[o >> 1] = mat; M[(o >> 1) + 1] = ao; }
        prevS = i;
      }
    }
    if (df) blur(cx, cy, CX, eye);
  }
  /** linear → a byte in steps of 6 */
  const q6 = (/** @type {number} */ v) => Q6[v <= 0 ? 0 : v >= 1 ? 4096 : (v * 4096 + 0.5) | 0];
  /** how far a colour goes over into the one hue of the place's shadow, by step of light: the dark is one family, and only what light falls on shows its own colour */
  const DUSK = (mood.day ? [0.4, 0.26, 0.1] : [0.62, 0.46, 0.2]), SH = (() => { const t = [0, 1, 2].map((i) => fill[i] + hazeLin[i] * 0.5), l = 0.2126 * t[0] + 0.7152 * t[1] + 0.0722 * t[2] || 1; return t.map((v) => v / l); })();
  /** a tint q of a colour in the light of step i, as 0xRRGGBB */
  const shadeOf = (/** @type {number} */ c, /** @type {number} */ q, /** @type {number} */ i) => {
    let r = S2L[c >> 16] * Math.floor(q / 169) / 12, g = S2L[(c >> 8) & 255] * (Math.floor(q / 13) % 13) / 12, b = S2L[c & 255] * (q % 13) / 12;
    if (i < 3) { const k = DUSK[i], l = (0.2126 * r + 0.7152 * g + 0.0722 * b) * k; r += l * SH[0] - r * k; g += l * SH[1] - g * k; b += l * SH[2] - b * k; }
    return (byteOf(r) << 16) | (byteOf(g) << 8) | byteOf(b);
  };
  /** the same for the steps of a ramp, each made once: light step (0 to 3) x ramp step x tint @type {Map<ArrayLike<number>, Int32Array>} */
  const TINTED = new Map();
  const tintedRow = (/** @type {ArrayLike<number>} */ ramp) => { let t = TINTED.get(ramp); if (!t) TINTED.set(ramp, t = new Int32Array(ramp.length * 2197 * 4).fill(-1)); return t; };
  const tinted = (/** @type {ArrayLike<number>} */ ramp, /** @type {Int32Array} */ row, /** @type {number} */ step, /** @type {number} */ q) => { const e = lastI < 3 ? lastI : 3, i = (step * 4 + e) * 2197 + q, have = row[i]; return have >= 0 ? have : (row[i] = shadeOf(ramp[step], q, e)); };
  let lastI = 0;
  let lastEm = 0, soft = false, cM = 0, cQ = 0, cLit = 0;
  /** @type {any} */ let rowOf = null, rowHave = new Int32Array(0);
  /** the colours light has in this place: what comes from everywhere, each lamp, and half way between them. Any mix is drawn as the nearest of them */
  /** @type {number[][]} */ let hues = [];
  const snapQ = new Int16Array(2197).fill(-1);
  function huesOf() {
    const one = (/** @type {ArrayLike<number>} */ c) => { const t = Math.max(c[0], c[1], c[2], 1e-4); return [c[0] / t, c[1] / t, c[2] / t]; }, F = one(fill), out = [F], far = (/** @type {number[]} */ c) => out.every((q) => Math.abs(q[0] - c[0]) + Math.abs(q[1] - c[1]) + Math.abs(q[2] - c[2]) > 0.16);
    for (const l of lamps) { const C = one(l.rgb); if (far(C)) out.push(C); }
    for (const C of out.slice(1)) { const m = one([0, 1, 2].map((k) => F[k] * 0.45 + C[k] * 0.55)); if (far(m)) out.push(m); }
    hues = out; snapQ.fill(-1);
  }
  function hueOf(/** @type {number} */ q) {
    const r = Math.floor(q / 169) / 12, g = (Math.floor(q / 13) % 13) / 12, b = (q % 13) / 12;
    let best = 9, at = hues[0];
    for (const h of hues) { const d = Math.abs(h[0] - r) + Math.abs(h[1] - g) + Math.abs(h[2] - b); if (d < best) { best = d; at = h; } }
    return (snapQ[q] = Math.round(at[0] * 12) * 169 + Math.round(at[1] * 12) * 13 + Math.round(at[2] * 12));
  }
  /** the tint (twelfths) of the light LT.r LT.g LT.b, whose strongest colour is m */
  function hueQ(/** @type {number} */ m) {
    if (m < 1e-4) return 2196;
    const q = Math.round((LT.r / m) * 12) * 169 + Math.round((LT.g / m) * 12) * 13 + Math.round((LT.b / m) * 12), h = snapQ[q];
    return h >= 0 ? h : hueOf(q);
  }
  /** the step a light of strength L falls in → lastEm; a unit that stands out takes it a little sooner or later (sd), so a pool ends along the stones */
  function stepFor(/** @type {number} */ L, /** @type {number} */ sd) {
    const i = Math.floor(STEP_AT[L >= 3.28 ? 263 : Math.round(L * 80)] + sd);
    lastI = i > LVN ? LVN : i; lastEm = LVB[lastI];
    return L >= 0.02;
  }
  const lit = (/** @type {number} */ c, /** @type {number} */ sd, /** @type {number} */ dim) => {
    const m = LT.r > LT.g ? (LT.r > LT.b ? LT.r : LT.b) : LT.g > LT.b ? LT.g : LT.b, q = stepFor(m * dim, sd) ? hueQ(m) : 2196;
    return shadeOf(c, q, lastI);
  };

  /** lamps in a wet floor: a broken streak from the ground under the lamp toward the viewer */
  function streaksOf(/** @type {number} */ CX, /** @type {number} */ eye) {
    const out = [];
    for (const l of lamps) {
      if (!l.mark || l.streak === false) continue;
      const p = f / l.z, x = W / 2 + (l.x - CX) * p, lv = l.group ? level.get(l.group) ?? 1 : 1;
      if (x < -20 || x > W + 20 || lv <= 0 || l.z < near) continue;
      const y0 = hy + eye * p + 1, y1 = Math.min(H + 20, hy + (l.y + eye) * p + 14 + p * 0.6);
      if (y0 > H) continue;
      out.push({ x: Math.round(x), y0, y1, w: Math.max(1, 0.16 * p + (l.kind === 'tube' && l.along === 'x' ? l.len * p * 0.4 : 0)), k: 0.95 * Math.min(1.4, l.k) * lv * (1 - hazeAt(l.z) * 0.7), rgb: l.rgb, i: l.i });
    }
    return out;
  }
  function standShades() {
    return stands.map((s) => {
      const near2 = lamps.map((l) => {
        if (l.kind === 'pane') return null;
        const lv = l.group ? level.get(l.group) ?? 1 : 1;
        if (l.kind === 'sun') { const h = Math.hypot(l.dir[0], l.dir[2]) || 1; return { a: l.k * 0.5, dx: l.dir[0] / h, dz: l.dir[2] / h, len: clamp((s.h * h) / Math.max(0.2, -l.dir[1]), 0.3, 3) }; }
        const dx = s.X - l.x, dz = s.Z - l.z, h = Math.hypot(dx, dz), D = Math.hypot(h, l.y);
        return D > l.r ? null : { a: (l.k * lv * (1 - (D / l.r) ** 2) ** 2) / (1 + (D * D) / (l.r * l.r * 0.07)), dx: dx / (h || 1), dz: dz / (h || 1), len: clamp((s.h * h) / Math.max(0.4, l.y - s.h), 0.15, 3.4) };
      }).filter(Boolean).sort((a, b) => /** @type {any} */ (b).a - /** @type {any} */ (a).a).slice(0, 2), sum = near2.reduce((v, q) => v + /** @type {any} */ (q).a, 0) + 0.04;
      return { X: s.X, Z: s.Z, w: s.w, c: near2.map((/** @type {any} */ q) => ({ ...q, a: (q.a / sum) * 0.72 })) };
    });
  }
  function shadeAt(/** @type {any[]} */ S, /** @type {number} */ X, /** @type {number} */ Z) {
    let k = 1;
    for (const s of S) {
      const dx = X - s.X, dz = Z - s.Z;
      if (dx * dx + dz * dz > 16) continue;
      const e = (dx * dx) / (s.w * s.w * 0.45) + (dz * dz) / (s.w * s.w * 0.3);
      if (e < 1) k = Math.min(k, 0.34);
      for (const c of s.c) {
        const t = dx * c.dx + dz * c.dz;
        if (t < 0 || t > c.len) continue;
        const d = Math.abs(dx * c.dz - dz * c.dx), w = s.w * (0.36 + 0.2 * (t / c.len)) * (1 + Math.abs(c.dx));
        if (d < w) k = Math.min(k, 1 - c.a * (1 - 0.45 * (t / c.len)));
      }
    }
    return k;
  }

  /**
   * The place out of focus, the ground of a close-up: what shines leaves the picture and comes back as flat discs, the rest melts into large calm
   * clusters a good step darker than the place itself, so that whatever stands before it is the brightest and the sharpest thing.
   */
  function blur(/** @type {number} */ cx, /** @type {number} */ cy, /** @type {number} */ CX, /** @type {number} */ eye) {
    const A = buf.albedo, U8 = buf.aux, M = buf.mat, LW = buf.w, B = 3, bw = Math.ceil(W / B), bh = Math.ceil(H / B);
    let P = new Float32Array(bw * bh * 3), T = new Float32Array(bw * bh * 3);
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
      const o = ((y + cy) * LW + x + cx) * 4, i = ((((y / B) | 0) * bw) + ((x / B) | 0)) * 3, z = U8[o] / 255, e = Math.min(U8[o + 1] / 63.75, 0.5), d = Math.max(0, (z - FOG_START) / (1 - FOG_START)), k = U8[o] === 255 ? 0 : 1 - Math.exp(-2 * FOG_DENSITY * d * d);
      for (let c = 0; c < 3; c++) { const v = S2L[A[o + c]] * (U8[o] === 255 ? 1 : AMB[c] + e); P[i + c] += (v + (hazeLin[c] * dimK - v) * k) / (B * B); }
    }
    for (const r of [5, 4, 4]) {
      for (let y = 0; y < bh; y++) for (let c = 0; c < 3; c++) { let sum = 0; for (let x = -r; x <= r; x++) sum += P[(y * bw + clamp(x, 0, bw - 1)) * 3 + c]; for (let x = 0; x < bw; x++) { T[(y * bw + x) * 3 + c] = sum / (2 * r + 1); sum += P[(y * bw + Math.min(bw - 1, x + r + 1)) * 3 + c] - P[(y * bw + Math.max(0, x - r)) * 3 + c]; } }
      for (let x = 0; x < bw; x++) for (let c = 0; c < 3; c++) { let sum = 0; for (let y = -r; y <= r; y++) sum += T[(clamp(y, 0, bh - 1) * bw + x) * 3 + c]; for (let y = 0; y < bh; y++) { P[(y * bw + x) * 3 + c] = sum / (2 * r + 1); sum += T[(Math.min(bh - 1, y + r + 1) * bw + x) * 3 + c] - T[(Math.max(0, y - r) * bw + x) * 3 + c]; } }
    }
    // the discs: lamps first, then lit windows and signs; each keeps clear of the ones before it, so they never run into a chain
    /** @type {any[]} */ const discs = [];
    const disc = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ r, /** @type {ArrayLike<number>} */ c, /** @type {number} */ k0) => {
      const k = k0 * dimK;
      x = Math.round(x / 2) * 2; y = Math.round(y / 2) * 2; r = Math.max(8, r);      // (on the 2 px grid and never so small that it is a square)
      if (discs.length > 30 || x < -r || x > W + r || y < -r || y > H + r || discs.some((d) => Math.hypot(d.x - x, d.y - y) < (d.r + r) * 0.9)) return;
      const t = Math.max(c[0], c[1], c[2], 1e-3); discs.push({ x, y, r, c: [c[0] / t, c[1] / t, c[2] / t], k });
    };
    for (const l of lamps) {
      if (!l.mark || l.z < near) continue;
      const p = f / l.z, lv = l.group ? level.get(l.group) ?? 1 : 1;
      if (lv > 0) disc(W / 2 + (l.x - CX) * p, hy + (eye - l.y) * p, clamp(5 + 13 * Math.abs(1 - lane / l.z), 8, 17), l.rgb, 0.3 * lv * (1 - hazeAt(l.z) * 0.5));
    }
    if (sky && sky.moon) disc(sky.moon[0] * W, sky.moon[1] * H, 19, [0.8, 0.9, 1], 0.26);
    for (let n = 0; n < 240; n++) {
      const x = Math.floor(h2(n, 1, 4 + seed) * W), y = Math.floor(h2(n, 2, 5 + seed) * H), q = y * W + x, i = id0[q];
      if (i < 0 || surfs[i].flat) continue;
      const o = ((y + cy) * LW + x + cx) * 4, Z = 1 / iz0[q];
      if (U8[o + 1] > 64 && A[o] + A[o + 1] + A[o + 2] > 300) disc(x, y, 8 + Math.floor(h2(n, 3, 6) * 7 * (1 - 0.4 * hazeAt(Z))), [S2L[A[o]], S2L[A[o + 1]], S2L[A[o + 2]]], 0.1 + 0.14 * h2(n, 4, 7));
    }
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
      const i = ((((y / B) | 0) * bw) + ((x / B) | 0)) * 3, o = ((y + cy) * LW + x + cx) * 4;
      let r = P[i] * 0.6, g = P[i + 1] * 0.6, b = P[i + 2] * 0.6;
      const L = Math.max(r, g, b, 1e-4), th = 0.5 + (BAYER[(((y / B) | 0) & 3) * 4 + (((x / B) | 0) & 3)] - 0.5) * 0.5, st = Math.pow(2, Math.floor(Math.log2(L) * 2.6 + th) / 2.6) / L;
      r *= st; g *= st; b *= st;
      for (const d of discs) { const dx = (x >> 1) * 2 + 1 - d.x, dy = (y >> 1) * 2 + 1 - d.y, q = Math.hypot(dx, dy); if (q <= d.r) { const k = d.k * (q > d.r - 2 ? 1.3 : 0.85); r += d.c[0] * k; g += d.c[1] * k; b += d.c[2] * k; } }
      A[o] = q6(r); A[o + 1] = q6(g); A[o + 2] = q6(b); A[o + 3] = 1; U8[o] = 150; U8[o + 1] = 0; U8[o + 2] = U8[o + 3] = 128;
      if (M) { M[o >> 1] = blurMat; M[(o >> 1) + 1] = 0; }
    }
  }

  // ---- the same lamps on people, and in the air ------------------------------------------------------------------------------
  function lights(/** @type {any} */ r, /** @type {any} */ q) {
    const cx = Math.round(q.camX ?? 0), cy = Math.round(q.camY ?? 0), list = [];
    for (const l of lamps) {
      if (l.kind === 'sun' || l.people === false) continue;
      const lv = l.group ? level.get(l.group) ?? 1 : 1, p = space.project(l.x, l.y, l.z, cx, cy), dz = Math.abs(l.z - lane), R0 = l.r * ppm, sx = p.x - cx;
      if (lv <= 0 || dz > l.r || sx < -R0 || sx > W + R0) continue;
      const att = 1 / (1 + (dz * dz) / (l.r * l.r * 0.09));
      list.push({ l, p, lv, dz, a: l.k * lv * att, far: sx < 0 ? -sx : sx > W ? sx - W : 0 });
    }
    list.sort((a, b) => b.a / (1 + b.far / 60) - a.a / (1 + a.far / 60) || a.l.i - b.l.i);
    list.slice(0, 6).forEach((e) => {
      const { l, p } = e;
      // (only on what stands in the lane: floor and walls have this light baked already)
      r.addLight({ name: `s3d${l.i}`, x: p.x, y: p.y, color: l.rgb.map((/** @type {number} */ v) => (l.rgb[2] >= l.rgb[0] ? 0.5 + 0.5 * v : 0.2 + 0.8 * v)), intensity: (l.z > lane * 1.12 ? 0.6 : 1.05) * e.a, radius: Math.round(l.r * ppm * 0.85), kind: 'point', on: [0.34, 0.398], gi: 0, scatter: 0, ...(l.z > lane * 1.12 ? { z: p.z } : {}) });
    });
    // (a little light from the side of the camera: who stands before a lamp is still read)
    const lead = list[0]?.l ?? lamps.find((l) => l.kind === 'sun');
    if (lead && q.fill !== 0) r.addLight({ name: 's3dfill', x: cx + W * 0.3, y: cy + H * 0.34, color: lead.rgb.map((/** @type {number} */ v) => v * 0.6 + 0.4), intensity: 0.5 * (q.fill ?? 1), radius: 520, kind: 'point', on: [0.34, 0.398], gi: 0, scatter: 0 });
    for (const l of lamps) if (l.kind === 'sun' && l.people !== false) r.addLight({ name: `s3d${l.i}`, x: cx + W / 2 - l.dir[0] * 260, y: cy + H * 0.55 + l.dir[1] * 190, color: l.rgb, intensity: 2.6 * l.k, radius: 460, kind: 'point', on: [0.34, 0.398], gi: 0, scatter: 0 });
    if (q.beams === false || soft) return;
    let n = 0;
    for (const e of list) {
      const { l, p } = e;
      if (l.kind !== 'down' || l.beam === false || n >= 4) continue;
      n++;
      const s = lane / l.z, len = Math.round(l.y * (f / l.z) * 1.1);
      r.addLight({ name: `s3da${l.i}`, x: p.x, y: p.y + 2, color: l.rgb, intensity: 0.9 * l.k * e.lv, radius: len, kind: 'spot', dir: Math.PI / 2, angle: l.angle * 0.62, edge: 10, width: Math.max(3, Math.round(0.35 * ppm * s)), scatter: l.air ?? 0.22, land: false, gi: 0 });
    }
  }
  function reflect(/** @type {any} */ life, /** @type {any} */ more = {}) {
    if (!wetAny) return null;
    const kit = createReflection({ x: 0, y: hy + 4, w: worldW, h: worldH - hy - 4, onMat: true, alpha: 0.55, tint: 0x9fb0c8, jitter: 1, gap: 0.3, streaks: false, seed, ...more });
    return life ? life.add(kit) : kit;
  }

  /**
   * The colours this place shows, from a walk along it: give them to the palette (fitMysteryPalette(env, { …, exact: [space.colors(env)] })).
   * @param {any} env @param {{ max?: number, shots?: number, defocus?: boolean, dims?: number[] }} [q] dims: the values of render's k that will be seen
   */
  function colors(env, { max = 120, shots = 5, defocus = false, dims = /** @type {number[]} */ ([]) } = {}) {
    const m = lightModel({ ...env, palette: null }, {}), seen = new Map(), A = buf.albedo, U8 = buf.aux, M = buf.mat, LW = buf.w, keep = new Map(level);
    const look = (/** @type {number} */ cx, /** @type {number} */ df) => {
      draw(cx, 0, df);
      for (let y = 0; y < H; y += 2) for (let x = (y >> 1) & 1; x < W; x += 2) {
        const o = (y * LW + x + cx) * 4, z = U8[o] === 255 ? 255 : U8[o] >= 149 ? U8[o] : Math.round(U8[o] / 16) * 16, k = `${(A[o] << 16) | (A[o + 1] << 8) | A[o + 2]},${z},${U8[o + 1]},${U8[o + 2] >> 5},${U8[o + 3] >> 5},${M[o >> 1]},${M[(o >> 1) + 1] >> 5}`;
        seen.set(k, (seen.get(k) ?? 0) + 1);
      }
    };
    for (let i = 0; i < shots; i++) look(Math.round(((worldW - W) * i) / Math.max(1, shots - 1)), 0);
    for (const l of lamps) if (l.group) level.set(l.group, 0.375);
    if (lamps.some((l) => l.group)) look(Math.round((worldW - W) / 2), 0);
    level.clear(); for (const [g, k] of keep) level.set(g, k);
    for (const k of dims) { dimK = Math.round(clamp(k, 0, 2) * 8) / 8; look(Math.round((worldW - W) / 2), 0); }
    dimK = 1;
    if (defocus) { look(0, 1); look(Math.round((worldW - W) * 0.6), 1); }
    draw(0, 0, 0); lastKey = '';
    /** @type {Map<number, number>} */ const want = new Map();
    for (const [k, n] of seen) {
      const [hex, z, e, nx, ny, mat, ao] = k.split(',').map(Number), c = z === 255 ? hex : shownHex(hex, m, { z: z / 255, emis: e / 255, facing: [((nx << 5) + 16 - 128) / 127, ((ny << 5) + 16 - 128) / 127], mat, ao: (ao << 5) / 255 });
      want.set(c, (want.get(c) ?? 0) + n);
    }
    return settle([...want], max);
  }
  return space;
}

/** The `max` colours that hold a weighted cloud best: farthest first, then settled. */
function settle(/** @type {[number, number][]} */ cloud, /** @type {number} */ max) {
  cloud.sort((a, b) => b[1] - a[1] || a[0] - b[0]);
  const n = Math.min(cloud.length, 6000), L = new Float64Array(n * 3), w = new Float64Array(n), d = new Float64Array(n).fill(1e9), own = new Int32Array(n);
  for (let i = 0; i < n; i++) { const q = hexToOklab(cloud[i][0]); L[i * 3] = q[0]; L[i * 3 + 1] = q[1] * 1.7; L[i * 3 + 2] = q[2] * 1.7; w[i] = Math.pow(cloud[i][1], 0.35); }
  const C = [];
  let pick = 0;
  while (C.length < max) {
    const c = [L[pick * 3], L[pick * 3 + 1], L[pick * 3 + 2]], k = C.push(c) - 1;
    let far = 2e-5, at = -1;
    for (let i = 0; i < n; i++) { const a = L[i * 3] - c[0], b = L[i * 3 + 1] - c[1], e = L[i * 3 + 2] - c[2], q = a * a + b * b + e * e; if (q < d[i]) { d[i] = q; own[i] = k; } const v = d[i] * w[i]; if (v > far) { far = v; at = i; } }
    if (at < 0) break;
    pick = at;
  }
  for (let round = 0; round < 3; round++) {
    const S = C.map(() => [0, 0, 0, 0]);
    for (let i = 0; i < n; i++) { const s = S[own[i]], k = cloud[i][1]; s[0] += L[i * 3] * k; s[1] += L[i * 3 + 1] * k; s[2] += L[i * 3 + 2] * k; s[3] += k; }
    S.forEach((s, k) => { if (s[3]) C[k] = [s[0] / s[3], s[1] / s[3], s[2] / s[3]]; });
    if (round < 2) for (let i = 0; i < n; i++) { let b = 1e9; for (let k = 0; k < C.length; k++) { const a = L[i * 3] - C[k][0], e = L[i * 3 + 1] - C[k][1], g = L[i * 3 + 2] - C[k][2], q = a * a + e * e + g * g; if (q < b) { b = q; own[i] = k; } } }
  }
  return [...new Set(C.map((c) => oklabToHex(c[0], c[1] / 1.7, c[2] / 1.7)))];
}

/** what hangs on a wall: u, v metres inside it, U, V its size */
function decal(/** @type {any} */ d, /** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ U, /** @type {number} */ V, /** @type {number} */ pu, /** @type {number} */ pv) {
  const ex = 1.1 / pu, ey = 1.1 / pv, rim = u < ex || u > U - ex || v < ey || v > V - ey, ramp = d.mat ? matOf(d.mat).R : null;
  if (d.kind !== 'damp' && d.kind !== 'clock') { TX.joint = 0; gCell = 900 + Math.round(d.u0 * 7); TX.glow = 0; }
  const k = h2(Math.floor((u * pu) / 2), Math.floor((v * pv) / 2), 21);
  switch (d.kind ?? 'rect') {
    case 'window': {
      const G = typeof d.lit === 'string' ? /** @type {any} */ (RAMPS)[d.lit] : RAMPS.GLOW;
      if (rim) { gRamp = ramp ?? RAMPS.TIMBER; TX.tone = 4; return; }
      const bar = Math.abs(u - U / 2) < ex * 0.7 || Math.abs(v - V * 0.6) < ey * 0.7;
      if (d.lit) { gRamp = G; TX.tone = bar ? 0 : G.length - (v > V * 0.76 ? 3 : v < V * 0.2 && h1(Math.floor(u * 6)) > 0.5 ? 4 : 2); TX.glow = bar ? 0.3 : d.glow ?? 1.3; } else { gRamp = RAMPS.NAVY; TX.tone = bar ? 1 : 2 + (u / U + v / V > 1.1 && u / U + v / V < 1.4 ? 1.4 : 0); }
      return;
    }
    case 'door': {
      gRamp = ramp ?? RAMPS.TIMBER;
      const in1 = u > U * 0.16 && u < U * 0.84 && ((v > V * 0.1 && v < V * 0.42) || (v > V * 0.5 && v < V * 0.9));
      TX.tone = rim ? 1 : in1 ? 1.9 : 2.8;
      if (d.pane && v > V * 0.62 && v < V * 0.86 && u > U * 0.28 && u < U * 0.72) { if (d.lit) { gRamp = RAMPS.GLOW; TX.tone = 3; TX.glow = 1.1; } else { gRamp = RAMPS.NAVY; TX.tone = 2.4; } }
      if (v > V * 0.44 && v < V * 0.49 && u > U * 0.8 && u < U * 0.92) { gRamp = RAMPS.BRONZE; TX.tone = 4; }
      return;
    }
    case 'sign': {
      const G = /** @type {any} */ (RAMPS)[d.glowRamp ?? 'RED'];
      if (rim) { gRamp = RAMPS.IRON; TX.tone = 2; return; }
      const ink = v > V * 0.28 && v < V * 0.74 && h1(Math.floor((u * pu) / 2) + 31 * (d.seed ?? 1)) > 0.36;
      gRamp = d.lit ? G : ramp ?? RAMPS.PAPER; TX.tone = d.lit ? (ink ? G.length - 1 : 1) : ink ? 0 : 3; TX.glow = d.lit ? (ink ? 1.6 : 0.5) : 0;
      return;
    }
    case 'screen': gRamp = /** @type {any} */ (RAMPS)[d.glowRamp ?? 'TAB_GLOW']; TX.tone = rim ? 0 : (Math.floor((v * pv) / 2) & 1) && k > 0.4 ? 2 : 1; TX.glow = rim ? 0 : 1; return;
    case 'poster': gRamp = ramp ?? RAMPS.PAPER; TX.tone = rim ? 2.4 : v > V * 0.55 && u > U * 0.2 && u < U * 0.8 ? 1 : (Math.floor((v * pv) / 2) & 1) && u > U * 0.15 && u < U * (0.6 + 0.3 * h1(Math.floor((v * pv) / 2))) ? 1.4 : 3; return;
    case 'pipe': gRamp = ramp ?? RAMPS.IRON; { const across = U > V ? v / V : u / U; TX.tone = across < 0.25 ? 1 : across > 0.6 ? 4 : 2.8; if ((U > V ? u : v) % 1.6 < 0.09) TX.tone = 1; } return;
    case 'board': {                                            // a notice board: sheets at odd heights on cork
      if (rim) { gRamp = RAMPS.TIMBER; TX.tone = 3.8; return; }
      const w = 0.34, i = Math.floor(u / w), c = u / w - i, y0 = V * (0.12 + 0.3 * h2(i, d.seed ?? 1, 3)), on = h2(i, d.seed ?? 1, 4) > 0.14 && c > 0.12 && c < 0.84 && v > y0 && v < y0 + 0.44;
      if (on) { gRamp = RAMPS.PAPER; TX.tone = v > y0 + 0.36 ? 2.6 : (Math.floor((v * pv) / 2) & 1) && c > 0.24 && c < 0.7 ? 1.5 : 2.9; } else { gRamp = RAMPS.TIMBER; TX.tone = 2.2; }
      return;
    }
    case 'radiator': { const r = Math.floor(u / Math.max(0.11, 3 / pu)), c = u / Math.max(0.11, 3 / pu) - r; gRamp = ramp ?? RAMPS.PLASTER; TX.tone = v < V * 0.12 ? (r % 5 === 0 ? 1.6 : 0) : v > V * 0.92 ? 4.2 : c < 0.34 ? 1.2 : 3.2; if (v < V * 0.12 && TX.tone === 0) gRamp = RAMPS.INK; return; }
    case 'hose': gRamp = RAMPS.OXBLOOD; { const e = Math.hypot(u - U / 2, (v - V * 0.44) * 1.05) / (U * 0.5); TX.tone = rim ? 2 : 4; if (!rim && e < 0.74) { const c = e < 0.22 ? 2 : Math.floor(e * U * pu / 2.4) & 1; gRamp = c === 2 ? RAMPS.OXBLOOD : RAMPS.PAPER; TX.tone = c === 2 ? 5 : c ? 2.6 : 0.6; } } return;
    case 'clock': { const e = Math.hypot(u - U / 2, v - V / 2) / (U / 2); if (e > 1) return; gRamp = e > 0.78 ? RAMPS.IRON : RAMPS.PAPER; TX.tone = e > 0.78 ? 1.6 : 3; if (e < 0.6 && ((Math.abs(u - U / 2) < ex * 0.6 && v > V / 2) || (Math.abs(v - V / 2) < ey * 0.6 && u > U / 2))) { gRamp = RAMPS.INK; TX.tone = 0; } return; }
    case 'switch': gRamp = RAMPS.STEEL; TX.tone = rim ? 1.4 : 3.4; if (!rim && v > V * 0.55 && u < U * 0.5) { gRamp = RAMPS.RED; TX.tone = 3; } return;
    case 'damp': { const e = noise(u * 1.5 + d.u0, v * 0.5, 77) * 0.7 + (v / V - 1) * 0.9 - 0.25 * Math.pow(Math.abs(u / U - 0.5) * 2, 3); if (e > 0.1) TX.tone -= e > 0.2 ? 0.9 : 0.5; return; }
    case 'vent': gRamp = ramp ?? RAMPS.IRON; TX.tone = rim ? 3.6 : Math.floor((v * pv) / 2) & 1 ? 0.6 : 2.4; return;
    case 'line': gRamp = ramp ?? RAMPS.SALT; TX.tone = h2(Math.floor((u + d.u0) * 3), Math.floor((v + d.v0) * 3), 23) > 0.14 ? (d.tone ?? 1) : 0; return;
    default: if (ramp) gRamp = ramp; TX.tone = (d.tone ?? 3) + (rim ? -0.8 : 0); TX.glow = d.glow ?? 0;
  }
}

// ---- things to stand about ---------------------------------------------------------------------------------------------------
const rng = (/** @type {number} */ s) => { let n = s * 1013; return () => h1(n++); };
const pt = (/** @type {number[]} */ p) => ({ x: p[0], z: p[2] });
/** Small things that many places need, each in metres on a space: KIT.tree(space, { x, z, h }). */
export const KIT = {
  /** a broad tree: a forked trunk and clumps of leaves; bare: branches only */
  tree(/** @type {any} */ sp, /** @type {any} */ o) {
    const h = o.h ?? 6, w = o.w ?? h * 0.95, s0 = o.seed ?? Math.round(o.x * 31 + o.z * 7), R = /** @type {any} */ (RAMPS)[o.ramp ?? 'FOLIAGE'], T = RAMPS.TIMBER, dk = o.dark ?? 0;
    sp.sprite({ x: o.x, y: o.y, z: o.z, w, h, tone: o.tone, paint(/** @type {any} */ pb, /** @type {number} */ W, /** @type {number} */ H, /** @type {number} */ s) {
      const r = rng(s0), cx = W / 2, tw = Math.max(1, 0.15 * s), fork = H * 0.52;
      pb.capsule(cx, H, cx + (r() - 0.5) * W * 0.08, fork, tw * 1.3, tw * 0.8, T[1]);
      const limbs = [];
      for (let i = 0; i < 7; i++) { const a = -Math.PI / 2 + (i - 3) * (o.bare ? 0.3 : 0.36) + (r() - 0.5) * (o.bare ? 0.75 : 0.3), l = H * (o.bare ? 0.13 + 0.3 * r() : 0.2 + 0.2 * r()); limbs.push([cx + Math.cos(a) * l * 1.2, fork + Math.sin(a) * l]); pb.capsule(cx, fork + 2, limbs[i][0], limbs[i][1], tw * 0.6, 0.6, T[1]); if (o.bare) for (let k = 0; k < 3; k++) { const b = a + (r() - 0.5) * 1.3; pb.line(Math.round(limbs[i][0]), Math.round(limbs[i][1]), Math.round(limbs[i][0] + Math.cos(b) * l * 0.5), Math.round(limbs[i][1] + Math.sin(b) * l * 0.5), T[1]); } }
      if (o.bare) return;
      const P = [];
      for (let i = 0; i < 15; i++) { const a = r() * TAU, d = Math.sqrt(r()); P.push([cx + Math.cos(a) * d * W * 0.34, H * 0.33 + Math.sin(a) * d * H * 0.21, W * (0.11 + 0.07 * r())]); }
      P.sort((a, b) => a[1] - b[1]);
      for (const pass of [0, 1, 2]) for (const p of P) {
        const k = 1 - pass * 0.27, rr = p[2] * k, ox = -pass * p[2] * 0.14, oy = -pass * p[2] * 0.2;
        pb.brush({ nx: pass === 0 ? 0.3 : -0.2, ny: pass === 2 ? -0.6 : 0 });
        for (let y = Math.floor(p[1] + oy - rr); y <= p[1] + oy + rr; y++) for (let x = Math.floor(p[0] + ox - rr); x <= p[0] + ox + rr; x++) {
          const e = Math.hypot((x - p[0] - ox) / rr, (y - p[1] - oy) / (rr * 0.8)) + (h2(x >> 1, y >> 1, s0) - 0.5) * 0.5;
          if (e < 1) pb.put(x, y, R[clamp(1 + pass - dk + (h2(x >> 1, y >> 1, s0 + pass) > 0.84 ? 1 : 0), 0, R.length - 1)]);
        }
      }
      pb.brush({ nx: 0, ny: 0 });
    } });
  },
  /** a pine: boughs in tiers that droop at the tips, teeth along their lower edge, lit from above; dark: steps taken off (a near one) */
  pine(/** @type {any} */ sp, /** @type {any} */ o) {
    const h = o.h ?? 9, w = h * 0.46, s0 = o.seed ?? Math.round(o.x * 31 + o.z * 7), R = rampOf(o.ramp ?? 'FOLIAGE'), dk = o.dark ?? 0;
    sp.sprite({ x: o.x, y: o.y, z: o.z, w, h, tone: o.tone, paint(/** @type {any} */ pb, /** @type {number} */ W, /** @type {number} */ H, /** @type {number} */ s) {
      const c = W / 2, tw = Math.max(1, Math.round(0.15 * s)), base = H * (0.1 + 0.07 * h1(s0)), n = clamp(Math.round(H / Math.max(9, H * 0.095)), 4, 11), lean = (h1(s0 + 1) - 0.5) * 0.05, q = Math.max(1, Math.round(H / 150));
      pb.rect(Math.round(c - tw / 2), Math.round(H * 0.25), tw, H, RAMPS.TIMBER[1]);
      for (let i = n; i >= 0; i--) {
        const k = (i + 0.6) / (n + 0.6), yb = Math.round((H - base) * (0.05 + 0.95 * k)), tall = (H - base) / n * (1.5 + k * 0.5), cx = c + (H - yb) * lean;
        for (const sg of [-1, 1]) {
          const half = Math.max(1.5, W / 2 * (0.1 + 0.9 * Math.pow(k, 0.85)) * (0.74 + 0.26 * h2(i, sg, s0)));
          for (let a = 0; a <= half; a++) {
            const e = a / half, tooth = h2(Math.floor(a / (2 * q)), i * 2 + (sg > 0 ? 1 : 0), s0 + 2), x = Math.round(cx + sg * a), y0 = yb - tall * Math.pow(1 - e, 0.8), y1 = yb - tall * 0.1 * (1 - e) + (e * 0.1 + (tooth - 0.5) * 0.34 * (1 - e * 0.5)) * tall * 0.6;
            for (let y = Math.floor(y0); y <= y1; y++) {
              const v = (y - y0) / Math.max(1, y1 - y0), m = h2(x >> q, y >> q, s0 + 3);
              pb.brush({ nx: clamp(sg * e * 0.7, -0.7, 0.7), ny: v < 0.3 ? -0.4 : 0.2 });
              pb.put(x, y, R[clamp(Math.round(1.3 - dk + (v < 0.22 ? 1.1 : v > 0.66 ? -1 : 0) + (sg < 0 ? 0.35 : -0.25) + (m > 0.86 ? 0.9 : m < 0.14 ? -0.8 : 0)), 0, R.length - 1)]);
            }
          }
        }
      }
      pb.brush({ nx: 0, ny: 0 });
    } });
  },
  /** a street lamp with its light: arm +1 over the street on the right, -1 left, 0 none */
  lampPost(/** @type {any} */ sp, /** @type {any} */ o) {
    const h = o.h ?? 5.4, arm = o.arm ?? 0, len = o.len ?? 1.1;
    sp.sprite({ x: o.x + arm * len / 2, z: o.z, w: Math.max(0.5, Math.abs(arm) * len + 0.5), h: h + 0.15, paint(/** @type {any} */ pb, /** @type {number} */ W, /** @type {number} */ H, /** @type {number} */ s) {
      const x = Math.round(W / 2 - arm * len / 2 * s), t = Math.max(1, Math.round(0.11 * s)), I = RAMPS.IRON;
      pb.brush({ nx: -0.4 }).rect(x - (t >> 1), 1, t, H, I[3]); if (t > 2) pb.brush({ nx: 0.4 }).rect(x - (t >> 1) + t - 1, 1, 1, H, I[2]);
      pb.brush({ nx: 0 }).rect(x - t, H - Math.round(0.5 * s), t * 2 + 1, H, I[2]);
      if (arm) pb.hline(Math.round(x), Math.round(x + arm * len * s), 1, I[3]);
    } });
    sp.lamp({ x: o.x + arm * len, y: h - 0.05, z: o.z, color: o.color, k: o.k ?? 1.5, r: o.r ?? 11, kind: 'down', angle: o.angle ?? 62, group: o.group, flicker: o.flicker, air: o.air, fixture: 'street' });
  },
  /** a bed with a headboard and a blanket; yaw in radians */
  bed(/** @type {any} */ sp, /** @type {any} */ o) {
    const { x, z } = o, w = 1, d = 2, F = o.frame ?? 'ironLight';
    for (const i of [-1, 1]) for (const k of [-1, 1]) sp.box({ x: x + i * 0.44, z: z + k * 0.92, w: 0.07, d: 0.07, h: k > 0 ? 1.15 : 0.9, mat: F, shadow: false });
    sp.box({ x, z, w, d, y: 0.38, h: 0.22, mat: 'cloth' }); sp.box({ x, z: z - 0.25, w: w + 0.04, d: d * 0.66, y: 0.44, h: 0.2, mat: o.blanket ?? 'blanket', shadow: false }); sp.box({ x, z: z + 0.72, w: 0.7, d: 0.4, y: 0.58, h: 0.13, mat: 'cloth', tone: 1, shadow: false });
    sp.fence({ from: [x - 0.48, z + 0.95], to: [x + 0.48, z + 0.95], h: 1.15, kind: 'bars', every: 0.2, mat: F }); sp.fence({ from: [x - 0.48, z - 0.95], to: [x + 0.48, z - 0.95], h: 0.88, kind: 'bars', every: 0.24, mat: F });
  },
  desk(/** @type {any} */ sp, /** @type {any} */ o) {
    const { x, z } = o, w = o.w ?? 1.6, d = o.d ?? 0.75, m = o.mat ?? 'wood';
    sp.box({ x, z, w, d, y: 0.72, h: 0.07, mat: m, tone: 0.5 }); for (const i of [-1, 1]) sp.box({ x: x + i * (w / 2 - 0.22), z, w: 0.42, d: d * 0.92, h: 0.72, mat: m });
    if (o.papers !== false) { sp.box({ x: x - w * 0.2, z: z - 0.1, w: 0.34, d: 0.26, y: 0.79, h: 0.05, mat: 'paper', shadow: false }); sp.box({ x: x + w * 0.1, z: z + 0.1, w: 0.26, d: 0.2, y: 0.79, h: 0.14, mat: 'red', shadow: false }); }
  },
  shelf(/** @type {any} */ sp, /** @type {any} */ o) {
    const w = o.w ?? 1.4, h = o.h ?? 2.1, d = o.d ?? 0.4, s = o.seed ?? 5;
    sp.box({ x: o.x, z: o.z, w, d, h, yaw: o.yaw, mat: o.mat ?? 'plankDark', front: 'black' });
    const yaw = o.yaw ?? 0, ex = [Math.cos(yaw), Math.sin(yaw)], nz = [Math.sin(yaw), -Math.cos(yaw)], k0 = d / 2 + 0.01;
    sp.face([o.x - ex[0] * w / 2 + nz[0] * k0, 0, o.z - ex[1] * w / 2 + nz[1] * k0], [ex[0], 0, ex[1]], [0, 1, 0], w, h, { mat: 'wood', n: [nz[0], 0, nz[1]], shadow: false, paint(/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ U, /** @type {number} */ V, /** @type {number} */ pu, /** @type {number} */ pv) {
      const ro = Math.floor(v / 0.4), r = v / 0.4 - ro; TX.glow = 0; TX.joint = 0; gCell = 1; TX.seed = 0.5;
      if (u < 0.06 || u > U - 0.06 || r < Math.max(0.1, 1.2 / (pv * 0.4))) { gRamp = RAMPS.TIMBER; TX.tone = 3.4; return; }
      const b = Math.floor(u / Math.max(0.09, 2 / pu)), q = h2(b, ro, s), R1 = [RAMPS.OXBLOOD, RAMPS.PINE, RAMPS.PAPER, RAMPS.TIMBER, RAMPS.NAVY][Math.floor(h2(b >> 1, ro, s + 1) * 5)];
      if (q < 0.1 || r > 0.62 + q * 0.3) { gRamp = RAMPS.INK; TX.tone = 1; return; }
      gRamp = R1; TX.tone = R1 === RAMPS.PAPER ? 1.6 : 3 + (q > 0.7 ? 0.8 : 0);
    } });
  },
  /** a boulder in three or four planes; cap: a ramp for snow or moss on top */
  rock(/** @type {any} */ sp, /** @type {any} */ o) {
    const w = o.w ?? 1.2, h = o.h ?? w * 0.52, q = o.seed ?? 1, R = rampOf(o.ramp ?? 'STONE'), C = o.cap ? rampOf(o.cap) : null;
    sp.sprite({ x: o.x, y: o.y, z: o.z, w, h, paint(/** @type {any} */ pb, /** @type {number} */ W, /** @type {number} */ H) {
      // the outline: five corners between the two feet; an inner ridge divides light from shade
      const P = [0, 0.14, 0.34, 0.58, 0.82, 1].map((x, i) => [(x + (i % 5 ? (h2(i, q, 1) - 0.5) * 0.12 : 0)) * (W - 1), i % 5 ? [0, 0.66, 1, 0.7, 0.42][i] * (0.84 + 0.18 * h2(i, q, 2)) * H : 0.14 * H]), kx = (0.5 + 0.2 * h2(q, 3, 3)) * W;
      for (let x = 0; x < W; x++) {
        let k = 0; while (k < 4 && P[k + 1][0] < x) k++;
        const t = clamp((x - P[k][0]) / (P[k + 1][0] - P[k][0] || 1), 0, 1), top = H - Math.round(P[k][1] + (P[k + 1][1] - P[k][1]) * t);
        for (let y = top; y < H; y++) {
          const d = y - top, lid = H * (0.2 + 0.1 * h2(x >> 2, q, 5)), c = h2(x >> 1, y >> 1, q + 6), shade = x - kx > (H - y) * 0.5 - H * 0.25, plane = d < lid ? 3.9 : shade ? 1.5 : 2.6, edge = d === 0 ? 0.8 : Math.abs(d - lid) < 0.8 ? -0.7 : 0, foot = y > H - 2 ? -0.8 : 0;
          pb.brush({ nx: d < lid ? 0 : shade ? 0.5 : -0.4, ny: d < lid ? -0.6 : 0 });
          if (C && d < lid * 0.75 + (c > 0.7 ? 1 : 0)) pb.put(x, y, C[clamp(Math.round(3.4 + (d < 1 ? 1 : 0) - (shade ? 0.9 : 0)), 0, C.length - 1)]);
          else pb.put(x, y, R[clamp(Math.round(plane + edge + foot + (c > 0.9 ? 0.8 : c < 0.1 ? -0.8 : 0)), 0, R.length - 1)]);
        }
      }
      pb.brush({ nx: 0, ny: 0 });
    } });
  },
  crate(/** @type {any} */ sp, /** @type {any} */ o) { const a = o.s ?? 0.9; sp.box({ x: o.x, z: o.z, y: o.y, w: a, d: a, h: a * 0.86, yaw: o.yaw ?? 0, mat: o.mat ?? 'plank' }); },
  barrel(/** @type {any} */ sp, /** @type {any} */ o) { sp.post({ x: o.x, z: o.z, r: 0.3, h: 0.9, sides: 10, mat: o.mat ?? 'rust' }); },
  bollard(/** @type {any} */ sp, /** @type {any} */ o) { sp.post({ x: o.x, z: o.z, r: o.r ?? 0.14, h: o.h ?? 0.95, sides: 8, mat: o.mat ?? 'iron' }); },
  /** a car seen from any side: kind sedan, van or bus; its front points along +x at yaw 0. on: lamps burn; bus: lit inside */
  car(/** @type {any} */ sp, /** @type {any} */ o) {
    const kind = o.kind ?? (o.van ? 'van' : 'sedan'), yaw = o.yaw ?? 0, c = Math.cos(yaw), s = Math.sin(yaw), M = MATERIALS[o.mat ?? 'hull'], body = { ...M, k: 'plain' }, seed = o.seed ?? 3;
    // the outline of a side, from the tail (u = 0) to the nose
    const P = kind === 'bus' ? [[0, 0.36], [0, 2.85], [0.18, 3.05], [10.6, 3.05], [10.95, 2.7], [11, 0.36]]
      : kind === 'van' ? [[0, 0.3], [0, 1.1], [0.05, 1.8], [0.22, 1.95], [3.55, 1.95], [4.15, 1.22], [4.72, 1.02], [4.8, 0.72], [4.8, 0.3]]
        : [[0, 0.3], [0, 0.7], [0.1, 0.92], [0.72, 0.97], [1.28, 1.4], [2.6, 1.42], [3.25, 0.96], [4.18, 0.82], [4.3, 0.64], [4.3, 0.3]];
    const L = P[P.length - 1][0], W2 = kind === 'bus' ? 1.22 : 0.86, belt = kind === 'bus' ? 1.45 : kind === 'van' ? 1.16 : 0.94, rw = kind === 'bus' ? 0.48 : 0.33, wheels = kind === 'bus' ? [2.4, 8.7] : [L * 0.19, L * 0.8], lit = kind === 'bus' && o.on !== false;
    const at = (/** @type {number} */ u, /** @type {number} */ b, y = 0) => /** @type {V3} */ ([o.x + c * (u - L / 2) - s * b, y, o.z + s * (u - L / 2) + c * b]), ex = /** @type {V3} */ ([c, 0, s]), ez = /** @type {V3} */ ([-s, 0, c]);
    const top = (/** @type {number} */ u) => { for (let i = 1; i < P.length; i++) if (P[i][0] > P[i - 1][0] && u <= P[i][0]) return P[i - 1][1] + (P[i][1] - P[i - 1][1]) * (u - P[i - 1][0]) / (P[i][0] - P[i - 1][0]); return P[P.length - 1][1]; };
    const posts = kind === 'bus' ? 1.3 : 0, hi = Math.max(...P.map((p) => p[1]));
    const glassAt = (/** @type {number} */ u, /** @type {number} */ y) => kind === 'bus' ? y > belt && y < 2.6 && u > 0.35 && u < L - 0.3 && (u - 0.35) % posts > 0.1 : y > belt + 0.05 && y < top(u) - 0.09 && top(Math.max(0, u - 0.1)) > belt + 0.12 && top(Math.min(L, u + 0.1)) > belt + 0.12 && Math.abs(u - L * (kind === 'van' ? 0.63 : 0.46)) > 0.05 && Math.abs(u - L * (kind === 'van' ? 0.3 : 0.9)) > 0.05;
    const inside = (/** @type {number} */ u, /** @type {number} */ y, /** @type {number} */ pu) => {           // what a bus shows through its windows: a lit wall, heads
      const i = Math.floor(u / 0.65), on = h2(i, 3, seed) > 0.45, e = Math.hypot((u / 0.65 - i - 0.5) * 0.65, (y - belt - 0.34) * 0.9);
      if (on && (e < 0.15 || (y < belt + 0.22 && Math.abs(u / 0.65 - i - 0.5) < 0.34))) { gRamp = RAMPS.NAVY; TX.tone = 1; TX.glow = 0.12; } else { gRamp = RAMPS.SALT; TX.tone = y > 2.35 ? 3 : y < belt + 0.3 ? 0.6 : 1; TX.glow = y > 2.35 ? 1.1 : 0.6; }
    };
    const side = (/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ U, /** @type {number} */ V, /** @type {number} */ pu, /** @type {number} */ pv) => {
      const y = v + 0.3, R1 = rampOf(M.ramp);
      TX.joint = 0; TX.glow = 0; gCell = 1; gFlat = true; TX.seed = 0.4 + 0.2 * h2(Math.floor(u * pu / 3), Math.floor(v * pv / 2), seed);
      if (glassAt(u, y)) { if (lit) inside(u, y, pu); else { gRamp = RAMPS.NAVY; const g = (u * 1.3 + y * 2) % 1.9; TX.tone = g > 1.35 ? 2.6 : g > 1.1 ? 1.9 : 1.2; } return; }
      const t0 = top(u), arch = wheels.some((w) => Math.hypot(u - w, y - rw) < rw + 0.1 + 0.9 / pu);
      gRamp = R1; TX.tone = M.tone + (y > t0 - 1.3 / pv ? 1.2 : y > belt - 0.1 - 0.9 / pv && y <= belt - 0.1 ? 0.9 : y < 0.3 + Math.max(0.1, 1.2 / pv) ? -1.7 : y < belt * 0.62 ? -0.7 : 0.1);
      if (arch) TX.tone = M.tone - 1.6;
      if (kind === 'bus' && y > belt - 0.34 && y < belt - 0.16) { gRamp = RAMPS.PAPER; TX.tone = 1.6; }
      const doors = kind === 'bus' ? [5.2, 6.4, 9.4, 10.5] : kind === 'van' ? [L * 0.3, L * 0.63, L * 0.8 - 0.42] : [L * 0.3, L * 0.46, L * 0.68];
      if (pu > 9 && y > 0.42 && doors.some((q) => Math.abs(u - q) < 0.55 / pu)) TX.tone -= 1.1;
      if (pu > 14 && kind !== 'bus' && doors.slice(1).some((q) => u > q - 0.34 && u < q - 0.14) && Math.abs(y - belt + 0.2) < 0.7 / pv) { gRamp = RAMPS.STEEL; TX.tone = 4; }
    };
    const open = (/** @type {number} */ u, /** @type {number} */ v) => v + 0.3 < top(u) && v + 0.3 > P[0][1] && !wheels.some((w) => Math.hypot(u - w, v + 0.3 - rw) < rw + 0.06);
    for (const b of [-1, 1]) sp.face(at(0, b * W2, 0.3), ex, [0, 1, 0], L, hi - 0.28, { mat: body, n: ez.map((v) => v * b), cut: open, paint: side, shadow: false });
    // roof, glass and bonnet: one strip over the outline
    for (let i = 1; i < P.length; i++) {
      const a = P[i - 1], q = P[i], d = Math.hypot(q[0] - a[0], q[1] - a[1]), ev = [(q[0] - a[0]) / d, (q[1] - a[1]) / d], n = /** @type {V3} */ ([c * -ev[1], ev[0], s * -ev[1]]), steep = Math.abs(ev[1]) > 0.42, glass = steep && (a[1] + q[1]) / 2 > belt && (kind !== 'bus' || i > 3);
      sp.face(at(a[0], -W2, a[1]), ez, [c * ev[0], ev[1], s * ev[0]], W2 * 2, d, { mat: glass ? { k: 'plain', ramp: 'NAVY', tone: 2 } : body, n: n.map((v) => v), shadow: false, tone: glass ? 0 : n[1] > 0.7 ? 0.9 : 0 });
    }
    if (kind === 'bus') { sp.face(at(L + 0.005, -W2 + 0.12, 1.3), ez, [0, 1, 0], W2 * 2 - 0.24, 1.35, { mat: 'black', n: ex, shadow: false, ...(lit ? { paint: (/** @type {number} */ u, /** @type {number} */ v) => { TX.joint = 0; gCell = 1; TX.seed = 0.5; gRamp = v > 1.1 ? RAMPS.GLOW : RAMPS.SALT; TX.tone = v > 1.1 ? 2.4 : 1; TX.glow = v > 1.1 ? 1.2 : 0.6; } } : {}) }); }
    // what stops light and shows through the arches
    sp.box({ x: o.x, z: o.z, yaw, y: 0.25, w: L - 0.3, d: W2 * 2 - 0.3, h: belt - 0.35, mat: 'black' });
    for (const u of wheels) for (const b of [-1, 1]) {
      const q = at(u - rw, b * (W2 - 0.03), 0), n = /** @type {V3} */ (ez.map((v) => v * b));
      sp.face(q, ex, [0, 1, 0], rw * 2, rw * 2, { mat: 'black', n, both: true, shadow: false, cut: (/** @type {number} */ x, /** @type {number} */ y) => Math.hypot(x - rw, y - rw) < rw, paint: (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ U, /** @type {number} */ V, /** @type {number} */ pu) => {
        const e = Math.hypot(x - rw, y - rw) / rw, a = Math.atan2(y - rw, x - rw); TX.joint = 0; TX.glow = 0; gCell = 1; TX.seed = 0.5;
        if (e > 0.62) { gRamp = RAMPS.IRON; TX.tone = e > 0.86 && y > rw ? 2 : 1; } else if (e > 0.5) { gRamp = RAMPS.STEEL; TX.tone = 4.4; } else { gRamp = RAMPS.STEEL; TX.tone = e < 0.16 ? 4 : pu * rw > 5 && Math.cos(a * 5) < -0.1 ? 0.6 : 2.8; }
      } });
    }
    const big = kind === 'bus' ? 1.3 : 1, hl = kind === 'bus' ? 0.72 : 0.6, lampMat = (/** @type {string} */ r, /** @type {number} */ t) => ({ k: 'plain', ramp: r, tone: o.on ? t : 1 });
    for (const b of [-1, 1]) {
      sp.box({ ...pt(at(L - 0.02, b * (W2 - 0.24))), yaw, y: hl, w: 0.09, d: 0.32 * big, h: 0.16 * big, mat: lampMat('GLOW', 4), glow: o.on ? 2 : 0, shadow: false });
      sp.box({ ...pt(at(0.02, b * (W2 - 0.2))), yaw, y: hl + 0.06, w: 0.09, d: 0.26 * big, h: 0.17 * big, mat: lampMat('RED', 2.6), glow: o.on ? 1.3 : 0, shadow: false });
    }
  },
  /** signals over a street: a post, an arm, heads with one lamp lit; show: 'red' | 'amber' | 'green' */
  signal(/** @type {any} */ sp, /** @type {any} */ o) {
    const h = o.h ?? 5.2, arm = o.arm ?? 3.4, sg = Math.sign(arm), on = o.show ?? 'red', hang = [1, 0.58].map((k) => arm * k);
    sp.sprite({ x: o.x + arm / 2, z: o.z, w: Math.abs(arm) + 1, h: h + 0.4, paint(/** @type {any} */ pb, /** @type {number} */ W, /** @type {number} */ H, /** @type {number} */ s) {
      const x0 = Math.round(W / 2 - arm / 2 * s), I = RAMPS.IRON, t = Math.max(1, Math.round(0.12 * s)), y = Math.round(0.35 * s);
      pb.rect(x0 - (t >> 1), y, t, H, I[3]); pb.rect(x0 - t, H - Math.round(0.6 * s), t * 2, H, I[2]); pb.hline(x0, Math.round(x0 + arm * s), y, I[4]); if (t > 1) pb.hline(x0, Math.round(x0 + arm * s), y + 1, I[2]); pb.line(x0, Math.round(1.2 * s), Math.round(x0 + sg * 0.9 * s), y, I[2]);
      const bw = Math.max(6, Math.round(0.9 * s)), bh = Math.max(3, Math.round(0.34 * s)), C = [RAMPS.RED, RAMPS.GLOW, RAMPS.PINE];
      for (const a of hang) { const bx = Math.round(x0 + a * s) - (sg > 0 ? bw : 0), by = y - (bh >> 1); pb.rect(bx, by, bw, bh, I[1]); for (let i = 0; i < 3; i++) { const lit = ['red', 'amber', 'green'][i] === on, r = Math.max(1, bh - 2); pb.brush({ emis: lit ? 190 : 0 }); pb.rect(bx + 1 + Math.round(i * (bw - 1) / 3), by + 1, Math.min(r, Math.round(bw / 3) - 1), r, lit ? C[i][Math.min(3, C[i].length - 1)] : I[2]); } pb.brush({ emis: 0 }); }
    } });
    sp.lamp({ x: o.x + arm, y: h, z: o.z, color: on === 'red' ? 'red' : on === 'amber' ? 'amber' : 'crt', k: 0.7, r: 5, group: o.group, people: false, fixture: false });
  },
  /** a rowing boat drawn up on land, heeled over toward the viewer: clinker planks, a pale gunwale, thwarts, an oar */
  dinghy(/** @type {any} */ sp, /** @type {any} */ o) {
    const L = o.l ?? 3.6, R = rampOf(o.ramp ?? 'TIMBER'), K = rampOf(o.trim ?? 'SALT');
    sp.sprite({ x: o.x, z: o.z, w: L, h: 1.25, paint(/** @type {any} */ pb, /** @type {number} */ W, /** @type {number} */ H) {
      for (let x = 0; x < W; x++) {
        const t = x / (W - 1), e = Math.abs(t - 0.48) / 0.52, back = Math.round(H * (0.2 + 0.1 * (1 - e) - 0.2 * Math.pow(Math.max(0, t - 0.55) / 0.45, 2))), rail = Math.round(H * (0.52 - 0.5 * Math.pow(e, 3.2) * (t > 0.5 ? 1 : 0.55))), keel = Math.round(H * (1 - 0.72 * Math.pow(e, 3.4)));
        for (let y = back; y < rail; y++) pb.put(x, y, R[y - back < 1 ? 4 : y > rail - 3 ? 0 : 1]);                               // the inside
        for (let y = rail; y < keel; y++) { const k = (y - rail) / Math.max(1, keel - rail), p = Math.floor(k * 4), f = k * 4 - p; pb.brush({ ny: 0.3 }); pb.put(x, y, y === rail ? K[1] : R[clamp(3 - (p > 1 ? 1 : 0) - (f > 0.7 ? 1 : 0) + (h2(x >> 2, p, 4) > 0.8 ? 1 : 0), 0, 5)]); }
        pb.brush({ ny: 0 });
      }
      for (const k of [0.3, 0.55]) pb.rect(Math.round(W * k), Math.round(H * 0.34), Math.max(2, Math.round(W * 0.06)), Math.round(H * 0.16), R[4]);
      pb.line(Math.round(W * 0.2), Math.round(H * 0.36), Math.round(W * 0.66), Math.round(H * 0.08), R[5]);
    } });
  },
  /** long grass or reeds: blades that lean, a dark tuft near the lens or a light one far off */
  reeds(/** @type {any} */ sp, /** @type {any} */ o) {
    const R = rampOf(o.ramp ?? 'GRASS'), w = o.w ?? 1.4, h = o.h ?? 0.6, s0 = o.seed ?? 1, tn = o.step ?? 1;
    sp.sprite({ x: o.x, y: o.y ?? -0.05, z: o.z, w, h, paint(/** @type {any} */ pb, /** @type {number} */ W, /** @type {number} */ H) {
      const r = rng(s0), n = Math.max(5, Math.round(W / 2.4));
      for (let i = 0; i < n; i++) { const x = r() * W, k = 1 - Math.abs(x / W - 0.5) * 1.3, l = H * (0.35 + 0.65 * r()) * k, b = (r() - 0.45) * l * 0.55, c = R[clamp(Math.round(tn + r() * 1.6), 0, R.length - 1)]; for (let y = 0; y < l; y++) { const t = y / l, X = Math.round(x + b * t * t); pb.put(X, H - 1 - y, c); if (t < 0.45) pb.put(X + 1, H - 1 - y, R[clamp(tn, 0, R.length - 1)]); } }
    } });
  },
  /** a bench of slats, its front to the camera or away */
  bench(/** @type {any} */ sp, /** @type {any} */ o) { const { x, z } = o, w = o.w ?? 1.7, m = o.mat ?? 'wood'; sp.box({ x, z, y: 0.42, w, d: 0.42, h: 0.06, mat: m, tone: 0.5 }); sp.fence({ from: [x - w / 2, z + 0.22], to: [x + w / 2, z + 0.22], y: 0.5, h: 0.45, kind: 'rail', every: 3, t: 0.11, mat: m }); for (const i of [-1, 1]) sp.box({ x: x + i * (w / 2 - 0.16), z, w: 0.07, d: 0.4, h: 0.42, mat: 'iron', shadow: false }); },
  /** steel lockers in a row, doors ajar now and then */
  lockers(/** @type {any} */ sp, /** @type {any} */ o) { const n = o.n ?? 4, w = 0.42; for (let i = 0; i < n; i++) sp.box({ x: o.x + (i - (n - 1) / 2) * w, z: o.z, w: w - 0.02, d: 0.5, h: 1.85, mat: { k: 'plain', ramp: o.ramp ?? 'STEEL', tone: 2.6 }, tone: (h2(i, 3, o.seed ?? 1) - 0.5) * 0.8, shadow: i % 2 === 0, decals: { front: [{ kind: 'rect', u0: 0, u1: 0.03, v0: 0, v1: 1.85, mat: 'black', tone: 0 }, { kind: 'vent', u0: 0.1, u1: 0.3, v0: 1.45, v1: 1.66 }, { kind: 'rect', u0: 0.33, u1: 0.37, v0: 0.9, v1: 1.04, mat: 'ironLight', tone: 5 }] } }); },
  /** a small cart with two shelves */
  cart(/** @type {any} */ sp, /** @type {any} */ o) { const { x, z } = o, w = o.w ?? 0.9, d = 0.5; for (const y of [0.3, 0.82]) sp.box({ x, z, y, w, d, h: 0.05, mat: 'ironLight', tone: 0.6, shadow: y > 0.5 }); for (const i of [-1, 1]) for (const k of [-1, 1]) sp.box({ x: x + i * (w / 2 - 0.03), z: z + k * (d / 2 - 0.03), y: 0.06, w: 0.05, d: 0.05, h: 0.9, mat: 'ironLight', shadow: false }); sp.box({ x: x - w * 0.2, z, y: 0.87, w: 0.16, d: 0.16, h: 0.2, mat: 'paper', shadow: false }); sp.box({ x: x + w * 0.12, z: z + 0.05, y: 0.87, w: 0.24, d: 0.2, h: 0.09, mat: 'red', shadow: false }); },
  /** a drip stand: thin steel, a bag */
  drip(/** @type {any} */ sp, /** @type {any} */ o) { sp.sprite({ x: o.x, z: o.z, w: 0.6, h: 1.95, paint(/** @type {any} */ pb, /** @type {number} */ W, /** @type {number} */ H, /** @type {number} */ s) { const c = W >> 1, S = RAMPS.STEEL; pb.vline(c, 1, H - 2, S[4]); pb.hline(c - Math.round(0.14 * s), c + Math.round(0.14 * s), 1, S[5]); pb.hline(c - Math.round(0.24 * s), c + Math.round(0.24 * s), H - 1, S[3]); pb.rect(c + Math.max(1, Math.round(0.07 * s)), 2, Math.max(2, Math.round(0.13 * s)), Math.max(3, Math.round(0.3 * s)), RAMPS.SALT[2]); pb.vline(c + Math.round(0.13 * s), Math.round(0.35 * s), Math.round(1.05 * s), RAMPS.SALT[1]); } }); },
  /** a wooden frame across a passage: two props and a beam */
  timber(/** @type {any} */ sp, /** @type {any} */ o) { const t = o.t ?? 0.26, h = o.h ?? 3.6, w = o.w ?? 3, m = o.mat ?? 'plankDark'; for (const k of [-1, 1]) sp.box({ x: o.x + k * w / 2, z: o.z, w: t, d: t, h, mat: m, tone: 0.4 }); sp.box({ x: o.x, z: o.z, y: h - t, w: w + t * 3, d: t * 1.2, h: t, mat: m, tone: 0.8 }); },
  /** wires between two heights at one distance, hanging through */
  wires(/** @type {any} */ sp, /** @type {any} */ o) {
    const w = o.x1 - o.x0, sag = o.sag ?? 0.7, n = o.n ?? 2, h = Math.abs(o.y1 - o.y0) + sag + n * 0.25 + 0.3, lo = Math.min(o.y0, o.y1) - sag - n * 0.25;
    sp.sprite({ x: (o.x0 + o.x1) / 2, y: lo, z: o.z, w, h, paint(/** @type {any} */ pb, /** @type {number} */ W, /** @type {number} */ H, /** @type {number} */ s) {
      for (let k = 0; k < n; k++) { let py = -1; for (let x = 0; x < W; x++) { const u = x / (W - 1), y = Math.round(H - 1 - (o.y0 + (o.y1 - o.y0) * u - sag * 4 * u * (1 - u) - k * 0.25 - lo) * s); pb.put(x, y, RAMPS.IRON[1]); if (py >= 0) for (let j = Math.min(y, py); j < Math.max(y, py); j++) pb.put(x, j, RAMPS.IRON[1]); py = y; } }
    } });
  },
  /** a house with a pitched roof, a lit window and a door, at any angle */
  house(/** @type {any} */ sp, /** @type {any} */ o) {
    const { x, z } = o, w = o.w ?? 7, d = o.d ?? 5, h = o.h ?? 2.7, yaw = o.yaw ?? -0.45, rise = o.rise ?? 1.9, c = Math.cos(yaw), s = Math.sin(yaw), over = 0.5, at = (/** @type {number} */ a, /** @type {number} */ b, y = 0) => /** @type {V3} */ ([x + c * a - s * b, y, z + s * a + c * b]), mat = o.mat ?? 'log', lit = o.lit ?? 'GLOW';
    sp.box({ x, z, w, d, h, yaw, mat, decals: {
      front: [{ kind: 'door', u0: w * 0.56, u1: w * 0.56 + 0.95, v0: 0, v1: 2.05 }, { kind: 'window', u0: w * 0.16, u1: w * 0.16 + 1.4, v0: 0.95, v1: 2.05, lit }, ...(w > 6 ? [{ kind: 'window', u0: w * 0.78, u1: w * 0.78 + 1, v0: 0.95, v1: 2.05, lit: o.dark ? false : lit }] : [])],
      left: [{ kind: 'window', u0: d * 0.36, u1: d * 0.36 + 1.2, v0: 0.95, v1: 2.05, lit: o.dark ? false : lit }], right: [{ kind: 'window', u0: d * 0.36, u1: d * 0.36 + 1.2, v0: 0.95, v1: 2.05 }] } });
    const a = w / 2 + over, b = d / 2 + over, lo = h - rise * (over / (d / 2)), top = h + rise, roof = o.roof ?? 'shingle';
    sp.slope({ a: at(-a, -b, lo), b: at(a, -b, lo), c: at(a, 0, top), d: at(-a, 0, top), mat: roof, under: 'plankDark' }); sp.slope({ a: at(a, b, lo), b: at(-a, b, lo), c: at(-a, 0, top), d: at(a, 0, top), mat: roof, under: 'plankDark' });
    for (const k of [-1, 1]) { const g = at(k * w / 2, -d / 2, h), e = at(0, d / 2), q = at(0, -d / 2), ev = unit([e[0] - q[0], 0, e[2] - q[2]]); sp.face(g, ev, [0, 1, 0], d, rise, { mat, poly: [[0, 0], [d, 0], [d / 2, rise]], n: [c * k, 0, s * k], seed: 8 }); }
    if (o.chimney !== false) { const q = at(-w * 0.25, d * 0.12); sp.box({ x: q[0], z: q[2], y: h, w: 0.6, d: 0.6, h: rise + 0.7, yaw, mat: 'stone' }); }
    // what the windows throw on the ground
    const g = at(w * 0.16 + 0.7 - w / 2, -d / 2 - 0.25, 1.5); sp.lamp({ x: g[0], y: 1.5, z: g[2], kind: 'pane', dir: [s, -0.35, -c], color: 'lamp', k: 0.9, r: 7, shadow: false });
    if (o.porch !== false) { const p = at(w * 0.56 + 0.5 - w / 2, -d / 2 - 0.3); sp.lamp({ x: p[0], y: 2.35, z: p[2], kind: 'bulb', cord: 0, color: 'lamp', k: 0.9, r: 7 }); }
  },
  boat(/** @type {any} */ sp, /** @type {any} */ o) {
    const L = o.l ?? 7;
    sp.sprite({ x: o.x, y: o.y ?? -0.1, z: o.z, w: L, h: 4.4, paint(/** @type {any} */ pb, /** @type {number} */ W, /** @type {number} */ H, /** @type {number} */ s) {
      const S = RAMPS.SEA, T = RAMPS.STEEL, hu = Math.round(0.95 * s), y0 = H - hu;
      for (let y = y0; y < H; y++) { const k = (y - y0) / hu, a = Math.round(W * 0.03 + k * k * W * 0.07), b = Math.round(W * 0.97 - k * W * 0.13); pb.hline(a, b, y, k < 0.14 ? T[4] : k > 0.8 ? RAMPS.OXBLOOD[3] : S[3]); }
      const cw = Math.round(1.9 * s), cx = Math.round(W * 0.3), ch = Math.round(1.25 * s); pb.rect(cx, y0 - ch, cw, ch, T[3]); pb.rect(cx - 2, y0 - ch - 2, cw + 4, 2, T[4]);
      pb.brush({ emis: o.lit === false ? 0 : 90 }); for (let i = 0; i < 3; i++) pb.rect(cx + 2 + Math.round(i * (cw - 3) / 3), y0 - ch + Math.round(ch * 0.2), Math.max(1, Math.round(cw / 3) - 3), Math.max(1, Math.round(ch * 0.34)), o.lit === false ? RAMPS.NAVY[1] : RAMPS.GLOW[2]);
      pb.brush({ emis: 0 }); pb.vline(cx + cw + 3, 2, y0, T[2]); pb.line(cx + cw + 3, 4, W - 4, y0, T[1]);
    } });
  },
};

/**
 * What hangs on a wall between its openings: boards, radiators, hoses, vents, clocks, pipes, damp. L: metres of wall · busy: [[u0, u1]] taken by doors
 * and windows · h: its height · set: names to choose from · every: metres a thing has for itself. Same seed, same wall.
 */
export function dress(/** @type {number} */ L, /** @type {number[][]} */ busy, /** @type {number} */ h, /** @type {number} */ seed, set = ['board', 'radiator', 'hose', 'poster', 'switch', 'vent', 'pipe'], every = 1.25) {
  const SIZE = /** @type {Record<string, number[]>} */ ({ board: [1.5, 1.15, 2.05], radiator: [1.25, 0.14, 0.82], hose: [0.62, 0.95, 1.6], poster: [0.55, 1.25, 2], switch: [0.16, 1.25, 1.45], vent: [0.8, 2.35, 2.75], clock: [0.46, 2.15, 2.61], pipe: [0.13, 0, h], sign: [0.9, 2.2, 2.5], locker: [0.9, 0, 1.8] }), out = /** @type {any[]} */ ([]);
  for (let u = 0.9, i = 0; u < L - 0.6; i++) {
    const name = set[Math.floor(h2(i, seed, 71) * set.length)], [w, v0, v1] = SIZE[name] ?? SIZE.poster, a = u + h2(i, seed, 72) * 0.3, b = a + w;
    if (b < L - 0.25 && !busy.some((q) => a < q[1] + 0.2 && b > q[0] - 0.2)) { out.push({ kind: name, u0: a, u1: b, v0, v1: Math.min(v1, h), seed: i + seed, ...(name === 'sign' ? { lit: true, glowRamp: 'PINE' } : name === 'poster' && h2(i, seed, 73) > 0.6 ? { mat: 'sepia' } : {}) }); u = b + every * (0.35 + 0.8 * h2(i, seed, 74)); } else u += 0.35;
  }
  for (let u = 1.5; u < L; u += 5 + 4 * h2(Math.round(u), seed, 75)) out.unshift({ kind: 'damp', u0: u, u1: Math.min(L, u + 2.6), v0: h * 0.45, v1: h });
  return out;
}

/**
 * The two end walls of an inside. They stand where the camera comes to rest, so their near half is out of the picture and the far half closes the place
 * at an angle: no view past the set. x0, x1 metres · zn, zf from near to far.
 */
function ends(/** @type {any} */ sp, /** @type {number} */ x0, /** @type {number} */ x1, /** @type {number} */ zn, /** @type {number} */ zf, /** @type {any} */ q) {
  const d = zf - zn, busy = q.door === false ? [] : [[d - 2.2, d - 1.1]], D = (/** @type {number} */ k) => [...(q.dress ? dress(d, busy, q.y1, k, q.dress) : []), ...busy.map((b) => ({ kind: 'door', u0: b[0], u1: b[1], v0: 0, v1: 2.1, pane: true, lit: k % 2 === 0 }))], M = (/** @type {any[]} */ l) => l.map((e) => ({ ...e, u0: d - e.u1, u1: d - e.u0 }));
  sp.wall({ from: [x0, zn], to: [x0, zf], y1: q.y1, mat: q.mat, back: false, seed: 101, decals: D(q.seed ?? 6) }); sp.wall({ from: [x1, zf], to: [x1, zn], y1: q.y1, mat: q.mat, back: false, seed: 102, decals: M(D((q.seed ?? 6) + 1)) });
}
/** dark uprights close to the lens, one every few metres */
function uprights(/** @type {any} */ sp, /** @type {any} */ o, /** @type {number} */ first, /** @type {number} */ every, /** @type {any} */ q) {
  if (o.front === false) return;
  const W0 = sp.worldW / sp.ppm, z = sp.lane * (q.at ?? 0.6);
  for (let x = first, i = 0; x < W0 + 2; x += every, i++) { if (q.round) sp.post({ x, z, r: q.w / 2, h: q.h, sides: 10, mat: q.mat ?? 'iron' }); else sp.box({ x, z, w: q.w, d: q.d ?? q.w, h: q.h, mat: q.mat ?? 'iron' }); q.more?.(x, z, i); }
}

// ---- ready-made places -----------------------------------------------------------------------------------------------------------
/** Each takes the space and { dimensions in metres, materials, openings, add(space) }. They cover the whole chapter width. */
export const RIGS = {
  /**
   * A street across the picture: near pavement (the hero's), road, far pavement, houses with side faces and gaps, towers, skyline.
   * road: its width · near, far: pavements · set: materials of the houses · gap: chance of a side street · wet 0..1 · lamps: every n metres · tall: storeys
   */
  street(/** @type {any} */ sp, /** @type {any} */ o = {}) {
    const s = o.seed ?? sp.seed, r = rng(s + 5), L = sp.lane, z0 = L + (o.near ?? 1.7), road = o.road ?? 7.5, z1 = z0 + road, z2 = z1 + (o.far ?? 2.6), wet = o.wet ?? 0.5, [a, b] = sp.span(z2 + 30, 6), set = o.set ?? ['tenement', 'tenementB', 'institute', 'tenement'];
    sp.sky({ glow: 0.5, clouds: 0.5, ...o.sky });
    sp.floor({ x0: a, x1: b, z0: 0.5, z1: z0, y: 0, mat: o.pavement ?? 'paving', wet: wet * 0.8 });
    sp.floor({ x0: a, x1: b, z0, z1, y: 0, mat: o.ground ?? 'asphalt', wet }); sp.box({ x: (a + b) / 2, z: z0, w: b - a, d: 0.22, h: 0.05, mat: 'stone', tone: 1, shadow: false });
    for (let x = Math.floor(a / 4) * 4; x < b; x += 4) sp.face([x, 0.008, (z0 + z1) / 2 - 0.09], [1, 0, 0], [0, 0, 1], 2.1, 0.18, { mat: 'cloth', n: [0, 1, 0], shadow: false, tone: -1.4 });
    sp.floor({ x0: a, x1: b, z0: z1, z1: z2 + 60, y: 0, mat: o.pavement ?? 'paving', wet: wet * 0.5 }); sp.box({ x: (a + b) / 2, z: z1 + 0.1, w: b - a, d: 0.25, h: 0.14, mat: 'stone', tone: 1, shadow: false });
    // houses: no two alike in width, height, distance and angle
    for (let x = a; x < b;) {
      const w = 7 + Math.round(r() * 5) * 1.4, st = 3 + Math.floor(r() * (o.tall ?? 4)), m = set[Math.floor(r() * set.length)], M = MATERIALS[m], h = st * (M.storey ?? 3) + 0.5, back = r() > 0.6 ? 1.5 + r() * 3 : 0, d = 13 + r() * 5, yaw = r() > 0.62 ? (r() - 0.5) * 0.7 : 0, cx = x + w / 2, z = z2 + back + d / 2 + Math.abs(Math.sin(yaw)) * w / 2, lit = r() > 0.3, sh = Math.round(w * 0.34 * 10) / 10, G = r() > 0.72 ? 'TAB_GLOW' : 'GLOW';
      const shop = lit ? [{ kind: 'window', u0: 0.7, u1: 0.7 + sh, v0: 0.5, v1: 2.5, lit: G, glow: 1.5, mat: 'iron' }, { kind: 'rect', u0: 0.4, u1: 1 + sh, v0: 2.55, v1: 3.05, mat: 'red', tone: 2 }] : [{ kind: 'window', u0: 0.7, u1: 0.7 + sh, v0: 0.5, v1: 2.4, mat: 'iron' }];
      sp.box({ x: cx, z, w, d, h, yaw, mat: m, top: 'asphalt', decals: { front: [{ kind: 'rect', u0: 0, u1: w, v0: 0, v1: 3.1, mat: M.over ?? 'concrete', tone: 1.6 }, ...shop, { kind: 'door', u0: w * 0.62, u1: w * 0.62 + 1.1, v0: 0, v1: 2.2, pane: true, lit: r() > 0.5 }, ...(r() > 0.5 ? [{ kind: 'sign', u0: w * 0.82, u1: w * 0.82 + 0.7, v0: 3.3, v1: 6, lit: true, glowRamp: r() > 0.5 ? 'RED' : 'TAB_GLOW', seed: Math.floor(x) }] : [])] } });
      if (lit) { const c = Math.cos(yaw), q = Math.sin(yaw), u = 0.7 + sh / 2 - w / 2, f0 = -d / 2 - 0.3; sp.lamp({ x: cx + c * u - q * f0, y: 1.6, z: z + q * u + c * f0, kind: 'pane', dir: [q, -0.3, -c], color: G === 'GLOW' ? 'lamp' : 'tab', k: 1, r: 8, shadow: false }); }
      if (r() > 0.5) sp.box({ x: cx + w * 0.2, z, y: h, w: 2.2, d: 2, h: 1.7, mat: 'rust' });
      const gap = r() < (o.gap ?? 0.4) ? 4.5 + r() * 4 : 0;
      // a side street that leads away: its kerbs, its own row of lamps
      if (gap) { const q = x + w + gap / 2; sp.floor({ x0: q - gap / 2 + 1, x1: q + gap / 2 - 1, z0: z2 - 0.1, z1: z2 + 60, y: 0.01, mat: o.ground ?? 'asphalt', wet }); for (const k of [-1, 1]) sp.box({ x: q + k * (gap / 2 - 1), z: z2 + 15, w: 0.16, d: 30, h: 0.14, mat: 'stone', tone: 1.4, shadow: false }); if (q > -8 && q < sp.worldW / sp.ppm + 8) for (const [dz, k] of [[7, 1], [19, -1]]) KIT.lampPost(sp, { x: q + k * (gap / 2 - 0.7), z: z2 + dz, h: 5.4, color: k > 0 ? o.lamp : o.lamp2 ?? 'cold', k: 1.4, r: 9 }); }
      x += w + (gap || 0.02);
    }
    const [c, e] = sp.span(z2 + 55, 4);
    for (let x = c; x < e; x += 9 + r() * 15) { const h = 26 + r() * 34, w = 9 + r() * 7; sp.box({ x, z: z2 + 34 + r() * 30, w, d: w, h, yaw: (r() - 0.5) * 1.2, mat: r() > 0.5 ? 'tower' : 'office', shadow: false }); }
    sp.ridge({ z: 150, h: 42, kind: 'city', lit: 0.16 });
    const every = o.lamps ?? 12, off = o.lampAt ?? 5;
    for (let x = Math.floor(a / every) * every + off; x < b; x += every) { KIT.lampPost(sp, { x, z: z0 - 0.35, h: 4.9, arm: 0, color: o.lamp, k: 1.5, r: 9 }); KIT.lampPost(sp, { x: x + every * 0.45, z: z1 + 0.5, h: 5.6, arm: -1, color: o.lamp2 ?? 'cold', k: 1.5, r: 11 }); }
    KIT.wires(sp, { x0: a, x1: b, y0: 7.2, y1: 7.4, z: z1 + 0.4, sag: 0.9 });
    // crossings: bars over the road, signals on an arm, wires that run slantwise over the street to the houses
    for (const X of o.crossings ?? [sp.worldW / sp.ppm * 0.42]) {
      for (let z = z0 + 0.35; z < z1 - 0.3; z += 0.95) sp.face([X - 1.7, 0.012, z], [1, 0, 0], [0, 0, 1], 3.4, 0.48, { mat: 'cloth', n: [0, 1, 0], shadow: false, tone: -0.9 });
      KIT.signal(sp, { x: X + 2.6, z: z1 + 0.5, arm: -4.4, h: 5.3, show: o.show ?? 'red' });
      for (const [q, y] of [[-5, 6.4], [1.5, 6.9]]) sp.wire({ from: [X + q, y, z0 - 0.4], to: [X + q + 7, y + 1.6, z2 + 1], sag: 0.7 });
    }
    if (o.trees !== false) for (let x = a + 6; x < b; x += 15 + r() * 9) KIT.tree(sp, { x, z: z1 + 1.1, h: 5 + r() * 2, seed: Math.floor(x * 3) });
    if (o.front !== false) for (let x = a + 1; x < b; x += 5.2 + Math.floor(r() * 3) * 2.6) { KIT.bollard(sp, { x, z: L * 0.66, h: 0.9, r: 0.13 }); if (r() > 0.55) KIT.bollard(sp, { x: x + 1.5, z: L * 0.66, h: 0.9, r: 0.13 }); }
    o.add?.(sp);
    return { z0, z1, z2 };
  },
  /**
   * Rooms side by side, the near wall taken away: back wall with doors into lit second rooms, side walls, ceiling, floor.
   * w: one room · d: from the lane to the back wall · h · walls, floor, ceiling · doors, windows: per room, metres from its left wall · second: lit room behind
   */
  room(/** @type {any} */ sp, /** @type {any} */ o = {}) {
    const L = sp.lane, h = o.h ?? 3.4, zb = L + (o.d ?? 3.6), zf = 0.6, W0 = sp.worldW / sp.ppm, n = Math.max(1, Math.round(W0 / (o.w ?? 9.5))), w = W0 / n, wall = o.walls ?? 'ward', fl = o.floor ?? 'tileFloor', col = o.lamp ?? 'fluor', zc = zb + 0.22 + (o.second?.d ?? 4.2), cut = o.cut ?? 1.1;
    const open = o.end === false, xa = open ? -6 : 0, xb = open ? W0 + 6 : W0, set = o.dress === false ? null : o.dress ?? ['board', 'radiator', 'poster', 'switch', 'vent', 'clock', 'hose'];
    sp.floor({ x0: xa, x1: xb, z0: 0.4, z1: zb, mat: fl, wet: o.wet }); sp.ceiling({ x0: xa, x1: xb, z0: zf, z1: zb, y: h, mat: o.ceiling ?? 'ceiling' });
    if (!open) ends(sp, 0, W0, zf, zb, { y1: h, mat: wall, dress: set });
    // ducts and a beam under the ceiling: lines that lead back
    if (o.duct !== false) { sp.box({ x: W0 / 2, z: zb - 0.5, y: h - 0.42, w: xb - xa, d: 0.34, h: 0.3, mat: 'ironLight', tone: -0.9, shadow: false }); for (let x = w / 2; x < W0; x += w) sp.box({ x, z: (zf + zb) / 2, y: h - 0.16, w: 0.3, d: zb - zf, h: 0.16, mat: o.ceiling ?? 'ceiling', tone: -0.3, shadow: false }); }
    for (let i = 0; i < n; i++) {
      const x0 = i * w, holes = [], doors = o.doors ?? [w * 0.3], wins = o.windows ?? [];
      for (const d of doors) holes.push({ at: d, w: 1.15, h: 2.15, kind: 'door', jamb: o.jamb ?? 'wood' });
      for (const d of wins) holes.push({ at: d, w: 1.5, h: 1.5, y0: 1, kind: 'window', jamb: o.jamb ?? 'wood' });
      sp.wall({ from: [x0, zb], to: [x0 + w, zb], y1: h, mat: wall, holes, seed: 40 + i, decals: o.decals?.[i % (o.decals.length || 1)] ?? (set ? dress(w, holes.map((q) => [q.at - q.w / 2, q.at + q.w / 2]), h - 0.5, sp.seed * 5 + i, set, 1.6) : undefined) });
      // the wall between two rooms, cut off behind the lane so that one can walk past it; its end shows how thick it is
      if (i > 0 || open) { const t = 0.22, z = L + cut; sp.wall({ from: [x0 + t / 2, z], to: [x0 + t / 2, zb], y1: h, mat: wall, back: false, seed: 70 + i }); sp.wall({ from: [x0 - t / 2, zb], to: [x0 - t / 2, z], y1: h, mat: wall, back: false, seed: 80 + i }); sp.wall({ from: [x0 - t / 2, z], to: [x0 + t / 2, z], y1: h, mat: 'wood', back: false }); }
      if (o.second !== false) {
        const S = o.second ?? {};
        sp.floor({ x0, x1: x0 + w, z0: zb, z1: zc, mat: S.floor ?? fl }); sp.ceiling({ x0, x1: x0 + w, z0: zb + 0.22, z1: zc, y: h, mat: 'ceiling' });
        sp.wall({ from: [x0, zc], to: [x0 + w, zc], y1: h, mat: S.walls ?? 'green', back: false, seed: 90 + i, decals: [{ kind: 'window', u0: (doors[0] ?? w / 2) + 0.5, u1: (doors[0] ?? w / 2) + 1.9, v0: 1.1, v1: 2.4 }] }); sp.wall({ from: [x0, zb + 0.22], to: [x0, zc], y1: h, mat: S.walls ?? 'green' }); sp.wall({ from: [x0 + w, zc], to: [x0 + w, zb + 0.22], y1: h, mat: S.walls ?? 'green' });
        sp.lamp({ x: x0 + (doors[0] ?? w / 2) + 0.3, y: h - 0.55, z: (zb + zc) / 2, kind: 'bulb', cord: 0.5, color: S.lamp ?? 'lamp', k: S.k ?? 1.5, r: 7.5, group: S.group, people: false });
        S.add?.(sp, x0, zb, zc);
      }
      const nl = o.lampsPerRoom ?? 2;
      for (let j = 0; j < nl; j++) sp.lamp({ x: x0 + w * (j + 0.5) / nl, y: h - 0.16, z: L - 0.25, kind: 'tube', len: 1.5, color: col, k: o.k ?? 0.85, r: 7.5, group: o.group, flicker: o.flicker?.[i * nl + j] });
      o.add?.(sp, x0, i, { zb, w, h });
    }
    uprights(sp, o, w * 0.06, w * 0.94, { w: 0.17, h, round: true, mat: 'iron', at: 0.58, more: (/** @type {number} */ x, /** @type {number} */ z) => sp.post({ x: x + 0.26, z, r: 0.05, h, sides: 6, mat: 'iron' }) });
    return { zb, zc, w, n, h };
  },
  /**
   * Long corridors that run away from the camera. The hero is in the cross passage; at: metres of their middles (default one in mid-world,
   * more in a wide one) · w, h, len · doors: every n metres on both sides · end: 'door' | 'window' | 'dark' · lamps: every n metres · dead: lamps that are out
   */
  corridor(/** @type {any} */ sp, /** @type {any} */ o = {}) {
    const L = sp.lane, w = o.w ?? 3.6, h = o.h ?? 3.1, len = o.len ?? 30, zb = L + (o.cross ?? 1.5), ze = zb + len, W0 = sp.worldW / sp.ppm, pitch = o.pitch ?? 8.6, n = Math.max(1, Math.round(W0 / pitch)), at = o.at ?? Array.from({ length: n }, (_, i) => (W0 * (i + 0.5)) / n), wall = o.walls ?? 'hallway', fl = o.floor ?? 'lino', col = o.lamp ?? 'fluor', ev = o.lamps ?? 4.6, de = o.doors ?? 4.2, dead = o.dead ?? [3];
    const open = o.end0 === false, xa = open ? -5 : 0, xb = open ? W0 + 5 : W0, set = o.dress === false ? null : o.dress ?? ['board', 'radiator', 'hose', 'poster', 'vent', 'switch', 'clock'];
    sp.floor({ x0: xa, x1: xb, z0: 0.4, z1: zb, mat: fl, wet: o.wet ?? 0.3 }); sp.ceiling({ x0: xa, x1: xb, z0: 0.5, z1: zb, y: h, mat: 'ceiling' });
    if (!open) ends(sp, 0, W0, 0.5, zb, { y1: h, mat: wall, door: false });
    const front = (/** @type {number} */ l, /** @type {number} */ i) => { const m = l > 2.4 ? [[l * 0.5 - 0.5, l * 0.5 + 0.5]] : []; return [...(set ? dress(l, m, h - 0.4, sp.seed * 3 + i * 7, set, 0.8) : []), ...m.map((q) => ({ kind: 'door', u0: q[0], u1: q[1], v0: 0, v1: 2.1, pane: true, lit: i % 2 === 1 })), { kind: 'pipe', u0: 0, u1: l, v0: h - 0.34, v1: h - 0.2 }, { kind: 'pipe', u0: 0, u1: l, v0: h - 0.54, v1: h - 0.45, mat: 'rust' }]; };
    let x = xa;
    for (let i = 0; i < at.length; i++) {
      const a = at[i] - w / 2, b = at[i] + w / 2;
      sp.wall({ from: [x, zb], to: [a, zb], y1: h, mat: wall, back: false, seed: 30 + i, decals: o.decals?.(a - x, i) ?? front(a - x, i) }); x = b;
      sp.floor({ x0: a, x1: b, z0: zb, z1: ze, mat: fl, wet: o.wet ?? 0.3 }); sp.ceiling({ x0: a, x1: b, z0: zb, z1: ze, y: h, mat: 'ceiling' });
      const dl = [], dr = [];
      for (let z = 1.4; z < len - 1.5; z += de) { const k = h2(Math.round(z * 10), i, sp.seed); dl.push({ kind: 'door', u0: z, u1: z + 1, v0: 0, v1: 2.1, pane: true, lit: k > 0.72 }, ...(k < 0.4 ? [{ kind: 'board', u0: z + 1.6, u1: z + 2.9, v0: 1.15, v1: 2 }] : k < 0.7 ? [{ kind: 'radiator', u0: z + 1.6, u1: z + 2.8, v0: 0.14, v1: 0.82 }] : [{ kind: 'hose', u0: z + 1.9, u1: z + 2.5, v0: 0.95, v1: 1.6 }])); dr.push(...(k > 0.45 ? [{ kind: 'poster', u0: len - z - 3.2, u1: len - z - 2.7, v0: 1.25, v1: 2 }] : [{ kind: 'vent', u0: len - z - 3.5, u1: len - z - 2.7, v0: 2.1, v1: 2.5 }]), { kind: 'door', u0: len - z - 2, u1: len - z - 1, v0: 0, v1: 2.1, pane: true, lit: k < 0.2 }); }
      for (const q of [dl, dr]) q.push({ kind: 'pipe', u0: 0, u1: len, v0: h - 0.34, v1: h - 0.2 }, { kind: 'pipe', u0: 0, u1: len, v0: h - 0.54, v1: h - 0.45, mat: 'rust' });
      sp.wall({ from: [a, zb], to: [a, ze], y1: h, mat: wall, decals: dl, back: false, seed: 50 + i }); sp.wall({ from: [b, ze], to: [b, zb], y1: h, mat: wall, decals: dr, back: false, seed: 60 + i });
      const end = o.end ?? 'window';
      sp.wall({ from: [a, ze], to: [b, ze], y1: h, mat: wall, back: false, decals: end === 'window' ? [{ kind: 'window', u0: w / 2 - 0.9, u1: w / 2 + 0.9, v0: 0.9, v1: 2.5, lit: 'RAIN', glow: 1.1 }] : end === 'door' ? [{ kind: 'door', u0: w / 2 - 0.9, u1: w / 2 + 0.9, v0: 0, v1: 2.2, pane: true, lit: true }] : [] });
      for (let z = 1, j = 0; z < len; z += ev, j++) if (!dead.includes(j)) sp.lamp({ x: at[i], y: h - 0.1, z: zb + z, kind: 'tube', along: 'z', len: 1.3, color: col, k: 0.8, r: 5.2, group: o.group, flicker: o.flicker && o.flicker[j], people: j < 1 });
      o.add?.(sp, at[i], { a, b, zb, ze, h, i });
    }
    if (xb > x) sp.wall({ from: [x, zb], to: [xb, zb], y1: h, mat: wall, back: false, seed: 39, decals: o.decals?.(xb - x, at.length) ?? front(xb - x, at.length) });
    uprights(sp, o, at[0] - w * 1.05, o.pitch ?? W0 / at.length, { w: 0.2, h, round: true, mat: 'iron', at: 0.6, more: (/** @type {number} */ x, /** @type {number} */ z) => sp.post({ x: x + 0.24, z, r: 0.06, h, sides: 6, mat: 'iron' }) });
    for (let k = 0; k < at.length - (at.length > 1 ? 1 : 0); k++) { const X = at.length > 1 ? (at[k] + at[k + 1]) / 2 : at[0]; if (at.length > 1) sp.lamp({ x: X, y: h - 0.1, z: L - 0.4, kind: 'tube', len: 1.4, color: col, k: 0.75, r: 6, group: o.group }); }
    return { zb, ze, at, w, h };
  },
  /** A great hall: rows of columns, tall windows that throw light on the floor, a far wall with a gallery. */
  hall(/** @type {any} */ sp, /** @type {any} */ o = {}) {
    const L = sp.lane, h = o.h ?? 8.5, d = o.d ?? 13, zb = L + d, W0 = sp.worldW / sp.ppm, open = o.end === false, a = open ? -12 : 0, b = open ? W0 + 12 : W0, bay = (b - a) / Math.max(1, Math.round((b - a) / (o.bay ?? 4.6))), wall = o.walls ?? 'stone', day = o.sun !== false;
    sp.floor({ x0: a, x1: b, z0: 0.4, z1: zb, mat: o.floor ?? 'marble', wet: o.wet ?? 0.4 }); sp.ceiling({ x0: a, x1: b, z0: 0.6, z1: zb, y: h, mat: o.ceiling ?? 'plankDark' });
    const holes = []; for (let x = bay / 2; x < b - a; x += bay) holes.push({ at: x, w: 1.9, h: 4.2, y0: 3.3, kind: 'window', depth: 0.5, jamb: 'stone', lit: o.glass ?? 'RAIN', glow: o.glow ?? 1.1 });
    sp.wall({ from: [a, zb], to: [b, zb], y1: h, mat: wall, holes, decals: holes.map((q) => ({ kind: 'door', u0: q.at - 0.9, u1: q.at + 0.9, v0: 0, v1: 2.4 })).filter((_, i) => i % 3 === 1) });
    if (!open) for (const k of [0, 1]) {                       // the end walls: two tall windows each, a great door
      const X = k ? W0 : 0, z0 = 0.5, D = zb - z0, hs = [[D - 3.2, 1.9], [D - 8.4, 1.9]].map(([q, w]) => ({ at: k ? D - q : q, w, h: 4.2, y0: 3.3, kind: 'window', depth: 0.5, jamb: 'stone', lit: o.glass ?? 'RAIN', glow: o.glow ?? 0.9 }));
      const dr = D - 5.8; sp.wall({ from: k ? [X, zb] : [X, z0], to: k ? [X, z0] : [X, zb], y1: h, mat: wall, seed: 61 + k, holes: hs, decals: [{ kind: 'door', u0: (k ? D - dr : dr) - 0.95, u1: (k ? D - dr : dr) + 0.95, v0: 0, v1: 2.7 }] });
    }
    uprights(sp, o, bay * 0.55, bay * 2, { w: 0.42, h, round: true, mat: 'iron', at: 0.56 });
    for (let x = a + bay; x < b - 0.5; x += bay) for (const z of [L + 2.6, L + 7.6]) { sp.box({ x, z, w: 1, d: 1, h: 0.5, mat: 'stone', tone: 0.6 }); sp.post({ x, z, y: 0.5, r: 0.34, h: h - 1.1, sides: 10, mat: o.column ?? { k: 'plain', ramp: 'STONE', tone: 3.2 } }); sp.box({ x, z, y: h - 0.6, w: 1.1, d: 1.1, h: 0.6, mat: 'stone', tone: 0.6 }); }
    for (let x = a + bay; x < b - 0.5; x += bay) sp.box({ x, z: L + 5, y: h - 0.9, w: 0.4, d: d * 1.4, h: 0.5, mat: 'plankDark', shadow: false });
    if (day) for (let x = a + bay / 2; x < b; x += bay) sp.lamp({ x, y: 5.4, z: zb - 0.3, kind: 'pane', dir: unit([0.1, -0.55, -0.8]), color: o.light ?? 'moon', k: 0.95, r: 14 });
    for (let x = bay; x < W0; x += bay * 2) sp.lamp({ x, y: 4.4, z: L + 1.2, kind: 'bulb', cord: 3.6, color: o.lamp ?? 'lamp', k: 1.6, r: 9, group: o.group });
    o.add?.(sp, { zb, h });
    return { zb, h };
  },
  /** Open ground before a wood: a path, a fence, houses at an angle, trees in depth, hills. house: one or a list of KIT.house options */
  yard(/** @type {any} */ sp, /** @type {any} */ o = {}) {
    const L = sp.lane, r = rng((o.seed ?? sp.seed) + 9), W0 = sp.worldW / sp.ppm, [a, b] = sp.span(70, 4), g = o.ground ?? 'grass', houses = [o.house ?? { x: W0 * 0.5, z: L + 8 }].flat().filter(Boolean), fol = o.ramp ?? 'FOLIAGE';
    sp.sky({ moon: [0.8, 0.12], ...o.sky });
    sp.floor({ x0: a, x1: b, z0: 0.4, z1: 90, mat: g, wet: o.wet });
    if (o.path !== false) { sp.face([a, 0.01, L - 0.7], [1, 0, 0], [0, 0, 1], b - a, 1.9, { mat: o.pathMat ?? 'soil', n: [0, 1, 0], tu: a, shadow: false, seed: 4 }); for (const q of houses) { const c = q.yaw ?? -0.45; sp.face([q.x + 0.2, 0.01, L + 1], [1, 0, 0], unit([Math.sin(c) * 0.4, 0, 1]), 1.5, q.z - L - 2.4, { mat: o.pathMat ?? 'soil', n: [0, 1, 0], shadow: false, seed: 4 }); } }
    sp.ridge({ z: 130, h: 26, kind: 'hills', seed: 4 }); sp.ridge({ z: 62, h: 13, kind: 'forest', seed: 6, mat: { k: 'rough', ramp: fol, tone: 1.4, cw: 3, ch: 2, vary: 1.2, marks: 0.05 } });
    for (const q of houses) KIT.house(sp, q);
    const free = (/** @type {number} */ x, /** @type {number} */ z) => houses.every((q) => Math.abs(x - q.x) > (q.w ?? 7) / 2 + 2.2 || z > q.z + 4);
    for (const [z, step, hh] of o.woods ?? [[L + 26, 2.6, 11], [L + 18, 4, 10], [L + 12, 6.5, 9], [L + 6, 13, 8.5]]) { const [c, e] = sp.span(z, 2); for (let x = c + r() * step; x < e; x += step * (0.6 + r() * 0.9)) { const Z = z + (r() - 0.5) * 2.4, cap = o.tall ? 99 : (sp.eye + (sp.horizon - 50) * Z / sp.f) * (0.72 + 0.28 * r()); if (free(x, Z)) (r() > (o.broad ?? 0.2) ? KIT.pine : KIT.tree)(sp, { x, z: Z, h: Math.min(cap, hh * (0.75 + r() * 0.5)), ramp: fol, seed: Math.floor(r() * 9999) }); } }
    if (o.fence !== false) sp.fence({ from: [a, L + 2.9], to: [b, L + 2.9], h: 1.05, every: 2.1, mat: 'wood', t: 0.09 });
    if (o.lamps !== false) for (let x = o.lampAt ?? 3; x < W0 + 2; x += o.lamps ?? 11) KIT.lampPost(sp, { x, z: L + 1.9, h: 3.9, color: o.lamp, k: 1.2, r: 8 });
    if (o.sun !== false) sp.lamp({ kind: 'sun', dir: o.sun ?? [-0.55, -0.62, -0.3], color: o.light ?? 'moon', k: o.sunK ?? 0.28 });
    if (o.front !== false) { const [c, e] = sp.span(L * 0.5, 1); for (let x = c; x < e; x += 5.5 + r() * 5) { KIT.pine(sp, { x, z: L * 0.5, h: 5.2 * (0.9 + r() * 0.3), y: -1.1, ramp: fol, dark: 1, seed: Math.floor(x * 5) + 3 }); if (o.front === 'few') x += 7; } for (let x = c + 2; x < e; x += 2.2 + r() * 4) KIT.reeds(sp, { x, z: L * 0.56, w: 1.5, h: 0.5 + r() * 0.5, ramp: o.grassRamp ?? 'GRASS', seed: Math.floor(x * 7) }); }
    o.add?.(sp);
  },
  /** A beach: sand, surf, water to the horizon, a far shore; pier: metres of x; boats */
  shore(/** @type {any} */ sp, /** @type {any} */ o = {}) {
    const L = sp.lane, r = rng((o.seed ?? sp.seed) + 3), W0 = sp.worldW / sp.ppm, zw = L + (o.beach ?? 4.2), [a, b] = sp.span(190, 2);
    sp.sky({ moon: [0.3, 0.2], clouds: 0.4, ...o.sky });
    sp.floor({ x0: a, x1: b, z0: 0.4, z1: zw, mat: o.ground ?? 'sand' }); sp.floor({ x0: a, x1: b, z0: zw, z1: 190, y: 0, mat: 'water', wet: 0.62 }); sp.face([a, 0.006, zw - 0.9], [1, 0, 0], [0, 0, 1], b - a, 0.9, { mat: o.ground ?? 'sand', n: [0, 1, 0], wet: 0.9, tone: -1, shadow: false });
    for (const [z, d, k] of [[zw - 1.1, 1.5, 1], [zw + 0.9, 1.3, 2], [zw + 3.4, 1.6, 3], [zw + 8, 2.4, 2]]) sp.face([a, 0.012, z], [1, 0, 0], [0, 0, 1], b - a, d, { mat: 'foam', n: [0, 1, 0], shadow: false, cut: (/** @type {number} */ u, /** @type {number} */ v) => { const m = d * (0.12 + 0.76 * noise(u * 0.22, k, 40 + k)), e = Math.abs(v - m), w = (0.07 + 0.12 * noise(u * 0.7, k, 50)) * (k === 1 ? 1.3 : 1); return (e < w && noise(u * 0.5, 3, 60 + k) > 0.2 + k * 0.1) || (v < m && v > m - 0.4 && noise(u * 1.6, v * 5, 66 + k) > 0.7); } });
    if (o.far !== false) sp.ridge({ z: 180, h: 20, kind: 'hills', seed: 5, y: -1 });
    // a headland that comes in from the side with a light on it, and a low skerry before it
    if (o.head !== false) {
      const Z = 40, k = o.head ?? 0.86, [c, e] = sp.span(Z, 0), X = c + (e - c) * k, l = 20, hh = (/** @type {number} */ u) => 5 * Math.pow(clamp(u / l, 0, 1), 0.7) * (0.8 + 0.35 * noise(u * 0.35, 1, 8)) + 0.4 * noise(u * 1.4, 2, 9);
      sp.face([X - l * 0.55, -0.6, Z], [1, 0, 0], [0, 1, 0], l + 60, 13, { mat: { k: 'rock', ramp: 'SLATE', tone: 1.6, cw: 2, ch: 1, vary: 1.2, joint: 0.8 }, both: true, n: [0, 0, -1], shadow: false, cut: (/** @type {number} */ u, /** @type {number} */ v) => v < hh(u) });
      const Y = hh(l * 0.55 + 3) - 1, T = X + 3;
      for (let i = 0; i < 4; i++) sp.post({ x: T, y: Y + i * 1.5, z: Z + 1, r: 0.85 - i * 0.06, h: 1.5, sides: 8, mat: i % 2 ? 'red' : { k: 'plain', ramp: 'PLASTER', tone: 4 } });
      sp.post({ x: T, y: Y + 6, z: Z + 1, r: 0.9, h: 0.25, sides: 8, mat: 'iron' }); sp.box({ x: T, y: Y + 6.25, z: Z + 1, w: 1, d: 1, h: 0.9, mat: { k: 'plain', ramp: 'GLOW', tone: 3.6 }, glow: 2, shadow: false }); sp.post({ x: T, y: Y + 7.15, z: Z + 1, r: 0.8, h: 0.4, sides: 8, mat: 'red' });
      sp.box({ x: T + 3.4, y: Y - 0.3, z: Z + 2, w: 3, d: 2, h: 1.7, mat: 'plaster', decals: { front: [{ kind: 'window', u0: 0.5, u1: 1.2, v0: 0.7, v1: 1.3, lit: 'GLOW' }] } });
      sp.lamp({ x: T, y: Y + 6.7, z: Z, color: 'head', k: 2, r: 22, fixture: false, people: false });
    }
    const px = o.pier ?? W0 * 0.62;
    if (px !== false) { sp.box({ x: px, z: zw + 7, y: 0.75, w: 2.6, d: 17, h: 0.16, mat: 'deck' }); for (let z = zw - 1; z < zw + 15; z += 2.6) for (const k of [-1.2, 1.2]) sp.post({ x: px + k, z, r: 0.11, h: 1.5, sides: 6, mat: 'plankDark' }); for (const z of [zw + 1.2, zw + 7.5, zw + 14]) KIT.lampPost(sp, { x: px + 1.1, z, h: 4.2, k: 1.5, r: 9 }); }
    for (const q of o.boats ?? [{ x: W0 * 0.25, z: zw + 16 }]) KIT.boat(sp, q);
    for (let x = a; x < b && x < W0 + 20; x += 2.4 + r() * 5) if (x > -14) { const s = 0.3 + r() * 0.8, z = L + 1.5 + r() * 2.2; KIT.rock(sp, { x, z, w: s * 1.9, seed: Math.floor(r() * 999) }); }
    if (o.sun !== false) sp.lamp({ kind: 'sun', dir: o.sun ?? [0.5, -0.6, -0.3], color: o.light ?? 'moon', k: o.sunK ?? 0.4 });
    // what the tide left: a rowing boat on its side, posts of an old groyne that lead into the water
    if (o.wreck !== false) { KIT.dinghy(sp, { x: o.wreck ?? W0 * 0.42, z: L + 2.4 }); for (let i = 0; i < 9; i++) sp.post({ x: W0 * 0.14 + i * 0.25, z: L + 1.8 + i * 1.05, r: 0.1, h: 1.25 - i * 0.07, sides: 6, mat: 'plankDark' }); }
    if (o.front !== false) { for (let x = -3; x < W0 + 3; x += 9 + r() * 6) KIT.rock(sp, { x, z: L * 0.55, w: 1.7 + r(), h: 0.5 + r() * 0.3, seed: Math.floor(r() * 999) }); for (let x = -3; x < W0 + 3; x += 1.6 + r() * 4.5) KIT.reeds(sp, { x, z: L * 0.55, w: 1.5, h: 0.6 + r() * 0.5, ramp: 'GRASS', seed: Math.floor(x * 9) }); }
    o.add?.(sp);
  },
  /** A quay or a ship's deck: boards, a rail, water, a hull alongside, cranes and sheds; ship: false for a plain quay */
  deck(/** @type {any} */ sp, /** @type {any} */ o = {}) {
    const L = sp.lane, r = rng((o.seed ?? sp.seed) + 3), W0 = sp.worldW / sp.ppm, zw = L + (o.d ?? 3.4), [a, b] = sp.span(190, 2), x0 = o.ship?.x ?? W0 * 0.64, I = { k: 'plain', ramp: 'IRON', tone: 3.2 };
    sp.sky({ moon: false, clouds: 0.6, glow: 0.4, ...o.sky });
    sp.floor({ x0: a, x1: b, z0: 0.4, z1: zw, mat: o.ground ?? 'deck', wet: o.wet ?? 0.35 }); sp.wall({ from: [a, zw], to: [b, zw], y0: -1.4, y1: 0, mat: 'concrete', back: false }); sp.floor({ x0: a, x1: b, z0: zw, z1: 190, y: -1.4, mat: 'water', wet: 0 });
    sp.ridge({ z: 150, h: 20, kind: 'city', lit: 0.3, y: -2, seed: 8 });
    // the far quay: sheds and cranes at an angle
    for (let x = a * 0.4; x < b * 0.5; x += 15 + r() * 9) { const z = 46 + r() * 12, w = 10 + r() * 6; sp.box({ x, z, y: -1.4, w, d: 9, h: 5 + r() * 3, yaw: (r() - 0.5) * 0.8, mat: r() > 0.5 ? 'rust' : 'ribs', decals: { front: [{ kind: 'window', u0: w * 0.2, u1: w * 0.2 + 1.8, v0: 2.6, v1: 4, lit: 'GLOW' }] } }); KIT.lampPost(sp, { x: x + w * 0.6, z: z - 6, h: 5.5, k: 1.6, r: 12 }); }
    for (const [x, z, h] of o.cranes ?? [[W0 * 0.2, 44, 15], [W0 * 0.95, 56, 19]]) { for (const k of [-1.8, 1.8]) sp.box({ x: x + k, z, y: -1.4, w: 0.45, d: 0.45, h, mat: I }); for (let y = 2; y < h - 1; y += 3.4) sp.box({ x, z, y, w: 3.6, d: 0.3, h: 0.25, mat: I, shadow: false }); sp.box({ x: x + 5, z, y: h - 1.4, w: 19, d: 0.8, h: 0.7, mat: I, shadow: false }); sp.box({ x: x - 1, z, y: h - 3.6, w: 2.2, d: 2, h: 2, mat: 'red' }); sp.lamp({ x: x + 9, y: h - 1.8, z, kind: 'down', k: 1.6, r: 20, color: 'cold', fixture: 'street', air: 0.3 }); }
    if (o.ship !== false) { const S = o.ship ?? {}, z = zw + (S.off ?? 6), yaw = S.yaw ?? -0.3, l = S.l ?? 24, c = Math.cos(yaw), s = Math.sin(yaw), at = (/** @type {number} */ q) => ({ x: x0 + 6 + c * q, z: z + s * q, yaw }); sp.box({ ...at(0), y: -1.4, w: l, d: 5, h: 4.4, mat: S.mat ?? 'hull', decals: { front: [{ kind: 'rect', u0: 0, u1: l, v0: 0.2, v1: 1, mat: 'red', tone: 2.4 }, ...Array.from({ length: 8 }, (_, i) => ({ kind: 'window', u0: 2 + i * 2.6, u1: 2.55 + i * 2.6, v0: 2.7, v1: 3.2, lit: i % 3 ? 'GLOW' : false }))] } }); sp.box({ ...at(3), y: 3, w: 9, d: 3.6, h: 3, mat: 'steel', tone: 1, decals: { front: Array.from({ length: 4 }, (_, i) => ({ kind: 'window', u0: 0.8 + i * 2.1, u1: 2 + i * 2.1, v0: 1.2, v1: 2.2, lit: i === 1 ? false : 'GLOW' })) } }); sp.box({ ...at(5), y: 6, w: 2, d: 2, h: 2.6, mat: 'red' }); sp.fence({ from: [at(-l / 2).x + 0.3, at(-l / 2).z - 2.4], to: [at(-1.5).x, at(-1.5).z - 2.4], y: 3, h: 1 }); }
    if (o.rail !== false) sp.fence({ from: [a, zw - 0.15], to: [b, zw - 0.15], h: 1.05, every: 1.9 });
    for (let x = 1.5; x < W0; x += 9) KIT.lampPost(sp, { x, z: zw - 0.5, h: 4.5, k: 1.35, r: 9, arm: -1, len: 0.9 });
    for (let x = 4; x < W0; x += 7 + r() * 6) { const z = L + 1.5 + r() * 0.6; KIT.crate(sp, { x, z, s: 1.05, yaw: r() * 0.8 }); KIT.crate(sp, { x: x + 1.15, z: z + 0.1, s: 0.8, yaw: -r() * 0.5 }); if (r() > 0.4) KIT.crate(sp, { x: x + 0.2, z, y: 0.9, s: 0.75, yaw: r() }); KIT.barrel(sp, { x: x + 2.1, z: z + 0.2 }); }
    if (o.front !== false) for (let x = -2; x < W0 + 3; x += 8.5) { sp.post({ x, z: L * 0.56, r: 0.24, h: 0.75, sides: 8, mat: 'iron' }); sp.box({ x, z: L * 0.56, y: 0.75, w: 0.75, d: 0.5, h: 0.16, mat: 'iron' }); }
    o.add?.(sp);
    return { zw };
  },
  /** A tunnel that runs away from the camera, with a passage across it: walls of rock or brick, ribs, rails, a lamp now and then. */
  tunnel(/** @type {any} */ sp, /** @type {any} */ o = {}) {
    const L = sp.lane, w = o.w ?? 5, h = o.h ?? 3.9, len = o.len ?? 34, zb = L + (o.cross ?? 1.6), ze = zb + len, W0 = sp.worldW / sp.ppm, n = Math.max(1, Math.round(W0 / (o.pitch ?? 11))), at = o.at ?? Array.from({ length: n }, (_, i) => (W0 * (i + 0.5)) / n), mat = o.walls ?? 'cave', fl = o.floor ?? 'gravel', sh = h * 0.58, cw = w * 0.3;
    const open = o.end === false, xa = open ? -5 : 0, xb = open ? W0 + 5 : W0;
    sp.floor({ x0: xa, x1: xb, z0: 0.4, z1: zb, mat: fl, wet: o.wet ?? 0.3 }); sp.ceiling({ x0: xa, x1: xb, z0: 0.5, z1: zb, y: h + 0.7, mat });
    if (!open) ends(sp, 0, W0, 0.5, zb, { y1: h + 0.7, mat, door: false });
    let x = xa;
    at.forEach((/** @type {number} */ c, /** @type {number} */ i) => {
      const a = c - w / 2, b = c + w / 2, H0 = h + 0.7;
      sp.wall({ from: [x, zb], to: [a, zb], y1: H0, mat, back: false, seed: 11 + i }); x = b;
      // the mouth: what the arch leaves of the wall
      sp.face([a, 0, zb], [1, 0, 0], [0, 1, 0], w, H0, { mat, n: [0, 0, -1], poly: [[0, sh], [cw, h], [cw, H0], [0, H0]], seed: 11 + i }); sp.face([a, 0, zb], [1, 0, 0], [0, 1, 0], w, H0, { mat, n: [0, 0, -1], poly: [[w - cw, h], [w, sh], [w, H0], [w - cw, H0]], seed: 11 + i }); sp.face([a, 0, zb], [1, 0, 0], [0, 1, 0], w, H0, { mat, n: [0, 0, -1], poly: [[cw, h], [w - cw, h], [w - cw, H0], [cw, H0]], seed: 11 + i });
      sp.floor({ x0: a, x1: b, z0: zb, z1: ze, mat: fl, wet: o.wet ?? 0.3 });
      const P = [[a, 0], [a, sh], [a + cw, h], [b - cw, h], [b, sh], [b, 0]];
      for (let k = 0; k < 5; k++) { const p = P[k], q = P[k + 1], l = Math.hypot(q[0] - p[0], q[1] - p[1]), ev = /** @type {V3} */ ([(q[0] - p[0]) / l, (q[1] - p[1]) / l, 0]); sp.face([p[0], p[1], zb], [0, 0, 1], ev, len, l, { mat, n: [ev[1], -ev[0], 0], seed: 20 + k + i * 7 }); }
      for (let z = zb + (o.ribs ?? 3.6) / 2; z < ze; z += o.ribs ?? 3.6) for (let k = 0; k < 5; k++) { const p = P[k], q = P[k + 1], l = Math.hypot(q[0] - p[0], q[1] - p[1]), ev = [(q[0] - p[0]) / l, (q[1] - p[1]) / l], t = 0.24; sp.face([p[0], p[1], z], [ev[1], -ev[0], 0], [ev[0], ev[1], 0], t, l, { mat: o.rib ?? 'wood', n: [0, 0, -1], shadow: false }); sp.face([p[0] + ev[1] * t, p[1] - ev[0] * t, z], [0, 0, 1], [ev[0], ev[1], 0], 0.3, l, { mat: o.rib ?? 'wood', n: [ev[1], -ev[0], 0], shadow: false, tone: -0.8 }); }
      if (o.rails !== false) { for (const k of [-0.55, 0.55]) sp.box({ x: c + k, z: (zb - 1.5 + ze) / 2, w: 0.09, d: len + 1.5, h: 0.1, mat: 'ironLight', shadow: false }); for (let z = zb - 1.2; z < ze; z += 0.9) sp.face([c - 0.85, 0.012, z], [1, 0, 0], [0, 0, 1], 1.7, 0.24, { mat: 'plankDark', n: [0, 1, 0], shadow: false }); }
      for (let z = zb + 1.2, j = 0; z < ze; z += o.lamps ?? 7.2, j++) if (!(o.dead ?? [2]).includes(j)) sp.lamp({ x: c + (j % 2 ? 0.8 : -0.8), y: h - 0.65, z, kind: 'bulb', cord: 0.4, color: o.lamp ?? 'lamp', k: 1.4, r: 8, group: o.group, flicker: o.flicker?.[j], people: j < 1 });
      sp.face([a, 0, ze], [1, 0, 0], [0, 1, 0], w, h, { mat: 'black', n: [0, 0, -1], shadow: false });
      if (i) sp.lamp({ x: (at[i - 1] + c) / 2, y: 3, z: L + 0.1, kind: 'bulb', cord: 1, color: o.lamp ?? 'lamp', k: 1.3, r: 8, group: o.group });
      o.add?.(sp, c, { zb, ze, h, w, i });
    });
    if (xb > x) sp.wall({ from: [x, zb], to: [xb, zb], y1: h + 0.7, mat, back: false, seed: 19 });
    // props and beams along the passage, cables slung between them, and dark ones close to the lens
    if (o.props !== false) {
      const free = (/** @type {number} */ X) => at.every((/** @type {number} */ c) => Math.abs(X - c) > w / 2 + 0.25), P = []; for (let X = 1.1; X < W0; X += 2.5) if (free(X)) P.push(X);
      for (const X of P) { sp.box({ x: X, z: zb - 0.16, w: 0.28, d: 0.28, h: h + 0.45, mat: o.rib ?? 'wood', tone: -0.3 }); sp.box({ x: X, z: L * 0.9 + 0.5, y: h + 0.42, w: 0.3, d: (zb - L * 0.3) * 1.1, h: 0.28, mat: o.rib ?? 'wood', tone: -0.6, shadow: false }); }
      for (let i = 1; i < P.length; i++) for (const y of [h - 0.1, h - 0.4]) sp.wire({ from: [P[i - 1], y, zb - 0.34], to: [P[i], y, zb - 0.34], sag: 0.22 });
      uprights(sp, o, at[0] - w * 0.95, o.pitch ?? W0 / at.length, { w: 0.28, d: 0.26, h: h + 0.7, mat: 'plankDark', at: 0.58 });
    }
    return { zb, ze, at };
  },
  /** A stairwell: flights that climb along the back, landings, rails, tall windows; the hero is at the foot. flights: how many */
  stairwell(/** @type {any} */ sp, /** @type {any} */ o = {}) {
    const L = sp.lane, h = o.h ?? 8.6, zb = L + (o.d ?? 5.4), W0 = sp.worldW / sp.ppm, n = Math.max(1, Math.round(W0 / (o.pitch ?? 12))), w = W0 / n, wall = o.walls ?? 'hallway', step = o.mat ?? 'concrete', rise = 0.19, run = 0.31, ns = o.steps ?? 15, dw = 1.75, ly = ns * rise;
    const open = o.end === false, xa = open ? -6 : 0, xb = open ? W0 + 6 : W0;
    sp.floor({ x0: xa, x1: xb, z0: 0.4, z1: zb, mat: o.floor ?? 'tileFloor', wet: o.wet });
    if (!open) ends(sp, 0, W0, 0.5, zb, { y1: h, mat: wall, door: false, dress: o.dress === false ? null : o.dress ?? ['board', 'hose', 'radiator', 'switch'] });
    if (o.front !== false) { sp.fence({ from: [-1, L * 0.55], to: [W0 * 0.36, L * 0.55], h: 1.02, kind: 'bars', every: 0.34, t: 0.05, mat: 'iron' }); sp.fence({ from: [W0 * 0.66, L * 0.55], to: [W0 + 1, L * 0.55], h: 1.02, kind: 'bars', every: 0.34, t: 0.05, mat: 'iron' }); for (const x of [W0 * 0.36, W0 * 0.66]) sp.box({ x, z: L * 0.55, w: 0.18, d: 0.18, h: 1.3, mat: 'iron' }); }
    for (let i = 0; i < n; i++) {
      const X = i * w, x0 = X + w * 0.28, z = zb - dw / 2 - dw, x1 = x0 + ns * run, k1 = rise / run, xl = x1 + 1, top = ly * 2, smooth = { k: 'plain', ramp: 'PLASTER', tone: 3 };
      // the window lights the half landing, the upper landing has a door of its own: both flights lead somewhere
      const holes = [{ at: w * 0.12, w: 1.15, h: 2.15, kind: 'door' }, { at: xl - X, w: 1.5, h: 2.5, y0: ly + 0.95, kind: 'window', depth: 0.35, lit: 'RAIN', glow: 1.1 }];
      sp.wall({ from: [X, zb], to: [X + w, zb], y1: h, mat: wall, seed: 30 + i, holes, decals: [{ kind: 'damp', u0: w * 0.3, u1: w * 0.62, v0: top - 0.6, v1: h }, { kind: 'pipe', u0: w - 0.9, u1: w - 0.74, v0: 0, v1: h }, { kind: 'pipe', u0: w - 0.66, u1: w - 0.56, v0: 0, v1: h, mat: 'rust' }, { kind: 'door', u0: 0.5, u1: 1.5, v0: top, v1: top + 2.1, pane: true, lit: true }, { kind: 'hose', u0: w - 1.9, u1: w - 1.25, v0: 0.95, v1: 1.6 }, ...(o.decals ?? [])] });
      // storeys: a dark band where the floors lie, over the whole back
      sp.box({ x: X + w / 2, z: zb - 0.05, y: ly - 0.2, w, d: 0.1, h: 0.2, mat: step, tone: 0.3, shadow: false }); sp.box({ x: X + w / 2, z: zb - 0.05, y: top - 0.25, w, d: 0.1, h: 0.25, mat: step, tone: 0.3, shadow: false });
      sp.floor({ x0: X, x1: X + w * 0.3, z0: zb, z1: zb + 4, mat: 'lino' }); sp.wall({ from: [X, zb + 4], to: [X + w * 0.3, zb + 4], y1: 3, mat: 'green', back: false }); sp.wall({ from: [X + w * 0.26, zb + 4], to: [X + w * 0.26, zb], y1: 3, mat: 'green' }); sp.ceiling({ x0: X, x1: X + w * 0.3, z0: zb, z1: zb + 4, y: 3 });
      sp.lamp({ x: X + w * 0.12, y: 2.6, z: zb + 2, kind: 'bulb', cord: 0.3, color: 'lamp', k: 1.5, r: 6, people: false });
      for (let k = 0; k < ns; k++) sp.box({ x: x0 + k * run + run / 2, z, w: run, d: dw, h: (k + 1) * rise, mat: o.side ?? 'green', top: step, seed: 4, shadow: k % 3 === 0 });
      for (let k = 0; k < ns; k++) for (const [nx, ny, nz] of [[x0 + k * run + run / 2, (k + 1) * rise, z], [x1 - k * run - run / 2, ly + (k + 1) * rise, zb - dw / 2]]) sp.box({ x: nx, z: nz, y: ny - 0.03, w: run + 0.05, d: dw + 0.1, h: 0.07, mat: 'plaster', tone: 0.9, shadow: false });
      // a cheek along each flight: the slab the steps lie on
      const cheek = (/** @type {number} */ xa, /** @type {number} */ y0, /** @type {number} */ zz, /** @type {number} */ dir) => { const U = x1 - x0, up = U * k1, base = y0 - 0.34; sp.face([xa, base, zz], [1, 0, 0], [0, 1, 0], U, up + 0.5, { mat: smooth, n: [0, 0, -1], tone: -0.2, shadow: false, seed: 9, poly: dir > 0 ? [[0, 0], [U, up], [U, up + 0.42], [0, 0.42]] : [[0, up], [U, 0], [U, 0.42], [0, up + 0.42]] }); };
      cheek(x0, 0.16, z - dw / 2 - 0.02, 1); cheek(x0, ly + 0.1, zb - dw - 0.02, -1);
      sp.slope({ a: [x0, top - 0.24, zb - dw], b: [x1, ly - 0.24, zb - dw], c: [x1, ly - 0.24, zb], d: [x0, top - 0.24, zb], mat: 'plaster', tone: -0.8 });
      // a store under the stairs
      sp.face([x1 - 1.35, 0, z - dw / 2 - 0.03], [1, 0, 0], [0, 1, 0], 0.95, 1.75, { mat: 'wood', n: [0, 0, -1], shadow: false, decals: [{ kind: 'door', u0: 0, u1: 0.95, v0: 0, v1: 1.75 }] });
      // landings on beams and posts: half way, and on top
      sp.box({ x: xl, z: zb - dw, w: 2, d: dw * 2, y: ly - 0.28, h: 0.28, mat: smooth, top: step }); for (const k of [x1 + 0.14, x1 + 1.86]) sp.box({ x: k, z: zb - dw * 2 + 0.15, w: 0.26, d: 0.26, h: ly - 0.28, mat: smooth, tone: -0.5 });
      sp.box({ x: (X + x0) / 2 + 0.1, z: zb - dw / 2, w: x0 - X + 0.2, d: dw, y: top - 0.28, h: 0.28, mat: smooth, top: step }); for (let q = X + 0.7; q < x0; q += 1.5) sp.box({ x: q, z: zb - dw / 2, y: top - 0.5, w: 0.2, d: dw, h: 0.22, mat: 'iron' });
      for (let k = 0; k < ns; k++) sp.box({ x: x1 - k * run - run / 2, z: zb - dw / 2, y: ly + k * rise - 0.12, w: run, d: dw, h: rise + 0.12, mat: step, seed: 4, shadow: k % 3 === 0 });
      // the rails follow the flights
      const rail = (/** @type {number} */ a, /** @type {number} */ ya, /** @type {number} */ b, /** @type {number} */ yb, /** @type {number} */ zz) => { const l = b - a, k = (yb - ya) / l, up = Math.min(ya, yb); sp.face([a, up, zz], [1, 0, 0], [0, 1, 0], l, Math.abs(yb - ya) + 1.05, { mat: 'ironLight', both: true, n: [0, 0, -1], shadow: false, cut: (/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ p) => { const y = v - (ya - up + k * u); return y > 0 && ((y < 1 && y > 1 - Math.max(0.08, 1.6 / p)) || (y < 1 && u % 0.31 < Math.max(0.035, 0.9 / p))); } }); };
      rail(x0, rise, x1, ly, z - dw / 2); rail(x0, top, x1, ly, zb - dw); sp.fence({ from: [x1, zb - dw * 2], to: [x1 + 2, zb - dw * 2], y: ly, h: 1, kind: 'bars', every: 0.31 }); sp.fence({ from: [X, zb - dw], to: [x0, zb - dw], y: top, h: 1, kind: 'bars', every: 0.31 });
      sp.box({ x: x0 - 0.06, z: z - dw / 2, w: 0.16, d: 0.16, h: 1.25, mat: 'wood', shadow: false });
      if (i > 0 || open) { const t = 0.26, z1 = L + 1; sp.wall({ from: [X + t / 2, z1], to: [X + t / 2, zb], y1: h, mat: wall, back: false }); sp.wall({ from: [X - t / 2, zb], to: [X - t / 2, z1], y1: h, mat: wall, back: false }); sp.wall({ from: [X - t / 2, z1], to: [X + t / 2, z1], y1: h, mat: { k: 'plain', ramp: 'STONE', tone: 2 }, back: false }); }
      sp.lamp({ x: X + w * 0.5, y: 5.6, z: L + 2.2, kind: 'bulb', cord: 2, color: o.lamp ?? 'fluor', k: 1.25, r: 9, group: o.group, flicker: o.flicker });
      sp.lamp({ x: xl, y: 4.9, z: zb - 0.3, kind: 'pane', dir: unit([-0.35, -0.6, -0.7]), color: 'moon', k: 1.2, r: 9 });
      o.add?.(sp, X, { zb, w, h, i, ly });
    }
    if (o.ceiling !== false) sp.ceiling({ x0: xa, x1: xb, z0: 0.6, z1: zb, y: h, mat: 'ceiling' });
    return { zb, ly };
  },
  /** Wide land: snow, sand or grass to the hills, poles that lead away, rocks, tracks. kind of ridges: ridge */
  openLand(/** @type {any} */ sp, /** @type {any} */ o = {}) {
    const L = sp.lane, r = rng((o.seed ?? sp.seed) + 3), W0 = sp.worldW / sp.ppm, [a, b] = sp.span(150, 2), g = o.ground ?? 'snow', R1 = MATERIALS[g].ramp, kind = o.ridge ?? 'hills';
    sp.sky({ clouds: 0.35, ...o.sky });
    sp.floor({ x0: a, x1: b, z0: 0.4, z1: 150, mat: g, wet: o.wet });
    sp.ridge({ z: 170, h: o.h ?? 44, kind, seed: 3, mat: { k: 'rough', ramp: R1, tone: 2.2, cw: 20, ch: 5, vary: 2.2, marks: 0.03 } }); sp.ridge({ z: 95, h: (o.h ?? 44) * 0.34, kind, seed: 9, mat: { k: 'rough', ramp: R1, tone: 2.8, cw: 12, ch: 3, vary: 1.8, marks: 0.03 } }); sp.ridge({ z: 42, h: 3.2, kind: 'hills', seed: 12, mat: { k: 'rough', ramp: R1, tone: 3, cw: 6, ch: 1, vary: 1.4, marks: 0.03 } });
    if (o.track !== false) for (const k of [-0.75, 0.75]) sp.slope({ a: [W0 * 0.3 + k, 0.01, 1], b: [W0 * 0.3 + k + 0.35, 0.01, 1], c: [W0 * 0.75 + k + 0.35, 0.01, 60], d: [W0 * 0.75 + k, 0.01, 60], mat: g, tone: -1.2, shadow: false });
    if (o.poles !== false) { /** @type {number[][]} */ const T = []; for (let i = 0; i < 9; i++) { const z = L + 1.6 + i * i * 0.55 + i * 2.6, x = W0 * 0.34 + (z - L) * (W0 * 0.45 / 50) + 1.8; sp.box({ x, z, w: 0.17, d: 0.17, h: 6, mat: 'plankDark' }); sp.box({ x, z, y: 5.2, w: 1.5, d: 0.12, h: 0.13, mat: 'plankDark', shadow: false }); T.push([x, z]); } for (let i = 1; i < T.length; i++) for (const k of [-0.68, 0.68]) sp.wire({ from: [T[i - 1][0] + k, 5.38, T[i - 1][1]], to: [T[i][0] + k, 5.38, T[i][1]], sag: 0.45 }); }
    // one lit house far off: the only warm thing in the land
    if (o.hut !== false) KIT.house(sp, { x: W0 * 0.74, z: L + 15, w: 5.4, d: 4.2, h: 2.4, rise: 1.7, yaw: -0.5, mat: 'plankDark', roof: g, ...o.hut });
    for (let i = 0; i < (o.rocks ?? 20); i++) { const z = L + 1.6 + r() * r() * 34, [c, e] = sp.span(z, 0), s = 0.25 + r() * r() * 1.5; KIT.rock(sp, { x: c + r() * (e - c), z, w: s * 1.9, h: s * (0.5 + r() * 0.6), cap: R1, seed: i }); }
    if (o.reeds !== false) for (let i = 0; i < 34; i++) { const z = L + 1.2 + r() * r() * 16, [c, e] = sp.span(z, 0); KIT.reeds(sp, { x: c + r() * (e - c), z, w: 0.9, h: 0.35 + r() * 0.4, ramp: o.reeds ?? 'TIMBER', seed: i * 3 + 1, step: 1 }); }
    for (let i = 0; i < (o.trees ?? 7); i++) { const z = L + 5 + r() * 22, [c, e] = sp.span(z, 0); KIT.tree(sp, { x: c + r() * (e - c), z, h: 4 + r() * 2, bare: true, seed: i * 7 }); }
    if (o.sun !== false) sp.lamp({ kind: 'sun', dir: o.sun ?? [-0.6, -0.5, -0.28], color: o.light ?? 'moon', k: o.sunK ?? 0.3 });
    if (o.front !== false) { for (let x = -3; x < W0 + 3; x += 9 + r() * 6) KIT.rock(sp, { x, z: L * 0.55, w: 1.7 + r(), h: 0.45 + r() * 0.35, cap: R1, seed: Math.floor(r() * 999) }); for (let x = -3; x < W0 + 3; x += 2 + r() * 5) KIT.reeds(sp, { x, z: L * 0.55, w: 1.3, h: 0.5 + r() * 0.5, ramp: o.reeds ?? 'TIMBER', seed: Math.floor(x * 9) }); }
    o.add?.(sp);
  },
};
