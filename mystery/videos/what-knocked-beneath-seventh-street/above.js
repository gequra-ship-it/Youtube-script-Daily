// @ts-check
// Seventh Street and the cable car: the trench, the chamber behind its wall, the inside of the car, the shaft.
import { KIT } from '../../pixelcore/sets/scene3d.js';
import { bar, blow, clamp, ease, keyed, lay, once, pen, R, rnd, TAU, thing } from './kit.js';

const P = (/** @type {string} */ ramp, tone = 2.5) => once(`m${ramp}${tone}`, () => ({ k: 'plain', ramp, tone }));
const STONES = { k: 'course', ramp: 'STONE', tone: 2.7, cw: 1.3, ch: 0.62, vary: 1, joint: 1.3 };
const PLANKS = { k: 'board', ramp: 'TIMBER', tone: 2.3, cw: 0.3, ch: 3, vary: 0.9, joint: 1.3 };

/** @type {Record<string, any>} */
export const BIOMES = {
  // ------------------------------------------------------------------------------------------------ the trench under the street, at night, in the rain
  trench: { sound: 'rooftop', outdoor: true, rig: 'yard', marks: (/** @type {any} */ o) => ({ wall: [o.worldW * 0.56, 150, 2.6], street: [o.worldW * 0.3, 88, 4] }), paint(/** @type {any} */ c) {
    const sp = c.space, L = sp.lane, W = sp.worldW / sp.ppm, zb = 1.3 * L, h = 3.3, a = W * 0.4, b = W * 0.72;
    sp.sky({ clouds: 0.25, moon: false }); sp.ridge({ kind: 'city', z: 70, h: 26, y: 3, seed: 5, lit: 0.16 });
    sp.floor({ x0: -3, x1: W + 3, z0: 0.3 * L, z1: zb, mat: { k: 'rough', ramp: 'SOIL', tone: 2.6, cw: 0.9, ch: 0.9, vary: 1.1, marks: 0.06 } });
    for (const [x, z, w, d] of [[0.16, 1.05, 2.6, 0.5], [0.34, 0.86, 1.8, 0.35], [0.5, 1.16, 3, 0.4], [0.66, 0.92, 2.2, 0.4], [0.86, 1.1, 2.4, 0.5]]) sp.floor({ poly: Array.from({ length: 10 }, (_, i) => [W * x + Math.cos(i / 10 * TAU) * w / 2 * (0.8 + 0.3 * rnd(i, 3)), z * L + Math.sin(i / 10 * TAU) * d]), y: 0.004, mat: P('NAVY', 2.2), wet: 0.8 });
    // boards and posts on both sides, the old wall between them
    sp.wall({ from: [-3, zb], to: [a, zb], y1: h, mat: PLANKS, back: false }); sp.wall({ from: [b, zb], to: [W + 3, zb], y1: h, mat: PLANKS, back: false });
    sp.wall({ from: [a, zb - 0.15], to: [b, zb - 0.15], y1: h - 0.25, mat: STONES, back: false, decals: [{ kind: 'damp', u0: 1, u1: 2.6, v0: 0, v1: 2.6 }, { kind: 'damp', u0: b - a - 3, u1: b - a - 1.6, v0: 0, v1: 2.2 }] });
    for (const x of [...[0.05, 0.14, 0.23, 0.32].map((k) => k * W), a - 0.1, b + 0.1, W * 0.8, W * 0.9, W * 0.98]) sp.box({ x, z: zb - 0.25, w: 0.3, d: 0.3, h: h + 0.35, mat: P('TIMBER', 3.1) });
    for (const y of [0.9, 2.5]) { sp.box({ x: (a - 3) / 2, z: zb - 0.2, y, w: a + 3, d: 0.22, h: 0.24, mat: P('TIMBER', 3.3) }); sp.box({ x: (b + W + 3) / 2, z: zb - 0.2, y, w: W + 3 - b, d: 0.22, h: 0.24, mat: P('TIMBER', 3.3) }); }
    // the street over it: kerb, a fence of the works, two lamps, the fronts
    sp.box({ x: W / 2, z: zb + 0.5, y: h, w: W + 8, d: 1, h: 0.12, mat: 'concrete' }); sp.fence({ from: [-3, zb + 0.7], to: [W * 0.26, zb + 0.7], y: h + 0.1, h: 1.1, kind: 'mesh', every: 0.5, mat: P('STEEL', 2.6) }); sp.fence({ from: [W * 0.6, zb + 0.7], to: [W + 3, zb + 0.7], y: h + 0.1, h: 1.1, kind: 'mesh', every: 0.5, mat: P('STEEL', 2.6) });
    sp.box({ x: W * 0.1, z: 2.5 * L, y: h, w: 13, d: 4, h: 9, mat: 'tenement' }); sp.box({ x: W * 0.52, z: 2.7 * L, y: h, w: 11, d: 4, h: 12, mat: 'tenementB' }); sp.box({ x: W * 0.95, z: 2.5 * L, y: h, w: 14, d: 4, h: 10, mat: 'tenement' });
    for (const x of [0.36, 0.84]) { sp.box({ x: W * x, z: zb + 1.4, y: h, w: 0.14, d: 0.14, h: 3.6, mat: P('IRON', 2.4) }); sp.lamp({ x: W * x, y: h + 3.5, z: zb + 1.3, kind: 'down', color: 'sodium', k: 1.6, r: 11, angle: 50, people: false }); }
    // earth and timber before the lens, low
    for (const [x, w] of [[0.03, 2.4], [0.97, 2.6]]) KIT.rock(sp, { x: W * x, z: 0.6 * L, w, h: 0.7, ramp: 'SOIL', seed: 4 });
    sp.lamp({ x: W * 0.5, y: 3.05, z: 1.02 * L, kind: 'down', color: 'head', k: 2.6, r: 9, angle: 58, people: true, fixture: false }); sp.lamp({ x: W * 0.16, y: 2.9, z: 1.08 * L, kind: 'down', color: 'lamp', k: 1.5, r: 7, angle: 50, people: true });
  }, movers: () => [{ kind: 'rain', k: 0.7 }] },

  // ------------------------------------------------------------------------------------------------ behind the wall: where the car stands (what the helmet saw)
  carstop: { sound: 'tunnel_sewer', outdoor: false, rig: 'hall', marks: (/** @type {any} */ o) => ({ hole: [o.worldW * 0.15, 165, 2.4] }), paint(/** @type {any} */ c) {
    const sp = c.space, L = sp.lane, W = sp.worldW / sp.ppm, zb = 1.42 * L, h = 4.6, hx = W * 0.15;
    sp.floor({ x0: -2, x1: W + 2, z0: 0.3 * L, z1: zb, mat: { k: 'check', ramp: 'STONE', tone: 2.3, cw: 1.2, ch: 1.2, vary: 0.5, joint: 0.9 } }); sp.ceiling({ x0: -2, x1: W + 2, z0: 0.3 * L, z1: zb, y: h, mat: { ...STONES, tone: 1.6 } });
    sp.wall({ from: [-2, zb], to: [W + 2, zb], y1: h, mat: { ...STONES, tone: 2.5 }, back: false, holes: [{ at: 2 + hx, w: 1.7, h: 2, depth: 0.7, jamb: 'rock', frame: 0 }] });
    for (const [x, e] of [[-0.4, 1], [W + 0.4, -1]]) sp.wall(e > 0 ? { from: [x, 0.3 * L], to: [x, zb], y1: h, mat: STONES } : { from: [x, zb], to: [x, 0.3 * L], y1: h, mat: STONES });
    sp.face([hx - 2, 0, zb + 2.5], [1, 0, 0], [0, 1, 0], 4, 3, { mat: P('NAVY', 2.2), n: [0, 0, -1] }); sp.lamp({ x: hx, y: 1.7, z: zb + 1.1, color: 'cold', k: 1.7, r: 6, fixture: false });
    for (let i = 0; i < 7; i++) KIT.rock(sp, { x: hx + (rnd(i, 1) - 0.4) * 2.6, z: zb - 0.4 - rnd(i, 2) * 1.5, w: 0.3 + 0.4 * rnd(i, 3), h: 0.25, ramp: 'STONE', seed: i });
    for (const x of [W * 0.33, W * 0.92]) sp.post({ x, z: 1.3 * L, r: 0.34, h, sides: 10, mat: { ...STONES, tone: 2.9, cw: 0.6 } });
    for (const e of [-0.7, 0.7]) sp.box({ x: W * 0.64, z: 1.14 * L + e, w: W * 0.66, d: 0.1, h: 0.08, mat: P('BRONZE', 3.6), shadow: false });
    sp.lamp({ x: W * 0.63, y: 3.1, z: 0.98 * L, color: 'brass', k: 1.7, r: 8, fixture: false, people: true });
    sp.box({ x: -0.3, z: 0.6 * L, w: 1.3, d: 0.6, h, mat: 'rock' });
  } },

  // ------------------------------------------------------------------------------------------------ inside the car
  car_in: { sound: 'train_car', outdoor: false, rig: 'room', camera: { hero: 92 }, marks: (/** @type {any} */ o) => ({ car_door: [o.worldW * 0.5, 140, 0.7], horn: [o.worldW * 0.5, 62, 0.7], pane_l: [o.worldW * 0.24, 118, 0.7], pane_r: [o.worldW * 0.76, 118, 0.7] }), paint(/** @type {any} */ c) {
    const sp = c.space, L = sp.lane, W = sp.worldW / sp.ppm, zb = 1.28 * L, h = 2.75, B = { k: 'grid', ramp: 'BRONZE', tone: 2.9, cw: 0.9, ch: 1.1, vary: 0.35, joint: 1.1 };
    sp.floor({ x0: -1, x1: W + 1, z0: 0.3 * L, z1: zb, mat: { k: 'board', ramp: 'TIMBER', tone: 2.9, cw: 0.2, ch: 2, vary: 0.7, joint: 1 } }); sp.ceiling({ x0: -1, x1: W + 1, z0: 0.3 * L, z1: zb, y: h, mat: { ...B, tone: 1.6 } });
    const hole = (/** @type {number} */ k) => ({ at: 1 + W * k, y0: 1, w: W * 0.34, h: 1.25, depth: 0.05, jamb: P('BRONZE', 3.6), frame: 0.08 });
    sp.wall({ from: [-1, zb], to: [W + 1, zb], y1: h, mat: B, back: false, holes: [hole(0.24), hole(0.76)] }); sp.face([-2, 0, zb + 1.5], [1, 0, 0], [0, 1, 0], W + 4, 3, { mat: P('INK', 0.5), n: [0, 0, -1] });
    for (const x of [0.02, 0.43, 0.57, 0.98]) sp.box({ x: W * x, z: zb - 0.06, w: 0.13, d: 0.12, h, mat: P('BRONZE', 3.3) });
    for (const e of [0, 1]) sp.wall(e ? { from: [W - 0.05, zb], to: [W - 0.05, 0.3 * L], y1: h, mat: B } : { from: [0.05, 0.3 * L], to: [0.05, zb], y1: h, mat: B });
    for (const k of [0.24, 0.76]) { sp.box({ x: W * k, z: zb - 0.36, y: 0.38, w: W * 0.34, d: 0.5, h: 0.12, mat: P('OXBLOOD', 2.8) }); sp.box({ x: W * k, z: zb - 0.3, w: W * 0.33, d: 0.36, h: 0.38, mat: P('BRONZE', 1.7) }); sp.lamp({ x: W * k, y: 2.5, z: 1.1 * L, color: 'brass', k: 2.3, r: 6.4, cord: 0.16, people: true }); }
  } },

  // ------------------------------------------------------------------------------------------------ the shaft, seen from outside: everything in it is the thing `strata`
  shaft: { sound: 'mine_cave', outdoor: false, rig: 'hall', paint(/** @type {any} */ c) { const sp = c.space, L = sp.lane, W = sp.worldW / sp.ppm; sp.face([-4, -4, 1.9 * L], [1, 0, 0], [0, 1, 0], W + 8, 14, { mat: P('INK', 0.5), n: [0, 0, -1] }); sp.lamp({ x: W / 2, y: 2, z: 0.8 * L, color: 'brass', k: 1.5, r: 9, fixture: false }); } },
};

// ---- the car --------------------------------------------------------------------------------------------------------------------------------
const B = (/** @type {number} */ i) => [R.BRONZE, i];
/** what is behind the door and the windows */
const inside = (/** @type {number} */ k) => once(`car_in${k}`, () => { const q = pen(190, 108, k); q.glow(40).box(-84, -88, 168, 82, B(2)); for (let x = -80; x < 84; x += 20) q.box(x, -88, 1, 60, B(1)); q.box(-84, -92, 168, 6, B(1)).box(-80, -30, 50, 6, [R.OXBLOOD, 3]).box(30, -30, 50, 6, [R.OXBLOOD, 3]).box(-80, -24, 50, 18, B(1)).box(30, -24, 50, 18, B(1)).box(-84, -8, 168, 3, B(1));
  for (const x of [-56, 0, 56]) q.glow(40).box(x - 1, -88, 2, 6, B(0)).glow(170).oval(x, -79, 9, 6, [R.GLOW, 3]).oval(x, -79, 5, 3.5, [R.GLOW, 4]).glow(40); return q.A; });
/** the shell: its door and its windows are open holes */
const shell = (/** @type {number} */ k) => once(`car_shell${k}`, () => { const q = pen(200, 124, k);
  q.poly([[-94, -96], [-84, -108], [84, -108], [94, -96]], B(2)).box(-88, -110, 176, 3, B(4)).box(-30, -120, 60, 10, B(1)).box(-28, -121, 56, 2, B(3)).box(-95, -97, 190, 4, B(4)).box(-94, -93, 188, 87, B(2)).box(-94, -40, 188, 3, B(4)).box(-94, -37, 188, 2, B(1)).box(-94, -12, 188, 6, B(1)).box(-90, -6, 180, 4, [R.IRON, 2]);
  for (const x of [-76, 76]) q.oval(x, -3, 7, 5, [R.IRON, 1]).oval(x, -3, 4, 3, [R.IRON, 3]);
  for (let x = -90; x <= 90; x += 9) if (Math.abs(x) > 28) q.box(x, -96, 1, 1, B(6)).box(x, -10, 1, 1, B(4));
  for (const s of [-1, 1]) q.box(s > 0 ? 30 : -84, -82, 54, 38, B(4)).box(s > 0 ? 27 : -29, -93, 2, 87, B(4)).box(s > 0 ? 36 : -78, -32, 42, 16, B(3)).box(s > 0 ? 37 : -77, -31, 40, 14, B(2));
  q.box(-16, -106, 32, 8, B(1)).text('7TH ST', -11.5, -104, B(5), 1);
  const cut = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h) => q.A.cut((/** @type {number} */ i, /** @type {number} */ j) => i >= q.X(x) && i < q.X(x + w) && j >= q.Y(y) && j < q.Y(y + h));
  cut(-25, -88, 50, 82); cut(-81, -79, 48, 32); cut(33, -79, 48, 32); return q.A; });
const leaf = (/** @type {number} */ k) => once(`car_leaf${k}`, () => { const q = pen(26, 84, k); q.box(-13, -82, 26, 82, B(3)).box(-13, -82, 1.4, 82, B(5)).box(11.6, -82, 1.4, 82, B(1)).box(-9, -30, 18, 24, B(2)).glow(30).box(-9, -74, 18, 36, [R.GLOW, 1]).box(-9, -74, 18, 2, [R.GLOW, 2]); return q.A; });
/** the whole car at x, y. open 0..1, part: 'back' | 'front' | both */
export function car(/** @type {any} */ r, /** @type {any} */ at, open = 1, part = '', clip = /** @type {any} */ (null), dim = 1) {
  const { x, y, k, z } = at, w = 25 * k;
  if (part !== 'front') lay(r, inside(k), x, y, { z: z + 0.004, clip, lift: 24, dim });
  if (part === 'back') return;
  const a = leaf(k), box = [x - Math.round(w), -99, x + Math.round(w), 999], c = clip ? [Math.max(box[0], clip[0]), clip[1], Math.min(box[2], clip[2]), clip[3]] : box, d = Math.round(w * open);
  lay(r, a, x - Math.round(w / 2) - d, y - Math.round(6 * k), { z: z + 0.002, clip: c, lift: 8 }); lay(r, a, x + Math.round(w / 2) + d, y - Math.round(6 * k), { z: z + 0.002, clip: c, lift: 8, dir: -1 });
  lay(r, shell(k), x, y, { z, clip, lift: 8 });
}
const STONE2 = (/** @type {number} */ k) => once(`slab${k}`, () => { const q = pen(112, 112, k); q.box(-56, -110, 112, 110, [R.STONE, 2]); for (let j = 0; j < 5; j++) for (let i = -1; i < 3; i++) { const x = -56 + i * 46 + (j % 2 ? 20 : 0), t = rnd(i, j, 9); if (t > 0.35) q.box(Math.max(-56, x + 1), -110 + j * 22 + 1, Math.min(44, 56 - x - 1), 20, [R.STONE, t > 0.75 ? 3 : 2]); q.box(Math.max(-56, x), -110 + j * 22, 1, 22, [R.STONE, 1]); } for (let j = 0; j < 6; j++) q.box(-56, -110 + j * 22, 112, 1, [R.STONE, 1]); return q.A; });

// ---- rock that goes by: granite, then salt with a flat black forest in it and the cut of an old railway -------------------------------------
const SW = 560, SH = 540;
const rock = (/** @type {string} */ kind) => once(`rock_${kind}`, () => { const q = pen(SW, SH, 1, 0), g = kind === 'granite', r0 = g ? R.SLATE : R.SALT, x0 = -SW / 2;
  q.box(x0, -SH, SW, SH, [r0, g ? 2 : 2]);
  for (let i = 0; i < 46; i++) { const y = -SH + i * SH / 46, a = rnd(i, 4), w = 60 + 220 * rnd(i, 5), x = x0 + rnd(i, 6) * SW; for (const s of [0, -SW]) q.box(Math.max(x0, x + s), y, Math.min(w, SW / 2 - x - s), g ? 9 : 4, [r0, a > 0.5 ? 3 : 1]); }
  if (g) for (let i = 0; i < 26; i++) { const x = x0 + rnd(i, 8) * SW, y = -rnd(i, 9) * SH; q.limb(x, y, x + 30 * (rnd(i, 10) - 0.5), y - 40, 2, 1, [r0, 0]); }
  else { for (let i = 0; i < 11; i++) { // trees pressed flat, roots and all
    const y = -SH + 30 + i * 48, x = x0 + 30 + rnd(i, 12) * 330, l = 130 + 90 * rnd(i, 13), d = rnd(i, 14) > 0.5 ? 1 : -1, s = d > 0 ? x : x + l, K = [R.INK, 1]; q.limb(s, y, s + d * l, y + 6, 9, 3, K); for (let n = 0; n < 6; n++) { q.limb(s + d * l * (0.3 + n * 0.11), y + 2, s + d * (l * (0.3 + n * 0.11) + 22), y + (n % 2 ? -15 : 17), 3, 1, K); q.limb(s, y, s - d * (10 + n * 2), y + (n - 2.5) * 7, 4, 1, K); } }
    q.box(x0, -286, SW, 26, [R.INK, 0]).box(x0, -262, SW, 2, [R.RUST, 3]); for (let x = x0; x < SW / 2; x += 12) q.box(x, -259, 7, 2, [R.TIMBER, 2]); }
  return q.A; });
/** the rock of height h round row y0, gone by so many px */
function strata(/** @type {any} */ r, /** @type {any} */ box, /** @type {number} */ gone, /** @type {number} */ edge, /** @type {number} */ z, lift = 0) {
  const [x0, y0, x1, y1] = box, cx = Math.round((x0 + x1) / 2), g = Math.round(gone); // the wall goes up past the car; at `edge` the granite ends
  const part = (/** @type {any} */ A, /** @type {number} */ from, /** @type {number} */ to) => { for (let n = Math.floor((g + y0 - 300 - from) / SH); n < 999; n++) { const top = from + n * SH - g + y0; if (top > y1) break; if (top + SH < y0 || n < 0 && from > 0) continue; lay(r, A, cx, top + SH, { z, lift, clip: [x0, Math.max(y0, from - g + y0), x1, Math.min(y1, to - g + y0)] }); } };
  if (g < edge) part(rock('granite'), -SH * 4, edge); if (g + y1 - y0 > edge) part(rock('salt'), edge, 1e6);
}
/** how far the car is down, px: slow, then the cables snap and it falls, then it is lowered */
export function down(/** @type {number} */ t) { const cut = blow(14, 0.857), v = 34; if (t < cut) return t * v; const u = t - cut, f = Math.min(u, 7); return cut * v + 90 * f + (u < 7 ? 75 * f * f * (1 - f / 10.5) : 1102) + Math.max(0, u - 7) * 46; }

/** @type {Record<string, any>} */
export const OBJECTS = {
  /** the cable car on its rails. doors: keys, part: 'back' | 'front', sink: keys 0..1 into the floor */
  car: thing([190, 120], (r, t, o, at) => { const s = o.sink ? keyed(o.sink, t) : 0; if (s < 1) car(r, { ...at, y: at.y + Math.round(s * 126 * at.k) }, keyed(o.doors ?? 1, t), o.part, s ? [-999, -99, 9999, at.y] : null); }, { lights: (/** @type {any} */ o) => (o.part === 'back' ? [] : [{ kind: 'fill', x: o.x, y: o.y - 50, radius: 130, k: 0.7, color: 'brass' }]), mark: (/** @type {any} */ o) => [o.x, o.y - 52] }),
  /** the old wall where it opens: halves of stone on two rails, the car behind. open: keys */
  gate: thing([220, 116], (r, t, o, at) => {
    const u = keyed(o.open, t), { x, y, k } = at, z = at.z - 0.014, w = Math.round(104 * k), c = [x - w, -99, x + w, y], s = Math.round(56 * k); if (u > 0) { bar(r, x - w, y - Math.round(110 * k), w * 2, Math.round(110 * k), R.INK[0], z + 0.01); car(r, { x, y: y - 1, k: k * 0.98, z: z + 0.004 }, keyed(o.doors ?? 1, t), '', c); for (const d of [-3, 0]) bar(r, x - w, y + Math.round(d * k), w * 2, 1, R.BRONZE[5], z - 0.002); }
    const d = Math.round(u * 98 * k); for (const e of [-1, 1]) lay(r, STONE2(k), x + e * (s + d), y, { z: z - 0.001, clip: c, dir: e }); if (u > 0 && u < 0.06) bar(r, x, y - Math.round(110 * k), 1, Math.round(110 * k), R.GLOW[3], z - 0.002, 160);
  }, { ramps: ['BRONZE', 'IRON', 'INK', 'GLOW', 'STONE', 'OXBLOOD'] }),
  /** a brass tube no thicker than a pencil, low in the wall. puff: keys */
  tube: thing([12, 12], (r, t, o, at) => { const { x, y, k, z } = at, h = Math.round(17 * k); bar(r, x - 5 * k, y - h, 11 * k, 3, R.BRONZE[5], z); bar(r, x - 5 * k, y - h + 2, 11 * k, 1, R.BRONZE[2], z); bar(r, x + 5 * k, y - h - 1, 2, 5, R.BRONZE[6], z); const u = keyed(o.puff ?? 0, t); if (u > 0) for (let i = 0; i < 9; i++) { const a = (t * 0.7 + i / 9) % 1; bar(r, x + (8 + a * 26) * k, y - h - a * 9 - rnd(i, 2) * 5, 3 - a * 2, 2, R.CLOTH[3], z - 0.001, 40); } }, { mark: (/** @type {any} */ o) => [o.x, o.y - 16] }),
  /** the gray machine on a tripod that makes a place stay what it is. on: keys */
  steadier: thing([34, 62], (r, t, o, at) => { const on = keyed(o.on ?? 1, t); lay(r, once(`steady${at.k}`, () => { const q = pen(40, 64, at.k), G = (/** @type {number} */ i) => [R.PLASTER, i]; for (const x of [-15, 15, 2]) q.limb(0, -32, x, 0, 3, 2, G(2)); q.box(-11, -56, 22, 26, G(3)).box(-11, -56, 22, 3, G(5)).box(-11, -33, 22, 3, G(1)).box(-4, -62, 8, 6, G(2)).box(-8, -50, 9, 9, [R.INK, 1]).box(4, -50, 4, 2, [R.RED, 3]).box(4, -45, 4, 2, G(1)); return q.A; }), at.x, at.y, { z: at.z }); if (on) { const a = Math.floor(t * 3 + o.x) % 3; for (let i = 0; i < 3; i++) bar(r, at.x - 7 * at.k + i * 3 * at.k, at.y - 48 * at.k, 2, 5 * at.k, R.TAB_GLOW[i === a ? 4 : 2], at.z - 0.002, 150); } }, { ramps: ['PLASTER', 'INK', 'RED', 'TAB_GLOW'], lights: (/** @type {any} */ o) => [{ kind: 'fill', x: o.x, y: o.y - 46, radius: 34, k: 0.5, color: 'tab' }] }),
  /** the rock outside one window of the car; fog and a hand on the glass from paragraph 19 on */
  outside: thing([180, 66], (r, t, o, at) => {
    const w = Math.round(o.half * o.lane.p), m = o.lane.size / 1.75, y1 = at.y - Math.round(1.02 * m), y0 = y1 - Math.round(1.22 * m), box = [at.x - w, y0, at.x + w, y1], stop = blow(19, 0.02), gone = down(Math.min(t, stop));
    const fog = keyed([[19, 0, 0], [19, 0.55, 0], [19, 1, 1]], t); if (t < stop + 1) strata(r, box, gone, down(blow(14, 0.857)) + 500, at.z, 0); else bar(r, box[0], y0, w * 2, y1 - y0, R.INK[1], at.z);
    if (fog > 0) { const top = Math.round(y1 - (y1 - y0) * fog); bar(r, box[0], top, w * 2, y1 - top, R.PLASTER[5], at.z - 0.001, 16); for (let i = 0; i < 26 && fog < 1; i++) bar(r, box[0] + i / 26 * w * 2, top - 1 - rnd(i, 3) * 6, w * 2 / 26 + 1, 7, R.PLASTER[5], at.z - 0.001, 16); }
    if (o.hand) hand2(r, t, at.x + o.hand, y0 + 8, at.z - 0.002, [box[0], y0, box[2], y1]);
  }, { ramps: ['SLATE', 'SALT', 'INK', 'MIST', 'RUST', 'TIMBER', 'IRON', 'PLASTER'], mark: (/** @type {any} */ o) => [o.x + (o.hand ?? 0), o.y - Math.round(1.63 * 52.6 * 0.78)] }),
  /** the car in its shaft from far outside */
  fall: thing([480, 270], (r, t, o, at) => { const x0 = at.x - 280, gone = down(t) * 1.6, e = down(blow(14, 0.857)) * 1.6 + 420; strata(r, [x0, 0, x0 + 560, 270], gone, e, at.z + 0.02, 26);
    const jig = t > blow(14, 0.857) && t < blow(14, 0.857) + 7 ? Math.round(rnd(Math.floor(t * 24), 1) * 3 - 1) : 0, x = at.x + jig, y = 190, k = 0.72; bar(r, at.x - 92, 0, 184, 270, R.INK[0], at.z + 0.015); for (const d of [-70, 70]) { bar(r, at.x + d - 2, 0, 4, 270, R.IRON[3], at.z + 0.012); for (let j = -1; j < 12; j++) bar(r, at.x + d - 6, j * 26 - (gone % 26), 12, 3, R.TIMBER[2], at.z + 0.013); }
    const cut = t - blow(14, 0.857); for (const d of [-18, 18]) if (cut < 0) bar(r, x + d, 0, 2, y - 84, R.CLOTH[4], at.z + 0.004, 30); else if (cut < 2.5) for (let j = 0; j < 24; j++) bar(r, x + d + Math.sin(j * 0.7 + cut * 16) * (4 + j * 0.9), y - 96 - j * 7 - cut * 150, 2, 7, R.CLOTH[4], at.z + 0.004, 30);
    car(r, { x, y, k, z: at.z }, 0); if (cut > 0 && cut < 8) for (let i = 0; i < 14; i++) { const a = (t * 2.2 + rnd(i, 5)) % 1; bar(r, x + (i % 2 ? 68 : -70) + (rnd(i, 7) - 0.5) * 16, y - 6 - a * 110, 2, 4, R.GLOW[a < 0.5 ? 4 : 3], at.z - 0.01, 190); }
  }, { ramps: ['BRONZE', 'SLATE', 'SALT', 'INK', 'IRON', 'TIMBER', 'GLOW', 'OXBLOOD', 'CLOTH', 'RUST'], mark: (/** @type {any} */ o) => [o.x, 135] }),
};

// ---- the hand -----------------------------------------------------------------------------------------------------------------------------
/** a long hand, palm to us, fingers up: every finger has a joint more than it should. c: [light, dark of the joints] @param {any} q a pen */
export function longHand(q, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ s, /** @type {any} */ skin, /** @type {any} */ edge, spread = 1, bend = 0) {
  const F = [[-9, -4, -0.42, 30], [-5, -13, -0.17, 46], [0, -15, 0, 52], [5, -13, 0.17, 47], [9, -8, 0.36, 36]];
  q.limb(x, y + 16 * s, x, y, 13 * s, 16 * s, skin); q.oval(x, y - 5 * s, 11 * s, 11 * s, skin);
  for (const [fx, fy, a0, l] of F) { let px = x + fx * s, py = y + fy * s, a = a0 * spread; for (let j = 0; j < 4; j++) { const w = (5.2 - j * 0.7) * s, nx = px + Math.sin(a) * l * s / 4, ny = py - Math.cos(a) * l * s / 4; q.limb(px, py, nx, ny, w, w * 0.84, skin); if (j) q.box(px - w * 0.34, py - 0.5 * s, w * 0.68, Math.max(1, s), edge); px = nx; py = ny; a += (a0 < 0 ? 0.1 : -0.1) * (j + 1) * 0.5 + bend; } }
  return q;
}
/** pressed on the fogged glass: a dot, four more, the whole hand; then it wipes, twice */
function hand2(/** @type {any} */ r, /** @type {number} */ t, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ z, /** @type {number[]} */ clip) {
  const a = secsOf(20, 0.28), b = secsOf(20, 0.62), w = secsOf(21, 0.62); if (t < a) return; const u = clamp((t - a) / (b - a)), D = R.INK[1];
  const A = once('pane_hand', () => longHand(pen(60, 90, 1, 10), 0, -14, 0.72, [R.INK, 1], [R.PLASTER, 5], 1.15).A), dy = Math.round(50);
  if (t < w) { const ys = Math.round(y + 4 + (1 - u) * 46); lay(r, A, x, y + dy, { z, clip: [clip[0], clip[1], clip[2], Math.min(clip[3], Math.max(y + 7, y + 58 - ys + y))] }); }
  else { const v = (t - w) / 1.1, X = (/** @type {number} */ q) => x + Math.round(Math.sin(Math.min(q, 2) * Math.PI * 1) * 44); let lo = x, hi = x; for (let q = 0; q <= Math.min(v, 2); q += 0.05) { lo = Math.min(lo, X(q)); hi = Math.max(hi, X(q)); } bar(r, Math.max(clip[0], lo - 20), y + 4, Math.min(clip[2], hi + 20) - Math.max(clip[0], lo - 20), 40, D, z); if (v < 2.1) lay(r, once('pane_hand2', () => longHand(pen(60, 90, 1, 10), 0, -14, 0.72, [R.PLASTER, 6], [R.INK, 1], 1.15).A), X(v), y + dy, { z: z - 0.001, clip, lift: 20 }); }
}
import { secs as secsOf } from './kit.js';

const clampK = (/** @type {number} */ v) => clamp(v);
const GONE = ['BRONZE', 'IRON', 'INK', 'GLOW', 'PLASTER', 'CLOTH', 'STONE', 'NAVY', 'SKIN'];
Object.assign(OBJECTS, {
  /** a stump of the old pier with the brass tube in it. puff: keys */
  stub: thing([44, 60], (r, t, o, at) => { const { x, y, k, z } = at; lay(r, once(`stub${k}`, () => { const q = pen(44, 62, k), S = (/** @type {number} */ i) => [R.STONE, i]; q.box(-18, -46, 36, 46, S(2)).box(-18, -46, 36, 2, S(4)).box(-22, -12, 44, 12, S(2)).box(-22, -12, 44, 1, S(3)).box(14, -44, 4, 32, S(1)); for (const [a, b, w] of [[-18, -34, 36], [-18, -23, 36]]) q.box(a, b, w, 1, S(1)); q.box(-4, -45, 1, 11, S(1)).box(5, -34, 1, 11, S(1)).box(-9, -23, 1, 11, S(1)).box(-16, -50, 20, 4, S(2)).box(-16, -50, 20, 1, S(3)); return q.A; }), x, y, { z });
    const h = y - Math.round(27 * k), d = o.dir ?? -1; bar(r, x + (d < 0 ? -26 : 18) * k, h, 8 * k, 3, R.BRONZE[5], z - 0.001); bar(r, x + (d < 0 ? -26 : 18) * k, h + 2, 8 * k, 1, R.BRONZE[2], z - 0.001); bar(r, x + d * 27 * k, h - 1, 2, 5, R.BRONZE[6], z - 0.002);
    const u = keyed(o.puff ?? 0, t); if (u > 0) for (let i = 0; i < 9; i++) { const a = (t * 0.7 + i / 9) % 1; bar(r, x + d * (28 + a * 24) * k, h - a * 9 - rnd(i, 2) * 5, 3 - a * 2, 2, R.CLOTH[3], z - 0.002, 40); } }, { ramps: GONE, mark: (/** @type {any} */ o) => [o.x - 20, o.y - 28] }),
  /** two black vans up on the street, over the edge of the trench. come: keys */
  vans: thing([240, 60], (r, t, o, at) => { const u = keyed(o.come, t); if (u <= 0) return; const { k, z } = at, y = at.y - Math.round(3.42 * 35.4 * k); for (const i of [0, 1]) { const x = Math.round(at.x + (i * 108 + (1 - u) * (300 + i * 60)) * k); lay(r, once(`van${k}`, () => { const q = pen(104, 52, k), K = (/** @type {number} */ n) => [R.INK, n]; q.poly([[-50, -8], [-50, -26], [-34, -44], [48, -44], [50, -8]], K(1)).box(-34, -44, 82, 2, K(3)).poly([[-45, -27], [-33, -41], [-22, -41], [-22, -27]], [R.NAVY, 3]).box(-20, -41, 1, 32, K(0)).box(-50, -18, 100, 1, K(2)); for (const a of [-32, 32]) q.oval(a, -6, 8, 7, K(0)).oval(a, -6, 3.5, 3, K(3)); q.glow(200).box(-51, -20, 4, 5, [R.GLOW, 4]); return q.A; }), x, y, { z }); if (u > 0.9) bar(r, x - 76 * k, y - 17 * k, 24 * k, 3, R.GLOW[2], z + 0.001, 90); } }, { ramps: GONE, mark: (/** @type {any} */ o) => [o.x + 20, o.y - 130], lights: (/** @type {any} */ o) => [{ kind: 'fill', x: o.x - 50, y: o.y - 110, radius: 60, k: 0.5, color: 'head' }] }),
  /** one wet bare footprint in the mud, long and narrow */
  sole: thing([16, 12], (r, t, o, at) => { const { x, y, z } = at, k = at.k * 1.2, N = R.NAVY, d = o.odd ? 1 : -1, X = x + d * 5 * k; for (const [a, b, w, h] of [[-3, -5, 6, 1], [-4, -4, 8, 2], [-3, -2, 6, 2], [-2, 0, 5, 2], [-3, 2, 6, 2]]) bar(r, X + a * k, y + b * k, Math.max(2, w * k), Math.max(1, h * k), N[4], z + 0.001); for (let i = 0; i < 5; i++) bar(r, X + (-4 + i * 1.9) * k, y - (8 - Math.abs(i - 1)) * k, 1, 2, N[4], z + 0.001); bar(r, X - 2 * k, y - 4 * k, 2, 1, N[6], z, 20); }, { ramps: GONE }),
  /** warm water out of a crack in the rock */
  seep: thing([20, 70], (r, t, o, at) => { const u = keyed(o.run ?? 1, t); if (u <= 0) return; const { x, y, k } = at, z = at.z - 0.03, N = R.NAVY; const S = R.STONE, seam = (/** @type {number} */ i) => Math.round((Math.sin(i * 0.42) * 4 + (i % 5 > 2 ? 1 : 0)) * k), beat = 0.55 + 0.45 * Math.sin(t * 1.3); for (let i = 0; i < 24; i++) { const w = Math.round((1 + 5 * Math.sin(Math.min(1, i / 23) * Math.PI)) * k), X = x + seam(i), Y = y - Math.round((74 - i * 3) * k), H = Math.ceil(3 * k); bar(r, X + w, Y, 1, H, S[4], z); bar(r, X - w, Y, w * 2, H, R.INK[0], z - 0.0004); if (w > 2) bar(r, X - 1, Y, 2, H, R.FLAME[2], z - 0.0008, 20 + Math.round(40 * beat)); }
    for (const [i, d, h] of [[7, 1, 5], [15, -1, 5]]) bar(r, x + seam(i) + d * h * 0.7 * k, y - (74 - i * 3 + h * 0.5) * k, h * 0.8 * k, 1, R.INK[0], z); for (let i = 0; i < 9; i++) { const q = (t * 0.33 + i / 9) % 1; bar(r, x - (6 + q * 34 + rnd(i, 2) * 8) * k, y - (30 + rnd(i, 5) * 30 + q * 10) * k, 2, 2, S[q < 0.5 ? 5 : 4], z - 0.003); } for (const [dx, h, v] of [[0, 62, 50], [3, 50, 66], [-4, 40, 58]]) { bar(r, x + dx, y - h * k * u, 2, h * k * u, N[4], z - 0.001, 16); for (let i = 0; i < 4; i++) { const a = (t * v / 60 + i / 4) % 1; bar(r, x + dx, y - h * k * (1 - a), 1, 4, N[6], z - 0.002, 60); } } bar(r, x - 14 * k, y - 1, 30 * k, 2, N[4], z - 0.002, 30); }, { ramps: [...GONE, 'FLAME'], mark: (/** @type {any} */ o) => [o.x, o.y - 46], lights: (/** @type {any} */ o) => [{ kind: 'fill', x: o.x, y: o.y - 40, radius: 40, k: 0.7, color: 'amber' }] }),
  /** the arm that comes out of the dark of the car and over his shoulder. u: keys 0..1; to: where the shoulder is, px from x */
  reach: thing([60, 70], (r, t, o, at) => { const u = keyed(o.u, t); if (u <= 0) return; const { x, y, k, z } = at, d = o.dir ?? 1, S = R.SHADE ?? R.SALT, L = S[S.length - 2], D = S[S.length - 4] ?? S[1], s = k, n = Math.round(u * 6) / 6, far = 46 * s, hx = x - d * 3 * s - d * (1 - n) * far, hy = y - 52 * s;
    const A = once(`reach${k}${n}`, () => { const q = pen(150, 90, k), L = [R.SALT, R.SALT.length - 2], D = [R.SALT, R.SALT.length - 4], K = [R.INK, 2]; q.limb(-70, -30, -34, -50, 7, 6, K).limb(-34, -50, -6, -47, 6, 5, L).limb(-35, -50, -26, -49, 7.6, 7, [R.INK, 3]).limb(-7, -47, 2, -45, 6, 7, L);
      for (let i = 0; i < 4; i++) { let px = 1 + i * 2.2, py = -46 + i * 0.4, a = 1.25 - i * 0.1; for (let j = 0; j < 4; j++) { const l = 6.4 - j * 0.5, nx = px + Math.sin(a) * l, ny = py + Math.cos(a) * l; q.limb(px, py, nx, ny, 2.6, 2.1, i % 2 ? L : [R.SALT, R.SALT.length - 3]); q.box(nx - 1.2, ny - 1, 2.4, 2, D); px = nx; py = ny; a -= 0.42; } } return q.A; });
    lay(r, A, hx + d * 4 * s, y, { z, dir: d, lift: 10, clip: o.clip ? [x - o.clip * k, 0, x + o.clip * k, 999] : null }); void hy; }, { ramps: ['SALT', 'INK'], mark: (/** @type {any} */ o) => [o.x, o.y - 50] }),
  /** the door of the car from inside: two leaves full of rivets, three bolts. bolts: keys 0..1, open: keys */
  cardoor: thing([90, 130], (r, t, o, at) => { const { x, y, z } = at, k = at.k / 1.48, b = keyed(o.bolts ?? 0, t), u = keyed(o.open ?? 0, t), h = Math.round(118 * k), w = Math.round(38 * k); bar(r, x - w, y - h, w * 2, h, R.INK[0], z + 0.001);
    for (const s of [-1, 1]) { const d = Math.round(w * u * 0.92); lay(r, once(`cdoor${k}${s}`, () => { const q = pen(42, 122, k), L = s < 0; q.box(-19, -118, 38, 118, B(3)).box(-19, -118, 38, 2, B(5)).box(L ? 17 : -19, -118, 2, 118, B(L ? 1 : 5)).box(-13, -108, 26, 40, B(2)).box(-13, -108, 26, 1, B(1)).box(-13, -69, 26, 1, B(4)).box(-13, -44, 26, 34, B(2)).box(-13, -11, 26, 1, B(4)); for (let i = 0; i < 9; i++) q.box(-17, -112 + i * 13, 2, 2, B(6)).box(14, -112 + i * 13, 2, 2, B(6)); for (let i = 0; i < 4; i++) q.box(-10 + i * 6.4, -64, 2, 2, B(6)).box(-10 + i * 6.4, -49, 2, 2, B(6)); return q.A; }), x + s * (Math.round(19 * k) + d), y, { z, clip: [x - w, 0, x + w, 999], lift: 6 }); }
    if (!u) for (const yy of [92, 56, 22]) { bar(r, x - (13 - b * 17) * k, y - yy * k, 26 * k, 5 * k, R.IRON[6], z - 0.001); bar(r, x - (13 - b * 17) * k, y - yy * k + 4 * k, 26 * k, 1, R.IRON[2], z - 0.002); } }, { ramps: ['BRONZE', 'IRON', 'INK'], mark: (/** @type {any} */ o) => [o.x, o.y - 70] }),
  /** what is outside the window while Vance pulls the lever: his slicker, two knocks on the glass, boots, then stone */
  ledge: thing([180, 66], (r, t, o, at) => { const w = Math.round(o.half * o.lane.p), m = o.lane.size / 1.75, y1 = at.y - Math.round(1.02 * m), y0 = y1 - Math.round(1.22 * m), c = [at.x - w, y0, at.x + w, y1], f = 2.7 * m / 182, up = Math.round(keyed(o.go, t) * 3.1 * m), g = Math.round(0.42 * m), O = R.FLAME ?? R.GLOW, Y = [0x946c24, 0xbe9236, 0xdeb858, 0x66491a]; bar(r, c[0], y0, w * 2, y1 - y0, R.NAVY[1], at.z); for (let i = 0; i < 9; i++) { const yy = at.y + 2 + i * g - up; if (yy < y1 && yy + g > y0) bar(r, c[0], Math.max(y0, yy), w * 2, Math.min(yy + g - 1, y1) - Math.max(y0, yy), R.STONE[i % 2 ? 2 : 3], at.z - 0.0005); }
    const tap = keyed(o.tap ?? 0, t); lay(r, once(`slicker${f}${tap > 0.5 ? 1 : 0}`, () => { const q = pen(110, 190, f, 4); q.poly([[-24, -150], [24, -150], [34, -42], [-34, -42]], Y[1]).poly([[8, -150], [24, -150], [34, -42], [14, -42]], Y[0]).box(-1, -150, 2, 108, Y[3]).oval(0, -164, 17, 16, [R.SKIN, 3]).oval(0, -168, 27, 9, Y[2]).oval(0, -176, 16, 11, Y[1]).box(-27, -167, 54, 3, Y[0]).box(-10, -163, 5, 2, [R.INK, 0]).box(5, -163, 5, 2, [R.INK, 0]).box(-8, -154, 16, 7, [R.CLOTH, 3]); q.box(-22, -42, 17, 40, [R.INK, 2]).box(5, -42, 17, 40, [R.INK, 2]).box(-28, -6, 24, 8, [R.INK, 1]).box(4, -6, 24, 8, [R.INK, 1]).box(-22, -42, 3, 36, [R.INK, 4]).box(5, -42, 3, 36, [R.INK, 4]); if (tap > 0.5) q.limb(24, -140, 42, -122, 12, 11, Y[1]).limb(42, -122, 38, -146, 11, 9, Y[2]).limb(38, -148, 38, -158, 8, 6, [R.SKIN, 4]); else q.limb(25, -142, 36, -96, 12, 10, Y[0]); return q.A; }), at.x + 20, at.y + Math.round(0.5 * m) - up, { z: at.z - 0.001, clip: c, lift: 26 }); void O; }, { ramps: [...GONE, 'NAVY', [0x66491a, 0x946c24, 0xbe9236, 0xdeb858]] }),
});

// ---- over the whole picture -----------------------------------------------------------------------------------------------------------------
/** what a helmet saw: the frame of the recorder and its clock, in the part x0..x1 of the chapter */
export const EFFECTS = {
  rec: { high: true, wide: true, make: (/** @type {any} */ _c, /** @type {any} */ o) => ({ reset() {}, update() {}, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ s) {
    const f = s.zoom ?? 1, w = 480 / f, h = 270 / f, x = Math.round((s.camX ?? 0) + (s.focusX ?? 0.5) * 480 - w / 2), y = Math.round((s.camY ?? 0) + (s.focusY ?? 0.5) * 270 - h / 2), C = R.CRT[R.CRT.length - 1], z = 0.02; if (x + w / 2 < o.x0 || x + w / 2 > o.x1) return;
    const e = (/** @type {number} */ a, /** @type {number} */ b, /** @type {number} */ c, /** @type {number} */ d) => bar(r, a, b, c, d, C, z, 70);
    for (const sx of [0, 1]) for (const sy of [0, 1]) { const px = sx ? x + w - 8 : x + 8, py = sy ? y + h - 8 : y + 8; e(sx ? px - 12 : px, py, 12, 1); e(px, sy ? py - 8 : py, 1, 8); }
    const sec = 48 + Math.floor(t) % 12, A = once(`rec${sec}`, () => { const q = pen(80, 10, 1, 0); q.glow(70).text(`01:39:${sec}`, -38, -7, C); return q.A; }); lay(r, A, x + 56, y + 21, { z }); if (Math.floor(t * 1.5) % 2) bar(r, x + 52, y + 14, 4, 4, R.RED[3], z, 70); const b = (t * 31) % (h + 60); bar(r, x, y + b, w, 1, C, z, 24);
  } }) },
};
