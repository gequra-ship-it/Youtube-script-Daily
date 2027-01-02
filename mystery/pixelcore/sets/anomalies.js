// @ts-check
// Modular SCP Anomaly & Atmospheric Visual Effects for Miya's Exit Interview.
// These are composable visual/physical primitives (NOT recycled fixed monsters!) so every
// episode can craft bespoke, script-accurate anomalies:
//   - drawCognitoVoid()      : optical blind-spot cutout / wall-through refraction
//   - drawFloatingObjects()  : zero-gravity drifting keepsakes, debris, papers, or dust
//   - drawShadowElongation() : unnatural stretching floor/wall shadow reacting to light
//   - drawSignalGlitch()     : CRT scanline / radio wave / temporal tear distortion
//   - drawBiolumGlow()       : deep-sea / subterranean pulsing organic light nodes

import { Z, hash1, hash2 } from '../engine/pixelcore.js';
import { ASH, SLATE, TIMBER, BRONZE, BRINE, PAPER, RED, GLOW, MIST, STONE, RAIN, SET_RAMPS, lightColor } from './palette.js';
import { bayer, clamp, createArt, laneOf, smooth } from './physics.js';
import { FRONT, GHOST, HORROR_EFFECTS, PALLID, createStill, cuts, entry, force, handRods, heroSize, modelled, onWall, ownerOf } from './horror.js';

// 1. Optical Cognitohazard Blind-Spot (background shows through with subtle shifting shimmer)
export function drawCognitoVoid(r, x, y, w, h, t, opts = {}) {
  const intensity = opts.intensity ?? 1.0;
  if (intensity <= 0.02) return;
  const bgCol = opts.bgColor ?? SLATE[1];
  const lineCol = opts.lineColor ?? SLATE[2];
  const b = r.batch.style({ z: Z.ACTOR - 0.01, occ: 0 });
  b.rect(Math.round(x), Math.round(y), w, h, bgCol);
  const shift = Math.floor(t * 9) % 4;
  for (let row = 0; row < h; row += 4) {
    b.rect(Math.round(x), Math.round(y) + ((row + shift) % h), w, 1, lineCol);
  }
  const shimmer = Math.round((50 + 45 * Math.sin(t * 6.5)) * intensity);
  const be = r.batch.style({ z: Z.ACTOR - 0.02, occ: 0, emis: shimmer });
  be.rect(Math.round(x) - 1, Math.round(y) + 1, 1, h - 2, PAPER[2])
    .rect(Math.round(x) + w, Math.round(y) + 1, 1, h - 2, PAPER[2])
    .rect(Math.round(x) + 2, Math.round(y) + (Math.floor(t * 15) % Math.max(2, h - 2)), Math.max(2, w - 4), 1, PAPER[3]);
}

// 2. Zero-Gravity / Memory-Drift Floating Objects (keepsakes, papers, debris, embers)
export function drawFloatingObjects(r, cx, cy, t, opts = {}) {
  const count = opts.count ?? 14;
  const spreadX = opts.spreadX ?? 160;
  const spreadY = opts.spreadY ?? 84;
  const speed = opts.speed ?? 5.5;
  const colors = opts.colors ?? [BRONZE[3], PAPER[2], GLOW[2], MIST[2]];
  for (let i = 0; i < count; i++) {
    const col = i % Math.max(1, Math.ceil(Math.sqrt(count * 1.5)));
    const row = Math.floor(i / Math.max(1, Math.ceil(Math.sqrt(count * 1.5))));
    const drift = 14 - 14 * Math.cos((t * speed + i * 7.3) * 0.11);   // up and down again: nothing jumps back
    const gx = Math.round(cx - spreadX * 0.5 + (col / Math.max(1, Math.ceil(Math.sqrt(count * 1.5)) - 1)) * spreadX + Math.sin(t * 0.9 + i) * 3);
    const gy = Math.round(cy - row * (spreadY / 3) - drift * 0.45);
    const pulse = 0.5 + 0.4 * Math.sin(t * 1.3 + i * 1.4);
    const b = r.batch.style({ z: Z.WALL - 0.03, occ: 0, emis: Math.round(95 * pulse) });
    const c = colors[i % colors.length];
    if (i % 3 === 0) b.rect(gx - 3, gy - 2, 7, 4, c);
    else if (i % 3 === 1) b.rect(gx - 2, gy - 2, 4, 4, c);
    else b.rect(gx - 1, gy - 3, 2, 6, c).rect(gx - 3, gy - 1, 6, 2, c);
  }
}

// 3. Unnatural Stretching Shadow (reacts to light, stretches impossibly far across floor/wall)
export function drawShadowElongation(r, x, groundY, t, opts = {}) {
  const dir = opts.dir ?? 1;
  const reach = Math.round((opts.baseLen ?? 48) + (opts.extraLen ?? 72) * (0.5 + 0.5 * Math.sin(t * 0.7)));
  const b = r.batch.style({ z: Z.SURFACE - 0.02, occ: 0 });
  for (let i = 0; i < reach; i += 4) {
    const u = i / Math.max(1, reach);
    const h = Math.max(2, Math.round(14 * (1 - u * 0.65)));
    b.rect(Math.round(x + dir * i), groundY - h + 2, 5, h, SLATE[0]);
  }
}

// 4. Signal / Temporal Tear Glitch Bands (radio interference, time-skip, reality seam)
export function drawSignalGlitch(r, x, y, w, h, t, intensity = 0.8) {
  if (intensity <= 0.02) return;
  const slices = Math.max(2, Math.round(6 * intensity));
  const be = r.batch.style({ z: Z.ACTOR - 0.03, occ: 0, emis: Math.round(110 * intensity) });
  for (let i = 0; i < slices; i++) {
    const seed = Math.sin(Math.floor(t * 7) * 2.71 + i * 31.7) * 43758.5453;
    const f = seed - Math.floor(seed);
    if (f < 0.45) continue;
    const sy = Math.round(y + ((f * 97) % 1) * h);
    const sw = Math.round(w * (0.25 + (f * 0.65)));
    const sx = Math.round(x + ((f * 13) % 1) * Math.max(1, w - sw));
    be.rect(sx, sy, sw, 1 + (i % 2), i % 2 === 0 ? RED[3] : PAPER[3]);
  }
}

// 5. Bioluminescent / Organic Pulsing Nodes (deep ocean, caves, fungal/aquarium anomalies)
export function drawBiolumGlow(r, cx, cy, t, opts = {}) {
  const count = opts.count ?? 6;
  const spread = opts.spread ?? 64;
  const color = opts.color ?? [0.22, 0.82, 0.86];
  const hex = opts.hex ?? 0x52b0b0;
  for (let i = 0; i < count; i++) {
    const ang = (i / count) * Math.PI * 2 + t * 0.25;
    const rad = spread * (0.35 + 0.55 * ((i * 37 % 10) / 10));
    const nx = Math.round(cx + Math.cos(ang) * rad);
    const ny = Math.round(cy + Math.sin(ang) * rad * 0.45);
    const pulse = 0.55 + 0.4 * Math.sin(t * 1.6 + i * 1.7);
    r.batch.style({ z: Z.ACTOR - 0.02, occ: 0, emis: Math.round(160 * pulse) })
      .rect(nx - 1, ny - 1, 3, 3, hex);
  }
  r.addLight({
    name: opts.name ?? `biolum_${Math.round(cx)}`,
    x: cx,
    y: cy,
    color,
    intensity: (opts.intensity ?? 1.2) * (0.75 + 0.25 * Math.sin(t * 2.2)),
    radius: opts.radius ?? 160,
    kind: 'point',
    scatter: 0.65,
  });
}

// =====================================================================================================================================
// ANOMALIES v2: what is wrong with a PLACE or a THING. ANOMALY_EFFECTS at the end is these and the figures of horror.js (read its head: `k` says how far an effect
// has come, 0..1, a number, keys [[s, k], …] or a function; nothing flashes, nothing bleeds, nothing announces itself).
//
// ONE wrong thing in a picture that is right otherwise. Give it a depth and an odd place, let people go on with what they do, and let it stay when the shot is over.

const PLAIN = { blend: 'alpha', lit: false, on: null, ramp: null, thin: 0, gain: 1, absorb: 1, onMat: false, air: false, parallax: null };
const air = (/** @type {any} */ r, /** @type {number} */ z, /** @type {any} */ q = {}) => r.fx.style({ ...PLAIN, z, ...q });
const DARK = 0x04060a;
/** the moon high up, and low over the land, where the air takes its blue */
const MOON = Object.freeze([0x26303f, 0x56647a, 0x8a98ac, 0xb8c2cc, 0xdce2e8]), LOW_MOON = Object.freeze([0x55534f, 0x7c766c, 0x9f9786, 0xbdb39c, 0xd6ceb8]);
/** a lump that wanders, -1..1, smooth, the same every time @param {number} u @param {number} s */
const wob = (u, s) => { const i = Math.floor(u), f = smooth(u - i); return (hash2(i, s, 11) * (1 - f) + hash2(i + 1, s, 11) * f) * 2 - 1; };
const mod = (/** @type {number} */ a, /** @type {number} */ b) => ((a % b) + b) % b;

/** a picture drawn for a hero of 62 px, painted again k times as large: its lines stay lines @param {number} k @param {(A: any) => void} f @returns {(A: any) => void} */
const sized = (k, f) => (A) => {
  const r = (/** @type {number} */ v) => Math.round(v * k), grow = (/** @type {any} */ g) => g;
  /** @type {any} */ const S = { rect: (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {number} */ c) => (A.rect(r(x), r(y), Math.max(1, w < 3 ? r(w) : r(x + w) - r(x)), Math.max(1, h < 3 ? (h === 1 ? 1 : r(h)) : r(y + h) - r(y)), c), S), px: (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ c) => (A.rect(r(x), r(y), Math.max(1, r(1)), Math.max(1, r(1)), c), S), mass: (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {any} */ R, /** @type {any} */ t, /** @type {any} */ q) => (A.mass(r(x), r(y), r(x + w) - r(x), r(y + h) - r(y), R, t, q), S), disc: (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ a, /** @type {number} */ b, /** @type {any} */ R, /** @type {any} */ t, /** @type {any} */ q) => (A.disc(x * k, y * k, a * k, b * k, R, t, q), S), poly: (/** @type {number[][]} */ P, /** @type {any} */ R, /** @type {any} */ t, /** @type {any} */ q) => (A.poly(P.map(([x, y]) => [x * k, y * k]), R, t, q), S), line: (/** @type {number} */ a, /** @type {number} */ b, /** @type {number} */ c, /** @type {number} */ d, /** @type {number} */ w, /** @type {number} */ e) => (A.line(a * k, b * k, c * k, d * k, w > 1 ? Math.round(w * k) : 1, e), S) }; void grow; f(S);
};

// ================================================================================================================ things that reach
/** HAIR comes out of where no head is: a vent, a crack, the corner of a ceiling. It hangs, feels about, and its longest strands find the floor. x, y: where from · w: px · len: px at last */
const hair = entry((ctx, o) => {
  const L = laneOf(ctx, { silhouette: false, ...o, depth: o.depth ?? 2.8 }), K = force(o, { rise: 16 }), m = L.scale * heroSize(ctx) / 62, w = (o.w ?? 46) * m, n = o.n ?? Math.round(w * 1.1), len = (o.len ?? 96) * m, s = o.seed;
  const H = Array.from({ length: n }, (_, i) => { const u = (i + hash1(i, s)) / n - 0.5; return { u, l: (0.25 + 0.75 * hash1(i >> 2, s + 1) ** 1.3) * (1 - 1.1 * u * u) * (0.85 + 0.3 * hash1(i, s + 2)), lock: i >> 2, c: hash1(i, s + 3) > 0.82 ? 2 : hash1(i, s + 3) > 0.45 ? 1 : 0, in: (hash1(i >> 2, s + 4) - 0.5) * 0.9 }; });
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const k = K(t); if (k <= 0.01) return; const p = L.at(o.x ?? 240, o.y ?? L.ground - 118, shot, r), floor = L.at(o.x ?? 240, L.ground, shot, r).y, b = r.batch.style({ z: L.z + 0.001, occ: 0, emis: 0 }), edge = (/** @type {number} */ x) => Math.round(wob(x * 0.16, s + 7) * 4 * m + wob(x * 0.5, s + 8) * 1.5), cw = w * (0.62 + 0.2 * k);
    // the crack it comes from: uneven, thin at both ends
    for (let x = -cw; x < cw; x += 1) { const u = Math.abs(x / cw), e = Math.max(1, Math.round((1 - u ** 1.5) * (2.5 + 2 * hash1(Math.round(x) >> 2, s)) * m)); b.rect(Math.round(p.x + x), p.y + edge(x) - (e >> 1), 1, e, GHOST[0]); } b.style({ z: L.z, occ: 0, emis: 0 });
    for (const h of H) {
      const n2 = h.l * len * smooth(k * 1.35 - 0.35 * hash1(h.lock, 5)), x0 = p.x + h.u * w * 0.95, y0 = p.y + edge(h.u * w * 0.95); let px = x0, py = y0; if (n2 < 2) continue;
      for (let y = 0; y < n2; y += 4) { const v = y / len, feel = Math.sin(t * 0.55 + h.lock * 1.7 - v * 3.1) * 7 * v * v * m + Math.sin(t * 0.21 + h.lock) * 4 * v * m, to = ((h.lock * 4 + 2) / n - 0.5) * w * 0.95, x = p.x + h.u * w * 0.95 + (to - h.u * w * 0.95) * Math.min(1, v * 1.5) * 0.9 - to * 0.3 * v + h.in * 12 * v * m + feel, Y = Math.min(floor, y0 + Math.min(n2, y + 4)), lie = y0 + y + 4 - floor, X = lie > 0 ? px + (h.in > 0 ? 3 : -3) : x; b.line(px, py, X, lie > 0 ? floor - (h.lock & 1) : Y, 1, GHOST[y > n2 - 6 ? Math.min(2, h.c + 1) : h.c]); px = X; py = Y; }
    }
  } };
}, { high: 110 });

/** STRINGS go up out of the picture from the wrists and the head of somebody (of), or from things (points: [[x, y], …]). They are slack; at k 1 they are taut. */
const strings = entry((ctx, o) => {
  const L = laneOf(ctx, { silhouette: false, ...o, scale: 1 }), K = force(o, { rise: 8 }), own = ownerOf(ctx, o), H = heroSize(ctx) * (o.scale ?? 1), P = o.points ?? [[-0.16, 0.5], [-0.02, 1.02], [0.15, 0.46], [0.07, 0.76]].map(([a, b]) => [a * H, -b * H]), rel = !o.points, c = o.color ?? 0x8f9aa0;
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const k = K(t); if (k <= 0) return; const top = (shot?.camY ?? r.camera?.y ?? 0) - 6, x0 = rel ? own(t) : 0, y0 = rel ? L.ground : 0; air(r, L.z - 0.004);
    P.forEach(([a, b], /** @type {number} */ i) => {
      const p = L.at(x0 + a, y0 + b, shot, r), slack = (1 - smooth(k)) * 15 + 1.2, off = (hash1(i, o.seed) - 0.5) * 26; let px = p.x, py = p.y; const n = Math.max(6, Math.round((p.y - top) / 7));
      for (let j = 1; j <= n; j++) { const u = j / n, x = p.x + off * u + Math.sin(u * Math.PI) * slack * (i & 1 ? 1 : -1) + Math.sin(t * 0.9 + i * 2 + u * 4) * 1.1 * Math.sin(u * Math.PI), y = p.y + (top - p.y) * u, a = (0.16 + 0.3 * k) * (0.55 + 0.45 * hash2(j, i, 4)); r.fx.line(Math.round(px), Math.round(py), Math.round(x), Math.round(y), 1, c, a); px = x; py = y; }
    });
  } };
}, { high: 10 });

// ================================================================================================================ things that hang
/** what floats: small pictures of things of use @type {Record<string, [number, number, (A: any) => void]>} */
const THINGS = {
  cup: [9, 7, (A) => A.mass(0, 0, 6, 7, PAPER, (/** @type {number} */ u) => 3.6 - 2.6 * u, { grain: 0.2 }).rect(0, 0, 6, 1, PAPER[4]).rect(1, 1, 4, 1, TIMBER[1]).rect(6, 2, 2, 1, PAPER[2]).rect(7, 2, 1, 3, PAPER[2]).rect(6, 4, 2, 1, PAPER[1])],
  spoon: [13, 4, (A) => A.rect(0, 1, 9, 1, SLATE[5]).rect(0, 2, 9, 1, SLATE[3]).rect(9, 0, 4, 3, SLATE[4]).rect(10, 1, 2, 1, SLATE[2]).rect(9, 0, 3, 1, SLATE[6])],
  book: [15, 10, (A) => A.poly([[0, 3], [7, 1], [7, 9], [0, 10]], PAPER, 3.1, { grain: 0.3 }).poly([[7, 1], [15, 2], [15, 9], [7, 9]], PAPER, 2.3, { grain: 0.3 }).line(7, 1, 7, 9, 1, PAPER[0]).rect(0, 9, 15, 1, TIMBER[2]).line(2, 5, 5, 4, 1, PAPER[1]).line(9, 5, 13, 5, 1, PAPER[1]).line(2, 7, 5, 6, 1, PAPER[1])],
  shoe: [14, 8, (A) => A.poly([[0, 0], [5, 0], [7, 4], [13, 5], [14, 7], [0, 7]], TIMBER, 2.2, { grain: 0.4 }).rect(0, 7, 14, 1, TIMBER[0]).rect(0, 0, 5, 1, TIMBER[0]).px(7, 4, TIMBER[4]).px(8, 4, PAPER[2])],
  key: [11, 5, (A) => A.disc(2.5, 2.5, 2.5, 2.5, BRONZE, 4, { grain: 0.3 }).px(2, 2, GHOST[0]).rect(5, 2, 6, 1, BRONZE[4]).rect(9, 3, 1, 2, BRONZE[3]).rect(7, 3, 1, 1, BRONZE[3])],
  lamp: [12, 14, (A) => A.poly([[3, 0], [9, 0], [12, 7], [0, 7]], PAPER, 2.6, { grain: 0.4 }).rect(0, 6, 12, 1, PAPER[1]).rect(5, 7, 2, 5, BRONZE[3]).rect(3, 12, 6, 2, BRONZE[2]).rect(3, 12, 6, 1, BRONZE[4])],
  chair: [20, 30, (A) => A.rect(1, 0, 2, 30, TIMBER[3]).rect(1, 0, 1, 30, TIMBER[4]).rect(14, 15, 2, 15, TIMBER[2]).rect(0, 14, 18, 3, TIMBER[4]).rect(0, 16, 18, 1, TIMBER[1]).rect(5, 17, 2, 11, TIMBER[1]).rect(3, 3, 3, 1, TIMBER[2]).rect(3, 8, 3, 1, TIMBER[2]).rect(3, 23, 11, 1, TIMBER[2])],
};
/** FLOATERS hang over the floor as if it were nothing: a chair, a cup, a shoe. Each has its shadow under it, each turns so slowly that one sees it only later. things: names · h: px */
const floaters = entry((ctx, o) => {
  const K = force(o, { rise: 9 }), names = o.things ?? ['chair', 'cup', 'book', 'shoe', 'spoon', 'key', 'lamp'], s = o.seed, w = o.w ?? 170, h = o.h ?? 62, D = o.depth ?? 1.6, sz = heroSize(ctx) / 62;
  const T = names.map((/** @type {string} */ name, /** @type {number} */ i) => { const P = THINGS[name]; if (!P) throw new Error(`floaters: no thing "${name}" (have: ${Object.keys(THINGS).join(' ')})`); const L = laneOf(ctx, { silhouette: false, ...o, scale: o.scale ?? 1, depth: D + (hash1(i, s) - 0.5) * 2.2 }), q = L.scale * sz; const big = name === 'chair'; return { A: createArt(P[0] * q + 1, P[1] * q + 1, (P[0] * q) / 2, (P[1] * q) / 2, sized(q, P[2]), i + 3), L, x: ((i + 0.5) / names.length - 0.5 + (hash1(i, s + 1) - 0.5) * 0.16) * w, up: big ? h * 0.42 : h * (0.3 + 0.95 * hash1(i, s + 2)), rest: P[1] / 2, a: (hash1(i, s + 3) - 0.5) * 0.9, w: P[0], at: hash1(i, s + 4) * 0.5 }; });
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const k = K(t); T.forEach((/** @type {any} */ q, /** @type {number} */ i) => {
      const u = smooth((k - q.at) / 0.5), up = q.rest + u * (q.up + Math.sin(t * 0.5 + i * 1.9) * 2.2), x = (o.x ?? 240) + q.x, p = q.L.at(x, q.L.ground - up, shot, r), f = q.L.at(x, q.L.ground, shot, r), sw = Math.round(q.w * q.L.scale * sz * (0.5 - 0.12 * u));
      air(r, q.L.z - 0.002); for (const [e, a] of [[1, 0.5], [0.6, 0.55]]) { const a2 = a * (0.62 - 0.3 * u); r.fx.rect(Math.round(f.x - sw * e), f.y - 1, Math.round(sw * 2 * e), 2, DARK, a2); }
      q.A.draw(r, p.x, p.y, { a: u * (q.a + 0.25 * Math.sin(t * 0.13 + i)), steps: 48, z: q.L.z, occ: 20, dye: q.L.dye, lift: 16 });
    });
  } };
}, { high: 62, ramps: [TIMBER, PAPER, BRONZE, SLATE] });

/** RAIN THAT HANGS: every drop where it is, a little longer than round, and where it met the ground its splash still stands; from k 0.6 on they begin to go up. n · w, h: px round x, y */
const stillRain = entry((ctx, o) => {
  const K = force(o, { rise: 8 }), n = o.n ?? 250, s = o.seed, h = o.h ?? 205, g0 = ctx.ground ?? 216;
  const D = Array.from({ length: n }, (_, i) => { const d = -1.8 + 12 * hash1(i, s) ** 1.3; return { L: laneOf(ctx, { depth: d, silhouette: false }), u: hash1(i, s + 1), v: hash1(i, s + 2), near: d < 0.6 ? 2 : d < 4.5 ? 1 : 0, q: hash1(i, s + 3), sp: 0.5 + hash1(i, s + 4) }; });
  const C = Array.from({ length: Math.round(n * 0.16) }, (_, i) => { const d = -1.4 + 7 * hash1(i, s + 5) ** 1.2; return { L: laneOf(ctx, { depth: d, silhouette: false }), u: hash1(i, s + 6), q: hash1(i, s + 7), m: d < 0.8 ? 2 : 1 }; });
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const k = K(t); if (k <= 0) return; const cx = Math.round(shot?.camX ?? r.camera?.x ?? 0), W = ctx.W ?? 480, rise = Math.max(0, k - 0.6) / 0.4, fx = r.fx, place = (/** @type {any} */ q) => (o.w ? (o.x ?? 240) + (q.u - 0.5) * o.w : cx + mod(q.u * 560 - cx * q.L.par, 560) - 40);
    for (const q of D) { if (q.q > k * 1.6) continue; const x = place(q), climbed = mod(q.v * h + (rise > 0 ? rise * rise * 14 * q.sp * Math.max(0, t - (o.t0 ?? 0)) * 0.4 : 0), h), y = g0 - 4 - climbed + Math.round(Math.sin(t * 0.4 + q.u * 30) * 0.6); if (climbed < 5 || climbed > h - 5 || x < cx - 4 || x > cx + W + 4) continue;   // (it is gone before it starts again below)
      const X = Math.round(x), Y = Math.round(y), a = [0.3, 0.5, 0.72][q.near]; air(r, q.L.z); fx.rect(X, Y, 1, 2 + q.near, RAIN[q.near], a); fx.rect(X, Y + 2 + q.near, 1, 1, RAIN[Math.min(3, q.near + 1)], a); if (q.near === 2) { fx.rect(X - 1, Y + 3, 1, 2, RAIN[1], 0.5); fx.rect(X + 1, Y + 3, 1, 2, RAIN[3], 0.6); fx.rect(X, Y + 5, 1, 1, RAIN[2], 0.5); } }
    // crowns of splashes, each at its own moment of falling apart
    for (const q of C) { if (q.q > k * 1.5) continue; const x = place(q); if (x < cx - 8 || x > cx + W + 8) continue; const y = q.L.at(x, g0, shot, r).y, X = Math.round(x), m = q.m, w = m + 1 + Math.round(q.q * m); air(r, q.L.z - 0.002); fx.rect(X - w, y, w * 2 + 1, 1, RAIN[1], 0.45); for (const d of [-1, 1]) { const up = 1 + Math.round(m * (0.6 + q.q)); fx.rect(X + d * w, y - up, 1, up, RAIN[2], 0.55); if (m > 1) fx.rect(X + d * (w + 1), y - up - 2, 1, 1, RAIN[3], 0.6); } if (q.q > 0.4) fx.rect(X, y - m - 3, 1, 1, RAIN[2], 0.6); }
  } };
}, { high: 190, ramps: [RAIN] });

/** BREATH in cold air, and nobody there. A small cloud, every four seconds or so, at the height of a mouth; at k 1 it comes from nearer. dir · y */
const coldBreath = entry((ctx, o) => {
  const K = force(o, { rise: 4 }), d0 = o.depth ?? 2.4, N = 4, Ls = Array.from({ length: N }, (_, i) => laneOf(ctx, { silhouette: false, depth: d0 + ((o.to ?? 0.6) - d0) * (i / (N - 1)) })), T = o.every ?? 4.1, d = o.dir ?? 1, s = o.seed, up = heroSize(ctx) * 0.88;
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const s0 = Math.max(0, t - (o.t0 ?? 0)); for (let c = Math.floor(s0 / T); c >= Math.max(0, Math.floor(s0 / T) - 1); c--) {
      const at = (c + 0.25 * hash1(c, s)) * T, a = s0 - at; if (a < 0 || a > 3.4) continue; const k = K(at + (o.t0 ?? 0) + 0.01); if (k <= 0) continue; const L = Ls[Math.round(k * (N - 1))], p = L.at(o.x ?? 240, o.y ?? L.ground - up, shot, r), m = L.scale * heroSize(ctx) / 62, out = 1 - Math.exp(-a * 1.3); air(r, L.z - 0.002);
      for (let i = 0; i < 9; i++) { const q = hash2(i, c, s), x = p.x + d * out * (6 + 19 * q) * m, y = p.y + (1.5 - 7 * hash2(i, c, s + 1)) * out * m - a * 2.2, R = (1.4 + 4.2 * out * (0.4 + 0.6 * hash2(i, c, s + 2))) * m, al = 0.42 * smooth(a * 3 - q) * (1 - smooth((a - 0.9) / 2.4)) * Math.min(1, k * 3 + 0.3); if (al < 0.01) continue; for (let j = -Math.round(R * 0.7); j <= R * 0.7; j++) { const e = Math.round(R * Math.sqrt(Math.max(0, 1 - (j / (R * 0.75)) ** 2))); if (e > 0) r.fx.rect(Math.round(x) - e, Math.round(y) + j, e * 2, 1, 0xa9b6c4, al); } }
    }
  } };
}, { high: 62 });

// ================================================================================================================ things that are elsewhere
/** a chair, a doll, a wheelchair from three sides, as somebody would leave it @type {Record<string, [number, number, ((A: any) => void)[]]>} */
const LEFT = {
  chair: [24, 36, [
    (A) => { for (const x of [4, 17]) A.rect(x, 0, 2, 36, TIMBER[3]).rect(x, 0, 1, 36, TIMBER[4]); for (const y of [2, 7, 12]) A.rect(6, y, 11, 2, TIMBER[3]).rect(6, y, 11, 1, TIMBER[4]); A.rect(3, 18, 17, 3, TIMBER[4]).rect(3, 20, 17, 1, TIMBER[1]).rect(5, 27, 13, 1, TIMBER[2]); },
    (A) => { A.rect(3, 0, 2, 36, TIMBER[3]).rect(3, 0, 1, 36, TIMBER[4]).rect(18, 19, 2, 17, TIMBER[2]).rect(3, 17, 18, 3, TIMBER[4]).rect(3, 19, 18, 1, TIMBER[1]).rect(5, 27, 13, 1, TIMBER[2]).rect(7, 20, 1, 13, TIMBER[1]); },
    (A) => { A.rect(3, 3, 2, 32, TIMBER[2]).rect(13, 0, 2, 33, TIMBER[3]).rect(13, 0, 1, 33, TIMBER[4]); for (const y of [3, 8, 13]) A.line(5, y + 2, 13, y, 2, TIMBER[3]); A.poly([[3, 20], [14, 17], [22, 20], [11, 23]], TIMBER, 3.6, { grain: 0.4 }).line(11, 23, 22, 20, 1, TIMBER[1]).rect(10, 23, 2, 13, TIMBER[3]).rect(20, 21, 2, 12, TIMBER[2]); }]],
  doll: [14, 20, [
    (A) => { A.disc(7, 5, 4, 4.5, PAPER, 3.1, { grain: 0.3 }).rect(3, 1, 8, 2, TIMBER[1]).rect(3, 2, 1, 5, TIMBER[1]).rect(10, 2, 1, 4, TIMBER[1]).px(5, 5, GHOST[0]).px(8, 5, GHOST[0]).rect(6, 7, 2, 1, RED[1]).poly([[4, 9], [10, 9], [13, 16], [1, 16]], SET_RAMPS.CLOTH, 3, { grain: 0.5 }).rect(1, 16, 5, 3, PAPER[2]).rect(8, 17, 5, 3, PAPER[3]).rect(1, 18, 3, 2, TIMBER[0]).rect(10, 18, 3, 2, TIMBER[0]); },
    (A) => { A.disc(7, 5, 4, 4.5, TIMBER, 1.3, { grain: 0.5 }).rect(9, 4, 2, 4, PAPER[3]).px(10, 5, GHOST[0]).poly([[4, 9], [9, 9], [12, 16], [2, 16]], SET_RAMPS.CLOTH, 2.5, { grain: 0.5 }).rect(6, 16, 8, 3, PAPER[3]).rect(12, 15, 2, 4, TIMBER[0]); },
    (A) => { A.disc(7, 5, 4, 4.5, TIMBER, 1.4, { grain: 0.6 }).poly([[4, 9], [10, 9], [13, 17], [1, 17]], SET_RAMPS.CLOTH, 2.2, { grain: 0.5 }).rect(6, 9, 2, 3, PAPER[3]).rect(2, 17, 10, 2, GHOST[2]); }]],
  wheelchair: [30, 36, [
    (A) => { ring(A, 12, 25, 10.5, SLATE, 4); ring(A, 25, 32, 3.5, SLATE, 3); A.rect(4, 3, 2, 20, SLATE[4]).rect(0, 3, 5, 2, SLATE[2]).mass(5, 5, 3, 15, SET_RAMPS.NAVY, 2.6, { grain: 0.5 }).mass(5, 18, 16, 4, SET_RAMPS.NAVY, 3, { grain: 0.5 }).rect(7, 12, 14, 2, SLATE[5]).line(21, 21, 25, 31, 1, SLATE[4]).rect(24, 33, 6, 1, SLATE[5]); },
    (A) => { for (const x of [3, 24]) A.rect(x, 14, 3, 22, SLATE[2]).rect(x, 14, 1, 22, SLATE[4]); A.mass(7, 4, 16, 15, SET_RAMPS.NAVY, 2.7, { grain: 0.6 }).mass(6, 18, 18, 5, SET_RAMPS.NAVY, 3.5, { grain: 0.4 }).rect(6, 23, 18, 1, SLATE[1]).rect(5, 12, 2, 9, SLATE[5]).rect(23, 12, 2, 9, SLATE[5]).rect(8, 32, 6, 2, SLATE[4]).rect(16, 32, 6, 2, SLATE[4]).rect(10, 23, 1, 9, SLATE[3]).rect(19, 23, 1, 9, SLATE[3]); },
    (A) => { ring(A, 17, 25, 10.5, SLATE, 4); ring(A, 4, 32, 3.5, SLATE, 3); A.rect(24, 3, 2, 20, SLATE[4]).rect(25, 3, 5, 2, SLATE[2]).mass(22, 5, 3, 15, SET_RAMPS.NAVY, 2.6, { grain: 0.5 }).mass(9, 18, 16, 4, SET_RAMPS.NAVY, 3, { grain: 0.5 }).rect(9, 12, 14, 2, SLATE[5]).line(9, 21, 5, 31, 1, SLATE[4]).rect(0, 33, 6, 1, SLATE[5]); }]],
};
/** a wheel with its spokes @param {any} A @param {number} x @param {number} y @param {number} R @param {ArrayLike<number>} ramp @param {number} c */
function ring(A, x, y, R, ramp, c) { for (let i = 0; i < 4; i++) { const a = (i / 4) * Math.PI + 0.3; A.line(x - Math.cos(a) * R * 0.9, y - Math.sin(a) * R * 0.9, x + Math.cos(a) * R * 0.9, y + Math.sin(a) * R * 0.9, 1, ramp[2]); } for (let i = 0; i < 72; i++) { const a = (i / 72) * Math.PI * 2; A.px(x + Math.cos(a) * R, y + Math.sin(a) * R, ramp[c - (Math.sin(a) > 0.3 ? 2 : 0)]); if (R > 5) A.px(x + Math.cos(a) * (R - 1), y + Math.sin(a) * (R - 1), ramp[1]); } A.disc(x, y, 1.5, 1.5, ramp, 4, { grain: 0 }); }
/**
 * NOT WHERE IT WAS. A chair (doll, wheelchair) stands there. After a cut it stands a little nearer to the mark `of` and has turned. Nobody sees it go: the floor has a fresh scrape.
 * what · by: px it may come in all (90)
 */
const notWhereItWas = entry((ctx, o) => {
  const L = laneOf(ctx, { silhouette: false, ...o, depth: o.depth ?? 1.4 }), K = force(o, { rise: 0 }), C = cuts(o), P = LEFT[o.what ?? 'chair']; if (!P) throw new Error(`notWhereItWas: no "${o.what}" (have: ${Object.keys(LEFT).join(' ')})`);
  const m = L.scale * heroSize(ctx) / 62, A = P[2].map((f, i) => createArt(P[0] * m + 1, P[1] * m, (P[0] * m) / 2, P[1] * m, sized(m, f), i + 2)), own = ownerOf(ctx, { ...o, x: o.toX ?? (o.x ?? 240) + 90 }), n = o.stages ?? 4, s = o.seed, by = o.by ?? 90;
  return { reset: C.reset, update(/** @type {number} */ _, /** @type {number} */ __, /** @type {any} */ shot) { C.tick(shot); },
    draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
      const k = K(t); if (k <= 0 || C.gone(t)) return; const x0 = o.x ?? 240, d = Math.sign(own(t) - x0) || 1, i = Math.min(C.at(t), Math.round(k * n)), at = (/** @type {number} */ j) => x0 + d * by * (j / n) ** 1.3, x = at(i), p = L.at(x, o.y ?? L.ground, shot, r), view = i === 0 ? o.view ?? 0 : i >= n - 1 ? 1 : 1 + Math.floor(hash2(i, s, 4) * 2);
      if (i) { const q = L.at(at(i - 1), o.y ?? L.ground, shot, r); air(r, L.z - 0.002); for (const e of [-7, 6]) { let X = Math.min(p.x, q.x) + e; const E = Math.max(p.x, q.x) + e; while (X < E) { const l = 3 + Math.floor(hash1(X, e + 9) * 8); r.fx.rect(X, p.y - (e > 0 ? 0 : 3), Math.min(l, E - X), 1, 0xa8a090, 0.2); X += l + Math.floor(hash1(X, e) * 5); } } }
      air(r, L.z - 0.002); r.fx.rect(p.x - Math.round(P[0] * m * 0.5), p.y, Math.round(P[0] * m), 2, DARK, 0.5); A[view].draw(r, p.x, p.y, { dir: d, z: L.z, occ: 60, dye: L.dye });
    } };
}, { high: 36, ramps: [TIMBER, PAPER, RED, SLATE, SET_RAMPS.CLOTH, SET_RAMPS.NAVY] });

/** THE DOOR IS FARTHER AWAY. An opening in the wall, a passage behind it, a lit door at its end. Every step (cut, or k) puts the end farther off. w, h: px of the opening */
const fartherDoor = entry((ctx, o) => {
  const L = onWall(ctx, o), K = force(o, { rise: 20 }), C = cuts(o), m = L.scale * heroSize(ctx) / 62, w = Math.round((o.w ?? 48) * m), h = Math.round((o.h ?? 84) * m), n = o.stages ?? 8, far = o.far ?? 11, W = o.ramp ?? SET_RAMPS.GREEN ?? SLATE;
  const pics = /** @type {any[]} */ ([]), pic = (/** @type {number} */ i) => (pics[i] ??= createArt(w + 8, h + 4, (w >> 1) + 4, h + 4, (A) => {
    const depth = 0.7 + far * (i / (n - 1)) ** 1.5, e = 1 / (1 + depth), cx = 4 + w * 0.5, cy = 4 + h * 0.46;
    A.mass(0, 0, w + 8, h + 4, TIMBER, 2.6, { grain: 0.6, cell: [2, 6] }); A.rect(3, 3, w + 2, h + 1, TIMBER[0]);
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
      // how deep the wall, the floor or the ceiling is seen there
      const dx = (x + 0.5 - w * 0.5) / (w * 0.5), dy = y < h * 0.46 ? (h * 0.46 - y) / (h * 0.46) : (y - h * 0.46) / (h * 0.54), q = Math.max(Math.abs(dx), dy); if (q <= e) continue; const z = 1 / q - 1, side = Math.abs(dx) >= dy, bulb = Math.max(0, 1 - Math.abs(mod(z, 2.6) - 1.3) / 0.9), lit = 1.9 - z * 0.12 + bulb * 0.9 * Math.exp(-z * 0.12);
      let c; if (side) { const v = y / h, hi = dy / q; c = (y > h * 0.46 && hi > 0.12 ? W : PAPER)[clamp(Math.floor(lit * (hi > 0.12 && y > h * 0.46 ? 1.05 : 0.72) + bayer(x, y) * 0.9 - (Math.floor(z * 1.4) !== Math.floor((z + 0.06) * 1.4) ? 0.8 : 0)), 0, 4)]; void v; } else if (y > h * 0.46) c = STONE[clamp(Math.floor(lit * 1.1 + bayer(x, y) * 0.9 - ((Math.floor(z * 2.2) + Math.floor((dx / q + 1) * 2)) & 1 ? 0.7 : 0)), 0, 5)]; else c = bulb > 0.75 && Math.abs(dx / q) < 0.22 ? GLOW[z < 4 ? 3 : 2] : SLATE[clamp(Math.floor(lit * 0.7 + bayer(x, y)), 0, 3)];
      A.glow(Math.round(clamp(30 * lit - 10, 0, 60))).px(4 + x, 4 + y, c);
    }
    // the end: a door, its pane lit
    const ew = Math.max(2, w * e), eh = Math.max(3, h * e), ex = cx - ew / 2, ey = cy - h * 0.46 * e; A.glow(6).rect(ex, ey, ew, eh, STONE[1]); const dw = Math.max(2, ew * 0.56), dh = Math.max(2, eh * 0.8); A.glow(20).rect(cx - dw / 2, ey + eh - dh, dw, dh, RED[1]).glow(150).rect(cx - dw * 0.28, ey + eh - dh * 0.86, Math.max(1, dw * 0.56), Math.max(1, dh * 0.3), GLOW[3]).glow(0);
  }, 3));
  return { reset: C.reset, update(/** @type {number} */ _, /** @type {number} */ __, /** @type {any} */ shot) { C.tick(shot); },
    draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { const k = K(t), i = clamp(o.cuts ? Math.min(C.at(t), n - 1) : Math.round(k * (n - 1)), 0, n - 1), p = L.at(o.x ?? 240, o.y ?? L.ground, shot, r); pic(i).draw(r, p.x, p.y, { z: L.z }); } };
}, { high: 88, ramps: [TIMBER, STONE, PAPER, RED, SLATE, SET_RAMPS.GREEN] });

// ================================================================================================================ the picture itself
/** THE PICTURE TEARS as on tape: a band of slipped rows creeps up, the head of the tape grinds at the foot of the frame, a few dropouts. Over the whole picture; give no x. k: how bad · hits: [s, …] seconds since t0 at which it comes apart in slices for 0.17 s (then cut, or go to black) */
const signalTear = entry((ctx, o) => {
  const K = force(o, { k: 0.6, rise: 2 }), s = o.seed, T = o.every ?? 7;
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const k = K(t); if (k <= 0) return; const cx = Math.round(shot?.camX ?? r.camera?.x ?? 0), cy = Math.round(shot?.camY ?? r.camera?.y ?? 0), W = ctx.W ?? 480, H = ctx.H ?? 270, f = Math.floor(t * 12), c = Math.floor(t / T), u = t / T - c, y = cy + Math.round(H * (1.1 - 1.25 * u)), h = 9 + Math.round(10 * k);
    air(r, 0.01); const on = smooth(k * 3);
    // the band: a light edge, a dark one, crumbs of white between them
    r.fx.rect(cx, y, W, h, 0x9fb0b6, 0.07 * on).rect(cx, y + h, W, 2, DARK, 0.3 * on); for (let i = 0; i < 16 + 30 * k; i++) { const q = hash2(i, f >> 1, s), X = cx + Math.floor(hash2(i, f >> 1, s + 1) * W), l = 2 + Math.floor(q * q * 46); r.fx.rect(X, y + Math.floor(hash2(i, f >> 1, s + 2) * h), l, 1, q > 0.3 ? 0xc9d2d2 : DARK, (0.12 + 0.3 * hash2(i, f, 3)) * on); }
    for (let j = 0; j < 7; j++) { const q = hash2(j, f, s + 5); r.fx.rect(cx + Math.floor(q * W * 0.7), cy + H - 7 + j, Math.floor((0.1 + 0.5 * hash2(j, f, s + 6)) * W), 1, j & 1 ? DARK : 0xaab6b8, 0.28 * on); }
    r.lens('heat', cx + W / 2, y + h / 2, W / 2, h * 0.9, 2 + 8 * k, t * 0.33, { edge: 0.2, cell: 300, up: 0, seed: s }); r.lens('heat', cx + W / 2, cy + H - 4, W / 2, 6, 2 + 7 * k, t * 0.5, { edge: 0.1, cell: 400, up: 0 });
    // a hit: the picture comes apart in uneven slices for a sixth of a second, once, and is whole again
    const age = (o.hits ?? []).map((/** @type {number} */ q) => t - (o.t0 ?? 0) - q).find((/** @type {number} */ q) => q >= 0 && q < 0.17); if (age !== undefined) { let Y = cy + 8; for (let i = 0; i < 5 && Y < cy + H; i++) { const hh = 18 + Math.round(64 * hash2(i, c, s + 20)); r.lens('heat', cx + W / 2, Y + hh / 2, W / 2, hh / 2, 12 + 26 * hash2(i, c, s + 21), hash2(i, c, s + 22), { edge: 0, cell: 960, up: 0, seed: s + i }); r.fx.rect(cx, Y + hh, W, 1, DARK, 0.7); Y += hh + 2; } }
    // now and then a dropout: one line, short
    for (let i = 0; i < 3; i++) { const e = Math.floor(t * 1.7 + i * 0.37), q = hash2(e, i, s + 8); if (q < 0.45 * k) r.fx.rect(cx + Math.floor(hash2(e, i, s + 9) * W), cy + Math.floor(hash2(e, i, s + 10) * H), 20 + Math.floor(q * 190), 1, 0xd2d8d6, 0.35); }
  } };
}, { high: 20 });

/** LIGHT GOES ROUND something that is not there: the picture bends about an upright place and turns, slow as a breath. rx, ry: px · k: how far */
const bentLight = entry((ctx, o) => {
  const L = laneOf(ctx, { silhouette: false, ...o, depth: o.depth ?? 1.5 }), K = force(o, { rise: 10 }), rx = (o.rx ?? 30) * L.scale, ry = (o.ry ?? 50) * L.scale;
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { const k = K(t); if (k <= 0) return; const p = L.at(o.x ?? 240, o.y ?? L.ground - heroSize(ctx) * 0.62, shot, r), b = 1 + 0.12 * Math.sin(t * 0.8); r.lens('swirl', p.x, p.y, rx * b, ry * b, 4 * k, 0, { z: L.z, edge: 0.95 }); r.lens('disc', p.x, p.y, rx * 0.66, ry * 0.7, -5 * k * b, 0, { z: L.z, edge: 0.5 });
    air(r, L.z); const n = 26; for (let i = 0; i < n; i++) { const a = (i / n) * Math.PI * 2 + t * 0.09, q = 0.5 + 0.5 * Math.sin(i * 2.4 + t * 0.6); if (q < 0.45) continue; r.fx.rect(Math.round(p.x + Math.cos(a) * rx * 0.72), Math.round(p.y + Math.sin(a) * ry * 0.76), 1, 2, 0xb8c6ce, 0.28 * k * q); } } };
}, { high: 62 });

/** A BLIND SPOT the shape of somebody: where he stands the wall behind is shown again, a hand's breadth off, a shade darker, and does not fit. Under it lies a shadow that has no feet. by: px */
const blindSpot = entry((ctx, o) => {
  const L = laneOf(ctx, { silhouette: false, ...o, scale: 1, depth: o.depth ?? 1.2 }), K = force(o, { rise: 9 }), B = createStill({ role: o.role, size: heroSize(ctx) * L.lane * (o.scale ?? 1) * 1.06 }).dots({ heading: o.heading ?? FRONT }), own = ownerOf(ctx, o), s = o.seed, dark = (/** @type {number} */ c, /** @type {number} */ q) => (Math.round((c >> 16) * q) << 16) | (Math.round(((c >> 8) & 255) * q) << 8) | Math.round((c & 255) * q);
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const k = K(t); if (k <= 0) return; const p = L.at(own(t), o.y ?? L.ground, shot, r), l = ctx.layer?.('space') ?? null, W = l?.width ?? 0, by = Math.round((o.by ?? 24) * smooth(k * 1.2)), up = Math.round(9 * k), cx = Math.round(shot?.camX ?? r.camera?.x ?? 0), cy = Math.round(shot?.camY ?? r.camera?.y ?? 0), b = r.batch, tone = 1 - 0.22 * k; let last = -1;
    air(r, L.z + 0.002); for (const [e, a] of [[0.3, 0.25], [0.2, 0.35]]) for (let j = -1; j <= 1; j++) r.fx.rect(Math.round(p.x - B.h * e * (j ? 0.8 : 1)), p.y + j, Math.round(B.h * e * (j ? 1.6 : 2)), 1, DARK, a * k);
    for (let v = 0; v < B.h; v++) {
      const Y = p.y + B.y + v, slip = by + Math.round(wob(v * 0.11 + t * 0.35, s) * 3 * k); let run = -1, from = 0, em = 0;
      for (let u = 0; u <= B.w; u++) {
        let c = -1, e = 0; const X = p.x + B.x + u; if (u < B.w && B.C[v * B.w + u] >= 0) { const inside = u > 0 && u < B.w - 1 && B.C[v * B.w + u - 1] >= 0 && B.C[v * B.w + u + 1] >= 0; if (inside || bayer(u, v) < k * 0.8) { const sx = clamp(X + slip, cx, cx + (ctx.W ?? 480) - 1), sy = clamp(Y - up, cy, cy + (ctx.H ?? 270) - 1); if (l?.albedo && sx < W) { const a = (sy * W + sx) * 4; c = dark((l.albedo[a] << 16) | (l.albedo[a + 1] << 8) | l.albedo[a + 2], inside ? tone : 0.5); e = l.aux[a + 1]; } else c = GHOST[1 + (hash2(u >> 2, v >> 1, s) > 0.5 ? 1 : 0)]; } }
        if (c === run && e === em) continue; if (run >= 0) { if (em !== last) { b.style({ z: L.z, occ: 0, emis: em }); last = em; } b.rect(p.x + B.x + from, Y, u - from, 1, run); } run = c; em = e; from = u;
      }
    }
  } };
}, { high: 62 });

/** COLOUR LEAVES, from one place outward; who stands in it loses his too; keep: true: only what is farther than depth. ramp: 'ASH' (no hue) | 'BRINE' | 'MIST'. x, y · r: px at last (whole picture: 420) */
const drained = entry((ctx, o) => {
  const L = laneOf(ctx, { silhouette: false, ...o, depth: o.depth ?? 1 }), K = force(o, { rise: 14 }), R = o.r ?? 210, s = o.seed;
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const k = K(t); if (k <= 0) return; const p = L.at(o.x ?? 240, o.y ?? L.ground - 30, shot, r), q = R * k, H = ctx.H ?? 270, cx = Math.round(shot?.camX ?? r.camera?.x ?? 0), W = ctx.W ?? 480, cy = Math.round(shot?.camY ?? r.camera?.y ?? 0), band = o.keep ? [L.z + 0.005, 1] : null;
    air(r, 0.01, { ramp: o.ramp ?? 'ASH', on: band, blend: 'alpha' });
    // how far it has come, by direction: it runs along things in tongues, and single patches go before it
    const reach = (/** @type {number} */ x, /** @type {number} */ y) => { const a = Math.atan2(y, x); return q * (1 + 0.13 * wob(a * 2.2 + 30, s) + 0.07 * wob(a * 7 + 60, s + 1)) + 9 * wob(x * 0.05 + 90 + t * 0.03, s + 2) * wob(y * 0.07 + 50, s + 3); };
    for (let y = cy; y < cy + H; y += 2) { let from = NaN; for (let x = cx; x <= cx + W; x += 4) { const dx = x + 2 - p.x, dy = (y + 1 - p.y) * 1.12, d = Math.hypot(dx, dy), e = x < cx + W && d < q * 1.5 + 30 ? reach(dx, dy) - d : -99, on = e > 10 || (e > -16 && hash2(x >> 3, y >> 2, s + 4) * 0.7 + hash2(x >> 2, y >> 1, s + 5) * 0.3 < smooth((e + 16) / 26)); if (on && from !== from) from = x; if (!on && from === from) { r.fx.rect(from, y, x - from, 2, 0x808080, 0.06); from = NaN; } } if (from === from) r.fx.rect(from, y, cx + W - from, 2, 0x808080, 0.06); }
  } };
}, { high: 120, ramps: [MIST, BRINE, ASH] });

/** THE DARK comes in from a side and eats the lamps it meets. from: 'left' | 'right' | 'up' · k: how much of the picture (0.75 at most) · its edge feels its way forward */
const creepingDark = entry((ctx, o) => {
  const K = force(o, { rise: 20 }), s = o.seed, side = o.from ?? 'right';
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const k = K(t); if (k <= 0) return; const cx = Math.round(shot?.camX ?? r.camera?.x ?? 0), cy = Math.round(shot?.camY ?? r.camera?.y ?? 0), W = ctx.W ?? 480, H = ctx.H ?? 270, up = side === 'up', N = up ? W : H, D = up ? H : W; air(r, o.z ?? 0.01);
    for (let i = 0; i < N; i += 3) { const u = i / 3, far = D * 0.75 * k + (wob(u * 0.045 + t * 0.06, s) * 26 + wob(u * 0.17 - t * 0.11, s + 1) * 9) * Math.min(1, k * 4) + Math.max(0, wob(u * 0.12 + t * 0.03, s + 2) - 0.45) * 90 * Math.min(1, k * 3); let prev = 0; for (const [e, a] of [[1, 0.28], [0.9, 0.42], [0.78, 0.6], [0.62, 0.86]]) { const d = Math.round((far * e) / 2) * 2; if (d <= 0) continue; if (up) r.fx.rect(cx + i, cy, 3, d, DARK, a); else r.fx.rect(side === 'left' ? cx : cx + W - d, cy + i, d, 3, DARK, a); prev = d; } void prev; }
  } };
}, { high: 200 });

// ================================================================================================================ walls and floors
/** THE WALL BREATHES. The picture of it swells and sinks by a few px, eight times a minute; at k 0.6 and more something leans against it from behind: `press`: 'hand' | 'face' | 'none' */
const breathingWall = entry((ctx, o) => {
  const L = onWall(ctx, o), K = force(o, { rise: 12 }), m = L.scale * heroSize(ctx) / 62, rx = (o.w ?? 110) * m / 2, ry = (o.h ?? 84) * m / 2, T = o.every ?? 7.4, what = o.press ?? 'hand', s = o.seed, n = 27 * m, R6 = [0, 1, 2, 3, 4, 5];
  // the relief of what leans there: steps of light and shade, no colour of its own
  const M = what === 'none' ? null : what === 'face' ? modelled([[0, n * 0.42, n * 0.24, 0, n * 0.62, n * 0.17], [0, -n * 0.1, n * 0.36, 0, n * 0.3, n * 0.27], [-n * 0.15, n * 0.02, n * 0.085, -n * 0.1, n * 0.04, n * 0.07, -2.4], [n * 0.15, n * 0.02, n * 0.085, n * 0.1, n * 0.04, n * 0.07, -2.4], [0, 0, n * 0.03, 0, n * 0.17, n * 0.06, 0.9], [0, n * 0.38, n * 0.075, 0, n * 0.5, n * 0.06, -2.6]], { ramp: R6, mid: 2.5, span: 2.1, seam: 0.5 }) : modelled([[0, n * 0.95, n * 0.13, 0, n * 0.5, n * 0.14, -0.5], ...handRods(0, n * 0.5, n * 1.15, Math.PI + 0.12, { spread: 0.42, curl: 0.06, seed: s + 3, thick: 1.35 })], { ramp: R6, mid: 2.5, span: 2.1, seam: 1 });
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const k = K(t); if (k <= 0) return; const p = L.at(o.x ?? 240, o.y ?? L.ground - 58, shot, r), c = mod(t / T, 1), b = c < 0.42 ? smooth(c / 0.42) : 1 - smooth((c - 0.42) / 0.5), q = k * b, fx = r.fx;
    r.lens('disc', p.x, p.y, rx, ry, 9 * q, 0, { z: L.z - 0.02, edge: 0.75 }); air(r, L.z);
    // light on the upper left of the swelling, shade under it
    for (let y = -ry; y < ry; y += 2) { const e = rx * Math.sqrt(1 - (y / ry) ** 2); for (let x = -e; x < e; x += 4) { const d = (x / rx) * 0.7 + (y / ry) * 0.9, g = bayer((x + 400) >> 2, (y + 400) >> 1) * 0.016, a = (d > 0.3 ? 0.34 * (d - 0.3) : d < -0.3 ? 0.045 * (-0.3 - d) : 0) * q * 1.5 + g - 0.008; if (a > 0.015) fx.rect(Math.round(p.x + x), Math.round(p.y + y), 4, 2, d > 0 ? DARK : 0xb8b4a8, Math.round(a * 20) / 20 || 0.03); } }
    const h = M ? smooth((k - 0.55) / 0.35) * (0.3 + 0.7 * b) : 0; if (!M || h <= 0.03) return;
    const X = Math.round(p.x + (hash1(s, 1) - 0.5) * rx * 0.5) + M.x, Y = Math.round(p.y - n * 0.1) + M.y, at = (/** @type {number} */ i, /** @type {number} */ j) => (i >= 0 && j >= 0 && i < M.w && j < M.h ? M.C[j * M.w + i] : -1);
    for (let j = 0; j < M.h + 3; j++) { let run = 0, from = 0; for (let i = 0; i <= M.w + 3; i++) { const v = at(i, j); let g = 0; if (i < M.w + 3) { if (v >= 0) { const foot = smooth((M.h - j) / (M.h * 0.3)); g = foot < 0.5 && hash2(i >> 1, j >> 1, s) > foot * 2 ? 0 : v >= 4 ? 3 : v === 3 ? 2 : v === 2 ? 0 : v === 1 ? -2 : -3; } else g = at(i - 2, j - 2) >= 0 || at(i - 1, j - 1) >= 0 ? -2 : 0; } if (g === run) continue; if (run) fx.rect(X + from, Y + j, i - from, 1, run > 0 ? 0xc4beb0 : DARK, h * (run > 0 ? [0, 0, 0.1, 0.24][run] : [0, 0, 0.32, 0.55][-run])); run = g; from = i; } }
  } };
}, { high: 90 });

/** letters as strokes, in a box of 4 × 6 */
const STROKES = /** @type {Record<string, number[][]>} */ ({ A: [[0, 6, 2, 0, 4, 6], [1, 4, 3, 4]], B: [[0, 6, 0, 0, 3, 1, 3, 2, 0, 3, 4, 4, 3, 6, 0, 6]], C: [[4, 1, 2, 0, 0, 2, 0, 4, 2, 6, 4, 5]], D: [[0, 0, 0, 6, 3, 5, 4, 3, 3, 1, 0, 0]], E: [[4, 0, 0, 0, 0, 6, 4, 6], [0, 3, 3, 3]], F: [[4, 0, 0, 0, 0, 6], [0, 3, 3, 3]], G: [[4, 1, 2, 0, 0, 2, 0, 5, 2, 6, 4, 5, 4, 3, 2, 3]], H: [[0, 0, 0, 6], [4, 0, 4, 6], [0, 3, 4, 3]], I: [[2, 0, 2, 6]], J: [[3, 0, 3, 5, 1, 6, 0, 5]], K: [[0, 0, 0, 6], [4, 0, 0, 3, 4, 6]], L: [[0, 0, 0, 6, 4, 6]], M: [[0, 6, 0, 0, 2, 3, 4, 0, 4, 6]], N: [[0, 6, 0, 0, 4, 6, 4, 0]], O: [[2, 0, 0, 2, 0, 4, 2, 6, 4, 4, 4, 2, 2, 0]], P: [[0, 6, 0, 0, 3, 0, 4, 2, 3, 3, 0, 3]], Q: [[2, 0, 0, 2, 0, 4, 2, 6, 4, 4, 4, 2, 2, 0], [3, 4, 5, 7]], R: [[0, 6, 0, 0, 3, 0, 4, 2, 3, 3, 0, 3, 4, 6]], S: [[4, 1, 2, 0, 0, 1, 1, 3, 3, 3, 4, 5, 2, 6, 0, 5]], T: [[0, 0, 4, 0], [2, 0, 2, 6]], U: [[0, 0, 0, 5, 2, 6, 4, 5, 4, 0]], V: [[0, 0, 2, 6, 4, 0]], W: [[0, 0, 1, 6, 2, 3, 3, 6, 4, 0]], X: [[0, 0, 4, 6], [4, 0, 0, 6]], Y: [[0, 0, 2, 3, 4, 0], [2, 3, 2, 6]], Z: [[0, 0, 4, 0, 0, 6, 4, 6]], 0: [[2, 0, 0, 2, 0, 4, 2, 6, 4, 4, 4, 2, 2, 0]], 1: [[1, 1, 2, 0, 2, 6]], 2: [[0, 1, 2, 0, 4, 1, 0, 6, 4, 6]], 3: [[0, 0, 4, 0, 2, 2, 4, 4, 2, 6, 0, 5]], 4: [[3, 6, 3, 0, 0, 4, 4, 4]], 5: [[4, 0, 0, 0, 0, 2, 3, 2, 4, 4, 2, 6, 0, 5]], 6: [[3, 0, 0, 3, 0, 5, 2, 6, 4, 5, 3, 3, 0, 4]], 7: [[0, 0, 4, 0, 1, 6]], 8: [[2, 0, 0, 1, 4, 4, 2, 6, 0, 4, 4, 1, 2, 0]], 9: [[4, 2, 2, 3, 0, 1, 2, 0, 4, 1, 3, 6]], '.': [[1, 6, 2, 6]], '?': [[0, 1, 2, 0, 4, 1, 2, 3, 2, 4], [2, 6, 2, 6]], '-': [[1, 3, 3, 3]], '|': [[2, 0, 2, 6]] });
/** WRITING comes by itself: scratched into the wall, stroke after stroke, by no hand. text: short, capitals; a line break by '/' · size: px a letter is high · color · by: 'scratch' | 'soot' | 'damp' */
const writing = entry((ctx, o) => {
  const L = onWall(ctx, o), K = force(o, { rise: 10 }), size = (o.size ?? 13) * L.scale * heroSize(ctx) / 62, s = o.seed, by = o.by ?? 'scratch', col = o.color ?? (by === 'scratch' ? 0xb9b2a2 : by === 'damp' ? 0x0a0f14 : 0x0b0a0c), q = size / 6, lines = String(o.text ?? 'NOT EMPTY').toUpperCase().split('/');
  /** @type {number[][]} */ const D = []; lines.forEach((line, j) => { let x = -line.length * 5.9 * q * 0.5 + (hash1(j, s) - 0.5) * 2 * size; [...line].forEach((c, i) => {
    const sk = (hash2(i, j, s) - 0.5) * 1.3, up = (hash2(i, j, s + 1) - 0.5) * 1.5, big = 0.88 + 0.3 * hash2(i, j, s + 2); for (const S of STROKES[c] ?? []) for (let n = 0; n + 3 < S.length + 0; n += 2) { const [ax, ay, bx, by2] = [S[n], S[n + 1], S[n + 2], S[n + 3]], l = Math.max(1, Math.ceil(Math.hypot(bx - ax, by2 - ay) * q * big)); for (let e = 0; e < l; e++) { const u = e / l, X = ax + (bx - ax) * u, Y = ay + (by2 - ay) * u; D.push([Math.round(x + (X + (6 - Y) * 0.1 * sk) * q * big), Math.round((Y + up) * q * big + j * size * 1.55), hash2(e, i * 31 + n, s), e === 0 ? 1 : 0]); } } x += (c === ' ' ? 3.4 : 5.5 + hash2(i, j, s + 3) * 1.1) * q; }); });
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const k = K(t); if (k <= 0) return; const p = L.at(o.x ?? 240, o.y ?? L.ground - 78, shot, r), n = Math.round(D.length * k); air(r, L.z);
    for (let i = 0; i < n; i++) { const [x, y, h] = D[i], X = p.x + x, Y = p.y + y, fresh = clamp(1 - (n - i) / 26, 0, 1); if (by === 'scratch') { r.fx.rect(X, Y, 1, 1, col, 0.34 + 0.3 * h + 0.2 * fresh); if (h > 0.35) r.fx.rect(X + 1, Y + 1, 1, 1, DARK, 0.4); } else { r.fx.rect(X, Y, size > 11 ? 2 : 1, 2, col, (by === 'damp' ? 0.4 : 0.6) + 0.2 * h); if (by === 'damp' && h > 0.93) { const l = Math.round((4 + 90 * (h - 0.93)) * smooth((n - i) / 120) * 2); if (l > 1) r.fx.rect(X, Y + 2, 1, l, col, 0.3); } } }
    // dust falls from where it is at work
    if (by === 'scratch' && k < 0.99 && n > 0) { const [x, y] = D[n - 1]; for (let i = 0; i < 4; i++) { const a = mod(t * 1.1 + i * 0.27, 1); r.fx.rect(p.x + x + Math.round((hash1(i, 3) - 0.5) * 6), p.y + y + Math.round(a * a * 26), 1, 1, col, 0.5 * (1 - a)); } }
  } };
}, { high: 90 });

/** PRINTS come one after another: wet bare feet over the floor ('feet'), or hands along a wall and over the ceiling ('hands'). x → toX · depth → toDepth · every: px between two · size · they dry behind */
const prints = entry((ctx, o) => {
  const hands = o.what === 'hands', d0 = o.depth ?? (hands ? 3.4 : 3), d1 = hands ? d0 : o.toDepth ?? 0.4, K = force(o, { rise: 0, k: (/** @type {number} */ s) => s / (o.dur ?? 14) }), x0 = o.x ?? 200, x1 = o.toX ?? x0 + 130, n = o.n ?? Math.max(4, Math.round(Math.abs(x1 - x0) / (o.every ?? (hands ? 24 : 21))) + (hands ? 0 : Math.round(Math.abs(d1 - d0) * 1.2))), s = o.seed, sz = heroSize(ctx) / 62 * (o.size ?? 1), dir = Math.sign(x1 - x0) || 1;
  const P = Array.from({ length: n }, (_, i) => {
    const u = i / (n - 1), d = d0 + (d1 - d0) * u, L = hands ? onWall(ctx, { ...o, depth: d }) : laneOf(ctx, { silhouette: false, depth: Math.max(0.1, d + (i & 1 ? 0.16 : -0.16)) }), m = L.lane * sz;
    return { L, m, x: x0 + (x1 - x0) * u + (hash1(i, s) - 0.5) * 5, y: hands ? (i & 1 ? -64 : -78) * heroSize(ctx) / 62 + (hash1(i, s + 1) - 0.5) * 11 : 0, i, miss: hash1(i, s + 6), B: hands ? modelled(handRods(0, 0, 11.5 * m, Math.PI - (i & 1 ? 0.25 : -0.25) - dir * 0.35 * hash1(i, s + 2), { spread: 0.3, curl: 0.03, side: i & 1 ? 1 : -1, seed: i + s, thick: 1.15 }), { ramp: GHOST, mid: 2 }) : null };
  });
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const k = K(t), at = k * n, fx = r.fx; for (const q of P) {
      if (q.i >= at) break; const age = at - q.i, p = q.L.at(q.x, q.L.ground + q.y, shot, r), a = (o.a ?? (hands ? 0.7 : 0.66)) * Math.min(1, age * 3) * (o.stay || hands ? 1 : 1 - 0.75 * smooth((age - n * 0.4) / (n * 0.6))); if (a < 0.03) continue; const c = o.color ?? (hands ? 0x08070a : 0x05080c);
      if (q.B) { // pressed unevenly: the heel of the hand and the finger tips hold most, one smears down
        air(r, q.L.z); const { w, h, C } = q.B, X = p.x + q.B.x, Y = p.y + q.B.y; for (let v = 0; v < h; v++) for (let u = 0; u < w; u++) { if (C[v * w + u] < 0) continue; const g = hash2(u >> 1, v >> 1, q.i + s); if (g < 0.16 + 0.3 * q.miss * (v / h < 0.55 && v / h > 0.35 ? 1 : 0)) continue; fx.rect(X + u, Y + v, 1, 1, c, a * (g > 0.55 ? 1 : 0.72)); } if (q.miss > 0.55) for (let j = 0; j < 9 * q.m * q.miss; j++) fx.rect(p.x - Math.round(2 * q.m), p.y + j, Math.max(1, Math.round(4 * q.m * (1 - j / 12))), 1, c, a * 0.45 * (1 - j / (10 * q.m))); continue; }
      // a bare sole seen flat: heel, the outer edge, the ball, toes
      const m = q.m * 1.9, e = dir, dot = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {number} */ al) => { const ww = Math.max(1, Math.round(w * m)); fx.rect(e > 0 ? Math.round(p.x + x * m) : Math.round(p.x - x * m) - ww, Math.round(p.y + y * m), ww, Math.max(1, Math.round(h * m)), c, al); }, o2 = q.i & 1 ? 1 : 0;
      air(r, q.L.z - 0.002); dot(-5.4, -0.9, 3.2, 1.9, a); dot(-2.4, o2 ? 0.1 : -0.7, 3.4, 0.9, a * 0.85); dot(0.8, -1.1, 3.1, 2.2, a); for (let f = 0; f < 3; f++) dot(4.3 - f * 0.35, (o2 ? -1.2 + f * 0.8 : 0.5 - f * 0.8), 0.9, 0.6, a);
      const wet = 1 - smooth(age / (n * 0.7)); if (wet > 0.05) { air(r, q.L.z - 0.003, { blend: 'add' }); fx.rect(Math.round(p.x + e * 1.2 * m), Math.round(p.y - m * 0.9), Math.max(2, Math.round(1.8 * m)), 1, 0x8fb0c0, 0.24 * wet).rect(Math.round(p.x - e * 4.8 * m), Math.round(p.y - m * 0.7), Math.max(1, Math.round(1.3 * m)), 1, 0x8fb0c0, 0.2 * wet); if (hash1(q.i, s + 8) > 0.5) fx.rect(Math.round(p.x - e * 7 * m), p.y + 1, 2, 1, 0x8fb0c0, 0.16 * wet); }
    }
  } };
}, { high: 80 });

/** A STAIN that has the shape of somebody. At first it is damp like any other; it spreads down the wall and has a head, shoulders, arms. Its rim dries pale. */
const stain = entry((ctx, o) => {
  const L = onWall(ctx, o), K = force(o, { rise: 20 }), B = createStill({ role: o.role, size: heroSize(ctx) * L.scale * 1.15 }).dots({ heading: FRONT, tilt: 0.12 }), s = o.seed, { w, h, C } = B, hd = /** @type {number[]} */ (B.head), F = new Float32Array(w * h).fill(9), c = o.color ?? 0x0a0806;
  for (let v = 0; v < h; v++) for (let u = 0; u < w; u++) if (C[v * w + u] >= 0) F[v * w + u] = clamp(Math.hypot(u + B.x - hd[0], (v + B.y - hd[1]) * 0.8) / (h * 0.82) + (hash2(u >> 2, v >> 2, s) - 0.5) * 0.16 + (hash2(u >> 1, v >> 3, s + 1) - 0.5) * 0.12, 0.02, 1);
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const k = K(t); if (k <= 0) return; const p = L.at(o.x ?? 240, o.y ?? L.ground - 22, shot, r), q = k * 1.05; air(r, L.z);
    for (let v = 0; v < h; v++) { let run = -1, from = 0; for (let u = 0; u <= w; u++) { const f = u < w ? F[v * w + u] : 9, c2 = f > q ? -1 : q - f < 0.05 ? 2 : hash2(u >> 1, v >> 1, s + 3) > 0.72 || q - f < 0.14 ? 0 : 1; if (c2 === run) continue; if (run >= 0) r.fx.rect(p.x + B.x + from, p.y + B.y + v, u - from, 1, run === 2 ? 0x8d7c60 : c, run === 2 ? 0.2 : run ? 0.62 : 0.46); run = c2; from = u; } }
    for (let i = 0; i < 9; i++) { const u = Math.floor((0.2 + 0.6 * hash1(i, s + 5)) * w); let v = h - 1; while (v > 0 && !(F[v * w + u] <= q)) v--; const n = Math.round(smooth(k * 1.2 - 0.3 * hash1(i, 2)) * (6 + 22 * hash1(i, s + 6))); if (v > 0 && n > 0) r.fx.rect(p.x + B.x + u, p.y + B.y + v, 1, n, c, 0.38); }
  } };
}, { high: 72 });

/** A HOLE IN THE FLOOR, as round as if it had been cut; it has been there since the last look, and it widens. r: metres at last (1.1) · depth · the boards at its rim lean in */
const floorHole = entry((ctx, o) => {
  const K = force(o, { rise: 14 }), R = o.r ?? 1.1, d = o.depth ?? 1.7, N = 30, ppm = heroSize(ctx) / 1.7, E = o.ramp ?? TIMBER, s = o.seed, x = o.x ?? 240, L0 = laneOf(ctx, { depth: d, silhouette: false });
  const cache = /** @type {any[]} */ ([]), lanes = (/** @type {number} */ i) => (cache[i] ??= Array.from({ length: N + 1 }, (_, j) => { const v = j / N * 2 - 1, q = R * (i / 24); return { v, L: laneOf(ctx, { depth: Math.max(-0.9, d - v * q), silhouette: false }) }; }));
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const k = K(t), i = Math.round(k * 24); if (i < 2) return; const q = R * (i / 24) * ppm, P = lanes(i).map((/** @type {any} */ e) => { const p = e.L.at(x, e.L.ground, shot, r); return { x: p.x, y: p.y, w: q * e.L.lane * Math.sqrt(Math.max(0, 1 - e.v * e.v)), z: e.L.z }; }), top = P[0].y, end = P[N].y, rows = Math.max(1, end - top), b = r.batch, lip = Math.max(2, Math.round(rows * 0.5));
    let j = 0; /** @type {number[][]} */ const W = [], zs = /** @type {number[]} */ ([]), at = (/** @type {number} */ n) => b.style({ z: zs[Math.min(zs.length - 1, n)] - 0.004, occ: 0, emis: 0 }); void L0; for (let y = top; y <= end; y++) { while (j < N - 1 && P[j + 1].y < y) j++; const a = P[j], c = P[j + 1], f = c.y > a.y ? clamp((y - a.y) / (c.y - a.y), 0, 1) : 0, X = a.x + (c.x - a.x) * f, hw = a.w + (c.w - a.w) * f; W.push([Math.round(X - hw), Math.round(X + hw)]); zs.push(a.z + (c.z - a.z) * f); }
    W.forEach(([a, e], n) => { if (e > a) at(n).rect(a, top + n, e - a, 1, GHOST[0]); });
    // the far side of the shaft: what the floor is made of, cut, going down into the dark
    W.forEach(([a, e], n) => { at(n); for (let X = a; X < e; X += 2) { let n0 = n; while (n0 > 0 && X >= W[n0 - 1][0] && X < W[n0 - 1][1] && n - n0 < lip) n0--; const dn = n - n0; if (dn >= lip) continue; const plank = hash1(Math.floor((X - P[0].x) / 7), s), tone = dn === 0 ? 5 : 4.2 - (dn / lip) * 3.6 + (plank - 0.5); if (tone > 0.1 || bayer(X, n) < 0.4) b.rect(X, top + n, Math.min(2, e - X), 1, E[clamp(Math.round(tone), 0, E.length - 1)]); } });
    // the near rim catches the light; here and there a piece is out
    const n1 = W.length - 1; for (let n = Math.round(n1 * 0.55); n <= n1; n++) { at(n); const [a, e] = W[n], [a1, e1] = W[Math.min(n1, n + 1)], lo = n === n1 ? e - a : Math.max(1, a1 - a), hi = Math.max(1, e - e1); if (n === n1) { for (let X = a; X < e; X += 4) if (hash1(X, s + 3) > 0.25) b.rect(X, top + n + 1, 3, 1, E[5]); } else { if (hash1(n, s) > 0.3) b.rect(a - 1, top + n, lo, 1, E[3]); if (hash1(n, s + 1) > 0.3) b.rect(e - hi + 1, top + n, hi, 1, E[4]); } }
    for (let c = 0; c < 5; c++) { const a = mod(t * 0.13 + hash1(c, s), 1), X = P[0].x + (hash1(c, s + 1) - 0.5) * q * 1.2; if (a < 0.16) b.rect(Math.round(X), Math.round(top + lip * 0.4 + (a / 0.16) ** 2 * rows * 0.5), 1, 1, E[3]); }
  } };
}, { high: 26, ramps: [TIMBER] });

// ================================================================================================================ sky and time
/**
 * THE SKY HAS IT WRONG. what: 'twin' a second moon beside the first · 'near' one that is far too large and low, its foot gone in the haze · 'black' a sun with the light gone out of it, only its
 * ring and the streamers that no eye should see by day · 'eye' the seas of it have moved together and look down. x, y: in the frame (share 0..1 or px) · r: px
 */
const wrongMoon = entry((ctx, o) => {
  const K = force(o, { rise: 18 }), what = o.what ?? 'twin', r0 = Math.round(o.r ?? (what === 'near' ? 64 : what === 'black' ? 21 : what === 'eye' ? 18 : 8)), s = o.seed, M = what === 'near' ? LOW_MOON : MOON, D = r0 * 2 + 1, far = what === 'black' ? 3.1 : 1;
  const fbm = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ q) => { let v = 0, a = 0.6; for (let i = 0; i < 3; i++) { const X = Math.floor(x), Y = Math.floor(y), u = smooth(x - X), w = smooth(y - Y); v += a * ((hash2(X, Y, q + i) * (1 - u) + hash2(X + 1, Y, q + i) * u) * (1 - w) + (hash2(X, Y + 1, q + i) * (1 - u) + hash2(X + 1, Y + 1, q + i) * u) * w); x *= 2.1; y *= 2.1; a *= 0.45; } return v; };
  const tone = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ look) => {
    const X = x / r0, Y = y / r0, d = Math.hypot(x, y) / (r0 + 0.35); if (d > 1) return -1;
    // seas in the upper left, highlands below, a bright crater with rays, the limb a step down
    const sea = smooth((fbm(X * 1.7 + 9, Y * 1.9 + 4, s) - 0.5 + 0.16 * (-X * 0.6 - Y * 0.8)) * 7), cr = Math.hypot(X - 0.18, Y - 0.62), ray = cr < 0.06 ? 1 : cr < 0.55 && r0 > 14 ? 0.6 * Math.max(0, Math.cos(Math.atan2(Y - 0.62, X - 0.18) * 7)) ** 6 * (1 - cr / 0.55) : 0; let c = 3.5 - 1.5 * sea + ray - (d > 0.9 ? 1 : 0) + (r0 > 14 ? (fbm(X * 7 + 2, Y * 7, s + 5) - 0.5) * 1.1 : 0);
    if (what === 'eye' && look > 0) { const px = X * 1, py = Y - 0.1, e = Math.hypot(px, py), a = Math.atan2(py, px), iris = 0.47 + 0.05 * wob(a * 3 + 20, s) + 0.03 * wob(a * 9 + 40, s + 1), E = e < 0.2 + 0.015 * wob(a * 4 + 9, s) ? 0 : e < iris ? 1 + (wob(a * 11 + 70, s + 2) > 0.25 ? 0.7 : 0) + (e > iris - 0.08 ? -0.6 : 0) : 3.1 - (d > 0.8 ? 1 : 0) - (fbm(X * 5, Y * 5, s + 6) > 0.62 ? 0.7 : 0) - (Y < -0.42 - 0.2 * (1 - X * X) + 0.3 * look * (1 - X * X) ? 1.5 : 0); c = c * (1 - look) + E * look; }
    return clamp(Math.floor(c + 0.5), 0, 4);
  };
  const pics = /** @type {Int8Array[]} */ ([]), pic = (/** @type {number} */ i) => (pics[i] ??= (() => { const A = new Int8Array(D * D); for (let y = 0; y < D; y++) for (let x = 0; x < D; x++) A[y * D + x] = tone(x - r0, y - r0, i / 4); return A; })());
  // the corona: long to both sides along one slant, short over the poles, torn into streamers; in four steps of light
  /** @type {number[][]} */ const ring = []; if (what === 'black') { const E = Math.ceil(r0 * far); for (let y = -E; y <= E; y++) { let run = 0, from = 0; for (let x = -E * 1.3 | 0; x <= E * 1.3 + 2; x += 2) { const d = Math.hypot(x + 1, y) / r0, a = Math.atan2(y, x), ax = Math.abs(Math.cos(a + 0.42)), long = 0.28 + 0.85 * ax ** 2.4 + 0.34 * Math.max(0, wob(a * 5 + 40, s)) + 0.16 * wob(a * 17 + 90, s + 1), I = d < 1 ? 0 : Math.exp(-(d - 1) / Math.max(0.1, long * 0.62)) + (hash2(x >> 1, y >> 1, s) - 0.5) * 0.06, q = x > E * 1.3 ? 0 : I > 0.74 ? 4 : I > 0.44 ? 3 : I > 0.22 ? 2 : I > 0.09 ? 1 : 0; if (q === run) continue; if (run) ring.push([from, y, x - from, run]); run = q; from = x; } } }
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const k = K(t); if (k <= 0) return; const cx = Math.round(shot?.camX ?? r.camera?.x ?? 0), cy = Math.round(shot?.camY ?? r.camera?.y ?? 0), W = ctx.W ?? 480, H = ctx.H ?? 270, fx2 = (/** @type {any} */ v, /** @type {number} */ n, /** @type {number} */ d) => (v === undefined ? d * n : v <= 1 ? v * n : v), X = cx + Math.round(o.sx !== undefined || o.x === undefined || o.x <= 1 ? fx2(o.sx ?? o.x, W, 0.7) : mod(o.x, W)), y1 = fx2(o.y, H, what === 'near' ? 0.36 : 0.18), Y = cy + Math.round(what === 'near' ? y1 + (1 - k) * r0 * 1.3 : y1), fx = r.fx, sky = o.horizon ?? (ctx.ground ?? 216) - 72;
    air(r, o.z ?? 0.955);
    if (what === 'black') { const on = smooth(k * 1.4); for (const [x, y, n, q] of ring) fx.rect(X + x, Y + y, n, 1, q > 2 ? 0xdfe8ee : 0xaebfd0, [0, 0.07, 0.15, 0.3, 0.62][q] * on); const R1 = smooth(k * 2.5); for (let y = -r0; y <= r0; y++) { const e = Math.round(Math.sqrt(Math.max(0, (r0 + 0.3) ** 2 - y * y))); fx.rect(X - e, Y + y, e * 2 + 1, 1, 0x07090d, R1); } for (let i = 0; i < 64; i++) { const a = (i / 64) * Math.PI * 2, q = Math.cos(a - 0.7); if (q > -0.25 || hash1(i, s) > 0.6) fx.rect(Math.round(X + Math.cos(a) * (r0 + 0.6)), Math.round(Y + Math.sin(a) * (r0 + 0.6)), 1, 1, 0xf2f6f8, on * (q > 0.75 ? 1 : 0.7)); } return; }
    const fade = what === 'near' ? 1 : smooth(k * 2.2), A = pic(what === 'eye' ? Math.round(clamp((k - 0.35) / 0.6, 0, 1) * 4) : 0), low = what === 'near' ? 0.9 : 1;
    if (what !== 'near') for (const [e, a] of [[2.5, 0.07], [1.7, 0.1]]) for (let y = -Math.ceil(r0 * e); y <= r0 * e; y++) { const q = Math.round(Math.sqrt(Math.max(0, (r0 * e) ** 2 - y * y)) + (hash1(y >> 1, s) - 0.5) * 3); if (q > 0) fx.rect(X - q, Y + y, q * 2, 1, 0x7f97b4, a * fade); }
    for (let y = 0; y < D; y++) {
      const wy = Y + y - r0 - cy, foot = 1 - smooth((wy - (sky - 52)) / 50); if (foot <= 0) break; let run = -1, al = 0, from = 0;
      for (let x = 0; x <= D; x++) {
        let c = -1, a = 0; if (x < D && A[y * D + x] >= 0) { // wisps of cloud go over it, slowly, all to one side
          const u = (x + t * 1.1) * 0.035 + 50, veil = r0 > 12 || fade < 1 ? smooth((fbm(u, wy * 0.16 + 30, s + 9) - 0.55) * 5) : 0; a = Math.round(low * fade * (foot < 1 ? clamp(foot * 1.25 - 0.25 * hash2(x >> 3, wy >> 1, s), 0, 1) : 1) * (1 - veil * (fade < 1 ? 1.6 * (1 - fade) + 0.4 : 0.42)) * 12) / 12; if (a > 0.04) c = A[y * D + x]; else a = 0; }
        if (c === run && a === al) continue; if (run >= 0) fx.rect(X - r0 + from, Y + y - r0, x - from, 1, M[run], al); run = c; al = a; from = x;
      }
    }
  } };
}, { high: 60, ramps: [MOON, LOW_MOON] });

/** A CLOCK that is not right. Its second hand goes, sticks, and from k 0.5 on goes back; at k 1 the two others follow it. size: px across */
const wrongClock = entry((ctx, o) => {
  const L = onWall(ctx, o), K = force(o, { rise: 10 }), R = Math.max(6, Math.round((o.size ?? 26) * L.scale * heroSize(ctx) / 62 / 2)), a0 = o.t0 ?? 0, face = createArt(R * 2 + 5, R * 2 + 5, R + 2, R + 2, (A) => { const c = R + 2; A.disc(c + 0.5, c + 0.5, R + 2, R + 2, TIMBER, (/** @type {number} */ u, /** @type {number} */ v) => 4 - 1.6 * (u + v), { grain: 0.4 }).disc(c + 0.5, c + 0.5, R, R, PAPER, (/** @type {number} */ u, /** @type {number} */ v) => (u + v > 1.45 ? 2 : 3), { grain: 0 }); for (let i = 0; i < 12; i++) { const a = (i / 12) * Math.PI * 2, q = i % 3 ? R - 2 : R - 3; A.line(c + Math.sin(a) * q, c - Math.cos(a) * q, c + Math.sin(a) * (R - 1.6), c - Math.cos(a) * (R - 1.6), 1, TIMBER[1]); } }, 3);
  // whole ticks only: forward, then one place, then back (counted, so that any moment can be looked up)
  const ticks = (/** @type {number} */ t) => { let n = 0; const s = Math.floor(Math.max(0, t - a0)); for (let i = 0; i < Math.min(s, 600); i++) { const k = K(a0 + i); n += k < 0.35 ? 1 : k < 0.5 ? (i & 1 ? 1 : -1) : -1; } return n; };
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const p = L.at(o.x ?? 240, o.y ?? L.ground - 92, shot, r), k = K(t), n = ticks(t), q = mod(t - a0, 1), turn = k > 0.9 ? -(k - 0.9) * 10 * (t - a0) * 0.05 : 0, [h, m] = o.time ?? [3, 41]; face.draw(r, p.x, p.y, { z: L.z }); const b = r.batch.style({ z: L.z - 0.003, occ: 0, emis: 0 }), hand = (/** @type {number} */ a, /** @type {number} */ l, /** @type {number} */ w, /** @type {number} */ c) => b.line(p.x, p.y, p.x + Math.round(Math.sin(a) * l), p.y - Math.round(Math.cos(a) * l), w, c), M = ((m + turn * 12) / 60) * Math.PI * 2; hand(((h + m / 60) / 12) * Math.PI * 2 + turn * 0.1, R * 0.5, R > 9 ? 2 : 1, GHOST[1]); hand(M, R * 0.78, 1, GHOST[1]); hand(((n + (q < 0.12 && k >= 0.35 ? 0.35 : 0)) / 60) * Math.PI * 2, R * 0.84, 1, RED[2]); b.rect(p.x, p.y, 1, 1, GHOST[0]);
  } };
}, { high: 92, ramps: [TIMBER, PAPER, RED] });

/** LAMPS that go out one after another toward us (or toward toX), and do not come on again: give their places [[x, y, depth], …]. Each hangs on its cord, with its cone of light until then. */
const lampsGoOut = entry((ctx, o) => {
  const K = force(o, { rise: 16 }), g = ctx.ground ?? 216, P = (o.lamps ?? [[-120, -112, 7], [-40, -112, 4.6], [60, -112, 2.6]]).map((/** @type {number[]} */ q, /** @type {number} */ i) => ({ L: laneOf(ctx, { depth: q[2] ?? o.depth ?? 3, silhouette: false }), x: (o.lamps ? 0 : o.x ?? 240) + q[0], y: q[1] < 0 ? g + q[1] : q[1], i }));
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const k = K(t), fx = r.fx; for (const q of P) {
      const at = (q.i + 1) / P.length * 0.94, left = at - k, on = left > 0.05 ? 1 : left > 0 ? 0.45 : 0, ember = on ? 0 : clamp(1 + left * 14, 0, 1), p = q.L.at(q.x, q.y, shot, r), f = q.L.at(q.x, g, shot, r), m = q.L.lane * heroSize(ctx) / 62, w = Math.max(3, Math.round(9 * m)), h = Math.max(2, Math.round(5 * m)), b = r.batch.style({ z: q.L.z, occ: 0, emis: 0 });
      // cord, cap, enamel shade with a chipped rim
      b.rect(p.x, p.y - h - Math.round(30 * m), 1, Math.round(30 * m), SLATE[0]).rect(p.x - Math.max(1, Math.round(1.6 * m)), p.y - h - Math.round(2 * m), Math.max(2, Math.round(3.2 * m)), Math.max(1, Math.round(2 * m)), SLATE[3]); for (let j = 0; j < h; j++) { const e = Math.round(w * (0.34 + 0.66 * ((j + 1) / h) ** 0.8)); b.rect(p.x - e, p.y - h + j, e * 2 + 1, 1, SLATE[j === h - 1 ? 4 : 2]).rect(p.x - e, p.y - h + j, Math.max(1, e >> 1), 1, SLATE[j === h - 1 ? 5 : 3]); }
      const bw = Math.max(1, Math.round(3 * m)); r.batch.style({ z: q.L.z - 0.002, occ: 0, emis: Math.round(20 + 190 * on + 60 * ember) }).rect(p.x - bw, p.y, bw * 2 + 1, Math.max(1, Math.round(2.4 * m)), GLOW[on > 0.9 ? 3 : on > 0 ? 1 : 0]);
      if (on <= 0) continue;
      // its cone, in two steps, and the pool under it
      air(r, q.L.z + 0.003, { blend: 'add' }); const fall = Math.max(4, f.y - p.y - 2); for (let j = 2; j < fall; j += 2) { const u = j / fall, e = w + u * w * 2.1; fx.rect(Math.round(p.x - e), p.y + j, Math.round(e * 2), 2, 0xc9964c, 0.05 * on * (1 - u * 0.55)); if (bayer(j >> 1, q.i) < 0.95) fx.rect(Math.round(p.x - e * 0.6), p.y + j, Math.round(e * 1.2), 2, 0xe8be70, 0.06 * on * (1 - u * 0.6)); }
      for (let j = -3; j <= 3; j++) { const e = w * 3 * Math.sqrt(1 - (j / 3.6) ** 2); fx.rect(Math.round(p.x - e), f.y + Math.round(j * 1.6 * m), Math.round(e * 2), Math.max(1, Math.round(1.6 * m)), 0xc9964c, 0.12 * on); }
      r.addLight({ name: `${o.id ?? 'out'}_${q.i}`, x: p.x, y: p.y + 3, color: lightColor(o.color ?? 'lamp'), intensity: 0.8 * on, radius: 110 * m, kind: 'point', scatter: 0.2, gi: 0.3 });
    }
  } };
}, { high: 100, ramps: [SLATE] });

/** a shadow on the floor with nobody over it: he walks (path) or stands, and no feet. role · a: how dark · dir: the side it falls to · flat, lean: how long it lies */
const shadowAlone = entry((ctx, o) => {
  const L = laneOf(ctx, { silhouette: false, ...o, scale: 1, depth: o.depth ?? 0.9 }), K = force(o, { rise: 6 }), own = ownerOf(ctx, o), S = createStill({ role: o.role ?? 'man', size: clamp(heroSize(ctx) * L.lane * 1.1, 14, 160) }), steps = 8, lean = o.lean ?? 0.95, d = o.dir ?? 1;
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const k = K(t); if (k <= 0) return; const x = own(t), was = own(Math.max(0, t - 1 / 60)), go = Math.abs(x - was) > 1e-4, ph = go ? Math.floor(mod(x / (S.size * 0.62), 1) * steps) / steps : 0, B = S.dots(go ? { pose: 'walk', phase: ph, heading: x > was ? 0 : Math.PI } : { heading: FRONT }), p = L.at(x, o.y ?? L.ground, shot, r), fx = r.fx, n = -B.y, sq = o.flat ?? 0.34, toward = o.toward !== false ? 1 : -1; air(r, L.z - 0.002);
    // it lies toward us over the floor and to the side: the far end wider, paler and softer. Every row of the floor takes the row of him that falls there
    const rows = Math.round(n * sq); for (let j = 0; j <= rows; j++) { const up = j / sq, v = Math.round(n - 1 - up); if (v < 0 || v >= B.h) continue; const u0 = j / rows, grow = 1 + 0.35 * u0, a = (o.a ?? 0.66) * k * (1 - 0.4 * u0); let from = -1; for (let u = 0; u <= B.w; u++) { const on = u < B.w && B.C[v * B.w + u] >= 0; if (on && from < 0) from = u; if (!on && from >= 0) { const X = Math.round(p.x + (B.x + from) * grow + up * lean * d), w = Math.max(1, Math.round((u - from) * grow)), y = p.y + toward * j; fx.rect(X - 1, y, w + 2, 1, DARK, a * 0.35).rect(X, y, w, 1, DARK, a); from = -1; } } }
  } };
}, { high: 24 });

/** every effect that is not right; kinds with their options: this file and horror.js */
export const ANOMALY_EFFECTS = {
  ...HORROR_EFFECTS,
  hair, strings, floaters, stillRain, coldBreath, notWhereItWas, fartherDoor, signalTear, bentLight, blindSpot, drained, creepingDark, breathingWall, writing, prints, stain, floorHole, wrongMoon, wrongClock, lampsGoOut, shadowAlone,
};
export const ANOMALY_RAMPS = Object.freeze([GHOST, PALLID]);
