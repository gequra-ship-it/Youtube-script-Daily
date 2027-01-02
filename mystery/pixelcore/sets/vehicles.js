// @ts-check
// vehicles — WHAT CARRIES PEOPLE: on wheels, on rails, on water, in the air, on a rope. Pictures of dots (physics.js createArt), worn and mended.
//
//   VEHICLE_ACTORS[kind].make(ctx, opts) → { reset(), update(dt, t, shot, wind), draw(r, t, shot), at(t, shot) → { x, y }, high }
//     road    car pickup van truck bus policecar ambulance · rail  train railcar · hand  handcart bicycle · headon (one that faces the lens)
//     water   canoe rowboat ferry ship · air  drone helicopter cablecar
//   opts  x, y (wheels: the road row · hulls: the water row · air: the middle), depth, scale, seed, silhouette, haze · dir 1 | -1 · t0 t1
//     to, speed     where it goes from t0 on: x, or [[t, x, speed?, 'brake'?], …]; it gathers way and brakes ('brake': it stops hard: nose down, smoke,
//                   marks on the road, then it rocks back) · rolling: it is under way when it starts · loop: seconds after which it comes again (traffic)
//     lights        false: off · lamps: [[t, true | false | 'flicker' | 'flash'], …]: its lamps come on, go out, fail, blink twice, by themselves at t
//     doors         [[t open, t shut?], …] its near door: cars swing, vans slide, buses fold, by itself (the lamp inside lights the ground)
//     jolts         [[t, strength 1], …] something pushes it: it rocks on its springs · dead: an engine that is off · colors: [dark … light] of its paint
//     passing       t or [t, …]: it crosses the whole picture close to the lens at t, in `secs` 0.7 s (use depth -4: a dark mass, lit windows, its beam)
//     crew          roles of people.js that sit in it (canoe and rowboat: the first one rows; car, truck: behind the glass as a shape) · swell: { amp, len }
//   headon  of: 'car' (any of the road), depth: 40, come: [[t, depth, seconds, 'brake'?], …]: two lamps in the dark that grow · lamps as above
//
// WHEELS turn by the way they went: angle = px / radius; over 1 hole a frame they blur. The body stands on springs and answers what pushes it (ride()).
// IT HAS A FAR SIDE: what rolls is a solid. Its end, its bonnet and its roof are swept to the vanishing point of the picture (solidOf), so it shows its
// nose on the one side of the frame, its tail on the other, and turns as it goes by, like the boxes of scene3d.js.
// Proportions (35 px a metre): a car is 3 wheels high, 4.5 wheels from axle to axle, its sill at the height of the axle.
// HULLS are carried by evalSwell(): bow and stern each ride their own water, and the pitch is the difference.

import { Z, hash1, hash2 } from '../engine/pixelcore.js';
import { SLATE, TIMBER, BRONZE, PAPER, RED, GLOW, BRINE, SET_RAMPS, lightColor } from './palette.js';
import { clamp, createArt, evalSwell, laneOf, rideSwell, smooth, waterline, windOf } from './physics.js';
import { createPerson, roleOf } from './people.js';
import { wetOf } from './creatures.js';

const TAU = Math.PI * 2;
/** the paints, dark to light: old enamel, never clean */
export const PAINT = Object.freeze({
  steel: [0x10151b, 0x1c242d, 0x2d3843, 0x43505c, 0x5f6e7a, 0x84929c], green: [0x0f1917, 0x1a2b27, 0x2a423b, 0x3f5f54, 0x5b8071, 0x82a392], red: [0x1e0f0f, 0x341917, 0x512622, 0x70362e, 0x914d41, 0xb57363],
  cream: [0x2e2a24, 0x4d463b, 0x6c6353, 0x8d826d, 0xaea289, 0xcfc4aa], blue: [0x0e1522, 0x1a2639, 0x2a3c56, 0x3f5677, 0x5c7698, 0x86a0bc], rust: [0x1a100d, 0x331d15, 0x553020, 0x7a4730, 0x9f6446, 0xc18a66], brown: [0x15110e, 0x272019, 0x3b3027, 0x534538, 0x6d5d4d, 0x8c7a67], white: [0x343a42, 0x555d66, 0x7c858d, 0xa2aab0, 0xc3c9cb, 0xe0e3e0],
});
/** filler and primer on a mended place */ const PRIMER = [0x171413, 0x2a2422, 0x3d3532, 0x544a46, 0x6c615b, 0x877b73];
const GLASS = [0x0a1117, 0x121d26, 0x1d2e3a, 0x2f4756, 0x4b6878, 0x7895a0], RUBBER = [0x08090c, 0x111317, 0x1c1f25, 0x2c3037, 0x444a52], SOIL = SET_RAMPS.SOIL;

// ---------------------------------------------------------------------------------------------------------------- the way
/** Where it is: a function of time. It gathers way, keeps its speed and brakes. @param {any} o @param {number} x0 @param {{ speed: number, soft?: number }} q */
export function wayOf(o, x0, q) {
  const soft = q.soft ?? 1.6, list = o.to === undefined ? [] : Array.isArray(o.to) ? o.to : [[o.t0 ?? 0, o.to]];
  /** a, b: seconds it gathers way, brakes @type {{ t: number, x: number, d: number, v: number, T: number, a: number, b: number, hard: boolean }[]} */ const legs = []; let x = x0, free = -1e9;
  for (const [t, to, sp, how] of list) {
    const d = to - x, D = Math.abs(d), v = Math.max(1, sp ?? o.speed ?? q.speed), hard = how === 'brake'; let a = o.rolling && !legs.length ? 0 : soft, b = hard ? Math.max(0.25, v / 290) : soft;
    const f = Math.min(1, (2 * D) / v / (a + b || 1)); a *= f; b *= f; const T = D / v + (a + b) / 2, t0 = Math.max(t, free); legs.push({ t: t0, x, d, v, T, a, b, hard }); x = to; free = t0 + T;
  }
  const P = (/** @type {number} */ t) => {
    if (o.track) return o.track(t).x;
    if (o.loop && legs.length) { const L = legs[0], c = t - L.t; if (c > 0) t = L.t + (c % Math.max(o.loop, L.T)); }
    let p = x0; for (const L of legs) { const s = t - L.t; if (s <= 0) break; const sg = Math.sign(L.d); if (s >= L.T) { p = L.x + L.d; continue; } p = L.x + sg * (s < L.a ? (L.v * s * s) / (2 * L.a) : s > L.T - L.b ? Math.abs(L.d) - (L.v * (L.T - s) ** 2) / (2 * L.b) : L.v * (s - L.a / 2)); }
    return p;
  };
  const first = o.track ? o.track(1e4).x - o.track(0).x : legs.length ? legs[0].d : 0, top = Math.max(400, ...legs.map((L) => L.v * 1.5)), moves = Boolean(o.track || legs.length);
  const push = (/** @type {number} */ t) => { const e = 0.04, a = (P(t + e) - 2 * P(t) + P(t - e)) / (e * e); return Math.abs(a) > 900 ? 0 : a; };
  return {
    /** @param {number} t */
    at(t) { const x1 = P(t); if (!moves) return { x: x1, v: 0, a: 0 }; const v = (P(t + 0.05) - P(t - 0.05)) / 0.1, a = (P(t + 0.25) - 2 * x1 + P(t - 0.25)) / 0.0625; return { x: x1, v: Math.abs(v) > top ? 0 : v, a: clamp(a, -60, 60) }; },
    legs, push,
    /** what its springs make of the last second and a half of pushes, px/s2: it swings on after a stop @param {number} t @param {number} [hz] @param {number} [zeta] */
    ride(t, hz = 1.5, zeta = 0.24) { if (!moves) return 0; const w = TAU * hz, wd = w * Math.sqrt(1 - zeta * zeta), dt = 1 / 36; let s = 0; for (let j = 0; j < 56; j++) { const u = (j + 0.5) * dt, h = ((w * w) / wd) * Math.exp(-zeta * w * u) * Math.sin(wd * u); if (Math.abs(h) < 0.02) continue; s += push(t - u) * h * dt; } return clamp(s, -420, 420); },
    dir: o.dir ?? (first < 0 ? -1 : 1),
  };
}
/** the road under an axle, px: mostly flat, a joint here and there; the spring takes the edge off */
const road = (/** @type {number} */ x, /** @type {number} */ s) => { const u = x / 90, n = Math.floor(u), f = u - n, k = hash2(n, 3, s); return (k > 0.45 ? k : 0) * 1.5 * Math.sin(f * TAU) * Math.exp(-f * 3); };
/** what was pushed swings out @param {number[][]} list @param {number} t */
const rocked = (list, t) => { let s = 0; for (const [at, k] of list) { const u = t - at; if (u > 0 && u < 2.2) s += k * Math.exp(-u * 2.6) * Math.sin(u * 10.5); } return s; };
/** lamps by the clock: 0 .. 1. A relay and a cold bulb: half, then whole; failing: slow dips, never a strobe @param {any} o @param {number} t @param {boolean} on @param {number} seed */
export function lampAt(o, t, on, seed) {
  let was = on ? 1 : 0, k = was; const list = o.lamps ?? [];
  for (const [at, how] of list) {
    const u = t - at; if (u < 0) break;
    if (how === true) k = u < 0.07 ? Math.max(was, 0.35) : u < 0.13 ? 0.7 : 1; else if (how === false) k = u < 0.1 ? 0.3 * was : 0;
    else if (how === 'flash') k = u < 0.36 || (u > 0.68 && u < 1.04) ? 1 : u < 1.4 ? 0 : was;
    else k = [1, 0.35, 0.8, 0, 0.55, 1, 0.15][Math.floor(hash1(Math.floor(u * 4.2), seed) * 7)];
    was = how === 'flash' ? was : how === 'flicker' ? 1 : how ? 1 : 0;
  }
  return k;
}
/** how far a door is open, 0 .. 1, and the seconds since it was last slammed @param {any} o @param {number} t */
function doorAt(o, t) { let k = 0, shut = 9; for (const [a, b] of o.doors ?? []) { if (t < a) break; const u = (t - a) / (o.doorSecs ?? 0.8), e = u < 1 ? 1 - (1 - clamp(u, 0, 1)) ** 2.2 : 1; k = e; if (b !== undefined && t > b) { const c = (t - b) / 0.34; k = e * clamp(1 - c * c, 0, 1); if (c >= 1) shut = t - b - 0.34; } } return { k, shut }; }

/** a wheel: tyre, rim, holes; `blur`: one that goes too fast for the eye @param {number} R @param {string} [kind] @param {boolean} [blur] */
function wheelArt(R, kind = 'road', blur = false) {
  R = Math.max(2, Math.round(R)); const d = R * 2 + 1, c = R + 0.5, far = (/** @type {number} */ x, /** @type {number} */ y) => Math.hypot(x + 0.5 - c, y + 0.5 - c), q0 = { grain: 0 };
  return createArt(d, d, c - 0.5, c - 0.5, (/** @type {any} */ a) => {
    if (kind === 'spokes' || kind === 'bike') {
      const W = kind === 'spokes', wide = W ? 1.9 : 1.1; a.disc(c, c, R + 0.4, R + 0.4, W ? TIMBER : RUBBER, W ? 3 : 2, { ...q0, inside: (/** @type {number} */ x, /** @type {number} */ y) => far(x, y) > R - wide }); if (W) a.disc(c, c, R + 0.4, R + 0.4, SLATE, 3, { ...q0, inside: (/** @type {number} */ x, /** @type {number} */ y) => far(x, y) > R - 0.5 });
      const n = W ? 5 : 3; if (!blur) for (let i = 0; i < n; i++) { const q = (i / n) * (W ? TAU : Math.PI), e = W ? 0 : 1; a.line(c - 0.5 - e * Math.cos(q) * (R - 1), c - 0.5 - e * Math.sin(q) * (R - 1), c - 0.5 + Math.cos(q) * (R - 1), c - 0.5 + Math.sin(q) * (R - 1), 1, W ? TIMBER[i ? 3 : 4] : SLATE[i ? 2 : 4]); } a.disc(c, c, Math.max(1, R * (W ? 0.24 : 0.14)), Math.max(1, R * (W ? 0.24 : 0.14)), SLATE, 4, q0); return;
    }
    const rail = kind === 'rail', inn = rail ? 0.86 : kind === 'truck' ? 0.62 : 0.64, rim = R * inn;
    if (!rail) {
      // a pressed steel wheel: the tyre (its tread, its wall), the lip of the rim; then a hub cap (cap), slots round a dish (steel), or a deep dish with a ring of nuts (truck)
      const ST = PAINT.steel; a.disc(c, c, R + 0.4, R + 0.4, RUBBER, 0, q0); a.disc(c, c, R - 0.6, R - 0.6, RUBBER, 2, q0); a.disc(c, c, rim + Math.max(1, R * 0.12), rim + Math.max(1, R * 0.12), RUBBER, 1, q0); a.disc(c, c, rim, rim, ST, kind === 'cap' ? 2 : 4, q0);
      if (R > 3) a.disc(c, c, rim - 1, rim - 1, ST, kind === 'truck' ? 1 : 2, q0);
      if (kind === 'cap') { a.disc(c, c, rim * 0.66, rim * 0.66, ST, 4, q0); a.disc(c, c, rim * 0.36, rim * 0.36, ST, 3, q0); if (!blur && R > 4) { a.rect(c + rim * 0.1, c - rim * 0.52, Math.max(1, R * 0.16), 1, ST[5]); for (let i = 0; i < 5; i++) { const q = (i / 5) * TAU + 0.5; a.px(c + Math.cos(q) * rim * 0.82, c + Math.sin(q) * rim * 0.82, ST[0]); } a.px(c - 0.5, c + rim * 0.46, ST[1]); } }
      else if (kind === 'truck') { a.disc(c, c, rim * 0.56, rim * 0.56, ST, 3, q0); a.disc(c, c, rim * 0.26, rim * 0.26, ST, 1, q0); if (!blur && R > 4) { for (let i = 0; i < 8; i++) { const q = (i / 8) * TAU + 0.2; a.px(c - 0.5 + Math.cos(q) * rim * 0.45, c - 0.5 + Math.sin(q) * rim * 0.45, i === 5 ? PAINT.rust[4] : ST[5]); } for (let i = 0; i < 4; i++) { const q = (i / 4) * TAU + 0.5; a.disc(c + Math.cos(q) * rim * 0.76, c + Math.sin(q) * rim * 0.76, 1, 1, ST, 0, q0); } } }
      else { a.disc(c, c, rim * 0.3, rim * 0.3, ST, 4, q0); if (!blur && R > 4) for (let i = 0; i < 6; i++) { const q = (i / 6) * TAU + 0.3; a.disc(c + Math.cos(q) * rim * 0.66, c + Math.sin(q) * rim * 0.66, Math.max(0.9, R * 0.1), Math.max(0.9, R * 0.1), ST, 0, q0); } }
      return;
    }
    a.disc(c, c, R + 0.4, R + 0.4, rail ? SLATE : RUBBER, rail ? 4 : 1, q0); a.disc(c, c, R - 0.8, R - 0.8, rail ? SLATE : RUBBER, 2, q0); a.disc(c, c, R * inn + 0.6, R * inn + 0.6, RUBBER, 0, q0); a.disc(c, c, R * inn, R * inn, SLATE, rail ? 2 : 4, q0); a.disc(c, c, R * inn - 1, R * inn - 1, SLATE, 3, q0);
    if (R > 3) { if (blur) a.disc(c, c, R * inn * 0.72, R * inn * 0.72, SLATE, 2, q0); else { const n = rail ? 3 : 4; for (let i = 0; i < n; i++) { const q = (i / n) * TAU + 0.4; a.disc(c + Math.cos(q) * R * inn * 0.62, c + Math.sin(q) * R * inn * 0.62, Math.max(0.9, R * 0.15), Math.max(0.9, R * 0.15), RUBBER, 0, q0); } } }
    a.disc(c, c, Math.max(1, R * 0.2), Math.max(1, R * 0.2), SLATE, 5, q0); if (!blur && R > 5) a.px(c + R * inn * 0.3, c - 0.5, SLATE[2]);
  }, 7);
}

// ---------------------------------------------------------------------------------------------------------------- pictures, facing right; x from the middle, y up from the road
/** @param {any} a @param {number} k @param {number} ox @param {number} oy */
const pen = (a, k, ox, oy) => {
  const P = (/** @type {number[][]} */ q) => q.map(([x, y]) => [ox + x * k, oy - y * k]);
  return {
    poly: (/** @type {number[][]} */ q, /** @type {any} */ R, /** @type {any} */ tone, /** @type {any} */ o) => a.poly(P(q), R, tone, o),
    box: (/** @type {number} */ x0, /** @type {number} */ y0, /** @type {number} */ x1, /** @type {number} */ y1, /** @type {any} */ R, /** @type {any} */ tone, /** @type {any} */ o) => a.mass(ox + x0 * k, oy - y1 * k, (x1 - x0) * k, (y1 - y0) * k, R, tone, o),
    row: (/** @type {number} */ x0, /** @type {number} */ x1, /** @type {number} */ y, /** @type {number} */ c, h = 1) => a.rect(ox + x0 * k, oy - y * k, (x1 - x0) * k, Math.max(1, Math.round(h * k)), c),
    col: (/** @type {number} */ x, /** @type {number} */ y0, /** @type {number} */ y1, /** @type {number} */ c) => a.rect(ox + x * k, oy - y1 * k, 1, (y1 - y0) * k, c),
    line: (/** @type {number} */ x0, /** @type {number} */ y0, /** @type {number} */ x1, /** @type {number} */ y1, /** @type {number} */ w, /** @type {number} */ c) => a.line(ox + x0 * k, oy - y0 * k, ox + x1 * k, oy - y1 * k, Math.max(1, Math.round(w * k)), c),
    disc: (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ rx, /** @type {number} */ ry, /** @type {any} */ R, /** @type {any} */ tone, /** @type {any} */ o) => a.disc(ox + x * k, oy - y * k, rx * k, ry * k, R, tone, o),
    /** the mass ends here: what comes after (a mirror, an aerial, a rack) has no far side */ solid() { a.body = Int32Array.from(a.C); },
    a, k,
  };
};
const FLAT = { grain: 0 };
/** Painted metal: whole steps in bands, top to bottom. A pressed panel keeps its line; here and there a dent or a dull place moves it. stops: [share from the top, step] @param {number[][]} stops */
const bands = (stops, rough = 0.07) => (/** @type {number} */ _u, /** @type {number} */ v, /** @type {number} */ x, /** @type {number} */ y) => { const q = hash2(x >> 4, 11, 17), n = hash2(x >> 2, y >> 3, 23), w = v + (q > 0.82 ? 0.4 : q < 0.1 ? -0.4 : 0) * rough + (n > 0.9 ? 0.3 : 0) * rough; let s = stops[0][1]; for (const [a, b] of stops) if (w >= a) s = b; return s; };
/** road dirt: thrown up behind the wheels, thin along the sill; never a row of blocks */
const mud = (/** @type {any} */ p, /** @type {number[]} */ axles, /** @type {number} */ r, /** @type {number} */ x0, /** @type {number} */ x1, /** @type {number} */ y0, /** @type {number} */ seed, high = 12) => {
  const on = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ c) => { const X = Math.round(p.a.ox + x * p.k), Y = Math.round(p.a.oy - y * p.k); for (let i = 0; i < w; i++) if (X + i >= 0 && X + i < p.a.w && Y >= 0 && Y < p.a.h && p.a.C[Y * p.a.w + X + i] >= 0) p.a.px(X + i, Y, c); };
  axles.forEach((a, n) => { for (let i = 0; i < 46; i++) { const u = hash2(i, n, seed), v = hash2(i, n + 9, seed), x = a - r - 2 - u * u * 26, y = y0 + v * v * high * (1 - u * 0.75) + (hash2(i, 5, seed) < 0.2 ? 3 : 0); on(x, y, 2 + Math.floor(hash2(i, 7, seed) * 3), SOIL[v < 0.3 ? 1 : 2]); } });
  for (let x = x0, i = 0; x < x1; i++) { const w = 3 + hash2(i, 1, seed) * 11; if (hash2(i, 2, seed) > 0.35) on(x, y0 + (hash2(i, 3, seed) > 0.7 ? 1 : 0), Math.round(w * p.k), SOIL[1]); x += w + 2 + hash2(i, 4, seed) * 9; }
};
/** rust that runs down from a seam or a bolt */
const runs = (/** @type {any} */ p, /** @type {number[][]} */ at) => { for (const [x, y, h] of at) { p.col(x, y - h * 0.6, y + 0.5, PAINT.rust[2]); p.col(x + 1, y - h * 0.3, y, PAINT.rust[3]); p.col(x, y - h, y - h * 0.6, SOIL[3] ?? SOIL[2]); } };
/** glass by day: the sky in its upper part, a bar of light across it, seats below. by night, lit: a ceiling lamp, the far wall, who sits there */
const pane = (/** @type {any} */ p, /** @type {number[][]} */ q, /** @type {any} */ lit, /** @type {{ seat?: number, blind?: number, rider?: boolean, dark?: boolean, shift?: number }} */ o = {}) => {
  const X = q.map((a) => a[0]), Y = q.map((a) => a[1]), x0 = Math.min(...X), x1 = Math.max(...X), y0 = Math.min(...Y), y1 = Math.max(...Y), cut = { ...FLAT, inside: (/** @type {number} */ x, /** @type {number} */ y) => p.a.within(q.map(([a, b]) => [p.a.ox + a * p.k, p.a.oy - b * p.k]), x + 0.5, y + 0.5) };
  if (lit && !o.dark) {
    p.a.glow(105); p.poly(q, GLOW, (/** @type {number} */ u, /** @type {number} */ v) => (v < 0.13 ? 3 : v < 0.3 ? 2 : v < 0.62 ? 1 : 0), FLAT); p.a.glow(0);
    // across the aisle: the window of the other side, black with night, and a pole
    if (x1 - x0 > 12) { const h = y1 - y0, sh = o.shift ?? 0; p.box(x0 + 3 + sh, y0 + h * 0.4, x0 + (x1 - x0) * 0.62 + sh, y0 + h * 0.74, GLASS, bands([[0, 2], [0.4, 1]]), cut); p.box(x0 + (x1 - x0) * 0.72 + sh, y0 + h * 0.4, x1 + 6, y0 + h * 0.74, GLASS, 1, cut); p.a.glow(80); p.box(x0 + (x1 - x0) * 0.67 + sh, y0, x0 + (x1 - x0) * 0.67 + sh + 1, y1, GLOW, 2, cut); p.a.glow(0); }
  } else p.poly(q, GLASS, (/** @type {number} */ u, /** @type {number} */ v) => (Math.abs(u + v * 0.42 - 0.52) < 0.07 ? 4 : Math.abs(u + v * 0.42 - 0.68) < 0.03 ? 3 : v < 0.3 ? 3 : v < 0.66 ? 2 : 1), FLAT);
  const D = lit && !o.dark ? BRONZE[1] : GLASS[0], low = y0 + (y1 - y0) * 0.42;
  if (o.seat !== undefined) { const s = x0 + (x1 - x0) * o.seat; p.box(s - 3, y0, s + 4, low, [D], 0, cut); p.box(s - 2, low, s + 3, low + 3, [D], 0, cut); }
  if (o.rider) { const g = Math.min(1, (x1 - x0) / 18), s = x0 + (x1 - x0) * 0.46, D2 = [RUBBER[1]]; p.poly([[s - 6 * g, y0], [s - 5 * g, y0 + 5 * g], [s - 2 * g, y0 + 7 * g], [s + 3 * g, y0 + 7 * g], [s + 6 * g, y0 + 4 * g], [s + 7 * g, y0]], D2, 0, cut); p.box(s - 2.4 * g, y0 + 6 * g, s + 2.6 * g, y0 + 14 * g, D2, 0, cut); p.box(s - 3.2 * g, y0 + 9 * g, s + 2 * g, y0 + 14.6 * g, D2, 0, cut); p.box(s + 2 * g, y0 + 9 * g, s + 3.6 * g, y0 + 10.6 * g, D2, 0, cut); }
  if (o.blind) p.box(x0, y1 - (y1 - y0) * o.blind, x1, y1, PAINT.cream, bands([[0, 3], [0.5, 2], [0.85, 1]], 0), cut);
};
/** a colour a step or two darker of the same paint */
const dim = (/** @type {number[]} */ C, /** @type {number} */ i) => C[clamp(i, 0, C.length - 1)];

/**
 * Every road and rail body. w h: px at the scale of the hero · deep: metres from its near side to its far side · r, axles, head [x, y, share of the breadth of each lamp] ·
 * tail · seat of the driver · door { x0 x1 y0 y1, how, hinge } · art: its near side · ends: what stands across it, from the near edge (s 0) to the far one (1), y up ·
 * tops: [x0, x1, step or 'glass'] seen from a little above · fw(y): the share of its half breadth at that height (headon)
 */
const ROAD = {
  car: { w: 138, h: 50, r: 9, deep: 1.7, wheel: 'cap', axles: [-41, 43], paint: 'blue', paints: ['steel', 'blue', 'red', 'cream', 'green', 'brown'], speed: 90, head: [68, 23, 0.14], tail: [-68.5, 24, 0.13], seat: [7, 34], sill: 8, door: { x0: -5, x1: 25, y0: 9, y1: 46, how: 'swing' },
    art(p, C, lit, o) {
      p.poly([[-65, 8], [-68.5, 12], [-69, 26], [-66, 31], [-46, 33.5], [34, 33.5], [62, 30], [68, 27], [69, 13], [66, 8]], C, bands([[0, 4], [0.3, 3], [0.58, 2], [0.86, 1]]), FLAT);
      p.poly([[-47, 33], [-35, 46.5], [-30, 49], [11, 49], [17, 46.5], [34, 33]], C, bands([[0, 5], [0.14, 3]], 0), FLAT);
      pane(p, [[-41, 34], [-31, 45.5], [-9, 45.5], [-9, 34]], lit, { seat: 0.62 }); pane(p, [[-5, 34], [-5, 45.5], [13, 45.5], [26, 34]], lit, { seat: 0.28 }); p.line(21, 34, 15, 40, 1, C[2]);
      p.row(-66, 64, 33.5, C[5]); p.row(-68, 68, 25, C[4]); p.row(-67, 67, 24, C[2]); p.row(-60, 62, 17, RUBBER[2], 2); p.row(-60, 62, 17.5, SLATE[4]);
      // one door is another car's: it never got the right paint
      const odd = o?.fresh ? -1 : Math.floor(hash1(o?.seed ?? 1, 41) * 4);
      if (odd === 0) { p.box(-4, 9, 25, 24, PRIMER, bands([[0, 2], [0.5, 1]]), FLAT); p.box(-4, 25, 25, 32.5, PRIMER, 3, FLAT); p.row(-4, 25, 24, PRIMER[1]); } else if (odd === 1) { p.box(27, 18, 50, 33, PRIMER, bands([[0, 3], [0.45, 2]]), FLAT); p.row(27, 50, 24, PRIMER[1]); } else if (odd === 2) p.poly([[-64, 28], [-57, 30], [-54, 24], [-60, 19], [-67, 21]], C, 1, FLAT); else if (odd === 3) { p.box(-40, 33, -30, 44, PAINT.cream, 1, { ...FLAT, inside: (/** @type {number} */ x, /** @type {number} */ y) => GLASS.includes(p.a.C[y * p.a.w + x]) }); p.line(-41, 38, -28, 40, 1, PAINT.cream[3]); }
      p.row(-4, 25, 17, RUBBER[2], 2);
      for (const [x, y] of [[-34, 15], [-6, 9], [25.5, 9]]) p.col(x, y, 33, C[0]); p.row(-12, -7, 29, SLATE[5]); p.row(-3, 3, 29, SLATE[5]); p.box(-58, 26, -54, 29.5, C, 2, FLAT); p.row(61, 66, 22, BRONZE[3], 2);
      p.row(58, 70, 16, SLATE[5], 1); p.row(58, 70, 15, SLATE[2], 3); p.row(-70, -58, 16, SLATE[5], 1); p.row(-70, -58, 15, SLATE[2], 3); p.solid();
      p.box(23, 33, 27, 37, C, 2, FLAT); p.line(-52, 32, -57, 53, 0.5, SLATE[3]); mud(p, [-41, 43], 9, -62, 64, 8, 3);
    },
    ends: { front: (y, s, C) => (y > 33 ? (s < 0.07 || s > 0.93 ? C[3] : GLASS[Math.abs(s - 0.35 - (y - 33) * 0.012) < 0.07 ? 4 : 2]) : y > 27 ? C[3] : y > 19 ? (s < 0.25 || s > 0.75 ? SLATE[y > 25 ? 5 : 4] : Math.round(y) % 2 ? SLATE[3] : RUBBER[1]) : y > 16 ? C[2] : y > 12 ? (s > 0.4 && s < 0.62 ? PAPER[3] : SLATE[y > 15 ? 5 : 3]) : RUBBER[1]),
      back: (y, s, C) => (y > 34 ? (s < 0.08 || s > 0.92 ? C[3] : GLASS[y > 41 ? 3 : 1]) : y > 27 ? C[3] : y > 20 ? (s < 0.2 || s > 0.8 ? RED[1] : s > 0.4 && s < 0.62 ? PAPER[2] : C[2]) : y > 16 ? C[2] : y > 12 ? SLATE[y > 15 ? 5 : 3] : RUBBER[1]) },
    tops: [[-69, -46, 4], [-46, -33, 'glass'], [-33, 13, 5], [13, 34, 'glass'], [34, 69, 4]], fw: (y) => (y > 33 ? 0.9 - (y - 33) * 0.014 : y < 12 ? 0.94 : 1) },
  pickup: { w: 146, h: 52, r: 10, deep: 1.75, wheel: 'steel', axles: [-43, 48], paint: 'green', speed: 80, head: [72, 25, 0.13], tail: [-72.5, 24, 0.1], seat: [18, 36], sill: 11, door: { x0: 5, x1: 32, y0: 12, y1: 49, how: 'swing' },
    art(p, C, lit) {
      p.poly([[-73, 12], [-73, 33], [0, 33], [0, 35], [36, 35], [66, 33], [72, 30], [73, 13], [70, 11]], C, bands([[0, 4], [0.28, 3], [0.6, 2], [0.88, 1]]), FLAT); p.poly([[1, 34], [3, 50], [7, 52], [25, 52], [29, 50], [38, 34]], C, bands([[0, 5], [0.12, 3]], 0), FLAT);
      pane(p, [[6, 36], [7, 48], [25, 48], [32, 36]], lit, { seat: 0.2 }); p.row(-73, 0, 33, C[5], 1.5); p.row(-71, -2, 31, C[2]); p.row(0, 70, 28, C[4]); p.col(-1, 13, 33, C[0]); p.col(32.5, 12, 35, C[0]); p.col(4, 12, 35, C[0]); p.row(7, 12, 30, SLATE[5]);
      p.box(-50, 17, -12, 27, C, bands([[0, 2], [0.5, 3]]), FLAT); p.row(60, 74, 18, SLATE[5]); p.row(60, 74, 17, SLATE[2], 4); p.row(-75, -66, 18, SLATE[4], 3); runs(p, [[-30, 24, 6], [-8, 29, 8], [-62, 30, 5]]); p.solid();
      // what is in the bed: a tarpaulin tied over something long, a spade
      p.poly([[-68, 33], [-64, 40], [-46, 41], [-38, 44], [-18, 42], [-8, 36], [-6, 33]], PAINT.steel, bands([[0, 4], [0.35, 3], [0.7, 2]]), FLAT); for (const x of [-58, -34, -14]) p.line(x, 33, x + 3, 42, 0.5, PAINT.cream[3]); p.line(-30, 42, -2, 51, 1, TIMBER[4]); p.box(33, 34, 37, 40, SLATE, 3, FLAT); mud(p, [-43, 48], 10, -70, 70, 12, 8, 15);
    },
    ends: { front: (y, s, C) => (y > 35 ? (s < 0.08 || s > 0.92 ? C[3] : GLASS[Math.abs(s - 0.35 - (y - 35) * 0.012) < 0.06 ? 4 : 2]) : y > 30 ? C[3] : y > 20 ? (s < 0.22 || s > 0.78 ? SLATE[4] : Math.round(s * 30) % 3 ? RUBBER[1] : SLATE[4]) : y > 13 ? SLATE[y > 17 ? 5 : 2] : RUBBER[1]), back: (y, s, C) => (y > 34 ? (s < 0.08 || s > 0.92 ? C[3] : GLASS[2]) : y > 18 ? (s < 0.1 || s > 0.9 ? RED[1] : C[y > 30 ? 4 : 2]) : y > 13 ? SLATE[3] : RUBBER[1]) },
    tops: [[-73, 1, 1], [1, 26, 5], [26, 38, 'glass'], [38, 73, 4]], fw: (y) => (y > 35 ? 0.9 - (y - 35) * 0.01 : 1) },
  van: { w: 158, h: 74, r: 10.5, deep: 1.9, wheel: 'steel', axles: [-47, 49], paint: 'cream', paints: ['steel', 'cream', 'blue', 'white'], speed: 80, head: [77, 25, 0.12], tail: [-78.5, 26, 0.07], seat: [39, 47], sill: 10, door: { x0: -16, x1: 22, y0: 12, y1: 66, how: 'slide' },
    art(p, C, lit, o) {
      p.poly([[-78, 10], [-79, 15], [-79, 68], [-75, 73], [34, 73], [41, 70], [58, 46], [73, 39], [78, 33], [79, 14], [77, 10]], C, bands([[0, 5], [0.05, 4], [0.3, 3], [0.72, 2], [0.92, 1]]), FLAT);
      pane(p, [[29, 46], [29, 65], [40, 65], [53, 46]], lit, { seat: 0.3 }); pane(p, [[-68, 48], [-68, 63], [-44, 63], [-44, 48]], false, { dark: true }); p.box(-68, 48, -44, 63, PAINT.steel, bands([[0, 3], [0.4, 2]]), FLAT); p.row(-69, -43, 64, C[2]); p.row(-69, -43, 48, C[5]);
      p.row(-78, 24, 43, C[2], 2); p.row(-78, 24, 41.5, C[5]); p.row(-60, 22, 67, C[2]); for (const x of [-17, 23, 27]) p.col(x, 12, 68, C[1]); p.row(17, 21, 38, SLATE[2], 2); p.row(30, 35, 41, SLATE[2], 2); p.row(-79, 79, 17, RUBBER[2], 3);
      p.row(70, 80, 17, SLATE[3], 4); p.row(73, 78, 31, BRONZE[3], 2); runs(p, [[-43, 47, 9], [-17, 41, 12], [-70, 66, 6], [60, 40, 7]]); p.solid();
      p.box(48, 42, 52, 51, SLATE, 1, FLAT); for (const x of [-66, -28, 10]) p.box(x, 72, x + 2, 77, SLATE, 3, FLAT); p.row(-70, 16, 77, SLATE[4]); if (!o?.fresh) { p.row(-62, 24, 78, TIMBER[2], 1); p.row(-62, 24, 80, TIMBER[4], 1); for (let x = -56, i = 0; x < 20; x += 9, i++) if (i !== 3) p.col(x, 78, 80, TIMBER[3]); } mud(p, [-47, 49], 10.5, -74, 74, 10, 5, 16);
    },
    ends: { front: (y, s, C) => (y > 46 ? (s < 0.06 || s > 0.94 ? C[3] : GLASS[Math.abs(s - 0.3 - (y - 46) * 0.01) < 0.06 ? 4 : 2]) : y > 34 ? C[3] : y > 20 ? (s < 0.2 || s > 0.8 ? SLATE[4] : Math.round(y) % 3 ? RUBBER[1] : SLATE[3]) : y > 12 ? (s > 0.4 && s < 0.6 ? PAPER[2] : SLATE[3]) : RUBBER[1]), back: (y, s, C) => (s > 0.47 && s < 0.53 ? C[0] : y > 46 && y < 64 ? (Math.abs(s - 0.25) < 0.15 || Math.abs(s - 0.75) < 0.15 ? GLASS[2] : C[3]) : y > 18 ? (s < 0.08 || s > 0.92 ? RED[1] : C[y > 40 ? 3 : 2]) : SLATE[2]) },
    tops: [[-79, 38, 5], [38, 58, 'glass'], [58, 79, 4]], fw: (y) => (y > 46 ? 0.97 - (y - 46) * 0.004 : 1) },
  truck: { w: 206, h: 94, r: 13, deep: 2.4, wheel: 'truck', axles: [-74, -45, 74], paint: 'steel', speed: 72, head: [102, 30, 0.1], tail: [-103, 24, 0.07], seat: [69, 53], sill: 17, door: { x0: 57, x1: 80, y0: 25, y1: 74, how: 'swing' },
    art(p, C, lit) {
      p.box(-102, 19, 92, 27, SLATE, bands([[0, 2], [0.5, 1]], 0), FLAT); const W = PAINT.cream; p.box(-103, 28, 45, 94, W, bands([[0, 4], [0.34, 3], [0.8, 2], [0.93, 1]], 0.05), FLAT); for (let x = -96, i = 0; x < 44; x += 9, i++) { p.col(x, 30, 91, W[1]); p.col(x + 1, 30, 91, W[i % 5 === 3 ? 3 : 5]); } p.row(-103, 45, 94, W[5], 1.5); p.row(-103, 45, 91, W[1]); p.row(-103, 45, 29.5, W[1], 1.5); p.box(-103, 28, -100, 94, W, 2, FLAT); p.box(43, 28, 46, 94, W, 2, FLAT);
      // a name was painted over, a sheet of tin nailed on
      p.box(-66, 50, 2, 74, W, bands([[0, 3], [0.6, 2]], 0.3), FLAT); p.box(16, 36, 32, 50, PAINT.rust, bands([[0, 4], [0.5, 3]], 0.2), FLAT); for (const [x, y] of [[17, 49], [30, 49], [17, 38], [30, 38]]) p.row(x, x + 1, y, SLATE[5]);
      p.poly([[51, 17], [51, 76], [56, 80], [76, 79], [88, 52], [100, 47], [103, 40], [103, 17]], C, bands([[0, 5], [0.05, 4], [0.45, 3], [0.68, 2], [0.9, 1]]), FLAT); pane(p, [[60, 52], [60, 72], [74, 72], [84, 52]], lit, { seat: 0.15 }); p.col(57, 24, 74, C[1]); p.col(81, 24, 50, C[1]); p.row(59, 64, 46, SLATE[5]); p.row(59, 80, 24, C[1]);
      p.row(88, 104, 24, SLATE[4], 1); p.row(88, 104, 23, SLATE[2], 5); for (let y = 34; y < 46; y += 3) p.row(96, 103, y, C[1]); p.row(92, 97, 50, BRONZE[3], 2); runs(p, [[-87, 90, 16], [-51, 50, 12], [3, 90, 9], [21, 36, 6], [70, 24, 5]]); p.solid();
      p.box(47, 60, 50, 100, SLATE, bands([[0, 1], [0.1, 3], [0.5, 2]], 0), FLAT); p.box(86, 56, 90, 70, RUBBER, 2, FLAT); p.box(-28, 9, 12, 19, SLATE, bands([[0, 4], [0.3, 2], [0.8, 1]], 0), FLAT); p.row(-30, 14, 15, RUBBER[1]); p.box(-92, 6, -89, 20, RUBBER, 1, FLAT); p.line(-103, 62, -106, 40, 0.5, TIMBER[4]); mud(p, [-74, -45, 74], 13, -100, 44, 28, 12, 9);
    },
    ends: { front: (y, s, C) => (y > 52 ? (s < 0.06 || s > 0.94 || y > 74 || (s > 0.48 && s < 0.52) ? C[3] : GLASS[Math.abs(s - 0.25 - (y - 52) * 0.01) < 0.05 ? 4 : 2]) : y > 46 ? C[3] : y > 25 ? (s < 0.18 || s > 0.82 ? (y < 36 ? SLATE[5] : C[2]) : Math.round(y) % 3 ? RUBBER[1] : SLATE[4]) : SLATE[y > 22 ? 4 : 2]), back: (y, s) => (y > 27 ? (s < 0.05 || s > 0.95 || Math.abs(s - 0.5) < 0.02 ? PAINT.cream[1] : Math.abs(s - 0.42) < 0.012 || Math.abs(s - 0.58) < 0.012 ? SLATE[4] : PAINT.cream[y > 62 ? 3 : 2]) : s < 0.1 || s > 0.9 ? RED[1] : SLATE[1]) },
    tops: [[-103, 46, 5, 'cream'], [51, 78, 5], [78, 90, 'glass'], [90, 103, 4]], fw: (y) => (y > 52 ? 0.95 - (y - 52) * 0.002 : 1) },
  bus: { w: 250, h: 92, r: 13, deep: 2.5, wheel: 'truck', axles: [-74, 76], paint: 'green', speed: 64, head: [123.5, 25, 0.12], tail: [-124.5, 28, 0.06], seat: [112, 51], sill: 11, door: { x0: 90, x1: 104, y0: 12, y1: 80, how: 'fold' },
    art(p, C, lit, o) {
      p.poly([[-122, 11], [-125, 16], [-125, 82], [-117, 91], [110, 92], [121, 82], [125, 44], [125, 16], [122, 11]], C, bands([[0, 5], [0.05, 4], [0.14, 3], [0.62, 2], [0.9, 1]]), FLAT); p.box(-125, 36, 125, 45, PAINT.cream, bands([[0, 4], [0.3, 3], [0.8, 2]]), FLAT); p.row(-125, 125, 45, SLATE[4]); p.row(-125, 125, 35.5, SLATE[1]);
      for (let i = 0; i < 8; i++) { const x = -116 + i * 25; p.box(x - 1, 48, x + 22, 79, C, 1, FLAT); pane(p, [[x, 49], [x, 78], [x + 21, 78], [x + 21, 49]], lit, { seat: [0.24, 0.3, undefined, 0.2, 0.24, 0.34, 0.7, undefined][i], shift: [0, 2, -1, 3, 0, -2, 1, 0][i], blind: [0, 0, 0.5, 0, 0, 0, 0.22, 0][i], rider: Boolean(o?.riders?.includes(i)), dark: i === 4 }); p.row(x, x + 21, 69, C[1]); p.row(x, x + 21, 49, C[4]); }
      p.box(90, 12, 104, 80, C, 1, FLAT); pane(p, [[91, 20], [91, 76], [96, 76], [96, 20]], lit); pane(p, [[98, 20], [98, 76], [103, 76], [103, 20]], lit); pane(p, [[107, 50], [107, 78], [117, 78], [121, 50]], lit);
      p.row(-125, 125, 16, RUBBER[2], 2); for (let x = -100; x < 88; x += 31) p.col(x, 16, 36, C[1]); p.box(-58, 18, -36, 32, C, bands([[0, 1], [0.15, 3], [0.7, 2]]), FLAT); for (let y = 21; y < 31; y += 3) p.row(-56, -38, y, C[1]); p.row(117, 127, 17, SLATE[4], 4); runs(p, [[-118, 82, 14], [-43, 47, 8], [57, 48, 10], [7, 90, 7]]); p.solid();
      p.box(-60, 92, -28, 95, C, 2, FLAT); p.box(118, 60, 123, 74, RUBBER, 2, FLAT); p.line(119, 74, 121, 80, 0.5, SLATE[3]); mud(p, [-74, 76], 13, -120, 120, 11, 12, 18);
    },
    ends: { front: (y, s, C, lit) => (y > 82 ? (s > 0.2 && s < 0.8 && y < 90 ? (lit ? GLOW[2] : RUBBER[1]) : C[3]) : y > 48 ? (s < 0.06 || s > 0.94 || Math.abs(s - 0.5) < 0.02 ? C[2] : lit ? GLOW[y > 72 ? 2 : 1] : GLASS[Math.abs(s - 0.2 - (y - 48) * 0.008) < 0.05 ? 4 : 2]) : y > 35 ? PAINT.cream[2] : y > 17 ? (s < 0.2 || s > 0.8 ? SLATE[4] : Math.round(y) % 3 ? C[1] : C[3]) : SLATE[3]), back: (y, s, C, lit) => (y > 52 && y < 78 && s > 0.14 && s < 0.86 ? (lit ? GLOW[1] : GLASS[2]) : y > 36 && y < 45 ? PAINT.cream[2] : y > 18 ? (s < 0.07 || s > 0.93 ? RED[1] : C[y > 45 ? 2 : 1]) : SLATE[2]) },
    tops: [[-125, 125, 5]], fw: (y) => (y > 48 ? 0.99 - (y - 48) * 0.002 : 1) },
  railcar: { w: 232, h: 104, r: 10, deep: 2.8, axles: [-94, -66, 66, 94], paint: 'red', speed: 84, rail: true, head: [116, 32, 0.16], tail: [-116, 32, 0.16], seat: [107, 61], sill: 20, door: { x0: -113, x1: -101, y0: 25, y1: 90, how: 'slide' },
    art(p, C, lit, o) {
      p.box(-110, 16, 110, 24, SLATE, bands([[0, 2], [0.5, 1]], 0), FLAT); p.poly([[-116, 23], [-116, 92], [-108, 100], [108, 100], [116, 92], [116, 23]], C, bands([[0, 4], [0.12, 3], [0.55, 2], [0.9, 1]]), FLAT); p.poly([[-117, 91], [-112, 98], [-104, 104], [104, 104], [112, 98], [117, 91]], SLATE, bands([[0, 4], [0.3, 3], [0.75, 2]], 0.2), FLAT); p.row(-117, 117, 91, SLATE[1]);
      p.row(-116, 116, 49, PAINT.cream[3], 2); p.row(-116, 116, 46, C[1]);
      for (let i = 0; i < 7; i++) { const x = -92 + i * 27; p.box(x - 2, 54, x + 20, 86, C, 1, FLAT); pane(p, [[x, 56], [x, 84], [x + 18, 84], [x + 18, 56]], lit, { seat: [0.74, 0.2, undefined, 0.3, 0.7, 0.22, 0.6][i], shift: (i * 5) % 4 - 1, blind: [0, 0.35, 0, 0, 1, 0, 0][i], rider: Boolean(o?.riders?.includes(i)) }); p.row(x - 1, x + 19, 55, C[4]); p.row(x, x + 18, 76, C[1]); p.col(x + 22, 25, 90, C[1]); }
      for (const x of [-114, 100]) { p.box(x, 24, x + 14, 89, C, 1, FLAT); p.box(x + 1, 25, x + 13, 88, C, bands([[0, 3], [0.6, 2]]), FLAT); pane(p, [[x + 3, 60], [x + 3, 84], [x + 11, 84], [x + 11, 60]], lit); p.col(x === -114 ? -99 : 99, 30, 66, BRONZE[4]); } p.solid();
      // what hangs under it, what stands on it
      p.box(-46, 7, -10, 17, SLATE, bands([[0, 3], [0.3, 1]], 0), FLAT); p.box(4, 10, 26, 17, SLATE, 1, FLAT); p.disc(38, 12, 7, 5, SLATE, bands([[0, 3], [0.5, 1]], 0), FLAT); for (const q of [-80, 80]) { p.box(q - 20, 9, q + 20, 14, SLATE, bands([[0, 3], [0.5, 1]], 0), FLAT); p.box(q - 5, 12, q + 5, 19, SLATE, 2, FLAT); for (const u of [-14, 14]) p.box(q + u - 3, 7, q + u + 3, 13, SLATE, 3, FLAT); }
      for (const x of [-70, -20, 33, 78]) p.box(x, 103, x + 9, 107, SLATE, 3, FLAT); for (const x of [-112, 109]) p.box(x, 12, x + 3, 23, SLATE, 2, FLAT); runs(p, [[-70, 54, 9], [11, 54, 13], [38, 88, 6], [92, 47, 12]]); mud(p, [-66, 94], 14, -112, 112, 23, 21, 9);
    },
    ends: { front: (y, s, C, lit) => (y > 92 ? SLATE[3] : y > 56 && y < 86 && (Math.abs(s - 0.22) < 0.12 || Math.abs(s - 0.78) < 0.12) ? (lit ? GLOW[1] : GLASS[2]) : Math.abs(s - 0.5) < 0.13 ? (y > 62 && y < 84 && Math.abs(s - 0.5) < 0.08 ? (lit ? GLOW[2] : GLASS[2]) : C[1]) : y > 24 ? (y > 46 && y < 49 ? PAINT.cream[3] : C[y > 56 ? 3 : 2]) : SLATE[1]), back: (y, s, C, lit) => (y > 92 ? SLATE[3] : Math.abs(s - 0.5) < 0.16 ? (Math.abs(s - 0.5) < 0.13 ? (y > 62 && y < 84 ? (lit ? GLOW[2] : GLASS[2]) : C[1]) : SLATE[1]) : y > 24 ? C[2] : SLATE[1]) },
    tops: [[-116, 116, 4, 'slate']], fw: (y) => (y > 92 ? 1 - (y - 92) ** 2 * 0.0026 : 1) },
  handcart: { w: 64, h: 40, r: 13, deep: 0.9, axles: [0], wheel: 'spokes', paint: 'rust', speed: 18, sill: 18, art(p) { p.box(-26, 16, 26, 20, TIMBER, 2, { grain: 0.5, cell: [6, 1] }); p.box(-26, 20, 26, 32, TIMBER, bands([[0, 4], [0.3, 3], [0.62, 2]]), FLAT); p.row(-26, 26, 26, TIMBER[1]); for (const x of [-26, -12, 9, 25]) p.col(x, 17, 33, TIMBER[1]); p.row(-26, 26, 32, TIMBER[5]); p.solid(); p.line(-26, 19, -46, 30, 2, TIMBER[3]); p.line(-46, 30, -50, 30, 2, TIMBER[4]); p.disc(-12, 35, 9, 6, SET_RAMPS.SAND, bands([[0, 4], [0.45, 3]]), FLAT); p.line(-12, 41, -10, 43, 1, SET_RAMPS.SAND[2]); p.disc(7, 34, 11, 6, SET_RAMPS.STEEL, bands([[0, 3], [0.5, 2]]), FLAT); p.line(18, 33, 30, 43, 1, TIMBER[4]); p.line(-5, 18, -7, 4, 1, TIMBER[2]); }, ends: { front: () => TIMBER[2], back: () => TIMBER[2] }, tops: [[-26, 26, 1]] },
  bicycle: { w: 66, h: 40, r: 12, deep: 0, axles: [-20, 20], wheel: 'bike', paint: 'steel', speed: 44, head: [20, 29, 0], sill: 12, art(p, _, __, o) { const c = (o?.colors ?? PAINT.red)[3], l = (o?.colors ?? PAINT.red)[4]; p.line(-20, 12, -4, 11, 1, c); p.line(-4, 11, 13, 27, 1, c); p.line(-4, 11, -9, 31, 1, c); p.line(-8, 27, 13, 29, 1, l); p.line(-20, 12, -8, 27, 1, c); p.line(20, 12, 13, 32, 1, SLATE[4]); p.line(13, 33, 18, 36, 1, SLATE[5]); p.row(16, 20, 36, RUBBER[3], 2); p.row(-15, -5, 33, RUBBER[3], 2); p.row(-14, -6, 34, TIMBER[3]); p.line(-32, 16, -25, 25, 1, SLATE[3]); p.line(-25, 25, -14, 25, 1, SLATE[3]); p.line(10, 15, 27, 27, 1, SLATE[3]); p.row(-31, -14, 29, SLATE[3]); p.line(-20, 13, -28, 29, 0.5, SLATE[2]); p.disc(-4, 11, 3, 3, SLATE, 3, FLAT); } },
};
const livery = (/** @type {string} */ stripe, /** @type {boolean} */ blue) => ({ stripe, blue });
const EXTRA = { policecar: { of: 'car', paint: 'white', ...livery('blue', true) }, ambulance: { of: 'van', paint: 'white', ...livery('red', true) } };

/** the eye and the far side of a lane: where the horizon is, how small the far side of a thing `deep` metres broad is against its near side @param {any} ctx @param {any} L @param {any} o @param {number} deep */
function eyeOf(ctx, L, o, deep) {
  const sp = o.depth !== undefined || ctx.space ? ctx.space : null, W = ctx.W ?? 480, Zn = sp ? Math.max(1, sp.lane + L.depth) : Math.max(1.5, 8 + L.depth), f = deep ? Zn / (Zn + deep * (o.scale ?? 1)) : 1;
  return { f, /** @param {any} shot @param {any} r */ at(shot, r) { const cx = Math.round(shot?.camX ?? r?.camera?.x ?? 0), cy = Math.round(shot?.camY ?? r?.camera?.y ?? 0); return { x: cx + W / 2, y: sp ? sp.horizon + cy : L.ground - 58 }; } };
}
/**
 * The near side with what lies behind it: each place of its outline is carried toward the vanishing point (vx, vy: px right and up of its middle on the road, in
 * the picture that looks right) as far as it is broad. What is nearer covers what is farther.
 */
function solidOf(/** @type {any} */ A, /** @type {any} */ q, /** @type {number} */ k, /** @type {number} */ f, /** @type {number} */ vx, /** @type {number} */ vy, /** @type {number[]} */ C, /** @type {any} */ lit) {
  const M = A.body ?? A.C, w = A.w, h = A.h, g = 1 - f, reach = Math.ceil(Math.max(0, (Math.abs(vx) + w / 2) * g)) + 2, rise = Math.ceil(Math.max(0, vy * g)) + 2, W = w + reach * 2, B = createArt(W, h + rise, A.ox + reach, A.oy + rise), low = Math.max(0, A.oy - Math.round(q.sill * k));
  const L = new Int32Array(h).fill(-1), R = new Int32Array(h).fill(-1), T = new Int32Array(w).fill(-1);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (M[y * w + x] >= 0) { if (L[y] < 0) L[y] = x; R[y] = x; if (T[x] < 0) T[x] = y; }
  const N = Math.max(2, Math.ceil(Math.max(reach, rise) * 1.25)), put = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ u, /** @type {number} */ c, /** @type {number} */ e, fill = false) => { B.glow(e); const X = reach + x + (vx + A.ox - x) * u * g, Y = rise + y + (A.oy - vy - y) * u * g; B.px(X, Y, c); if (fill) B.px(X, Y + 1, c); };
  const P = { cream: PAINT.cream, slate: SLATE }, glows = new Set(GLOW);
  // what slopes (a wind screen, the fall of a bonnet) is the roof's, not the end's: one skin, or the two fight over it in stripes
  const edge = [Math.min(...L.filter((v) => v >= 0)), Math.max(...R)], skin = (/** @type {number} */ x, /** @type {number} */ u) => { const X = (x - A.ox) / k, z = q.tops.find((/** @type {any[]} */ t) => X >= t[0] && X < t[1]); if (!z) return -1; return z[2] === 'glass' ? (u > 0.93 ? C[2] : GLASS[2]) : (P[/** @type {'cream'} */ (z[3])] ?? C)[clamp(z[2] - (u > 0.9 ? 1 : 0) - (Math.abs(u - 0.5) < 0.03 ? 1 : 0), 0, 5)]; };
  const end = (/** @type {number} */ x, /** @type {number} */ rim, /** @type {number} */ Y, /** @type {number} */ u, /** @type {any} */ side) => { const c = Math.abs(x - rim) > 5 * k ? skin(x, u) : -1; return c >= 0 ? c : side(Y, u, C, lit); };
  for (let i = N; i >= 1; i--) {
    const s = i / N, u = s / (f + s * (1 - f));                                   // (equal steps of the picture are not equal steps of breadth)
    for (let x = 0; x < w; x++) if (T[x] >= 0 && A.oy - T[x] < vy) { const c = skin(x, u); if (c >= 0) put(x, T[x], s, c, 0, true); }
    for (let y = 0; y < low; y++) { const Y = (A.oy - y) / k; if (R[y] >= 0 && vx + A.ox > R[y]) { const c = end(R[y], edge[1], Y, u, q.ends.front); put(R[y], y, s, c, glows.has(c) ? 90 : 0); } if (L[y] >= 0 && vx + A.ox < L[y]) { const c = end(L[y], edge[0], Y, u, q.ends.back); put(L[y], y, s, c, glows.has(c) ? 80 : 0); } }
  }
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (A.C[y * w + x] >= 0) { B.C[(y + rise) * W + x + reach] = A.C[y * w + x]; B.E[(y + rise) * W + x + reach] = A.E[y * w + x]; }
  return B;
}
/** what a small lamp under the roof shows of a cab or a hold: the lining, a seat or a shelf with something on it, the floor in the dark @param {number} u @param {number} v */
const within = (u, v) => (v < 0.07 ? GLOW[3] : v > 0.9 ? BRONZE[0] : u > 0.12 && u < 0.56 && v > 0.3 ? (v < 0.36 ? BRONZE[3] : u > 0.44 ? RUBBER[1] : RUBBER[v > 0.72 ? 3 : 2]) : v < 0.26 ? BRONZE[4] : v < 0.55 ? BRONZE[3] : v < 0.76 ? BRONZE[2] : BRONZE[1]);
/** the picture of its near door, `n` tenths open: the leaf and what one sees behind it, from the middle of the vehicle */
function doorArt(/** @type {any} */ A, /** @type {any} */ q, /** @type {number} */ k, /** @type {number} */ n, /** @type {any} */ inside, /** @type {number} */ vy, /** @type {number[]} */ C) {
  const D = q.door, x0 = Math.round(A.ox + D.x0 * k), x1 = Math.round(A.ox + D.x1 * k), y0 = Math.round(A.oy - D.y1 * k), y1 = Math.round(A.oy - D.y0 * k), w = x1 - x0, u = n / 10, pad = Math.ceil(w * 1.2) + 2, B = createArt(A.w + pad * 2, A.h + 12, A.ox + pad, A.oy);
  const src = (/** @type {number} */ x, /** @type {number} */ y) => (x >= 0 && y >= 0 && x < A.w && y < A.h ? A.C[y * A.w + x] : -1), hole = (/** @type {number} */ a, /** @type {number} */ b) => { for (let y = y0; y <= y1; y++) for (let x = Math.round(a); x < b; x++) { if (src(x, y) < 0) continue; const v = (y - y0) / (y1 - y0), u = (x - x0) / (x1 - x0), big = D.how === 'fold', post = big && Math.abs(u - 0.62) < 0.05, step = big && v > 0.78 && Math.floor((v - 0.78) * 14) % 2; const c = !inside ? (v < 0.12 ? RUBBER[2] : RUBBER[0]) : big ? (step ? BRONZE[0] : post ? GLOW[3] : GLOW[v < 0.1 ? 3 : v < 0.3 ? 2 : v < 0.78 ? 1 : 0]) : within(u, v); B.glow(inside && c > 0x606060 ? 90 : 0); B.px(pad + x, y, c); B.glow(0); } };
  if (D.how === 'slide') { const by = D.slid ?? -1, go = Math.round(w * 1.02 * u) * by; hole(by < 0 ? x1 + go : x0, by < 0 ? x1 : x0 + go); for (let y = y0; y <= y1; y++) for (let x = x0; x < x1; x++) { const c = src(x, y); if (c >= 0) B.px(pad + x + go, y + 1, c); } for (let y = y0; y <= y1; y++) B.px(pad + (by < 0 ? x1 + go - 1 : x0 + go), y + 1, C[5]); return B; }
  hole(x0, x1); if (!inside && D.how !== 'fold') for (let y = y1 - Math.round(16 * k); y <= y1 - Math.round(4 * k); y++) for (let x = x0 + Math.round(w * 0.15); x < x0 + w * 0.55; x++) if (src(x, y) >= 0) B.px(pad + x, y, RUBBER[3]);
  const leaf = (/** @type {number} */ hx, /** @type {number} */ sg, /** @type {number} */ wide, /** @type {number} */ from, /** @type {number} */ a) => {
    const W2 = Math.max(1, Math.round(wide * Math.cos(a) * (1 + ((wide / (35 * k)) * Math.sin(a)) / 8))), top = A.oy - vy;
    for (let i = 0; i < W2; i++) { const u = (i + 0.5) / W2, c = u * wide, g = 1 + ((c / (35 * k)) * Math.sin(a)) / 8, Y0 = Math.round(top + (y0 - top) * g), Y1 = Math.round(top + (y1 - top) * g); for (let Y = Y0; Y <= Y1; Y++) { const y = Math.round(top + (Y - top) / g); let col = src(Math.round(from + sg * c), y); if (col < 0) col = y > y0 + 3 ? C[2] : -1; if (col >= 0) B.px(pad + hx + sg * i, Y, i >= W2 - 1 ? C[5] : col); } }
  };
  if (D.how === 'fold') { const a = u * 1.2; leaf(x0, 1, w / 2, x0, a); leaf(x1 - 1, -1, w / 2, x1 - 1, a); } else leaf(x1 - 1, -1, w, x1 - 1, u * 1.15);
  return B;
}

/** a puff: a few rows of dots, ragged at the ends, that comes apart as it grows old (age 0..1) @param {any} r @param {number} x @param {number} y @param {number} w @param {number} h @param {number} z @param {number} c @param {number} age */
function cloud(r, x, y, w, h, z, c, age) { const b = r.batch.style({ z, occ: 0, emis: 0 }); for (let j = 0; j < h; j++) { const q = w * Math.sqrt(Math.max(0.1, 1 - ((2 * (j + 0.5)) / h - 1) ** 2)), s = Math.round((hash2(j, w, 3) - 0.5) * 3); if (age > 0.55 && j % 2) { b.rect(Math.round(x - q / 2) + s, Math.round(y - h / 2) + j, Math.max(1, Math.round(q * 0.35)), 1, c); b.rect(Math.round(x + q * 0.2) + s, Math.round(y - h / 2) + j, Math.max(1, Math.round(q * 0.3)), 1, c); } else b.rect(Math.round(x - q / 2) + s, Math.round(y - h / 2) + j, Math.max(1, Math.round(q)), 1, c); } }
/** One that rolls. @param {string} name */
function wheeled(name) {
  const X = /** @type {any} */ (EXTRA)[name], q = /** @type {any} */ (ROAD)[X?.of ?? name], inner = name === 'bus' || name === 'railcar';
  return { high: q.h, make(/** @type {any} */ ctx, /** @type {any} */ o) {
    const L = warm(laneOf(ctx, o)), k = L.scale, pad = 8, W = Math.ceil((q.w + pad * 2) * k), H = Math.ceil((q.h + 14) * k), seed = o.seed ?? 1, C = o.colors ?? PAINT[/** @type {'car'} */ (o.paint ?? X?.paint ?? (q.paints ? q.paints[seed % q.paints.length] : q.paint))], on = Boolean(o.lights !== false && !o.dead && q.head), y = o.y ?? L.ground - (q.rail ? 3 : 0), x = o.x ?? 240, way = wayOf(o, x, q), dir = way.dir, R = q.r * k, eye = eyeOf(ctx, L, o, q.deep), d = L.dye ?? ((/** @type {number} */ c) => c);
    const pass = o.passing === undefined ? null : [].concat(o.passing), secs = o.secs ?? 0.7;
    /** its near side, lit and not @type {any[]} */ const near = [null, null], riders = o.riders ?? (inner ? [1, 5] : []);
    const flat = (/** @type {number} */ lit) => near[lit] ??= (() => {
      const A = createArt(W, H, W / 2, H, (/** @type {any} */ a) => {
        const p = pen(a, k, W / 2, H); q.art(p, C, lit, { fresh: Boolean(X), seed, ...o, riders });
        if (X) { const S = PAINT[/** @type {'blue'} */ (X.stripe)], keep = new Set([...RUBBER, ...SLATE, ...GLASS, ...SOIL]); p.box(-q.w / 2 + 3, q.h * 0.36, q.w / 2 - 6, q.h * 0.45, S, bands([[0, 4], [0.5, 3]]), { ...FLAT, inside: (/** @type {number} */ px, /** @type {number} */ py) => a.C[py * a.w + px] >= 0 && !keep.has(a.C[py * a.w + px]) }); p.box(-9, q.h, 9, q.h + 4, SLATE, 2, FLAT); }
      }, seed);
      // the wheels stand in the body: an arch is cut for each, with a lip that catches the light
      if (!q.rail && !q.wheel?.match(/spokes|bike/)) for (const u of q.axles) { const cx = A.ox + u * k, cy = A.oy - R + 0.5, r0 = R + Math.max(1, 1.2 * k); for (let py = Math.floor(cy - r0 - 2); py < A.h; py++) for (let px = Math.floor(cx - r0 - 2); px < cx + r0 + 2; px++) { if (px < 0 || py < 0 || px >= A.w) continue; const e = Math.hypot(px + 0.5 - cx, (py + 0.5 - cy) * (py < cy ? 1.12 : 1)), i = py * A.w + px; if (A.C[i] < 0) continue; if (e < r0) A.C[i] = -1; else if (e < r0 + Math.max(1, k)) A.C[i] = C[px < cx + R * 0.3 && py < cy ? 4 : 1]; } }
      return A;
    })();
    /** the solid, as the picture sees it from here @type {Map<number, any>} */ const seen = new Map(), step = Math.max(3, Math.round(5 * k)), EY = { x: 0, y: 0 };
    const solid = (/** @type {number} */ lit, /** @type {number} */ vx, /** @type {number} */ vy) => { if (eye.f >= 0.995) return flat(lit); const n = Math.round(vx / step), m = Math.round(vy / 3), key = (n + 4000) * 2000 + (m + 400) * 2 + lit; let S = seen.get(key); if (!S) { if (seen.size > 260) seen.clear(); seen.set(key, (S = solidOf(flat(lit), q, k, eye.f, n * step, m * 3, C, lit))); } return S; };
    const kind = q.wheel ?? (q.rail ? 'rail' : 'road'), wheels = [wheelArt(R, kind), wheelArt(R, kind, true)], doors = new Map();
    const who = (o.crew ?? [])[0], driver = who && q.seat ? createArt(15 * k, 15 * k, 7 * k, 15 * k, (/** @type {any} */ a) => { const p = pen(a, k, 7 * k, 20 * k); p.disc(0, 13, 3.6, 4.6, RUBBER, bands([[0, 3], [0.4, 1]]), FLAT); if (roleOf(who).row.brim || roleOf(who).row.colors?.hat) p.row(-4, 5, 17, RUBBER[2], 2); p.poly([[-7, 0], [-6, 7], [-2, 9], [3, 8], [6, 3], [7, 0]], RUBBER, bands([[0, 2], [0.5, 1]]), FLAT); }, seed) : null;
    const jolts = [...(o.jolts ?? [])].map((/** @type {any} */ j) => (Array.isArray(j) ? [j[0], j[1] ?? 1] : [j, 1]));
    const stand = (/** @type {number} */ t) => {
      const m = way.at(t), A0 = q.axles[0], A1 = q.axles[q.axles.length - 1], span = A1 - A0 || 1, f = road(m.x + dir * A1, seed), b = road(m.x + dir * A0, seed), sway = q.rail ? 0.5 * Math.sin(m.x * 0.045) : 0, door = doorAt(o, t), hit = rocked(jolts, t) + (door.shut < 2 ? 0.7 * rocked([[0, 1]], door.shut) : 0), soft = q.axles.length > 1 ? 1 : 0;
      return { ...m, lift: ((f + b) / 2) * (q.rail ? 0.4 : 1) + sway + hit * 2.6 * soft, pitch: soft * (dir * ((f - b) / span) * 0.8 - way.ride(t) * (q.rail ? 0.00003 : 0.00019) * (100 / Math.max(100, q.w * 0.75)) + hit * 0.02), door };
    };
    /** the corner (x, y, share of its breadth) of the vehicle, px of the picture from its place on the road, looking right */
    const corner = (/** @type {number[]} */ v, /** @type {number} */ u) => { const fs = 1 / (1 + u * (1 / eye.f - 1)), px = v[0] * k, py = v[1] * k; return [px + (EY.x - px) * (1 - fs), py + (EY.y - py) * (1 - fs)]; };
    const spot = (/** @type {any} */ r, /** @type {number} */ lx, /** @type {number} */ ly, /** @type {number} */ w, /** @type {number} */ h, /** @type {number} */ c, /** @type {number} */ e) => r.batch.style({ z: L.z - 0.004, occ: 0, emis: e }).rect(Math.round(lx - w / 2), Math.round(ly - h / 2), Math.max(1, Math.round(w)), Math.max(1, Math.round(h)), e ? c : d(c));
    const placeAt = (/** @type {number} */ t, /** @type {any} */ shot, /** @type {any} */ r) => {
      const p = L.at(way.at(t).x, y, shot, r); if (!pass) return p; const cam = Math.round(shot?.camX ?? r?.camera?.x ?? 0), WW = ctx.W ?? 480; let far = -4000;
      for (const at of pass) { const u = (t - at) / secs; if (u > -0.5 && u < 1.5) far = cam + WW / 2 + dir * (u - 0.5) * (WW + W + 60); } return { x: Math.round(far), y: p.y };
    };
    const lampOn = (/** @type {number} */ t) => lampAt(o, t, on, seed);
    return { at: (/** @type {number} */ t, /** @type {any} */ shot) => placeAt(t, shot, null), motion: stand, lamp: lampOn, reset() {}, update() {},
      draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
        const m = stand(t), p = placeAt(t, shot, r); skid(r, t, shot); if (!L.sees(p.x, W, shot, r)) return;
        const e = eye.at(shot, r), g = 1 - eye.f; EY.x = (e.x - p.x) * dir; EY.y = p.y - e.y;
        const glow = lampOn(t), lit = (o.lit ?? inner) && (o.lamps ? glow > 0.3 : on || o.lit) ? 1 : 0, lean = Math.round(Math.tan(m.pitch) * q.w * k), tilt = Math.abs(lean) < 2 ? 0 : Math.atan(lean / (q.w * k)), py = p.y - Math.round(m.lift * k), at = (/** @type {number[]} */ v, u = 0) => { const c = corner(v, u); return [p.x + dir * c[0], py - c[1] + dir * c[0] * Math.tan(tilt)]; };
        // the dark under it: from its near wheels to its far ones
        const deep = Math.max(1, Math.round(EY.y * g)), b0 = r.batch.style({ z: L.z + 0.008, occ: 90, emis: 0 }); if (q.deep) for (let i = 0; i <= deep; i++) { const s = i / Math.max(1, deep), x0 = -q.w * 0.47 * k, x1 = q.w * 0.47 * k, a = x0 + (EY.x - x0) * g * s, c = x1 + (EY.x - x1) * g * s; b0.rect(Math.round(dir > 0 ? p.x + a : p.x - c), p.y - i, Math.round(c - a), 1, d(RUBBER[0])); }
        if (!q.rail) for (const u of q.axles) b0.rect(p.x + Math.round(dir * u * k - R * 0.7), p.y + 1, Math.round(R * 1.4), 1, d(RUBBER[0]));
        const roll = { a: pass ? 1 : (m.x / q.r) % TAU, steps: 40 }, wheel = wheels[pass || Math.abs(m.v) / 24 / q.r > 0.5 ? 1 : 0];
        if (q.deep && g > 0.02) for (const u of q.axles) { const c = corner([u, q.r], 1); wheel.draw(r, p.x + dir * c[0], p.y - c[1], { ...roll, z: L.z + 0.007, dye: L.dye ?? FARSIDE }); }
        if (!q.rail && !q.wheel?.match(/spokes|bike/)) for (const u of q.axles) r.batch.style({ z: L.z + 0.004, occ: 0, emis: 0 }).rect(p.x + Math.round(dir * u * k - R - 1), py - Math.round(R * 2 + 1), Math.round(R * 2 + 2), Math.round(R * 2 - 1), d(RUBBER[0]));
        solid(lit, EY.x, EY.y).draw(r, p.x, py, { dir, tilt, z: L.z, dye: L.dye });
        if (driver) { const s = at(q.seat); driver.draw(r, s[0], s[1], { dir, z: L.z - 0.001, dye: L.dye }); }
        for (const u of q.axles) wheel.draw(r, p.x + Math.round(dir * u * k), p.y - Math.round(R), { ...roll, z: L.z + (q.door?.how === 'slide' && m.door.k > 0.3 && !q.rail ? -0.0018 : 0.002), dye: L.dye });
        if (q.door && m.door.k > 0.04) { const n = Math.max(1, Math.round(m.door.k * 10)), inside = on && glow > 0.3, key = n * 2 + (inside ? 1 : 0); let D = doors.get(key); if (!D) doors.set(key, (D = doorArt(flat(lit), q, k, n, inside, Math.round(EY.y), C))); D.draw(r, p.x, py, { dir, tilt, z: L.z - 0.0015, dye: L.dye }); if (inside && !L.dye) { const s = at([(q.door.x0 + q.door.x1) / 2, q.door.y1 * 0.7]); r.addLight({ z: L.z - 0.002, name: `${o.id ?? name}_${seed}_door`, x: s[0], y: s[1], color: lightColor('lamp'), intensity: 0.9 * m.door.k * glow, radius: 95 * k, kind: 'point', scatter: 0.25 }); } }
        if (!L.dye) wetOf(ctx)?.stand(p.x, p.y + 1, Math.round(q.w * k), Math.round(q.h * 1.1 * k), L.z);
        if (!q.head) return;
        // a lamp each side: the far one shows when its nose, or its tail, is turned to us
        const nose = EY.x > q.head[0] * k, back = q.tail && EY.x < q.tail[0] * k, stop = m.a * dir < -8 && Math.abs(m.v) > 3, s = Math.max(1, 4 * k), wide = Math.max(s, (EY.x - q.head[0] * k) * g * 0.16), wb = back ? Math.max(1, (q.tail[0] * k - EY.x) * g * 0.16) : Math.max(1, 2 * k);
        for (const u of nose && q.deep ? [q.head[2], 1 - q.head[2]] : [0]) { const c = at(q.head, u); if (glow > 0.05) spot(r, c[0], c[1], nose ? wide : s, s * (u > 0.5 ? eye.f : 1), GLOW[glow > 0.6 ? 4 : 2], Math.round(235 * glow)); }
        if (q.tail && !o.dead) for (const u of back ? [q.tail[2], 1 - q.tail[2]] : [0]) { const c = at(q.tail, u); spot(r, c[0], c[1], wb, s * 1.1, RED[stop ? 3 : glow > 0.3 ? 2 : 1], stop ? 230 : glow > 0.3 ? 120 : 0); }
        const H1 = at(q.head, nose ? 0.5 : 0);
        if (glow > 0.05 && pass) r.addLight({ name: `${o.id ?? name}_${seed}_sweep`, x: H1[0] + dir * 40, y: H1[1], color: lightColor('head'), intensity: 1.5, radius: 210, kind: 'point', scatter: 0.3 });
        else if (glow > 0.05 && !L.dye) r.addLight({ z: L.z - 0.002, name: o.name ?? `${o.id ?? name}_${seed}_head`, x: H1[0] + dir * 2, y: H1[1], color: lightColor('head'), intensity: (o.intensity ?? 2.3) * glow, radius: (o.radius ?? 260) * k, kind: 'spot', dir: (dir > 0 ? 0.07 : Math.PI - 0.07) + tilt, angle: 21, edge: 12, width: 6 * k, scatter: 0.6, land: false, front: 8, on: L.z > 0.33 ? [L.z - 0.012, 1] : null });
        if (stop && !L.dye) { const c = at(q.tail ?? q.head); r.addLight({ z: L.z - 0.002, name: `${o.id ?? name}_${seed}_stop`, x: c[0] - dir * 3, y: c[1], color: lightColor('red'), intensity: 0.8, radius: 90 * k, kind: 'point', scatter: 0.35 }); }
        if (!o.dead && on && !q.rail && q.deep && Math.abs(m.v) < 30 && !pass) { const c = at([-q.w / 2 + 1, q.sill + 1]); for (let i = 0; i < 3; i++) { const u = (t * 0.55 + i / 3) % 1, n = Math.floor(t * 0.55 + i / 3), w = Math.round((3 + u * 7) * k), h = Math.max(1, Math.round((2 + u * 3) * k)); if (u > 0.85 || hash1(n, seed + i) < 0.25) continue; cloud(r, c[0] - dir * (4 + u * 20) * k, c[1] - (1 + u * u * 12 * (0.6 + hash1(n, 4))) * k, w, h, L.z - 0.003, d(SLATE[u < 0.3 ? 4 : 3]), u); } }
        if (X?.blue && o.siren !== false && !o.dead) { const f = Math.floor(t * 2.6) % 2, b = at([f ? 5 : -5, q.h + 2.5]); spot(r, b[0], b[1], 7 * k, 4 * k, f ? PAINT.blue[5] : RED[3], 200); if (!L.dye) r.addLight({ z: L.z - 0.002, name: `${name}_${seed}_siren`, x: b[0], y: b[1] - 2, color: lightColor(f ? 'cold' : 'red'), intensity: 0.9, radius: 170 * k, kind: 'point', scatter: 0.5 }); }
      } };
    /** rubber on the road and smoke, where it was stopped hard */
    function skid(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
      if (q.rail || !q.deep) return;
      for (const G of way.legs) {
        const tb = G.t + G.T - G.b, sg = Math.sign(G.d); if (!G.hard || t < tb) continue; const from = G.x + G.d - (sg * G.v * G.b) / 2, now = way.at(Math.min(t, G.t + G.T)).x, n = Math.abs(now - from); if (n < 2) continue;
        const b = r.batch.style({ z: L.z + 0.009, occ: 0, emis: 0 });
        for (const u of [q.axles[0], q.axles[q.axles.length - 1]]) for (const far of [0, 1]) { const e = eye.at(shot, r), a = L.at(from + sg * u, y, shot, r), c = L.at(now + sg * u, y, shot, r), g = far * (1 - eye.f), X0 = Math.min(a.x, c.x), X1 = Math.max(a.x, c.x), yy = Math.round(a.y + 1 + (e.y - a.y) * g); for (let i = X0; i < X1; i += 6) if (hash2(Math.round((i - a.x) / 6), far, seed) > 0.18) b.rect(Math.round(i + (e.x - i) * g), yy, 6, far ? 1 : 2, d(RUBBER[far ? 1 : 0])); }
        const s = t - tb; if (s < G.b + 1.1) for (const u of q.axles) for (let i = 0; i < 9; i++) { const born = (i / 9) * G.b, age = s - born; if (age < 0 || age > 0.95) continue; const at = way.at(tb + born).x + sg * u, P = L.at(at, y, shot, r), w = Math.round((3 + age * 13) * k * (0.7 + 0.6 * hash1(i, seed))), h = Math.max(1, Math.round((2 + age * 7) * k)); cloud(r, P.x - sg * (R + (2 + age * 16) * k), P.y - (2 + age * 15 * (0.4 + hash1(i, 3))) * k, w, h, L.z + (i % 2 ? 0.003 : -0.003), d(SET_RAMPS.STEEL[age < 0.3 ? 5 : age < 0.6 ? 4 : 3] ?? SLATE[5]), age); }
      }
    }
  } };
}
/** near the lens it is a dark mass, but its lit windows stay warm @param {any} L */
function warm(L) { if (!L.dye) return L; const dye = L.dye, G = new Map(GLOW.map((c, i) => [c, GLOW[Math.max(0, i - 1)]])); return { ...L, dye: (/** @type {number} */ c) => G.get(c) ?? dye(c) }; }
/** what lies on the far side is in the shade of the thing itself */
const FARSIDE = (/** @type {number} */ c) => (((c >> 17) & 127) << 16) | (((c >> 9) & 127) << 8) | ((c >> 1) & 127);
/** It faces the lens: two lamps in the dark that grow. */
const headon = { high: 50, make(/** @type {any} */ ctx, /** @type {any} */ o) {
  const of = o.of ?? 'car', X = /** @type {any} */ (EXTRA)[of], q = /** @type {any} */ (ROAD)[X?.of ?? of]; if (!q?.ends || !q.head) throw new Error(`headon: of "${of}"? (${Object.keys(ROAD).filter((n) => /** @type {any} */ (ROAD)[n].head && /** @type {any} */ (ROAD)[n].ends).join(' ')})`);
  const C = o.colors ?? PAINT[/** @type {'car'} */ (o.paint ?? X?.paint ?? q.paint)], x = o.x ?? 240, y = o.y ?? ctx.ground ?? 216, seed = o.seed ?? 1, d0 = o.depth ?? 40, half = (q.deep * 35) / 2, rear = o.show === 'back', on = o.lights !== false && !o.dead;
  const list = (o.come ?? []).map((/** @type {any} */ c, /** @type {number} */ i, /** @type {any[]} */ A) => { const D = Math.abs(c[1] - (i ? A[i - 1][1] : d0)); return [c[0], Math.max(-5, c[1]), (D / Math.max(0.2, c[2] ?? 3)) * (c[3] === 'brake' ? 1.08 : 1.3), c[3]]; });
  const way = wayOf({ to: list, rolling: o.rolling ?? true }, d0, { speed: 10, soft: 0.8 }); for (const G of way.legs) if (G.hard) { const b = Math.min(1.1, G.v / 11); G.T += (b - G.b) / 2; G.b = b; }
  /** @type {Map<number, any>} */ const arts = new Map();
  const artOf = (/** @type {number} */ k) => { const n = Math.round(Math.log(k) / 0.05); let A = arts.get(n); if (A) return A; const K = Math.exp(n * 0.05), w = Math.ceil((half * 2 + 8) * K) | 1, h = Math.ceil((q.h + 5) * K) + 1;
    A = createArt(w, h, (w - 1) / 2, h, (/** @type {any} */ a) => { const glassTop = q.h - (q.h > 60 ? 18 : 3), mid = (w - 1) / 2, face = rear ? q.ends.back : q.ends.front, glows = new Set(GLOW); for (let j = 0; j < h; j++) { const Y = (h - j - 0.5) / K; if (Y > q.h) continue; const hw = half * q.fw(Y) * K; for (let i = Math.ceil(mid - hw); i <= mid + hw; i++) { const s = ((i - mid) / (half * K) + 1) / 2; if (Y < q.sill - 1) { if (Math.abs(s - 0.5) > 0.31 && Math.abs(s - 0.5) < 0.47) a.px(i, j, RUBBER[Y < 2 ? 0 : 1]); continue; } let c = face(Y, s, C, o.lit); const e = (i - mid) / hw, at = C.indexOf(c); if (Y > q.h - 2.2) c = C[Math.abs(e) > 0.9 ? 3 : 5]; else if (at >= 0) c = C[clamp(at + (e < -0.55 && e > -0.82 ? 1 : 0) - (e > 0.5 ? 1 : 0) - (Math.abs(e) > 0.93 ? 1 : 0) - (hash2(i >> 2, j >> 1, 5) > 0.93 ? 1 : 0), 0, 5)]; else if (c === GLASS[2]) c = Y > glassTop - 3 ? GLASS[3] : Math.abs(s - 0.68) < 0.085 && Y < glassTop - 5 ? GLASS[0] : Math.abs(s - 0.68) < 0.13 && Y < glassTop - 12 ? GLASS[0] : Math.abs(s - 0.3) < 0.1 && Y < glassTop - 7 ? GLASS[1] : c; a.glow(glows.has(c) ? 100 : 0); a.px(i, j, c); } } a.glow(0);
      for (const sg of [-1, 1]) a.rect(mid + sg * (half + 2.5) * K - 2 * K, h - (q.h * 0.72) * K, 4 * K, 4 * K, RUBBER[2]); }, seed); arts.set(n, A); return A; };
  const stand = (/** @type {number} */ t) => { const p = way.at(t), L = laneOf(ctx, { ...o, depth: p.x, silhouette: o.silhouette ?? false }); return { L, p }; };
  return { at: (/** @type {number} */ t, /** @type {any} */ shot) => stand(t).L.at(x, y, shot), reset() {}, update() {}, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const { L, p } = stand(t), k = L.scale, P = L.at(x, y, shot, r); if (!L.sees(P.x, half * k * 2 + 60, shot, r)) return; const d = L.dye ?? ((/** @type {number} */ c) => c), shake = Math.abs(p.v) > 2 ? Math.round(1.2 * k * (hash1(Math.floor(t * 12), seed) - 0.5)) : 0, dive = Math.round(clamp(way.ride(t) * 0.5, -3, 3) * k * 0.5), glow = lampAt(o, t, on, seed), hw = Math.round(half * k);
    const b = r.batch.style({ z: L.z + 0.004, occ: 90, emis: 0 }); for (let j = 0, n = Math.max(2, Math.round(k * 5)); j < n; j++) { const e = Math.round(hw * (1.02 - 0.1 * Math.abs(j / n - 0.45))); b.rect(P.x - e, P.y - Math.round(k * 3) + j, e * 2, 1, d(RUBBER[0])); } if (!L.dye) wetOf(ctx)?.stand(P.x, P.y + 1, Math.round(hw * 2.2), Math.round(q.h * 1.05 * k), L.z); artOf(Math.max(0.03, k)).draw(r, P.x, P.y - shake + dive, { z: L.z, dye: L.dye });
    const lamp = rear ? [0, q.tail[1], 0.12] : q.head, s = Math.max(1, Math.round(5.5 * k)), hot = glow > 0.05, bright = rear ? RED[way.at(t).a > 0 ? 3 : 2] : GLOW[glow > 0.6 ? 4 : 2];
    for (const sg of [-1, 1]) { const lx = P.x + sg * (0.5 - lamp[2]) * 2 * half * k, ly = P.y - lamp[1] * k - shake + dive; if (hot) { const B = r.batch.style({ z: L.z - 0.004, occ: 0, emis: Math.round(240 * glow) }); B.rect(Math.round(lx - s / 2), Math.round(ly - s / 2), s, s, bright); if (s > 2) { const e = Math.max(1, Math.round(s * 0.28)), H = r.batch.style({ z: L.z - 0.0035, occ: 0, emis: Math.round(110 * glow) }); H.rect(Math.round(lx - s / 2) - e, Math.round(ly - s / 2) + 1, s + e * 2, s - 2, rear ? RED[2] : GLOW[2]); H.rect(Math.round(lx - s / 2) + 1, Math.round(ly - s / 2) - e, s - 2, s + e * 2, rear ? RED[2] : GLOW[2]); } }
      if (hot) r.addLight({ z: L.z + 0.003, name: `${o.id ?? 'headon'}_${seed}_${sg}`, x: lx, y: ly, color: lightColor(rear ? 'red' : 'head'), intensity: (rear ? 0.5 : 0.6 + 0.5 * Math.min(1.5, k)) * glow, radius: (rear ? 40 : 70) + 120 * Math.min(1.6, k), kind: 'point', scatter: rear ? 0.14 : 0.13 }); }
  } };
} };
/** An engine and its cars, coupled. cars: how many. */
const train = { high: 104, make(/** @type {any} */ ctx, /** @type {any} */ o) {
  const n = o.cars ?? 3, x = o.x ?? 240, way = wayOf(o, x, { speed: 84, soft: 4 }), dir = way.dir, gap = 240 * (o.scale ?? 1), U = Array.from({ length: n }, (_, i) => wheeled('railcar').make(ctx, { ...o, x: 0, to: undefined, passing: undefined, dir, track: (/** @type {number} */ t) => ({ x: way.at(t).x - dir * i * gap }), name: undefined, id: `${o.id ?? 'train'}${i}`, lights: i === 0 ? o.lights : false, lit: o.lit ?? (o.lights !== false && !o.dead), riders: [[2, 5], [0, 3], [6], [], [1, 4]][i % 5], doors: i === 1 || n === 1 ? o.doors : undefined, seed: (o.seed ?? 1) + i })), L = laneOf(ctx, o), y = o.y ?? L.ground;
  const R = SET_RAMPS.IRON, eye = eyeOf(ctx, L, o, 1.5), d = L.dye ?? ((/** @type {number} */ c) => c);
  return { at: (/** @type {number} */ t, /** @type {any} */ shot) => U[0].at(t, shot), reset() {}, update(/** @type {number} */ dt, /** @type {number} */ t) { for (const u of U) u.update(dt, t); }, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const cam = Math.round(shot?.camX ?? r.camera?.x ?? 0), a = L.at(0, y, shot, r), W = ctx.W ?? 480, b = r.batch.style({ z: L.z + 0.009, occ: 0, emis: 0 });
    if (o.rails !== false) { const e = eye.at(shot, r), far = Math.round(a.y + (e.y - a.y) * (1 - eye.f)), s = Math.max(4, Math.round(22 * L.scale)); for (let X = a.x + Math.floor((cam - a.x) / s) * s - s; X < cam + W + s; X += s) for (let j = far - 1; j <= a.y; j++) b.rect(Math.round(X + (e.x - X) * (1 - eye.f) * ((a.y - j) / Math.max(1, a.y - far))), j, Math.round(s * 0.42), 1, d(TIMBER[j === a.y ? 0 : 1])); b.rect(cam - 2, a.y - 3, W + 4, 1, d(R[5] ?? R[4])).rect(cam - 2, a.y - 2, W + 4, 1, d(R[2])).rect(cam - 2, far - 2, W + 4, 1, d(R[3])); }
    for (let i = n - 1; i >= 0; i--) { U[i].draw(r, t, shot); if (i) { const p = U[i].at(t, shot), k = L.scale, w = Math.round(12 * k); r.batch.style({ z: L.z + 0.003, occ: 0, emis: 0 }).rect(p.x + Math.round(dir * 120 * k - w / 2), p.y - Math.round(92 * k), w, Math.round(66 * k), d(RUBBER[0])).rect(p.x + Math.round(dir * 120 * k - w / 2), p.y - Math.round(20 * k), w, Math.max(2, Math.round(4 * k)), d(SLATE[2])); } }
  } };
} };

// ---------------------------------------------------------------------------------------------------------------- hulls
const o_sails = true;
const HULL = {
  canoe: { w: 132, h: 22, sink: 5, speed: 16, seats: [-26, 30], bed: 5, stiff: 0.9, art(p) { p.poly([[-66, 20], [-58, 2], [-40, -6], [40, -6], [58, 2], [66, 20], [56, 14], [30, 11], [-30, 11], [-56, 14]], TIMBER, bands([[0, 4], [0.3, 3], [0.62, 2], [0.85, 1]], 0.08), FLAT); p.row(-54, 54, 12, TIMBER[5]); p.line(-65, 19, -54, 13, 1, TIMBER[5]); p.line(65, 19, 54, 13, 1, TIMBER[5]); p.row(-50, 50, 4, TIMBER[1]); }, lamp: [56, 20] },
  rowboat: { w: 112, h: 26, sink: 6, speed: 14, seats: [-4, 34, -38], bed: 7, stiff: 0.8, art(p) { p.poly([[-54, 17], [-50, -6], [38, -6], [56, 21], [30, 15], [-30, 14]], PAINT.green, bands([[0, 4], [0.28, 3], [0.6, 2], [0.85, 1]], 0.08), FLAT); p.row(-54, 48, 16, TIMBER[5], 1.5); for (const y of [10, 5, 0]) p.row(-51, 46 - y * 0.2, y, PAINT.green[1]); p.line(55, 21, 40, 16, 1, TIMBER[5]); p.row(0, 4, 19, SLATE[4], 3); }, lamp: [48, 26] },
  ferry: { w: 320, h: 118, sink: 14, speed: 20, seats: [], stiff: 0.5, art(p, C, lit) { p.poly([[-158, 24], [-150, -14], [136, -14], [160, 30]], PAINT.steel, bands([[0, 4], [0.24, 3], [0.55, 2], [0.8, 1]], 0.08), FLAT); p.row(-157, 158, 23, PAINT.cream[4], 2); p.row(-152, 148, 4, PAINT.red[2], 3); p.box(-128, 26, 104, 56, PAINT.cream, bands([[0, 2], [0.16, 4], [0.5, 3], [0.86, 2]], 0.08), FLAT); for (let x = -120, i = 0; x < 98; x += 16, i++) pane(p, [[x, 34], [x, 48], [x + 10, 48], [x + 10, 34]], lit, { dark: [3, 8, 9].includes(i), blind: [0, 0.4, 0, 0, 0, 1, 0][i % 7], rider: i === 6 || i === 11 }); p.box(-132, 56, 112, 59, SLATE, 3); for (let x = -130; x < 112; x += 9) p.col(x, 59, 67, SLATE[4]); p.row(-130, 112, 67, SLATE[5]); p.box(30, 59, 84, 88, PAINT.cream, bands([[0, 4], [0.45, 3], [0.8, 2]], 0.08), FLAT); pane(p, [[36, 68], [36, 82], [78, 82], [82, 68]], lit); p.box(28, 88, 88, 91, SLATE, 3); p.box(-62, 59, -38, 98, PAINT.red, bands([[0, 2], [0.2, 3], [0.6, 2], [0.85, 1]], 0.08), FLAT); p.row(-62, -38, 98, RUBBER[1], 7); p.line(60, 91, 60, 117, 1, SLATE[3]); runs(p, [[-131, 22, 13], [-96, 3, 9], [-70, 22, 8], [-12, 22, 16], [8, 3, 7], [71, 22, 10], [118, 22, 15], [-46, 90, 12], [55, 26, 0]]); for (const x of [-100, -20, 110]) p.disc(x, 28, 4, 4, PAINT.red, 3.5, {}); }, lamp: [60, 116] },
  ship: { w: 380, h: 170, sink: 18, speed: 10, seats: [], stiff: 0.55, art(p, C, lit) { p.poly([[-180, 52], [-170, -18], [130, -18], [172, 34], [188, 48], [150, 36], [-60, 32], [-120, 46]], TIMBER, bands([[0, 4], [0.3, 3], [0.55, 2], [0.8, 1]], 0.08), FLAT); for (const y of [26, 18, 10, 0, -8]) p.row(-174, 150, y, TIMBER[1]); p.row(-120, 168, 34, TIMBER[5]); for (let x = -160; x < 130; x += 26) p.box(x, 14, x + 7, 21, RUBBER, 0.5); if (lit) { p.a.glow(150); for (let x = -172; x < -128; x += 13) p.box(x, 34, x + 7, 43, GLOW, 2); p.a.glow(0); }
    for (const [x, h, w] of [[-96, 138, 62], [0, 166, 82], [98, 132, 60]]) { p.line(x, 32, x, h, 3, TIMBER[2]); for (const [f, s] of [[0.92, 0.55], [0.62, 1]]) { const y = 34 + (h - 34) * f, hw = (w * s) / 2, low = y - (h - 34) * 0.26; p.line(x - hw - 3, y, x + hw + 3, y, 1, TIMBER[3]); if (x === 98 && s < 1) { p.box(x - hw, y - 5, x + hw, y - 1, SET_RAMPS.CLOTH ?? PAINT.cream, 2, FLAT); for (let a = x - hw + 4; a < x + hw; a += 9) p.col(a, y - 6, y, TIMBER[2]); } else if (o_sails) p.poly([[x - hw, y - 1], [x + hw, y - 1], [x + hw + 5, y - (y - low) * 0.55], [x + hw + 3, low], [x + hw * 0.45, low + 4], [x - hw * 0.35, low + 4.5], [x - hw + 3, low - 1], [x - hw + 4, y - (y - low) * 0.5]], SET_RAMPS.CLOTH ?? PAINT.cream, (/** @type {number} */ u, /** @type {number} */ v) => (u > 0.86 ? 2 : Math.abs(u - 0.33) < 0.012 || Math.abs(u - 0.66) < 0.012 ? 2 : v < 0.14 ? 2 : v < 0.62 ? 4 : 3), { ...FLAT, inside: (/** @type {number} */ px, /** @type {number} */ py) => hash2(px >> 3, py >> 3, 5) > 0.06 }); } p.line(x, h, x - 46, 34, 1, SLATE[2]); p.line(x, h, x + 46, 34, 1, SLATE[2]); } p.line(150, 38, 214, 66, 2, TIMBER[2]); p.line(98, 132, 212, 66, 1, SLATE[2]); }, lamp: [-176, 64] },
};

/** One that floats. @param {'canoe' | 'rowboat' | 'ferry' | 'ship'} name */
function floating(name) {
  const q = /** @type {any} */ (HULL)[name];
  return { high: q.h, make(/** @type {any} */ ctx, /** @type {any} */ o) {
    const L = laneOf(ctx, o), k = L.scale, W = Math.ceil((q.w + 60) * k), H = Math.ceil((q.h + 6) * k), F = Math.ceil((q.sink + 2) * k), seed = o.seed ?? 1, lit = o.lights !== false && !o.dead, x = o.x ?? 240, y = o.y ?? L.ground, way = wayOf(o, x, { speed: q.speed, soft: 3 }), dir = way.dir, sw = { amp: name === 'ship' || name === 'ferry' ? 4 : 2.6, len: 170, seed: 1, ...(o.swell ?? {}) };
    const art = createArt(W, H + F, W / 2, H, (/** @type {any} */ a) => q.art(pen(a, k, W / 2, H), PAINT.steel, lit), seed), d = L.dye ?? ((/** @type {number} */ c) => c);
    const crew = (o.crew ?? []).slice(0, q.seats.length).map((/** @type {string} */ role, /** @type {number} */ i) => { roleOf(role); const size = Math.round(62 * k); return { body: createPerson({ role, size, seed: seed + i, silhouette: o.silhouette ?? L.depth <= -1, hold: i === 0 && o.oar !== false ? 'oar' : null }), at: q.seats[i], i }; });
    const pose = (/** @type {number} */ t) => { const m = way.at(t), s = rideSwell(m.x, t, q.w * 0.8, { ...sw, stiff: q.stiff }); return { ...m, y: y + s.y, pitch: clamp(s.pitch, -0.16, 0.16) }; };
    const seat = (/** @type {any} */ p, /** @type {any} */ m, /** @type {number} */ a) => [p.x + Math.round(dir * a * k), p.y - Math.round(q.bed * k) + Math.round(dir * a * k * Math.tan(m.pitch))];
    return { at(/** @type {number} */ t, /** @type {any} */ shot) { const m = pose(t); return L.at(m.x, m.y, shot); }, motion: pose, reset() { for (const c of crew) c.body.reset(0, 0); },
      update(/** @type {number} */ dt, /** @type {number} */ t) { for (const c of crew) c.body.update(dt, { x: 0, groundY: 0, dir, pose: c.i === 0 && o.oar !== false ? 'row' : 'sit', t, seatY: -Math.round(13 * k), gesture: c.i ? 'hug' : undefined }); },
      draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
        const m = pose(t), p = L.at(m.x, m.y, shot, r); if (!L.sees(p.x, W, shot, r)) return;
        for (const c of crew) { const s = seat(p, m, c.at); c.body.draw(r, { ox: s[0], oy: s[1] + Math.round(3 * k), z: L.z + 0.004 }); }
        art.draw(r, p.x, p.y, { dir, tilt: m.pitch, z: L.z, dye: L.dye }); const len = Math.round(q.w * 0.84 * k); waterline(r, p.x, p.y + Math.round(2 * k), len, t, L, seed, m.pitch);
        // the bow wave and the two lines that open behind it, as long as it makes way
        const v = Math.abs(m.v); if (v > 2) { const b = r.batch.style({ z: L.z - 0.003, occ: 0, emis: 0 }), bow = p.x + dir * Math.round(q.w * 0.43 * k), st = p.x - dir * Math.round(q.w * 0.42 * k), u = clamp(v / q.speed, 0, 1.6);
          for (let i = 0; i < 5; i++) { const f = (t * 2.4 + i * 0.2) % 1, h = Math.round((1 - (2 * f - 1) ** 2) * 4 * u * k); b.rect(bow - dir * Math.round(f * 12 * k), p.y - h, Math.max(1, Math.round(2 * k)), 1, d(BRINE[h > 2 ? 6 : 5])); }
          for (let i = 0; i < 16; i++) { const a = ((i * 9 + m.x * dir) % 144 + 144) % 144, back = 144 - a; if (hash1(i, seed) > 0.8) continue; const w = Math.round((3 + back * 0.05) * k), e = evalSwell(m.x - dir * (q.w * 0.42 + back), t, sw).y - (m.y - y), yy = p.y + Math.round((e + 2 + (i % 2) * (2 + back * 0.05)) * k); if (back < 128 * u) b.rect(st - dir * Math.round(back * k) - (w >> 1), yy, w, 1, d(BRINE[back < 50 ? 5 : 4])); } }
        if (lit && o.lantern !== false && q.lamp) { const small = name === 'canoe' || name === 'rowboat', lx = p.x + Math.round(dir * q.lamp[0] * k), ly = p.y - Math.round(q.lamp[1] * k) + Math.round(dir * q.lamp[0] * k * Math.tan(m.pitch)); if (small) r.batch.style({ z: L.z + 0.001, occ: 0, emis: 0 }).rect(lx, ly, 1, Math.round(10 * k), d(SLATE[3])); r.batch.style({ z: L.z - 0.004, occ: 0, emis: 200 }).rect(lx - 1, ly - 2, Math.max(2, Math.round(3 * k)), Math.max(2, Math.round(4 * k)), d(GLOW[3])); if (!L.dye) r.addLight({ name: o.name ?? `${o.id ?? name}_${seed}`, x: lx, y: ly, color: lightColor(o.color ?? 'lamp'), intensity: o.intensity ?? (small ? 0.8 : 0.5), radius: (o.radius ?? (small ? 80 : 60)) * k, kind: 'point', scatter: 0.2 }); }
      } };
  } };
}

// ---------------------------------------------------------------------------------------------------------------- in the air
/** hovers: a slow wander that leans into its way @param {number} t @param {number} s */
const hover = (t, s) => ({ x: 2.4 * Math.sin(t * 0.83 + s) + 1.3 * Math.sin(t * 1.9 + s * 2), y: 2.2 * Math.sin(t * 1.27 + s) + 1.1 * Math.sin(t * 2.9) });
const drone = { high: 12, make(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), k = L.scale * (o.size ?? 1), seed = o.seed ?? 1, x = o.x ?? 240, y = o.y ?? 90, way = wayOf(o, x, { speed: 42 }), W = Math.round(40 * k), H = Math.round(16 * k), d = L.dye ?? ((/** @type {number} */ c) => c);
  const art = createArt(W, H, W / 2, H / 2, (/** @type {any} */ a) => { const p = pen(a, k, W / 2, H / 2); p.row(-17, 17, 3, SLATE[3], 2); p.disc(0, 0, 8, 5, PAINT.steel, bands([[0, 4], [0.3, 3], [0.65, 2]], 0), FLAT); p.disc(3, -4, 2, 2, RUBBER, 1, FLAT); p.row(-5, 5, 3, PAINT.steel[5]); for (const s of [-16, 15]) p.col(s, 1, 6, SLATE[4]); p.line(-6, -4, -8, -8, 1, SLATE[3]); p.line(6, -4, 8, -8, 1, SLATE[3]); }, seed);
  const place = (/** @type {number} */ t) => { const m = way.at(t), h = hover(t, seed); return { x: m.x + h.x, y: y + h.y + (o.rise ? o.rise * smooth((t - (o.t0 ?? 0)) / 4) : 0), tilt: clamp(m.a * 0.004 + m.v * 0.0016, -0.24, 0.24) }; };
  return { at: (/** @type {number} */ t, /** @type {any} */ shot) => { const q = place(t); return L.at(q.x, q.y, shot); }, reset() {}, update() {}, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const q = place(t), p = L.at(q.x, q.y, shot, r); if (!L.sees(p.x, 30, shot, r)) return; art.draw(r, p.x, p.y, { tilt: q.tilt, z: L.z, dye: L.dye });
    for (const s of [-16, 16]) { const w = [13, 7, 11, 4][(Math.floor(t * 24) + (s > 0 ? 1 : 0)) & 3] * k, yy = p.y - Math.round(6 * k) + Math.round(s * k * Math.tan(q.tilt)); r.batch.style({ z: L.z - 0.001, occ: 0, emis: 0 }).rect(p.x + Math.round(s * k - w / 2), yy, Math.max(1, Math.round(w)), 1, d(SLATE[5])); }
    if ((t * 1.1 + seed) % 1 < 0.16) r.batch.style({ z: L.z - 0.003, occ: 0, emis: 200 }).rect(p.x - 1, p.y + Math.round(3 * k), 2, 1, d(RED[3])); if (o.searchlight !== false && !L.dye) r.addLight({ name: o.name ?? `${o.id ?? 'drone'}_${seed}`, x: p.x, y: p.y + 5 * k, color: lightColor(o.color ?? 'cold'), intensity: o.intensity ?? 1.9, radius: (o.radius ?? 220) * k, kind: 'spot', dir: Math.PI / 2 + (o.sweep ?? 0.24) * Math.sin(t * 0.7 + seed) - q.tilt, angle: 24, edge: 12, width: 5, scatter: 0.65, land: false, front: 8, on: L.z > 0.33 ? [0.32, 1] : null });
  } };
} };
const helicopter = { high: 70, make(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), k = L.scale, seed = o.seed ?? 1, x = o.x ?? 240, y = o.y ?? 80, way = wayOf(o, x, { speed: 90, soft: 2.5 }), dir = way.dir, W = Math.round(250 * k), H = Math.round(84 * k), C = PAINT[/** @type {'steel'} */ (o.paint ?? 'steel')], d = L.dye ?? ((/** @type {number} */ c) => c);
  const art = createArt(W, H, W / 2, H / 2, (/** @type {any} */ a) => { const p = pen(a, k, W / 2, H / 2); p.poly([[-28, 16], [-112, 14], [-112, 8], [-26, -8]], C, bands([[0, 4], [0.3, 3], [0.6, 2]], 0), FLAT); p.poly([[-104, 12], [-122, 34], [-112, 34], [-94, 12]], C, 3, FLAT); p.line(-104, 12, -94, 2, 1, C[2]); p.row(-98, -60, 11, PAINT.cream[3], 2); p.poly([[-38, 16], [-22, 26], [22, 26], [44, 14], [54, -4], [44, -18], [-20, -18], [-38, -4]], C, bands([[0, 5], [0.08, 4], [0.36, 3], [0.66, 2], [0.88, 1]], 0.05), FLAT); p.row(-37, 52, -1, PAINT.cream[3], 3); p.col(8, -14, 20, C[1]); p.col(-15, -14, 20, C[1]); pane(p, [[18, 24], [42, 13], [52, -3], [22, -3]], false); pane(p, [[-12, 18], [-12, 2], [6, 2], [6, 18]], false); p.row(-36, 50, -6, C[5]); p.box(-14, 26, 10, 31, SLATE, 3); p.col(-2, 31, 36, SLATE[4]); p.line(-18, -18, -22, -28, 1, SLATE[3]); p.line(28, -18, 32, -28, 1, SLATE[3]); p.line(-36, -28, 46, -28, 2, SLATE[4]); p.line(46, -28, 50, -25, 1, SLATE[4]); }, seed);
  const place = (/** @type {number} */ t) => { const m = way.at(t), h = hover(t * 0.7, seed); return { ...m, x: m.x + h.x, y: y + h.y * 1.4, tilt: clamp(m.v * 0.0012 + m.a * 0.002, -0.2, 0.2) }; };
  return { at: (/** @type {number} */ t, /** @type {any} */ shot) => { const q = place(t); return L.at(q.x, q.y, shot); }, reset() {}, update() {}, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const q = place(t), p = L.at(q.x, q.y, shot, r); if (!L.sees(p.x, W, shot, r)) return; art.draw(r, p.x, p.y, { dir, tilt: q.tilt, z: L.z, dye: L.dye }); const f = Math.floor(t * 24), R = [92, 40, 78, 16][f & 3] * k, yy = p.y - Math.round(36 * k), b = r.batch.style({ z: L.z - 0.001, occ: 0, emis: 0 });
    const mx = p.x - dir * 2 * k, tl = Math.tan(q.tilt), D = Math.round(94 * k); for (let u = -D; u < D; u += 2) { const n = Math.round(u / 2), far = Math.abs(u) / D; if (hash1(n + f * 31, 5) > 0.35 + far * 0.35) b.rect(Math.round(mx + u), yy + Math.round(u * tl), 2, 1, d(SLATE[3])); }
    for (const s1 of [-1, 1]) { const e = R * [1, 0.72, 0.9, 0.55][(f + (s1 > 0 ? 0 : 2)) & 3]; for (let u = 0; u < e; u += 2) b.rect(Math.round(mx + s1 * u), yy + Math.round(s1 * u * tl) + (f & 1 ? 0 : s1 > 0 && u > e * 0.5 ? -1 : 0), 2, 1, d(SLATE[u < e * 0.3 ? 5 : 4])); }
    if ((t * 0.9) % 1 < 0.14) r.batch.style({ z: L.z - 0.003, occ: 0, emis: 200 }).rect(p.x, p.y + Math.round(18 * k), 2, 2, d(RED[3])); if (o.searchlight !== false && !L.dye) r.addLight({ name: o.name ?? `heli_${seed}`, x: p.x + dir * 30 * k, y: p.y + 20 * k, color: lightColor(o.color ?? 'cold'), intensity: o.intensity ?? 2.2, radius: (o.radius ?? 300) * k, kind: 'spot', dir: Math.PI / 2 - dir * 0.3 + 0.2 * Math.sin(t * 0.6), angle: 20, edge: 10, width: 6, scatter: 0.7, land: false, front: 8, on: L.z > 0.33 ? [0.32, 1] : null });
  } };
} };
/** A cabin on a rope: it hangs, and swings back when it starts and stops. y: the row of the rope at x; fall: px the rope falls per px. */
const cablecar = { high: 110, make(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), k = L.scale, seed = o.seed ?? 1, x = o.x ?? 240, y = o.y ?? 60, way = wayOf(o, x, { speed: 30, soft: 2 }), slope = o.fall ?? 0.12, w = windOf(ctx, o), lit = o.lights !== false && !o.dead, W = Math.round(84 * k), H = Math.round(112 * k), C = PAINT[/** @type {'red'} */ (o.paint ?? 'red')], d = L.dye ?? ((/** @type {number} */ c) => c); let a = 0, v = 0;
  const art = createArt(W, H, W / 2, 0, (/** @type {any} */ b) => { const p = pen(b, k, W / 2, 0); p.box(-9, -6, 9, 0, SLATE, 3.6); p.line(0, -4, 0, -42, 2, SLATE[3]); p.poly([[-36, -44], [-30, -40], [30, -40], [36, -44], [38, -100], [30, -106], [-30, -106], [-38, -100]], C, bands([[0, 5], [0.06, 4], [0.4, 3], [0.68, 2], [0.9, 1]], 0.08), FLAT); p.row(-36, 36, -42, C[5]); for (const q of [-32, -9, 14]) pane(p, [[q, -76], [q, -52], [q + 18, -52], [q + 18, -76]], lit, { dark: false }); p.row(-37, 37, -82, PAINT.cream[4], 2); runs(p, [[-27, -82, 9], [19, -78, 6], [30, -46, 7]]); }, seed);
  return { at(/** @type {number} */ t, /** @type {any} */ shot) { const m = way.at(t); return L.at(m.x, y + (m.x - x) * slope + 74, shot); }, reset() { a = v = 0; w.reset(); }, update(/** @type {number} */ dt, /** @type {number} */ t, /** @type {any} */ shot, /** @type {any} */ wind) { w.tick(dt, wind); if (dt > 0) { const l = 74; v += (-(373 / l) * Math.sin(a) + (-way.at(t).a * 1.0 + w.x(x, y) * 0.16) / l - 0.35 * v) * dt; a += v * dt; } }, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const m = way.at(t), p = L.at(m.x, y + (m.x - x) * slope, shot, r), cam = Math.round(shot?.camX ?? r.camera?.x ?? 0), WW = ctx.W ?? 480, b = r.batch.style({ z: L.z + 0.006, occ: 0, emis: 0 }); if (o.rope !== false) b.line(cam - 4, Math.round(p.y + (cam - 4 - p.x) * slope), cam + WW + 4, Math.round(p.y + (cam + WW + 4 - p.x) * slope), 1, d(SLATE[3])); if (!L.sees(p.x, W, shot, r)) return;
    art.draw(r, p.x, p.y, { a: -a, steps: 360, z: L.z, dye: L.dye }); if (lit && !L.dye) r.addLight({ name: o.name ?? `cabin_${seed}`, x: p.x + Math.sin(a) * 64 * k, y: p.y + Math.cos(a) * 64 * k, color: lightColor('lamp'), intensity: 0.9, radius: 130 * k, kind: 'point', scatter: 0.4 });
  } };
} };

export const VEHICLE_ACTORS = { ...Object.fromEntries([...Object.keys(ROAD), ...Object.keys(EXTRA)].map((n) => [n, wheeled(n)])), headon, train, canoe: floating('canoe'), rowboat: floating('rowboat'), ferry: floating('ferry'), ship: floating('ship'), drone, helicopter, cablecar };
export const VEHICLE_RAMPS = Object.freeze([...Object.values(PAINT), GLASS, RUBBER]);
void Z; void BRONZE; void PAPER;
