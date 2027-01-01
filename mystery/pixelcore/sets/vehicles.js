// @ts-check
// vehicles — WHAT CARRIES PEOPLE: on wheels, on rails, on water, in the air, on a rope. Pictures of dots (physics.js createArt), textured and worn.
//
//   VEHICLE_ACTORS[kind].make(ctx, opts) → { reset(), update(dt, t, shot, wind), draw(r, t, shot), at(t, shot) → { x, y }, high }
//     road    car van truck bus policecar ambulance · rail  train railcar · hand  handcart bicycle
//     water   canoe rowboat ferry ship · air  drone helicopter cablecar
//   opts  x, y (wheels: the road row · hulls: the water row · air: the middle), depth, scale, seed, silhouette, haze · dir 1 | -1 · t0 t1
//     to, speed     where it goes from t0 on: x, or [[t, x, speed?], …]; it gathers way and brakes · loop: seconds after which it comes again (traffic)
//     lights        false: off · dead: an engine that is off: no lamp, no tremble · colors: [dark … light] of its paint · swell: { amp, len } of the water
//     crew          roles of people.js that sit in it (canoe and rowboat: the first one rows; car, truck: behind the glass as a shape)
//
// WHEELS turn by the way they went: angle = px / radius. The body stands on springs: the road lifts each axle on its own, braking dips the nose.
// HULLS are carried by evalSwell(): bow and stern each ride their own water, and the pitch is the difference.

import { Z, hash1, hash2 } from '../engine/pixelcore.js';
import { SLATE, TIMBER, BRONZE, PAPER, RED, GLOW, BRINE, SET_RAMPS, lightColor } from './palette.js';
import { clamp, createArt, evalSwell, laneOf, rideSwell, smooth, waterline, windOf } from './physics.js';
import { createPerson, roleOf } from './people.js';

const TAU = Math.PI * 2;
/** the paints, dark to light */
export const PAINT = Object.freeze({
  steel: [0x10151b, 0x1c242d, 0x2d3843, 0x43505c, 0x5f6e7a, 0x84929c], green: [0x0f1917, 0x1a2b27, 0x2a423b, 0x3f5f54, 0x5b8071, 0x82a392], red: [0x1e0f0f, 0x381a18, 0x5a2823, 0x803a30, 0xa65445, 0xc97b66],
  cream: [0x2e2a24, 0x4d463b, 0x756b59, 0x9c9079, 0xbfb398, 0xddd3ba], blue: [0x0e1522, 0x1a2639, 0x2a3c56, 0x3f5677, 0x5c7698, 0x86a0bc], rust: [0x1a100d, 0x331d15, 0x553020, 0x7a4730, 0x9f6446, 0xc18a66], white: [0x3a4048, 0x5e6770, 0x8a939b, 0xb1b9be, 0xd0d5d6, 0xe9ebe7],
});
const GLASS = [0x0a1117, 0x121d26, 0x1d2e3a, 0x2f4756, 0x4b6878, 0x7895a0], RUBBER = [0x08090c, 0x111317, 0x1c1f25, 0x2c3037, 0x444a52];

// ---------------------------------------------------------------------------------------------------------------- the way
/** Where it is: a function of time. It gathers way, keeps its speed and brakes. @param {any} o @param {number} x0 @param {{ speed: number, soft?: number }} q */
export function wayOf(o, x0, q) {
  const soft = q.soft ?? 1.6, list = o.to === undefined ? [] : Array.isArray(o.to) ? o.to : [[o.t0 ?? 0, o.to]];
  /** @type {{ t: number, x: number, d: number, v: number, T: number, a: number }[]} */ const legs = []; let x = x0, free = -1e9;
  for (const [t, to, sp] of list) { const d = to - x, v = Math.max(1, sp ?? o.speed ?? q.speed), a = Math.min(soft, Math.abs(d) / v), T = Math.abs(d) / v + a, t0 = Math.max(t, free); legs.push({ t: t0, x, d, v, T, a }); x = to; free = t0 + T; }
  const P = (/** @type {number} */ t) => {
    if (o.track) return o.track(t).x;
    if (o.loop && legs.length) { const L = legs[0], c = t - L.t; if (c > 0) t = L.t + (c % Math.max(o.loop, L.T)); }
    let p = x0; for (const L of legs) { const s = t - L.t; if (s <= 0) break; const sg = Math.sign(L.d); if (s >= L.T) { p = L.x + L.d; continue; } const a = L.a || 0.001; p = L.x + sg * L.v * (s < a ? (s * s) / (2 * a) : s > L.T - a ? Math.abs(L.d) / L.v - ((L.T - s) ** 2) / (2 * a) : s - a / 2); }
    return p;
  };
  const first = o.track ? o.track(1e4).x - o.track(0).x : legs.length ? legs[0].d : 0;
  return {
    /** @param {number} t */
    at(t) { const x1 = P(t), v = (P(t + 0.05) - P(t - 0.05)) / 0.1, a = (P(t + 0.25) - 2 * x1 + P(t - 0.25)) / 0.0625; return { x: x1, v: Math.abs(v) > 400 ? 0 : v, a: clamp(a, -60, 60) }; },
    dir: o.dir ?? (first < 0 ? -1 : 1),
  };
}
/** the road under an axle, px: mostly flat, a joint here and there; the spring takes the edge off */
const road = (/** @type {number} */ x, /** @type {number} */ s) => { const u = x / 90, n = Math.floor(u), f = u - n, k = hash2(n, 3, s); return (k > 0.45 ? k : 0) * 1.5 * Math.sin(f * TAU) * Math.exp(-f * 3) + 0.35 * Math.sin(x * 0.11 + s); };

/** a wheel: tyre, rim, five holes @param {number} R @param {string} [kind] */
function wheelArt(R, kind = 'road') {
  R = Math.max(2, Math.round(R)); const d = R * 2 + 1, c = R + 0.5;
  return createArt(d, d, c - 0.5, c - 0.5, (/** @type {any} */ a) => {
    const inn = kind === 'rail' ? 0.84 : 0.64;
    if (kind === 'spokes') { a.disc(c, c, R + 0.4, R + 0.4, TIMBER, 2.2, { inside: (/** @type {number} */ x, /** @type {number} */ y) => Math.hypot(x + 0.5 - c, y + 0.5 - c) > R - 1.6 }); for (let i = 0; i < 8; i++) { const q = (i / 8) * TAU; a.line(c - 0.5, c - 0.5, c - 0.5 + Math.cos(q) * (R - 1), c - 0.5 + Math.sin(q) * (R - 1), 1, TIMBER[i % 2 ? 3 : 2]); } a.disc(c, c, R * 0.24, R * 0.24, SLATE, 4); return; }
    if (kind === 'bike') { a.disc(c, c, R + 0.4, R + 0.4, RUBBER, 2, { inside: (/** @type {number} */ x, /** @type {number} */ y) => Math.hypot(x + 0.5 - c, y + 0.5 - c) > R - 0.9 }); for (let i = 0; i < 3; i++) { const q = (i / 3) * Math.PI; a.line(c - 0.5 - Math.cos(q) * (R - 1), c - 0.5 - Math.sin(q) * (R - 1), c - 0.5 + Math.cos(q) * (R - 1), c - 0.5 + Math.sin(q) * (R - 1), 1, SLATE[3]); } return; }
    a.disc(c, c, R + 0.4, R + 0.4, RUBBER, 1.6, { grain: 0.5, cell: [2, 1] }); a.disc(c, c, R * inn, R * inn, SLATE, 4.2, { grain: 0.3 }); a.disc(c, c, R * inn - 1, R * inn - 1, SLATE, 3.1, { grain: 0.3 });
    const n = kind === 'rail' ? 4 : 5; if (R > 3) for (let i = 0; i < n; i++) { const q = (i / n) * TAU; a.disc(c + Math.cos(q) * R * inn * 0.6, c + Math.sin(q) * R * inn * 0.6, Math.max(0.8, R * 0.13), Math.max(0.8, R * 0.13), SLATE, 0.6, { grain: 0 }); }
    a.disc(c, c, Math.max(1, R * 0.16), Math.max(1, R * 0.16), SLATE, 5, { grain: 0 });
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
    a,
  };
};
const arch = (/** @type {any} */ p, /** @type {number[]} */ xs, /** @type {number} */ r, h = r) => { for (const x of xs) p.disc(x, h, r + 2.2, r + 2.2, RUBBER, 0.2, { grain: 0 }); };
/** rust, mud and runs along the foot of a panel */
const worn = (/** @type {any} */ p, /** @type {number} */ x0, /** @type {number} */ x1, /** @type {number} */ y, /** @type {number} */ h, /** @type {number} */ seed) => { for (let x = x0, i = 0; x < x1; x += 4, i++) if (hash2(i, 1, seed) > 0.45) p.box(x, y, x + 2 + hash2(i, 4, seed) * 5, y + 1 + hash2(i, 2, seed) * h, SET_RAMPS.SOIL, 1.6, { grain: 0.4 }); };
const pane = (/** @type {any} */ p, /** @type {number[][]} */ q, /** @type {boolean} */ lit) => { if (lit) { p.a.glow(105); p.poly(q, GLOW, (/** @type {number} */ u, /** @type {number} */ v) => 2.2 - v * 0.9, { grain: 0.4 }); p.a.glow(0); } else p.poly(q, GLASS, (/** @type {number} */ u, /** @type {number} */ v) => 3.4 - v * 2.2 - (Math.abs(u + v * 0.4 - 0.5) < 0.09 ? -1.3 : 0), { grain: 0.25 }); };
const side = (/** @type {number} */ top = 4.2, fall = 2.4) => (/** @type {number} */ u, /** @type {number} */ v) => top - v * fall;

/** every road and rail body: size in px at the scale of the hero, axles, lamps, the hitch of its picture */
const ROAD = {
  car: { w: 138, h: 50, r: 11, axles: [-43, 42], paint: 'blue', speed: 90, head: [67, 23], tail: [-68, 25], seat: [5, 31], art(p, C, lit) {
    p.poly([[-67, 12], [-68, 27], [-60, 32], [-44, 33], [-30, 48], [14, 49], [32, 33], [60, 29], [68, 22], [68, 12]], C, side(4.6, 3)); pane(p, [[-39, 33], [-27, 46], [-10, 46], [-10, 33]], lit); pane(p, [[-6, 33], [-6, 46], [12, 46], [27, 33]], lit);
    p.row(-66, 66, 27, C[4]); p.row(-44, 32, 33, C[5]); for (const x of [-8, 27, -36]) p.col(x, 14, 32, C[1]); p.row(-4, 2, 25, C[5]); p.row(-68, 68, 14, RUBBER[1], 3); p.row(60, 69, 17, SLATE[4], 3); p.row(-69, -60, 17, SLATE[4], 3); arch(p, [-43, 42], 11); worn(p, -60, 60, 12, 4, 3); } },
  van: { w: 158, h: 74, r: 12, axles: [-48, 48], paint: 'cream', speed: 80, head: [77, 24], tail: [-78, 28], seat: [40, 41], art(p, C, lit) {
    p.poly([[-78, 12], [-78, 70], [-74, 73], [38, 73], [60, 44], [76, 36], [78, 12]], C, side(4.4, 2.2)); pane(p, [[30, 42], [30, 64], [42, 64], [56, 42]], lit); for (const x of [-20, 26]) p.col(x, 14, 70, C[1]); p.row(-76, 24, 40, C[2], 2); p.row(-74, 38, 72, C[5]); p.row(-78, 78, 15, RUBBER[1], 4); arch(p, [-48, 48], 12); worn(p, -70, 70, 13, 7, 5); } },
  truck: { w: 206, h: 94, r: 14, axles: [-72, -42, 74], paint: 'steel', speed: 72, head: [101, 27], tail: [-103, 24], seat: [70, 49], art(p, C, lit) {
    p.box(-102, 20, 96, 27, SLATE, side(2.4, 1.4)); p.box(-103, 27, 46, 94, PAINT.cream, side(3.7, 1.8), { grain: 0.5, cell: [2, 5] }); for (let x = -100; x < 46; x += 8) p.col(x, 29, 92, PAINT.cream[1]); p.row(-103, 46, 94, PAINT.cream[5]); p.row(-103, 46, 28, PAINT.cream[0]);
    p.poly([[50, 18], [50, 74], [56, 78], [78, 77], [90, 50], [101, 46], [103, 18]], C, side(4.6, 3)); pane(p, [[62, 50], [62, 70], [76, 70], [85, 50]], lit); p.col(59, 22, 70, C[1]); p.row(62, 68, 44, C[5]); p.row(90, 103, 22, SLATE[4], 4); for (let y = 30; y < 44; y += 3) p.row(97, 102, y, C[0]); p.box(50, 74, 54, 90, SLATE, 2.5); p.box(-30, 12, 30, 20, SLATE, 1.4); arch(p, [-72, -42, 74], 14); worn(p, -100, 44, 27, 12, 8); p.row(52, 78, 78, C[5]); } },
  bus: { w: 250, h: 92, r: 14, axles: [-78, 78], paint: 'green', speed: 64, head: [123, 24], tail: [-124, 28], seat: [109, 44], art(p, C, lit) {
    p.poly([[-124, 14], [-125, 84], [-118, 91], [112, 92], [122, 80], [125, 40], [125, 14]], C, side(4.3, 2.3)); p.box(-124, 34, 125, 40, PAINT.cream, side(3.8, 1.5)); p.row(-118, 112, 91, C[5]); for (let i = 0; i < 9; i++) { const x = -114 + i * 23; pane(p, [[x, 48], [x, 76], [x + 19, 76], [x + 19, 48]], lit); p.row(x, x + 19, 69, C[1]); }
    pane(p, [[100, 44], [100, 78], [117, 78], [121, 44]], lit); p.box(74 + 17, 16, 98, 78, C, 1.6); p.col(94, 16, 78, C[0]); p.row(-124, 124, 17, RUBBER[1], 4); arch(p, [-78, 78], 14); worn(p, -116, 116, 15, 8, 12); p.a.glow(lit ? 120 : 0); p.box(98, 82, 120, 88, lit ? GLOW : SLATE, lit ? 2 : 1, { cell: [2, 2], grain: 0.9 }); p.a.glow(0); } },
  railcar: { w: 232, h: 104, r: 11, axles: [-92, -64, 64, 92], paint: 'red', speed: 84, rail: true, head: [115, 30], tail: [-115, 30], seat: [106, 59], art(p, C, lit) {
    p.box(-112, 14, 112, 24, SLATE, side(2, 1.2)); p.poly([[-116, 22], [-116, 92], [-108, 101], [108, 101], [116, 92], [116, 22]], C, side(4.2, 2.4)); p.box(-116, 92, 116, 103, SLATE, side(3.4, 1.6)); p.row(-110, 110, 103, SLATE[5]); p.row(-116, 116, 44, PAINT.cream[4], 2); for (let i = 0; i < 8; i++) { const x = -100 + i * 25; pane(p, [[x, 54], [x, 84], [x + 18, 84], [x + 18, 54]], lit); p.col(x - 4, 24, 90, C[1]); } for (const x of [-112, 102]) { p.box(x, 24, x + 11, 88, C, 1.5); pane(p, [[x + 2, 60], [x + 2, 84], [x + 9, 84], [x + 9, 60]], lit); } worn(p, -112, 112, 23, 9, 21); } },
  handcart: { w: 64, h: 40, r: 13, axles: [0], wheel: 'spokes', paint: 'rust', speed: 18, art(p) { p.box(-26, 16, 26, 20, TIMBER, 2.2, { cell: [6, 1] }); p.box(-26, 20, 26, 32, TIMBER, side(3.6, 1.4), { cell: [7, 1] }); for (let x = -26; x <= 26; x += 13) p.col(x, 17, 33, TIMBER[1]); p.row(-26, 26, 32, TIMBER[5]); p.line(-26, 19, -44, 30, 2, TIMBER[3]); p.disc(-12, 35, 9, 6, SET_RAMPS.SAND, side(3.4, 2.4)); p.disc(7, 34, 11, 6, SET_RAMPS.STEEL, side(3.2, 2.4)); } },
  bicycle: { w: 66, h: 40, r: 12, axles: [-20, 20], wheel: 'bike', paint: 'steel', speed: 44, head: [19, 29], art(p) { const c = PAINT.red[3]; p.line(-20, 12, -3, 12, 1, c); p.line(-3, 12, 15, 30, 1, c); p.line(-3, 12, -9, 31, 1, c); p.line(-9, 28, 14, 29, 1, c); p.line(-20, 12, -9, 28, 1, c); p.line(20, 12, 14, 33, 1, SLATE[4]); p.line(14, 34, 20, 36, 1, SLATE[4]); p.row(-14, -5, 33, RUBBER[3], 2); p.disc(-3, 12, 3, 3, SLATE, 3); } },
};
const livery = (/** @type {string} */ stripe, /** @type {boolean} */ blue) => ({ stripe, blue });
const EXTRA = { policecar: { of: 'car', paint: 'white', ...livery('blue', true) }, ambulance: { of: 'van', paint: 'white', ...livery('red', true) } };

/** One that rolls. @param {string} name */
function wheeled(name) {
  const X = /** @type {any} */ (EXTRA)[name], q = /** @type {any} */ (ROAD)[X?.of ?? name];
  return { high: q.h, make(/** @type {any} */ ctx, /** @type {any} */ o) {
    const L = laneOf(ctx, o), k = L.scale, pad = 6, W = Math.ceil((q.w + pad * 2) * k), H = Math.ceil((q.h + pad) * k), seed = o.seed ?? 1, C = o.colors ?? PAINT[/** @type {'car'} */ (o.paint ?? X?.paint ?? q.paint)], on = o.lights !== false && !o.dead && q.head, lit = o.lit ?? ((name === 'bus' || name === 'railcar') && on), y = o.y ?? L.ground - (q.rail ? 3 : 0), x = o.x ?? 240, way = wayOf(o, x, q), dir = way.dir;
    const body = createArt(W, H, W / 2, H, (/** @type {any} */ a) => { const p = pen(a, k, W / 2, H); q.art(p, C, lit); if (X) { const S = PAINT[/** @type {'blue'} */ (X.stripe)]; p.box(-q.w / 2 + 4, 20, q.w / 2 - 6, 25, S, 3.4, { inside: (/** @type {number} */ px, /** @type {number} */ py) => a.C[py * a.w + px] >= 0 && !RUBBER.includes(a.C[py * a.w + px]) }); p.box(-8, q.h - 1, 8, q.h + 4, SLATE, 2); } }, seed), wheel = wheelArt(q.r * k, q.wheel ?? (q.rail ? 'rail' : 'road'));
    const span = (q.axles[q.axles.length - 1] - q.axles[0]) || 1, who = (o.crew ?? [])[0], driver = who && q.seat ? createArt(15 * k, 19 * k, 7 * k, 19 * k, (/** @type {any} */ a) => { const p = pen(a, k, 7 * k, 19 * k); p.disc(0, 13, 3.6, 4.6, RUBBER, side(2.6, 2)); if (roleOf(who).row.brim || roleOf(who).row.colors?.hat) p.row(-4, 5, 17, RUBBER[2], 2); p.poly([[-7, 0], [-6, 7], [-2, 9], [3, 8], [6, 3], [7, 0]], RUBBER, side(2.8, 2)); }, seed) : null, d = L.dye ?? ((/** @type {number} */ c) => c);
    const stand = (/** @type {number} */ t) => { const m = way.at(t), f = m.x + dir * q.axles[q.axles.length - 1], b = m.x + dir * q.axles[0], hum = o.dead || !q.head || q.rail ? 0 : 0.28 * Math.sin(t * 41) * (Math.abs(m.v) < 4 ? 1 : 0.5), yf = road(f, seed), yb = road(b, seed), sway = q.rail ? 0.5 * Math.sin(m.x * 0.045) : 0; return { ...m, lift: (yf + yb) / 2 * (q.rail ? 0.4 : 1) + hum + sway, pitch: dir * ((yf - yb) / span) * 0.8 + (m.a / 60) * -0.02 * (q.axles.length > 1 ? 1 : 0) }; };
    const light = (/** @type {any} */ r, /** @type {number} */ lx, /** @type {number} */ ly, /** @type {number} */ w, /** @type {number} */ h, /** @type {number} */ c, /** @type {number} */ e) => r.batch.style({ z: L.z - 0.004, occ: 0, emis: e }).rect(lx - (w >> 1), ly - (h >> 1), Math.max(1, w), Math.max(1, h), d(c));
    return { at(/** @type {number} */ t, /** @type {any} */ shot) { return L.at(way.at(t).x, y, shot); }, motion: stand, reset() {}, update() {},
      draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
        const m = stand(t), p = L.at(m.x, y, shot, r); if (!L.sees(p.x, W, shot, r)) return;
        const py = p.y - Math.round(m.lift * k), at = (/** @type {number[]} */ v) => [p.x + Math.round(dir * v[0] * k), py - Math.round(v[1] * k) + Math.round(dir * v[0] * k * Math.tan(m.pitch))];
        if (!d || L.depth > -1) r.batch.style({ z: L.z + 0.006, occ: 90, emis: 0 }).rect(p.x - Math.round(q.w * 0.47 * k), p.y - 1, Math.round(q.w * 0.94 * k), 2, d(RUBBER[0]));
        body.draw(r, p.x, py, { dir, tilt: m.pitch, z: L.z, dye: L.dye });
        if (driver) { const s = at(q.seat); driver.draw(r, s[0], s[1] + Math.round(3 * k), { dir, z: L.z - 0.001, dye: L.dye }); }
        for (const a of q.axles) wheel.draw(r, p.x + Math.round(dir * a * k), p.y - Math.round(q.r * k), { a: (m.x / q.r) % TAU, steps: 40, z: L.z - 0.002, dye: L.dye });
        if (!q.head) return;
        const H1 = at(q.head), T1 = q.tail ? at(q.tail) : null, s = Math.max(1, Math.round(4 * k)); light(r, H1[0], H1[1], s, s, on ? GLOW[3] : SLATE[4], on ? 220 : 0); if (T1) light(r, T1[0], T1[1], Math.max(1, s - 1), s, RED[on || (m.a * dir < -8 && Math.abs(m.v) > 3) ? 3 : 1], !on ? 0 : m.a * dir < -8 ? 220 : 120);
        if (on && !L.dye) { r.addLight({ name: o.name ?? `${o.id ?? name}_${seed}_head`, x: H1[0] + dir * 2, y: H1[1], color: lightColor('head'), intensity: o.intensity ?? 2.3, radius: (o.radius ?? 260) * k, kind: 'spot', dir: (dir > 0 ? 0.07 : Math.PI - 0.07) + m.pitch * dir, angle: 21, edge: 12, width: 6 * k, scatter: 0.6, front: 8 }); if (lit) r.addLight({ name: `${o.id ?? name}_${seed}_cabin`, x: p.x, y: py - q.h * 0.6 * k, color: lightColor('fluor'), intensity: 0.55, radius: q.w * 0.7 * k, kind: 'point', scatter: 0.1 }); }
        if (X?.blue && o.siren !== false && !o.dead) { const f = Math.floor(t * 3.2) % 2, b = at([f ? 5 : -5, q.h + 1]); light(r, b[0], b[1], Math.max(2, Math.round(7 * k)), Math.max(2, Math.round(4 * k)), f ? PAINT.blue[5] : RED[3], 200); if (!L.dye) r.addLight({ name: `${name}_${seed}_siren`, x: b[0], y: b[1] - 2, color: lightColor(f ? 'cold' : 'red'), intensity: 0.9, radius: 170 * k, kind: 'point', scatter: 0.5 }); }
      } };
  } };
}
/** An engine and its cars, coupled. cars: how many. */
const train = { high: 104, make(/** @type {any} */ ctx, /** @type {any} */ o) {
  const n = o.cars ?? 3, base = /** @type {any} */ (o), x = o.x ?? 240, way = wayOf(o, x, { speed: 84, soft: 4 }), dir = way.dir, gap = 240 * (o.scale ?? 1), U = Array.from({ length: n }, (_, i) => wheeled('railcar').make(ctx, { ...base, x: 0, to: undefined, dir, track: (/** @type {number} */ t) => ({ x: way.at(t).x - dir * i * gap }), name: undefined, id: `${o.id ?? 'train'}${i}`, lights: i === 0 ? o.lights : false, lit: o.lit ?? (o.lights !== false && !o.dead), seed: (o.seed ?? 1) + i })), L = laneOf(ctx, o), y = o.y ?? L.ground;
  const R = SET_RAMPS.IRON;
  return { at: (/** @type {number} */ t, /** @type {any} */ shot) => U[0].at(t, shot), reset() {}, update(/** @type {number} */ dt, /** @type {number} */ t) { for (const u of U) u.update(dt, t); }, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    if (o.track !== null || true) { const d = L.dye ?? ((/** @type {number} */ c) => c), cam = Math.round(shot?.camX ?? r.camera?.x ?? 0), a = L.at(0, y, shot, r), W = ctx.W ?? 480, b = r.batch.style({ z: L.z + 0.004, occ: 0, emis: 0 }); if (o.rails !== false) { b.rect(cam - 2, a.y - 3, W + 4, 1, d(R[5] ?? R[4])).rect(cam - 2, a.y - 2, W + 4, 1, d(R[2])); const s = Math.max(4, Math.round(22 * L.scale)); for (let X = a.x + Math.floor((cam - a.x) / s) * s; X < cam + W + s; X += s) b.rect(X, a.y - 1, Math.round(s * 0.5), 2, d(TIMBER[1])); } }
    for (let i = n - 1; i >= 0; i--) { U[i].draw(r, t, shot); if (i) { const p = U[i].at(t, shot), d = L.dye ?? ((/** @type {number} */ c) => c); r.batch.style({ z: L.z + 0.002, occ: 0, emis: 0 }).rect(p.x + Math.round((dir > 0 ? 115 : -125) * L.scale), p.y - Math.round(22 * L.scale), Math.round(10 * L.scale), Math.max(2, Math.round(5 * L.scale)), d(SLATE[1])); } }
  } };
} };

// ---------------------------------------------------------------------------------------------------------------- hulls
const o_sails = true;
const HULL = {
  canoe: { w: 132, h: 22, sink: 5, speed: 16, seats: [-26, 30], bed: 5, stiff: 0.9, art(p) { p.poly([[-66, 20], [-58, 2], [-40, -6], [40, -6], [58, 2], [66, 20], [56, 14], [30, 11], [-30, 11], [-56, 14]], TIMBER, side(4.4, 3), { cell: [8, 1] }); p.row(-54, 54, 12, TIMBER[5]); p.line(-65, 19, -54, 13, 1, TIMBER[5]); p.line(65, 19, 54, 13, 1, TIMBER[5]); p.row(-50, 50, 4, TIMBER[1]); }, lamp: [56, 20] },
  rowboat: { w: 112, h: 26, sink: 6, speed: 14, seats: [-4, 34, -38], bed: 7, stiff: 0.8, art(p) { p.poly([[-54, 17], [-50, -6], [38, -6], [56, 21], [30, 15], [-30, 14]], PAINT.green, side(4.3, 2.8), { cell: [9, 1] }); p.row(-54, 48, 16, TIMBER[5], 1.5); for (const y of [10, 5, 0]) p.row(-51, 46 - y * 0.2, y, PAINT.green[1]); p.line(55, 21, 40, 16, 1, TIMBER[5]); p.row(0, 4, 19, SLATE[4], 3); }, lamp: [48, 26] },
  ferry: { w: 320, h: 118, sink: 14, speed: 20, seats: [], stiff: 0.5, art(p, C, lit) { p.poly([[-158, 24], [-150, -14], [136, -14], [160, 30]], PAINT.steel, side(3.6, 2.4), { cell: [6, 2] }); p.row(-157, 158, 23, PAINT.cream[4], 2); p.row(-152, 148, 4, PAINT.red[2], 3); p.box(-128, 26, 104, 56, PAINT.cream, side(4.2, 1.6)); for (let x = -120; x < 98; x += 16) pane(p, [[x, 34], [x, 48], [x + 10, 48], [x + 10, 34]], lit); p.box(-132, 56, 112, 59, SLATE, 3); for (let x = -130; x < 112; x += 9) p.col(x, 59, 67, SLATE[4]); p.row(-130, 112, 67, SLATE[5]); p.box(30, 59, 84, 88, PAINT.cream, side(4.4, 1.6)); pane(p, [[36, 68], [36, 82], [78, 82], [82, 68]], lit); p.box(28, 88, 88, 91, SLATE, 3); p.box(-62, 59, -38, 98, PAINT.red, side(3.6, 1.6)); p.row(-62, -38, 98, RUBBER[1], 7); p.line(60, 91, 60, 117, 1, SLATE[3]); worn(p, -146, 140, -2, 14, 31); for (const x of [-100, -20, 110]) p.disc(x, 28, 4, 4, PAINT.red, 3.5, {}); }, lamp: [60, 116] },
  ship: { w: 380, h: 170, sink: 18, speed: 10, seats: [], stiff: 0.55, art(p, C, lit) { p.poly([[-180, 52], [-170, -18], [130, -18], [172, 34], [188, 48], [150, 36], [-60, 32], [-120, 46]], TIMBER, side(3.8, 2.6), { cell: [12, 1] }); for (const y of [26, 18, 10, 0, -8]) p.row(-174, 150, y, TIMBER[1]); p.row(-120, 168, 34, TIMBER[5]); for (let x = -160; x < 130; x += 26) p.box(x, 14, x + 7, 21, RUBBER, 0.5); if (lit) { p.a.glow(150); for (let x = -172; x < -128; x += 13) p.box(x, 34, x + 7, 43, GLOW, 2); p.a.glow(0); }
    for (const [x, h, w] of [[-96, 138, 62], [0, 166, 82], [98, 132, 60]]) { p.line(x, 32, x, h, 3, TIMBER[2]); for (const [f, s] of [[0.92, 0.55], [0.62, 1]]) { const y = 34 + (h - 34) * f, hw = (w * s) / 2, low = y - (h - 34) * 0.26; p.line(x - hw - 3, y, x + hw + 3, y, 1, TIMBER[3]); if (o_sails) p.poly([[x - hw, y - 1], [x + hw, y - 1], [x + hw + 4, low], [x - hw + 5, low]], SET_RAMPS.CLOTH ?? PAINT.cream, (/** @type {number} */ u, /** @type {number} */ v) => 3.4 - u * 1.3 - Math.abs(v - 0.3) * 1.6, { cell: [2, 6], inside: (/** @type {number} */ px, /** @type {number} */ py) => hash2(px >> 3, py >> 3, 5) > 0.06 }); } p.line(x, h, x - 46, 34, 1, SLATE[2]); p.line(x, h, x + 46, 34, 1, SLATE[2]); } p.line(150, 38, 214, 66, 2, TIMBER[2]); p.line(98, 132, 212, 66, 1, SLATE[2]); }, lamp: [-176, 64] },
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
        if (lit && o.lantern !== false && q.lamp) { const lx = p.x + Math.round(dir * q.lamp[0] * k), ly = p.y - Math.round(q.lamp[1] * k) + Math.round(dir * q.lamp[0] * k * Math.tan(m.pitch)), small = name === 'canoe' || name === 'rowboat'; if (small) r.batch.style({ z: L.z + 0.001, occ: 0, emis: 0 }).rect(lx, ly, 1, Math.round(10 * k), d(SLATE[3])); r.batch.style({ z: L.z - 0.004, occ: 0, emis: 200 }).rect(lx - 1, ly - 2, Math.max(2, Math.round(3 * k)), Math.max(2, Math.round(4 * k)), d(GLOW[3])); if (!L.dye) r.addLight({ name: o.name ?? `${o.id ?? name}_${seed}`, x: lx, y: ly, color: lightColor(o.color ?? 'lamp'), intensity: o.intensity ?? 1.3, radius: (o.radius ?? 165) * k, kind: 'point', scatter: 0.55 }); }
      } };
  } };
}

// ---------------------------------------------------------------------------------------------------------------- in the air
/** hovers: a slow wander that leans into its way @param {number} t @param {number} s */
const hover = (t, s) => ({ x: 2.4 * Math.sin(t * 0.83 + s) + 1.3 * Math.sin(t * 1.9 + s * 2), y: 2.2 * Math.sin(t * 1.27 + s) + 1.1 * Math.sin(t * 2.9) });
const drone = { high: 12, make(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), k = L.scale * (o.size ?? 1), seed = o.seed ?? 1, x = o.x ?? 240, y = o.y ?? 90, way = wayOf(o, x, { speed: 42 }), W = Math.round(40 * k), H = Math.round(16 * k), d = L.dye ?? ((/** @type {number} */ c) => c);
  const art = createArt(W, H, W / 2, H / 2, (/** @type {any} */ a) => { const p = pen(a, k, W / 2, H / 2); p.row(-17, 17, 3, SLATE[3], 2); p.disc(0, 0, 8, 5, PAINT.steel, side(4.6, 3)); p.row(-5, 5, 3, PAINT.steel[5]); for (const s of [-16, 15]) p.col(s, 1, 6, SLATE[4]); p.line(-6, -4, -8, -8, 1, SLATE[3]); p.line(6, -4, 8, -8, 1, SLATE[3]); }, seed);
  const place = (/** @type {number} */ t) => { const m = way.at(t), h = hover(t, seed); return { x: m.x + h.x, y: y + h.y + (o.rise ? o.rise * smooth((t - (o.t0 ?? 0)) / 4) : 0), tilt: clamp(m.a * 0.004 + m.v * 0.0016, -0.24, 0.24) }; };
  return { at: (/** @type {number} */ t, /** @type {any} */ shot) => { const q = place(t); return L.at(q.x, q.y, shot); }, reset() {}, update() {}, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const q = place(t), p = L.at(q.x, q.y, shot, r); if (!L.sees(p.x, 30, shot, r)) return; art.draw(r, p.x, p.y, { tilt: q.tilt, z: L.z, dye: L.dye });
    for (const s of [-16, 16]) { const w = [13, 7, 11, 4][(Math.floor(t * 24) + (s > 0 ? 1 : 0)) & 3] * k, yy = p.y - Math.round(6 * k) + Math.round(s * k * Math.tan(q.tilt)); r.batch.style({ z: L.z - 0.001, occ: 0, emis: 0 }).rect(p.x + Math.round(s * k - w / 2), yy, Math.max(1, Math.round(w)), 1, d(SLATE[5])); }
    if ((t * 1.1 + seed) % 1 < 0.16) r.batch.style({ z: L.z - 0.003, occ: 0, emis: 200 }).rect(p.x - 1, p.y + Math.round(3 * k), 2, 1, d(RED[3])); if (o.searchlight !== false && !L.dye) r.addLight({ name: o.name ?? `${o.id ?? 'drone'}_${seed}`, x: p.x, y: p.y + 5 * k, color: lightColor(o.color ?? 'cold'), intensity: o.intensity ?? 1.9, radius: (o.radius ?? 220) * k, kind: 'spot', dir: Math.PI / 2 + (o.sweep ?? 0.24) * Math.sin(t * 0.7 + seed) - q.tilt, angle: 24, edge: 12, width: 5, scatter: 0.65, front: 8 });
  } };
} };
const helicopter = { high: 70, make(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), k = L.scale, seed = o.seed ?? 1, x = o.x ?? 240, y = o.y ?? 80, way = wayOf(o, x, { speed: 90, soft: 2.5 }), dir = way.dir, W = Math.round(250 * k), H = Math.round(84 * k), C = PAINT[/** @type {'steel'} */ (o.paint ?? 'steel')], d = L.dye ?? ((/** @type {number} */ c) => c);
  const art = createArt(W, H, W / 2, H / 2, (/** @type {any} */ a) => { const p = pen(a, k, W / 2, H / 2); p.poly([[-28, 16], [-112, 14], [-112, 8], [-26, -8]], C, side(4, 2.4)); p.poly([[-104, 12], [-122, 34], [-112, 34], [-94, 12]], C, 3); p.poly([[-38, 16], [-22, 26], [22, 26], [44, 14], [54, -4], [44, -18], [-20, -18], [-38, -4]], C, side(4.8, 3.4)); pane(p, [[18, 24], [42, 13], [52, -3], [22, -3]], false); pane(p, [[-12, 18], [-12, 2], [6, 2], [6, 18]], false); p.row(-36, 50, -6, C[5]); p.box(-14, 26, 10, 31, SLATE, 3); p.col(-2, 31, 36, SLATE[4]); p.line(-18, -18, -22, -28, 1, SLATE[3]); p.line(28, -18, 32, -28, 1, SLATE[3]); p.line(-36, -28, 46, -28, 2, SLATE[4]); p.line(46, -28, 50, -25, 1, SLATE[4]); }, seed);
  const place = (/** @type {number} */ t) => { const m = way.at(t), h = hover(t * 0.7, seed); return { ...m, x: m.x + h.x, y: y + h.y * 1.4, tilt: clamp(m.v * 0.0012 + m.a * 0.002, -0.2, 0.2) }; };
  return { at: (/** @type {number} */ t, /** @type {any} */ shot) => { const q = place(t); return L.at(q.x, q.y, shot); }, reset() {}, update() {}, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const q = place(t), p = L.at(q.x, q.y, shot, r); if (!L.sees(p.x, W, shot, r)) return; art.draw(r, p.x, p.y, { dir, tilt: q.tilt, z: L.z, dye: L.dye }); const f = Math.floor(t * 24), R = [92, 40, 78, 16][f & 3] * k, yy = p.y - Math.round(36 * k), b = r.batch.style({ z: L.z - 0.001, occ: 0, emis: 0 });
    for (let u = -R; u < R; u += 4) if ((Math.round(u / 4) + f) % 3) b.rect(Math.round(p.x - dir * 2 * k + u), yy + Math.round(u * Math.tan(q.tilt)), 4, 1, d(SLATE[4])); const a = f * 1.9, tx = p.x - Math.round(dir * 117 * k), ty = p.y - Math.round(28 * k) - Math.round(dir * 117 * k * Math.tan(q.tilt)); b.line(Math.round(tx - Math.cos(a) * 11 * k), Math.round(ty - Math.sin(a) * 11 * k), Math.round(tx + Math.cos(a) * 11 * k), Math.round(ty + Math.sin(a) * 11 * k), 1, d(SLATE[5]));
    if ((t * 0.9) % 1 < 0.14) r.batch.style({ z: L.z - 0.003, occ: 0, emis: 200 }).rect(p.x, p.y + Math.round(18 * k), 2, 2, d(RED[3])); if (o.searchlight !== false && !L.dye) r.addLight({ name: o.name ?? `heli_${seed}`, x: p.x + dir * 30 * k, y: p.y + 20 * k, color: lightColor(o.color ?? 'cold'), intensity: o.intensity ?? 2.2, radius: (o.radius ?? 300) * k, kind: 'spot', dir: Math.PI / 2 - dir * 0.3 + 0.2 * Math.sin(t * 0.6), angle: 20, edge: 10, width: 6, scatter: 0.7, front: 8 });
  } };
} };
/** A cabin on a rope: it hangs, and swings back when it starts and stops. y: the row of the rope at x; fall: px the rope falls per px. */
const cablecar = { high: 110, make(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), k = L.scale, seed = o.seed ?? 1, x = o.x ?? 240, y = o.y ?? 60, way = wayOf(o, x, { speed: 30, soft: 2 }), slope = o.fall ?? 0.12, w = windOf(ctx, o), lit = o.lights !== false && !o.dead, W = Math.round(84 * k), H = Math.round(112 * k), C = PAINT[/** @type {'red'} */ (o.paint ?? 'red')], d = L.dye ?? ((/** @type {number} */ c) => c); let a = 0, v = 0;
  const art = createArt(W, H, W / 2, 0, (/** @type {any} */ b) => { const p = pen(b, k, W / 2, 0); p.box(-9, -6, 9, 0, SLATE, 3.6); p.line(0, -4, 0, -42, 2, SLATE[3]); p.poly([[-36, -44], [-30, -40], [30, -40], [36, -44], [38, -100], [30, -106], [-30, -106], [-38, -100]], C, side(4.3, 2.4)); p.row(-36, 36, -42, C[5]); for (const q of [-32, -9, 14]) pane(p, [[q, -52], [q, -76], [q + 18, -76], [q + 18, -52]], lit); p.row(-37, 37, -82, PAINT.cream[4], 2); worn(p, -34, 34, -104, 5, seed); }, seed);
  return { at(/** @type {number} */ t, /** @type {any} */ shot) { const m = way.at(t); return L.at(m.x, y + (m.x - x) * slope + 74, shot); }, reset() { a = v = 0; w.reset(); }, update(/** @type {number} */ dt, /** @type {number} */ t, /** @type {any} */ shot, /** @type {any} */ wind) { w.tick(dt, wind); if (dt > 0) { const l = 74; v += (-(373 / l) * Math.sin(a) + (-way.at(t).a * 1.0 + w.x(x, y) * 0.16) / l - 0.35 * v) * dt; a += v * dt; } }, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const m = way.at(t), p = L.at(m.x, y + (m.x - x) * slope, shot, r), cam = Math.round(shot?.camX ?? r.camera?.x ?? 0), WW = ctx.W ?? 480, b = r.batch.style({ z: L.z + 0.006, occ: 0, emis: 0 }); if (o.rope !== false) b.line(cam - 4, Math.round(p.y + (cam - 4 - p.x) * slope), cam + WW + 4, Math.round(p.y + (cam + WW + 4 - p.x) * slope), 1, d(SLATE[3])); if (!L.sees(p.x, W, shot, r)) return;
    art.draw(r, p.x, p.y, { a: -a, steps: 360, z: L.z, dye: L.dye }); if (lit && !L.dye) r.addLight({ name: o.name ?? `cabin_${seed}`, x: p.x + Math.sin(a) * 64 * k, y: p.y + Math.cos(a) * 64 * k, color: lightColor('lamp'), intensity: 0.9, radius: 130 * k, kind: 'point', scatter: 0.4 });
  } };
} };

export const VEHICLE_ACTORS = { ...Object.fromEntries([...Object.keys(ROAD), ...Object.keys(EXTRA)].map((n) => [n, wheeled(n)])), train, canoe: floating('canoe'), rowboat: floating('rowboat'), ferry: floating('ferry'), ship: floating('ship'), drone, helicopter, cablecar };
export const VEHICLE_RAMPS = Object.freeze([...Object.values(PAINT), GLASS, RUBBER]);
void Z; void BRONZE; void PAPER;
