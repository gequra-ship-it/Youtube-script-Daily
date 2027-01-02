// @ts-check
// Things: outdoor — what stands, lies, hangs and was left behind under the open sky. One table, THINGS, read by objects.js.
//
// A thing is drawn in METRES (x right, y up from the floor it stands on, z away) on an Art of its own, at the size of its lane: beside
// the hero of 62 px, and again, dot by dot, at any other depth. Nothing is resampled. Forms give the normals, the lamps do the rest.
//
//   { kind: 'well', x: 620, state: 'covered' }                             a state (unknown ones throw with the list)
//   { kind: 'farm_gate', x: 300, state: 'closed', then: [{ p: 4, f: 0.5, state: 'open', over: 2 }] }   it changes while the chapter runs
//   every kind takes: seed · wear 0..1 · state · then · depth (metres) · flip · bed: what it stands on and is half sunk in
//   ('grass' 'snow' 'sand' 'soil' 'paved' 'none'; without one the grade decides) · snow: false (no cap in a snowy bed)
//
// VISUAL rules kept here (sources in qa/thing_outdoor/STATUS.md): chunky parts of 2 px or more so that they can be shaded; few tones,
// far apart; planes before texture; stones share hues with the ground; texture in clusters along the grain; no row of equal parts.

import { PixelBuf, Z, font, materialId } from '../../engine/pixelcore.js';
import { RAMPS, addSetLight, defineRamp, flickerAt } from '../palette.js';

const TAU = Math.PI * 2;
const clamp = (/** @type {number} */ v, /** @type {number} */ a, /** @type {number} */ b) => (v < a ? a : v > b ? b : v);
const h1 = (/** @type {number} */ n) => { let x = Math.imul(n | 0, 0x9E3779B1); x ^= x >>> 15; x = Math.imul(x, 0x85EBCA6B); x ^= x >>> 13; x = Math.imul(x, 0xC2B2AE35); return ((x ^ (x >>> 16)) >>> 0) / 4294967296; };
const h2 = (/** @type {number} */ a, /** @type {number} */ b, /** @type {number} */ s) => h1((Math.imul(a | 0, 73856093) ^ Math.imul(b | 0, 19349663) ^ Math.imul(s | 0, 83492791)) | 0);
function noise(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ s) {
  const i = Math.floor(x), j = Math.floor(y), a = x - i, b = y - j, u = a * a * (3 - 2 * a), v = b * b * (3 - 2 * b);
  const p = h2(i, j, s), q = h2(i + 1, j, s), r = h2(i, j + 1, s), t = h2(i + 1, j + 1, s);
  return p + (q - p) * u + (r - p) * v + (p - q - r + t) * u * v;
}

// ---- stuffs ----------------------------------------------------------------------------------------------------------------
/** old wood that stood outside for years goes grey; the rest are paints and growths the set ramps do not hold */
defineRamp('DRIFT', [0x121316, 0x26272a, 0x403f3f, 0x605c56, 0x858077, 0xa9a396, 0xc9c3b4]);
defineRamp('HAY', [0x1f190e, 0x3d3018, 0x665126, 0x92773a, 0xb99c56, 0xd9c283, 0xeddfb0]);
defineRamp('BONE', [0x2a2721, 0x4c463b, 0x7b7362, 0xa79e88, 0xcdc5ae, 0xe6e0cd]);
defineRamp('PILLAR', [0x23090b, 0x470f12, 0x74191a, 0x9f2a24, 0xc24a38, 0xdb7a5c]);
defineRamp('HAZARD', [0x2e210d, 0x5c4314, 0x94701f, 0xc79a30, 0xe2bd55, 0xf0d98e]);
defineRamp('CANVAS', [0x1d1d18, 0x38372c, 0x5a5742, 0x807b5f, 0xa69f80, 0xc9c2a3, 0xe2dcc2]);
defineRamp('EMBER', [0x1a0c0a, 0x4a130c, 0x9a2c12, 0xe2601e, 0xffae48]);
const NAMES = Object.keys(RAMPS), IDX = new Map(NAMES.map((n, i) => [n, i + 1]));
/** @type {number[][]} */
const LUT = NAMES.map((n) => Array.from(/** @type {any} */ (RAMPS)[n]));
const ramp = (/** @type {string} */ n) => { const i = IDX.get(n); if (!i) throw new Error(`outdoor: no ramp ${n}`); return i; };

/** @typedef {{ r: number, t: number, k: string, [x: string]: any }} Stuff */
/** a stuff: ramp, tone of its body, the way its dots are laid, more @returns {Stuff} */
const M = (/** @type {string} */ r, /** @type {number} */ t, k = 'plain', o = {}) => ({ r: ramp(r), t, k, ...o });
/** other tone, other ramp @returns {Stuff} */
const as = (/** @type {Stuff} */ m, /** @type {any} */ o) => ({ ...m, ...o, r: typeof o.r === 'string' ? ramp(o.r) : o.r ?? m.r });
const WOOD = M('TIMBER', 3.2, 'wood', { bw: 0.16, len: 2.4, grey: 0.5 }), GREY = M('DRIFT', 3.1, 'wood', { bw: 0.15, len: 2.2, grey: 0 }), BARK = M('TIMBER', 2.4, 'bark'), CUT = M('SAND', 4, 'rings');
const RUBBLE = M('STONE', 3.1, 'rubble', { cw: 0.34, ch: 0.19 }), ROCK = M('STONE', 3, 'rock'), IRON = M('IRON', 3.3, 'iron', { rust: 0.45 }), STEEL = M('STEEL', 3.6, 'iron', { rust: 0.3 }), TIN = M('STEEL', 4, 'iron', { rust: 0.25 }), RUSTY = M('RUST', 3, 'iron', { rust: 0 });
const SHEET = M('CANVAS', 3.4, 'cloth'), LEAF = M('FOLIAGE', 3, 'leaf'), GRASS = M('GRASS', 3, 'leaf'), STRAW = M('HAY', 3.6, 'straw'), DARK = M('INK', 0.6), SNOW = M('SNOW', 5, 'plain'), SOIL = M('SOIL', 2.6, 'soil'), ROPE = M('SAND', 3.4, 'rope'), BONE = M('BONE', 3.6, 'plain');
const painted = (/** @type {string} */ r, /** @type {number} */ t, under = 'TIMBER', o = {}) => M(r, t, 'paint', { under: ramp(under), ...o });

let gR = 1;
/** the tone of a stuff at u (along its grain), v (across), in whole px of its surface; gR = the ramp of this dot */
function dye(/** @type {Stuff} */ m, /** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ s, /** @type {number} */ sd, /** @type {number} */ wear) {
  let t = m.t; gR = m.r;
  const U = Math.floor(u), V = Math.floor(v);
  switch (m.k) {
    case 'flat': break;
    case 'plain': { const n = h2(Math.floor(U / 3), V >> 1, sd); if (n > 0.9) t += 0.7; else if (n < 0.13) t -= 0.7; break; }
    case 'wood': {
      const bw = Math.max(3, Math.round(m.bw * s)), b = Math.floor(V / bw), i = V - b * bw, n = h2(b, 1, sd), L = m.len * s, e0 = u / L + n * 5, butt = (e0 - Math.floor(e0)) * L < 1;
      if (m.grey && noise(u / (0.5 * s) + 31, v / (0.3 * s), sd + 5) < m.grey * (0.35 + wear)) { gR = ramp('DRIFT'); t -= 0.1; }
      t += (n - 0.5) * 1.5 * (m.vary ?? 1);
      if (!m.solid && i === 0) return t - 1.5;
      if (!m.solid && butt) return t - 1.3;
      const run = 5 + Math.floor(h2(V, 2, sd) * 9), c = Math.floor((U + h2(V, 3, sd) * 40) / run), e = h2(c, V, sd + 1);
      if (e > 0.82) t -= 0.9; else if (e < 0.1) t += 0.8;
      const kx = Math.floor((U + h2(b, 7, sd) * 30) / (0.7 * s)), k = h2(kx, b, sd + 9); if (k > 0.8 && bw > 3) { const du = (U + h2(b, 7, sd) * 30) - (kx + 0.5) * 0.7 * s; if (Math.abs(du) < 1.5 && Math.abs(i - bw / 2) < 1) t -= 1.3; }
      break;
    }
    case 'bark': { const c = Math.floor((U + h2(V, 1, sd) * 17) / 6), e = h2(c, V, sd), b = noise(u / 9, v / 3, sd); if (e > 0.62) t -= 1; else if (e < 0.14) t += 0.9; t += (b - 0.5) * 1.2; if (wear > 0.3 && noise(u / 7, v / 4, sd + 3) > 0.84 - wear * 0.12) { gR = ramp('GRASS'); t += 0.4; } break; }
    case 'rings': { const e = Math.hypot(u, v); t += Math.floor(e / 2) % 2 ? -0.8 : 0; if (h2(Math.floor(Math.atan2(v, u) * 2.2), 0, sd) > 0.85) t -= 1; break; }
    case 'rubble': case 'block': {
      // courses of unequal height, stones of unequal length, each a tone of its own; the joint is a dot wide
      const ch = m.ch * s, cw = m.cw * s, w1 = Math.sin(v / ch * 0.9 + sd) * (m.k === 'block' ? 0 : 0.22), row = Math.floor(v / ch + w1), fv = (v / ch + w1 - row) * ch, off = h2(row, 3, sd) * cw * 3, a = (u + off) / cw;
      let c = Math.floor(a); const j0 = (k) => k + (h2(k, row, sd + 2) - 0.5) * (m.k === 'block' ? 0.15 : 0.62);
      if (a < j0(c)) c--; else if (a >= j0(c + 1)) c++;
      const n = h2(c, row, sd + 4), d = Math.min((a - j0(c)) * cw, (j0(c + 1) - a) * cw);
      t += (n - 0.5) * 2; if (n > 0.86) gR = m.odd ? ramp(m.odd) : ramp('SLATE');
      if (d < 0.8 || fv < 0.9) return t - 1.7;
      if (fv > ch - 1.6) t += 0.6; if (h2(U >> 1, V >> 1, sd + 6) > 0.88) t -= 0.7;
      if (noise(u / 6, v / 5, sd + 8) > 0.9 - wear * 0.22) { gR = ramp('GRASS'); t -= 0.2; }
      break;
    }
    case 'rock': { const n = h2(Math.floor((U + V) / 3), V >> 1, sd), b = noise(u / 8, v / 6, sd); t += (b - 0.5) * 1; if (n > 0.9) t += 0.8; else if (n < 0.14) t -= 0.9; if (m.lichen !== 0 && noise(u / 4 + 9, v / 2.6, sd + 5) * 0.8 + h2(U >> 1, V, sd + 6) * 0.2 > 0.86 - wear * 0.1) { gR = ramp(m.lichen ?? 'CREAM'); t += 0.9; } break; }
    case 'iron': { const n = noise(u / 5, v / 4, sd) * 0.7 + h2(U >> 1, V >> 1, sd + 1) * 0.3; if (m.rust && n > 1 - m.rust * (0.35 + wear * 0.75)) { gR = ramp('RUST'); t += n > 1.1 - m.rust * 0.6 ? -0.6 : 0; } else if (h2(Math.floor(U / 3), V, sd + 2) > 0.94) t += 0.9; break; }
    case 'paint': { const n = noise(u / 6, v / 5, sd), c = h2(U >> 1, V >> 1, sd + 1); if (n * 0.78 + c * 0.22 > 0.98 - wear * 0.3) { gR = m.under; t = 2.6 + c * 0.8; } else if (n < 0.24) t -= 0.7; else if (h2(Math.floor(U / 4), V, sd + 7) > 0.93) t += 0.6; break; }
    case 'cloth': { const f = Math.sin(u / (0.13 * s) + noise(u / 20, v / 16, sd) * 7); t += f > 0.72 ? 0.7 : f < -0.6 ? -0.8 : 0; if (noise(u / 10, v / 8, sd + 3) > 0.82 - wear * 0.1) t -= 0.7; break; }
    case 'straw': { const d = h2(Math.floor(u / (0.5 * s)), 0, sd) > 0.5 ? 1 : -1, c = Math.floor((U + V * d * 0.7) / 3), e = h2(c, V, sd); t += e > 0.78 ? 1.1 : e < 0.3 ? -1.1 : 0; break; }
    case 'leaf': { const e = h2(U >> 1, V >> 1, sd), f = h2((U + 1) >> 1, (V + 1) >> 2, sd + 1); t += e > 0.82 ? 1 : e < 0.2 ? -1 : 0; if (f > 0.9) t += 0.6; break; }
    case 'soil': { const e = h2(Math.floor(U / 3), V >> 1, sd); t += e > 0.84 ? 1 : e < 0.22 ? -1 : 0; if (h2(U >> 1, V >> 1, sd + 3) > 0.96) { gR = ramp('STONE'); t += 1; } break; }
    case 'rope': { const q = (((U + V) % 7) + 7) % 7; t += q < 1 ? -1.3 : q < 4 ? 0.5 : 0; break; }
    case 'slats': { const w = Math.max(3, Math.round(m.bw * s)), i = ((U % w) + w) % w; t += (h2(Math.floor(U / w), 1, sd) - 0.5) * 1.1; if (i === 0) t -= 2; break; }
    case 'glass': { const d = ((U + V) % 13 + 13) % 13; if (d < 2) t += 1.3; else if (d === 3) t += 0.7; break; }
    default: throw new Error(`outdoor: stuff "${m.k}"`);
  }
  return t;
}

// ---- the drawing ground ------------------------------------------------------------------------------------------------------
/** how high the eye stands and how far off, m: what lies below it shows its top. DEEP: tops and flanks a little deeper than a lens would
 * draw them, as sprites do it: at 62 px a true top is a line */
const EYE = 1.74, FAR = 9.4, DEEP = 1.7;
class Art {
  /** @param {number} s px a metre @param {number[]} box metres left, right, up and down of the foot @param {number} seed @param {number} wear @param {number} dist */
  constructor(s, box, seed, wear, dist) {
    this.s = s; this.seed = seed; this.wear = wear; this.dist = dist;
    this.ox = Math.ceil(box[0] * s) + 3; this.oy = Math.ceil(box[2] * s) + 4; this.w = this.ox + Math.ceil(box[1] * s) + 3; this.h = this.oy + Math.ceil(box[3] * s) + 3;
    const n = this.w * this.h;
    this.c = new Uint8Array(n); this.t = new Float32Array(n); this.nx = new Float32Array(n); this.ny = new Float32Array(n); this.g = new Uint16Array(n); this.e = new Uint8Array(n); this.f = new Uint8Array(n);
    this.part = 0; this.held = 0; this.n = 0; this.emis = 0; this.flag = 0; this.yaw = 0; this.cx = 0; this.cz = 0; this.flip = 1; /** the whole is turned round in the end: letters are written backwards, so that they read */ this.mir = false;
    this.feet = [1e9, -1e9];
  }
  /** 0..1, the next one of this thing */
  r() { return h1(this.seed * 7919 + 13 * this.n++); }
  /** between a and b */
  v(/** @type {number} */ a, /** @type {number} */ b) { return a + (b - a) * this.r(); }
  /** one of a list @template T @param {T[]} l @returns {T} */
  pick(l) { return l[Math.min(l.length - 1, Math.floor(this.r() * l.length))]; }
  /** everything in fn is one part: no edge is drawn inside it */
  one(/** @type {() => void} */ fn) { this.part++; this.held++; fn(); this.held--; return this; }
  next() { if (!this.held) this.part++; }
  /** fn with its light in it (emissive 0..255) */
  lit(/** @type {number} */ e, /** @type {() => void} */ fn) { const was = this.emis; this.emis = e; fn(); this.emis = was; return this; }
  X(/** @type {number} */ x) { return this.ox + x * this.s; }
  Y(/** @type {number} */ y) { return this.oy - y * this.s; }
  /** a point of the thing, turned by yaw about cx, cz, seen by the eye */
  at(/** @type {number} */ x, /** @type {number} */ y, z = 0) {
    const c = Math.cos(this.yaw), q = Math.sin(this.yaw), a = x - this.cx, b = z - this.cz, X = this.cx + a * c - b * q, Z1 = this.cz + a * q + b * c, k = this.dist / (this.dist + Z1 * DEEP);
    return [this.ox + X * k * this.s, this.oy - EYE * this.s + (EYE - y) * this.s * k];
  }
  set(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ r, /** @type {number} */ t, nx = 0, ny = 0) {
    if (x < 0 || y < 0 || x >= this.w || y >= this.h) return;
    const i = y * this.w + x; this.c[i] = r; this.t[i] = t; this.nx[i] = nx; this.ny[i] = ny; this.g[i] = this.part; this.e[i] = this.emis; this.f[i] = this.flag;
  }
  has(/** @type {number} */ x, /** @type {number} */ y) { return x >= 0 && y >= 0 && x < this.w && y < this.h && this.c[y * this.w + x] !== 0; }
  cut(/** @type {number} */ x, /** @type {number} */ y) { if (x >= 0 && y >= 0 && x < this.w && y < this.h) this.c[y * this.w + x] = 0; }
  /** a block of dots: x, y in metres, then dots */
  dot(/** @type {number} */ x, /** @type {number} */ y, /** @type {Stuff} */ m, dx = 0, dy = 0, w = 1, h = 1) {
    this.next(); const a = Math.round(this.X(x)) + dx, b = Math.round(this.Y(y)) + dy;
    for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) this.set(a + i, b + j, m.r, m.t);
    return this;
  }
  /** px polygon filled; uv(x, y) → [u, v] px */
  fill(/** @type {number[][]} */ P, /** @type {Stuff} */ m, /** @type {(x: number, y: number) => number[]} */ uv, nx = 0, ny = 0, /** @type {number} */ sd = this.seed, dt = 0) {
    this.next();
    let lo = 1e9, hi = -1e9; for (const p of P) { lo = Math.min(lo, p[1]); hi = Math.max(hi, p[1]); }
    const thin = hi - lo < 1.6;
    for (let y = thin ? Math.round((lo + hi) / 2 - 0.5) : Math.max(0, Math.ceil(lo - 0.5)); y <= (thin ? Math.round((lo + hi) / 2 - 0.5) : Math.min(this.h - 1, Math.ceil(hi - 0.5) - 1)); y++) {
      const xs = [], Y = thin ? (lo + hi) / 2 : y + 0.5;
      if (thin) { xs.push(Math.min(...P.map((p) => p[0])), Math.max(...P.map((p) => p[0]))); } else {
        for (let i = 0; i < P.length; i++) { const a = P[i], b = P[(i + 1) % P.length]; if ((a[1] <= Y) !== (b[1] <= Y)) xs.push(a[0] + (b[0] - a[0]) * (Y - a[1]) / (b[1] - a[1])); }
        xs.sort((a, b) => a - b);
      }
      for (let k = 0; k + 1 < xs.length; k += 2) for (let x = Math.ceil(xs[k] - 0.5); x <= Math.max(Math.ceil(xs[k] - 0.5), Math.ceil(xs[k + 1] - 0.5) - 1); x++) { const q = uv(x + 0.5, Y), t = dye(m, q[0], q[1], this.s, sd, this.wear); this.set(x, y, gR, t + dt, nx, ny); }
    }
    return this;
  }
  /** a flat shape facing us: points [x, y] m */
  poly(/** @type {number[][]} */ P, /** @type {Stuff} */ m, /** @type {any} */ o = {}) {
    const c = Math.cos(o.turn ?? 0), q = Math.sin(o.turn ?? 0), x0 = this.X(P[0][0]), y0 = this.Y(P[0][1]);
    return this.fill(P.map((p) => [this.X(p[0]), this.Y(p[1])]), m, (x, y) => [(x - x0) * c - (y - y0) * q, (x - x0) * q + (y - y0) * c], o.nx ?? 0, o.ny ?? 0, o.seed ?? this.seed + this.part, o.dt ?? 0);
  }
  rect(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {Stuff} */ m, o = {}) { return this.poly([[x, y + h], [x + w, y + h], [x + w, y], [x, y]], m, o); }
  /** a flat face in space: corner, its two sides [x, y, z] m; grain: 'u' | 'v' */
  face(/** @type {number[]} */ p, /** @type {number[]} */ a, /** @type {number[]} */ b, /** @type {Stuff} */ m, /** @type {any} */ o = {}) {
    const q = (/** @type {number} */ i, /** @type {number} */ j) => this.at(p[0] + a[0] * i + b[0] * j, p[1] + a[1] * i + b[1] * j, (p[2] ?? 0) + (a[2] ?? 0) * i + (b[2] ?? 0) * j);
    const P = (o.poly ?? [[0, 0], [1, 0], [1, 1], [0, 1]]).map((/** @type {number[]} */ k) => q(k[0], k[1])), A = q(0, 0), B = q(1, 0), C = q(0, 1), lu = Math.hypot(a[0], a[1], a[2] ?? 0) * this.s, lv = Math.hypot(b[0], b[1], b[2] ?? 0) * this.s;
    const ux = B[0] - A[0], uy = B[1] - A[1], vx = C[0] - A[0], vy = C[1] - A[1], det = ux * vy - uy * vx || 1e-6;
    const uv = (/** @type {number} */ x, /** @type {number} */ y) => { const X = x - A[0], Y = y - A[1], i = (X * vy - Y * vx) / det * lu, j = (ux * Y - uy * X) / det * lv; return o.grain === 'v' ? [j, i] : [i, j]; };
    return this.fill(P, m, uv, o.nx ?? 0, o.ny ?? 0, o.seed ?? this.seed + this.part, o.dt ?? 0);
  }
  /** a box: x, z the middle of its foot; its faces that we see. o: yaw, top, side (stuffs), lid: false, grain of front, side, top */
  box(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {number} */ d, /** @type {Stuff} */ m, /** @type {any} */ o = {}) {
    const z = o.z ?? 0, was = [this.yaw, this.cx, this.cz], yaw = o.yaw; if (yaw !== undefined) { this.yaw = yaw; this.cx = x; this.cz = z; }
    const Y = this.yaw, sd = o.seed ?? this.seed + this.part * 3, x0 = x - w / 2, z0 = z - d / 2, n = (/** @type {number} */ a) => [Math.cos(a) * 0.8, 0];
    this.next(); this.held++; const g = this.part;
    const sides = [
      { p: [x0, y, z0], a: [w, 0, 0], ang: Y - Math.PI / 2, m, gr: o.grain ?? 'u', dt: 0 }, { p: [x0 + w, y, z0], a: [0, 0, d], ang: Y, m: o.side ?? m, gr: o.grain2 ?? o.grain ?? 'u', dt: -0.9 },
      { p: [x0 + w, y, z0 + d], a: [-w, 0, 0], ang: Y + Math.PI / 2, m, gr: o.grain ?? 'u', dt: 0 }, { p: [x0, y, z0 + d], a: [0, 0, -d], ang: Y + Math.PI, m: o.side ?? m, gr: o.grain2 ?? o.grain ?? 'u', dt: 0.35 }];
    for (const q of sides) { const A = this.at(q.p[0], y, q.p[2]), B = this.at(q.p[0] + q.a[0], y, q.p[2] + q.a[2]); if (B[0] - A[0] < 0.8) continue; this.face(q.p, q.a, [0, h, 0], q.m, { nx: n(q.ang)[0], grain: q.gr, seed: sd + Math.round(q.ang * 3), dt: q.dt }); }
    if (o.lid !== false && y + h < EYE) { const was2 = this.flag; this.flag |= 2; this.face([x0, y + h, z0], [w, 0, 0], [0, 0, d], o.top ?? m, { ny: -0.75, grain: o.gtop ?? 'u', seed: sd + 9, dt: 0.55 }); this.flag = was2; }
    this.held--; this.part = Math.max(g, this.part);
    if (yaw !== undefined) { [this.yaw, this.cx, this.cz] = was; }
    return this;
  }
  /** a round member from a to b in the plane of the picture: pole, limb, trunk. r0, r1 m */
  rod(/** @type {number} */ xa, /** @type {number} */ ya, /** @type {number} */ xb, /** @type {number} */ yb, /** @type {number} */ r0, /** @type {number} */ r1, /** @type {Stuff} */ m, /** @type {any} */ o = {}) {
    this.next(); const sd = o.seed ?? this.seed + this.part, s = this.s, ax = this.X(xa), ay = this.Y(ya), bx = this.X(xb), by = this.Y(yb), L = Math.hypot(bx - ax, by - ay) || 1, ux = (bx - ax) / L, uy = (by - ay) / L, R0 = Math.max(0.55, r0 * s), R1 = Math.max(0.55, (r1 ?? r0) * s), R = Math.max(R0, R1), bend = (o.bend ?? 0) * s;
    for (let y = Math.floor(Math.min(ay, by) - R - Math.abs(bend)); y <= Math.max(ay, by) + R + Math.abs(bend); y++) for (let x = Math.floor(Math.min(ax, bx) - R - Math.abs(bend)); x <= Math.max(ax, bx) + R + Math.abs(bend); x++) {
      const X = x + 0.5 - ax, Y = y + 0.5 - ay, a = X * ux + Y * uy; if (a < -0.2 || a > L + 0.2) continue;
      const k = clamp(a / L, 0, 1), rr = (R0 + (R1 - R0) * k) * (o.rough ? 1 - o.rough * h2(Math.floor(a / 3), 5, sd) : 1), d = -X * uy + Y * ux - bend * 4 * k * (1 - k); if (Math.abs(d) > rr) continue;
      const e = d / rr, sx = -uy * e, sy = ux * e, t = dye(m, a, Math.asin(clamp(e, -1, 1)) * rr + rr * 2, s, sd, this.wear), lightSide = -(sx * 0.45 + sy * 0.9);
      this.set(x, y, gR, t + (rr > 1.3 ? (lightSide > 0.5 ? 0.7 : lightSide < -0.45 ? -0.9 : 0) : 0) + (o.dt ?? 0), sx * 0.8, sy * 0.8);
    }
    return this;
  }
  /** an ellipse: cut end, lid, hole. rx, ry m */
  disc(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ rx, /** @type {number} */ ry, /** @type {Stuff} */ m, /** @type {any} */ o = {}) {
    this.next(); const sd = o.seed ?? this.seed + this.part, cx = this.X(x), cy = this.Y(y), A = Math.max(0.6, rx * this.s), B = Math.max(0.5, ry * this.s);
    for (let j = Math.floor(cy - B); j <= cy + B; j++) for (let i = Math.floor(cx - A); i <= cx + A; i++) {
      const u = (i + 0.5 - cx) / A, v = (j + 0.5 - cy) / B, e = u * u + v * v; if (e > 1 || (o.hole && e < o.hole * o.hole) || (o.arc && !o.arc(Math.atan2(-v, u)))) continue;
      const t = dye(m, u * A, v * Math.max(B, o.flat ? A : B), this.s, sd, this.wear); this.set(i, j, gR, t + (o.dt ?? 0), o.nx ?? (o.round ? u * 0.8 : 0), o.ny ?? (o.round ? v * 0.8 : 0));
    }
    return this;
  }
  /** how high an ellipse lying at height y looks, as a share of its width */
  tilt(/** @type {number} */ y) { return clamp((EYE - y) / this.dist * DEEP, 0, 0.45); }
  /** a standing round body. o: r2 (at the top), belly, top: stuff | false, hollow: stuff of the dark inside, rim m */
  drum(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ r0, /** @type {number} */ h, /** @type {Stuff} */ m, /** @type {any} */ o = {}) {
    this.next(); this.held++; const sd = o.seed ?? this.seed + this.part, s = this.s, cx = this.X(x), r2 = o.r2 ?? r0, sag0 = this.tilt(y), sag1 = this.tilt(y + h), yb = this.Y(y), yt = this.Y(y + h), R = Math.max(r0, r2, r0 * (1 + (o.belly ?? 0))) * s;
    for (let j = Math.floor(yt); j <= yb + R * sag0; j++) for (let i = Math.floor(cx - R); i <= cx + R; i++) {
      let k = clamp((yb - j - 0.5) / (yb - yt || 1), 0, 1), e = 0, rr = 1, dy = 0;
      for (let q = 0; q < 3; q++) { rr = (r0 + (r2 - r0) * k) * (1 + (o.belly ?? 0) * 4 * k * (1 - k)) * s; e = (i + 0.5 - cx) / rr; if (Math.abs(e) >= 1) break; dy = Math.sqrt(1 - e * e) * rr * (sag0 + (sag1 - sag0) * k); k = (yb - (j + 0.5 - dy)) / (yb - yt || 1); }
      if (Math.abs(e) >= 1 || k < 0 || k > 1) continue;
      const along = k * h * s, round = Math.asin(e) * rr + rr * 2, t = o.grain === 'v' ? dye(m, along, round, s, sd, this.wear) : dye(m, round, along, s, sd, this.wear);
      this.set(i, j, gR, t + (e < -0.82 ? -0.3 : e < -0.35 ? 0.5 : e > 0.7 ? -1.1 : e > 0.35 ? -0.5 : 0), e * 0.85, 0);
    }
    const f = this.flag;
    if (o.top !== false) { this.flag |= 2; this.disc(x, y + h, r2, r2 * sag1, o.top ?? m, { ny: -0.75, flat: true, dt: 0.6, seed: sd + 1 }); }
    if (o.hollow) { this.flag = 1; const q = o.rim ?? 0.05; this.disc(x, y + h - q * 0.3, r2 - q, Math.max((r2 - q) * sag1 - 0.012, 0.02), o.hollow, { dt: 0 }); }
    this.flag = f; this.held--;
    return this;
  }
  /** a soft heap of lumps: bush, hay, drift. P: [x, y, r] m each, drawn back to front; flatY: its foot is cut there */
  lumps(/** @type {number[][]} */ P, /** @type {Stuff} */ m, /** @type {any} */ o = {}) {
    this.next(); const sd = o.seed ?? this.seed + this.part, s = this.s, sq = o.squash ?? 0.85, rag = o.rag ?? 0.5;
    for (const p of P) {
      const cx = this.X(p[0]), cy = this.Y(p[1]), r = Math.max(1.2, p[2] * s), b = Math.floor(this.Y(o.foot ?? 0));
      for (let j = Math.floor(cy - r * sq - 1); j <= Math.min(cy + r * sq + 1, b - 1); j++) for (let i = Math.floor(cx - r - 1); i <= cx + r + 1; i++) {
        const u = (i + 0.5 - cx) / r, v = (j + 0.5 - cy) / (r * sq), e = Math.hypot(u, v) + (h2(i >> 1, j >> 1, sd) - 0.5) * rag; if (e > 1) continue;
        const l = -(u * 0.5 + v * 0.95) + (h2((i + 1) >> 1, j >> 1, sd + 2) - 0.5) * 0.5, t = dye(m, i, j, s, sd, this.wear);
        this.set(i, j, gR, t + (l > 0.55 ? 1.1 : l > 0.1 ? 0.2 : l > -0.4 ? -0.6 : -1.4), clamp(u, -1, 1) * 0.7, clamp(v, -1, 1) * 0.7);
      }
    }
    return this;
  }
  /** a stone in planes: a lid that takes the sky, a face, a shaded side; x its middle, w, h m */
  stone(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {Stuff} */ m, /** @type {any} */ o = {}) {
    this.next(); const sd = o.seed ?? Math.floor(this.r() * 9999), s = this.s, W = Math.max(3, w * s), H = Math.max(2, h * s), x0 = this.X(x) - W / 2, b = this.Y(y), q = (/** @type {number} */ i) => h2(i, 7, sd);
    const P = [[0, 0.1 + q(1) * 0.16], [0.08 + q(2) * 0.1, 0.52 + q(3) * 0.3], [0.28 + q(4) * 0.16, 0.9 + q(5) * 0.1], [0.58 + q(6) * 0.14, 0.82 + q(7) * 0.18], [0.84 + q(8) * 0.08, 0.5 + q(9) * 0.24], [1, 0.08 + q(10) * 0.2]], ridge = 0.5 + 0.24 * q(11), lid = 0.18 + 0.14 * q(12), crack = 0.2 + q(13) * 0.5, big = W > 44; /* a big one is broken rock: the turn into the shade steps, and ledges cross it */
    for (let i = Math.floor(x0); i < x0 + W; i++) {
      const k = clamp((i + 0.5 - x0) / W, 0, 1); let a = 0; while (a < 4 && P[a + 1][0] < k) a++;
      const f = clamp((k - P[a][0]) / (P[a + 1][0] - P[a][0] || 1), 0, 1), top = b - (P[a][1] + (P[a + 1][1] - P[a][1]) * f) * H;
      for (let j = Math.ceil(top - 0.5); j < b; j++) {
        const d = (j - top) / H, v = (b - j) / H, row = Math.floor((v * H + 3 * q(20)) / (4 + 3 * q(21))), jag = big ? (h2(row, 31, sd) - 0.5) * 0.3 : 0, side = k - ridge - jag > (v - 0.55) * (big ? -0.12 : 0.34), ledge = big && !side && h2(row, 32, sd) > 0.45 && h2(row, 33, sd) * 0.5 < k && k < h2(row, 33, sd) * 0.5 + 0.34 && Math.floor((v * H + 3 * q(20)) % (4 + 3 * q(21))) < 1, l = lid * (1 - 0.6 * k) * (1 + 0.3 * Math.sin(k * 9 + sd)), up = d < l && !(k < 0.1), cr = Math.abs(k - crack - (v - 0.5) * 0.3 * (q(14) - 0.5)) * W < 0.6 && v < 0.75 && q(15) > 0.35;
        const t = dye(m, i - x0, b - j, s, sd, this.wear); this.flag = up ? 2 : 0;
        this.set(i, j, gR, t + (up ? 1 : side ? (big && k - ridge - jag < 0.14 ? -0.7 : -1.2) : ledge ? -1.1 : 0) - (cr && !up ? 1.1 : 0) - (v < 0.12 ? 0.6 : 0), up ? -0.15 : side ? 0.7 : -0.35, up ? -0.8 : 0.05);
      }
    }
    this.flag = 0; return this;
  }
  /** a line of whole dots through points [x, y] m; w dots thick */
  line(/** @type {number[][]} */ P, /** @type {Stuff} */ m, w = 1, /** @type {any} */ o = {}) {
    this.next(); let n = 0;
    for (let i = 0; i + 1 < P.length; i++) {
      const ax = Math.round(this.X(P[i][0])), ay = Math.round(this.Y(P[i][1])), bx = Math.round(this.X(P[i + 1][0])), by = Math.round(this.Y(P[i + 1][1])), L = Math.max(Math.abs(bx - ax), Math.abs(by - ay), 1), flat = Math.abs(bx - ax) > Math.abs(by - ay);
      for (let k = i ? 1 : 0; k <= L; k++, n++) for (let q = 0; q < w; q++) { const t = dye(m, n, q, this.s, this.seed + this.part, this.wear); this.set(Math.round(ax + (bx - ax) * k / L) + (flat ? 0 : q), Math.round(ay + (by - ay) * k / L) + (flat ? q : 0), gR, t + (o.dt ?? 0) - (q && w > 1 ? 0.5 : 0), 0, 0); }
    }
    return this;
  }
  /** a rope, wire or chain that hangs between two points */
  hang(/** @type {number} */ xa, /** @type {number} */ ya, /** @type {number} */ xb, /** @type {number} */ yb, /** @type {number} */ sag, /** @type {Stuff} */ m, w = 1) { const P = []; for (let i = 0; i <= 10; i++) { const k = i / 10; P.push([xa + (xb - xa) * k, ya + (yb - ya) * k - sag * 4 * k * (1 - k)]); } return this.line(P, m, w); }
  /** letters 3 x 5 dots; centred on x, its top at y m; too small to read: a worn stroke in its place */
  text(/** @type {string} */ str, /** @type {number} */ x, /** @type {number} */ y, /** @type {Stuff} */ m, o = {}) {
    this.next(); const w = font.measure(str, font.FONT_TINY), X = Math.round(this.X(x) - w / 2), Y = Math.round(this.Y(y));
    if (this.s < 24) { for (let i = 0; i < w * this.s / 36; i += 1) if (h2(i >> 1, 3, this.seed) > 0.25) this.set(Math.round(this.X(x) - w * this.s / 72) + i, Y + 1, m.r, m.t); return this; }
    font.stampText(/** @type {any} */ ({ put: (/** @type {number} */ a0, /** @type {number} */ b) => { const a = this.mir ? 2 * X + w - 1 - a0 : a0, i = b * this.w + a, g = this.g[i] || this.part; if (h2(a, b, this.seed + 3) > (/** @type {any} */ (o).worn ?? 0) * 0.3) { this.set(a, b, m.r, m.t, this.nx[i], this.ny[i]); if (this.c[i]) this.g[i] = g; } } }), str, X, Y, { font: font.FONT_TINY, color: 0 });
    return this;
  }
  /** blades out of the ground between x0 and x1 */
  blades(/** @type {number} */ x0, /** @type {number} */ x1, /** @type {number} */ h, /** @type {Stuff} */ m, n = 6, y = 0) {
    if (/** @type {any} */ (this).bed === 'snow' && m.r === GRASS.r) { m = M('HAY', 2.3, 'flat'); n = Math.ceil(n / 3); } else if (/** @type {any} */ (this).bed === 'paved' && m.r === GRASS.r) n = Math.ceil(n / 3);
    this.next(); for (let i = 0; i < n; i++) { const a = this.v(x0, x1), l = h * this.v(0.45, 1), b = (this.r() - 0.5) * l * 0.9; this.line([[a, y], [a + b * 0.3, y + l * 0.6], [a + b, y + l]], m, 1, { dt: (this.r() - 0.5) * 1.6 }); }
    return this;
  }

  // ---- what every thing gets in the end ----
  /** the edges that catch the sky, the line of shade one part throws on the next, the damp foot, the bed it stands in */
  finish(/** @type {any} */ o) {
    const { w, h, c, t, g, f, ny } = this, n = w * h, T = Float32Array.from(t), bed = o.bed, foot = this.oy;
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
      const i = y * w + x; if (!c[i] || this.e[i] || (f[i] & 1)) continue;
      const up = y && c[i - w] ? g[i - w] : 0, dn = y < h - 1 && c[i + w] ? g[i + w] : 0, a = g[i], lf = x && c[i - 1] ? g[i - 1] : 0, rt = x < w - 1 && c[i + 1] ? g[i + 1] : 0;
      if (up !== a && (!up || up < a)) T[i] += 0.75; else if (up > a && !this.e[i - w]) T[i] -= 1.05;
      if (dn !== a && (!dn || dn < a)) T[i] -= 0.5;
      if (rt > a || (rt !== a && !rt)) T[i] -= 0.35; if (!lf) T[i] += 0.2;
      const up2 = foot - y; if (up2 > 0 && up2 <= 5 && bed !== 'none') T[i] -= (6 - up2) * 0.14 + (h2(x >> 1, y, this.seed) > 0.6 ? 0.4 : 0);
    }
    t.set(T);
    if (bed === 'snow' && o.snow !== false) this.cap(ramp('SNOW'), 5.1, 3); else if (bed === 'sand') this.cap(ramp('SAND'), 4.6, 1);
    for (let i = 0; i < n; i++) if (c[i] && y0(i, w) < foot && !(f[i] & 4)) { const x = i % w; if (y0(i, w) > foot - 4) { this.feet[0] = Math.min(this.feet[0], x); this.feet[1] = Math.max(this.feet[1], x); } }
    void ny; return this;
  }
  /** what fell from the sky lies on every run that looks up */
  cap(/** @type {number} */ r, /** @type {number} */ tone, /** @type {number} */ thick) {
    const { w, h, c, t, f, g, oy } = this, put = [];
    for (let y = 1; y < Math.min(h, oy); y++) for (let x = 0; x < w; x++) {
      const i = y * w + x; if (!c[i] || this.e[i] || (f[i] & 8)) continue;
      if (f[i] & 2) { put.push([x, y, 0]); continue; }
      if (c[i - w]) continue;
      let a = 0, b = 0; while (a < 9 && c[i - a - 1] && x - a > 0 && !(c[i - a - 1 - w])) a++; while (b < 9 && x + b + 1 < w && c[i + b + 1] && !(c[i + b + 1 - w])) b++;
      const d = Math.min(a, b), L = a + b + 1; if (L < 3 && h2(x, y, this.seed) > 0.35) continue;
      const k = Math.min(thick, L < 4 ? 1 : 1 + (d > 0 ? 1 : 0) + (d > 2 ? 1 : 0)); for (let q = 0; q < k; q++) put.push([x, y - q, q === k - 1 ? 0.6 : 0]);
      if (L > 5 && h2(x >> 1, y, this.seed + 1) > 0.7 && thick > 1) put.push([x, y + 1, -0.9]);
    }
    for (const [x, y, d] of put) { const i = y * w + x; if (y < 0) continue; c[i] = r; t[i] = tone + d + (h2(x >> 1, y, this.seed + 2) > 0.85 ? -0.7 : 0); this.nx[i] = 0; this.ny[i] = -0.7; this.e[i] = 0; if (!g[i]) g[i] = 1; f[i] = 0; }
  }
  /** grass, drift, sand, pebbles round the foot; and the dark line under it */
  settle(/** @type {any} */ o) {
    const [a, b] = this.feet, bed = o.bed; if (b < a || bed === 'none') return this;
    const s = this.s, x0 = (a - this.ox) / s, x1 = (b + 1 - this.ox) / s, W = x1 - x0, y = this.oy;
    const und = /** @type {any} */ ({ grass: ['GRASS', 0.3], snow: ['SNOW', 1.6], sand: ['SAND', 1.2], soil: ['SOIL', 0.3], paved: ['INK', 0.6] })[bed] ?? ['INK', 0.4], R0 = ramp(und[0]);
    for (let x = a - 2; x <= b + 2 + Math.round(0.06 * s); x++) for (let j = 0; j < 2; j++) { const in0 = x >= a && x <= b, hole = !this.near(x, y - 1, 3); if (this.has(x, y + j) || hole || (j === 1 && (!in0 || h2(x >> 2, 7, this.seed) < 0.45)) || (!in0 && h2(x >> 1, 8, this.seed) < 0.5)) continue; const i = (y + j) * this.w + x; if (x < 0 || x >= this.w) continue; this.part = 0; this.set(x, y + j, R0, und[1]); this.g[i] = 1; }
    if (o.dress === false) return this;
    this.part = 60000; const k = Math.max(1, Math.round(W * 2.2));
    if (bed === 'grass' || bed === 'soil') {
      const G = bed === 'grass' ? GRASS : M('GRASS', 2.4, 'leaf');
      for (let i = 0; i < (bed === 'grass' ? k + 2 : Math.ceil(k / 2)); i++) { const e = this.r(), at = e < 0.34 ? x0 + this.v(-0.12, 0.08) : e < 0.68 ? x1 + this.v(-0.08, 0.14) : this.v(x0, x1); if (!this.near(Math.round(this.X(at)), y - 1, 4)) continue; this.blades(at - 0.07, at + 0.07, this.v(0.08, bed === 'grass' ? 0.24 : 0.13), as(G, { t: this.v(1.7, 3.3) }), 2 + Math.floor(this.r() * 3), -0.02); }
      if (bed === 'soil') for (let i = 0; i < k; i++) this.dot(this.v(x0 - 0.15, x1 + 0.2), -0.01, M('STONE', this.v(1.8, 3.4)), 0, 0, 1 + Math.floor(this.r() * 2), 1);
    } else if (bed === 'snow' || bed === 'sand') {
      const m = bed === 'snow' ? as(SNOW, { t: 4.7 }) : M('SAND', 3.9, 'plain'), lee = this.r() > 0.5 ? 1 : -1;
      for (const q of [-1, 1]) { const at = q < 0 ? x0 : x1, big = q === lee ? 1 : 0.5, L = this.v(0.16, 0.34) * big, hh = this.v(0.07, 0.15) * big * (bed === 'sand' ? 0.6 : 1); if (!this.near(Math.round(this.X(at - q * 0.04)), y - 1, 4)) continue; this.poly([[at - L, -0.03], [at - L * 0.4, hh * 0.7], [at, hh], [at + L * 0.5, hh * 0.5], [at + L, -0.03]], m, { ny: -0.5 }); }
    }
    return this;
  }
  /** is there something within d dots of x on row y or the one above? */
  near(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ d) { for (let i = -d; i <= d; i++) if (this.has(x + i, y) || this.has(x + i, y - 1) || this.has(x + i, y - 2)) return true; return false; }
  /** as a PixelBuf @param {number} z */
  buf(z, flip = false) {
    const pb = new PixelBuf(this.w, this.h); pb.brush({ z, occ: 0, emis: 0, ztest: false, mat: PLAIN });
    for (let y = 0; y < this.h; y++) for (let x = 0; x < this.w; x++) {
      const i = y * this.w + (flip ? this.w - 1 - x : x), xi = flip ? this.w - 1 - x : x; if (xi < 0 || xi >= this.w || !this.c[i]) continue;
      const R = LUT[this.c[i] - 1], k = clamp(Math.round(this.t[i]), 0, R.length - 1);
      pb.brush({ nx: clamp(flip ? -this.nx[i] : this.nx[i], -1, 1), ny: clamp(this.ny[i], -1, 1), emis: this.e[i], occ: 0 }); pb.put(x, y, R[k]);
    }
    return pb;
  }
}
/** edges are drawn here, so the engine's rim stays off: on rails, wires and blades it is a white line */
const PLAIN = { rim: false, cast: false };
const y0 = (/** @type {number} */ i, /** @type {number} */ w) => Math.floor(i / w);

// ---- from a drawing to an entry of the table -----------------------------------------------------------------------------------
const PX = 62 / 1.75;
const BEDS = /** @type {Record<string, string>} */ ({ blizzard: 'snow', polar_night: 'snow', sandstorm: 'sand' });
/** share of full size a lane has; before paint() knows better, by a plain perspective */
const scaleOf = (/** @type {any} */ o) => o._k ?? FAR / Math.max(1.5, FAR + (o.depth ?? 0));
/** live px of a PixelBuf: runs of one colour @param {any} pb */
function runsOf(pb) {
  const out = /** @type {number[]} */ ([]), a = pb.albedo, u = pb.aux;
  for (let y = 0; y < pb.h; y++) for (let x = 0; x < pb.w;) {
    const i = (y * pb.w + x) * 4; if (!u[i]) { x++; continue; }
    let e = x + 1; const same = (/** @type {number} */ k) => u[k] && a[k] === a[i] && a[k + 1] === a[i + 1] && a[k + 2] === a[i + 2] && u[k + 1] === u[i + 1] && u[k + 2] === u[i + 2] && u[k + 3] === u[i + 3];
    while (e < pb.w && same((y * pb.w + e) * 4)) e++;
    out.push(x, y, e - x, (a[i] << 16) | (a[i + 1] << 8) | a[i + 2], u[i + 2] | (u[i + 3] << 8), u[i + 1]); x = e;
  }
  return out;
}
/**
 * @typedef {{ size: number[], box: number[], states: Record<string, any>, art: (A: Art, o: any, v: any) => void, live?: (D: any, t: number, o: any, v: any) => void,
 *   lamps?: (o: any, v: any) => any[], mark?: number[], seat?: number[], ramps?: string[], bed?: string, dress?: boolean, snow?: boolean }} Def
 */
/** the table entry of a thing. size: px beside the hero · box: metres left, right, up, down · states: name → what art gets (a number can be passed through) @param {Def} q */
function thing(q) {
  const first = Object.keys(q.states)[0], tint = [...(q.ramps ?? []).map((n) => /** @type {any} */ (RAMPS)[n])];
  const valueOf = (/** @type {any} */ o, /** @type {string} */ s) => { if (!Object.hasOwn(q.states, s)) throw new Error(`${o.kind}: no state "${s}" (have: ${Object.keys(q.states).join(' ')})`); return q.states[s]; };
  const draw1 = (/** @type {any} */ o, /** @type {any} */ v, /** @type {any} */ L) => {
    const A = new Art(L.s, q.box, o.seed, o.wear ?? 0.25 + 0.5 * h1(o.seed + 77), L.dist), bed = o.bed ?? q.bed ?? L.bed;
    /** @type {any} */ (A).bed = bed; A.mir = !!o.flip; q.art(A, o, v); const p = { ...o, bed, snow: o.snow ?? q.snow, dress: o.dress ?? q.dress }; A.finish(p); A.settle(p);
    return { A, pb: A.buf(L.z, !!o.flip), ox: o.flip ? A.w - A.ox : A.ox };
  };
  const stepsOf = (/** @type {any} */ o, /** @type {any} */ clock) => {
    const list = [{ t: -1, over: 0, v: valueOf(o, o.state ?? first), state: o.state ?? first }];
    for (const c of o.then ?? []) list.push({ t: clock ? clock.at(c.p, c.f ?? 0) : c.t ?? 0, over: c.over ?? 1.2, v: valueOf(o, c.state), state: c.state });
    return list.sort((a, b) => a.t - b.t);
  };
  /** which value holds at t, in eighths of a move */
  const now = (/** @type {any[]} */ L, /** @type {number} */ t) => { let i = 0; while (i + 1 < L.length && L[i + 1].t <= t) i++; const a = L[i - 1], b = L[i]; if (!a || typeof a.v !== 'number' || typeof b.v !== 'number' || t >= b.t + b.over) return { v: b.v, key: `${i}` }; const u = clamp((t - b.t) / b.over, 0, 1), e = Math.round(u * u * (3 - 2 * u) * 8) / 8; return { v: a.v + (b.v - a.v) * e, key: `${i}:${e}` }; };
  return {
    size: q.size, states: Object.keys(q.states), ...(q.seat ? { seat: q.seat, /* the same in cm, for lanes and rooms where a person is not 62 px */ seatCm: [Math.round(q.seat[0] / PX * 100), Math.round(-q.seat[1] / PX * 100)] } : {}), ...(tint.length ? { ramps: tint } : {}),
    paint(/** @type {any} */ ctx, /** @type {any} */ o) {
      o.seed ??= 1; const lane = ctx.lane ?? ctx.laneOf?.(o.depth ?? 0) ?? { depth: o.depth ?? 0, size: 62, scale: 1, p: 1, y: o.y }, deep = lane.depth ? 1 : 0, sp = deep ? ctx.space : null;
      const s = sp ? sp.ppm * sp.lane / (sp.lane + lane.depth) : PX * (lane.size / 62);
      const L = { s, dist: FAR + (lane.depth ?? 0), bed: BEDS[ctx.grade] ?? 'soil', z: deep ? clamp(lane.z ?? Z.PROP, 0.05, 0.96) : o.z ?? Z.PROP };
      Object.defineProperty(o, '_k', { value: s / PX, writable: true, configurable: true }); Object.defineProperty(o, '_p', { value: lane.p ?? 1, writable: true, configurable: true }); Object.defineProperty(o, '_z', { value: L.z, writable: true, configurable: true });
      const live = !!o.then?.length || o.p !== undefined || (deep && !sp), steps = stepsOf(o, ctx.clock), frames = new Map();
      Object.defineProperty(o, '_live', { value: live ? { frames, steps, get: (/** @type {any} */ q1) => { let f = frames.get(q1.key); if (!f) { const d = draw1(o, q1.v, L); f = { runs: runsOf(d.pb), ox: d.ox, oy: d.A.oy }; frames.set(q1.key, f); } return f; } } : { steps }, writable: true, configurable: true });
      if (live) return;
      const { A, pb, ox } = draw1(o, steps[steps.length - 1].v, L);
      if (sp) { const k = A.s; sp.sprite({ x: sp.X(o.x) + (A.w / 2 - ox) / k, y: -(A.h - A.oy) / k, z: sp.lane + lane.depth, w: A.w / k, h: A.h / k, paint: (/** @type {any} */ to) => { to.blit(pb, 0, 0); } }); return; }
      const X0 = Math.round(o.x) - ox, Y0 = Math.round(o.y) - A.oy, keep = ctx.bake?.keep; ctx.L.surface.blit(pb, X0, Y0);
      // (the bake joins strokes of one dot and lone dots into what lies round them: letters, wires and blades are meant as they are)
      if (keep) for (let y = 0; y < pb.h; y++) for (let x = 0; x < pb.w; x++) if (A.c[y * A.w + (o.flip ? A.w - 1 - x : x)]) keep(X0 + x, Y0 + y);
    },
    draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ o) {
      const L = o._live; if (!L || (!L.frames && !q.live)) return;
      const X = Math.round(o.x * (o._p ?? 1)), Y = Math.round(o.y), v = now(L.steps, t);
      if (L.frames) {
        const f = L.get(v), b = r.batch.style({ z: o._z, occ: 0, emis: 0, outline: null, mat: materialId(PLAIN) }); let e = 0;
        for (let i = 0; i < f.runs.length; i += 6) { if (f.runs[i + 5] !== e) { e = f.runs[i + 5]; b.style({ emis: e }); } b.facet(X - f.ox + f.runs[i], Y - f.oy + f.runs[i + 1], f.runs[i + 2], 1, f.runs[i + 3], f.runs[i + 4]); }
        b.style({ emis: 0 });
        if (q.lamps) for (const l of q.lamps(o, v.v)) addSetLight(r, { ...l, x: X + l.x * PX * o._k * (o.flip ? -1 : 1), y: Y - l.y * PX * o._k, radius: l.radius && l.radius * o._k, id: `${o.id}_${Math.round(l.x * 9)}` }, t);
      }
      q.live?.(penOf(r, X, Y, o), t, o, v.v);
    },
    ...(q.lamps ? { lights: (/** @type {any} */ o) => { if (o.then?.length || o.p !== undefined) return []; const k = PX * scaleOf(o); return /** @type {any} */ (q.lamps)(o, valueOf(o, o.state ?? first)).map((/** @type {any} */ l) => ({ ...l, x: o.x + (l.x * k * (o.flip ? -1 : 1)) / (o._p ?? 1), y: o.y - l.y * k })); } } : {}),
    ...(q.mark ? { mark: (/** @type {any} */ o) => { const k = PX * scaleOf(o); return [o.x + /** @type {any} */ (q.mark)[0] * k * (o.flip ? -1 : 1), o.y - /** @type {any} */ (q.mark)[1] * k]; } } : {}),
  };
}
/** a pen for what moves: metres in, whole px out */
function penOf(/** @type {any} */ r, /** @type {number} */ X, /** @type {number} */ Y, /** @type {any} */ o) {
  const k = PX * (o._k ?? 1), d = o.flip ? -1 : 1, b = r.batch;
  return {
    r, k, d, b, seed: o.seed,
    x: (/** @type {number} */ x) => X + Math.round(x * k * d), y: (/** @type {number} */ y) => Y - Math.round(y * k),
    /** w x h dots at a place */ rect(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {string} */ R, /** @type {number} */ tone, emis = 0, dz = 0.004) { const q = /** @type {any} */ (RAMPS)[R]; b.style({ z: (o._z ?? Z.PROP) - dz, occ: 0, emis, outline: null, mat: 0 }).rect(X + Math.round(x * k * d) - (d < 0 ? w - 1 : 0), Y - Math.round(y * k), w, h, q[clamp(Math.round(tone), 0, q.length - 1)]); if (emis) b.style({ emis: 0 }); },
  };
}
/** tongues of fire on a line, in held steps: height h m over width w m, at x, y */
function flames(/** @type {any} */ D, /** @type {number} */ t, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, seed = 1) {
  const n = Math.floor(t * 10), W = Math.max(2, Math.round(w * D.k)), H = Math.max(3, h * D.k);
  for (let i = 0; i < W; i += 1) {
    const u = (i + 0.5) / W * 2 - 1, env = Math.pow(1 - u * u, 0.7), a = noise(i / 3.2 + seed * 7, n * 0.33, seed), c = h2(i >> 1, n >> 1, seed), l = Math.round(H * env * (0.35 + 0.8 * a) * (0.85 + 0.3 * c));
    const px = x + (i - W / 2) / D.k; if (l < 1) continue;
    D.rect(px, y + l / D.k, 1, l, 'FLAME', 1, 70); const m = Math.round(l * 0.72); if (m > 0) D.rect(px, y + m / D.k, 1, m, 'FLAME', 2, 100, 0.005); const q = Math.round(l * 0.42 * env); if (q > 0) D.rect(px, y + q / D.k, 1, q, 'FLAME', 3, 125, 0.006); if (env > 0.75 && l * 0.2 > 1) D.rect(px, y + Math.round(l * 0.2) / D.k, 1, Math.round(l * 0.2), 'FLAME', 4, 130, 0.007);
  }
  for (let i = 0; i < 4; i++) { const T = 1.1 + 0.3 * i, a = ((t + i * 0.37) % T) / T, g = Math.floor((t + i * 0.37) / T); if (a > 0.8) continue; D.rect(x + (h2(g, i, seed) - 0.5) * w * 0.8 + Math.sin(a * 5 + i) * 0.05, y + h * (0.6 + a * 1.5), 1, 1, 'FLAME', a < 0.4 ? 3 : 2, 90, 0.008); }
}

// ---- parts that come back --------------------------------------------------------------------------------------------------------
/** a squared post that leans a little, its top cut or split */
function post(/** @type {Art} */ A, /** @type {number} */ x, /** @type {number} */ h, /** @type {number} */ w, /** @type {Stuff} */ m, lean = 0, y = 0) {
  const q = lean * h, hw = w / 2;
  A.one(() => {
    A.poly([[x + q - hw, y + h], [x + q + hw, y + h - w * A.v(-0.3, 0.5)], [x + hw, y], [x - hw, y]], as(m, { solid: true }), { turn: Math.PI / 2, nx: -0.15 });
    if (hw * A.s > 1.4) A.line([[x + q + hw - 0.5 / A.s, y + h - w * 0.3], [x + hw - 0.5 / A.s, y]], as(m, { k: 'flat', t: m.t - 1.2 }));
  });
}
/** a rail or plank between two points, its ends cut, not quite straight */
function plank(/** @type {Art} */ A, /** @type {number} */ xa, /** @type {number} */ ya, /** @type {number} */ xb, /** @type {number} */ yb, /** @type {number} */ w, /** @type {Stuff} */ m, o = {}) {
  const L = Math.hypot(xb - xa, yb - ya) || 1, nx = -(yb - ya) / L * w / 2, ny = (xb - xa) / L * w / 2, j = () => A.v(-0.15, 0.15) * w;
  A.poly([[xa + nx + j(), ya + ny], [xb + nx + j(), yb + ny], [xb - nx + j(), yb - ny], [xa - nx + j(), ya - ny]], as(m, { solid: true }), { turn: Math.atan2(yb - ya, xb - xa), ...o });
}
const nail = (/** @type {Art} */ A, /** @type {number} */ x, /** @type {number} */ y) => A.dot(x, y, M('IRON', 1.2, 'flat'));
/** a pail. tip: it lies on its side */
function pail(/** @type {Art} */ A, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ r, /** @type {Stuff} */ m, /** @type {Stuff | null} */ inside = DARK, tip = 0) {
  if (tip) { A.one(() => { A.rod(x - r * 0.9, y + r * 0.8, x + r * 1.0, y + r * 0.98, r * 0.74, r, m); A.disc(x + r * 1.04, y + r * 0.98, r * 0.3, r, inside ?? DARK); }); A.line([[x + r * 1.1, y + r * 1.9], [x + r * 1.8, y + r * 1.1], [x + r * 1.2, y + r * 0.1]], as(IRON, { t: 3.6 })); return; }
  A.drum(x, y, r * 0.76, r * 1.9, m, { r2: r, hollow: inside ?? DARK, rim: 0.03 });
  A.dot(x - r * 0.8, y + r * 1.2, as(m, { t: m.t - 1.2, k: 'flat' }), 0, 0, Math.round(r * 1.6 * A.s), 1);
}
/** letters on a board over several lines */
function lines(/** @type {Art} */ A, /** @type {string} */ str, /** @type {number} */ x, /** @type {number} */ top, /** @type {Stuff} */ m, o = {}) { str.split('\n').forEach((q, i) => A.text(q, x, top - i * 7 / A.s, m, o)); }

// ---- the things --------------------------------------------------------------------------------------------------------------------
/** @type {Record<string, any>} */
const T = {};

// ......................................................... water, yard
T.well = thing({
  size: [64, 78], box: [1.35, 1.35, 2.6, 0.5], states: { open: 'open', covered: 'covered', broken: 'broken', dry: 'dry' }, mark: [0, 0.9], ramps: ['TAB_GLOW', 'RED', 'GLOW'],
  art(A, o, v) {
    const st = RUBBLE, style = o.style ?? A.pick(['frame', 'roof', 'frame', 'low']), R = 0.68, H = style === 'low' ? 0.62 : 0.8, w = as(WOOD, { t: 2.9 }), rear = 0.1;
    if (style !== 'low') {
      // the frame stands behind the rim
      const top = 2.02, snapped = v === 'broken'; post(A, -0.6, top + rear, 0.13, w, 0.012); if (!snapped) post(A, 0.62, top + rear - 0.03, 0.13, w, -0.02); else { post(A, 0.62, 1.34, 0.13, w, 0.07); A.poly([[0.62, 1.34], [0.72, 1.5], [0.76, 1.3]], as(w, { t: 4.2 })); }
      if (!snapped) {
        A.rod(-0.66, 1.6, 0.7, 1.58, 0.085, 0.08, as(w, { t: 2.6 }));
        A.one(() => { for (let i = 0; i < 5; i++) A.line([[-0.16 + i * 0.06, 1.69], [-0.14 + i * 0.06, 1.51]], ROPE, 1, { dt: i % 2 ? 0.3 : -0.3 }); });
        A.line([[0.7, 1.58], [0.84, 1.58], [0.84, 1.34], [0.95, 1.34]], as(IRON, { t: 3.8 }));
        if (v !== 'covered') A.line([[0.06, 1.5], [0.07, H + 0.02]], ROPE);
      }
      if (style === 'roof') {
        const sag = v === 'broken' ? 0.3 : 0, sh = M('TIMBER', 2.5, 'wood', { bw: 0.13, len: 0.4, grey: 0.8 });
        A.poly([[-1.02, 2.06 - sag], [-0.62, 2.5 - sag], [0.68, 2.47], [1.06, 2.02]], sh, { ny: -0.5 }); A.line([[-1.02, 2.06 - sag], [1.06, 2.02]], as(w, { t: 1.6 })); A.line([[-0.62, 2.5 - sag], [0.68, 2.47]], as(w, { t: 4 }));
        for (let i = 0; i < 3; i++) { const x = A.v(-0.7, 0.8), y = A.v(2.1, 2.34) - sag * (x < 0 ? 1 : 0.2); A.rect(x, y, 0.16, 0.1, M('INK', 0.4, 'flat')); }
      } else if (v !== 'broken') plank(A, -0.72, top + 0.08, 0.76, top + 0.05, 0.12, w);
    }
    A.drum(0, 0, R + 0.05, H, st, { r2: R, top: M('STONE', 3.9, 'block', { cw: 0.3, ch: 0.2 }), hollow: v === 'dry' ? M('SOIL', 1.4, 'soil') : DARK, rim: 0.2 });
    if (o.glow && v !== 'covered') A.lit(70, () => { A.flag = 1; const t = A.tilt(H); A.disc(0, H - 0.05, R - 0.24, (R - 0.24) * t - 0.02, M(typeof o.glow === 'string' ? o.glow : 'TAB_GLOW', 1.2, 'plain')); A.flag = 0; });
    if (v === 'broken') {
      // a bite out of the rim, its stones in the grass
      const x0 = Math.round(A.X(0.2)), x1 = Math.round(A.X(0.66)); for (let x = x0; x < x1; x++) { const d = Math.round((Math.sin((x - x0) / (x1 - x0) * Math.PI) * 0.26 + h2(x >> 2, 1, A.seed) * 0.08) * A.s), top = Math.round(A.Y(H + 0.1)); for (let y = top; y < top + d + 3; y++) A.cut(x, y); }
      for (const x of [0.86, 1.08, 0.72]) A.stone(x, -0.03 - A.r() * 0.03, A.v(0.16, 0.28), A.v(0.1, 0.17), st);
    }
    if (v === 'covered') { const t = A.tilt(H) * R; A.poly([[-R - 0.06, H + 0.02 + t], [R + 0.02, H + 0.05 + t], [R + 0.08, H - t], [-R - 0.1, H - t + 0.02]], as(GREY, { bw: 0.12 }), { ny: -0.6, dt: 0.4 }); A.line([[-R - 0.1, H - t], [R + 0.08, H - t - 0.02]], as(GREY, { t: 1.4, k: 'flat' })); A.stone(0.24, H - 0.02, 0.32, 0.2, as(ROCK, { t: 3.4 })); A.stone(-0.12, H, 0.2, 0.12, ROCK); }
    else if (v !== 'broken') pail(A, -0.4, H + 0.01, 0.12, as(WOOD, { t: 3.4, bw: 0.07 }), v === 'dry' ? DARK : M('BRINE', 2));
    else pail(A, -0.95, 0, 0.13, as(WOOD, { t: 3 }), DARK, 1);
    A.blades(-0.86, -0.6, 0.24, as(GRASS, { t: 2.6 }), 5); if (A.r() > 0.4) A.lumps([[0.5, 0.08, 0.1], [0.66, 0.05, 0.08]], as(GRASS, { t: 2.7 }));
  },
  lamps: (o, v) => (o.glow && v !== 'covered' ? [{ kind: 'glow', x: 0, y: 1.05, radius: 84, k: 0.75, color: typeof o.glowLight === 'number' || typeof o.glowLight === 'string' ? o.glowLight : 'tab' }] : []),
  live(D, t, o, v) { if (!o.glow || v === 'covered') return; for (let i = 0; i < 5; i++) { const T1 = 3 + i * 0.6, a = ((t + i * 1.3) % T1) / T1, g = Math.floor((t + i * 1.3) / T1); D.rect((h2(g, i, D.seed) - 0.5) * 0.7 + Math.sin(a * 6 + i) * 0.05, 0.84 + a * 0.9, 1, a < 0.4 ? 2 : 1, typeof o.glow === 'string' ? o.glow : 'TAB_GLOW', 3 - a * 3, 110); } },
});
T.hand_pump = thing({
  size: [34, 46], box: [0.6, 0.9, 1.5, 0.4], states: { up: 0, down: 1, seized: 0.3 }, mark: [0, 0.9],
  art(A, o, v) {
    const m = o.seed % 2 ? painted('GREEN', 3.4, 'RUST') : as(IRON, { rust: 0.7 });
    A.box(0.05, 0, 0.72, 0.07, 0.6, M('STONE', 3.2, 'rock'), { yaw: 0.16 }); A.drum(0, 0.05, 0.11, 0.05, m); A.drum(0, 0.08, 0.055, 0.78, m); A.drum(0, 0.82, 0.085, 0.2, m, { r2: 0.07 }); A.drum(0, 1.02, 0.03, 0.06, m);
    A.rod(0.06, 0.78, 0.3, 0.74, 0.035, 0.03, m); A.line([[0.3, 0.75], [0.31, 0.64]], m, 2);
    const a = 0.75 - v * 0.95; A.rod(-0.02, 1.08, 0.1, 1.06, 0.02, 0.02, m); A.rod(0, 1.08, -Math.cos(a) * 0.52, 1.08 + Math.sin(a) * 0.52 * (v > 0.5 ? 1 : 0.9) - 0.1, 0.02, 0.028, m);
    pail(A, 0.36, 0.05, 0.13, as(TIN, { t: 3.7 }), M('BRINE', 2.4)); A.blades(-0.4, -0.2, 0.2, GRASS, 4);
  },
});
T.trough = thing({
  size: [66, 24], box: [1.05, 1.05, 0.8, 0.4], states: { full: 'full', dry: 'dry', frozen: 'frozen' },
  art(A, o, v) {
    const stone = (o.style ?? A.pick(['stone', 'tin'])) === 'stone', m = stone ? as(ROCK, { t: 3.2 }) : as(TIN, { t: 3.6 }), L = 1.7, D = 0.52, H = 0.44;
    for (const x of [-0.6, 0.55]) A.box(x, 0, 0.16, 0.1, D, stone ? ROCK : WOOD, { yaw: 0.14 });
    A.box(0, 0.09, L, H, D, m, { yaw: 0.14 });
    const w = v === 'full' ? M('BRINE', 2.6, 'glass') : v === 'frozen' ? M('SNOW', 4.4, 'glass') : M('SOIL', 1.6, 'soil'); A.flag = 1; A.yaw = 0.14; A.face([-L / 2 + 0.07, H + 0.085, -D / 2 + 0.07], [L - 0.14, 0, 0], [0, 0, D - 0.14], w, { ny: -0.7 }); A.yaw = 0; A.flag = 0;
    if (!stone) for (const x of [-0.45, 0.1, 0.5]) A.line([[x, 0.1], [x, H + 0.07]], as(m, { t: 2.3, k: 'flat' }));
    A.blades(-0.95, -0.7, 0.22, GRASS, 5); A.blades(0.6, 0.95, 0.16, GRASS, 3);
  },
});

// ......................................................... fences, gates
T.fence = thing({
  size: [108, 44], box: [1.9, 1.9, 1.5, 0.4], states: { whole: 'whole', broken: 'broken', leaning: 'leaning' }, mark: [0, 0.7],
  art(A, o, v) {
    const style = o.style ?? A.pick(['rail', 'picket', 'wire', 'plank']), lean = v === 'leaning' ? A.pick([-1, 1]) * 0.24 : 0, W = 1.72, grey = A.wear > 0.4 || style === 'rail', m = style === 'picket' ? painted('CLOTH', 4.4, 'DRIFT', { }) : grey ? GREY : WOOD, n = 4, gap = v === 'broken' ? 1 : -1;
    const X = Array.from({ length: n }, (_, i) => -W + (2 * W * i) / (n - 1) + (i % (n - 1) ? A.v(-0.16, 0.16) : 0)), L = X.map(() => A.v(-0.035, 0.035) + lean * A.v(0.7, 1.1)), H = style === 'rail' ? 1.16 : style === 'picket' ? 1.0 : 1.2;
    const end = (/** @type {number} */ i, /** @type {number} */ y) => [X[i] + L[i] * y, y * (1 - Math.abs(L[i]) * 0.3)];
    if (style === 'rail') {
      for (const [k, y] of [[0, 0.34], [1, 0.68], [2, 1.02]]) for (let i = 0; i < n - 1; i++) { const a = end(i, y + A.v(-0.05, 0.05)), b = end(i + 1, y + A.v(-0.05, 0.05)); if (i === gap && k > 0) { if (k === 2) plank(A, a[0], a[1], a[0] + 0.66, 0.06, 0.1, m); else plank(A, b[0] + 0.1, b[1], b[0] - 0.5, b[1] - 0.16, 0.1, m); continue; } A.rod(a[0] - 0.08, a[1], b[0] + 0.08, b[1], 0.055, 0.045, as(m, { solid: true }), { bend: A.v(-0.03, 0.03) }); }
      X.forEach((x, i) => { post(A, x, H + A.v(-0.06, 0.06), 0.15, m, L[i]); for (const y of [0.34, 0.68, 1.02]) if (A.r() > 0.25) nail(A, x + L[i] * y, y); });
    } else if (style === 'picket') {
      X.forEach((x, i) => post(A, x, 0.9, 0.1, GREY, L[i])); for (const y of [0.28, 0.72]) for (let i = 0; i < n - 1; i++) { const a = end(i, y), b = end(i + 1, y); if (i !== gap || y < 0.5) plank(A, a[0], a[1], b[0], b[1], 0.08, as(m, { t: 3.6 })); }
      for (let x = -W; x <= W; x += 0.145) { const i = clamp(Math.floor((x + W) / (2 * W / (n - 1))), 0, n - 2); if (A.r() > 0.94 || (i === gap && Math.abs(x + W - 2 * W * 0.5) < 0.38)) { if (A.r() > 0.5) plank(A, x, 0.02, x + 0.5, 0.05, 0.08, as(m, { t: 3.8 })); continue; } const h = H * A.v(0.95, 1.03), q = L[i] + A.v(-0.02, 0.02); A.one(() => { A.poly([[x + q * h, h], [x + 0.045 + q * h, h - 0.06], [x + 0.045, 0.05], [x - 0.045, 0.05], [x - 0.045 + q * h, h - 0.06]], as(m, { t: m.t + A.v(-0.5, 0.3) })); }); }
    } else if (style === 'wire') {
      for (const y of [0.32, 0.62, 0.9, 1.1]) for (let i = 0; i < n - 1; i++) { const a = end(i, y), b = end(i + 1, y); if (i === gap) { if (y > 0.5) A.line([[a[0], a[1]], [a[0] + 0.2, a[1] - 0.3], [a[0] + 0.32, a[1] - 0.34], [a[0] + 0.3, a[1] - 0.22]], as(IRON, { t: 3.9 })); continue; } A.hang(a[0], a[1], b[0], b[1], A.v(0.01, 0.045), as(IRON, { t: 3.8, rust: 0.8 })); if (y > 1) for (let x = a[0] + 0.14; x < b[0]; x += A.v(0.15, 0.24)) A.dot(x, a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]) + 0.01, as(IRON, { t: 4.4, k: 'flat' }), 0, -1, 1, 2); }
      X.forEach((x, i) => A.rod(x, 0, x + L[i] * 1.24, 1.24 + A.v(-0.05, 0.08), 0.06, 0.05, as(BARK, { r: 'DRIFT', t: 2.9 })));
      if (A.r() > 0.35) { const x = A.v(-1, 1); A.poly([[x, 1.08], [x + 0.13, 1.06], [x + 0.1, 0.82], [x + 0.16, 0.7], [x + 0.03, 0.78]], as(SHEET, { r: A.pick(['OXBLOOD', 'CLOTH', 'NAVY']), t: 3.4 })); }   // a rag the wind left on the barbs
    } else {
      const P = []; for (let x = -W; x < W; x += 0.17) P.push(x); X.forEach((x, i) => post(A, x, 1.02, 0.11, GREY, L[i]));
      for (const x of P) { const i = clamp(Math.floor((x + W) / (2 * W / (n - 1))), 0, n - 2); if (i === gap && Math.abs(x) < 0.36) { if (A.r() > 0.6) plank(A, x, 0.06, x + 0.9, 0.12, 0.15, m); continue; } const h = H * A.v(0.96, 1.05), q = L[i]; A.poly([[x + q * h, h], [x + 0.16 + q * h, h - A.v(-0.02, 0.05)], [x + 0.16, 0.03 + A.r() * 0.04], [x, 0.03]], as(m, { solid: true, t: m.t + A.v(-0.8, 0.6), grey: 0.9 }), { turn: Math.PI / 2 }); if (A.r() > 0.3) nail(A, x + 0.08 + q * 0.9, 0.95); }
    }
  },
});
T.farm_gate = thing({
  size: [112, 46], box: [1.9, 2.3, 1.6, 0.5], states: { closed: 0, ajar: 0.35, open: 1 }, mark: [0.1, 0.8],
  art(A, o, v) {
    const m = o.seed % 3 ? as(GREY, { t: 3.3 }) : painted('CLOTH', 4.2, 'DRIFT'), L = 3.0, a = v * 1.2, sag = 0.07, hx = -1.5, H = 1.16;
    A.box(-1.62, 0, 0.2, 1.42, 0.2, as(WOOD, { solid: true }), { grain: 'v', yaw: 0.2 }); A.box(1.66, 0, 0.18, 1.3, 0.18, as(WOOD, { solid: true }), { grain: 'v', yaw: 0.2 });
    A.hang(1.62, 1.0, 1.72, 1.0, 0.12, as(IRON, { t: 4 }));
    // the leaf hangs at the left post and swings away from us
    A.yaw = a; A.cx = hx; A.cz = 0; const at = (/** @type {number} */ x, /** @type {number} */ y) => [hx + x, 0.16 + y - sag * (x / L), 0];
    const bar = (/** @type {number} */ x0, /** @type {number} */ y0, /** @type {number} */ x1, /** @type {number} */ y1, /** @type {number} */ w, dt = 0) => { const p = at(x0, y0), q = at(x1, y1), d = Math.hypot(x1 - x0, y1 - y0) || 1, nx = -(y1 - y0) / d * w, ny = (x1 - x0) / d * w; A.face([p[0], p[1], 0], [q[0] - p[0], q[1] - p[1], 0], [nx, ny, 0], as(m, { solid: true }), { dt, nx: v > 0.3 ? 0.4 : 0 }); };
    bar(0.05, 0.06, L - 0.12, H - 0.12, 0.1, -0.7); [0, 0.22, 0.42, 0.66, 0.96].forEach((y, i) => bar(0, y, L, y + A.v(-0.01, 0.01), 0.115, i === 4 ? 0.4 : A.v(-0.3, 0.2)));
    bar(0.12, 0, 0.12, H + 0.1, 0.13); bar(L, 0, L, H - 0.02, 0.12); bar(L * 0.5, 0, L * 0.5, H - 0.12, 0.1, -0.3); A.yaw = 0;
    for (const y of [0.3, 1.1]) A.rect(-1.56, y, 0.2, 0.05, as(IRON, { t: 2.2 }));
    if (v < 0.1) A.dot(1.5, 1.02, as(IRON, { t: 4.4 }), 0, 0, 5, 2);
    A.blades(-1.8, -1.45, 0.34, GRASS, 6); A.blades(1.5, 1.85, 0.28, GRASS, 5); if (v < 0.1) A.blades(-1.1, 1.1, 0.16, as(GRASS, { t: 2.4 }), 6);
  },
});
T.iron_gate = thing({
  size: [112, 92], box: [1.95, 1.95, 3, 0.5], states: { closed: 0, chained: -1, ajar: 0.3, open: 1 }, mark: [0, 1.4],
  art(A, o, v0) {
    const chained = v0 < 0, v = Math.max(0, v0), m = as(IRON, { t: 3.1, rust: 0.6 }), brick = o.style === 'brick' || (!o.style && A.r() > 0.5) ? M('BRICK', 3.3, 'block', { cw: 0.24, ch: 0.095 }) : M('STONE', 3.2, 'block', { cw: 0.42, ch: 0.3 });
    const pier = (/** @type {number} */ x, /** @type {number} */ k) => { A.box(x, 0, 0.56, 2.1, 0.56, brick, { yaw: 0.12 }); A.box(x, 2.1, 0.7, 0.13, 0.7, M('STONE', 3.9, 'rock'), { yaw: 0.12 }); if (k) { A.drum(x, 2.22, 0.1, 0.1, ROCK); A.lumps([[x, 2.46, 0.19]], M('STONE', 3.9, 'rock'), { rag: 0.1, squash: 1 }); } else A.stone(x + 0.1, 2.22, 0.24, 0.12, ROCK); };
    const leaf = (/** @type {number} */ q) => {
      A.yaw = q < 0 ? -v * 1.2 : v * 1.05; A.cx = q * 1.28; A.cz = 0; const W = 1.24, x0 = q < 0 ? -1.28 : 1.28 - W, top = (/** @type {number} */ x) => 1.72 + 0.34 * Math.sin(clamp((q < 0 ? x - x0 : x0 + W - x) / W, 0, 1) * Math.PI / 2);
      const L = (/** @type {number[][]} */ P, w = 1, dt = 0) => A.line(P.map((p) => { const k = A.at(p[0], p[1], 0); return [(k[0] - A.ox) / A.s, (A.oy - k[1]) / A.s]; }), m, w, { dt });
      for (let i = 0; i <= 7; i++) { const x = x0 + 0.03 + (W - 0.06) * i / 7, t1 = top(x); if (i === 4 && A.wear > 0.5 && q > 0) { L([[x, 0.12], [x + 0.03, 0.7], [x + 0.14, 1.1], [x + 0.06, t1]]); continue; } L([[x, 0.1], [x, t1]], i === 0 || i === 7 ? 2 : 1, i % 2 ? 0 : 0.5); L([[x - 0.03, t1 + 0.03], [x, t1 + 0.12], [x + 0.03, t1 + 0.03]], 1, 1); }
      for (const y of [0.22, 1.0, 1.1]) L([[x0, y], [x0 + W, y]], y === 0.22 ? 2 : 1, 0.4); { const P = []; for (let i = 0; i <= 8; i++) { const x = x0 + W * i / 8; P.push([x, top(x) - 0.08]); } L(P, 1, 0.5); }
      for (let i = 0; i < 7; i += 2) { const x = x0 + W * (i + 0.5) / 7 + 0.02; L([[x, 1.02], [x + 0.05, 1.05], [x, 1.1]], 1, 0.8); }
      A.yaw = 0;
    };
    pier(-1.6, 1); pier(1.6, A.r() > 0.45 ? 1 : 0); leaf(-1); leaf(1);
    if (o.name) { const y = 2.5; A.line([[-1.3, 2.2], [-0.7, 2.56], [0, 2.68], [0.7, 2.56], [1.3, 2.2]], m, 2); const w = (o.name.length * 4 + 6) / A.s; A.rect(-w / 2, y - 0.12, w, 0.26, as(IRON, { t: 2, rust: 0.2 })); A.text(o.name, 0, y + 0.085, M('BRONZE', 4.6, 'flat')); }
    if (chained) { A.hang(-0.2, 1.16, 0.22, 1.08, 0.16, as(IRON, { t: 5, k: 'rope' }), 2); A.hang(-0.24, 1.02, 0.2, 1.18, 0.1, as(IRON, { t: 4.6, k: 'rope' })); A.rect(-0.05, 0.86, 0.11, 0.1, as(M('BRONZE', 4), {})); A.dot(-0.02, 1.0, as(IRON, { t: 4.8 }), 0, 0, 2, 2); }
    A.blades(-1.95, -1.7, 0.34, GRASS, 6); A.blades(1.3, 1.9, 0.3, GRASS, 7); A.lumps([[1.86, 0.1, 0.16], [1.72, 0.3, 0.12], [1.9, 0.5, 0.12], [1.8, 0.8, 0.1]], as(LEAF, { t: 2.6 }));
  },
});

// ......................................................... along the road
/** the head of a lamp seen from below, its glass alight or dead */
const GLASS_ON = 128;
const hasLight = (/** @type {any} */ v) => v === 'lit' || v === 'failing';
T.lamppost = thing({
  size: [40, 150], box: [1, 1.9, 4.9, 0.4], states: { lit: 'lit', off: 'off', broken: 'broken', failing: 'failing' }, mark: [0.1, 3.6],
  art(A, o, v) {
    const style = o.style ?? LAMP(o), on = hasLight(v), g = on ? M('GLOW', 3.6, 'flat') : M('SLATE', 2.4, 'glass');
    if (style === 'iron') {
      const m = as(IRON, { t: 3, rust: 0.35 });
      A.drum(0, 0, 0.17, 0.12, m); A.drum(0, 0.12, 0.13, 0.42, m, { r2: 0.1 }); A.drum(0, 0.54, 0.12, 0.05, m); A.drum(0, 0.59, 0.062, 2.45, m, { r2: 0.05 }); A.drum(0, 3.04, 0.09, 0.06, m); A.line([[-0.34, 2.9], [0.34, 2.9]], m, 2); A.dot(-0.36, 2.94, m, 0, 0, 2, 4); A.dot(0.34, 2.94, m, 0, 0, 2, 4);
      const y = 3.1; A.one(() => { A.lit(on ? GLASS_ON : 0, () => A.poly([[-0.12, y], [-0.19, y + 0.44], [0.19, y + 0.44], [0.12, y]], g)); }); if (v === 'broken') { A.poly([[-0.05, y + 0.06], [0.06, y + 0.4], [0.17, y + 0.44], [0.12, y + 0.02]], DARK); }
      A.line([[-0.13, y], [-0.2, y + 0.45]], m); A.line([[0.12, y], [0.19, y + 0.45]], m); A.line([[0, y], [0, y + 0.44]], as(m, { t: on ? 2.2 : 3 })); A.poly([[-0.25, y + 0.44], [-0.1, y + 0.62], [0.1, y + 0.62], [0.25, y + 0.44]], as(m, { t: 3.4 })); A.drum(0, y + 0.62, 0.05, 0.1, m);
    } else if (style === 'arm') {
      const m = o.seed % 2 ? M('STONE', 3.1, 'rock', { lichen: 0 }) : as(STEEL, { t: 3.2 }); A.box(0, 0, 0.3, 0.06, 0.3, M('STONE', 2.6, 'rock')); A.drum(0, 0.04, 0.1, 1.0, m, { r2: 0.095 }); A.drum(0, 1.04, 0.07, 3.2, m, { r2: 0.05 }); A.rect(-0.05, 0.42, 0.11, 0.26, as(m, { t: 1.8 }));
      A.line([[0, 4.2], [0.14, 4.46], [0.5, 4.58], [1.1, 4.6]], m, 3); A.poly([[1.0, 4.66], [1.62, 4.62], [1.66, 4.52], [1.0, 4.5]], as(m, { t: 2.8 })); A.lit(on ? GLASS_ON : 0, () => A.rect(1.1, 4.43, 0.48, 0.09, g)); if (v === 'broken') { A.rect(1.1, 4.43, 0.3, 0.09, DARK); A.line([[1.5, 4.44], [1.52, 4.2]], IRON); }
    } else {
      const m = as(BARK, { r: 'DRIFT', t: 2.7 }); A.rod(0, 0, 0.05, 3.9, 0.1, 0.075, m); A.line([[0.05, 3.7], [0.5, 3.86], [0.78, 3.8]], as(IRON, { t: 3.4 }), 2); A.line([[0.05, 3.3], [0.5, 3.8]], as(IRON, { t: 3 })); A.lit(on ? GLASS_ON : 0, () => A.disc(0.8, 3.55, 0.075, 0.09, g)); A.poly([[0.5, 3.58], [0.7, 3.76], [0.9, 3.76], [1.1, 3.58]], as(painted('GREEN', 3.2, 'RUST'), {})); A.rect(0.5, 3.56, 0.6, 0.03, M('CLOTH', on ? 5 : 3, 'flat')); 
      A.hang(0.02, 3.8, -0.9, 4.5, 0.05, as(IRON, { t: 1 }));
    }
    if (A.r() > 0.45) { const y = 1.5 + A.r() * 0.2; A.rect(-0.08, y, 0.19, 0.25, as(M('PAPER', 2.9, 'plain'), {})); A.dot(-0.05, y + 0.2, M('INK', 2, 'flat'), 0, 0, 4, 2); if (A.r() > 0.5) A.cut(Math.round(A.X(0.08)), Math.round(A.Y(y + 0.22))); }   // a notice somebody put up
    if (v === 'broken') for (let i = 0; i < 5; i++) A.dot(A.v(-0.4, 1.2), A.v(-0.06, 0), M('CLOTH', A.v(3, 6), 'flat'));
  },
  lamps: (o, v) => (hasLight(v) ? [{ kind: 'lamp', ...({ iron: { x: 0, y: 3.3 }, arm: { x: 1.34, y: 4.4 }, wood: { x: 0.8, y: 3.5 } })[/** @type {'iron'} */ (o.style ?? LAMP(o))], k: 0.95, radius: 220, angle: 64, edge: 30, scatter: 0.07, flicker: v === 'failing' ? 'fail' : 'none', color: o.color }] : []),
});
const LAMP = (/** @type {any} */ o) => ['iron', 'arm', 'wood'][Math.floor(h1((o.seed ?? 1) * 7 + 2) * 3)];
T.utility_pole = thing({
  size: [60, 200], box: [1.3, 1.3, 7, 0.4], states: { whole: 'whole', leaning: 'leaning', snapped: 'snapped' }, mark: [0, 1.7], ramps: ['INK'],
  art(A, o, v) {
    const m = as(BARK, { r: A.wear > 0.5 ? 'DRIFT' : 'TIMBER', t: 2.8 }), H = v === 'snapped' ? 2.3 : 6.4, q = v === 'leaning' ? 0.13 : A.v(-0.012, 0.02), P = (/** @type {number} */ y) => q * y;
    A.rod(P(0), 0, P(H), H, 0.135, 0.1, m);
    if (v === 'snapped') { for (const k of [-0.07, 0, 0.06]) A.poly([[k, H - 0.1], [k + 0.03, H + A.v(0.12, 0.4)], [k + 0.06, H - 0.1]], as(WOOD, { t: 4.3, solid: true })); A.rod(0.15, 2.1, 1.2, 0.12, 0.1, 0.11, m); A.hang(0.9, 0.7, -0.9, 0.04, 0.3, as(IRON, { t: 1 })); }
    else for (const y of [5.9, 5.2]) { plank(A, P(y) - 0.95, y - 0.02, P(y) + 0.95, y + 0.03, 0.12, as(WOOD, { t: 2.6 })); A.line([[P(y) - 0.5, y], [P(y), y - 0.45]], IRON); A.line([[P(y) + 0.5, y], [P(y), y - 0.45]], IRON); for (const k of [-0.85, -0.5, 0.5, 0.85]) if (A.r() > 0.1) A.dot(P(y) + k, y + 0.16, as(k < 0 && y > 5.5 ? M('GREEN', 5, 'flat') : M('CLOTH', 4.8, 'flat'), {}), -1, 0, 3, 4); }
    if (v !== 'snapped' && o.seed % 3 === 0) { A.drum(P(4.3) + 0.3, 4.0, 0.2, 0.62, as(STEEL, { t: 3 })); A.line([[P(4.6), 4.66], [P(4.6) + 0.3, 4.7]], IRON, 2); }
    for (let y = 2.6; y < (v === 'snapped' ? 2 : 5); y += 0.38) A.dot(P(y) + (Math.round(y / 0.38) % 2 ? 0.1 : -0.22), y, as(IRON, { t: 3.6 }), 0, 0, 4, 1);
    A.rect(P(1.72) - 0.07, 1.64, 0.15, 0.2, as(TIN, { t: 4.4 })); A.text(String(o.number ?? 10 + (o.seed % 80)), P(1.72), 1.8, M('INK', 0.5, 'flat'));
    if (A.r() > 0.5) { A.rect(P(1.3) - 0.09, 1.16, 0.18, 0.24, M('PAPER', 3, 'plain')); A.dot(P(1.3) - 0.05, 1.33, M('INK', 2, 'flat'), 0, 0, 3, 3); }
    A.blades(-0.3, 0.3, 0.3, GRASS, 6);
  },
  /** span: metres to the next pole; its wires run there, to the right */
  live(D, t, o, v) { if (!o.span || v === 'snapped') return; const n = Math.round(o.span * D.k); for (const [y, k] of [[6.06, -0.85], [6.06, 0.85], [5.36, -0.85], [5.36, 0.5]]) for (let i = 0; i < n; i += 2) { const u = i / n, sway = Math.round(Math.sin(t * 0.9 + k) * 1.2 * Math.sin(u * Math.PI)); D.rect(k + i / D.k, y - 0.03 * o.span * 4 * u * (1 - u) + sway / D.k, 2, 1, 'INK', 0, 0, -0.01); } },
});
T.siren_pole = thing({
  size: [40, 160], box: [0.9, 1.2, 5, 0.4], states: { idle: 'idle', sounding: 'sounding', dead: 'dead' }, mark: [0.1, 4.2], ramps: ['MIST', 'RED'],
  art(A, o, v) {
    const m = as(STEEL, { t: 3.1, rust: 0.5 }), horn = painted(o.seed % 2 ? 'CREAM' : 'HAZARD', 4, 'RUST'); A.box(0, 0, 0.42, 0.08, 0.42, M('STONE', 2.8, 'rock'), { yaw: 0.2 }); A.drum(0, 0.07, 0.085, 4.1, m, { r2: 0.06 });
    const cone = (/** @type {number} */ d, /** @type {number} */ y, dt = 0) => { A.one(() => { A.rod(d * 0.1, y, d * 0.26, y, 0.07, 0.07, as(IRON, {})); A.rod(d * 0.26, y, d * 0.72, y - (v === 'dead' && d > 0 ? 0.14 : 0), 0.06, 0.2, horn, { dt }); }); A.disc(d * 0.73, y - (v === 'dead' && d > 0 ? 0.14 : 0), 0.055, 0.21, M('INK', 1, 'flat')); };
    cone(-1, 4.1); cone(1, 4.02, -0.3); if (o.seed % 2) { A.disc(0.02, 3.66, 0.19, 0.19, horn, { round: true }); A.disc(0.02, 3.66, 0.12, 0.12, M('INK', 1, 'flat')); A.disc(0.02, 3.66, 0.05, 0.05, horn); }
    A.box(0.02, 1.1, 0.32, 0.46, 0.18, painted('STEEL', 3.5, 'RUST'), { z: -0.16, yaw: 0.15 }); A.dot(0.1, 1.4, M('RED', v === 'dead' ? 0 : 3, 'flat'), 0, 0, 2, 2); A.dot(-0.06, 1.34, M('IRON', 1, 'flat'), 0, 0, 2, 3); A.line([[0.02, 1.56], [0.06, 3.9]], as(IRON, { t: 1.6 })); if (v === 'dead') A.line([[0.06, 3.9], [0.2, 3.4], [0.16, 3.1]], as(IRON, { t: 1 }));
  },
  live(D, t, o, v) { if (v !== 'sounding') return; for (const d of [-1, 1]) for (let i = 0; i < 3; i++) { const a = ((t * 1.5 + i / 3) % 1), r = 0.25 + a * 0.75, n = 3 + Math.round(a * 6); if (a > 0.85) continue; for (let k = -n; k <= n; k++) { const q = k / n * 0.62; if (Math.abs(k) === n && a > 0.4) continue; D.rect(d * (0.72 + Math.cos(q) * r), 4.06 + Math.sin(q) * r, 1, 2, 'MIST', 4 - a * 3, 40); } } D.rect(0.1, 1.4, 2, 2, 'RED', Math.floor(t * 2) % 2 ? 3 : 1, Math.floor(t * 2) % 2 ? 120 : 0, 0.02); },
});
T.antenna_mast = thing({
  size: [70, 200], box: [2.2, 2.2, 7, 0.4], states: { on: 'on', off: 'off', bent: 'bent' }, mark: [0, 4], ramps: ['RED'],
  art(A, o, v) {
    const m = as(STEEL, { t: 3.4, rust: 0.45 }), H = 6.7, W = (/** @type {number} */ y) => 0.22 - y * 0.018, K = v === 'bent' ? 3.4 : 99, at = (/** @type {number} */ x, /** @type {number} */ y) => (y > K ? [x + (y - K) * 0.55, K + (y - K) * 0.72] : [x, y]);
    for (const q of [-1, 1]) A.line([[q * 2.1, 0], [q * 0.05, 4.6]], as(IRON, { t: 2.4 })); for (const q of [-1, 1]) A.box(q * 2.08, 0, 0.16, 0.16, 0.16, M('STONE', 2.8, 'rock'));
    A.box(0, 0, 0.62, 0.14, 0.5, M('STONE', 2.9, 'rock'), { yaw: 0.2 }); for (let y = 0.14, i = 0; y < H - 0.4; y += 0.36, i++) { const a = at(-W(y), y), b = at(W(y), y), c = at(-W(y + 0.36), y + 0.36), d = at(W(y + 0.36), y + 0.36); A.line(i % 2 ? [a, d] : [b, c], as(m, { t: 2.6 })); A.line([a, b], as(m, { t: 2.8 })); }
    const L = [], R = []; for (let y = 0.14; y <= H; y += 0.4) { L.push(at(-W(y), y)); R.push(at(W(y), y)); } A.line(L, m, 2); A.line(R, as(m, { t: 2.8 }), 1);
    const p = at(0.34, 4.4); A.disc(p[0], p[1], 0.14, 0.36, painted('CLOTH', 4.3, 'RUST'), { round: true }); A.line([[p[0], p[1]], [p[0] + 0.3, p[1] + 0.03]], IRON); for (const y of [5.2, 5.5, 5.8]) { const a = at(-0.5, y), b = at(0.5, y); A.line([a, b], as(m, { t: 4 })); }
    A.box(-0.62, 0, 0.46, 0.86, 0.32, painted('GREEN', 3.2, 'RUST'), { yaw: 0.25 }); A.line([[-0.5, 0.86], [-0.2, 1.3], [-0.16, 3]], as(IRON, { t: 1 })); A.rect(-0.76, 0.5, 0.14, 0.14, M('HAZARD', 4, 'flat'));
    A.blades(-0.9, 0.5, 0.34, GRASS, 8);
  },
  lamps: (o, v) => (v === 'on' ? [{ kind: 'glow', x: 0, y: 6.7, radius: 60, k: 0.5, color: 'red' }] : []),
  live(D, t, o, v) { if (v !== 'on') return; const on = (t % 2.4) < 0.9; D.rect(-0.03, 6.82, 3, 3, 'RED', on ? 3 : 1, on ? 130 : 0); },
});

// ......................................................... signs
const WARN = ['KEEP\nOUT', 'DANGER', 'NO\nENTRY', 'DO NOT\nANSWER', 'TURN\nBACK'];
T.warning_sign = thing({
  size: [34, 54], box: [1.2, 1.2, 1.9, 0.5], states: { straight: 'straight', crooked: 'crooked', fallen: 'fallen', blank: 'blank', shot: 'shot' }, mark: [0, 1.3],
  art(A, o, v) {
    const str = String(o.text ?? WARN[(o.seed ?? 1) % WARN.length]), ln = str.split('\n'), wpx = Math.max(...ln.map((q) => font.measure(q, font.FONT_TINY))) + 6, W = Math.max(0.52, wpx / 35.4), H = Math.max(0.36, (ln.length * 7 + 6) / 35.4), look = o.look ?? A.pick(['yellow', 'white', 'red', 'wood']);
    const board = look === 'yellow' ? painted('HAZARD', 3.6, 'RUST') : look === 'red' ? painted('PILLAR', 2.9, 'RUST') : look === 'wood' ? as(WOOD, { t: 3.8, bw: 0.14, grey: 0.9 }) : painted('CLOTH', 4.9, 'RUST'), ink = look === 'red' ? M('PAPER', 4, 'flat') : look === 'wood' ? M('CLOTH', 5.4, 'flat') : M('INK', 0.5, 'flat');
    const a = v === 'crooked' ? 0.17 : v === 'fallen' ? 0 : A.v(-0.02, 0.03), y = v === 'fallen' ? 0.32 : 1.18, c = Math.cos(a), s = Math.sin(a), P = (/** @type {number} */ x, /** @type {number} */ h) => [x * c + h * s + (v === 'crooked' ? 0.1 : 0), y + h * c - x * s];
    if (v === 'fallen') { A.line([[-0.7, 0.05], [0.9, 0.16]], as(GREY, { t: 2.8 }), 3); A.poly([[0.32, 0], [0.3, 0.3], [0.42, 0.22], [0.44, 0]], GREY); }
    else { const two = W > 0.85; for (const x of two ? [-W * 0.36, W * 0.36] : [0]) post(A, x, y + H * 0.6, 0.09, look === 'wood' ? GREY : as(STEEL, { t: 3 }), v === 'crooked' ? 0.09 : a); }
    A.one(() => { A.poly([P(-W / 2, H / 2), P(W / 2, H / 2), P(W / 2, -H / 2), P(-W / 2, -H / 2)], board, { turn: look === 'wood' ? a : 0 }); if (look !== 'wood') { A.line([P(-W / 2, H / 2 - 0.03), P(W / 2 - 0.02, H / 2 - 0.03)], as(ink, {})); A.line([P(-W / 2, -H / 2 + 0.04), P(W / 2 - 0.02, -H / 2 + 0.04)], as(ink, {})); } });
    if (v !== 'blank') { const p = P(0, H / 2 - 4 / 35.4); lines(A, str, p[0], p[1], ink, { worn: A.wear * 0.16 }); } else for (let i = 0; i < 3; i++) A.line([P(-W * 0.34, H * 0.2 - i * H * 0.22), P(W * (0.1 + 0.2 * A.r()), H * 0.2 - i * H * 0.22)], as(board, { t: board.t - 0.8, k: 'flat' }));
    for (const x of [-1, 1]) A.dot(...P(x * (W / 2 - 0.06), H / 2 - 0.07), as(RUSTY, { t: 2, k: 'flat' })); const n = v === 'shot' ? 5 : A.r() > 0.75 ? 2 : 0; for (let i = 0; i < n; i++) { const p = P(A.v(-W, W) * 0.42, A.v(-H, H) * 0.4); A.dot(p[0], p[1], M('INK', 0, 'flat'), 0, 0, 2, 2); A.dot(p[0], p[1], as(RUSTY, { t: 2.6, k: 'flat' }), 0, 2, 1, 2); }
    A.blades(-0.2, 0.25, 0.26, GRASS, 5);
  },
});
T.road_sign = thing({
  size: [30, 84], box: [1.3, 1.3, 2.7, 0.4], states: { straight: 'straight', bent: 'bent', wrong: 'wrong' }, mark: [0, 2.1],
  art(A, o, v) {
    const kind = o.sign ?? A.pick(['stop', 'bend', 'town', 'speed']), q = v === 'bent' ? 0.16 : A.v(-0.015, 0.02), m = as(STEEL, { t: 3.5 }), X = (/** @type {number} */ y) => q * y * (v === 'bent' && y < 0.5 ? 0.3 : 1), y = kind === 'town' ? 1.9 : 2.15;
    A.rod(X(0), 0, X(y + 0.2), y + 0.2, 0.04, 0.04, m); if (kind === 'town') A.rod(X(0) + 0.8, 0, X(y) + 0.8, y + 0.2, 0.04, 0.04, m); if (v === 'bent') A.disc(X(0.6), 0.62, 0.05, 0.03, DARK);
    const cx = X(y) + (kind === 'town' ? 0.4 : 0), ngon = (/** @type {number} */ n, /** @type {number} */ r, a = 0) => Array.from({ length: n }, (_, i) => [cx + Math.cos(a + i / n * TAU) * r, y + Math.sin(a + i / n * TAU) * r]);
    if (kind === 'stop') { A.one(() => { A.poly(ngon(8, 0.37, Math.PI / 8), M('PAPER', 3, 'flat')); A.poly(ngon(8, 0.33, Math.PI / 8), painted('PILLAR', 3, 'RUST')); }); A.text(v === 'wrong' ? 'STAY' : 'STOP', cx, y + 0.07, M('PAPER', 3.6, 'flat')); }
    else if (kind === 'bend') { A.one(() => { A.poly(ngon(4, 0.42), M('INK', 1, 'flat')); A.poly(ngon(4, 0.385), painted('HAZARD', 3.7, 'RUST')); }); const P = v === 'wrong' ? [[-0.12, -0.16], [-0.12, 0.1], [0.12, 0.1], [0.12, -0.1]] : [[-0.06, -0.18], [-0.06, 0], [0.08, 0.08], [0.08, 0.2]]; A.line(P.map((p) => [cx + p[0], y + p[1]]), M('INK', 0.6, 'flat'), 2); }
    else if (kind === 'speed') { A.disc(cx, y, 0.34, 0.34, painted('PILLAR', 3, 'RUST')); A.disc(cx, y, 0.255, 0.255, painted('CLOTH', 5, 'RUST')); A.text(v === 'wrong' ? '00' : String(o.text ?? 30), cx, y + 0.07, M('INK', 0.6, 'flat')); }
    else { const given = String(o.text ?? 'ALDER REACH'), str = v === 'wrong' ? String(o.wrong ?? [...given].reverse().join('')) : given, W = (font.measure(str, font.FONT_TINY) + 8) / 35.4; A.one(() => { A.rect(cx - W / 2, y - 0.17, W, 0.38, M('INK', 1.4, 'flat')); A.rect(cx - W / 2 + 0.03, y - 0.14, W - 0.06, 0.32, painted('CLOTH', 4.9, 'RUST')); }); A.text(str, cx, y + 0.09, M('INK', 0.5, 'flat'), { worn: A.wear * 0.1 }); }
    A.blades(-0.2, 0.25, 0.3, GRASS, 5); A.drum(X(0), 0, 0.09, 0.05, M('STONE', 2.8, 'rock'));
  },
});
T.signpost = thing({
  size: [50, 76], box: [1.3, 1.3, 2.5, 0.4], states: { straight: 'straight', turned: 'turned', broken: 'broken' }, mark: [0, 1.9],
  art(A, o, v) {
    const m = as(GREY, { t: 3.2 }), list = o.text ? String(o.text).split('\n') : ['MILL', 'KIRK 2', 'OLD PIT']; A.stone(0.16, -0.02, 0.26, 0.15, ROCK); A.stone(-0.15, -0.03, 0.2, 0.12, ROCK); post(A, 0, 2.3, 0.13, m, A.v(-0.03, 0.03)); A.poly([[-0.09, 2.3], [0, 2.42], [0.09, 2.3]], as(m, { t: 4 }));
    list.slice(0, 4).forEach((str, i) => {
      const d0 = (i + o.seed) % 2 ? 1 : -1, d = v === 'turned' ? -d0 : d0, L = Math.max(0.62, (font.measure(str, font.FONT_TINY) + 9) / 35.4), y = 2.08 - i * 0.3, hang = v === 'broken' && i === 1 ? 0.5 : 0, s = d * (1.18 - 0.07 * ((i * 7 + o.seed) % 3)), a = hang * d + A.v(-0.05, 0.05), P = (/** @type {number} */ x, /** @type {number} */ h) => [x * s * Math.cos(a) + h * Math.sin(a), y + h * Math.cos(a) - x * Math.abs(s) * Math.sin(Math.abs(a)) * (hang ? 1 : Math.sign(a))];
      if (v === 'broken' && i === 2) { A.poly([P(-0.06, 0.1), P(0.24, 0.1), P(0.3, 0), P(0.2, -0.04), P(0.22, -0.1), P(-0.06, -0.1)], as(WOOD, { t: 3.7 })); return; }
      A.poly([P(-0.1, 0.11), P(L - 0.1, 0.11), P(L, 0), P(L - 0.1, -0.11), P(-0.1, -0.11)], as(WOOD, { t: 3.9, solid: true, grey: 0.7 })); if (!hang) A.text(str, d * (L / 2 - 0.02) * Math.abs(s), y + 0.07, M('INK', 0.6, 'flat'), { worn: A.wear * 0.15 }); nail(A, 0, y + 0.03); nail(A, 0, y - 0.05);
    });
    if (v === 'broken') plank(A, 0.3, 0.05, 0.9, 0.1, 0.18, as(WOOD, { t: 3.5 })); A.blades(-0.3, 0.3, 0.34, GRASS, 8);
  },
});
T.notice_board = thing({
  size: [64, 74], box: [1.1, 1.1, 2.4, 0.4], states: { full: 'full', bare: 'bare', torn: 'torn' }, mark: [0, 1.4],
  art(A, o, v) {
    const m = as(WOOD, { t: 2.8 }), W = 1.5; post(A, -W / 2 - 0.04, 2.08, 0.12, m); post(A, W / 2 + 0.04, 2.05, 0.12, m, -0.01); A.one(() => { A.rect(-W / 2, 0.9, W, 0.98, as(m, { t: 2.4 })); A.rect(-W / 2 + 0.06, 0.96, W - 0.12, 0.86, M('SAND', 2.6, 'plain')); });
    A.poly([[-0.98, 1.98], [-0.86, 2.2], [0.88, 2.18], [1, 1.96]], M('TIMBER', 3, 'wood', { bw: 0.1, len: 0.3, grey: 0.6 }), { ny: -0.5 }); A.line([[-0.98, 1.97], [1, 1.95]], as(m, { t: 1.4 }), 2);
    const S = [[-0.6, 1.72, 0.26, 0.34], [-0.28, 1.74, 0.3, 0.22], [0.1, 1.7, 0.24, 0.3], [0.4, 1.73, 0.24, 0.19], [-0.3, 1.42, 0.2, 0.3], [-0.56, 1.28, 0.2, 0.16], [0.02, 1.32, 0.34, 0.25], [0.44, 1.44, 0.2, 0.28]];
    S.forEach(([x, y, w, h], i) => { if (v === 'bare' ? i !== 2 : A.r() > 0.86) { A.dot(x + w / 2, y, M('BRONZE', 4, 'flat')); return; } const a = A.v(-0.03, 0.03), R = A.pick(['PAPER', 'PAPER', 'CREAM', 'HAY']), c = M(R, R === 'PAPER' ? A.v(2.6, 3.8) : 4.6, 'plain'); A.poly(v === 'torn' && i % 2 ? [[x, y], [x + w, y + a], [x + w, y - h * 0.3], [x + w * 0.5, y - h * 0.6], [x + w * 0.3, y - h * 0.4], [x, y - h * 0.7]] : [[x, y], [x + w, y + a], [x + w + a, y - h], [x + a, y - h + a]], c); if (v === 'torn' && i % 2) return; A.dot(x + w / 2, y - 0.01, M('RED', 2, 'flat'));
      if (i === 2) { A.rect(x + 0.05, y - 0.19, w - 0.1, 0.13, M('INK', 2, 'flat')); A.disc(x + w / 2, y - 0.11, 0.035, 0.045, M('PAPER', 2, 'flat')); A.line([[x + 0.04, y - 0.24], [x + w - 0.04, y - 0.24]], M('RED', 1, 'flat')); } else for (let k = 0.06; k < h - 0.04; k += 0.058) A.line([[x + 0.03, y - k], [x + w * A.v(0.5, 0.88), y - k]], M('INK', 3, 'flat')); });
    A.blades(-0.95, 0.95, 0.24, GRASS, 8);
  },
});
T.milestone = thing({
  size: [18, 26], box: [0.6, 0.6, 0.9, 0.4], states: { standing: 'standing', leaning: 'leaning' },
  art(A, o, v) { const q = v === 'leaning' ? 0.16 : 0.02, W = 0.2, H = 0.7, m = as(ROCK, { t: 3.8 }); A.one(() => { A.poly([[W * 0.7 + q * H, H + 0.02], [W + 0.09 + q * 0.6, H - 0.1], [W + 0.09, 0], [W, 0]], as(m, { t: 2.3 }), { nx: 0.7 }); A.poly([[-W, 0], [-W + q * 0.5, H - 0.14], [-W * 0.5 + q * H, H], [W * 0.7 + q * H, H + 0.02], [W + q * 0.6, H - 0.12], [W, 0]], m); }); A.text(String(o.text ?? 17), q * 0.5, 0.5, M('INK', 2, 'flat'), { worn: 0.1 }); A.blades(-0.3, 0.36, 0.26, GRASS, 8); },
});

// ......................................................... the street
T.park_bench = thing({
  size: [62, 34], box: [1.1, 1.1, 1.2, 0.5], states: { whole: 'whole', broken: 'broken' }, seat: [0, -16], mark: [0, 0.6],
  art(A, o, v) {
    const m = A.r() > 0.4 ? painted('GREEN', 3.5, 'TIMBER') : as(WOOD, { t: 3.5, grey: 0.9 }), e = as(IRON, { t: 2.8 }), W = 0.82;
    for (const x of [-W + 0.06, W - 0.06]) { A.line([[x - 0.05, 0], [x, 0.24], [x + 0.02, 0.42], [x + 0.05, 0.9]], as(e, { t: 2 }), 3); }
    [0.84, 0.72, 0.6].forEach((y, i) => plank(A, -W, y + A.v(-0.01, 0.01), v === 'broken' && i === 1 ? 0.1 : W, y + (v === 'broken' && i === 0 ? -0.1 : A.v(-0.01, 0.01)), 0.1, as(m, { t: m.t - 0.5 })));
    A.flag = 2; for (let i = 0; i < 3; i++) { if (v === 'broken' && i === 2) { plank(A, -0.3, 0.1, 0.56, 0.42, 0.1, m); continue; } A.face([-W, 0.45, 0.08 - i * 0.16], [W * 2, 0, 0], [0, 0, -0.13], as(m, { solid: true }), { ny: -0.7, dt: 0.5 }); } A.flag = 0; A.rect(-W, 0.39, W * 2, 0.05, as(m, { t: m.t - 0.8, solid: true }));
    for (const x of [-W + 0.04, W - 0.08]) { A.line([[x, 0.62], [x + 0.02, 0.44], [x - 0.04, 0.2], [x + 0.02, -0.06]], e, 3); A.line([[x, 0.64], [x + 0.1, 0.66]], e, 2); }
    const k = o.left ?? A.pick(['paper', 'glove', 'nothing', 'cup', 'nothing']); if (k === 'paper') { A.poly([[0.2, 0.48], [0.5, 0.5], [0.54, 0.45], [0.22, 0.43]], M('PAPER', 3, 'plain')); A.dot(0.28, 0.48, M('INK', 2, 'flat'), 0, 0, 5, 1); } else if (k === 'glove') { A.lumps([[-0.4, 0.5, 0.05], [-0.33, 0.49, 0.045]], M('OXBLOOD', 4, 'plain'), { foot: 0.45 }); } else if (k === 'cup') A.drum(0.5, 0.45, 0.035, 0.1, M('PAPER', 3.4, 'flat'), { r2: 0.045, top: M('SEPIA', 1, 'flat') });
  },
});
T.bus_stop = thing({
  size: [110, 92], box: [1.9, 2.1, 2.9, 0.5], states: { lit: 'lit', dark: 'dark', broken: 'broken' }, seat: [-16, -16], mark: [0, 1.5],
  art(A, o, v) {
    const f = as(STEEL, { t: 2.9 }), W = 1.45, H = 2.25, on = v === 'lit';
    A.rect(-W, 0.35, W * 2, H - 0.5, M('NAVY', 2.6, 'glass')); for (const x of [-W, -0.5, 0.48, W - 0.06]) A.rect(x, 0, 0.06, H, f); A.rect(-W, 0.32, W * 2, 0.06, f); A.rect(-W, 1.0, W * 2, 0.04, as(f, { t: 2.2 }));
    if (v === 'broken') { A.poly([[-0.42, 1.9], [-0.1, 2.05], [0.3, 1.7], [0.42, 1.1], [0.1, 0.6], [-0.3, 0.8], [-0.4, 1.3]], M('INK', 1.4, 'flat')); for (let i = 0; i < 9; i++) A.dot(A.v(-0.6, 0.7), A.v(-0.12, 0.02), M('CLOTH', A.v(3, 6), 'flat'), 0, 0, 1 + (i % 2), 1); }
    A.one(() => { A.rect(0.62, 1.0, 0.66, 0.94, as(f, { t: 2 })); A.lit(on ? 84 : 0, () => A.rect(0.67, 1.05, 0.56, 0.84, M('PAPER', on ? 3 : 1.4, 'plain'))); }); { const k = on ? 60 : 0; A.lit(k, () => { A.rect(0.72, 1.4, 0.46, 0.4, M('BRINE', 4, 'plain')); A.disc(0.95, 1.58, 0.1, 0.12, M('OXBLOOD', 4, 'flat')); A.line([[0.72, 1.28], [1.1, 1.28]], M('INK', 2, 'flat'), 2); A.line([[0.72, 1.18], [1.0, 1.18]], M('INK', 3, 'flat')); }); }
    A.rect(-1.3, 1.24, 0.34, 0.5, M('PAPER', 2.9, 'plain')); for (let i = 0; i < 6; i++) A.line([[-1.27, 1.68 - i * 0.07], [-1.27 + A.v(0.15, 0.27), 1.68 - i * 0.07]], M('INK', 3, 'flat'));
    for (const x of [-1.2, 0.2]) A.rect(x, 0, 0.07, 0.42, as(f, { t: 2 })); A.flag = 2; A.face([-1.35, 0.46, 0.1], [1.75, 0, 0], [0, 0, -0.34], as(WOOD, { t: 3.4, bw: 0.12 }), { ny: -0.7, dt: 0.4 }); A.flag = 0; A.rect(-1.35, 0.4, 1.72, 0.06, as(WOOD, { t: 2.2, solid: true }));
    A.box(0, H, W * 2 + 0.5, 0.15, 1.3, as(f, { t: 3 }), { z: -0.2 }); if (on) A.lit(125, () => A.rect(-0.55, H - 0.07, 1.1, 0.05, M('SALT', 3, 'flat')));
    A.poly([[-W - 0.02, H], [-W + 0.1, H], [-W + 0.1, 0], [-W - 0.02, -0.08]], f); A.poly([[W, H], [W + 0.12, H], [W + 0.12, -0.08], [W, 0]], f);
    A.drum(1.86, 0, 0.1, 0.05, M('STONE', 2.8, 'rock')); A.rod(1.86, 0, 1.86, 2.65, 0.035, 0.035, f); A.rect(1.62, 2.3, 0.46, 0.36, painted('BRINE', 4, 'RUST')); A.text('BUS', 1.85, 2.56, M('PAPER', 4, 'flat')); A.rect(1.66, 2.06, 0.38, 0.2, painted('CLOTH', 4.9, 'RUST')); A.text(String(o.text ?? 9 + (o.seed % 60)), 1.85, 2.23, M('INK', 0.6, 'flat'));
    A.poly([[-0.9, 0.02], [-0.72, 0.06], [-0.66, 0], [-0.82, -0.05]], M('PAPER', 2.6, 'plain')); if (A.r() > 0.5) A.drum(0.9, 0, 0.05, 0.14, M('PAPER', 3, 'flat'), { r2: 0.06 });
  },
  lamps: (o, v) => (v === 'lit' ? [{ kind: 'lamp', x: 0, y: 2.15, radius: 120, k: 0.75, angle: 70, color: 'fluor', scatter: 0.12 }, { kind: 'glow', x: 0.95, y: 1.45, radius: 46, k: 0.4, color: 'cold' }] : []),
});
T.phone_box = thing({
  size: [36, 88], box: [0.9, 1.2, 2.8, 0.4], states: { lit: 'lit', dark: 'dark', open: 'open', off_hook: 'off_hook', broken: 'broken' }, mark: [0, 1.5], ramps: ['INK'],
  art(A, o, v) {
    const on = v !== 'dark' && v !== 'broken', m = painted(o.look === 'green' ? 'GREEN' : 'PILLAR', 3, 'RUST'), W = 0.45, side = 0.2, H = 2.34, g = on ? M('GLOW', 1.9, 'glass') : M('NAVY', 2.2, 'glass'), e = on ? 46 : 0;
    A.one(() => { A.poly([[W, H], [W + side, H - 0.05], [W + side, 0.05], [W, 0]], as(m, { t: 1.9 }), { nx: 0.75 }); A.rect(-W, 0, W * 2, H, m); });
    A.poly([[-W - 0.03, H], [-W + 0.06, H + 0.14], [W - 0.04, H + 0.14], [W + side, H + 0.1], [W + side + 0.03, H - 0.05], [W + 0.03, H]], as(m, { t: 3.6 }), { ny: -0.4 }); A.lit(on ? 110 : 0, () => A.rect(-W + 0.07, H - 0.2, W * 2 - 0.14, 0.13, M('PAPER', on ? 4 : 2, 'flat'))); A.text('PHONE', 0, H - 0.085, M('INK', 0.5, 'flat')); 
    const X0 = -W + 0.09, X1 = W - 0.09, Y0 = 0.4, Y1 = H - 0.28, open = v === 'open';
    // inside: the set, the shelf, whoever was there left the receiver hanging
    A.lit(e, () => A.rect(X0, Y0, X1 - X0, Y1 - Y0, g)); A.rect(-0.16, 1.16, 0.3, 0.46, M('INK', 1, 'flat')); A.rect(-0.12, 1.42, 0.14, 0.14, as(STEEL, { t: 3.6, k: 'flat' })); if (v === 'off_hook') { A.line([[0.1, 1.5], [0.2, 1.1], [0.16, 0.84]], M('INK', 1, 'flat')); A.rect(0.12, 0.66, 0.07, 0.2, M('INK', 0, 'flat')); } else A.rect(0.05, 1.34, 0.07, 0.24, M('INK', 2, 'flat')); A.rect(X0, 1.08, X1 - X0, 0.05, as(m, { t: 1.4 }));
    if (!open) { for (let i = 1; i < 8; i++) { const y = Y0 + (Y1 - Y0) * i / 8; A.line([[X0, y], [X1, y]], as(m, { k: 'flat', t: 2.7 })); } for (const x of [X0 + 0.13, X1 - 0.16]) A.line([[x, Y0], [x, Y1]], as(m, { k: 'flat', t: 2.7 })); A.rect(X1 - 0.02, 1.2, 0.05, 0.14, M('BRONZE', 4.6, 'flat')); }
    for (let i = 1; i < 7; i++) { const y = Y0 + (Y1 - Y0) * i / 7; A.lit(e, () => A.poly([[W + 0.05, y - 0.02], [W + side - 0.05, y - 0.05], [W + side - 0.05, y - 0.2], [W + 0.05, y - 0.2]], as(g, { t: g.t - 0.8, k: 'flat' }))); }
    if (open) { A.one(() => { A.poly([[-W, H - 0.24], [-W - 0.36, H - 0.34], [-W - 0.36, -0.1], [-W, 0.06]], as(m, { t: 2.6 }), { nx: -0.6 }); for (let i = 0; i < 6; i++) { const y = Y0 + 0.1 + i * 0.25; A.poly([[-W - 0.05, y + 0.18], [-W - 0.31, y + 0.13], [-W - 0.31, y - 0.06], [-W - 0.05, y]], M('NAVY', 2.6, 'flat')); } }); }
    if (v === 'broken') { for (const [x, y] of [[-0.3, 1.7], [0.06, 0.9], [-0.1, 2.0], [0.2, 1.46]]) A.rect(x, y, 0.13, 0.17, DARK); A.poly([[-W, 0.06], [-W - 0.2, 0.02], [-W + 0.1, -0.06]], as(m, { t: 2 })); for (let i = 0; i < 8; i++) A.dot(A.v(-0.6, 0.6), A.v(-0.1, 0), M('CLOTH', A.v(3, 6), 'flat')); }
    A.rect(-W - 0.03, 0, W * 2 + 0.06, 0.08, as(M('STONE', 2.6, 'rock'), {})); A.blades(0.5, 0.75, 0.3, GRASS, 4);
  },
  lamps: (o, v) => (v !== 'dark' && v !== 'broken' ? [{ kind: 'glow', x: 0, y: 1.5, radius: 78, k: 0.85, color: o.color, flicker: v === 'off_hook' ? 'tube' : 'none' }] : []),
  live(D, t, o, v) { if (v === 'off_hook') { const a = Math.round(Math.sin(t * 1.7) * 1.4); D.rect(0.155 + a / D.k, 0.84, 1, 1, 'INK', 1, 0, 0.01); } },
});
T.mailbox = thing({
  size: [24, 46], box: [0.8, 0.8, 1.6, 0.4], states: { shut: 'shut', flag: 'flag', open: 'open', stuffed: 'stuffed', battered: 'battered' }, mark: [0, 1.15],
  art(A, o, v) {
    const m = v === 'battered' ? as(TIN, { t: 3.3, rust: 0.8 }) : A.r() > 0.35 ? as(TIN, { t: 4.1 }) : painted(A.pick(['BRINE', 'OXBLOOD', 'GREEN']), 3.6, 'RUST'), q = v === 'battered' ? -0.12 : A.v(-0.04, 0.04), y = 1.02, L = 0.34, r = 0.13;
    post(A, 0, y, 0.11, GREY, q); const X = q * y; plank(A, X - 0.28, y, X + 0.26, y, 0.05, GREY); A.line([[X + 0.2, y - 0.02], [X + 0.02, y - 0.26]], GREY, 2);
    const k = v === 'battered' ? -0.06 : 0; A.one(() => { const P = []; for (let i = 0; i <= 8; i++) { const a = Math.PI * i / 8; P.push([X - L + Math.cos(a) * 0.06, y + 0.14 + Math.sin(a) * r]); } A.poly([[X - L, y + 0.14 + r], [X + L, y + 0.14 + r + k], [X + L + 0.05, y + 0.18 + k], [X + L + 0.05, y + 0.03], [X - L, y + 0.03]], m); A.line([[X - L, y + 0.14 + r], [X + L, y + 0.14 + r + k]], as(m, { t: m.t + 0.9 })); A.line([[X - L + 0.06, y + 0.07], [X + L, y + 0.07]], as(m, { t: m.t - 0.9 })); void P; });
    if (v === 'open' || v === 'stuffed') { A.disc(X - L, y + 0.15, 0.07, r, M('INK', 0.8, 'flat')); if (v === 'stuffed') { A.poly([[X - L - 0.16, y + 0.2], [X - L + 0.06, y + 0.24], [X - L + 0.06, y + 0.1], [X - L - 0.14, y + 0.07]], M('PAPER', 3.4, 'plain')); A.poly([[X - L - 0.1, y + 0.13], [X - L + 0.05, y + 0.12], [X - L + 0.05, y + 0.05], [X - L - 0.12, y + 0.02]], M('CREAM', 5, 'plain')); } A.line([[X - L, y + 0.03], [X - L - 0.15, y - 0.06]], as(m, { t: m.t + 0.4 }), 2); } else A.disc(X - L, y + 0.15, 0.075, r, as(m, { t: m.t - 0.6 }));
    const up = v === 'flag' || v === 'stuffed'; A.line(up ? [[X + 0.1, y + 0.12], [X + 0.1, y + 0.42]] : [[X + 0.1, y + 0.12], [X + 0.32, y + 0.13]], M('RED', 2, 'flat')); if (up) A.rect(X + 0.1, y + 0.34, 0.11, 0.09, M('RED', 2.4, 'flat')); else A.rect(X + 0.24, y + 0.09, 0.09, 0.08, M('RED', 2, 'flat'));
    if (o.text ?? o.seed % 2) A.text(String(o.text ?? 10 + (o.seed * 7) % 88), X - 0.05, y + 0.22, M('INK', 0.6, 'flat'), { worn: 0.05 }); A.blades(-0.22, 0.26, 0.38, GRASS, 9); A.dot(-0.1, 0.34, M('HAZARD', 4, 'flat'), 0, 0, 2, 2); A.dot(0.16, 0.28, M('HAZARD', 4.4, 'flat'), 0, 0, 2, 1);
  },
});
T.post_box = thing({
  size: [22, 58], box: [0.6, 0.6, 1.9, 0.4], states: { shut: 'shut', open: 'open' }, mark: [0, 1.25],
  art(A, o, v) { const m = painted('PILLAR', 3.1, 'RUST'); A.drum(0, 0, 0.27, 0.12, as(M('IRON', 2, 'plain'), {})); A.drum(0, 0.12, 0.24, 1.3, m); A.drum(0, 1.42, 0.28, 0.07, m); A.lumps([[0, 1.5, 0.25]], m, { squash: 0.42, rag: 0, foot: 1.48 }); A.rect(-0.13, 1.24, 0.26, 0.055, M('INK', 0, 'flat')); A.rect(-0.1, 0.94, 0.2, 0.2, M('PAPER', 3, 'plain')); A.line([[-0.07, 1.08], [0.06, 1.08]], M('INK', 2, 'flat')); A.line([[-0.07, 1.02], [0.04, 1.02]], M('INK', 3, 'flat'));
    if (v === 'open') { A.rect(-0.14, 0.3, 0.28, 0.5, M('INK', 0.6, 'flat')); for (let i = 0; i < 4; i++) A.poly([[-0.12 + i * 0.05, 0.32 + i * 0.04], [0.02 + i * 0.04, 0.36 + i * 0.04], [0.04 + i * 0.03, 0.3], [-0.1, 0.3]], M('PAPER', 2 + (i % 3), 'plain')); A.poly([[-0.14, 0.82], [-0.36, 0.76], [-0.36, 0.24], [-0.14, 0.3]], as(m, { t: 2.6 }), { nx: -0.6 }); A.poly([[0.3, 0.02], [0.44, 0.04], [0.47, -0.02], [0.33, -0.04]], M('PAPER', 3.6, 'plain')); } else { A.line([[-0.14, 0.82], [0.13, 0.82]], as(m, { t: 1.6, k: 'flat' })); A.line([[0.13, 0.82], [0.13, 0.28]], as(m, { t: 1.6, k: 'flat' })); A.dot(0.07, 0.58, M('BRONZE', 4.6, 'flat'), 0, 0, 2, 2); } },
});
T.market_stall = thing({
  size: [96, 84], box: [1.7, 1.7, 2.7, 0.5], states: { open: 'open', closed: 'closed', ruined: 'ruined' }, mark: [0, 1.1],
  art(A, o, v) {
    const m = as(WOOD, { t: 3 }), W = 1.15, a = A.pick(['OXBLOOD', 'GREEN', 'BRINE', 'HAZARD']), sag = v === 'ruined' ? 0.55 : 0;
    for (const x of [-W, W]) post(A, x, 2.3 - (x > 0 ? sag : 0), 0.08, as(m, { t: 2.3 }), x > 0 && sag ? -0.1 : 0);
    if (v !== 'ruined') for (let i = 0; i < 5; i++) { const x = -0.95 + i * 0.44 + A.v(-0.06, 0.06); if (A.r() > 0.75) continue; A.line([[x, 2.14], [x, 1.95]], as(IRON, { t: 2 })); A.pick([() => A.lumps([[x, 1.86, 0.08], [x, 1.76, 0.07], [x + 0.02, 1.67, 0.05]], M('HAY', 4, 'plain')), () => A.rod(x, 1.94, x + 0.02, 1.6, 0.04, 0.05, M('OXBLOOD', 3.4, 'plain')), () => A.lumps([[x, 1.84, 0.1]], M('TARP', 3.4, 'straw'))])(); }
    A.box(0, 0, W * 2 - 0.1, 0.78, 0.5, as(m, { bw: 0.16 }), { z: 0.1 }); A.flag = 2; A.face([-W - 0.08, 0.84, -0.25], [W * 2 + 0.16, 0, 0], [0, 0, 0.5], as(m, { t: 3.8 }), { ny: -0.7 }); A.flag = 0; A.rect(-W - 0.08, 0.77, W * 2 + 0.16, 0.06, as(m, { t: 2.4, solid: true }));
    if (v === 'closed') { A.poly([[-W - 0.02, 1.08], [-0.4, 1.2], [0.3, 1.1], [W + 0.04, 1.16], [W + 0.06, 0.5], [0.5, 0.42], [-0.2, 0.5], [-W - 0.04, 0.44]], as(SHEET, { t: 3 })); A.hang(-W - 0.03, 0.9, W + 0.05, 0.84, 0.05, ROPE); }
    else { const G = [['FOLIAGE', 4], ['OXBLOOD', 4.4], ['COPPER', 4.6], ['BONE', 4.4], ['GRASS', 4]]; for (let i = 0; i < 5; i++) { const x = -W + 0.06 + i * 0.46, g = G[(i + o.seed) % 5]; if (v === 'ruined' && i % 2) { A.lumps([[x + 0.2, 0.05, 0.05], [x + 0.34, 0.03, 0.05], [x + 0.1, 0.0, 0.045]], M(String(g[0]), Number(g[1]) - 0.8, 'plain')); continue; } const P = []; for (let k = 0; k < 7; k++) P.push([x + 0.05 + A.r() * 0.28, 1.02 + A.r() * 0.08, 0.055]); A.lumps(P, M(String(g[0]), Number(g[1]), 'plain'), { rag: 0.2, foot: 0.9 }); A.poly([[x - 0.02, 1.0], [x + 0.4, 1.0], [x + 0.38, 0.86], [x, 0.86]], as(WOOD, { t: 3.9 })); } A.line([[1.0, 1.26], [1.0, 0.86]], IRON); A.disc(1.0, 1.28, 0.1, 0.1, M('CLOTH', 4.8, 'flat')); A.dot(1.0, 1.31, M('RED', 2, 'flat'), 0, 0, 1, 3); }
    // the awning in strips, its edge scalloped, one strip mended with another cloth
    for (let i = 0; i < 11; i++) { const x0 = -W - 0.22 + i * (2 * W + 0.44) / 11, x1 = x0 + (2 * W + 0.44) / 11, d = (/** @type {number} */ x) => sag * clamp((x + 0.4) / W, 0, 1.1), c = i === (o.seed * 5) % 11 ? 'TARP' : i % 2 ? a : 'CLOTH', st = M(c, c === 'CLOTH' ? 4.6 : 3.6, 'cloth'); if (v === 'ruined' && (i === 3 || i === 7)) { A.poly([[x0 * 0.88, 2.5 - d(x0)], [x1 * 0.88, 2.5 - d(x1)], [x1 * 0.95, 2.3 - d(x1)], [x0 * 0.9, 2.15 - d(x0)]], st); continue; } A.one(() => { A.poly([[x0 * 0.86, 2.52 - d(x0)], [x1 * 0.86, 2.52 - d(x1)], [x1, 2.16 - d(x1)], [x0, 2.16 - d(x0)]], st, { ny: -0.4 }); A.poly([[x0, 2.16 - d(x0)], [x1, 2.16 - d(x1)], [x1 - 0.03, 2.03 - d(x1)], [(x0 + x1) / 2, 1.98 - d(x0)], [x0 + 0.03, 2.03 - d(x0)]], as(st, { t: st.t - 1 })); }); }
    pail(A, 1.38, 0, 0.13, as(WOOD, { t: 3, bw: 0.07 }), M('COPPER', 3.6)); A.stone(-1.36, 0, 0.3, 0.34, M('SAND', 3, 'cloth'));
  },
});
T.toll_booth = thing({
  size: [150, 96], box: [1.1, 4, 3, 0.5], states: { down: 0, up: 1, dark_down: 0.001, dark_up: 1.001 }, mark: [0, 1.5],
  art(A, o, v) {
    const on = !(Math.abs(v * 1000 % 1000 - 1) < 0.5), m = painted(o.seed % 2 ? 'CREAM' : 'BRINE', 3.7, 'RUST'), W = 0.62;
    A.box(0, 0, 1.55, 0.12, 1.2, M('STONE', 2.9, 'rock'), { yaw: 0.1 }); A.box(0, 0.12, W * 2, 2.1, 0.9, as(m, {}), { yaw: 0.16 }); A.box(0, 2.2, W * 2 + 0.5, 0.13, 1.3, as(STEEL, { t: 2.8 }), { yaw: 0.16 });
    A.one(() => { A.rect(-0.52, 1.1, 0.72, 0.82, as(IRON, { t: 2 })); A.lit(on ? 92 : 0, () => A.rect(-0.47, 1.14, 0.62, 0.74, on ? M('GLOW', 2.4, 'glass') : M('NAVY', 2, 'glass'))); }); if (on) A.lit(60, () => { A.rect(-0.47, 1.62, 0.62, 0.05, M('SEPIA', 2, 'flat')); A.rect(-0.36, 1.66, 0.12, 0.1, M('OXBLOOD', 3, 'flat')); A.rect(-0.1, 1.66, 0.06, 0.16, M('GREEN', 3, 'flat')); }); A.flag = 2; A.rect(-0.6, 1.04, 0.86, 0.07, as(STEEL, { t: 4 })); A.flag = 0;
    A.rect(-0.5, 0.5, 0.66, 0.36, painted('CLOTH', 4.8, 'RUST')); lines(A, String(o.text ?? 'TOLL\n2 KR'), -0.17, 0.83, M('INK', 0.6, 'flat')); A.line([[0.3, 0.14], [0.3, 2.0]], as(m, { t: 2.2, k: 'flat' })); A.dot(0.36, 1.1, M('BRONZE', 4.6, 'flat'), 0, 0, 2, 2);
    const a = v * 1.2, px = 1.14, L = 2.7; A.box(px, 0, 0.3, 0.98, 0.3, painted('HAZARD', 3.6, 'RUST'), { yaw: 0.2 }); A.box(px - 0.34 * Math.cos(a), 0.94 - 0.3 * Math.sin(a) - 0.1, 0.3, 0.22, 0.2, as(IRON, { t: 2.4 }));
    for (let i = 0; i < 7; i++) { const u0 = -0.3 + (L + 0.3) * i / 7, u1 = -0.3 + (L + 0.3) * (i + 1) / 7; plank(A, px + Math.cos(a) * u0, 1.0 + Math.sin(a) * u0, px + Math.cos(a) * u1, 1.0 + Math.sin(a) * u1, 0.1, i % 2 ? painted('CLOTH', 5, 'RUST') : painted('PILLAR', 3, 'RUST')); } if (v < 0.5) A.disc(px + L - 0.15, 0.86, 0.09, 0.09, M('RED', 2, 'flat')); A.rod(px + L + 0.05, 0, px + L + 0.05, 0.94, 0.045, 0.04, as(IRON, { t: 3 }));
    A.blades(-0.9, -0.66, 0.3, GRASS, 5);
  },
  lamps: (o, v) => (Math.abs(v * 1000 % 1000 - 1) < 0.5 ? [] : [{ kind: 'glow', x: -0.16, y: 1.5, radius: 84, k: 0.8, color: o.color }]),
});

// ......................................................... the churchyard
T.grave = thing({
  size: [34, 50], box: [1.1, 1.1, 1.6, 0.6], states: { old: 'old', fresh: 'fresh', open: 'open', toppled: 'toppled' }, mark: [0, 0.9], ramps: ['INK'],
  art(A, o, v) {
    const style = o.style ?? A.pick(['tablet', 'tablet', 'cross', 'wood', 'slab', 'rough']), q = v === 'old' ? A.v(-0.16, 0.16) : A.v(-0.03, 0.03), m = as(ROCK, { t: A.v(3.1, 3.9), r: A.pick(['STONE', 'STONE', 'SLATE']) }), side = as(m, { t: m.t - 1.5 });
    const S = (/** @type {number} */ x, /** @type {number} */ y) => [x + q * y, y], down = v === 'toppled';
    if (!down) {
      if (style === 'tablet' || style === 'rough') {
        const W = A.v(0.22, 0.3), H = A.v(0.72, 1.05), P = style === 'rough' ? [[-W, 0], [-W * 0.95, H * 0.7], [-W * 0.5, H], [W * 0.3, H * 0.93], [W, H * 0.66], [W * 0.94, 0]] : [[-W, 0], [-W, H * 0.8], [-W * 0.72, H * 0.93], [-W * 0.3, H], [W * 0.3, H], [W * 0.72, H * 0.93], [W, H * 0.8], [W, 0]];
        A.one(() => { A.poly(P.map(([x, y]) => S(x + 0.1, y - 0.03)), side, { nx: 0.7 }); A.poly(P.map(([x, y]) => S(x, y)), m, { nx: -0.1 }); });
        if (style === 'tablet') { A.text(String(o.text ?? A.pick(['RIP', '1871', '1888', 'E.V.'])), q * H * 0.68, H * 0.76, as(m, { t: m.t - 2, k: 'flat' }), { worn: A.wear * 0.5 }); for (let i = 0; i < 2; i++) A.line([S(-W * 0.6, H * 0.44 - i * 0.1), S(W * A.v(0.2, 0.6), H * 0.44 - i * 0.1)], as(m, { t: m.t - 1.2, k: 'flat' })); }
        if (A.wear > 0.55 && style === 'tablet') { A.line([S(W, H * 0.62), S(W * 0.3, H * 0.52), S(0, H * 0.3), S(-W * 0.4, H * 0.24)], as(m, { t: 0.6, k: 'flat' })); }
      } else if (style === 'cross') { A.stone(q * 0.1, -0.02, 0.6, 0.2, m); A.one(() => { A.poly([S(0.13, 1.22), S(0.13, 0.15), S(0.05, 0.15), S(0.05, 1.25)], side, { nx: 0.7 }); A.poly([S(-0.08, 1.26), S(0.07, 1.26), S(0.1, 0.14), S(-0.12, 0.14)], m); A.poly([S(-0.32, 0.98), S(0.32, 0.98), S(0.32, 0.82), S(-0.32, 0.82)], m); }); A.disc(S(0, 0.9)[0], 0.9, 0.19, 0.19, as(m, { t: m.t + 0.3 }), { hole: 0.66 }); }
      else if (style === 'wood') { const w = as(GREY, { t: 3.5 }); post(A, 0, 1.02, 0.1, w, q); plank(A, ...S(-0.3, 0.76), ...S(0.3, 0.72), 0.1, as(w, { t: 4 })); nail(A, ...S(0, 0.74)); if (o.text) A.text(String(o.text), S(0, 0.78)[0], 0.78, M('INK', 0.5, 'flat')); if (A.r() > 0.4) { A.line([S(-0.1, 0.94), S(0.02, 0.88), S(0.1, 0.94)], M('OXBLOOD', 3.6, 'flat')); A.line([S(0.06, 0.9), S(0.14, 0.62)], M('OXBLOOD', 3, 'flat')); } }
      else { A.box(0, 0, 0.7, 0.42, 1.0, m, { yaw: 0.2 }); A.box(0, 0.42, 0.86, 0.1, 1.14, as(m, { t: m.t + 0.3 }), { yaw: 0.2 }); A.line([[-0.2, 0.3], [0.16, 0.3]], as(m, { t: m.t - 1.6, k: 'flat' })); A.line([[-0.14, 0.2], [0.1, 0.2]], as(m, { t: m.t - 1.4, k: 'flat' })); }
    } else { A.one(() => { A.poly([[-0.62, 0.0], [-0.44, 0.2], [0.3, 0.25], [0.5, 0.22], [0.6, 0.13], [0.5, 0.01]], as(m, { t: m.t + 0.7 }), { ny: -0.6 }); A.poly([[-0.62, 0.0], [0.5, 0.01], [0.6, 0.13], [0.6, 0.03], [0.5, -0.1], [-0.6, -0.11]], side); }); A.stone(-0.66, -0.02, 0.3, 0.16, m); A.line([[-0.24, 0.15], [0.28, 0.17]], as(m, { t: m.t - 1.4, k: 'flat' })); A.line([[-0.3, 0.07], [0.12, 0.08]], as(m, { t: m.t - 1.2, k: 'flat' })); }
    // the ground before it
    const e = M('SOIL', 3.2, 'soil');
    if (v === 'fresh') { A.lumps([[-0.5, 0.02, 0.22], [-0.2, 0.06, 0.26], [0.14, 0.05, 0.27], [0.5, 0.0, 0.22], [0.02, -0.06, 0.28]], e, { squash: 0.7, rag: 0.15, foot: -0.16 }); for (let i = 0; i < 4; i++) A.dot(A.v(-0.5, 0.5), A.v(0.02, 0.2), M('CLOTH', 5, 'flat'), 0, 0, 2, 1); }
    else if (v === 'open') { A.flag = 1; A.poly([[-0.72, 0.06], [0.66, 0.06], [0.84, -0.2], [-0.9, -0.2]], M('INK', 0, 'flat')); A.poly([[-0.72, 0.06], [0.66, 0.06], [0.68, -0.02], [-0.76, -0.02]], M('SOIL', 1.6, 'soil')); A.flag = 0; A.lumps([[0.92, 0.06, 0.18], [1.0, 0.16, 0.12], [0.8, 0.0, 0.14]], e, { rag: 0.3, foot: -0.14 }); A.line([[1.02, 0.1], [0.92, 0.9]], as(WOOD, { t: 4, solid: true }), 2); A.line([[0.86, 0.92], [0.98, 0.9]], as(WOOD, { t: 4, solid: true }), 2); }
    else { A.blades(-0.45, 0.5, 0.24, GRASS, 12); if (style !== 'slab' && A.r() > 0.5) { A.drum(0.34, -0.06, 0.05, 0.12, M('GREEN', 3.4, 'glass')); A.line([[0.34, 0.06], [0.3, 0.2]], LEAF); A.line([[0.35, 0.06], [0.42, 0.17]], LEAF); A.dot(0.29, 0.22, M('OXBLOOD', 2.6, 'flat'), 0, 0, 2, 2); } }
  },
});
T.iron_cross = thing({
  size: [26, 52], box: [0.6, 0.6, 1.6, 0.4], states: { upright: 'upright', leaning: 'leaning' }, mark: [0, 1],
  art(A, o, v) { const m = as(IRON, { t: 3, rust: 0.7 }), q = v === 'leaning' ? 0.2 : A.v(-0.03, 0.03), S = (/** @type {number} */ x, /** @type {number} */ y) => [x + q * y, y]; A.stone(0, -0.03, 0.46, 0.2, ROCK); A.line([S(0, 0.1), S(0, 1.34)], m, 3); A.line([S(-0.34, 0.98), S(0.34, 0.98)], m, 3); for (const [x, y] of [[0, 1.38], [-0.38, 0.98], [0.38, 0.98]]) A.disc(...S(x, y), 0.06, 0.06, as(m, { t: 3.6 })); A.disc(...S(0, 0.98), 0.17, 0.17, m, { hole: 0.72 }); A.disc(...S(0, 0.6), 0.1, 0.12, M('CLOTH', 4.6, 'flat')); A.dot(...S(-0.03, 0.64), M('INK', 2, 'flat'), 0, 0, 2, 3); A.blades(-0.3, 0.3, 0.3, GRASS, 8); },
});
T.statue = thing({
  size: [44, 104], box: [0.9, 2.3, 3.2, 0.5], states: { whole: 'whole', headless: 'headless', turned: 'turned', gone: 'gone', toppled: 'toppled' }, mark: [0, 2.35],
  art(A, o, v) {
    const style = o.style ?? A.pick(['saint', 'angel', 'soldier', 'mother']), m = o.bronze || (o.seed % 3 === 0 && style === 'soldier') ? M('COPPER', 3.2, 'cloth', {}) : M('STONE', 4, 'cloth', {}), base = M('STONE', 3.1, 'rock'), d = v === 'turned' ? -1 : 1;
    if (o.bronze || m.r === ramp('COPPER')) { m.r = ramp('AQUA'); m.t = 2.7; }
    A.box(0, 0, 0.92, 0.16, 0.9, base, { yaw: 0.18 }); A.box(0, 0.16, 0.72, 0.7, 0.68, as(base, { t: 3.3 }), { yaw: 0.18 }); A.box(0, 0.86, 0.86, 0.1, 0.84, as(base, { t: 3.8 }), { yaw: 0.18 }); A.rect(-0.24, 0.38, 0.4, 0.26, as(M('BRONZE', 2.4, 'plain'), {})); A.line([[-0.18, 0.56], [0.1, 0.56]], M('BRONZE', 4, 'flat')); A.line([[-0.18, 0.47], [0.04, 0.47]], M('BRONZE', 3.6, 'flat'));
    const B = 0.99; if (v === 'gone' || v === 'toppled') { A.flag = 1; for (const x of [-0.14, 0.08]) { A.poly([[x - 0.07, B + 0.05], [x + 0.06, B + 0.06], [x + 0.1, B], [x - 0.05, B - 0.02]], M('INK', 1.2, 'flat')); } A.flag = 0; A.line([[-0.1, B + 0.01], [-0.1, B + 0.12]], RUSTY); A.line([[0.12, B], [0.14, B + 0.1]], RUSTY); if (v === 'gone') return; }
    const fig = (/** @type {(x:number,y:number)=>number[]} */ F, /** @type {number} */ R) => {
      const P = (/** @type {number[][]} */ a, dt = 0, nx = 0) => A.poly(a.map(([x, y]) => F(x * d, y)), m, { dt, nx });
      const ball = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ r, dt = 0) => { const c = F(x * d, y); A.disc(c[0], c[1], r, r * 1.2, as(m, { k: 'rock', lichen: 0, t: m.t + dt }), { round: true }); };
      void R;
      if (style === 'angel') { P([[-0.1, 1.5], [-0.5, 1.72], [-0.66, 1.2], [-0.56, 0.62], [-0.3, 0.9]], -0.9, -0.4); P([[0.1, 1.5], [0.36, 1.66], [0.46, 1.2], [0.36, 0.7], [0.16, 0.9]], -1.2, 0.5); }
      P([[-0.3, 0], [-0.25, 0.7], [-0.2, 1.05], [0.2, 1.05], [0.25, 0.6], [0.31, 0]], 0, 0); P([[0.02, 0], [0.06, 0.9], [0.18, 0.98], [0.31, 0]], -0.9, 0.5);
      P([[-0.2, 0.95], [-0.24, 1.4], [-0.1, 1.53], [0.1, 1.53], [0.22, 1.4], [0.18, 0.95]], 0.3, -0.2);
      if (style === 'soldier') { P([[0.24, 0.02], [0.3, 1.5], [0.35, 1.5], [0.32, 0.02]], -1.4); P([[0.14, 1.42], [0.3, 1.1], [0.24, 1.0], [0.08, 1.2]], 0.3); P([[-0.24, 1.42], [-0.32, 1.1], [-0.28, 0.86], [-0.18, 1.1]], -0.3); }
      else if (style === 'mother') { P([[-0.24, 1.38], [-0.3, 1.1], [0.1, 1.02], [0.24, 1.16], [0.24, 1.4]], 0.2); ball(0.12, 1.32, 0.09, 0.8); }
      else if (o.arm ?? style === 'angel') { P([[0.12, 1.5], [0.3, 1.74], [0.34, 2.0], [0.42, 1.98], [0.38, 1.68], [0.2, 1.38]], 0.4); P([[-0.24, 1.4], [-0.3, 1.1], [-0.02, 1.04], [-0.02, 1.14], [-0.18, 1.2]], 0.2); }
      else { P([[-0.22, 1.46], [-0.34, 1.16], [-0.4, 0.74], [-0.26, 0.7], [-0.12, 1.02]], 0.5, -0.4); P([[0.18, 1.48], [0.34, 1.3], [0.52, 1.36], [0.5, 1.12], [0.32, 0.86], [0.2, 1.06]], -0.5, 0.3); P([[0.46, 1.36], [0.58, 1.5], [0.63, 1.47], [0.52, 1.3]], 0.9); P([[-0.34, 1.02], [-0.1, 1.06], [-0.06, 0.86], [-0.3, 0.8]], -1.5); for (const x of [-0.14, 0.02, 0.15]) { const a = F(x * d, 0.72), b = F(x * 1.5 * d, 0.05); A.line([a, b], as(m, { t: 1.6, k: 'flat' })); } }
      if (v !== 'headless') { ball(0.01, 1.68, 0.115, 0.2); if (style !== 'soldier') P([[-0.16, 1.5], [-0.15, 1.78], [-0.02, 1.86], [0.06, 1.82], [-0.06, 1.66], [-0.07, 1.48]], -0.7); else { P([[-0.15, 1.72], [-0.1, 1.86], [0.08, 1.87], [0.15, 1.72]], -0.4); } const e = F(0.045 * d, 1.69); A.dot(e[0], e[1], as(m, { t: 0.8, k: 'flat' }), 0, 0, 1, 1); if (A.r() > 0.3) { const k = F(0.045 * d, 1.66); A.line([k, [k[0], k[1] - 0.14]], as(m, { t: 1.5, k: 'flat' })); } }
      else { P([[-0.07, 1.5], [-0.05, 1.63], [-0.01, 1.57], [0.05, 1.6], [0.07, 1.5]], -1.6); P([[-0.05, 1.56], [-0.04, 1.63], [0, 1.58], [0.05, 1.6], [0.05, 1.56]], 1.4); }
    };
    if (v === 'toppled') { const a = 1.44, c = Math.cos(a), s = Math.sin(a); void c; void s; fig((x, y) => [0.1 + y * 0.96, 0.26 - x * 0.92 - y * 0.05], 1); A.stone(-0.72, -0.04, 0.22, 0.14, as(m, { k: 'rock' })); return; }
    fig((x, y) => [x, B + y], 0); if (v === 'headless') { A.stone(0.64, -0.02, 0.26, 0.24, as(m, { k: 'rock' })); A.dot(0.6, 0.12, as(m, { t: 1, k: 'flat' }), 0, 0, 2, 1); A.stone(0.42, -0.04, 0.1, 0.07, as(m, { k: 'rock' })); }
    if (A.r() > 0.5) { A.dot(-0.12, B + 1.55, M('CLOTH', 5.6, 'flat'), 0, 0, 2, 1); A.dot(-0.18, B + 1.44, M('CLOTH', 5.2, 'flat'), 0, 0, 1, 3); } A.blades(-0.6, 0.6, 0.24, GRASS, 9);
  },
});
T.stone_altar = thing({
  size: [84, 40], box: [1.3, 1.3, 1.6, 0.5], states: { bare: 'bare', offerings: 'offerings', lit: 'lit', cracked: 'cracked' }, mark: [0, 1], ramps: ['FLAME', 'GLOW'],
  art(A, o, v) {
    const m = as(ROCK, { t: 3.3 }); A.stone(-0.62, 0, 0.5, 0.66, as(m, { t: 2.7 }), { seed: 3 }); A.stone(0.66, 0, 0.44, 0.68, as(m, { t: 2.9 }), { seed: 9 }); A.stone(0.06, 0, 0.36, 0.5, as(m, { t: 2.1 }));
    const top = [[-1.08, 0.72], [-0.96, 0.92], [-0.3, 0.97], [0.5, 0.94], [1.02, 0.9], [1.14, 0.74], [0.9, 0.62], [0.2, 0.6], [-0.7, 0.61]];
    if (v === 'cracked') { A.poly([[-1.08, 0.66], [-0.94, 0.9], [-0.06, 0.68], [-0.02, 0.36], [-0.8, 0.54]], m); A.poly([[0.02, 0.4], [0.06, 0.72], [1.0, 0.92], [1.12, 0.74], [0.84, 0.6]], m); }
    else { A.poly(top, m); A.flag = 2; A.poly([[-0.96, 0.92], [-0.3, 0.97], [0.5, 0.94], [1.02, 0.9], [0.8, 0.84], [-0.8, 0.85]], as(m, { t: 4.2 }), { ny: -0.7 }); A.flag = 0; for (const [x, k] of [[-0.66, 0], [-0.3, 1], [0.1, 2], [0.52, 1]]) { const c = as(m, { t: 1.4, k: 'flat' }); if (k === 0) { A.disc(x, 0.74, 0.07, 0.07, c, { hole: 0.6 }); } else if (k === 1) A.line([[x - 0.06, 0.68], [x, 0.8], [x + 0.06, 0.68], [x - 0.06, 0.74]], c); else { A.line([[x, 0.68], [x, 0.8]], c); A.line([[x - 0.06, 0.76], [x + 0.06, 0.76]], c); } } }
    if (v === 'offerings' || v === 'lit') { const w = M('CREAM', 5.4, 'plain'); for (const [x, h] of [[-0.78, 0.13], [-0.64, 0.07], [0.72, 0.1], [0.84, 0.16]]) { A.rect(x - 0.03, 0.9, 0.07, h, w); A.line([[x - 0.03, 0.92], [x - 0.04, 0.82]], w); } A.drum(-0.2, 0.91, 0.1, 0.07, M('BRONZE', 3.6, 'plain'), { r2: 0.15, top: M('OXBLOOD', 2, 'flat') }); A.lumps([[0.2, 0.96, 0.05], [0.3, 0.95, 0.045], [0.26, 1.02, 0.045]], M('HAY', 4, 'plain')); A.rod(0.42, 0.93, 0.6, 0.97, 0.02, 0.012, BONE); A.line([[-0.1, 0.9], [0.04, 0.84], [0.1, 0.7]], M('HAY', 5, 'flat')); }
    A.lumps([[-1.0, 0.04, 0.12], [1.04, 0.04, 0.13]], as(GRASS, { t: 2.8 })); A.blades(-1.1, 1.1, 0.22, GRASS, 12);
  },
  lamps: (o, v) => (v === 'lit' ? [{ kind: 'glow', x: -0.7, y: 1.12, radius: 80, k: 0.75, flicker: 'flame', color: 'fire' }, { kind: 'glow', x: 0.78, y: 1.16, radius: 76, k: 0.7, flicker: 'flame', color: 'fire' }] : []),
  live(D, t, o, v) { if (v !== 'lit') return; for (const [i, x, y] of [[0, -0.77, 1.06], [1, -0.63, 1.0], [2, 0.73, 1.03], [3, 0.85, 1.09]]) { const s = Math.round(Math.sin(t * 5 + i * 2.1) * 0.6); D.rect(x - 0.01, y, 2, 2, 'FLAME', 4, 150); D.rect(x + s / D.k, y + 0.055, 1, 2, 'FLAME', 5, 170); } },
});
T.shrine = thing({
  size: [34, 72], box: [0.8, 0.8, 2.3, 0.4], states: { lit: 'lit', dark: 'dark', empty: 'empty' }, mark: [0, 1.5], ramps: ['FLAME'],
  art(A, o, v) {
    const w = as(WOOD, { t: 2.8 }); post(A, 0, 1.2, 0.14, w); A.line([[-0.24, 1.16], [0, 0.94], [0.24, 1.16]], w, 2); A.one(() => { A.rect(-0.3, 1.16, 0.6, 0.64, as(w, { t: 3.2 })); A.lit(v === 'lit' ? 26 : 0, () => A.rect(-0.22, 1.24, 0.44, 0.5, M(v === 'lit' ? 'SEPIA' : 'INK', v === 'lit' ? 2.4 : 1.4, 'flat'))); });
    A.poly([[-0.46, 1.76], [-0.02, 2.14], [0.02, 2.14], [0.46, 1.76], [0.4, 1.72], [0, 2.02], [-0.4, 1.72]], as(w, { t: 3.8 })); A.poly([[-0.3, 1.8], [0, 2.04], [0.3, 1.8]], as(w, { t: 2.3 })); A.line([[0, 2.14], [0, 2.3]], as(w, { t: 3.6 }), 2); A.line([[-0.07, 2.24], [0.07, 2.24]], as(w, { t: 3.6 }), 2);
    if (v !== 'empty') { const c = M('BRINE', 4.4, 'plain'), e = v === 'lit' ? 40 : 0; A.lit(e, () => { A.poly([[-0.1, 1.26], [-0.05, 1.56], [0.05, 1.56], [0.1, 1.26]], c); A.disc(0, 1.6, 0.05, 0.06, M('CREAM', 5, 'flat')); }); } A.rect(-0.3, 1.2, 0.6, 0.06, as(w, { t: 4 })); if (v !== 'empty') A.rect(0.13, 1.25, 0.06, 0.07, M('OXBLOOD', 3.4, 'flat'));
    A.drum(-0.14, 1.26, 0.03, 0.06, M('GREEN', 3.6, 'flat')); A.dot(-0.14, 1.38, M(v === 'empty' ? 'SEPIA' : 'HAZARD', 4, 'flat'), -1, 0, 3, 2); A.stone(0.1, -0.02, 0.3, 0.15, ROCK); A.stone(-0.16, -0.03, 0.22, 0.12, ROCK); A.blades(-0.3, 0.35, 0.3, GRASS, 9);
  },
  lamps: (o, v) => (v === 'lit' ? [{ kind: 'glow', x: 0.1, y: 1.4, radius: 56, k: 0.8, flicker: 'flame', color: 'fire' }] : []),
  live(D, t, o, v) { if (v === 'lit') D.rect(0.15, 1.34 + (Math.sin(t * 6) > 0.4 ? 1 : 0) / D.k, 1, 2, 'FLAME', 5, 160, 0.01); },
});
T.memorial_flowers = thing({
  size: [40, 24], box: [0.8, 0.8, 1, 0.4], states: { fresh: 'fresh', wilted: 'wilted' }, ramps: ['FLAME'],
  art(A, o, v) {
    const dead = v === 'wilted'; A.one(() => { A.poly([[-0.1, 0.02], [-0.06, 0.58], [0.34, 0.54], [0.3, -0.02]], M('INK', 2, 'flat')); A.poly([[-0.05, 0.08], [-0.02, 0.52], [0.29, 0.49], [0.26, 0.05]], M('SEPIA', 4.2, 'flat')); A.disc(0.13, 0.33, 0.07, 0.09, M('SEPIA', 1.8, 'flat')); A.poly([[0, 0.08], [0.06, 0.23], [0.2, 0.22], [0.25, 0.06]], M('SEPIA', 1.4, 'flat')); });
    const C = dead ? [['SEPIA', 2.6], ['HAY', 2.4], ['SEPIA', 2]] : [['CLOTH', 5.4], ['OXBLOOD', 3.6], ['HAZARD', 4.2], ['BRINE', 4.4]];
    [[-0.5, 0.12, -0.5], [0.52, 0.1, 0.45], [-0.22, -0.02, 0.15]].forEach(([x, y, lean], k) => {
      const g = C[(k + o.seed) % C.length], tip = [x - lean * 0.3, y - 0.14], up = [x + lean * 0.35, y + 0.2]; A.poly([tip, [up[0] - 0.19, up[1] - 0.02], [up[0] + 0.17, up[1]]], M('PAPER', dead ? 1.6 : 2.5, 'cloth'), { nx: lean }); A.poly([tip, [up[0] + 0.02, up[1]], [up[0] + 0.17, up[1]]], M('PAPER', dead ? 1 : 1.6, 'flat'));
      A.lumps([[up[0] - 0.12, up[1] + 0.02, 0.07], [up[0] + 0.04, up[1] + 0.05, 0.09], [up[0] + 0.14, up[1], 0.06]], as(LEAF, { t: dead ? 1.6 : 2.4 }), { foot: up[1] - 0.04 }); for (let i = 0; i < 7; i++) { const top = i < 4; A.dot(up[0] - (top ? 0.18 : 0.13) + (top ? i : i - 4) * 0.1, up[1] + (top ? 0.12 : 0.03) + A.v(-0.02, 0.03) - (dead ? 0.06 : 0), M(String(g[0]), Number(g[1]) + (top ? 0.5 : -0.6), 'flat'), 0, 0, 2, 2); }
    });
    A.drum(0.62, -0.06, 0.04, 0.12, M('PILLAR', 3, 'flat')); A.drum(-0.36, -0.08, 0.04, 0.09, M('PILLAR', 2.6, 'flat')); if (A.r() > 0.4) A.lumps([[-0.02, 0.06, 0.08], [-0.02, 0.18, 0.06]], M('SEPIA', 3.8, 'plain'), { foot: -0.02 });
  },
});

// ......................................................... camp
T.tent = thing({
  size: [112, 64], box: [2.2, 2.2, 2.3, 0.6], states: { closed: 'closed', open: 'open', lit: 'lit', cut: 'cut', collapsed: 'collapsed' }, mark: [0, 1.1], ramps: ['INK'],
  art(A, o, v) {
    const style = o.style ?? A.pick(['ridge', 'bell', 'dome']), R = o.color ?? A.pick(['CANVAS', 'CANVAS', 'TARP', 'OXBLOOD', 'GREEN']), on = v === 'lit', m = M(R, R === 'CANVAS' ? 3.6 : 3.4, 'cloth'), e = on ? 40 : 0, W = style === 'bell' ? 1.45 : style === 'dome' ? 1.15 : 1.25, H = style === 'bell' ? 2.15 : style === 'dome' ? 1.25 : 1.4, g = on ? M('GLOW', 1.5, 'cloth') : m, hole = on ? M('GLOW', 2.5, 'plain') : M('INK', 0.5, 'flat');
    const peg = (/** @type {number} */ xa, /** @type {number} */ ya, /** @type {number} */ xb, /** @type {number} */ yb) => { A.line([[xa, ya], [xb, yb]], as(ROPE, { t: 3, k: 'flat' })); A.line([[xb - 0.02, yb - 0.02], [xb + 0.02, yb + 0.1]], as(WOOD, { t: 3.6, solid: true }), 2); };
    if (v === 'collapsed') { A.poly([[-1.5, 0], [-1.2, 0.26], [-0.7, 0.3], [-0.42, 0.74], [-0.1, 0.36], [0.4, 0.24], [0.9, 0.34], [1.4, 0.12], [1.55, 0]], m); A.poly([[-0.42, 0.74], [-0.1, 0.36], [0.1, 0.02], [-0.5, 0.02]], as(m, { t: m.t - 1.1 }), { nx: 0.5 }); A.line([[0.3, 0.2], [1.1, 0.72]], as(WOOD, { t: 3.6, solid: true }), 2); A.line([[1.1, 0.7], [1.18, 0.1]], as(ROPE, { k: 'flat', t: 3 })); A.poly([[0.7, 0.02], [0.8, 0.12], [1.3, 0.08], [1.5, -0.06], [0.9, -0.08]], M('BRINE', 3, 'cloth')); return; }
    if (style === 'ridge') {
      // the long side runs away to the right, the door end faces us
      A.poly([[0, H], [1.7, H * 0.94 + 0.04], [2.05, 0.1], [W - 0.1, -0.02]], as(on ? M('GLOW', 1, 'cloth') : m, { t: (on ? 1.2 : m.t - 0.5) }), { nx: 0.5, ny: -0.3 }); if (on) A.lit(0, () => 0);
      A.lit(e, () => A.poly([[-W, 0], [-0.02, H], [0.02, H], [W * 0.86, -0.02]], g, { nx: -0.1 })); A.line([[0, 0], [0, H + 0.1]], as(WOOD, { t: 2, solid: true }), 2);
      if (v === 'open' || on || v === 'cut') { A.lit(on ? 62 : 0, () => A.poly(v === 'cut' ? [[0.16, 1.0], [0.3, 0.9], [0.5, 0.3], [0.36, 0.2], [0.3, 0.5]] : [[-0.44, 0], [-0.03, H - 0.16], [0.03, H - 0.16], [0.36, 0]], hole)); if (v !== 'cut') { A.poly([[-0.46, 0], [-0.02, H - 0.14], [-0.2, H * 0.55], [-0.62, 0.02]], as(m, { t: m.t + 0.6 })); A.poly([[0.38, 0], [0.02, H - 0.14], [0.22, H * 0.5], [0.5, 0]], as(m, { t: m.t - 0.9 })); if (on) { A.lit(0, () => { A.poly([[-0.2, 0], [-0.16, 0.34], [-0.04, 0.5], [0.08, 0.4], [0.14, 0]], M('SEPIA', 0.8, 'flat')); }); } } else A.line([[0.3, 0.9], [0.2, 0.6], [0.34, 0.2]], M('INK', 1, 'flat')); } else for (let y = 0.14; y < H - 0.2; y += 0.17) A.line([[-0.05, y], [0.06, y + 0.05]], as(ROPE, { k: 'flat', t: 4.6 }));
      peg(-W * 0.9, 0.14, -W - 0.5, -0.04); peg(0, H + 0.06, -W - 0.72, 0.03); peg(2.0, 0.5, 2.14, -0.02);
    } else if (style === 'bell') {
      A.lit(e, () => { A.one(() => { A.poly([[-W, 0.42], [-0.06, H], [0.06, H], [W, 0.42]], g); A.poly([[0.1, H - 0.04], [W, 0.42], [0.5, 0.38]], as(g, { t: g.t - 0.9 }), { nx: 0.5 }); A.poly([[-W, 0], [-W, 0.42], [W, 0.42], [W, 0]], as(g, { t: g.t - 0.5 })); }); });
      for (const x of [-0.9, -0.45, 0.5, 0.95]) A.line([[x, 0.42], [x * 0.06, H - 0.03]], as(on ? M('SEPIA', 3, 'flat') : m, { t: m.t - 1.2, k: 'flat' })); A.line([[-W - 0.02, 0.43], [W + 0.02, 0.43]], as(m, { t: m.t - 1.4, k: 'flat' })); A.line([[0, H], [0, H + 0.14]], as(WOOD, { t: 3, solid: true }), 2);
      if (v === 'open' || on) { A.lit(on ? 62 : 0, () => A.poly([[-0.34, 0], [-0.04, 1.42], [0.05, 1.42], [0.32, 0]], hole)); A.poly([[-0.34, 0], [-0.04, 1.42], [-0.3, 0.8], [-0.6, 0.72], [-0.52, 0.02]], as(m, { t: m.t + 0.5 })); if (on) A.lit(0, () => A.poly([[-0.1, 0], [-0.08, 0.5], [0, 0.66], [0.1, 0.52], [0.16, 0]], M('SEPIA', 0.8, 'flat'))); } else if (v === 'cut') { A.poly([[-0.6, 1.1], [-0.42, 1.2], [-0.3, 0.4], [-0.5, 0.24]], M('INK', 0.5, 'flat')); A.poly([[-0.5, 0.24], [-0.3, 0.4], [-0.24, 0.1], [-0.42, 0.04]], as(m, { t: m.t + 0.6 })); } else A.line([[0, 1.5], [0.03, 0.9], [0, 0]], as(m, { t: 1, k: 'flat' }), 2);
      peg(-W, 0.42, -W - 0.6, -0.02); peg(W, 0.42, W + 0.6, -0.04); peg(-W * 0.7, 0.42, -W - 0.2, -0.1);
    } else {
      const P = []; for (let i = 0; i <= 12; i++) { const a = Math.PI * (1 - i / 12); P.push([Math.cos(a) * W, Math.pow(Math.sin(a), 0.8) * H]); } A.lit(e, () => { A.one(() => { A.poly(P, g); A.poly([[0.15, H], ...P.slice(7), [0.5, 0]], as(g, { t: g.t - 0.9 }), { nx: 0.5 }); A.poly([[-0.62, H * 0.78], [-0.3, H * 0.97], [0.35, H * 0.96], [0.1, H * 0.76]], as(g, { t: g.t + 0.7 })); }); });
      A.line([[-W * 0.7, 0], [-0.4, H * 0.8], [0.1, H]], as(M('IRON', 3, 'flat'), {})); A.line([[W * 0.75, 0], [0.5, H * 0.75], [0, H]], as(M('IRON', 2, 'flat'), {})); const q = [[-0.5, 0.02], [-0.42, 0.5], [-0.14, 0.72], [0.12, 0.5], [0.18, 0]]; if (v === 'open' || on) { A.lit(on ? 62 : 0, () => A.poly(q, hole)); A.poly([[-0.5, 0.02], [-0.42, 0.5], [-0.66, 0.3], [-0.74, 0]], as(m, { t: m.t + 0.5 })); } else if (v === 'cut') A.poly([[0.3, 0.9], [0.44, 0.86], [0.6, 0.2], [0.42, 0.14], [0.44, 0.5]], M('INK', 0.5, 'flat')); else A.line([...q, q[0]], as(m, { t: m.t - 1.3, k: 'flat' })); peg(-W * 0.8, 0.5, -W - 0.5, -0.04); peg(W * 0.8, 0.5, W + 0.46, -0.02);
    }
    A.stone(style === 'ridge' ? -0.9 : 0.8, -0.1, 0.5, 0.3, M(A.pick(['BRINE', 'GREEN', 'SEPIA']), 3, 'cloth')); A.drum(style === 'ridge' ? -0.6 : 1.15, -0.1, 0.06, 0.13, TIN);
  },
  lamps: (o, v) => (v === 'lit' ? [{ kind: 'glow', x: 0, y: 0.8, radius: 120, k: 0.75, color: o.glow }] : []),
});
T.campfire = thing({
  size: [34, 34], box: [0.7, 0.7, 1.2, 0.4], states: { lit: 'lit', embers: 'embers', cold: 'cold' }, mark: [0, 0.4], ramps: ['FLAME', 'EMBER', 'MIST'],
  art(A, o, v) {
    const m = as(ROCK, { t: 2.8, lichen: 0 }); A.flag = 1; A.disc(0, 0.03, 0.46, 0.1, M('INK', 1.4, 'soil')); A.flag = 0; for (const [x, y, w] of [[-0.3, 0.1, 0.2], [0.02, 0.12, 0.22], [0.3, 0.09, 0.18]]) A.stone(x, y - 0.02, w, 0.13, as(m, { t: 2.3 }));
    const b = M('INK', v === 'cold' ? 2.2 : 1.6, 'bark'); A.rod(-0.3, 0.04, 0.16, 0.28, 0.045, 0.04, b); A.rod(0.32, 0.03, -0.12, 0.3, 0.045, 0.035, as(b, { t: b.t + 0.5 })); A.rod(0.04, 0, 0.0, 0.3, 0.04, 0.03, b); if (v !== 'lit') { A.lumps([[-0.1, 0.03, 0.09], [0.1, 0.02, 0.1]], M('DRIFT', v === 'cold' ? 4 : 3, 'soil'), { foot: 0 }); }
    if (v !== 'cold') A.lit(150, () => { for (let i = 0; i < 5; i++) A.dot(A.v(-0.22, 0.22), A.v(0.01, 0.12), M('EMBER', A.v(2, 4), 'flat'), 0, 0, 2 + (i % 2), 1); });
    for (const [x, w] of [[-0.44, 0.2], [-0.22, 0.17], [0.06, 0.24], [0.32, 0.16], [0.47, 0.18]]) A.stone(x, -0.07 + Math.abs(x) * 0.1, w, A.v(0.1, 0.16), m);
    if (o.pot) { A.line([[-0.55, 0], [0, 1.0], [0.52, 0]], as(WOOD, { t: 2.8, solid: true }), 2); A.line([[0, 1.0], [0.1, 0]], as(WOOD, { t: 2.2, solid: true }), 2); A.line([[0, 0.96], [0, 0.66]], IRON); A.drum(0, 0.42, 0.12, 0.2, as(IRON, { t: 2 }), { r2: 0.15 }); }
  },
  lamps: (o, v) => (v === 'cold' ? [] : [{ kind: 'glow', x: 0, y: v === 'lit' ? 0.5 : 0.15, radius: v === 'lit' ? 180 : 60, k: v === 'lit' ? 1.15 : 0.6, color: 'fire', flicker: 'flame' }]),
  live(D, t, o, v) { if (v === 'lit') flames(D, t, 0, 0.1, 0.5, 0.72, o.seed); if (v === 'lit' || v === 'embers') for (let i = 0; i < 4; i++) { const a = (t * 0.45 + i * 0.27 + h2(i, 2, D.seed)) % 1; if (v === 'lit') D.rect(Math.sin(t * 2 + i * 4) * 0.12 * a + (i - 1.5) * 0.06, 0.6 + a * 1.1, 1, 1, 'EMBER', 4 - a * 3, 150); else if (i < 3) D.rect(Math.sin(t * 0.9 + i) * 0.06 + a * 0.15, 0.2 + a * 0.8, a < 0.5 ? 2 : 1, 2, 'MIST', 2.4 - a * 2); } },
});
T.log_bench = thing({
  size: [64, 24], box: [1, 1, 0.8, 0.4], states: { whole: 'whole' }, seat: [0, -15], mark: [0, 0.5],
  art(A) { const m = as(WOOD, { t: 3.3, solid: true }); for (const x of [-0.58, 0.55]) { A.rod(x, 0, x, 0.34, 0.15, 0.14, as(BARK, { t: 2.6 })); } A.one(() => { A.rod(-0.86, 0.33, 0.84, 0.34, 0.11, 0.12, BARK); A.flag = 2; A.poly([[-0.86, 0.4], [-0.84, 0.46], [0.84, 0.47], [0.88, 0.4]], as(m, { t: 4.1 }), { ny: -0.7 }); A.flag = 0; }); A.line([[-0.7, 0.43], [-0.2, 0.43]], as(m, { t: 2.6, k: 'flat' })); A.disc(0.87, 0.36, 0.06, 0.1, CUT); A.blades(-0.8, 0.8, 0.16, GRASS, 7); },
});

// ......................................................... wood, stone, green
T.fallen_log = thing({
  size: [100, 26], box: [1.7, 1.7, 1.1, 0.4], states: { whole: 'whole', hollow: 'hollow', split: 'split' }, seat: [4, -14], mark: [0, 0.5], ramps: ['CRT'],
  art(A, o, v) {
    const r = A.v(0.2, 0.25), m = as(BARK, { t: 2.7 }), gap = v === 'split' ? 0.14 : 0;
    A.line([[-1.0, 0.3], [-1.2, 0.62], [-1.14, 0.9]], m, 3); A.line([[-1.2, 0.62], [-1.42, 0.74]], m, 2); A.line([[0.3, 0.4], [0.46, 0.66]], m, 2);
    if (gap) { A.rod(-1.4, 0.13, 0.1, r + 0.04, 0.15, r, m, { bend: 0.03 }); for (let i = 0; i < 5; i++) A.poly([[0.06, 0.08 + i * 0.07], [0.2 + A.r() * 0.12, 0.1 + i * 0.08], [0.06, 0.16 + i * 0.07]], as(WOOD, { t: 4.2, solid: true })); A.rod(0.42, r - 0.02, 1.36, r - 0.06, r, r + 0.02, m); }
    else A.rod(-1.42, 0.13, 1.34, r, 0.14, r + 0.02, m, { bend: 0.04 });
    A.disc(1.36, r - (gap ? 0.06 : 0), 0.11, r + 0.02, v === 'hollow' ? DARK : CUT); if (v === 'hollow') A.disc(1.36, r, 0.12, r + 0.02, CUT, { hole: 0.66 });
    for (const [x, y, w] of [[-0.5, 0.34, 0.2], [0.6, r * 1.9, 0.26]]) A.lumps([[x, y, w * 0.5], [x + w * 0.6, y - 0.02, w * 0.4]], M('GRASS', 3.3, 'leaf'), { squash: 0.5, foot: y - 0.06 });
    for (let i = 0; i < 4; i++) { const x = 0.0 + i * 0.13; if (gap && x > 0.05 && x < 0.45) continue; A.disc(x - 0.3, 0.2 + (i % 2) * 0.09, 0.06, 0.03, M(o.glow ? 'CRT' : 'CREAM', 4.4, 'flat')); A.dot(x - 0.33, 0.17 + (i % 2) * 0.09, M('SEPIA', 2, 'flat'), 0, 0, 4, 1); }
    A.blades(-1.3, 1.5, 0.22, GRASS, 14);
  },
});
T.stump = thing({
  size: [34, 30], box: [0.7, 0.8, 1.5, 0.4], states: { bare: 'bare', axe: 'axe', chopping: 'chopping' }, seat: [0, -16], mark: [0, 0.6],
  art(A, o, v) {
    const r = A.v(0.25, 0.32), H = A.v(0.4, 0.5); for (const d of [-1, 1]) A.poly([[d * (r - 0.04), 0.2], [d * (r + 0.2), 0.02], [d * (r + 0.14), -0.05], [d * (r - 0.12), -0.02]], BARK); A.drum(0, -0.02, r + 0.04, H, BARK, { r2: r, top: CUT }); A.line([[-0.08, H + 0.03], [0.1, H - 0.02]], as(CUT, { t: 1.6, k: 'flat' }));
    if (v !== 'bare') { A.line([[0.06, H + 0.06], [0.44, H + 0.52]], as(WOOD, { t: 4.2, solid: true }), 2); A.poly([[-0.1, H + 0.02], [-0.02, H + 0.17], [0.1, H + 0.12], [0.08, H]], as(STEEL, { t: 4.2 })); A.dot(-0.07, H + 0.06, M('CLOTH', 6, 'flat'), 0, 0, 1, 3); }
    if (v === 'chopping') { for (const [x, y, q] of [[0.52, 0, 0.3], [0.44, 0.1, -0.2], [-0.52, 0, 0.1]]) { A.rod(x - 0.14, y + 0.06, x + 0.14, y + 0.06 + q * 0.1, 0.05, 0.05, BARK); A.poly([[x - 0.14, y + 0.11], [x + 0.14, y + 0.11 + q * 0.1], [x + 0.14, y + 0.07 + q * 0.1], [x - 0.14, y + 0.07]], CUT); } for (let i = 0; i < 8; i++) A.dot(A.v(-0.6, 0.6), A.v(-0.1, 0), as(CUT, { k: 'flat', t: A.v(3.4, 5) }), 0, 0, 2, 1); } else { A.blades(-0.5, 0.5, 0.26, GRASS, 10); A.lumps([[-0.2, 0.06, 0.1]], as(GRASS, { t: 3.2 })); }
  },
});
T.boulder = thing({
  size: [76, 50], box: [1.3, 1.3, 1.7, 0.5], states: { whole: 'whole', split: 'split', marked: 'marked' }, mark: [0, 0.9], ramps: ['RED'],
  art(A, o, v) {
    const m = as(ROCK, { t: A.v(2.9, 3.6), r: A.pick(['STONE', 'STONE', 'SLATE']) }), W = A.v(1.5, 2.1), H = A.v(0.95, 1.4);
    if (v === 'split') { A.stone(-W * 0.3, -0.04, W * 0.6, H, m, { seed: 5 }); A.stone(W * 0.34, -0.04, W * 0.56, H * 0.82, as(m, { t: m.t - 0.3 }), { seed: 8 }); A.poly([[-0.06, H * 0.8], [0.06, H * 0.7], [0.1, 0], [-0.04, 0]], DARK); } else A.stone(0, -0.05, W, H, m);
    A.stone(-W * 0.52, -0.08, 0.5, 0.3, as(m, { t: m.t - 0.3 })); A.stone(W * 0.5, -0.1, 0.34, 0.2, m);
    if (v === 'marked') { const c = M(o.ink ?? 'OXBLOOD', 2.8, 'flat'); A.disc(-0.05, H * 0.5, 0.2, 0.2, c, { hole: 0.74 }); A.line([[-0.05, H * 0.5 + 0.28], [-0.05, H * 0.5 - 0.28]], c, 2); A.line([[-0.03, H * 0.5 - 0.28], [-0.02, H * 0.5 - 0.4]], c); }
    A.lumps([[-W * 0.2, 0.02, 0.12], [W * 0.3, 0, 0.1]], as(GRASS, { t: 2.9 })); A.blades(-W * 0.6, W * 0.6, 0.26, GRASS, 14);
  },
});
T.rocks = thing({
  size: [60, 18], box: [1.1, 1.1, 0.7, 0.4], states: { scattered: 'scattered', stacked: 'stacked' },
  art(A, o, v) { const m = as(ROCK, { t: 3.1 }); if (v === 'stacked') { [[-0.4, 0, 0.42, 0.26], [0.02, -0.03, 0.46, 0.3], [0.42, 0, 0.36, 0.22], [-0.2, 0.22, 0.4, 0.22], [0.2, 0.22, 0.34, 0.2], [0, 0.4, 0.3, 0.17]].forEach(([x, y, w, h], i) => A.stone(x, y, w, h, as(m, { t: 2.9 + (i * 5 % 3) * 0.4 }))); return; } const N = 5 + Math.floor(A.r() * 3); let x = -1.05; for (let i = 0; i < N; i++) { const w = A.pick([0.14, 0.24, 0.3, 0.44, 0.62]); A.stone(x + w / 2, -A.r() * 0.12, w, w * A.v(0.5, 0.8), as(m, { t: 3.6 + A.v(-0.6, 0.6) })); x += w * A.v(0.7, 1.1) + A.v(0, 0.22); } A.blades(-0.9, 0.9, 0.2, GRASS, 9); },
});
T.bush = thing({
  size: [64, 44], box: [1.2, 1.2, 1.7, 0.4], states: { full: 'full', bare: 'bare', berry: 'berry', dead: 'dead', parted: 'parted' }, mark: [0, 0.6], ramps: ['HAZARD'],
  art(A, o, v) {
    const H = A.v(0.95, 1.45), W = A.v(0.6, 0.85), tw = as(BARK, { k: 'flat', t: v === 'dead' ? 3 : 2.2, r: v === 'dead' ? 'DRIFT' : 'TIMBER' });
    const twig = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ a, /** @type {number} */ L, /** @type {number} */ d) => { const x1 = x + Math.cos(a) * L, y1 = y + Math.sin(a) * L; A.line([[x, y], [x1, y1]], tw, d > 2 ? 2 : 1, { dt: (3 - d) * 0.35 }); if (d > 0) { twig(x1, y1, a + A.v(0.2, 0.7), L * A.v(0.6, 0.8), d - 1); if (A.r() > 0.15) twig(x1, y1, a - A.v(0.2, 0.7), L * A.v(0.6, 0.8), d - 1); } };
    if (v === 'bare' || v === 'dead') { for (let i = 0; i < 5; i++) twig(A.v(-0.12, 0.12), 0, Math.PI / 2 + (i - 2) * 0.34 + A.v(-0.1, 0.1), H * 0.36, 3); if (v === 'dead') for (let i = 0; i < 9; i++) A.dot(A.v(-W, W) * 0.8, A.v(0.3, 1) * H, M('SEPIA', A.v(2, 4), 'flat'), 0, 0, 2, 1); A.blades(-0.4, 0.4, 0.2, GRASS, 8); return; }
    const L = as(LEAF, { r: A.pick(['FOLIAGE', 'GRASS']), t: 3 }); for (const x of [-0.14, 0.1]) A.line([[x, 0], [x * 2.4, H * 0.5]], tw, 2);
    const back = [], front = []; for (let i = 0; i < 6; i++) back.push([(i / 5 - 0.5) * 2 * W * A.v(0.75, 1), H * (0.66 - Math.abs(i / 5 - 0.5) * 0.6) * A.v(0.9, 1.15), A.v(0.2, 0.3)]); for (let i = 0; i < 5; i++) front.push([(i / 4 - 0.5) * 2 * W * A.v(0.55, 0.95), H * A.v(0.1, 0.3), A.v(0.17, 0.27)]);
    A.lumps(back, as(L, { t: 2.7 }), { rag: 0.55, foot: 0.05 }); A.lumps(front, as(L, { t: 3.8 }), { rag: 0.5, foot: 0.02 }); for (let i = 0; i < 4; i++) { const b = back[1 + (i % 4)]; A.lumps([[b[0], b[1] + b[2] * 0.4, b[2] * 0.4]], as(L, { t: 4.9 }), { rag: 0.6, squash: 0.6, foot: b[1] }); }
    if (v === 'berry') for (let i = 0; i < 16; i++) { const x = A.v(-W, W) * 0.85, y = A.v(0.2, 0.85) * H; if (A.has(Math.round(A.X(x)), Math.round(A.Y(y)))) A.dot(x, y, M('OXBLOOD', A.v(2.8, 4.4), 'flat'), 0, 0, i % 3 ? 2 : 1, 1 + (i % 2)); }
    if (v === 'parted') { A.flag = 1; A.disc(0.06, H * 0.42, 0.2, 0.24, M('INK', 0, 'flat')); A.flag = 0; for (const a of [0.6, 1.4, 2.5, 3.6, 5]) A.line([[0.06 + Math.cos(a) * 0.22, H * 0.42 + Math.sin(a) * 0.24], [0.06 + Math.cos(a) * 0.1, H * 0.42 + Math.sin(a) * 0.1]], tw); }
  },
  live(D, t, o, v) { if (v !== 'parted' || !o.eyes) return; if ((t + 1.3) % 4.1 < 0.14) return; for (const q of [-0.05, 0.06]) D.rect(0.06 + q, 0.5, 2, 2, 'HAZARD', 4.6, 120, 0.02); },
});
T.reeds = thing({
  size: [56, 56], box: [1, 1, 2.1, 0.4], states: { standing: 'standing', trampled: 'trampled' },
  art(A, o, v) { for (let p = 0; p < 2; p++) for (let i = 0; i < 20; i++) { const x = A.v(-0.85, 0.85) * (p ? 0.9 : 1), flat = v === 'trampled' && Math.abs(x) < 0.45, h = (flat ? A.v(0.2, 0.4) : A.v(0.8, 1.7)) * (p ? 0.8 : 1) * (1 - Math.abs(x) * 0.3), q = A.v(0.04, 0.3) * (flat ? 3 : 1), m = M(p ? 'HAY' : 'GRASS', p ? A.v(2, 3.6) : A.v(1.8, 3), 'flat'); A.line([[x, -0.05], [x + q * 0.3, h * 0.6], [x + q, h]], m); if (A.r() > 0.55 && !flat) A.line([[x + q, h], [x + q + 0.02, h + 0.14]], M('SEPIA', 2.4, 'flat'), 3); else if (A.r() > 0.4) A.line([[x + q * 0.3, h * 0.6], [x + q * 0.3 + 0.2, h * 0.5]], m); } },
});

// ......................................................... the farm
T.hay_bale = thing({
  size: [60, 44], box: [1.1, 1.3, 1.5, 0.4], states: { whole: 'whole', burst: 'burst', wrapped: 'wrapped' }, seat: [0, -32], mark: [0, 0.8],
  art(A, o, v) {
    const m = v === 'wrapped' ? M('TARP', 3.4, 'cloth') : STRAW, r = 0.62; if (o.style === 'square') { A.box(-0.1, 0, 0.95, 0.42, 0.5, STRAW, { yaw: 0.25 }); for (const x of [-0.36, 0.06]) A.line([[x, 0.02], [x, 0.44]], as(ROPE, { k: 'flat', t: 2 })); if (A.r() > 0.4) A.box(0.1, 0.42, 0.9, 0.4, 0.5, as(STRAW, { t: 4.2 }), { yaw: -0.12 }); A.blades(-0.7, 0.7, 0.1, STRAW, 12); return; }
    A.one(() => { A.poly([[0, r * 2], [0.6, r * 1.92], [0.94, r * 1.3], [0.94, r * 0.6], [0.66, 0.06], [0, 0]], as(m, { t: m.t - 0.8 }), { nx: 0.6, ny: -0.3 }); A.disc(0, r, r * 0.96, r, m, { flat: true }); }); if (v !== 'wrapped') { const P = []; for (let i = 0; i < 40; i++) { const a = i * 0.42, q = r * 0.86 * (1 - i / 42); P.push([Math.cos(a) * q, r + Math.sin(a) * q]); } A.line(P, as(m, { t: m.t - 1.2, k: 'flat' })); for (const x of [0.5, 0.72]) A.line([[x, r * 1.9], [x + 0.14, r], [x, 0.1]], as(m, { t: m.t - 1.6, k: 'flat' })); } else A.line([[-0.3, r * 1.4], [0.1, r], [0.34, r * 1.3]], as(m, { t: 5, k: 'flat' }));
    if (v === 'burst') { A.lumps([[-0.3, 0.08, 0.26], [-0.66, 0.04, 0.2], [0.1, 0.02, 0.22]], as(STRAW, { t: 4 }), { rag: 0.5, foot: -0.08 }); A.disc(-0.16, 0.6, 0.2, 0.26, M('INK', 0.6, 'flat')); } A.blades(-0.8, 1.0, 0.14, STRAW, 14); A.poly([[0.5, r * 2 - 0.06], [0.66, r * 2 + 0.06], [0.6, r * 1.8]], as(m, { t: m.t + 0.8 }));
  },
});
T.haystack = thing({
  size: [80, 80], box: [1.4, 1.4, 2.7, 0.4], states: { whole: 'whole', dug: 'dug' }, mark: [0, 1.1],
  art(A, o, v) { A.line([[0.03, 2.0], [0.06, 2.5]], as(WOOD, { t: 3, solid: true }), 2); A.lumps([[-0.66, 0.36, 0.48], [0.66, 0.34, 0.5], [0, 0.5, 0.7], [-0.36, 0.95, 0.5], [0.36, 0.9, 0.52], [0, 1.45, 0.46], [0.02, 1.85, 0.26]], as(STRAW, { t: 3.5 }), { rag: 0.25, foot: 0 }); if (v === 'dug') { A.disc(0.2, 0.4, 0.34, 0.42, M('INK', 0.6, 'flat')); A.lumps([[0.66, 0.05, 0.22], [0.9, 0.02, 0.18]], as(STRAW, { t: 4.1 }), { rag: 0.5, foot: -0.08 }); } A.line([[-0.9, 0.02], [-0.5, 1.5]], as(WOOD, { t: 4, solid: true }), 2); for (const q of [-0.06, 0, 0.06]) A.line([[-0.52 + q, 1.48], [-0.47 + q * 1.3, 1.74]], as(STEEL, { t: 4 })); A.hang(-0.5, 1.5, 0.52, 1.44, 0.1, ROPE); A.blades(-1.2, 1.2, 0.14, STRAW, 18); },
});
T.hand_cart = thing({
  size: [96, 48], box: [1.8, 1.3, 1.5, 0.4], states: { empty: 'empty', loaded: 'loaded', tipped: 'tipped', covered: 'covered' }, mark: [0, 0.9],
  art(A, o, v) {
    const m = as(WOOD, { t: 3.2, bw: 0.12 }), a = v === 'tipped' ? 0.34 : -0.06, c = Math.cos(a), s = Math.sin(a), P = (/** @type {number} */ x, /** @type {number} */ y) => [x * c - y * s, 0.52 + x * s + y * c];
    if (v === 'loaded') { A.stone(P(-0.3, 0)[0], P(-0.3, 0.3)[1], 0.5, 0.4, M('SAND', 3, 'cloth')); A.stone(P(0.3, 0)[0], P(0.3, 0.3)[1], 0.52, 0.34, M('SAND', 3.4, 'cloth')); A.rect(P(0, 0)[0] - 0.14, P(0, 0.42)[1], 0.34, 0.3, as(WOOD, { t: 3.8, bw: 0.1 })); } if (v === 'covered') { A.lumps([[P(-0.4, 0)[0], P(-0.4, 0.4)[1], 0.24], [P(0, 0)[0], P(0, 0.44)[1], 0.28], [P(0.45, 0)[0], P(0.45, 0.38)[1], 0.22]], SHEET, { rag: 0, foot: 0.6 }); A.hang(...P(-0.66, 0.5), ...P(0.7, 0.46), 0.03, ROPE); }
    A.poly([P(-0.74, 0.38), P(0.76, 0.38), P(0.72, 0), P(-0.7, 0)], m, { turn: a }); A.line([P(-0.76, 0.39), P(0.78, 0.39)], as(m, { t: 4.2, k: 'flat' })); for (const x of [-0.66, 0.02, 0.66]) A.line([P(x, 0.4), P(x, -0.04)], as(m, { t: 2.3, k: 'flat' }), 2); A.line([P(-1.5, 0.12), P(0.7, -0.02)], as(m, { t: 4, solid: true }), 2); A.line([P(-1.5, 0.12), P(-1.5, 0.2)], m, 2); if (v !== 'tipped') A.line([P(-0.62, 0), [-0.62, 0]], as(m, { t: 2.4, solid: true }), 2);
    wheel(A, 0.06, 0.44, 0.42, 10, as(WOOD, { t: 2.8 })); if (v === 'tipped') { A.lumps([[-1.0, 0.03, 0.14], [-0.82, 0.05, 0.16], [-1.2, 0, 0.1]], M('SAND', 3.4, 'soil'), { foot: -0.06 }); }
  },
});
/** a spoked wheel: an iron tyre, a wooden rim, and one spoke that has gone */
function wheel(/** @type {Art} */ A, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ r, /** @type {number} */ n, /** @type {Stuff} */ m, o = {}) {
  const gone = Math.floor(A.r() * n), a0 = A.r() * 2, tl = o.squash ?? 1;
  A.one(() => { for (let i = 0; i < n; i++) { if (i === gone && A.wear > 0.4) continue; const a = a0 + i / n * TAU; A.line([[x, y], [x + Math.cos(a) * r * 0.92 * tl, y + Math.sin(a) * r * 0.92]], as(m, { k: 'flat', t: m.t + (Math.sin(a) > 0 ? 0.4 : -0.3) }), r * A.s > 13 ? 2 : 1); } });
  A.disc(x, y, r * tl, r, as(IRON, { t: 3 }), { hole: 1 - 1.3 / (r * A.s) }); A.disc(x, y, r * 0.95 * tl, r * 0.95, as(m, { t: m.t + 0.3 }), { hole: 0.84 }); A.disc(x, y, r * 0.17 * tl, r * 0.17, as(m, { t: m.t - 0.5 })); A.dot(x, y, as(IRON, { t: 4, k: 'flat' }), 0, 0, 2, 2);
}
T.farm_wagon = thing({
  size: [140, 62], box: [2.8, 2, 2.2, 0.4], states: { empty: 'empty', hay: 'hay', wrecked: 'wrecked', covered: 'covered' }, mark: [0, 1.2],
  art(A, o, v) {
    const m = as(A.r() > 0.5 ? painted('GREEN', 3, 'TIMBER') : WOOD, {}), d = v === 'wrecked' ? -0.13 : 0, P = (/** @type {number} */ x, /** @type {number} */ y) => [x, y + x * d - (d ? 0.14 : 0)];
    wheel(A, -0.96, 0.44, 0.4, 10, as(WOOD, { t: 1.6 }), { squash: 0.9 }); if (v !== 'wrecked') wheel(A, 1.14, 0.52, 0.5, 12, as(WOOD, { t: 1.6 }), { squash: 0.9 });
    if (v === 'hay') { A.lumps([[-0.9, 1.3, 0.44], [0, 1.45, 0.56], [0.85, 1.32, 0.46], [-0.3, 1.7, 0.4], [0.4, 1.68, 0.38], [-1.25, 1.1, 0.3], [1.25, 1.12, 0.28]], STRAW, { rag: 0.28, foot: 0.9 }); A.line([[-0.5, 2.0], [0.24, 1.3]], as(WOOD, { t: 4.2, solid: true }), 2); } if (v === 'covered') { A.poly([[-1.4, 0.95], [-1.3, 1.5], [-0.6, 1.84], [0.5, 1.86], [1.24, 1.56], [1.42, 0.95]], M('CANVAS', 3.8, 'cloth')); for (const x of [-0.7, 0, 0.7]) A.line([[x * 0.9, 1.84], [x, 0.98]], M('CANVAS', 2.2, 'flat')); }
    A.poly([P(-1.46, 1.16), P(1.46, 1.16), P(1.34, 0.72), P(-1.34, 0.72)], as(m, { bw: 0.15 }), { dt: 0.1 }); A.line([P(-1.48, 1.17), P(1.48, 1.17)], as(m, { t: 4.2, k: 'flat' }), 2); for (const x of [-1.3, -0.45, 0.4, 1.26]) A.line([P(x, 1.3), P(x * 0.96, 0.68)], as(m, { t: 2.2, k: 'flat' }), 2); A.rect(-1.2, P(0, 0.62)[1] - (d ? 0 : 0), 2.5, 0.08, as(WOOD, { t: 2, solid: true }));
    wheel(A, -0.9, 0.42, 0.42, 10, as(WOOD, { t: 3 })); if (v === 'wrecked') { A.poly([[0.7, 0.04], [0.84, 0.18], [1.6, 0.16], [1.72, 0.02], [1.5, -0.08], [0.86, -0.07]], as(WOOD, { t: 2.8 }), { ny: -0.6 }); A.poly([[0.92, 0.05], [1.0, 0.11], [1.46, 0.1], [1.52, 0.03], [1.4, -0.02], [1.02, -0.02]], DARK); A.line([[0.94, 0.05], [1.5, 0.04]], as(WOOD, { t: 3.4, k: 'flat' })); } else wheel(A, 1.08, 0.5, 0.5, 12, as(WOOD, { t: 3 }));
    plank(A, -1.3, 0.62, -2.6, v === 'wrecked' ? 0.1 : 0.16, 0.08, as(WOOD, { t: 3.4 })); A.line([[-2.56, 0.02], [-2.56, 0.34]], as(WOOD, { t: 3, solid: true }), 2); A.blades(-1.4, 1.6, 0.2, GRASS, 8);
  },
});
T.sled = thing({
  size: [80, 24], box: [1.5, 1.3, 1.1, 0.4], states: { empty: 'empty', loaded: 'loaded', broken: 'broken' }, mark: [0, 0.5],
  art(A, o, v) {
    const m = as(WOOD, { t: 3.5, solid: true }); A.line([[-1.2, 0.5], [-1.14, 0.2], [-0.94, 0.05], [1.0, 0.05]], as(m, { t: 2 }), 2); if (v === 'loaded') { A.stone(-0.5, 0.3, 0.5, 0.36, M('CANVAS', 3.4, 'cloth')); A.box(0.1, 0.32, 0.52, 0.4, 0.34, as(WOOD, { t: 3.6, bw: 0.12 }), { yaw: 0.2 }); A.stone(0.62, 0.3, 0.46, 0.28, M('OXBLOOD', 3, 'cloth')); A.hang(-0.74, 0.5, 0.84, 0.44, -0.16, ROPE); }
    A.flag = 2; A.face([-0.9, 0.34, 0.12], [1.8, 0, 0], [0, 0, -0.44], as(m, { k: 'wood', bw: 0.1, solid: false }), { ny: -0.7, dt: 0.5 }); A.flag = 0; A.rect(-0.9, 0.28, 1.8, 0.06, m); for (const x of [-0.7, 0, 0.7]) { if (v === 'broken' && x === 0.7) continue; A.line([[x, 0.3], [x - 0.05, 0.04]], as(m, { t: 2.8 }), 2); } A.line(v === 'broken' ? [[-1.28, 0.5], [-1.2, 0.2], [-1, 0.02], [0.2, 0.01]] : [[-1.28, 0.5], [-1.2, 0.18], [-1, 0.01], [1.0, 0.01]], as(IRON, { t: 3.8 }), 2); if (v === 'broken') plank(A, 0.34, 0.0, 1.1, 0.14, 0.06, m); A.hang(-1.26, 0.48, -1.46, 0.02, 0.1, ROPE);
  },
});
T.wheelbarrow = thing({
  size: [60, 30], box: [1.2, 1, 1.1, 0.4], states: { upright: 'upright', loaded: 'loaded', tipped: 'tipped' }, mark: [0, 0.6],
  art(A, o, v) {
    const m = A.r() > 0.5 ? painted('GREEN', 3.2, 'RUST') : as(TIN, { t: 3.5, rust: 0.8 }), h = as(WOOD, { t: 3.9, solid: true }); if (v === 'tipped') { A.poly([[-0.5, 0.06], [-0.3, 0.62], [0.36, 0.6], [0.6, 0.1]], as(m, { t: m.t - 1 })); A.poly([[-0.5, 0.06], [-0.3, 0.62], [-0.18, 0.6], [-0.34, 0.06]], m); wheel(A, 0.66, 0.5, 0.2, 6, as(IRON, {})); A.line([[0.3, 0.6], [-0.9, 0.5]], h, 2); A.lumps([[-0.66, 0.03, 0.18], [-0.44, 0.06, 0.2]], M('SOIL', 3.4, 'soil'), { foot: -0.06 }); return; }
    if (v === 'loaded') A.lumps([[-0.26, 0.66, 0.2], [0.06, 0.7, 0.24], [0.32, 0.64, 0.16]], M('SOIL', 3.4, 'soil'), { foot: 0.5, rag: 0.2 }); A.line([[0.72, 0.22], [-1.0, 0.62]], as(h, { t: 2.8 }), 2); A.poly([[-0.52, 0.66], [0.52, 0.7], [0.4, 0.34], [-0.3, 0.32]], m); A.line([[-0.54, 0.67], [0.54, 0.71]], as(m, { t: m.t + 1, k: 'flat' })); A.line([[-0.3, 0.36], [-0.42, 0.0]], as(IRON, { t: 3 }), 2); A.line([[0.3, 0.4], [0.72, 0.2]], as(IRON, { t: 3 }), 2); wheel(A, 0.72, 0.2, 0.2, 6, as(IRON, {})); A.line([[-0.6, 0.48], [-1.06, 0.58]], h, 3);
    if (v === 'loaded') { A.line([[-0.1, 0.72], [0.34, 1.06]], h, 2); }
  },
});
T.woodpile = thing({
  size: [84, 44], box: [1.4, 1.4, 1.5, 0.4], states: { full: 'full', low: 'low', collapsed: 'collapsed' }, mark: [0, 0.7],
  art(A, o, v) {
    const H = v === 'low' ? 0.56 : 1.06, W = 1.06, top = (/** @type {number} */ x) => (v === 'collapsed' ? H - Math.max(0, x + 0.3) * 0.75 : H);
    const end = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ r) => {
      const c = M(A.pick(['HAY', 'SAND', 'SAND', 'SEPIA', 'DRIFT']), A.v(2.7, 4), 'flat'), a = A.v(0, 6), P = []; const n = A.r() > 0.45 ? 9 : 3, k = n === 3 ? 1.12 : 1; for (let i = 0; i < n; i++) P.push([x + Math.cos(a + i / n * TAU) * r * k, y + Math.sin(a + i / n * TAU) * r * k]);
      A.one(() => { A.poly(P, M('TIMBER', 1, 'flat')); A.poly(P.map(([u, w]) => [x - 0.008 + (u - x) * 0.72, y + 0.012 + (w - y) * 0.72]), c); if (n === 9) A.dot(x, y, as(c, { t: c.t - 1.1 }), 0, 0, 2, 1); });
    };
    for (const x of [-W - 0.1, W + 0.1]) if (v !== 'collapsed' || x < 0) post(A, x, H + 0.3, 0.09, WOOD, x < 0 ? -0.04 : 0.05);
    A.poly([[-W, 0], [-W, top(-W) - 0.06], [-0.3, top(-0.3) - 0.06], [W, Math.max(0.05, top(W) - 0.06)], [W, 0]], M('INK', 0.6, 'flat'));
    for (let j = 0, y = 0.12; y < H; j++, y += 0.2) { let x = -W + (j % 2 ? 0.03 : 0.13); while (x < W) { const r = A.v(0.095, 0.145); x += r; if (y < top(x) && x < W + 0.05) end(x, y + A.v(-0.025, 0.025), r); x += r * 0.95; } }
    if (v === 'collapsed') for (let i = 0; i < 6; i++) end(A.v(0.9, 1.34), A.v(0, 0.16), A.v(0.09, 0.13));
    if (v === 'full') { A.poly([[-W - 0.2, H + 0.06], [-W - 0.05, H + 0.24], [-0.3, H + 0.3], [0.4, H + 0.24], [W + 0.08, H + 0.26], [W + 0.24, H + 0.04]], M('TARP', 2.7, 'cloth'), { ny: -0.5 }); A.poly([[-W - 0.2, H + 0.06], [W + 0.24, H + 0.04], [W + 0.2, H - 0.1], [0.5, H - 0.02], [0.1, H - 0.08], [-W - 0.16, H - 0.12]], M('TARP', 1.7, 'cloth')); for (const x of [-0.56, 0.42]) A.stone(x, H + 0.2, 0.24, 0.13, as(ROCK, { t: 3.6 })); }
    for (let i = 0; i < 6; i++) A.dot(A.v(-1.2, 1.2), A.v(-0.08, 0), as(CUT, { k: 'flat', t: 4 }), 0, 0, 2, 1); A.blades(-1.2, 1.2, 0.16, GRASS, 6);
  },
});
T.scarecrow = thing({
  size: [64, 74], box: [1.2, 1.2, 2.4, 0.4], states: { upright: 'upright', slumped: 'slumped', turned: 'turned', empty: 'empty' }, mark: [0, 1.75],
  art(A, o, v) {
    const c = M(A.pick(['SLATE', 'OXBLOOD', 'SEPIA', 'NAVY']), 2.8, 'cloth'), q = v === 'slumped' ? 0.22 : A.v(-0.03, 0.05), S = (/** @type {number} */ x, /** @type {number} */ y) => [x + q * (y - 0.4), y - (v === 'slumped' ? Math.abs(x) * 0.24 : 0)], w = as(GREY, { t: 3.3 }); A.line([S(0, -0.03).map((k, i) => (i ? -0.03 : 0)), S(0, 1.9)], w, 3); A.line([S(-0.92, 1.44), S(0.92, 1.5)], w, 2); if (v === 'empty') { A.poly([[0.1, 0], [0.5, 0.1], [0.8, 0.04], [0.6, -0.08]], c); A.line([S(0, 1.5), S(0.3, 1.0)], ROPE); return; }
    A.poly([S(-0.26, 1.52), S(0.26, 1.54), S(0.3, 0.84), S(0.2, 0.78), S(0.16, 0.86), S(0, 0.72), S(-0.14, 0.82), S(-0.3, 0.7)], c); A.poly([S(0.04, 1.5), S(0.26, 1.54), S(0.3, 0.84), S(0.08, 0.8)], as(c, { t: c.t - 0.8 })); A.poly([S(-0.24, 1.55), S(-0.8, 1.54), S(-0.84, 1.3), S(-0.62, 1.24), S(-0.26, 1.28)], as(c, { t: c.t + 0.3 })); A.poly([S(0.24, 1.55), S(0.8, 1.58), S(0.82, 1.36), S(0.5, 1.26), S(0.26, 1.28)], as(c, { t: c.t - 0.4 }));
    for (const [x, y] of [[-0.84, 1.42], [0.82, 1.46]]) for (let i = 0; i < 4; i++) A.line([S(x, y), S(x + Math.sign(x) * A.v(0.06, 0.16), y + A.v(-0.16, 0.03))], as(STRAW, { k: 'flat', t: A.v(3, 5) })); for (let i = 0; i < 5; i++) A.line([S(-0.2 + i * 0.1, 0.8), S(-0.22 + i * 0.11, 0.62)], as(STRAW, { k: 'flat', t: 3.4 })); A.hang(...S(-0.27, 1.02), ...S(0.29, 1.04), 0.03, ROPE); A.rect(S(-0.18, 1.2)[0], 1.14, 0.14, 0.13, M('HAZARD', 2.4, 'plain'));
    const d = v === 'turned' ? 1 : v === 'slumped' ? 0.1 : 0, h = S(0 + d * 0.02, v === 'slumped' ? 1.66 : 1.76); A.disc(h[0], h[1], 0.15, 0.17, M('SAND', 3.6, 'cloth'), { round: true }); A.line([[h[0] - 0.1, h[1] - 0.14], [h[0] + 0.1, h[1] - 0.14]], ROPE); if (v === 'turned') { A.dot(h[0] + 0.05, h[1] + 0.02, M('INK', 0, 'flat'), 0, 0, 2, 2); A.line([[h[0] + 0.06, h[1] - 0.07], [h[0] + 0.14, h[1] - 0.05]], M('INK', 0, 'flat')); } else { A.dot(h[0] - 0.07, h[1] + 0.03, M('INK', 0, 'flat'), 0, 0, 2, 2); A.dot(h[0] + 0.04, h[1] + 0.03, M('INK', 0, 'flat'), 0, 0, 2, 2); A.line([[h[0] - 0.08, h[1] - 0.06], [h[0] + 0.08, h[1] - 0.07]], M('INK', 1, 'flat')); }
    A.poly([[h[0] - 0.3, h[1] + 0.1], [h[0] + 0.3, h[1] + 0.13], [h[0] + 0.28, h[1] + 0.08], [h[0] - 0.28, h[1] + 0.05]], M('SEPIA', 2, 'flat')); A.poly([[h[0] - 0.15, h[1] + 0.12], [h[0] - 0.08, h[1] + 0.32], [h[0] + 0.04, h[1] + 0.27], [h[0] + 0.12, h[1] + 0.33], [h[0] + 0.16, h[1] + 0.13]], M('SEPIA', 2.6, 'cloth')); A.blades(-0.3, 0.3, 0.3, STRAW, 8);
  },
});

// ......................................................... left behind, set out, washed up
T.snow_pole = thing({
  size: [14, 84], box: [0.6, 0.6, 2.7, 0.4], states: { upright: 'upright', leaning: 'leaning', broken: 'broken' }, mark: [0, 2],
  art(A, o, v) { const q = v === 'leaning' ? 0.18 : A.v(-0.03, 0.03), H = v === 'broken' ? 1.1 : 2.3; for (let y = 0, i = 0; y < H; y += 0.36, i++) { const e = Math.min(H, y + 0.36); A.one(() => A.rod(q * y, y, q * e, e, 0.045, 0.045, i % 2 ? painted('PILLAR', 3, 'DRIFT') : painted('CLOTH', 4.8, 'DRIFT'))); } if (v === 'broken') { A.poly([[q * H - 0.05, H], [q * H, H + 0.16], [q * H + 0.05, H]], as(WOOD, { t: 4.4, solid: true })); A.rod(0.14, 0.05, 0.5, 0.02, 0.045, 0.045, painted('PILLAR', 3, 'DRIFT')); } else if (A.r() > 0.35) { A.poly([[q * 2.1, 2.16], [q * 2.1 + 0.34, 2.1], [q * 2.1 + 0.26, 2.0], [q * 2.1 + 0.36, 1.92], [q * 2.1, 1.94]], M('HAZARD', 3.4, 'cloth')); } },
});
T.cairn = thing({
  size: [44, 50], box: [0.9, 0.9, 1.7, 0.4], states: { standing: 'standing', fallen: 'fallen', flagged: 'flagged' }, mark: [0, 1],
  art(A, o, v) { const m = as(ROCK, { t: 3.5 }); if (v === 'fallen') { [[-0.5, 0, 0.44, 0.26], [0, -0.04, 0.5, 0.3], [0.5, 0, 0.36, 0.22], [-0.16, 0.22, 0.34, 0.18], [0.74, -0.06, 0.2, 0.13], [-0.8, -0.05, 0.24, 0.15], [0.26, -0.1, 0.24, 0.15]].forEach(([x, y, w, h], i) => A.stone(x, y, w, h, as(m, { t: 3.1 + (i * 3 % 4) * 0.3 }))); return; } if (v === 'flagged') { A.line([[0.05, 0.9], [0.1, 1.6]], as(WOOD, { t: 3.6, solid: true }), 2); A.poly([[0.1, 1.58], [0.46, 1.5], [0.38, 1.4], [0.44, 1.3], [0.1, 1.34]], M('PILLAR', 3, 'cloth')); } A.poly([[-0.4, 0], [-0.12, 0.74], [0.14, 0.9], [0.42, 0]], DARK); [[-0.36, 0, 0.42, 0.3], [0.04, -0.04, 0.44, 0.24], [0.42, -0.01, 0.34, 0.2], [-0.16, 0.24, 0.56, 0.2], [0.28, 0.17, 0.4, 0.26], [-0.14, 0.41, 0.34, 0.24], [0.16, 0.4, 0.4, 0.15], [0.04, 0.55, 0.5, 0.17], [-0.06, 0.7, 0.26, 0.22], [0.14, 0.7, 0.2, 0.13], [0.02, 0.88, 0.32, 0.11], [0.05, 0.97, 0.15, 0.17]].forEach(([x, y, w, h], i) => A.stone(x + A.v(-0.04, 0.04), y, w * A.v(0.9, 1.1), h, as(m, { t: 3.1 + (i * 3 % 4) * 0.35 }))); },
});
T.bones = thing({
  size: [50, 22], box: [1, 1, 0.9, 0.4], states: { scattered: 'scattered', ribs: 'ribs', skull: 'skull', buried: 'buried' }, mark: [0, 0.2],
  art(A, o, v) {
    const b = BONE, dk = as(BONE, { t: 1.6, k: 'flat' }), skull = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ k) => { A.one(() => { A.poly([[x - 0.3 * k, y + 0.05], [x - 0.28 * k, y + 0.12], [x - 0.02, y + 0.26 * k], [x + 0.14 * k, y + 0.24 * k], [x + 0.17 * k, y + 0.08], [x + 0.06, y], [x - 0.12 * k, y + 0.02]], b); }); A.disc(x + 0.02 * k, y + 0.15 * k, 0.045 * k, 0.04 * k, M('INK', 0.6, 'flat')); A.dot(x - 0.25 * k, y + 0.08 * k, M('INK', 1, 'flat'), 0, 0, 2, 1); A.line([[x - 0.24 * k, y + 0.03], [x - 0.02, y + 0.03]], dk); A.line([[x + 0.08 * k, y + 0.24 * k], [x + 0.2 * k, y + 0.4 * k], [x + 0.34 * k, y + 0.42 * k]], as(BONE, { r: 'SEPIA', t: 3.6 }), 2); };
    const bone = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ a, L = 0.34) => { const c = Math.cos(a) * L / 2, s = Math.sin(a) * L / 2; A.line([[x - c, y - s], [x + c, y + s]], b, 2); A.dot(x - c, y - s, b, -1, -1, 3, 3); A.dot(x + c, y + s, b, -1, -1, 3, 3); };
    if (v === 'skull') { skull(0.05, 0, 1.3); A.blades(-0.3, 0.4, 0.2, GRASS, 6); return; }
    if (v === 'ribs' || v === 'buried') { const n = v === 'buried' ? 4 : 7; A.line([[-0.6, 0.34], [0, 0.44], [0.62, 0.26]], dk, 3); for (let i = 0; i < n; i++) { const x = -0.46 + i * 0.15, h = 0.48 - Math.abs(i - 2.5) * 0.045; if (i === 4 && A.wear > 0.4) { A.line([[x, h], [x + 0.04, h * 0.6]], b, 2); continue; } A.line([[x - 0.03, h - 0.06], [x + 0.05, h], [x + 0.13, h * 0.55], [x + 0.07, 0]], b, 2, { dt: i % 2 ? 0.3 : -0.3 }); } skull(-0.72, 0, 0.8); if (v === 'ribs') { bone(0.72, 0.03, 0.2); bone(0.4, -0.08, -0.1, 0.26); } }
    else { skull(-0.4, 0, 0.95); bone(0.05, 0.02, 0.35); bone(0.36, -0.06, -0.15); bone(0.62, 0.05, 1.0, 0.26); for (let i = 0; i < 4; i++) A.dot(0.05 + i * 0.1, 0.1 - i * 0.03, b, 0, 0, 2, 2); bone(-0.02, -0.1, 0.04, 0.2); }
    A.blades(-0.8, 0.85, 0.2, GRASS, 9);
  },
});
T.nest = thing({
  size: [50, 24], box: [0.9, 0.9, 1, 0.4], states: { eggs: 'eggs', empty: 'empty', hatched: 'hatched', glowing: 'glowing' }, mark: [0, 0.35], ramps: ['TAB_GLOW'],
  art(A, o, v) {
    const m = M('SEPIA', 2.6, 'straw'), R = o.r ?? 0.55, e = M(o.egg ?? A.pick(['CREAM', 'CREAM', 'AQUA']), 4.6, 'flat'); A.lumps([[-R * 0.5, 0.2, R * 0.42], [0, 0.24, R * 0.46], [R * 0.5, 0.2, R * 0.42]], as(m, { t: 1.6 }), { rag: 0.3, squash: 0.5, foot: 0.05 });
    if (v === 'eggs' || v === 'glowing') { A.lit(v === 'glowing' ? 52 : 0, () => { for (const [x, y, r] of [[-0.01, 0.34, 0.115], [-0.24, 0.27, 0.12], [0.22, 0.26, 0.125]]) { if (v !== 'glowing') A.disc(x * R * 1.9, y, r + 0.03, r * 1.25 + 0.03, M('SEPIA', 1, 'flat')); else A.disc(x * R * 1.9, y, r + 0.03, r * 1.25 + 0.03, M('TAB_GLOW', 0, 'flat')); A.disc(x * R * 1.9, y, r, r * 1.25, v === 'glowing' ? M('TAB_GLOW', 1.5, 'flat') : e, { round: true }); if (v !== 'glowing') for (let i = 0; i < 3; i++) A.dot(x * R * 1.9 + A.v(-0.07, 0.07), y + A.v(-0.07, 0.1), M('SEPIA', 2, 'flat')); } }); } if (v === 'hatched') { A.poly([[-0.24, 0.2], [-0.24, 0.33], [-0.17, 0.28], [-0.12, 0.36], [-0.06, 0.3], [-0.04, 0.2]], e); A.poly([[0.1, 0.22], [0.22, 0.3], [0.3, 0.24], [0.24, 0.18]], as(e, { t: 3.6 })); }
    A.lumps([[-R * 0.8, 0.12, R * 0.34], [-R * 0.36, 0.08, R * 0.36], [R * 0.06, 0.07, R * 0.38], [R * 0.48, 0.08, R * 0.36], [R * 0.84, 0.12, R * 0.32]], m, { rag: 0.3, squash: 0.6, foot: -0.03 }); for (let i = 0; i < 16; i++) { const a = A.v(-1, 1) * R, y = A.v(0.02, 0.26); A.line([[a, y], [a + A.v(-0.26, 0.26), y + A.v(-0.07, 0.12)]], M(A.pick(['SEPIA', 'HAY', 'DRIFT']), A.v(1.6, 4.2), 'flat')); } A.line([[R * 0.3, 0.26], [R * 0.62, 0.5], [R * 0.66, 0.54]], M('CLOTH', 5, 'flat'), 2); A.line([[-R * 0.9, 0.04], [-R * 1.3, 0.0]], M('CLOTH', 4.4, 'flat'), 2);
  },
  lamps: (o, v) => (v === 'glowing' ? [{ kind: 'glow', x: 0, y: 0.35, radius: 70, k: 0.6, color: 'tab' }] : []),
});
T.footprints = thing({
  size: [200, 12], box: [3.6, 3.6, 0.3, 0.9], states: { boot: 'boot', bare: 'bare', paw: 'paw', hoof: 'hoof', giant: 'giant', drag: 'drag' }, bare: true, dress: false,
  art(A, o, v) {
    // pressed into the ground: a dark bed, and the far lip catches the light; the trail runs across and a little toward us
    const L = o.len ?? 6.4, step = v === 'giant' ? 1.7 : v === 'paw' || v === 'hoof' ? 0.44 : 0.66, bed = A.bed === 'snow' ? M('SNOW', 1.8, 'flat') : M('INK', 0.9, 'flat'), lip = A.bed === 'snow' ? M('SNOW', 5.4, 'flat') : M(A.bed === 'sand' ? 'SAND' : 'SOIL', 4, 'flat'); A.flag = 1 | 4 | 8;
    const put = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h) => { A.dot(x, y, lip, 0, h, w, 1); A.dot(x, y, bed, 0, 0, w, h); };
    for (let i = 0; i * step < L; i++) { const x = -L / 2 + i * step + A.v(-0.04, 0.04), y = -0.1 - (i / (L / step)) * (o.drift ?? 0.28) + (i % 2 ? 0.07 : 0); if (o.stop && i * step > L * o.stop) break; const d = 1;
      if (v === 'boot') { put(x, y, 7, 2); put(x - 0.13, y, 3, 2); } else if (v === 'bare') { put(x, y, 6, 2); put(x - 0.12, y, 3, 2); for (let k = 0; k < 3; k++) A.dot(x + 0.19 + (k % 2) * 0.02, y, bed, 0, k - 1, 1, 1); } else if (v === 'paw') { put(x, y, 3, 2); A.dot(x + 0.1, y, bed, 0, -1, 1, 1); A.dot(x + 0.12, y, bed, 0, 1, 1, 1); } else if (v === 'hoof') { put(x, y, 3, 1); put(x, y - 0.06, 3, 1); } else if (v === 'giant') { A.disc(x, y - 0.05, 0.36, 0.11, lip); A.disc(x, y - 0.03, 0.34, 0.1, bed); for (let k = -1; k < 2; k++) { A.line([[x + 0.3, y - 0.03 + k * 0.05], [x + 0.56, y - 0.03 + k * 0.1]], bed, 2); } } else { for (const q of [0, -0.1]) { A.line([[x, y + q], [x + step, y + q + A.v(-0.02, 0.02)]], bed, 1); } A.line([[x, y - 0.14], [x + step, y - 0.14]], lip); } void d; }
    A.flag = 0;
  },
});
T.bicycle = thing({
  size: [66, 40], box: [1.1, 1.1, 1.4, 0.4], states: { standing: 'standing', lying: 'lying', wreck: 'wreck' }, mark: [0, 0.7],
  art(A, o, v) {
    const c = M(o.color ?? A.pick(['GREEN', 'OXBLOOD', 'NAVY', 'INK']), 3.2, 'flat'), ir = as(IRON, { k: 'flat', t: 3.8 }), lie = v === 'lying', r = 0.33, K = lie ? 0.34 : 1, S = (/** @type {number} */ x, /** @type {number} */ y) => [x + (lie ? y * 0.25 : 0), y * K + (lie ? 0.02 : 0)];
    const ring = (/** @type {number} */ x, bent = 0) => { const P = []; for (let i = 0; i <= 20; i++) { const a = i / 20 * TAU; P.push(S(x + Math.cos(a) * r * (1 - bent * 0.35 * Math.sin(a * 2 + 1)), r + 0.02 + Math.sin(a) * r * (1 - bent * 0.3))); } A.line(P, M('INK', 2, 'flat'), 2); for (let i = 0; i < 5; i++) { const a = 0.3 + i * TAU / 5; A.line([S(x, r), S(x + Math.cos(a) * r * 0.85, r + Math.sin(a) * r * 0.85)], as(IRON, { k: 'flat', t: 3 })); } A.dot(...S(x, r), ir, -1, -1, 2, 2); };
    ring(-0.52); ring(0.54, v === 'wreck' ? 1 : 0); A.line([S(-0.52, r), S(-0.08, 0.3), S(-0.22, 0.78), S(-0.52, r)], c, 2); A.line([S(-0.08, 0.3), S(0.34, 0.76), S(-0.2, 0.74)], c, 2); A.line([S(0.33, 0.86), S(0.38, 0.66), S(0.54, r)], c, 2); A.line([S(-0.21, 0.78), S(-0.23, 0.9)], ir); A.line([S(-0.36, 0.92), S(-0.12, 0.93)], M('SEPIA', 1.6, 'flat'), 3); A.line([S(0.33, 0.86), S(0.31, 0.99), S(0.14, 1.0)], ir, 2); A.dot(...S(0.14, 1.0), M('INK', 1, 'flat'), -1, 0, 4, 2); A.disc(...S(-0.08, 0.3), 0.08, 0.08 * K, ir, { hole: 0.5 }); A.line([S(-0.08, 0.3), S(0.0, 0.16)], ir, 2); A.line([S(-0.74, r + 0.34), S(-0.52, r + 0.42), S(-0.28, r + 0.32)], c, 1); A.line([S(-0.66, 0.76), S(-0.3, 0.76)], ir);
    if (o.basket ?? A.r() > 0.4) A.poly([S(0.4, 0.98), S(0.68, 0.98), S(0.64, 0.72), S(0.42, 0.72)], M('HAY', 3, 'straw')); A.dot(...S(0.42, 0.68), M('GLOW', 2.6, 'flat'), 0, 0, 2, 2); if (v === 'standing') A.line([S(-0.3, 0.3), [-0.42, 0]], ir);
  },
});
T.bear_trap = thing({
  size: [42, 18], box: [0.8, 0.9, 0.7, 0.4], states: { set: 'set', sprung: 'sprung', hidden: 'hidden' }, mark: [0, 0.2],
  art(A, o, v) {
    const m = as(STEEL, { t: 3.9, rust: 0.6 }); A.hang(0.4, 0.05, 0.78, 0.0, 0.05, as(IRON, { t: 3.4, k: 'rope' }), 2); A.rect(0.76, 0, 0.05, 0.14, as(WOOD, { t: 3.6 }));
    if (v === 'sprung') { for (const q of [-1, 1]) { A.line([[-0.28, 0.05], [-0.2 + q * 0.02, 0.34], [0, 0.44 + q * 0.01], [0.2 + q * 0.02, 0.34], [0.28, 0.05]], as(m, { t: q < 0 ? 2.6 : 4 }), 2); } for (let i = 0; i < 6; i++) { const x = -0.2 + i * 0.08; A.line([[x, 0.34 + 0.09 * Math.cos(x * 5)], [x + 0.02, 0.26]], as(m, { t: 4.8 })); } A.line([[-0.44, 0.03], [0.44, 0.03]], m, 3); if (o.cloth !== false) { A.poly([[-0.1, 0.34], [0.08, 0.36], [0.16, 0.2], [0.04, 0.12], [-0.06, 0.2]], M('OXBLOOD', 3.2, 'cloth')); } }
    else { A.disc(0, 0.09, 0.46, 0.14, M('INK', 0.8, 'flat')); A.disc(0, 0.09, 0.46, 0.14, as(m, { t: 4.4 }), { hole: 0.8 }); for (let i = 0; i < 13; i++) { const a = i / 13 * TAU + 0.1, x = Math.cos(a) * 0.43, y = 0.09 + Math.sin(a) * 0.13; A.line([[x, y], [x * 0.95, y + 0.11]], as(m, { k: 'flat', r: 'CLOTH', t: 4.6 })); } A.disc(0, 0.05, 0.1, 0.035, as(m, { t: 4.4 })); A.line([[-0.55, 0.05], [-0.36, 0.05]], m, 3); A.line([[0.36, 0.05], [0.55, 0.05]], m, 3); if (v === 'hidden') { A.lumps([[-0.34, 0.08, 0.2], [-0.05, 0.1, 0.22], [0.16, 0.06, 0.2], [0.38, 0.09, 0.15]], M('SEPIA', 3, 'leaf'), { squash: 0.62, rag: 0.7, foot: -0.05 }); for (let i = 0; i < 7; i++) A.dot(A.v(-0.45, 0.45), A.v(0.02, 0.2), M(A.pick(['HAY', 'COPPER', 'GRASS']), 3.6, 'flat'), 0, 0, 2, 1); } } A.blades(-0.5, 0.5, 0.14, GRASS, 6);
  },
});
T.snare = thing({
  size: [40, 46], box: [0.9, 0.9, 1.5, 0.4], states: { set: 'set', sprung: 'sprung' }, mark: [0.1, 0.4],
  art(A, o, v) { const t = as(WOOD, { t: 3, solid: true }); A.line([[-0.6, 0], [-0.58, 0.5]], t, 3); if (v === 'set') { A.line([[-0.7, 0], [-0.62, 0.7], [-0.36, 1.1], [0, 1.16], [0.16, 1.0]], as(BARK, { t: 3 }), 2); A.line([[0.16, 1.0], [0.18, 0.44]], ROPE); } else { A.line([[-0.7, 0], [-0.6, 0.9], [-0.4, 1.46]], as(BARK, { t: 3 }), 2); A.line([[-0.4, 1.46], [-0.36, 0.9]], ROPE); } A.line([[0.0, 0], [0.02, 0.4], [0.36, 0.42], [0.38, 0]], t, 2); const c = v === 'set' ? [0.19, 0.24] : [-0.35, 0.8]; A.disc(c[0], c[1], 0.12, 0.15, as(ROPE, { k: 'flat', t: 4.6 }), { hole: 0.8 }); A.blades(-0.7, 0.5, 0.24, GRASS, 9); },
});
T.rope_coil = thing({
  size: [34, 14], box: [0.7, 0.9, 0.6, 0.4], states: { coiled: 'coiled', frayed: 'frayed' },
  art(A, o, v) { const m = as(ROPE, { t: 3.8 }); for (let i = 0; i < 4; i++) { A.disc(A.v(-0.02, 0.02), 0.07 + i * 0.05, 0.34 - i * 0.03, 0.1, as(m, { t: 2.9 + i * 0.35 }), { hole: 0.55 }); } A.line([[0.3, 0.12], [0.5, 0.02], [0.66, 0.05], [0.8, -0.03]], m, 2); if (v === 'frayed') for (let i = 0; i < 4; i++) A.line([[0.78, -0.02], [0.84 + i * 0.01, -0.07 + i * 0.05]], as(m, { k: 'flat', t: 5 })); if (o.hook) { A.line([[0.8, 0], [0.84, 0.16], [0.74, 0.2], [0.72, 0.12]], as(IRON, { t: 4 }), 2); } },
});
T.hanging_rope = thing({
  size: [14, 130], box: [0.6, 0.6, 4.4, 0.4], states: { plain: 'plain', hook: 'hook', cut: 'cut', knotted: 'knotted', bucket: 'bucket' }, mark: [0, 1.4], bed: 'none', ramps: ['SAND'],
  art(A, o, v) { const y1 = v === 'cut' ? A.v(1.95, 2.3) : o.end ?? A.v(0.7, 1.1), m = as(ROPE, { t: A.v(3.3, 4.2) }), b = A.v(1.9, 3.3); A.rod(0, 4.3, 0, y1, 0.032, 0.03, m); A.line([[0.03, b], [0.07, b - 0.1]], as(m, { k: 'flat', t: 4.8 })); if (o.seed % 3 === 1 && v !== 'knotted') A.disc(0, b - 0.3, 0.06, 0.07, m, { round: true }); if (v === 'knotted') for (let y = y1 + 0.2; y < 4; y += 0.5) A.disc(0, y, 0.07, 0.07, m, { round: true }); if (v === 'cut') for (let i = 0; i < 4; i++) A.line([[0, y1 + 0.02], [-0.06 + i * 0.04, y1 - A.v(0.05, 0.13)]], as(m, { k: 'flat', t: 5 })); if (v === 'hook') { A.disc(0, y1, 0.06, 0.06, IRON); A.line([[0, y1], [0.02, y1 - 0.14], [0.12, y1 - 0.2], [0.13, y1 - 0.08]], as(IRON, { t: 4 }), 2); } if (v === 'bucket') { A.line([[-0.13, y1 - 0.17], [0, y1 + 0.03], [0.13, y1 - 0.17]], as(IRON, { t: 3.8 })); pail(A, 0, y1 - 0.44, 0.15, as(WOOD, { t: 3.8, bw: 0.07 }), M('BRINE', 2)); } if (v === 'plain') A.rod(0, y1 + 0.1, 0.01, y1 - 0.06, 0.05, 0.03, as(m, { t: 4.6 })); },
});
T.pail = thing({
  size: [16, 16], box: [0.5, 0.6, 0.7, 0.3], states: { full: 'full', empty: 'empty', tipped: 'tipped', milk: 'milk' }, mark: [0, 0.35],
  art(A, o, v) { const m = (o.style ?? A.pick(['tin', 'wood'])) === 'wood' ? as(WOOD, { t: 4.3, bw: 0.07 }) : as(TIN, { t: 4.2 }); if (v === 'tipped') { pail(A, -0.05, 0, 0.17, m, DARK, 1); A.flag = 1; A.poly([[0.12, 0.0], [0.3, 0.02], [0.52, -0.03], [0.36, -0.08], [0.14, -0.06]], M(o.spill ?? 'BRINE', 1.8, 'flat')); A.flag = 0; } else { pail(A, 0, 0, 0.17, m, v === 'full' ? M(o.spill ?? 'BRINE', 2.6) : v === 'milk' ? M('CREAM', 5.6) : DARK); A.line([[-0.17, 0.32], [-0.1, 0.5], [0.1, 0.5], [0.17, 0.32]], as(IRON, { t: 3.8 })); } },
});
T.storm_lantern = thing({
  size: [14, 18], box: [0.4, 0.4, 0.7, 0.3], states: { lit: 'lit', out: 'out', broken: 'broken' }, mark: [0, 0.2], ramps: ['FLAME'],
  art(A, o, v) { const m = painted(A.pick(['PILLAR', 'GREEN', 'IRON']), 3, 'RUST'), on = v === 'lit'; if (v === 'broken') { A.rod(-0.14, 0.07, 0.02, 0.08, 0.1, 0.08, m); A.line([[0.02, 0.14], [0.2, 0.16], [0.26, 0.06]], m); A.rod(0.2, 0.06, 0.28, 0.07, 0.06, 0.07, m); for (let i = 0; i < 4; i++) A.dot(A.v(0, 0.3), A.v(-0.05, 0.02), M('CLOTH', 5, 'flat')); return; } A.drum(0, 0, 0.12, 0.1, m); A.lit(on ? 84 : 0, () => A.rod(0, 0.11, 0, 0.27, 0.055, 0.065, on ? M('GLOW', 2.4, 'flat') : M('SLATE', 3.4, 'flat'))); A.line([[-0.11, 0.1], [-0.11, 0.3]], m); A.line([[0.1, 0.1], [0.1, 0.3]], m); A.drum(0, 0.27, 0.08, 0.07, m, { r2: 0.05 }); A.line([[-0.1, 0.3], [-0.08, 0.46], [0.07, 0.46], [0.1, 0.3]], as(IRON, { t: 4 })); },
  lamps: (o, v) => (v === 'lit' ? [{ kind: 'glow', x: 0, y: 0.24, radius: 130, k: 0.95, flicker: 'flame', color: o.color ?? 'fire' }] : []),
  live(D, t, o, v) { if (v === 'lit') D.rect(0, 0.15, 1, 3 + (Math.sin(t * 7) > 0.5 ? 1 : 0), 'FLAME', 5, 190, 0.01); },
});
T.hand_siren = thing({
  size: [32, 40], box: [0.8, 0.8, 1.3, 0.4], states: { still: 'still', cranked: 'cranked' }, mark: [0, 0.85], ramps: ['IRON'],
  art(A, o, v) { const m = as(STEEL, { t: 3.5, rust: 0.3 }), c = painted(A.pick(['PILLAR', 'HAZARD', 'STEEL']), 3.9, 'RUST'); A.line([[0.02, 0.7], [0.06, 0]], as(m, { t: 2 }), 2); A.line([[0, 0.7], [-0.38, 0]], m, 2); A.line([[0, 0.7], [0.42, 0.02]], m, 2); A.line([[-0.2, 0.34], [0.22, 0.34]], as(m, { t: 2 })); A.one(() => { A.rod(-0.16, 0.86, 0.08, 0.86, 0.19, 0.19, c); for (let i = 0; i < 4; i++) A.line([[-0.13 + i * 0.06, 0.98], [-0.13 + i * 0.06, 0.76]], M('INK', 0.6, 'flat')); }); A.disc(0.09, 0.86, 0.09, 0.19, as(c, { t: 4 })); A.disc(0.1, 0.86, 0.045, 0.1, M('INK', 0.8, 'flat')); A.rect(-0.05, 1.04, 0.12, 0.04, as(m, { t: 4 })); if (v === 'still') { A.line([[-0.16, 0.86], [-0.26, 0.86], [-0.26, 0.66], [-0.34, 0.66]], as(m, { t: 4.2 }), 2); } },
  live(D, t, o, v) { if (v !== 'cranked') return; const a = t * 7, n = 7; for (let i = 0; i <= n; i++) D.rect(-0.26, 0.86 + Math.sin(a) * 0.2 * i / n, 2, 1, 'IRON', 4, 0, 0.03); D.rect(-0.34, 0.86 + Math.sin(a) * 0.2, 4, 2, 'IRON', 5, 0, 0.03); },
});
T.rain_barrel = thing({
  size: [28, 42], box: [0.6, 0.6, 1.4, 0.4], states: { full: 'full', lidded: 'lidded', frozen: 'frozen', leaking: 'leaking' }, mark: [0, 0.9], ramps: ['BRINE'],
  art(A, o, v) { const m = as(WOOD, { k: 'slats', bw: 0.1, t: 2.9 }); A.box(0, 0, 0.66, 0.12, 0.5, M('STONE', 3, 'rock'), {}); A.drum(0, 0.1, 0.28, 0.86, m, { r2: 0.27, belly: 0.09, hollow: v === 'lidded' ? undefined : v === 'frozen' ? M('SNOW', 4.6, 'flat') : M('BRINE', 2.4, 'flat'), top: v === 'lidded' ? as(WOOD, { t: 3.8, bw: 0.1 }) : undefined, rim: 0.04 }); for (const y of [0.2, 0.44, 0.76]) { A.line([[-0.33 + Math.abs(y - 0.5) * 0.12, y], [0.33 - Math.abs(y - 0.5) * 0.12, y]], as(IRON, { t: 3.3, rust: 0.8 }), 2); } if (v === 'lidded') A.stone(0.06, 0.96, 0.2, 0.12, ROCK); A.rect(0.0, 0.24, 0.05, 0.05, M('BRONZE', 3.6, 'flat')); A.blades(-0.45, 0.45, 0.2, GRASS, 6); },
  live(D, t, o, v) { if (v !== 'leaking') return; const a = (t * 1.1) % 1; D.rect(0.03, 0.24 - a * a * 0.24, 1, 2, 'BRINE', 4, 0, 0.03); },
});
T.milk_churns = thing({
  size: [52, 34], box: [0.9, 0.9, 1.1, 0.4], states: { standing: 'standing', spilled: 'spilled' }, mark: [0, 0.6],
  art(A, o, v) { const c = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ k, lid = true) => { const m = as(TIN, { t: 3.9 + k }); A.one(() => { A.drum(x, y, 0.19, 0.44, m); A.drum(x, y + 0.44, 0.18, 0.12, m, { r2: 0.1 }); A.drum(x, y + 0.56, 0.1, 0.1, m); if (lid) A.drum(x, y + 0.65, 0.13, 0.05, as(m, { t: 4.8 })); }); A.line([[x - 0.18, y + 0.1], [x + 0.17, y + 0.1]], as(m, { t: 2.6, k: 'flat' })); A.line([[x - 0.2, y + 0.42], [x - 0.24, y + 0.3]], as(IRON, { t: 3.4 }), 2); }; c(-0.46, 0.05, -0.5); c(0.02, 0.02, 0); if (v === 'spilled') { A.one(() => { A.rod(0.4, 0.17, 0.78, 0.17, 0.18, 0.18, TIN); A.rod(0.3, 0.14, 0.4, 0.16, 0.1, 0.17, TIN); }); A.flag = 1; A.poly([[0.32, 0.02], [0.1, -0.02], [-0.1, -0.1], [0.4, -0.13], [0.5, -0.05]], M('CREAM', 5, 'flat')); A.flag = 0; } else c(0.5, 0, 0.3, A.r() > 0.4); },
});
T.survey_stakes = thing({
  size: [110, 28], box: [1.9, 1.9, 1, 0.4], states: { strung: 'strung', pulled: 'pulled' }, mark: [0, 0.6],
  art(A, o, v) { const X = [-1.6, -0.5, 0.62, 1.66].map((x) => x + A.v(-0.28, 0.28)), tp = X.map((x, i) => [x + A.v(-0.05, 0.05), v === 'pulled' && i === 2 ? 0.07 : A.v(0.42, 0.7)]); X.forEach((x, i) => { if (v === 'pulled' && i === 2) { plank(A, x - 0.3, 0.02, x + 0.24, 0.06, 0.07, as(WOOD, { t: 4.2, solid: true })); return; } A.poly([[tp[i][0] - 0.035, tp[i][1]], [tp[i][0] + 0.04, tp[i][1] + 0.01], [x + 0.03, 0], [x - 0.03, 0]], as(WOOD, { t: 4.3, solid: true })); const c = M('HAZARD', 4, 'flat'); c.r = ramp('COPPER'); c.t = 4.6; A.rect(tp[i][0] - 0.05, tp[i][1] - 0.13, 0.1, 0.05, c); const d = A.v(0.06, 0.24), e = A.v(0.16, 0.36); if (i !== (o.seed % 5)) A.line([[tp[i][0] + 0.04, tp[i][1] - 0.1], [tp[i][0] + d, tp[i][1] - 0.1 - e * 0.3], [tp[i][0] + d * A.v(0.7, 1.3), tp[i][1] - e]], c, i % 2 ? 1 : 2); }); if (o.string !== false) for (let i = 0; i < 3; i++) A.hang(...tp[i], ...tp[i + 1], 0.03, as(ROPE, { k: 'flat', t: 5 })); A.blades(-1.7, 1.7, 0.16, GRASS, 8); },
});
T.tripod_level = thing({
  size: [34, 54], box: [0.8, 0.8, 1.8, 0.4], states: { standing: 'standing', knocked: 'knocked' }, mark: [0, 1.5],
  art(A, o, v) { const w = as(WOOD, { t: 4, solid: true }), b = as(M('HAZARD', 3.4, 'plain'), {}); if (v === 'knocked') { A.line([[-0.5, 0.14], [0.6, 0.04]], w, 2); A.line([[-0.5, 0.16], [0.5, 0.28]], w, 2); A.line([[-0.5, 0.16], [0.56, 0.5]], w, 2); A.rod(-0.72, 0.1, -0.52, 0.16, 0.09, 0.08, b); return; } A.line([[0.03, 1.3], [0.1, 0.02]], as(w, { t: 2.6 }), 2); A.line([[-0.05, 1.3], [-0.46, 0]], w, 2); A.line([[0.05, 1.3], [0.48, 0]], w, 2); A.rect(-0.12, 1.28, 0.24, 0.06, as(IRON, { t: 3.4 })); A.rect(-0.06, 1.34, 0.12, 0.09, as(IRON, { t: 2.4 })); A.one(() => { A.rod(-0.24, 1.52, 0.2, 1.54, 0.075, 0.085, b); }); A.line([[-0.08, 1.63], [0.06, 1.64]], as(IRON, { t: 2 }), 2); A.rect(0.19, 1.44, 0.06, 0.2, M('INK', 1, 'flat')); A.dot(0.22, 1.56, M('BRINE', 5, 'flat'), 0, 0, 1, 2); A.rect(-0.3, 1.49, 0.07, 0.07, M('INK', 1, 'flat')); A.line([[0, 1.28], [0, 0.7]], as(ROPE, { k: 'flat' })); A.poly([[-0.03, 0.72], [0.03, 0.72], [0, 0.6]], M('BRONZE', 4.4, 'flat')); },
});
T.bollard = thing({
  size: [24, 28], box: [0.8, 0.9, 1, 0.4], states: { bare: 'bare', roped: 'roped' }, mark: [0, 0.6], seat: [0, -23],
  art(A, o, v) { const m = as(IRON, { t: 2.9, rust: 0.6 }); A.drum(0, 0, 0.24, 0.07, m); A.drum(0, 0.07, 0.15, 0.42, m, { r2: 0.13 }); A.drum(0, 0.49, 0.2, 0.13, m, { r2: 0.19 }); if (v === 'roped') { for (const y of [0.14, 0.2, 0.26]) A.line([[-0.17, y + 0.02], [0, y - 0.01], [0.17, y + 0.02]], as(ROPE, { t: 4 }), 2); A.hang(0.14, 0.2, 0.86, 0.02, 0.06, as(ROPE, { t: 4 }), 2); } },
});
T.canoe = thing({
  size: [168, 24], box: [2.7, 2.7, 1.2, 0.4], states: { beached: 'beached', upturned: 'upturned', holed: 'holed' }, seat: [0, -10], mark: [0, 0.5],
  art(A, o, v) { const m = o.look === 'bark' ? M('SAND', 3, 'bark') : painted(A.pick(['OXBLOOD', 'GREEN', 'BRINE']), 3.2, 'TIMBER'), W = 2.35; if (v === 'upturned') { for (const x of [-1.2, 1.15]) A.rod(x - 0.3, 0.07, x + 0.3, 0.07, 0.07, 0.07, BARK); A.poly([[-W, 0.14], [-W * 0.94, 0.36], [-1.4, 0.56], [0, 0.62], [1.4, 0.56], [W * 0.94, 0.34], [W, 0.14]], m, { ny: -0.3 }); A.line([[-W * 0.9, 0.38], [-1.4, 0.58], [0, 0.63], [1.4, 0.58], [W * 0.9, 0.36]], as(m, { t: 4.4, k: 'flat' })); return; } A.poly([[-W, 0.56], [-1.5, 0.43], [0, 0.39], [1.5, 0.43], [W, 0.56], [1.5, 0.37], [0, 0.34], [-1.5, 0.37]], M('SEPIA', 1.2, 'flat')); A.poly([[-W, 0.58], [-1.5, 0.37], [0, 0.33], [1.5, 0.37], [W, 0.58], [W * 0.95, 0.22], [1.6, 0.02], [-1.6, 0.02], [-W * 0.95, 0.22]], m); A.line([[-W, 0.58], [-1.5, 0.38], [0, 0.34], [1.5, 0.38], [W, 0.58]], as(WOOD, { t: 4.4, k: 'flat' }), 2); for (const x of [-1.2, 0.2, 1.3]) A.rect(x, 0.36, 0.2, 0.06, as(WOOD, { t: 3.8, solid: true })); if (v === 'holed') { A.poly([[0.5, 0.26], [0.74, 0.28], [0.84, 0.14], [0.66, 0.08], [0.48, 0.14]], DARK); } A.line([[-0.7, 0.3], [0.44, 0.72]], as(WOOD, { t: 4.2, solid: true }), 2); A.poly([[0.4, 0.68], [0.66, 0.84], [0.72, 0.76], [0.48, 0.64]], as(WOOD, { t: 4.4, solid: true })); },
});
T.beached_boat = thing({
  size: [140, 50], box: [2.5, 2.5, 1.8, 0.5], states: { whole: 'whole', wrecked: 'wrecked', covered: 'covered' }, mark: [0, 0.8],
  art(A, o, v) {
    const c = A.pick(['BRINE', 'CLOTH', 'GREEN']), m = painted(c, c === 'CLOTH' ? 4.4 : 3.2, 'TIMBER'), W = 1.95, top = (/** @type {number} */ x) => 0.66 + 0.1 * (x / W) ** 2 + (x < -1.2 ? (-1.2 - x) * 0.34 : 0);
    for (const x of [-0.9, 0.95]) A.line([[x, 0.3], [x + 0.3, 0]], as(WOOD, { t: 2.2, solid: true }), 3); const P = [], Q = []; for (let i = 0; i <= 10; i++) { const x = -W + i * 2 * W / 10; P.push([x, top(x)]); Q.push([x, top(x) + 0.09 * Math.sin(i / 10 * Math.PI)]); } A.poly([...Q, ...P.slice().reverse()], M('SEPIA', 1, 'flat')); if (v !== 'covered') for (const x of [-0.7, 0.3, 1.15]) A.rect(x, top(x) - 0.01, 0.24, 0.07, as(WOOD, { t: 3.8, solid: true }));
    A.one(() => { A.poly([...P, [W * 0.94, 0.24], [W * 0.7, 0.06], [-W * 0.5, 0.05], [-W * 0.84, 0.24]], m); for (const y of [0.18, 0.34, 0.5]) A.line([[-W * (0.72 + y * 0.3), y + 0.05], [-0.6, y], [0.8, y], [W * (0.84 + y * 0.12), y + 0.02]], as(m, { t: m.t - 1.2, k: 'flat' })); A.line(P, as(m, { t: m.t + 1, k: 'flat' }), 2); }); if (v === 'wrecked') { A.poly([[0.2, 0.56], [0.5, 0.6], [0.92, 0.5], [0.84, 0.14], [0.5, 0.06], [0.3, 0.2]], DARK); for (const x of [0.38, 0.56, 0.74]) A.line([[x, 0.56], [x - 0.02, 0.1]], as(WOOD, { t: 3.4, solid: true }), 2); plank(A, 0.9, 0.02, 1.7, -0.05, 0.1, m); } if (v === 'covered') { A.poly([[-1.5, 0.86], [-0.6, 1.0], [0.4, 0.94], [1.4, 0.98], [1.9, 0.74], [1.5, 0.52], [0.2, 0.46], [-1.3, 0.56]], SHEET); A.hang(-1.0, 0.94, -0.9, 0.4, 0, ROPE); A.hang(0.8, 0.94, 0.9, 0.4, 0, ROPE); } else { A.line([[-0.3, 0.74], [1.9, 1.06]], as(WOOD, { t: 4, solid: true }), 2); } A.text(String(o.text ?? A.pick(['ANNA', 'NR 7', 'SKUA'])), -1.05, 0.62, M(c === 'CLOTH' ? 'NAVY' : 'CLOTH', c === 'CLOTH' ? 2 : 5, 'flat'), { worn: 0.2 }); A.blades(-1.7, 1.7, 0.18, GRASS, 9);
  },
});
T.lone_steps = thing({
  size: [70, 46], box: [1.3, 1.3, 1.5, 0.4], states: { whole: 'whole', mossy: 'mossy', broken: 'broken' }, seat: [-8, -18], mark: [0.6, 1.2],
  art(A, o, v) { const m = M('STONE', 3.3, 'block', { cw: 0.52, ch: 0.185 }), n = 6; for (let i = 0; i < n; i++) { const x0 = -1.05 + i * 0.3, h = 0.185; if (v === 'broken' && i === n - 1) { A.stone(0.95, -0.03, 0.4, 0.22, m); continue; } A.one(() => { A.box((x0 + 1.05) / 2, 0, 1.05 - x0, (i + 1) * h, 0.9, m, { yaw: 0 }); }); A.flag = 2; A.line([[x0 - 0.03, (i + 1) * h - 0.01], [x0 + 0.34, (i + 1) * h - 0.01]], as(m, { t: 5, k: 'flat' }), 2); A.flag = 0; A.line([[x0 + 0.02, (i + 1) * h - 0.06], [x0 + 0.02, i * h]], as(m, { t: 1.6, k: 'flat' }), 2); } if (v === 'mossy') A.lumps([[-0.6, 0.38, 0.1], [0.3, 0.93, 0.12]], M('GRASS', 3.4, 'leaf'), { squash: 0.5 }); A.blades(-1.15, 1.2, 0.26, GRASS, 14); },
});
T.clothesline = thing({
  size: [140, 76], box: [2.6, 2.6, 2.4, 0.4], states: { hung: 'hung', bare: 'bare', fallen: 'fallen' }, mark: [0, 1.5], ramps: ['CLOTH', 'OXBLOOD', 'BRINE', 'CREAM', 'SAND'],
  art(A, o, v) { for (const q of [-1, 1]) { const x = q * 2.1, l = -q * 0.03; post(A, x, 2.0, 0.1, GREY, l); A.line([[x + l * 2 - 0.34, 1.93], [x + l * 2 + 0.34, 1.96]], as(GREY, { t: 3.4 }), 3); } if (v === 'fallen') { A.line([[-2.1, 1.9], [-1.5, 0.8], [-1.0, 0.03]], ROPE); A.poly([[-0.9, 0.0], [-0.5, 0.16], [0.1, 0.1], [0.7, 0.13], [1.0, 0], [0.3, -0.1]], M('CLOTH', 4.6, 'cloth')); return; } A.hang(-2.15, 1.93, 2.15, 1.95, 0.14, as(ROPE, { k: 'flat', t: 4.4 })); if (v === 'bare') for (const x of [-1.2, -0.9, 0.3, 0.8]) A.dot(x, 1.9 - 0.14 * (1 - (x / 2.15) ** 2), as(WOOD, { t: 4.4, k: 'flat' }), 0, -1, 1, 3); A.drum(1.2, -0.05, 0.22, 0.2, M('HAY', 3, 'straw'), { r2: 0.27, hollow: M('CLOTH', 4, 'flat') }); },
  live(D, t, o, v) {
    if (v !== 'hung') return; const w0 = o.wind ?? 0.6, K = D.k, line = (/** @type {number} */ x) => 1.94 - 0.14 * (1 - (x / 2.15) ** 2), L = [['CLOTH', 4.4, -1.5, 0.74, 0.95], ['OXBLOOD', 3.2, -0.66, 0.34, 0.6], ['CREAM', 4.4, -0.22, 0.2, 0.42], ['BRINE', 3.4, 0.16, 0.44, 0.7], ['CLOTH', 4, 0.78, 0.5, 0.56]];
    L.forEach(([R, tone, x, w, h], i) => { if ((o.skip ?? []).includes(i)) return; const W = Math.round(Number(w) * K), H = Math.round(Number(h) * K), sh = i === 1 || i === 3; for (let a = 0; a < W; a += 2) { const u = a / W, wave = Math.sin(t * 2.1 - u * 5 + i * 1.7), X = Number(x) + a / K, top = line(X), sleeve = sh && (u < 0.16 || u > 0.84), hh = sleeve ? Math.round(H * 0.45) : H + Math.round(wave * 1.3 * w0); for (let b = 0; b < hh; b += 3) { const k = b / H, dx = Math.round(w0 * (1.2 + wave) * k * k * 4), f = Math.sin(t * 2.1 - u * 7 + k * 2.4 + i); D.rect(X + dx / K, top - (b + Math.min(3, hh - b)) / K, 2, Math.min(3, hh - b), String(R), Number(tone) + (f > 0.55 ? 0.9 : f < -0.45 ? -1 : 0) - (b + 3 >= hh ? 0.6 : 0), 0, 0.01); } } D.rect(Number(x) + 0.05, line(Number(x)) - 0.02, 1, 3, 'SAND', 5, 0, 0.03); D.rect(Number(x) + Number(w) - 0.08, line(Number(x) + Number(w)) - 0.02, 1, 3, 'SAND', 5, 0, 0.03); });
  },
});
T.flagpole = thing({
  size: [44, 190], box: [0.7, 1.7, 5.8, 0.4], states: { flying: 'flying', half: 'half', bare: 'bare', limp: 'limp' }, mark: [0.3, 4.6], ramps: ['PILLAR', 'CLOTH', 'NAVY', 'HAZARD', 'GREEN', 'IRON'],
  art(A, o) { A.box(0, 0, 0.6, 0.2, 0.6, M('STONE', 3.1, 'rock'), { yaw: 0.2 }); A.drum(0, 0.18, 0.055, 5.2, painted('CLOTH', 4.3, 'RUST'), { r2: 0.035 }); A.disc(0, 5.45, 0.07, 0.07, M('BRONZE', 4.4, 'flat'), { round: true }); A.line([[0.07, 5.3], [0.1, 1.2], [0.05, 1.1]], as(ROPE, { k: 'flat' })); A.rect(-0.02, 1.1, 0.12, 0.05, as(IRON, { t: 4 })); A.blades(-0.5, 0.5, 0.2, GRASS, 6); void o; },
  live(D, t, o, v) { if (v === 'bare') { D.rect(0.08, 2 + Math.sin(t * 3) * 0.02, 1, 2, 'IRON', 3); return; } const y0 = v === 'half' ? 3.9 : 5.3, K = D.k, W = Math.round((v === 'limp' ? 0.34 : 1.35) * K), H = Math.round((v === 'limp' ? 1.2 : 0.85) * K), C = o.flag ?? ['NAVY', 'CLOTH'], w = o.wind ?? 0.7; for (let a = 0; a < W; a += 2) { const u = a / W, s = Math.sin(t * 5 * w - u * 7), off = Math.round(s * 2.4 * u * w + u * u * (1 - w) * 12); for (let b = 0; b < H; b += 4) { const k = b / H, cross = C.length > 2 ? Math.floor(k * C.length) : Math.abs(k - 0.66) < 0.1 ? 1 : 0; if (u > 0.92 && h2(b, 3, D.seed) > 0.5) continue; const R = C[Math.min(C.length - 1, cross)]; D.rect(0.06 + a / K, y0 - (b + 4 + off) / K, 2, 4, R, (R === 'CLOTH' ? 4.6 : 3) + (s > 0.5 ? 0.9 : s < -0.4 ? -0.9 : 0), 0, 0.01); } } },
});
T.ladder = thing({
  size: [30, 120], box: [0.8, 1.2, 4.2, 0.4], states: { leaning: 'leaning', lying: 'lying', broken: 'broken', upright: 'upright' }, mark: [0.2, 1.6],
  art(A, o, v) { const m = as(WOOD, { t: 3.6, solid: true }), H = o.height ?? 3.3, rust = o.iron ? as(IRON, { t: 3.4, rust: 0.6 }) : null, w = rust ?? m; if (v === 'lying') { for (const y of [0.05, 0.22]) A.line([[-0.75, y], [1.15, y + 0.02]], w, 2); for (let x = -0.6; x < 1.1; x += 0.26) A.line([[x, 0.05], [x + 0.05, 0.22]], as(w, { t: 4.2 }), 2); return; } const q = v === 'leaning' || v === 'broken' ? 0.17 : 0, S = (/** @type {number} */ x, /** @type {number} */ y) => [x + q * y, y]; for (let y = 0.28, i = 0; y < H - 0.1; y += 0.29, i++) { if (v === 'broken' && (i === 4 || i === 5)) { A.line([S(-0.2, y), S(-0.08, y - 0.06)], as(w, { t: 4.4 }), 2); if (i === 5) A.line([S(0.2, y), S(0.1, y - 0.1)], as(w, { t: 4.4 }), 2); continue; } A.line([S(-0.2, y), S(0.2, y + A.v(-0.01, 0.02))], as(w, { t: 4.3 }), 2); } A.line([S(-0.21, 0), S(-0.19, H)], w, 3); A.line([S(0.21, 0), S(0.19, H + 0.04)], as(w, { t: w.t - 0.7 }), 3); },
});
T.animal_cage = thing({
  size: [64, 44], box: [1.1, 1.3, 1.5, 0.5], states: { shut: 'shut', open: 'open', bent: 'bent', occupied: 'occupied' }, mark: [0, 0.6], ramps: ['HAZARD', 'INK'],
  art(A, o, v) { const m = as(IRON, { t: 3.3, rust: 0.6 }), W = 0.82, H = 1.08; A.box(0, 0, W * 2 + 0.06, 0.1, 0.74, as(WOOD, { t: 2.8 }), { yaw: 0.12 }); A.rect(-W, 0.1, W * 2, H - 0.1, M('INK', 0.8, 'flat')); A.blades(-W + 0.05, W - 0.05, 0.1, STRAW, 14, 0.1); if (v === 'occupied') A.lumps([[-0.1, 0.34, 0.3], [0.24, 0.4, 0.22]], M('INK', 0, 'flat'), { foot: 0.1, rag: 0.2 }); for (let i = 0; i <= 10; i++) { const x = -W + 0.02 + i * (W * 2 - 0.04) / 10, door = x > 0.1; if (v === 'open' && door && i < 10) continue; if (v === 'bent' && i > 3 && i < 8) { const d = i < 6 ? -1 : 1; A.line([[x, 0.1], [x + d * 0.14, 0.55], [x, H]], m, 2); continue; } A.line([[x, 0.1], [x, H]], m, 1, { dt: i % 2 ? 0.4 : -0.2 }); } A.line([[-W, 0.62], [v === 'open' ? 0.1 : W, 0.62]], m); A.line([[0.1, 0.1], [0.1, H]], as(m, { t: 2.6 }), 2); A.box(0, H, W * 2 + 0.06, 0.08, 0.74, m, { yaw: 0.12 }); if (v === 'open') { A.line([[W, 0.1], [W + 0.38, -0.03], [W + 0.38, H - 0.14], [W, H]], m, 2); for (const u of [0.25, 0.5, 0.75]) A.line([[W + 0.38 * u, 0.1 - 0.13 * u], [W + 0.38 * u, H - 0.14 * u]], m); } else { A.rect(0.13, 0.56, 0.1, 0.13, M('BRONZE', 3.6, 'flat')); } },
  live(D, t, o, v) { if (v !== 'occupied' || (t + 2) % 5 < 0.16) return; for (const q of [0.16, 0.28]) D.rect(q, 0.44, 2, 1, 'HAZARD', 4.6, 120, 0.002); },
});
T.kennel = thing({
  size: [50, 40], box: [0.9, 1.3, 1.3, 0.5], states: { empty: 'empty', chain: 'chain', eyes: 'eyes' }, mark: [0, 0.4], ramps: ['HAZARD'],
  art(A, o, v) { const m = as(WOOD, { t: 3.3, bw: 0.13 }); A.poly([[0.36, 0.66], [0.84, 0.6], [0.84, 0.04], [0.36, 0]], as(m, { t: 2.2 }), { nx: 0.6 }); A.poly([[-0.4, 0], [-0.4, 0.62], [0, 0.98], [0.38, 0.64], [0.38, 0]], m); A.poly([[-0.02, 1.06], [0.5, 1.0], [0.96, 0.58], [0.44, 0.56]], M('TARP', 2.6, 'slats', { bw: 0.16 }), { ny: -0.5 }); A.line([[-0.5, 0.56], [-0.02, 1.05], [0.46, 0.57]], as(m, { t: 4.2, solid: true }), 2); A.poly([[-0.2, 0], [-0.2, 0.34], [-0.02, 0.5], [0.17, 0.34], [0.17, 0]], M('INK', 0, 'flat')); A.text(String(o.text ?? A.pick(['REX', 'BO', 'KAI'])), 0, 0.68, M('CLOTH', 4.6, 'flat')); A.drum(-0.66, -0.06, 0.12, 0.08, TIN, { r2: 0.14, hollow: M('BRINE', 2, 'flat') }); if (v !== 'empty') A.hang(0.1, 0.1, 1.1, 0.0, 0.05, as(IRON, { t: 4, k: 'rope' }), 2); if (v === 'chain') A.disc(1.14, 0.02, 0.1, 0.05, M('OXBLOOD', 3, 'flat'), { hole: 0.6 }); },
  live(D, t, o, v) { if (v !== 'eyes' || (t + 1) % 4.4 < 0.15) return; for (const q of [-0.08, 0.04]) D.rect(q, 0.24, 2, 1, 'HAZARD', 4.6, 120, 0.01); },
});
T.bell_frame = thing({
  size: [56, 84], box: [1.1, 1.1, 2.8, 0.4], states: { still: 'still', ringing: 'ringing', silent: 'silent', fallen: 'fallen' }, mark: [0, 1.6], ramps: ['BRONZE', 'SAND', 'INK'],
  art(A, o, v) { const m = as(WOOD, { t: 2.9, solid: true }); for (const q of [-1, 1]) { A.line([[q * 0.74, 0], [q * 0.62, 2.2]], m, 4); A.line([[q * 0.64, 1.7], [q * 0.3, 2.14]], m, 2); } plank(A, -0.84, 2.24, 0.84, 2.22, 0.15, m); A.poly([[-1.0, 2.34], [0, 2.66], [1.0, 2.34], [0.92, 2.27], [0, 2.55], [-0.92, 2.27]], M('TIMBER', 2.6, 'slats', { bw: 0.14 })); if (v === 'fallen') { A.one(() => bellAt(A, 0.24, 0.34, 1.35)); A.line([[0, 2.14], [0.03, 1.7]], ROPE); } else if (v === 'silent') { A.one(() => bellAt(A, 0, 2.08, 0)); A.hang(-0.24, 1.72, 0.24, 1.72, 0.1, M('TARP', 3.6, 'cloth'), 3); A.line([[0, 1.5], [0.02, 1.3]], ROPE); } A.blades(-0.9, 0.9, 0.22, GRASS, 8); },
  live(D, t, o, v) { if (v !== 'still' && v !== 'ringing') return; const a = v === 'ringing' ? Math.sin(t * 4.2) * 0.42 : Math.sin(t * 0.8) * 0.015, K = D.k, c = Math.cos(a), s = Math.sin(a), R = (/** @type {number} */ y) => (y < 0.07 ? 0.05 : y < 0.34 ? 0.13 + (y - 0.07) * 0.2 : 0.18 + (y - 0.34) * 0.75); for (let b = -2; b < 24; b++) { let from = 0, tone = -1; for (let a1 = -24; a1 <= 25; a1++) { const X = a1 / K, Y = b / K, lx = X * c - Y * s, ly = X * s + Y * c, w = ly < 0 || ly > 0.56 ? 0 : R(ly), u = lx / (w || 1), T1 = Math.abs(u) > 1 || !w || a1 === 25 ? -1 : (u < -0.55 ? 2.6 : u < -0.12 ? 4.6 : u < 0.5 ? 3 : 1.8) + (ly > 0.5 ? 0.6 : Math.abs(ly - 0.4) < 0.03 ? 1 : 0); if (T1 === tone) continue; if (tone >= 0) D.rect(from / K, 2.08 - Y, a1 - from, 1, 'BRONZE', tone, 0, 0.01); from = a1; tone = T1; } } const b = v === 'ringing' ? Math.sin(t * 4.2 - 0.7) * 0.5 : a; D.rect(Math.sin(b) * 0.6 - 0.03, 2.08 - 0.63, 3, 3, 'INK', 2, 0, 0.005); for (let i = 0; i < 18; i++) D.rect(Math.sin(b) * 0.6 * (1 - i / 22), 1.42 - i * 0.05, 1, 2, 'SAND', i % 2 ? 4 : 3, 0, 0.012); },
});
/** a bell lying or hanging: crown at x, y; turn in radians */
function bellAt(/** @type {Art} */ A, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ a) { const P = [[-0.05, 0], [0.05, 0], [0.14, -0.08], [0.18, -0.34], [0.34, -0.56], [-0.34, -0.56], [-0.18, -0.34], [-0.14, -0.08]].map(([u, v]) => [x + u * Math.cos(a) - v * Math.sin(a), y + u * Math.sin(a) + v * Math.cos(a)]); A.poly(P, M('BRONZE', 3, 'plain')); A.line([P[7], P[6], P[5]], M('BRONZE', 4.8, 'flat'), 2); A.line([P[4], P[5]], M('BRONZE', 4.2, 'flat'), 2); }
T.wind_pump = thing({
  size: [90, 210], box: [1.6, 1.6, 7, 0.4], states: { turning: 'turning', still: 'still', broken: 'broken' }, mark: [0, 5], ramps: ['STEEL', 'RUST'],
  art(A, o) { const m = as(STEEL, { t: 3.2, rust: 0.6 }), W = (/** @type {number} */ y) => 0.86 - y * 0.145; for (let i = 0; i < 5; i++) { const y = i * 1.02, z = y + 1.02; A.line([[-W(y), y], [W(z), z]], as(m, { t: 2.3 })); A.line([[W(y), y], [-W(z), z]], as(m, { t: 2.3 })); A.line([[-W(z), z], [W(z), z]], m); } for (const q of [-1, 1]) A.line([[q * W(0), 0], [q * W(5.3), 5.3]], m, 2); A.line([[0, 5.3], [0, 5.9]], m, 3); A.poly([[0.3, 5.62], [1.1, 5.9], [1.5, 5.96], [1.5, 5.4], [1.1, 5.42], [0.3, 5.56]], painted(o.color ?? 'OXBLOOD', 3.4, 'RUST')); A.line([[0.02, 5.3], [0.02, 0.5]], as(IRON, { t: 2 })); A.drum(0, 0, 0.12, 0.5, m); A.drum(1.1, 0, 0.42, 0.44, as(TIN, { t: 3.4 }), { hollow: M('BRINE', 2, 'flat'), rim: 0.03 }); A.blades(-1, 0.9, 0.3, GRASS, 12); },
  live(D, t, o, v) { const a0 = v === 'turning' ? t * (o.speed ?? 1.1) : 0.2, n = 12, K = D.k; for (let i = 0; i < n; i++) { if ((v === 'broken' && i % 4 === 1) || (i === 7 && o.seed % 2)) continue; const a = a0 + i / n * TAU, c = Math.cos(a), s = Math.sin(a), rust = h2(i, 4, D.seed) > 0.7; for (let r = 0.26; r < 1.06; r += 2 / K) D.rect(c * r, 5.72 + s * r, r > 0.6 ? 3 : 2, 2, rust ? 'RUST' : 'STEEL', (s > 0.2 ? 4.4 : s < -0.4 ? 2.6 : 3.4) + (i % 2 ? 0.4 : 0), 0, 0.02); } D.rect(-0.05, 5.68, 4, 4, 'STEEL', 2, 0, 0.03); },
});

export const THINGS = T;
