// @ts-check
// What calls. Red, wet, as high as a horse at the shoulder, heavy in front and low behind. No eyes, no ears, nowhere to put them: only the mouth, and the mouth goes on moving.
// body: the engine's four legs with a row of its own; the walk goes by the way it makes, so no foot slides.
import { Z } from '../../pixelcore/engine/pixelcore.js';
import { createBody } from '../../pixelcore/engine/body.js';
import { materialId } from '../../pixelcore/engine/gfx/material.js';
import { onFour } from '../../pixelcore/engine/body/onFour.js';
import { QV } from '../../pixelcore/engine/anim/quad-poses.js';
import { BEAR } from '../../pixelcore/rows/onFour.js';
import { laneOf } from '../../pixelcore/sets/physics.js';
import { clamp, ease, keyed, rnd, secs, blow } from './kit.js';

export const HIDE = [0x1e0509, 0x3e0a10, 0x6a1418, 0x9a2422, 0xc63f30, 0xea7a5c], GUM = [0x3a0c14, 0x6e1c26, 0xa83a3c, 0xd66a5c, 0xf0a08a], CLAW = [0x140a0c, 0x2a1416, 0x4a2826, 0x7c5a4c, 0xb89a82, 0xe6d2b4], WET = [0xffd8c4], TOOTH = [0x8a7460, 0xd8c4a4, 0xf6ead0], GULLET = [0x120205, 0x2a050a];
/** June after the river: smaller, slighter, a shade paler, like something that has only just been made */
export const YOUNG = [0x260a10, 0x4e141c, 0x84262c, 0xb8443e, 0xdc6e56, 0xf6a688];
const spines = (/** @type {number} */ n, /** @type {number} */ h) => Array.from({ length: n }, (_, i) => { const s = 0.99 - i * (0.94 / n), y = 1.06 - 0.22 * (1 - s) ** 1.2 - (s > 0.9 ? 0.06 : 0); return { of: 'trunk', from: [s, y - 0.05], to: [s - 0.045, y + h * (0.6 + 0.4 * rnd(i, 3))], r: [0.034, 0.006], half: 0.5, ramp: 'dark' }; });
const ROW = [BEAR, { metres: 1.7, length: 1.28, colors: { coat: HIDE, pale: GUM, dark: CLAW, edge: WET },
  trunk: [[0, 0.64, 0.42, 0.1], [0.08, 0.74, 0.34, 0.15], [0.22, 0.8, 0.33, 0.17], [0.42, 0.86, 0.33, 0.18], [0.62, 0.98, 0.33, 0.21], [0.78, 1.09, 0.34, 0.23], [0.9, 1.08, 0.4, 0.21], [1, 0.9, 0.5, 0.15]],
  neck: { at: [0.94, 0.84], len: 0.36, a: [4, -16], r: [[0, 0.28], [0.5, 0.23], [1, 0.19]], half: 0.85 },
  head: { r: [0.24, 0.17, 0.18], pitch: -14, muzzle: { len: 0.3, r: [0.135, 0.085], up: 0.02, drop: 0.03, half: 1 }, cheek: [-0.06, -0.08, 0.08, 0.13], eye: [0.1, 0.02, 0.1] },
  ear: null, tail: { at: [0.02, 0.62], len: 0.3, r: [[0, 0.07], [0.5, 0.045], [1, 0.015]], carry: -54, curl: 10 }, lumps: spines(8, 0.13),
  marks: [{ on: 'trunk', b: [0.74, 2], ramp: 'pale', step: -1 }, { on: 'neck', b: [0.72, 2], ramp: 'pale', step: -1 }, { on: 'muzzle', b: [0.45, 2], ramp: 'pale', step: -1 }, { on: 'trunk', bars: { every: 0.13, duty: 0.3, skew: 0.5 }, b: [0.2, 0.74], ramp: 'coat', step: -1 }, { on: 'foot', ramp: 'dark' }, { on: 'legs', s: [2, 3.4], ramp: 'dark' }],
  eyeSize: 0.01, eyeColor: HIDE[2], noseColor: GUM[1] }];
const YROW = [...ROW, { eyeColor: YOUNG[2], length: 1.12, colors: { coat: YOUNG, pale: GUM, dark: CLAW, edge: WET }, lumps: spines(6, 0.07), head: { r: [0.23, 0.19, 0.19], pitch: -10, muzzle: { len: 0.15, r: [0.125, 0.085], up: 0.0, drop: 0.02, half: 1 }, cheek: [-0.02, -0.06, 0.07, 0.1], eye: [0.1, 0.02, 0.1] }, neck: { at: [0.92, 0.84], len: 0.42, a: [34, 20], r: [[0, 0.22], [0.5, 0.16], [1, 0.14]], half: 0.85 } }];

/** what it does when it stands @type {Record<string, any>} */
export const POSES = {
  stand: { chest: 0.97, neck: -6, feet: [[0.06, 0], [-0.12, 0], [-0.06, 0], [0.1, 0]] },
  listen: { chest: 1.02, hip: 0.97, neck: 26, head: 12, tilt: 14, feet: [[0.08, 0], [-0.1, 0], [-0.05, 0], [0.09, 0]] },
  call: { chest: 1.04, neck: 20, head: 22, jaw: 0.7, feet: [[0.1, 0], [-0.1, 0], [-0.06, 0], [0.1, 0]] },
  low: { hip: 0.86, chest: 0.66, shift: 0.05, neck: -24, head: 12, jaw: 0.3, feet: [[0.22, 0], [0.04, 0], [-0.16, 0], [0.04, 0]] },
  lean: { hip: 0.92, chest: 1.02, shift: 0.16, neck: 4, head: -4, feet: [[-0.06, 0], [-0.2, 0], [-0.3, 0], [-0.16, 0]] },
  sleep: { hip: 0, chest: 0, nose: 0.06, steep: 42, face: -4, arc: -4, feet: [[0.34, 0, 0.1], [0.26, 0], [0.3, 0, 0.1], [0.4, 0]], heel: 1, drop: 1 },
  lie: { hip: 0, chest: 0.04, neck: 12, feet: [[0.36, 0, 0.06], [0.28, 0], [0.34, 0, 0.05], [0.42, 0]], heel: 1, drop: 1 },
  side: { hip: 0, chest: 0, neck: -10, head: -6, jaw: 0.5, roll: 50, feet: [[0.34, 0, 0.3], [0.46, 0.04, 0.2], [-0.1, 0, 0.3], [-0.2, 0.05, 0.2]], drop: 1 },
  rear: { hip: 0.84, chest: 1.55, shift: -0.12, neck: 10, head: 4, jaw: 1, feet: [[0.34, 0.7], [0.14, 0.5], [-0.02, 0], [0.16, 0]], fold: 0.5 },
  sit: { hip: 0.05, chest: 1.06, tuck: 0.2, neck: 20, head: 0, feet: [[0, 0], [-0.1, 0], [0.5, 0], [0.6, 0]], heel: 1 },
  phone: { hip: 0.05, chest: 1.06, tuck: 0.2, neck: 8, head: 0, tilt: 10, feet: [[0.34, 0.62, 0.1], [-0.1, 0], [0.5, 0], [0.6, 0]], heel: 1, fold: 0.5 },
  eat: { hip: 0.94, chest: 0.72, neck: -40, nose: 0.06, face: -50, arc: -10, jaw: 0.4, feet: [[0.16, 0], [-0.06, 0], [-0.1, 0], [0.1, 0]] },
};
/** a mouth that talks: two or three shapes a second, as somebody else's words make them */
export const speak = (/** @type {number} */ t, seed = 1, slow = 1) => { const n = t * 5.4 / slow, i = Math.floor(n), a = rnd(i, seed, 11), b = rnd(i + 1, seed, 11), q = rnd(Math.floor(n / 9), seed, 12) > 0.2 ? 1 : 0.15; return (0.12 + 0.66 * (a + (b - a) * ease(n - i))) * q; };

/** @type {Map<string, any>} */ const BODIES = new Map();
/** one body for each size and kind; z and the light it takes are set when it is made @param {number} H @param {number} z @param {any} o */
function bodyOf(H, z, o) {
  const key = `${H}|${z.toFixed(4)}|${o.young ? 1 : 0}|${o.dark ?? 0}|${o.glow ?? 0}|${o.id ?? ''}`; let b = BODIES.get(key);
  if (!b) { const dye = o.dark ? (/** @type {number[]} */ R) => R.map((c) => mix(c, 0x10060c, o.dark)) : (/** @type {number[]} */ R) => R, rows = o.young ? YROW : ROW, cols = { coat: dye(o.young ? YOUNG : HIDE), pale: dye(GUM), dark: dye(CLAW), edge: dye(WET) };
    b = createBody({ built: onFour(), row: [...rows, { colors: cols }], size: H, z, shadow: o.shadow ?? !o.dark, edge: [{ color: cols.edge[0], light: [-0.35, -1] }], mat: materialId({ receive: o.glow ?? 0.5, rim: false }) }); BODIES.set(key, b); }
  return b;
}
export const mix = (/** @type {number} */ a, /** @type {number} */ b, /** @type {number} */ k) => [16, 8, 0].reduce((v, s) => v | (Math.round(((a >> s) & 255) * (1 - k) + ((b >> s) & 255) * k) << s), 0);
/** draw one. q: { x, y, z, H, dir, pose | from, to, u | gait, way, jaw, t, yaw } → its body, built @param {any} r @param {any} q */
export function drawBeast(r, q) {
  const B = bodyOf(q.H, q.z, q), dir = q.dir ?? 1, S = (/** @type {any} */ p) => { if (typeof p === 'string' && ['walk', 'trot', 'gallop', 'sneak'].includes(p)) { const g = STRIDE[p], k = (q.way ?? 0) / (g * q.H); B.set(p, ((k % 1) + 1) % 1); } else B.set(typeof p === 'string' ? POSES[p] ?? p : p); };
  B.heading = q.yaw !== undefined ? q.yaw : dir < 0 ? Math.PI : 0;
  if (q.was !== undefined && q.u < 1) { S(q.was); const a = Float64Array.from(B.vec); S(q.pose); const k = ease(q.u); for (let i = 0; i < a.length; i++) B.vec[i] = a[i] + (B.vec[i] - a[i]) * k; } else S(q.pose);
  const t = q.t ?? 0, jaw = Math.max(0, q.jaw ?? B.vec[QV.JAW]); B.vec[QV.JAW] = 0; B.vec[QV.CHEST] += 0.012 * Math.sin(t * 1.9 + (q.seed ?? 0)) * (q.breath ?? 1); B.vec[QV.EYE] = 0;
  B.build(); B.draw(r, Math.round(q.x), Math.round(q.y), q.z); jawOf(r, B.J, q, jaw);
  return B;
}
/** the jaws, drawn over the head: hinge far back under the cheek, a long lower jaw, gum, teeth of two lengths, wet inside @param {any} r @param {any} J @param {any} q @param {number} jaw */
function jawOf(r, J, q, jaw) {
  const dye = (/** @type {number[]} */ R) => (q.dark ? R.map((c) => mix(c, 0x10060c, q.dark)) : R), C = dye(q.young ? YOUNG : HIDE), G = dye(GUM), T = dye(TOOTH), IN = dye(GULLET), H = q.H, px = (/** @type {number} */ v) => v * H;
  let fx = J.nose[0] - J.head[0], fy = J.nose[1] - J.head[1]; const len = Math.hypot(fx, fy); if (len < px(0.12)) return; fx /= len; fy /= len; const s = fx < 0 ? -1 : 1, gx = -fy * s, gy = fx * s;      // g: up off the face
  const hx = J.head[0] - fx * px(0.02) - gx * px(0.085), hy = J.head[1] - fy * px(0.02) - gy * px(0.085), tx = J.nose[0] - fx * px(0.03) - gx * px(0.07), ty = J.nose[1] - fy * px(0.03) - gy * px(0.07), L = Math.hypot(tx - hx, ty - hy), base = Math.atan2((ty - hy), (tx - hx) * s), a = base - (0.03 + jaw * 0.62), ca = Math.cos(a) * s, sa = Math.sin(a), LL = L * 0.96;
  const z = q.z - 0.003, rows = new Map(), put = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ c) => { const k = `${Math.round(y)}`; let m = rows.get(k); if (!m) rows.set(k, m = new Map()); m.set(Math.round(x), c); };
  // inside: between the upper line and the lower one
  const open = 0.03 + jaw * 0.62; if (jaw > 0.06) for (let u = 2; u < L; u += 0.7) for (let w = 0; w <= 1; w += 0.5 / Math.max(1, u * open)) { const b = base - open * w; put(hx + Math.cos(b) * s * u, hy + Math.sin(b) * u, u < L * 0.4 ? IN[0] : w > 0.55 ? IN[1] : IN[0]); }
  if (jaw > 0.25) for (let u = L * 0.2; u < LL * 0.78; u += 0.6) for (let v = 0; v < px(0.035); v += 0.6) put(hx + ca * u + gx * (v + 1), hy + sa * u + gy * (v + 1), v > px(0.02) ? G[2] : G[1]);
  // the lower jaw
  for (let u = -px(0.03); u < LL; u += 0.5) { const k = u / LL, th = px(0.115) * (1 - 0.45 * Math.max(0, k)) * (k > 0.86 ? Math.sqrt(Math.max(0, 1 - ((k - 0.86) / 0.14) ** 2)) : 1), nx = -sa * s * -1, ny = -Math.abs(Math.cos(a)); for (let v = 0; v < th; v += 0.5) { const w = v / th; put(hx + ca * u + nx * -v * s * s, hy + sa * u + ny * v, v < 1 ? G[2] : w < 0.3 ? C[3] : w < 0.62 ? C[2] : w < 0.86 ? C[1] : C[0]); } }
  // the upper lip and the teeth
  for (let u = px(0.02); u < L; u += 0.6) put(hx + Math.cos(base) * s * u, hy + Math.sin(base) * u + 0.4, u > L * 0.8 ? G[3] : G[1]);
  const step = Math.max(2, Math.round(px(0.045))); for (let u = L * 0.3, i = 0; u < L - 1; u += step, i++) { const h = px(i % 3 === 1 ? 0.07 : 0.042) * (jaw > 0.1 ? 1 : 0.7); for (let v = 0; v < h; v += 0.8) put(hx + Math.cos(base) * s * u - gx * v, hy + Math.sin(base) * u - gy * v, v > h - 1.4 ? T[2] : T[1]);
    if (jaw > 0.1) { const g2 = px(i % 3 === 0 ? 0.06 : 0.035); for (let v = 0; v < g2; v += 0.8) put(hx + ca * (u + step / 2) + gx * v, hy + sa * (u + step / 2) + gy * v, v > g2 - 1.4 ? T[2] : T[0]); } }
  r.batch.style({ z, occ: 0.8, emis: 0, mat: materialId({ receive: q.glow ?? 0.5, rim: false }) });
  for (const [ky, m] of rows) { const y = Math.round(q.y) - Number(ky), xs = [...m.keys()].sort((a1, b1) => a1 - b1); let i = 0; while (i < xs.length) { let j = i; while (j + 1 < xs.length && xs[j + 1] === xs[j] + 1 && m.get(xs[j + 1]) === m.get(xs[i])) j++; r.batch.rect(Math.round(q.x) + xs[i], y, j - i + 1, 1, m.get(xs[i])); i = j + 1; } }
  r.batch.style({ mat: 0, emis: 0 });
}
/** heights it goes in one stride */
export const STRIDE = /** @type {Record<string, number>} */ ({ walk: 0.92, trot: 1.5, gallop: 3, sneak: 0.72 });
export const BEAST_RAMPS = [HIDE, YOUNG, GUM, CLAW, WET, TOOTH, GULLET];
void Z; void laneOf; void clamp; void keyed; void secs; void blow;
