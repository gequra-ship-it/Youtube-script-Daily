// @ts-check
// Things: indoor. Furniture and household things, at their true size beside a person of 62 px (1.75 m), in every lane.
//
//   objects: [{ kind: 'bed', x: 300, state: 'unmade' }, { kind: 'picture', x: 420, depth: 3.5 }, { kind: 'cup', x: 500, y: 189 }]
//
// Options every kind knows:
//   state     what it is like: the list is in THINGS[kind].states, the first one is the usual one; several at once: 'open empty'
//   steps     [{ p, f?, state, ...any option }]  from then on it is so: a door opens, a lamp goes on, a chair lies there
//   p         the paragraphs it is there for · dir -1: turned over · wear 0..1 · seed · side -1 | 0 | 1: which end face one sees
//   color     the name of a ramp for its cloth or paint · wood: the name of a ramp for its wood · front: true puts it before people
//   depth     metres behind (+) or before (-) the hero's lane: it is then painted into the space, at the size it has there
//   up        px higher than it would stand or hang by itself
// What hangs (pictures, clocks, windows, wall shelves) takes the FLOOR row as y and hangs at its own height. What stands on a table
// (cup, radio, telephone ...) gets a small stand of its own when its y is the floor (stand: 'stool' | 'table' | 'crate' | 'none').
//
// LIGHT. What burns or glows lights the room (baked into the space, with shadows) and the people. k: stronger or weaker · flicker: 'tube' | 'flame' |
// 'fail' | 'none' · light: the colour (ceiling_lamp, floor_lamp, door, vending_machine) · group, or else the id: a name for the chapter's lights, so that
// { group: 'lamp1', p: [3, 4], k: 0 } turns its light on the room down (the one on people stays until the runtime hands lights() the lane). Over time use steps: [{ p: 3, state: 'off' }], which changes the picture and the light together.
//
// More: table w, chairs 0..2, cloth, candle 'lit' | 'out', lamp 'on' | 'off' · desk lamp · clocks time '9:14' · vending_machine style 'coffee' | 'snacks' ·
// chair style 'ladder' | 'spindle' | 'steel' · bed style 'iron' | 'wood' · door open 0..1 · curtain hangs over a window of its own x · picture wall (a ramp).
//
// HOW IT IS DRAWN. Units are px of a person of 62; Art turns them into the px of the lane, so a thing is redrawn, never resampled.
// Every px gets a step of a named ramp by what it is made of (grain, folds, chips, runs of rust: clusters, never single dots), a normal
// by its form, and no painted light but the dark under an overhang: the lamps do the rest. Tops and end faces follow the eye of the place.

import { hash2, PixelBuf, stampText, FONT_TINY } from '../../engine/pixelcore.js';
import { RAMPS, addSetLight } from '../palette.js';
import { PERSON } from '../scene3d.js';

/** units in a metre */
const U = 62 / PERSON;
const clamp = (/** @type {number} */ v, /** @type {number} */ a, /** @type {number} */ b) => (v < a ? a : v > b ? b : v);
const R_ = /** @type {Record<string, number[]>} */ (/** @type {any} */ (RAMPS));

// ---- what things are made of --------------------------------------------------------------------------------------------
/** @typedef {{ r: string, t: number, x?: string, c?: number, r2?: string, t2?: number, v?: number }} Mat   ramp, step of its body, texture, cell, second colour, how lively */
const M = (/** @type {string} */ r, t = 3, x = '', /** @type {any} */ o = {}) => /** @type {Mat} */ ({ r, t, x, ...o });
const more = (/** @type {Mat} */ m, t = 0, /** @type {any} */ o = {}) => /** @type {Mat} */ ({ ...m, t: m.t + t, ...o });
/** the line of light on edges is not for what lies in the dark */
const NO_RIM = { rim: false };
const IRON = M('IRON', 2.6, 'iron'), STEEL = M('STEEL', 4, 'metal'), BRASS = M('BRONZE', 4, 'metal'), DARK = M('INK', 1), PAPER = M('PAPER', 3), WHITE = M('CLOTH', 5, 'cloth'),
  RUBBER = M('IRON', 1.4), COPPER = M('COPPER', 3.6, 'metal'), CHINA = M('SALT', 2), SOOT = M('IRON', 0.8), TIN = M('STEEL', 3.4, 'metal');

/** what the last texel() found: steps to add, a normal, another ramp */
const T = { d: 0, nx: 0, ny: 0, r: '' };
/**
 * The step a dot of a material stands off its body, in px of the lane. x, y: from the corner of the shape; w, h: its size.
 * @param {Mat} m @param {number} x @param {number} y @param {number} w @param {number} h @param {number} s seed @param {number} wear @param {number} k px per unit
 */
function texel(m, x, y, w, h, s, wear, k) {
  T.d = 0; T.nx = 0; T.ny = 0; T.r = '';
  const v = m.v ?? 1;
  switch (m.x) {
    case 'wood': case 'woodY': {                                  // boards, and in them long thin runs of grain
      const a = m.x === 'wood' ? x : y, c = m.x === 'wood' ? y : x, cell = Math.max(3, Math.round((m.c ?? 99) * k)), b = Math.floor(c / cell), row = c >> (k > 1.15 ? 1 : 0), L = 6 + Math.floor(hash2(row, 3, s) * 11), i = Math.floor((a + hash2(row, 5, s) * 40) / L), q = hash2(i, row, s + 7);
      T.d = (hash2(b, 1, s) - 0.5) * 0.9 + (q < 0.17 * v ? -0.75 : q > 1 - 0.06 * v ? 0.65 : 0);
      if (b > 0 && c % cell === 0) { T.d = -1.5; }
      if (wear > 0.35 && hash2(a >> 2, c >> 1, s + 11) < (wear - 0.35) * 0.09) T.d += 1.2;       // scuffed down to the bare wood
      break;
    }
    case 'paint': case 'enamel': {                                 // painted boards or enamel: calm, chipped at the edges, dirty low down
      const e = Math.min(x, y, w - 1 - x, h - 1 - y), q = hash2((x + (hash2(y, 2, s) > 0.5 ? 1 : 0)) >> 2, y >> 1, s + 3), near = e < 2 ? 0.11 : e < 4 ? 0.03 : 0.003; // chips come in clusters, never as single dots
      if (m.c) { const cell = Math.max(3, Math.round(m.c * k)), b = Math.floor(x / cell); T.d = (hash2(b, 1, s) - 0.5) * 0.5; if (b > 0 && x % cell === 0) T.d = -1.1; }
      if (w > 9 && q < near * wear * 1.5) T.d = m.x === 'enamel' ? -3 : -1.8; else if (h > 14 && y > h * (0.8 + 0.16 * hash2(x >> 3, 2, s))) T.d -= 0.7 * Math.min(1, wear * 1.6);
      else if (hash2(x >> 3, y >> 2, s + 5) < 0.05 * v) T.d -= 0.6;
      break;
    }
    case 'metal': {                                                // one soft streak, small scratches
      const a = x / Math.max(1, w - 1); T.d = a > 0.16 && a < 0.3 ? 0.9 : a > 0.84 ? -0.8 : 0;
      if (hash2(x >> 2, y, s) < 0.05 + wear * 0.06) T.d -= 0.9;
      break;
    }
    case 'iron': { const q = hash2(x >> 1, y >> 1, s); T.d = q < 0.1 ? -0.8 : q > 0.93 ? 0.9 : 0; if (wear > 0.55 && (hash2(x >> 2, y >> 1, s + 9) < (wear - 0.5) * 0.3 || (y > h - 4 && hash2(x >> 2, 0, s + 8) < wear * 0.5))) { T.r = 'RUST'; T.d = -0.9; } break; }
    case 'cloth': {                                                // hangs in folds of uneven width
      const c = Math.max(3, (m.c ?? 6) * k), i = Math.floor(x / c), o = x - i * c, f = (o / c + hash2(i, 1, s) * 0.3 + (h > 8 ? 0.16 * Math.sin(y * 0.19 / k + i * 2.1) : 0)) % 1, t = hash2(i, 4, s);
      T.d = (f < 0.24 ? -0.9 : f > 0.62 && f < 0.86 ? 0.7 : 0) * (0.5 + 0.7 * t) * v; T.nx = f < 0.24 ? 0.45 : f > 0.62 && f < 0.86 ? -0.35 : 0;
      break;
    }
    case 'lay': {                                                  // cloth that lies: long creases, a few
      const q = hash2(Math.floor((x + y * 1.7 + hash2(0, y >> 2, s) * 5) / (9 * k)), y >> 1, s); T.d = q < 0.13 * v ? -0.9 : q > 1 - 0.1 * v ? 0.7 : 0; break;
    }
    case 'stripe': { const c = Math.max(2, Math.round((m.c ?? 5) * k)), i = Math.floor(x / c); T.d = 0; if (i % 2) { T.r = m.r2 ?? ''; T.d = (m.t2 ?? m.t) - m.t; } if (hash2(x >> 2, y >> 1, s) < 0.07) T.d -= 0.7; break; }
    case 'stripeX': { const c = Math.max(2, Math.round((m.c ?? 4) * k)), i = Math.floor(y / c); if (i % 2) { T.r = m.r2 ?? ''; T.d = (m.t2 ?? m.t) - m.t; } break; }
    case 'check': { const c = Math.max(2, Math.round((m.c ?? 4) * k)), i = Math.floor(x / c) & 1, j = Math.floor(y / c) & 1; if (i && j) { T.r = m.r2 ?? ''; T.d = (m.t2 ?? m.t) - m.t; } else if (i || j) T.d = -0.8; break; }
    case 'plaid': {                                                // a woven blanket: wide field, two thin crossing bands
      const c = Math.max(4, Math.round((m.c ?? 5) * k)), i = x % c, j = y % c, a = i === 1, b = j === 1; if (a && b) { T.r = m.r2 ?? ''; T.d = (m.t2 ?? m.t) - m.t; } else if (a || b) { T.r = m.r2 ?? ''; T.d = (m.t2 ?? m.t) - m.t - 1.5; } else if (i === 3 || j === 3) T.d = -0.7; break;
    }
    case 'patch': {                                                // a quilt of what was left over
      const c = Math.max(4, Math.round((m.c ?? 7) * k)), i = Math.floor(x / c), j = Math.floor((y + (i & 1) * (c >> 1)) / c), q = Math.floor(hash2(i, j, s) * 5), P = ['OXBLOOD', 'CLOTH', 'NAVY', 'SAND', 'PINE'];
      T.r = P[q]; T.d = [3.2, 4, 3.6, 3.6, 3.4][q] - m.t + (x % c === 0 || (y + (i & 1) * (c >> 1)) % c === 0 ? -1.1 : hash2(x >> 1, y >> 1, s + j) < 0.16 ? 0.9 : 0); break;
    }
    case 'floral': { const q = hash2(Math.floor(x / (4 * k)), Math.floor((y + ((Math.floor(x / (4 * k)) & 1) ? 2 : 0)) / (4 * k)), s), a = Math.floor(x % (4 * k)), b = Math.floor((y + ((Math.floor(x / (4 * k)) & 1) ? 2 : 0)) % (4 * k)); if (q > 0.5 && a < 2 && b < 2) { T.r = q > 0.78 ? m.r2 ?? 'OXBLOOD' : 'PINE'; T.d = (m.t2 ?? 4) - m.t; } break; }
    case 'leather': { const q = hash2(x >> 2, y >> 1, s); T.d = q < 0.12 ? -0.7 : q > 0.9 ? 0.7 : 0; if (wear > 0.5 && hash2(x >> 1, y >> 1, s + 4) < (wear - 0.4) * 0.12) T.d -= 1.6; break; }
    case 'wicker': { const a = ((x >> 1) + (y >> 1)) & 1; T.d = a ? 0.5 : -0.7; if (hash2(x >> 2, y >> 1, s) < 0.1) T.d -= 0.8; break; }
    case 'brick': { const ch = Math.max(3, Math.round(3 * k)), cw = Math.round(8 * k), j = Math.floor(y / ch), xx = x + (j & 1) * (cw >> 1) + 2, i = Math.floor(xx / cw); T.d = (hash2(i, j, s) - 0.5) * 2; if (y % ch === 0 || xx % cw === 0) T.d = -1.7; break; }
    case 'tile': { const c = Math.max(4, Math.round((m.c ?? 5) * k)), i = Math.floor(x / c), j = Math.floor(y / c); T.d = (hash2(i, j, s) - 0.5) * 0.9; if (x % c === 0 || y % c === 0) T.d = -1.2; if (hash2(i, j, s + 1) < 0.04 * wear * 2) T.d = -2; break; }
    case 'stone': { const q = hash2(x >> 2, y >> 1, s); T.d = q < 0.16 ? -0.8 : q > 0.9 ? 0.8 : 0; break; }
    case 'paper': { if (y > 1 && y < h - 1 && (y & 1) === 0 && x > 1 && x < w - 2 && hash2(x >> 1, y, s) > 0.24 && x < w * (0.6 + 0.4 * hash2(y, 1, s))) T.d = -1.6; break; }
    case 'glass': { const q = (x + y) % Math.round(17 * k); T.d = q < 2 ? 1.6 : q > 4 && q < 6 ? 0.9 : 0; break; }
    case 'card': { const q = hash2(x >> 3, y >> 1, s); T.d = q < 0.1 ? -0.6 : q > 0.94 ? 0.6 : 0; break; }
    case 'fur': { const q = hash2((x + (y & 1)) >> 1, y, s); T.d = q < 0.2 ? -1 : q > 0.85 ? 0.8 : 0; break; }
  }
}

/** a step as it is written here → the step painted: bodies lie in the lower middle of their ramp, so that the lamps and the hero have the upper steps */
const stepIn = (/** @type {number} */ d, /** @type {number} */ n) => clamp(Math.round(n > 5 ? d * 0.8 - 0.35 : d * 0.9), 0, n - 1);

// ---- the brush -----------------------------------------------------------------------------------------------------------
/**
 * @typedef {{ e?: number, n?: [number, number], round?: 'x' | 'y' | 'ball', t?: number, emis?: number, under?: number, seed?: number, skew?: number }} How
 *   e: how clear its edges are (0: none) · n: where it faces (y down) · round: a cylinder standing (x) or lying (y) · under: rows in the dark of what is over it
 */
export class Art {
  /**
   * @param {any} pb @param {number} ox px of the middle @param {number} oy the row under its feet @param {number} k px a unit
   * @param {{ dir?: number, seed?: number, wear?: number, eye?: number, far?: number, soil?: boolean, s?: any }} [o] soil: the dark it stands in · eye, far: how high the eye is and how far, in units
   */
  constructor(pb, ox, oy, k, o = {}) {
    this.pb = pb; this.ox = ox; this.oy = oy; this.k = k; this.dir = o.dir ?? 1; this.seed = (o.seed ?? 1) | 0; this.wear = o.wear ?? 0.4;
    this.eye = o.eye ?? 62; this.far = o.far ?? 260; this.cx = 0; this.cy = 0; this.n = 0; this.tilt = 0; this.soil = o.soil ?? true; this.s = o.s ?? {};
    /** @type {((u: number, v: number) => boolean) | null} */ this.clip = null;
  }
  /** a number 0..1 that belongs to this thing and this name @param {string | number} name */
  h(name) { let a = 7; const t = String(name); for (let i = 0; i < t.length; i++) a = (a * 31 + t.charCodeAt(i)) | 0; return hash2(a, 17, this.seed); }
  /** one of a list: the option of that name, else by seed @template V @param {string} name @param {V[]} list @returns {V} */
  pick(name, list) { return this.s[name] !== undefined && typeof this.s[name] === typeof list[0] ? this.s[name] : list[Math.floor(this.h(name) * list.length)]; }
  /** @param {string} w */ is(w) { return ` ${this.s.state ?? ''} `.includes(` ${w} `); }
  X(/** @type {number} */ u, /** @type {number | null} */ v = null) { return this.ox + this.dir * Math.round((this.cx + u + (v !== null && this.tilt ? this.tilt * (this.cy + v) : 0)) * this.k); }
  Y(/** @type {number} */ v) { return this.oy - Math.round((this.cy + v) * this.k); }
  /** rows (units) the back edge of something d deep and v high stands over its front edge */
  rise(/** @type {number} */ v, /** @type {number} */ d) { return 1.3 * (this.eye - this.cy - v) * (d / (this.far + d)); }
  /** everything fn draws is moved @param {number} u @param {number} v @param {() => void} fn */
  at(u, v, fn) { const a = this.cx, b = this.cy, s = this.seed; this.cx += u; this.cy += v; this.seed = (s * 7 + Math.round(u * 13 + v * 5)) | 0; fn(); this.cx = a; this.cy = b; this.seed = s; return this; }

  /** the heart: px a..b-1, t..e-1, where mask says so @param {((x: number, y: number) => boolean) | null} mask @param {Mat} m @param {How} o */
  _fill(a, t, b, e, mask, m, o) {
    const pb = this.pb, w = b - a, h = e - t, s = (o.seed ?? 0) + this.seed * 13 + this.n * 101, ed = o.e ?? 1, N = o.n ?? null, k = this.k; this.n++;
    const emis = pb.emis; if (o.emis !== undefined) pb.emis = o.emis;
    const under = (o.under ?? 0) * k, flat = N !== null && N[1] < -0.5;
    for (let y = t; y < e; y++) {
      const sh = this.tilt ? this.dir * Math.round(this.tilt * (this.oy - y)) : 0;
      for (let x = a; x < b; x++) {
        if (mask && !mask(x, y)) continue;
        if (this.clip && !this.clip((x + 0.5 - this.ox) * this.dir / k, (this.oy - y - 0.5) / k)) continue;
        const i = this.dir < 0 ? b - 1 - x : x - a, j = y - t;
        texel(m, i, j, w, h, s, this.wear, k);
        let d = m.t + (o.t ?? 0) + T.d, nx = N ? N[0] : T.nx, ny = N ? N[1] : T.ny;
        if (o.round) {
          const c = (i + 0.5) / w * 2 - 1, q = (j + 0.5) / h * 2 - 1;
          if (o.round !== 'y') { nx = c * 0.85; d += c > 0.68 ? -1 : c < -0.72 ? -0.5 : c > -0.5 && c < -0.16 ? 0.8 : 0; }
          if (o.round !== 'x') { ny = q * 0.85; d += q > 0.62 ? -1 : q < -0.3 && q > -0.72 ? 0.7 : 0; }
        } else if (ed > 0 && w > 2 && h > 2) {
          const up = j === 0 || (mask !== null && !mask(x, y - 1)), dn = j === h - 1 || (mask !== null && !mask(x, y + 1)), le = i === 0 || (mask !== null && !mask(x - this.dir, y)), ri = i === w - 1 || (mask !== null && !mask(x + this.dir, y));
          if (up) { d += flat ? 0 : 0.95 * ed; ny = Math.min(ny, -0.7 * ed); } else if (dn) { d -= 1 * ed; ny = Math.max(ny, 0.45 * ed); }
          if (le) { d += flat ? 0 : 0.35 * ed; nx -= 0.55 * ed; } else if (ri) { d -= 0.75 * ed; nx += 0.55 * ed; }
        }
        if (under > 0 && j < under) d -= 1.3 * (1 - j / under * 0.5);
        const ramp = R_[T.r || m.r];
        pb.nx = Math.round(clamp(nx * this.dir, -1, 1) * 127 + 128); pb.ny = Math.round(clamp(ny, -1, 1) * 127 + 128);
        pb.put(x + sh, y, ramp[stepIn(d, ramp.length)]);
      }
    }
    pb.nx = pb.ny = 128; pb.emis = emis;
    return this;
  }
  /** a rectangle: left, bottom, width, height in units @param {number} u @param {number} v @param {number} w @param {number} h @param {Mat} m @param {How} [o] */
  R(u, v, w, h, m, o = {}) {
    let a = this.X(u), b = this.X(u + w); if (a > b) { const c = a; a = b; b = c; }
    let t = this.Y(v + h), e = this.Y(v); if (a === b && w > 0) b++; if (t >= e && h > 0) t = e - 1;
    return this._fill(a, t, b, e, null, m, o);
  }
  /** any polygon of [u, v] @param {number[][]} pts @param {Mat} m @param {How} [o] */
  P(pts, m, o = {}) {
    const Q = pts.map((p) => [this.ox + this.dir * (this.cx + p[0]) * this.k, this.oy - (this.cy + p[1]) * this.k]), xs = Q.map((p) => p[0]), ys = Q.map((p) => p[1]);
    const a = Math.floor(Math.min(...xs)), b = Math.ceil(Math.max(...xs)), t = Math.floor(Math.min(...ys)), e = Math.ceil(Math.max(...ys)), n = Q.length, W = b - a, H = e - t;
    if (W <= 0 || H <= 0 || W > 4000 || H > 2000) return this;
    const B = new Uint8Array(W * H);
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
      const px = a + x + 0.5, py = t + y + 0.5; let c = 0;
      for (let i = 0, j = n - 1; i < n; j = i++) if ((Q[i][1] > py) !== (Q[j][1] > py) && px < ((Q[j][0] - Q[i][0]) * (py - Q[i][1])) / (Q[j][1] - Q[i][1]) + Q[i][0]) c ^= 1;
      B[y * W + x] = c;
    }
    return this._fill(a, t, b, e, (x, y) => x >= a && x < b && y >= t && y < e && B[(y - t) * W + x - a] === 1, m, o);
  }
  /** an ellipse about (u, v) @param {number} u @param {number} v @param {number} rx @param {number} ry @param {Mat} m @param {How} [o] */
  E(u, v, rx, ry, m, o = {}) {
    const cx = this.ox + this.dir * (this.cx + u) * this.k, cy = this.oy - (this.cy + v) * this.k, X = Math.max(0.6, rx * this.k), Y = Math.max(0.6, ry * this.k), inside = (/** @type {number} */ x, /** @type {number} */ y) => { const p = (x + 0.5 - cx) / X, q = (y + 0.5 - cy) / Y; return p * p + q * q <= 1; };
    return this._fill(Math.floor(cx - X), Math.floor(cy - Y), Math.ceil(cx + X), Math.ceil(cy + Y), inside, m, o);
  }
  /** a line; w: units thick @param {number} u0 @param {number} v0 @param {number} u1 @param {number} v1 @param {Mat} m @param {number} [w] @param {How} [o] */
  L(u0, v0, u1, v1, m, w = 0, o = {}) {
    const pb = this.pb, ramp = R_[m.r], N0 = ramp.length, c = ramp[stepIn(m.t + (o.t ?? 0), N0)], W = Math.max(1, Math.round(w * this.k)), N = o.n ?? [0, 0], emis = pb.emis, steep = Math.abs(v1 - v0) > Math.abs(u1 - u0);
    pb.nx = Math.round(N[0] * this.dir * 127 + 128); pb.ny = Math.round(N[1] * 127 + 128); if (o.emis !== undefined) pb.emis = o.emis;
    const x0 = this.X(u0, v0), y0 = this.Y(v0) - 1, x1 = this.X(u1, v1), y1 = this.Y(v1) - 1;
    const n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0), 1), lo = ramp[stepIn(m.t + (o.t ?? 0) - 1, N0)], hi = ramp[stepIn(m.t + (o.t ?? 0) + 1, N0)];
    for (let i = 0; i <= n; i++) { const x = Math.round(x0 + ((x1 - x0) * i) / n), y = Math.round(y0 + ((y1 - y0) * i) / n); for (let j = 0; j < W; j++) { const q = W > 2 ? (j === 0 ? hi : j === W - 1 ? lo : c) : j === 1 ? lo : c; if (steep) pb.put(x + j - (W >> 1), y, q); else pb.put(x, y + j - (W >> 1), q); } }
    pb.nx = pb.ny = 128; pb.emis = emis;
    return this;
  }
  /** small mark without edges @param {number} u @param {number} v @param {number} w @param {number} h @param {Mat} m @param {How} [o] */
  D(u, v, w, h, m, o = {}) { return this.R(u, v, w, h, { ...m, x: '' }, { e: 0, ...o }); }
  /** tiny letters, only where there are px for them @param {string} t @param {number} u @param {number} v their top @param {Mat} m @param {How} [o] */
  text(t, u, v, m, o = {}) {
    const ramp = R_[m.r], emis = this.pb.emis; if (this.k < 0.85) { this.D(u - t.length * 1.6, v - 3, t.length * 3.2, 1, m, o); return this; }
    this.pb.emis = Math.max(10, o.emis ?? 0); // (a little light of its own: the snap to the palette would eat strokes one px wide)
    const pb = this.pb, z = pb.z; pb.nx = pb.ny = 128; pb.z = z - 0.0004; stampText(pb, t, this.X(u), this.Y(v), { color: ramp[stepIn(m.t, ramp.length)], font: FONT_TINY, align: 'center' });
    pb.z = z; pb.emis = emis; return this;
  }

  // ---- parts that come again in many things: always with other numbers
  /**
   * A body with a front, a top where the eye is over it, and an end face. d: how deep, in units.
   * @param {number} u @param {number} v @param {number} w @param {number} h @param {number} d @param {Mat} m @param {{ side?: number, top?: Mat, end?: Mat, o?: How }} [q]
   */
  box(u, v, w, h, d, m, q = {}) {
    const side = this.sd(q.side), up = this.rise(v + h, d), lo = this.rise(v, d), sw = side ? d * 0.3 : 0, back = d * 0.035;
    if (side) {
      const e = side > 0 ? u + w : u, f = e + side * sw;
      this.P([[e, v], [f, v + Math.max(0, lo)], [f, v + h + up], [e, v + h]], q.end ?? more(m, -0.9), { n: [side * 0.75, 0], e: 0.4 });
    }
    if (up * this.k >= 0.7) this.P([[u, v + h], [u + w, v + h], [u + w + (side > 0 ? sw : side < 0 ? -sw : -back), v + h + up], [u + (side < 0 ? -sw : side > 0 ? sw : back), v + h + up]], q.top ?? more(m, 0.8), { n: [0, -0.85], e: 0 });
    this.R(u, v, w, h, m, q.o);
    return this;
  }
  /** which end face one sees */
  sd(/** @type {number | undefined} */ side) { return side ?? this.s.side ?? 0; }
  /** how far to the side the back edge of something d deep stands */
  sx(/** @type {number} */ d) { return this.sd(undefined) * d * 0.26; }
  /** a board seen from above and before: top and front edge */
  slab(/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ w, /** @type {number} */ th, /** @type {number} */ d, /** @type {Mat} */ m, /** @type {Mat} */ top = more(m, 0.7)) {
    const up = this.rise(v, d), b = d * 0.05, x = this.sx(d);
    if (up * this.k > 0.6) this.P([[u, v], [u + w, v], [u + w - b + x, v + up], [u + b + x, v + up]], top, { n: [0, -0.85], e: 0 });
    this.R(u, v - th, w, th, m, { e: 1 });
    return this;
  }
  /** the dark where it stands on the floor */
  ground(/** @type {number} */ u, /** @type {number} */ w) { if (!this.soil) return this; const a = this.h(`g${u}`) * 2, x = this.sx(8); this.pb.brush({ mat: NO_RIM }); this.P([[u - 1, -1], [u + w + 1 + a, -1], [u + w + 1.4 + x, 1.2], [u - 0.6 + x, 1.2]], M('INK', 0.2), { e: 0 }); this.pb.brush({ mat: null }); return this; }
  /** a sunk panel in a door or a front */
  panel(/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ w, /** @type {number} */ h, /** @type {Mat} */ m) {
    this.R(u, v, w, h, more(m, -0.35), { e: 0 }); this.D(u, v + h - 1, w, 1, more(m, -1.5)); this.D(u, v, 1, h, more(m, -1.2)); this.D(u, v, w, 1, more(m, 0.9), { n: [0, -0.6] }); this.D(u + w - 1, v, 1, h - 1, more(m, 0.5), { n: [-0.5, 0] });
    return this;
  }
  /** a drawer: shut, or pulled out (open 0..1) with something in it */
  drawer(/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ w, /** @type {number} */ h, /** @type {Mat} */ m, open = 0, /** @type {Mat} */ knob = BRASS, /** @type {Mat | null} */ stuff = null) {
    if (open > 0.05) {
      const o = open * 2.4, g = open * 1.4;
      this.D(u, v, w, h, DARK, { t: -0.5 }); this.D(u + 0.5, v + h - o - 1, w - 1, o + 1, more(m, -1.6));
      if (stuff) { this.P([[u + 2, v + h - o], [u + w * 0.3, v + h - o + 2.4], [u + w * 0.55, v + h - o + 1], [u + w * 0.8, v + h - o + 2], [u + w - 2, v + h - o]], stuff); if (open > 0.6) this.R(u + w * 0.3, v - o, 3, h * 0.8, stuff, { e: 0.6 }); }
      u -= g; w += g * 2; v -= o;
      this.R(u, v, w, h, m, { t: 0.5 });
    } else { this.R(u, v, w, h, m, { e: 0.8 }); this.D(u, v - 0.9, w, 1, more(m, -2)); }
    if (w > 14) { this.D(u + w * 0.24, v + h * 0.5, 1.6, 1.4, knob); this.D(u + w * 0.74, v + h * 0.5, 1.6, 1.4, knob); } else this.D(u + w / 2 - 0.8, v + h * 0.5, 1.6, 1.4, knob);
    return this;
  }
  /** a row of books on a board: no two alike, gaps, some that lean @param {number} u @param {number} v @param {number} w @param {number} h @param {number} [full] */
  books(u, v, w, h, full = 0.9) {
    let x = u, i = 0; const C = ['OXBLOOD', 'NAVY', 'PINE', 'TIMBER', 'SEPIA', 'CREAM', 'SLATE', 'OXBLOOD', 'GREEN'];
    while (x < u + w - 1.4) {
      const q = this.h(`b${u}${v}${i}`), b = this.h(`c${u}${v}${i}`), th = 1.5 + Math.floor(q * 3) * 0.75, hh = h * (0.68 + 0.27 * b), r = C[Math.floor(this.h(`d${u}${v}${i}`) * C.length)];
      i++;
      if (b > full) { const gap = 3 + q * 7; if (q > 0.5 && x + gap < u + w) { this.R(x, v, Math.min(gap, 7), 1.5, M(r, 3)); if (q > 0.7) this.R(x + 0.6, v + 1.5, 5, 1.3, M('CREAM', 3.4)); } x += gap; continue; }
      if (x + th > u + w) break;
      if (q > 0.9 && x + th + 4 < u + w) { this.P([[x + 2.6, v], [x + 2.6 + th, v], [x + th, v + hh], [x, v + hh]], M(r, 3)); x += th + 3; continue; }
      this.R(x, v, th, hh, M(r, 2.6 + (i % 3) * 0.5), { e: 0.5 });
      if (th > 1.9) this.D(x + 0.2, v + hh * 0.7, th - 0.6, 0.9, M('BRONZE', 4));
      x += th;
    }
    return this;
  }
  /** cloth over an edge: a straight top and a hem that is not @param {number} u @param {number} v top @param {number} w @param {number} drop @param {Mat} m */
  hang(u, v, w, drop, m, o = {}) {
    const n = Math.max(2, Math.round(w / 6)), P = [[u, v], [u + w, v]];
    for (let i = n; i >= 0; i--) P.push([u + (w * i) / n, v - drop + (this.h(`h${u}${i}`) - 0.5) * 2.4]);
    return this.P(P, m, o);
  }
  /** clock hands about (u, v), r long, at '9:14' @param {number} u @param {number} v @param {number} r @param {string} [time] */
  hands(u, v, r, time) {
    const [h, m] = (time ?? `${1 + Math.floor(this.h('hour') * 12)}:${Math.floor(this.h('min') * 60)}`).split(':').map(Number), a = ((h % 12) + m / 60) / 12 * Math.PI * 2, b = (m / 60) * Math.PI * 2;
    this.L(u, v, u + Math.sin(a) * r * 0.58, v + Math.cos(a) * r * 0.58, M('INK', 0)); this.L(u, v, u + Math.sin(b) * r * 0.95, v + Math.cos(b) * r * 0.95, M('INK', 1)); return this;
  }
  /** somebody in a photograph: a head, shoulders, a light ground behind */
  portrait(/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ w, /** @type {number} */ h) {
    const bg = M(this.s.tint ?? 'PAPER', 2.4), ink = M('PAPER', 0.4), face = M('PAPER', 3.6), one = (/** @type {number} */ x, /** @type {number} */ q) => { this.D(x - q * 1.1, v, q * 2.2, q * 1.5, ink); this.D(x - q * 0.55, v + q * 1.4, q * 1.1, q * 1.3, face); this.D(x - q * 0.65, v + q * 2.4, q * 1.3, q * 0.7, ink); };
    if (this.is('empty')) { this.R(u, v, w, h, M('SEPIA', 1.4), { e: 0 }); this.D(u + w - 2, v + h - 2, 2, 2, M('SEPIA', 3)); return this; }
    this.R(u, v, w, h, bg, { e: 0 }); this.D(u, v + h * 0.66, w, h * 0.34, more(bg, 0.7));
    if (this.is('family')) { one(u + w * 0.24, h * 0.27); one(u + w * 0.5, h * 0.24); one(u + w * 0.78, h * 0.18); } else if (this.is('couple')) { one(u + w * 0.32, h * 0.27); one(u + w * 0.7, h * 0.25); } else if (this.is('child')) one(u + w * 0.5, h * 0.2); else one(u + w * 0.5, h * 0.3);
    if (this.is('scratched')) { const x = u + w * 0.5; for (let i = 0; i < 4; i++) this.L(x - w * 0.3, v + h * (0.35 + i * 0.11), x + w * 0.3, v + h * (0.5 + i * 0.08), M('PAPER', 4)); }
    if (this.is('cracked')) { this.L(u, v + h * 0.8, u + w * 0.5, v + h * 0.5, M('SALT', 3)); this.L(u + w * 0.5, v + h * 0.5, u + w, v + h * 0.9, M('SALT', 3)); this.L(u + w * 0.5, v + h * 0.5, u + w * 0.4, v, M('SALT', 3)); }
    return this;
  }
  /** one of the small things, standing at (u, v) @param {string} name @param {number} u @param {number} v @param {any} [o] */
  put(name, u, v, o = {}) { const K = SMALL[name]; if (!K) throw new Error(`no small thing "${name}" (have: ${Object.keys(SMALL).join(' ')})`); const s = this.s; return this.at(u, v, () => { this.s = { state: '', ...o }; K.art(this); this.s = s; }); }
}

// ---- small things ----------------------------------------------------------------------------------------------------------
// They stand on tables, shelves and sills of the big ones, and are kinds of their own. live(q, t, s): what moves. lights(s): [{ kind, u, v, ... }]
/** @type {Record<string, { size: [number, number], states?: string[], art: (g: Art) => void, live?: (q: Live, t: number, s: any) => void, lights?: (s: any) => any[], stand?: string }>} */
export const SMALL = {
  cup: { size: [5, 5], states: ['full', 'empty', 'broken', 'tipped'], art(g) {
    const m = M(g.pick('color', ['SALT', 'CREAM', 'TILE', 'PAPER']), 3, '');
    if (g.is('broken')) { g.R(-3, 0, 2.4, 1.2, m); g.R(0.4, 0, 1.6, 2, m, { e: 0.5 }); g.R(3, 0, 1, 1, m); g.D(-5, -0.4, 9, 0.6, M('SEPIA', 1.4)); return; }
    if (g.is('tipped')) { g.R(-2, 0, 4, 3, m, { round: 'y' }); g.D(-2.6, 0.3, 1, 2.4, DARK); g.D(-8, -0.5, 6, 0.9, M('SEPIA', 1.4)); return; }
    g.D(-3, 0, 6, 0.9, more(m, -0.8)); g.R(-1.8, 0.9, 3.6, 3, m, { round: 'x' }); g.D(1.8, 1.8, 1, 1.5, more(m, -0.6));
    if (!g.is('empty')) g.D(-1.4, 3.4, 2.8, 0.7, M('SEPIA', 1.6), { n: [0, -0.8] });
  }, live(q, t, s) { if (s.steam) q.steam(0, 5, t, 0.6); } },
  plate: { size: [9, 4], states: ['meal', 'empty', 'broken', 'stack'], art(g) {
    const m = M(g.pick('color', ['SALT', 'CREAM', 'PAPER']), 3);
    if (g.is('broken')) { g.P([[-5, 0], [-1, 0], [-2, 1.8]], m); g.P([[0, 0], [4, 0], [2, 1.2]], m); g.D(5, 0, 1.2, 0.8, m); return; }
    if (g.is('stack')) { for (let i = 0; i < 5; i++) g.R(-4.4 + (g.h(i) - 0.5), i * 1.1, 8.6, 1.1, more(m, i % 2 ? -0.8 : 0), { e: 0.5 }); return; }
    g.R(-4.5, 0, 9, 1.2, m, { e: 0.6 }); g.D(-3.6, 1, 7, 0.7, more(m, -0.9), { n: [0, -0.8] });
    if (!g.is('empty')) { g.R(-2.6, 1.3, 3, 1.5, M('SEPIA', 3)); g.D(0.4, 1.3, 2.2, 1, M('GRASS', 4)); g.D(-0.6, 2.2, 1.6, 0.8, M('CREAM', 4.6)); } else g.D(-1.4, 1.2, 2, 0.7, M('SEPIA', 2));
    g.D(5.6, 0, 0.9, 0.8, STEEL); g.D(5.2, 0, 3.4, 0.7, STEEL);
  } },
  bowl: { size: [8, 5], states: ['soup', 'empty'], art(g) { const m = M(g.pick('color', ['OXBLOOD', 'CREAM', 'TILE', 'SAND']), 3.6); g.P([[-3.8, 3.4], [3.8, 3.4], [2, 0], [-2, 0]], m, { round: 'x' }); g.D(-3.4, 3, 6.8, 0.9, g.is('empty') ? more(m, -1.4) : M('RUST', 3.4), { n: [0, -0.8] }); g.L(2.4, 3.6, 5, 5.8, STEEL); },
    live(q, t, s) { if (s.steam) q.steam(0, 4, t, 1); } },
  bread: { size: [12, 6], states: ['loaf', 'cut', 'mouldy'], art(g) {
    const m = M('SEPIA', 4.4), i = M('SAND', 5); g.slab(-8, 1.2, 16, 1.2, 9, M('TIMBER', 3.4, 'wood'));
    g.P([[-6, 1.2], [5, 1.2], [5.4, 3.6], [3.4, 5.4], [-4, 5.4], [-6.4, 3.8]], m, { round: 'y' }); g.L(-3, 4.8, -1.4, 5.4, M('SAND', 4)); g.L(0.4, 4.8, 2, 5.4, M('SAND', 4));
    if (g.is('cut')) { g.R(3, 1.3, 2.4, 3.6, i, { e: 0.4 }); g.P([[6, 1.2], [9.6, 1.2], [9, 2.4], [6, 2.4]], i); g.put('knife', -10, 1.2); }
    if (g.is('mouldy')) { g.D(-3, 3.4, 3, 1.5, M('PINE', 4)); g.D(1, 2.4, 2, 1, M('PINE', 3.4)); }
    g.D(7, 0.9, 1, 0.7, i); g.D(-9, 0.6, 1, 0.6, i);
  } },
  cake: { size: [12, 9], states: ['whole', 'cut', 'candles'], art(g) {
    const ic = M(g.pick('color', ['CREAM', 'PAPER', 'SALT']), 4.4), b = M('SEPIA', 3.6); g.R(-7.4, 0, 14.8, 1, CHINA, { e: 0.5 }); g.R(-5.6, 1, 11.2, 6, b, { round: 'x' }); g.D(-5.6, 3.4, 11.2, 0.9, M('OXBLOOD', 3.4)); g.R(-5.8, 5.4, 11.6, 1.8, ic, { round: 'x' }); for (let i = 0; i < 4; i++) { const u = -5 + i * 2.9 + g.h(i); g.D(u, 4.2 + (g.h(i + 9) > 0.5 ? 0.6 : 0), 1.1, 1.8, ic); } g.P([[-5.8, 7.2], [5.8, 7.2], [4.8, 8.6], [-4.8, 8.6]], more(ic, 1), { n: [0, -0.8], e: 0 }); if (!g.is('candles')) g.D(-0.6, 8.2, 1.4, 1.2, M('RED', 2));
    if (g.is('cut')) { g.P([[0.6, 1], [7, 1], [7, 9], [1.6, 9]], DARK); g.P([[0.6, 1], [2.6, 1], [2.8, 8], [1, 8]], M('SAND', 5)); g.D(0.8, 3.4, 2, 0.9, M('OXBLOOD', 3.4)); }
    if (g.is('candles')) for (let i = 0; i < 5; i++) { g.D(-4.4 + i * 2, 7.6, 0.8, 2.6, M(i % 2 ? 'OXBLOOD' : 'CLOTH', 4.4)); g.D(-4.4 + i * 2, 10.2, 0.8, 1.3, M('FLAME', 3), { emis: 110 }); }
  }, lights: (s) => (` ${s.state} `.includes(' candles ') ? [{ kind: 'glow', u: 0, v: 11, radius: 46, color: 'fire', k: 0.7, flicker: 'flame' }] : []) },
  bottle: { size: [4, 12], states: ['full', 'empty', 'fallen', 'broken'], art(g) {
    const m = M(g.pick('color', ['PINE', 'SEPIA', 'GREEN', 'BRINE']), 2.6, 'glass'), lab = M('PAPER', 3);
    if (g.is('fallen')) { g.R(-5, 0, 7.4, 3, m, { round: 'y' }); g.R(2.4, 0.9, 3.6, 1.2, m, { e: 0 }); g.D(-3, 0.3, 3, 2.2, lab); return; }
    if (g.is('broken')) { g.P([[-1.6, 0], [1.6, 0], [1.6, 3], [0.4, 4.6], [-0.4, 3], [-1.6, 5]], m); g.D(4, 0, 2, 0.8, more(m, 1)); g.D(-5, 0, 1.4, 0.8, more(m, 1)); g.D(-4, -0.5, 9, 0.6, M('OXBLOOD', 1)); return; }
    const t = 7 + Math.floor(g.h('t') * 3); g.R(-1.7, 0, 3.4, t, m, { round: 'x', t: g.is('empty') ? 0.8 : 0 }); g.R(-0.7, t, 1.5, 3.4, m, { e: 0 }); g.D(-0.7, t + 3, 1.5, 0.9, M('SAND', 3)); g.D(-1.7, 2, 3.4, 2.8, lab); g.D(-1, 3, 1.8, 0.7, M('OXBLOOD', 3)); g.D(-1.2, 1, 0.7, t - 1, more(m, 2));
  } },
  jar: { size: [6, 8], states: ['jam', 'pickles', 'empty', 'teeth', 'buttons'], art(g) {
    const w = g.is('pickles') ? 'GRASS' : g.is('empty') ? 'BRINE' : g.is('teeth') ? 'PAPER' : g.is('buttons') ? 'CREAM' : g.pick('color', ['OXBLOOD', 'RUST', 'SAND']);
    g.R(-2.6, 0, 5.2, 6, M('BRINE', 3), { round: 'x' }); g.R(-2, 0.6, 4, g.is('empty') ? 0.8 : 4.2, M(w, 3.6, 'stone'), { e: 0 }); g.D(-2, 1, 0.8, 4.4, M('BRINE', 5.4)); g.R(-2.8, 6, 5.6, 1.7, g.h('lid') > 0.5 ? BRASS : M('OXBLOOD', 3.6, 'check', { r2: 'CLOTH', t2: 5, c: 1.6 })); g.D(-1.4, 2, 3, 1.8, PAPER);
  } },
  milk: { size: [5, 11], states: ['full', 'empty'], art(g) { const e = g.is('empty'); g.R(-2, 0, 4, 7, e ? M('BRINE', 3.4) : M('CLOTH', 5.4), { round: 'x' }); g.P([[-2, 7], [2, 7], [1.1, 9], [-1.1, 9]], e ? M('BRINE', 4) : M('BRINE', 4.6)); g.R(-1.2, 9, 2.4, 1.3, TIN); if (e) g.D(-1.6, 0.4, 3, 0.8, M('CLOTH', 5)); } },
  kettle: { size: [12, 11], states: ['iron', 'enamel', 'copper', 'steaming'], art(g) {
    const m = g.is('enamel') ? M(g.pick('color', ['OXBLOOD', 'NAVY', 'CREAM']), 3.4, 'enamel') : g.is('copper') ? COPPER : g.h('m') > 0.55 ? M('NAVY', 3.2, 'enamel') : M('IRON', 2.4, 'iron');
    g.P([[3, 2.6], [7.4, 6.6], [6.2, 7], [3, 5]], more(m, -0.3)); g.P([[-4.6, 0], [4.6, 0], [5, 2.4], [3, 6], [-3, 6], [-5, 2.4]], m, { round: 'x' }); g.R(-2.4, 6, 4.8, 1, more(m, -0.6)); g.D(-0.7, 7, 1.4, 1, BRASS);
    g.L(-4, 5, -4, 9, IRON); g.L(-4, 9.6, 3.6, 9.6, IRON, 1); g.L(3.8, 5, 3.8, 9, IRON);
  }, live(q, t, s) { if (` ${s.state} `.includes(' steaming ') || s.steam) q.steam(7, 7, t, 1.3); } },
  teapot: { size: [12, 9], art(g) { const m = M(g.pick('color', ['SEPIA', 'GREEN', 'CREAM', 'NAVY']), 3); g.P([[3, 2], [7, 5.6], [6, 6], [3, 4.4]], m); g.E(0, 3.2, 4.4, 3.2, m, { round: 'x' }); g.L(-4, 4.6, -6.2, 4.4, m); g.L(-6.2, 4.2, -5.8, 2, m); g.L(-5.6, 1.8, -4, 1.6, m); g.R(-2, 6, 4, 0.9, more(m, -1)); g.D(-0.6, 6.8, 1.2, 1, m); } },
  pot: { size: [16, 10], states: ['closed', 'open', 'boiling'], art(g) {
    const m = g.h('m') > 0.5 ? M('STEEL', 4, 'metal') : M('IRON', 2.6, 'iron'); g.R(-5.5, 0, 11, 6, m, { round: 'x' }); g.D(-7.4, 4, 2, 1, RUBBER); g.D(5.5, 4, 2, 1, RUBBER);
    if (g.is('open') || g.is('boiling')) { g.D(-5, 5.4, 10, 1, M('RUST', 3), { n: [0, -0.8] }); g.L(3, 6, 6.6, 10, M('TIMBER', 4)); } else { g.R(-5.8, 6, 11.6, 1, more(m, 0.4)); g.D(-1, 7, 2, 1, RUBBER); }
  }, live(q, t, s) { if (` ${s.state} `.includes(' boiling ') || s.steam) q.steam(0, 7, t, 1.6); } },
  pan: { size: [20, 3], art(g) { g.P([[-5.4, 0], [5.4, 0], [7, 3.6], [-7, 3.6]], M('IRON', 2.2)); g.D(-7, 3, 14, 0.9, M('IRON', 4)); g.P([[-5, 3.6], [-3, 4.8], [0, 5], [1, 3.8]], M('SALT', 2)); g.D(-2.4, 4.4, 1.6, 1, M('BRONZE', 5)); g.R(1.6, 3.4, 3.4, 1.2, M('OXBLOOD', 4)); g.L(7, 2.6, 15, 4.2, M('IRON', 3), 1.5); } },
  knife: { size: [11, 2], art(g) { g.D(-5, 0, 7, 1, M('SALT', 2)); g.D(-5, 0, 7, 0.6, STEEL); g.R(2, 0, 4, 1.4, M('TIMBER', 2), { e: 0 }); } },
  tray: { size: [20, 9], states: ['tea', 'meal', 'empty'], art(g) { g.R(-10, 0, 20, 1, M('SEPIA', 3.4, 'wood')); g.D(-10.6, 0.8, 1, 1.2, M('SEPIA', 4)); g.D(9.6, 0.8, 1, 1.2, M('SEPIA', 4)); if (g.is('empty')) return; if (g.is('meal')) { g.put('plate', -3, 1, { state: 'meal' }); g.put('cup', 6, 1); return; } g.put('teapot', -3, 1); g.put('cup', 6, 1); } },
  candle: { size: [7, 11], states: ['lit', 'out', 'stump'], art(g) {
    const h = g.is('stump') ? 2.4 : 5 + g.h('h') * 2, lit = !g.is('out'); g.R(-3, 0, 6, 1, BRASS, { e: 0.6 }); g.L(3, 0.6, 4.2, 2, BRASS); g.R(-1.6, 1, 3.2, 1.2, BRASS); g.R(-1, 1.8, 2, h, M('CREAM', 5), { e: 0.5, emis: lit ? 24 : 0 }); g.D(-1.6, h * 0.5, 1, 2.2, M('CREAM', 5.4)); g.D(-0.4, h + 1.8, 0.8, 1, DARK); if (lit) { g.D(-0.8, h + 2.6, 1.6, 1.6, M('GLOW', 4), { emis: 150, e: 0 }); g.D(-0.4, h + 4, 0.8, 1.4, M('GLOW', 3), { emis: 120, e: 0 }); }
  }, live(q, t, s) { if (` ${s.state} `.includes(' out ')) { if (s.since < 3) q.steam(0, 9, t, 0.3); return; } const h = (` ${s.state} `.includes(' stump ') ? 2.4 : 5 + s.h('h') * 2) + 2.6; q.flame(0, h, 1, t); },
  lights: (s) => (` ${s.state} `.includes(' out ') ? [] : [{ kind: 'glow', u: 0, v: 11, radius: 78, color: 'fire', k: 1, flicker: 'flame' }]) },
  lantern: { size: [9, 16], states: ['lit', 'out'], art(g) {
    const lit = !g.is('out'), m = M(g.pick('color', ['OXBLOOD', 'STEEL', 'PINE']), 3, 'enamel'); g.R(-3.8, 0, 7.6, 2.6, m, { round: 'x' }); g.R(-2.4, 2.6, 4.8, 5.4, lit ? M('GLOW', 2) : M('BRINE', 2.6), { round: 'x', emis: lit ? 96 : 0 }); g.L(-3.4, 2.6, -3.4, 9, m); g.L(3.4, 2.6, 3.4, 9, m); g.R(-3, 8, 6, 1.4, m); g.R(-1.6, 9.4, 3.2, 2, m); g.L(-3.4, 9, -3.6, 12.4, IRON); g.L(-3, 13.4, 3, 13.4, IRON); g.L(3.4, 9, 3.6, 12.4, IRON);
  }, live(q, t, s) { if (!` ${s.state} `.includes(' out ')) q.flame(0, 3.4, 0.9, t); }, lights: (s) => (` ${s.state} `.includes(' out ') ? [] : [{ kind: 'glow', u: 0, v: 7, radius: 120, color: 'lamp', k: 1.25, flicker: 'flame' }]) },
  table_lamp: { size: [13, 18], states: ['on', 'off', 'broken'], art(g) {
    const on = !g.is('off') && !g.is('broken'), b = g.h('b') > 0.5, sh = M(g.pick('color', ['CREAM', 'OXBLOOD', 'GREEN', 'SAND']), 3.8, 'cloth', { c: 2 });
    if (g.is('broken')) { g.R(-8, 0, 7, 3, BRASS, { round: 'y' }); g.P([[-1, 0], [7, 0.4], [6, 6], [0.6, 4.6]], sh); g.D(8, 0, 2, 0.8, CHINA); return; }
    g.R(-3, 0, 6, 1.4, b ? BRASS : M('TIMBER', 3)); if (b) { g.R(-0.8, 1.4, 1.8, 7, BRASS, { e: 0 }); g.E(0, 4.4, 1.8, 1.4, BRASS, { round: 'x' }); } else g.E(0, 5, 3, 3.9, M(g.h('c') > 0.5 ? 'TILE' : 'CREAM', 3.4), { round: 'x' });
    g.P([[-6, 8.8], [6, 8.8], [3.8, 16], [-3.8, 16]], sh, { emis: on ? 84 : 0, t: on ? 1.3 : 0, e: 0.5 }); g.D(-5.6, 8.4, 11.2, 0.9, more(sh, on ? 2.6 : -1), { emis: on ? 104 : 0 }); g.D(2.4, 7.2, 0.7, 1.4, BRASS);
  }, lights: (s) => (/off|broken/.test(s.state) ? [] : [{ kind: 'glow', u: 0, v: 10, radius: 105, color: s.light ?? 'lamp', k: 1.2, flicker: s.flicker }, { kind: 'lamp', u: 0, v: 9, radius: 90, angle: 70, color: s.light ?? 'lamp', k: 0.5, scatter: 0.1, flicker: s.flicker }]) },
  radio: { size: [18, 13], states: ['off', 'on', 'broken'], art(g) {
    const m = M(g.pick('wood', ['SEPIA', 'TIMBER', 'OXBLOOD']), 2.8, 'wood'), on = g.is('on'), arch = g.h('a') > 0.5;
    if (arch) g.P([[-7.5, 0], [7.5, 0], [7.5, 8], [5, 11.4], [1.6, 13], [-1.6, 13], [-5, 11.4], [-7.5, 8]], m); else g.box(-9, 0, 18, 11, 9, m, { side: 0 });
    const gx = arch ? -5 : -7.6, gw = arch ? 10 : 8.4; g.R(gx, arch ? 5 : 1.8, gw, arch ? 5.4 : 7.4, M('SAND', 3, 'stripe', { c: 1, r2: 'SEPIA', t2: 2 }), { e: 0 }); if (g.is('broken')) g.P([[gx + 2, 5], [gx + 6, 4], [gx + 5, 8]], DARK);
    g.R(arch ? -4 : 2, arch ? 2 : 5.4, arch ? 8 : 6, 2.4, on ? M('GLOW', 2.6) : M('CREAM', 3), { e: 0, emis: on ? 90 : 0 }); g.D(arch ? 0.5 : 4.4, arch ? 2 : 5.4, 0.8, 2.4, M('RED', 2), { emis: on ? 60 : 0 });
    for (const u of arch ? [-5.8, 4.4] : [2, 6.4]) g.R(u, arch ? 1.2 : 1.6, 1.8, 1.8, BRASS, { round: 'x' });
  }, live(q, t, s) { if (` ${s.state} `.includes(' on ')) q.notes(9, 14, t); }, lights: (s) => (` ${s.state} `.includes(' on ') ? [{ kind: 'glow', u: 3, v: 6, radius: 30, color: 'lamp', k: 0.7 }] : []) },
  telephone: { size: [13, 10], states: ['idle', 'ringing', 'offhook', 'dead'], art(g) {
    const m = M(g.pick('color', ['IRON', 'OXBLOOD', 'CREAM']), g.h('q') > 0.5 ? 1.8 : 2.4), off = g.is('offhook');
    g.P([[-5.4, 0], [5.4, 0], [3.4, 5.4], [-3.4, 5.4]], m, { round: 'x' }); g.E(0, 2.8, 2.6, 2.3, M('PAPER', 3)); g.E(0, 2.8, 1, 0.9, more(m, 0.4)); g.D(-3.6, 5.4, 1.4, 1.2, m); g.D(2.2, 5.4, 1.4, 1.2, m);
    if (off) { g.R(7, 0, 8, 1.5, m, { e: 0.6 }); g.R(6.4, -0.2, 2.4, 2.2, m); g.R(13.4, -0.2, 2.4, 2.2, m); g.L(5, 1, 7, 0.6, m); } else { g.R(-5.4, 6.6, 10.8, 1.6, more(m, 0.6)); g.R(-6.4, 5.4, 2.8, 2.6, m); g.R(3.6, 5.4, 2.8, 2.6, m); g.D(-3, 7.6, 5, 0.7, more(m, 2)); }
    g.L(-5, 0.6, -8, 0, m);
  }, live(q, t, s) { if (` ${s.state} `.includes(' ringing ') && t % 3 < 1.6 && Math.floor(t * 12) % 2) { q.r(-6, 8.6, 12, 1, 'IRON', 3); q.r(-9, 10, 1, 2, 'SALT', 3, 70); q.r(8, 10, 1, 2, 'SALT', 3, 70); } } },
  alarm_clock: { size: [8, 9], states: ['', 'ringing', 'stopped', 'broken'], art(g) { const m = g.h('m') > 0.5 ? BRASS : M('STEEL', 4, 'metal'); g.D(-2.8, 0, 1, 1.4, m); g.D(1.8, 0, 1, 1.4, m); g.E(0, 4, 3.6, 3.6, m, { round: 'x' }); g.E(0, 4, 2.6, 2.6, g.is('broken') ? M('PAPER', 1) : PAPER); g.hands(0, 4, 2.3, g.s.time); g.E(-2, 8, 1.3, 1, m); g.E(2, 8, 1.3, 1, m); g.D(-0.3, 7.6, 0.8, 1.6, IRON); if (g.is('broken')) { g.L(-1.6, 5.6, 1, 2.6, DARK); } },
    live(q, t, s) { if (` ${s.state} `.includes(' ringing ') && Math.floor(t * 14) % 2) { q.r(-4.6, 8.4, 1, 1, 'SALT', 3, 60); q.r(4, 8.4, 1, 1, 'SALT', 3, 60); q.r(-1, 9.4, 2, 1, 'STEEL', 5); } } },
  photo_frame: { size: [9, 11], states: ['person', 'family', 'child', 'couple', 'empty', 'face_down', 'cracked', 'scratched'], art(g) {
    if (g.is('face_down')) { g.R(-5, 0, 10, 1.2, M('TIMBER', 2.6, 'wood')); return; }
    const m = g.h('m') > 0.5 ? BRASS : M('TIMBER', 2.6, 'wood'), w = g.h('w') > 0.6 ? 10 : 7.6, h = w > 8 ? 7.6 : 10; g.R(-w / 2, 0, w, h, m); g.portrait(-w / 2 + 1.2, 1.2, w - 2.4, h - 2.4); g.L(w / 2, 0.5, w / 2 + 2, 0.5, more(m, -1));
  } },
  music_box: { size: [10, 9], states: ['open', 'closed'], art(g) { const m = M(g.pick('wood', ['OXBLOOD', 'SEPIA', 'NAVY']), 3, 'wood'); g.R(-4.5, 0, 9, 4, m); g.D(-4.5, 2.8, 9, 0.7, BRASS); g.D(-0.6, 1.4, 1.4, 1.4, BRASS); g.L(4.6, 1.6, 6.6, 1.6, STEEL); g.L(6.6, 1.6, 6.6, 3.2, STEEL); if (g.is('closed')) { g.R(-4.8, 4, 9.6, 1.3, more(m, 0.6)); return; } g.P([[-4.5, 4], [4.5, 4], [5, 9], [-4, 9]], more(m, -1)); g.R(-3, 5, 6, 3.2, M('BRINE', 4, 'glass'), { e: 0 }); },
    live(q, t, s) { if (` ${s.state} `.includes(' closed ')) return; const a = Math.floor(t * 4) % 4, w = [2, 1, 2, 1][a]; q.r(-0.5, 4, 1, 1, 'PAPER', 3); q.r(-w / 2, 5, w, 1.4, 'OXBLOOD', 4); q.r(a === 1 ? 0 : -0.5, 6.4, 1, 1.4, 'PAPER', 4); if (s.play !== false) q.notes(6, 9, t); } },
  typewriter: { size: [19, 13], states: ['paper', 'empty'], art(g) { const m = M(g.pick('color', ['IRON', 'PINE', 'OXBLOOD']), 2.4); if (!g.is('empty')) { g.R(-5, 8, 10, 7, M('PAPER', 3.6, 'paper'), { e: 0.3 }); } g.R(-9.5, 7, 19, 2.6, more(m, -0.4), { round: 'y' }); g.D(-11, 7.6, 1.6, 1.4, BRASS); g.D(9.4, 7.6, 1.6, 1.4, BRASS); g.P([[-8, 2], [8, 2], [6.6, 7], [-6.6, 7]], m); g.P([[-8.6, 0], [8.6, 0], [8, 3.6], [-8, 3.6]], more(m, -0.4)); for (let j = 0; j < 2; j++) for (let i = 0; i < 7; i++) g.D(-6.8 + i * 2 + j * 0.6, 0.8 + j * 1.5, 1, 0.8, CHINA, { n: [0, -0.7] }); g.D(-3, 5, 6, 0.9, BRASS); } },
  tape_recorder: { size: [20, 12], states: ['stopped', 'playing', 'spilled'], art(g) {
    const m = M(g.pick('color', ['STEEL', 'TILE', 'SAND']), 3.2, 'leather'); g.R(-10, 0, 20, 4.2, m); g.P([[-10, 4.2], [10, 4.2], [9, 11], [-9, 11]], M('STEEL', 4.2, 'metal'), { n: [0, -0.5] });
    for (const u of [-4.8, 4.8]) { g.E(u, 7.8, 3.6, 2.8, M('SEPIA', u < 0 ? 2.4 : 1.6)); g.E(u, 7.8, 1.5, 1.2, CHINA); } g.D(-2, 4.8, 4, 1, IRON); for (let i = 0; i < 4; i++) g.D(-8 + i * 2.2, 1.6, 1.4, 1.2, i === 2 ? M('RED', 2) : CHINA); g.E(6, 2.2, 1.5, 1.4, BRASS); g.D(1.6, 1.4, 2.2, 1.6, M('GLOW', 2));
    if (g.is('spilled')) { let u = 7, v = 7; for (let i = 0; i < 7; i++) { const a = u + 2.6 + g.h(i) * 2, b = Math.max(0, v - 1.6 + (g.h(i + 9) - 0.4) * 3); g.L(u, v, a, b, M('SEPIA', 2)); u = a; v = b; } }
  }, live(q, t, s) { if (!` ${s.state} `.includes(' playing ')) return; for (const u of [-4.8, 4.8]) { const a = Math.floor(t * 6) % 6, c = [[1, 0], [0.5, 0.8], [-0.5, 0.8], [-1, 0], [-0.5, -0.8], [0.5, -0.8]][a]; q.r(u - 0.5 + c[0] * 2.3, 7.3 + c[1] * 1.7, 1, 1, 'SALT', 3); q.r(u - 0.5 - c[0] * 2.3, 7.3 - c[1] * 1.7, 1, 1, 'SALT', 3); } q.r(8.4, 1.6, 1, 1, 'RED', 3, 120); } },
  record_player: { size: [20, 27], states: ['stopped', 'playing'], art(g) {
    const m = M(g.pick('wood', ['SEPIA', 'OXBLOOD', 'TIMBER']), 2.8, 'wood'), h = g.h('h') > 0.5 ? BRASS : M('OXBLOOD', 3, 'metal'); g.box(-8, 0, 16, 6, 12, m, { side: 0 }); g.D(-5, 2.6, 2, 1, BRASS); g.L(8, 3, 10.6, 3, IRON); g.L(10.6, 3, 10.6, 5, IRON);
    g.R(-7, 6.6, 12, 1, M('IRON', 1.6), { e: 0.6 }); g.L(4.6, 8, 6, 12, h, 1.2); g.L(6, 12, 4, 15, h, 1.6); g.P([[3, 13.6], [6, 15], [5, 25], [1, 28], [-9, 24], [-10, 19]], h); g.P([[-9.4, 20], [-7, 24.4], [0.8, 26.6], [2, 22], [-3, 18.6]], more(h, -1.8), { e: 0.3 }); g.L(4, 9.6, 0, 8, STEEL);
  }, live(q, t, s) { if (!` ${s.state} `.includes(' playing ')) return; const a = Math.floor(t * 8) % 8, u = -1 + Math.round(Math.cos((a / 8) * 6.283) * 5); q.r(u, 7, 2, 1, 'IRON', 5); q.notes(-10, 27, t); } },
  vase: { size: [10, 18], states: ['flowers', 'dead', 'empty', 'broken'], art(g) {
    const m = M(g.pick('color', ['TILE', 'CREAM', 'AQUA', 'OXBLOOD']), 3.4); if (g.is('broken')) { g.P([[-5, 0], [-1, 0], [-2, 4], [-4.6, 2.4]], m); g.P([[1, 0], [5, 0], [4, 2.4]], m); g.D(-7, -0.5, 14, 0.7, M('BRINE', 2)); for (let i = 0; i < 3; i++) g.L(-4 + i * 4, 1 + i * 0.5, 3 + i * 3, 0.6, M('GRASS', 3)); return; }
    if (!g.is('empty')) { const d = g.is('dead'), c = d ? 'SEPIA' : g.pick('flower', ['OXBLOOD', 'SAND', 'CLOTH']); for (let i = 0; i < 6; i++) { const u = -6 + i * 2.5 + g.h(i) * 1.6, v = 12 + g.h(i + 20) * 6 - (d ? 3 : 0) - Math.abs(u) * 0.3; g.L(u * 0.2, 8, u, v, M(d ? 'SOIL' : 'GRASS', 3)); if (d) g.D(u, v - 1.6, 1.4, 1.8, M(c, 2.6)); else { g.R(u - 1.2, v, 2.6, 2.2, M(c, 4.2), { e: 0.7 }); g.D(u - 0.2, v + 0.7, 0.9, 0.8, M('SAND', 5)); } } g.D(-4, 9.6, 2.4, 1.4, M('GRASS', 2.6)); g.D(2, 10, 2.4, 1.4, M('GRASS', 3.4)); }
    g.P([[-1.8, 0], [1.8, 0], [3.2, 4], [1.5, 7.4], [2, 8.6], [-2, 8.6], [-1.5, 7.4], [-3.2, 4]], m, { round: 'x' }); if (g.is('dead')) { g.D(4, 0, 1.4, 0.7, M('SEPIA', 3)); g.D(-6, 0, 1.4, 0.7, M('SEPIA', 2.4)); }
  } },
  teddy: { size: [10, 13], states: ['', 'torn', 'lying'], art(g) {
    const m = M(g.pick('color', ['SAND', 'SEPIA', 'COPPER']), 3.2, 'fur'); if (g.is('lying')) { g.E(-1, 2.2, 3.8, 2.4, m); g.E(4.4, 2.4, 2.5, 2.4, more(m, 0.3)); g.E(-5, 1.2, 1.9, 1.2, m); g.D(5.4, 2.6, 0.9, 0.9, DARK); return; }
    g.E(-3.6, 1.5, 2, 1.5, m); g.E(3.6, 1.5, 2, 1.5, m); g.E(0, 4, 3.4, 3.4, m); g.E(0, 3.8, 1.9, 2.1, more(m, 1)); g.E(-3.5, 5, 1.2, 2.1, more(m, -0.6)); if (!g.is('torn')) g.E(3.5, 5, 1.2, 2.1, more(m, -0.6)); else { g.D(2.8, 5, 1.4, 1.2, M('CLOTH', 5)); g.R(5, 0, 3, 1.6, m); }
    g.E(-2.5, 11.4, 1.3, 1.3, m); g.E(2.5, 11.4, 1.3, 1.3, m); g.E(0, 9.3, 3.1, 2.8, more(m, 0.3)); g.D(-1, 7.6, 2.2, 1.4, more(m, 1.5)); g.D(-0.4, 8.4, 1, 0.8, DARK); g.D(-1.8, 9.6, 0.9, 1, DARK); if (!g.is('torn')) g.D(1.2, 9.6, 0.9, 1, DARK); else g.L(1.2, 10, 1.6, 8.4, DARK); if (g.h('bow') > 0.4) { g.D(-1.8, 6.4, 3.8, 0.9, M('OXBLOOD', 4)); }
  } },
  doll: { size: [9, 14], states: ['', 'broken', 'lying'], art(g) {
    const d = M(g.pick('color', ['OXBLOOD', 'NAVY', 'CREAM']), 3.6, 'cloth', { c: 2 }), sk = M('SKIN', 4), ha = M(g.h('ha') > 0.5 ? 'SAND' : 'HAIR', 2.4); if (g.is('lying')) { g.P([[-6, 0], [1, 0.4], [1, 3], [-6, 4.4]], d); g.E(3.2, 1.8, 2, 1.8, sk); g.D(3, 2.6, 2.6, 1.2, ha); g.D(-8.4, 0.4, 2.4, 1, sk); return; }
    g.D(-3.4, 0, 1.4, 1.2, DARK); g.D(1.6, 0, 1.4, 1.2, DARK); g.P([[-4.4, 1], [4.4, 1], [1.5, 7.2], [-1.5, 7.2]], d); g.D(-3.6, 3.6, 1.2, 3, sk); if (!g.is('broken')) g.D(2.6, 3.6, 1.2, 3, sk); g.E(0, 10, 2.6, 2.7, ha); g.D(-2.8, 7, 1.2, 3, ha); g.D(1.8, 7, 1.2, 3, ha); g.E(0, 9.5, 1.9, 2, sk); g.D(-1.2, 9.6, 0.8, 0.9, DARK); if (!g.is('broken')) g.D(0.7, 9.6, 0.8, 0.9, DARK); else { g.D(0.4, 9.2, 1.4, 1.6, M('INK', 0)); g.L(0.4, 11, 2, 8, M('SKIN', 1)); }
  } },
  toy_train: { size: [28, 8], states: ['', 'derailed'], art(g) {
    const c = ['OXBLOOD', 'NAVY', 'PINE', 'SAND']; g.D(-15, 0, 30, 0.8, M('STEEL', 2.6)); for (let i = 0; i < 9; i++) g.D(-14.6 + i * 3.4, -0.5, 1.2, 0.8, M('TIMBER', 2.4));
    g.R(6, 1.8, 6.6, 3, M(c[0], 3.6, 'metal'), { round: 'y' }); g.R(4, 1.8, 3.2, 5, M(c[0], 3)); g.D(4.8, 4.4, 1.6, 1.4, DARK); g.R(10.4, 4.6, 1.5, 2, IRON); g.D(12.6, 1.4, 1.2, 1.4, M('SAND', 4)); for (const u of [4.4, 7.4, 10.4]) g.E(u + 1, 1.6, 1.1, 1.1, IRON);
    for (let i = 0; i < 2; i++) { const u = -4 - i * 8.4, dr = g.is('derailed') && i === 1 ? -0.6 : 0; g.R(u - 1, 2 + dr, 6.6, i ? 2.6 : 3.6, M(c[1 + i], 3.4)); if (!i) g.D(u, 3.4, 1.4, 1.2, M('GLOW', 2)); else g.P([[u - 0.6, 4.6 + dr], [u + 2, 6 + dr], [u + 5, 4.6 + dr]], M('SOIL', 3, 'stone')); g.E(u + 0.6, 1.6, 1, 1, IRON); g.E(u + 4, 1.6, 1, 1, IRON); g.D(u + 5.6, 2.4, 2, 0.7, IRON); }
  } },
  toy_blocks: { size: [17, 13], states: ['tower', 'scattered'], art(g) {
    const c = ['OXBLOOD', 'NAVY', 'SAND', 'PINE', 'CREAM'], b = (/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ i, l = '') => { const m = M(c[i % 5], 3.6); g.R(u, v, 4, 4, m, { e: 1.2 }); if (l && g.k > 0.85) g.D(u + 1.2, v + 1.2, 1.6, 1.6, M('PAPER', 4)); };
    if (g.is('scattered')) { b(-9, 0, 0, 'a'); b(-3, 0, 1); b(-1, 3.6, 2, 'b'); b(5, 0, 3, 'c'); g.P([[10, 1.6], [13, 0], [15, 2.6], [12, 4.4]], M('SAND', 3.6)); return; } b(-6.4, 0, 0, 'a'); b(-2, 0, 1, 'b'); b(2.6, 0, 3); b(-4.4, 4, 2, 'c'); b(0.4, 4, 4); b(-1.6, 8, 0, 'd'); g.P([[-2, 12], [2.8, 12], [0.4, 14.6]], M('OXBLOOD', 3.4)); g.P([[8, 1.4], [11, 0], [13, 2.6], [10, 4]], M('NAVY', 3.6));
  } },
  birdcage: { size: [15, 24], states: ['bird', 'empty', 'open', 'covered'], art(g) {
    const m = BRASS; if (g.is('covered')) { g.P([[-7, 0], [7, 0], [6.6, 14], [3, 20], [-3, 20], [-6.6, 14]], M(g.pick('color', ['NAVY', 'OXBLOOD', 'PINE']), 2.6, 'cloth', { c: 3 })); g.L(0, 20, 0, 22, m); return; }
    g.R(-7, 0, 14, 2, m); g.D(-6, 2, 12, 0.8, M('SAND', 4)); for (let i = 0; i <= 6; i++) { const u = -6.4 + i * 2.13; if (g.is('open') && i > 2 && i < 5) { g.L(u, 11, u, 14, m); continue; } g.L(u, 2, u, 14, m); g.L(u, 14, u * 0.35, 19.4, m); } g.D(-7, 8, 14, 0.7, m); g.D(-6.6, 14, 13.2, 0.7, m); g.R(-1.6, 19.4, 3.4, 1, m); g.L(0, 20, 0, 23, m); g.D(-3, 6, 6, 0.8, M('TIMBER', 4)); if (g.is('open')) { g.L(6.6, 3, 10.6, 3.6, m); g.L(6.6, 10, 10.6, 10.6, m); g.L(8.6, 3, 8.6, 10, m); g.L(10.6, 3.6, 10.6, 10.4, m); g.D(8, 0, 2.4, 0.9, M('SAND', 5)); }
  }, live(q, t, s) { if (s.state && !/bird/.test(s.state)) return; const hop = Math.floor(t / 2.2 + s.h('b') * 3) % 3, u = [-2, 0, 1][hop], up = (t * 1.0) % 2.2 < 0.14 ? 1 : 0; q.r(u - 1, 7 + up, 3, 2.4, 'SAND', 5); q.r(u + 1, 8.8 + up, 1.8, 1.6, 'SAND', 5); q.r(u + 2.8, 9 + up, 0.9, 0.9, 'RUST', 4); q.r(u - 2.4, 6 + up, 1.6, 1, 'SAND', 3); } },
  scales: { size: [18, 14], states: ['', 'tipped'], art(g) { const t = g.is('tipped') ? 1.8 : 0; g.R(-7, 0, 14, 2, M('IRON', 2.4)); g.R(-1, 2, 2, 8, BRASS, { round: 'x' }); g.L(-7, 10 - t, 7, 10 + t, BRASS, 1); g.P([[-10, 8.4 - t], [-4, 8.4 - t], [-5, 7 - t], [-9, 7 - t]], BRASS); g.P([[4, 8.4 + t], [10, 8.4 + t], [9, 7 + t], [5, 7 + t]], BRASS); g.R(-8.4, 8.4 - t, 3, 2.6, M('IRON', 2)); g.D(-7.4, 11 - t, 1, 0.8, IRON); g.P([[5, 8.4 + t], [9, 8.4 + t], [8, 10.4 + t], [6, 10.8 + t]], M('SAND', 4)); g.E(0, 10.6, 1.4, 1.4, CHINA); } },
  hand_bell: { size: [6, 9], art(g) { g.P([[-2.6, 0], [2.6, 0], [1.4, 3.8], [-1.4, 3.8]], BRASS, { round: 'x' }); g.R(-0.6, 3.8, 1.3, 3.6, M('TIMBER', 2.4)); } },
  thermos: { size: [5, 12], art(g) { g.R(-1.9, 0, 3.8, 8.4, M(g.pick('color', ['GREEN', 'OXBLOOD', 'NAVY']), 3.2, 'metal'), { round: 'x' }); g.D(-1.9, 5, 3.8, 0.8, STEEL); g.R(-1.6, 8.4, 3.2, 2.8, M('SALT', 2), { round: 'x' }); } },
  lunchbox: { size: [12, 9], states: ['closed', 'open'], art(g) { const m = M(g.pick('color', ['NAVY', 'OXBLOOD', 'STEEL', 'PINE']), 3.2, 'enamel'); g.R(-5.5, 0, 11, 5, m); if (g.is('open')) { g.P([[-5.5, 5], [5.5, 5], [6, 10], [-5, 10]], more(m, -1)); g.D(-4.4, 4.4, 4, 1.4, M('SAND', 5)); g.E(2.4, 5.4, 1.5, 1.5, M('OXBLOOD', 4)); } else { g.P([[-5.5, 5], [5.5, 5], [4, 7.4], [-4, 7.4]], m); g.L(-2, 8.4, 2, 8.4, IRON); g.D(-2.6, 7.4, 0.8, 1, IRON); g.D(1.8, 7.4, 0.8, 1, IRON); } g.D(-3.4, 3.8, 1.2, 1.4, STEEL); g.D(2.2, 3.8, 1.2, 1.4, STEEL); } },
  medicine: { size: [13, 9], states: ['', 'spilled'], art(g) { g.R(-5, 0, 3, 5.4, M('SEPIA', 3, 'glass'), { round: 'x' }); g.D(-5, 1.4, 3, 2, PAPER); g.R(-4.8, 5.4, 2.6, 1.4, CHINA); if (g.is('spilled')) { g.R(0, 0, 5, 2.6, M('SEPIA', 3.4, 'glass'), { round: 'y' }); for (let i = 0; i < 5; i++) g.D(6 + i * 1.8, (i % 2) * 0.7, 1, 0.8, CHINA); } else { g.R(-0.6, 0, 2.6, 4, M('BRINE', 3, 'glass'), { round: 'x' }); g.D(-0.4, 4, 2.2, 1, DARK); g.L(4, 0.5, 8, 1, STEEL); g.D(3.4, 0, 2, 1, STEEL); } } },
  book: { size: [11, 4], states: ['closed', 'open', 'stack', 'burnt'], art(g) {
    const c = g.pick('color', ['OXBLOOD', 'NAVY', 'PINE', 'TIMBER']); if (g.is('open')) { g.P([[-8, 0], [0, 0.6], [8, 0], [7.4, 1.4], [0.4, 2.2], [-7.4, 1.4]], PAPER, { n: [0, -0.7] }); g.D(-8.4, -0.2, 16.8, 0.6, M(c, 3)); g.D(-0.2, 0.4, 0.7, 1.8, M('PAPER', 1)); g.D(-6, 1.2, 4.4, 0.6, M('PAPER', 1.6)); g.D(1.8, 1.2, 4, 0.6, M('PAPER', 1.6)); return; }
    const n = g.is('stack') ? 4 : 1; for (let i = 0; i < n; i++) { const w = 10 - i * 0.7 - g.h(i) * 1.6, u = -w / 2 + (g.h(i + 5) - 0.5) * 2.4, h = n < 2 ? 3 : i % 2 ? 1.6 : 2.3, v = i * 2; g.R(u, v, w, h, M(g.is('burnt') ? 'INK' : ['OXBLOOD', 'NAVY', 'PINE', 'SEPIA', 'CREAM'][(i + Math.floor(g.h('c') * 5)) % 5], 3), { e: 0.6 }); g.D(u + 0.9, v + 0.6, w - 0.9, h > 2 ? 1 : 0.6, M('PAPER', g.is('burnt') ? 0 : 3)); }
  } },
  letter: { size: [11, 2], states: ['open', 'sealed', 'pile', 'standing', 'torn'], art(g) {
    if (g.is('standing')) { g.R(-4.4, 0, 8.8, 6, M('PAPER', 3.6)); g.D(-2.4, 2, 5, 0.7, M('PAPER', 1)); g.D(-1.4, 3.2, 3.6, 0.7, M('PAPER', 1)); g.D(2.6, 4.2, 1.2, 1.2, M('RED', 2)); return; }
    if (g.is('pile')) { for (let i = 0; i < 5; i++) g.P([[-6 + g.h(i) * 3, i * 0.6], [3 + g.h(i + 3) * 4, i * 0.6], [4 + g.h(i + 3) * 4, 1 + i * 0.6], [-5 + g.h(i) * 3, 1 + i * 0.6]], M('PAPER', 2.6 + (i % 3) * 0.7)); g.D(-1, 3.2, 2, 0.7, M('RED', 2)); return; }
    if (g.is('torn')) { g.P([[-7, 0], [-1, 0], [-2, 1.4], [-6.4, 1.4]], PAPER); g.P([[1, 0], [6, 0], [7, 1.2], [1.6, 1.4]], PAPER); return; }
    g.P([[-5.5, 0], [5, 0], [6, 1.8], [-4.4, 1.8]], M('PAPER', 3.6), { n: [0, -0.8], e: 0 }); if (g.is('sealed')) { g.D(-0.2, 0.7, 1.4, 1, M('RED', 2)); g.L(-4.4, 1.8, 0.4, 0.8, M('PAPER', 2)); g.L(6, 1.8, 0.8, 0.8, M('PAPER', 2)); } else { g.D(-3, 1.1, 6, 0.5, M('PAPER', 1.4)); g.D(-3.4, 0.5, 5, 0.5, M('PAPER', 1.4)); }
  } },
  newspaper: { size: [14, 3], states: ['folded', 'open', 'pile'], art(g) { const n = g.is('pile') ? 6 : 1; for (let i = 0; i < n; i++) { const u = (g.h(i) - 0.5) * (n > 1 ? 2.4 : 0); g.R(-6.5 + u, i * 1.3, 13, 1.5, M('PAPER', 2.4 + (i % 2) * 0.8), { e: 0.6 }); } g.P([[-6.5, n * 1.3], [6.5, n * 1.3], [7.4, n * 1.3 + 2.2], [-5.6, n * 1.3 + 2.2]], M('PAPER', 3.2), { n: [0, -0.8], e: 0 }); g.D(-4.6, n * 1.3 + 1.3, 9, 0.8, M('PAPER', 0)); g.D(-5, n * 1.3 + 0.4, 4, 0.7, M('PAPER', 1)); g.D(0.4, n * 1.3 + 0.2, 4.4, 1, M('PAPER', 1)); if (n > 1) g.D(-0.5, 0, 1, n * 1.3, M('TARP', 2)); } },
  hat: { size: [12, 6], art(g) { const m = M(g.pick('color', ['SEPIA', 'SLATE', 'IRON', 'PINE']), 2.8); g.P([[-7.4, 0.8], [-5, 0], [5, 0], [7.4, 0.9], [5, 1.8], [-5, 1.8]], m, { n: [0, -0.5] }); g.P([[-4.4, 1.4], [4.4, 1.4], [3.8, 6.4], [0.8, 5.6], [-3.2, 6.8]], m, { round: 'x' }); g.D(-4.4, 1.5, 8.8, 1.2, more(m, -1.8)); g.L(-1, 6, 1.4, 5, more(m, -1.2)); } },
  camera: { size: [9, 7], art(g) { g.R(-4, 0, 8, 5, M('IRON', 1.8, 'leather')); g.D(-4, 4, 8, 1, STEEL); g.R(-1.4, 5, 3, 1.5, STEEL); g.E(0, 2.2, 1.9, 1.9, STEEL); g.E(0, 2.2, 1.1, 1.1, M('BRINE', 1)); g.L(-4, 3.6, -6.6, 0, M('SEPIA', 2)); } },
  fan: { size: [13, 17], states: ['off', 'on'], art(g) { const m = M(g.pick('color', ['IRON', 'PINE', 'CREAM']), 3); g.P([[-4, 0], [4, 0], [2.4, 2], [-2.4, 2]], m); g.R(-0.8, 2, 1.6, 4, m); g.E(0, 10.6, 6, 6, BRASS); g.E(0, 10.6, 5, 5, M('INK', 2)); if (!g.is('on')) { g.P([[0, 10.6], [-4, 13], [-1.4, 15]], BRASS); g.P([[0, 10.6], [4.4, 12], [3.4, 8.4]], BRASS); g.P([[0, 10.6], [-3.4, 7], [0, 6.2]], BRASS); } g.L(-5.6, 10.6, 5.6, 10.6, BRASS); g.L(0, 5, 0, 16, BRASS); g.D(-1, 9.6, 2, 2, BRASS); },
    live(q, t, s) { if (!` ${s.state} `.includes(' on ')) return; const a = Math.floor(t * 15) % 3; const p = [[-3, 1, 3, 2], [0, 2, 2, 2], [1, -3, 2, 3]]; for (let i = 0; i < 3; i++) { const [u, v, w, h] = p[(i + a) % 3]; q.r(u + (i - 1), 10 + v, w, h, 'BRONZE', i === a ? 4 : 3); } } },
  till: { size: [19, 22], states: ['closed', 'open', 'empty'], art(g) {
    const m = M(g.pick('color', ['BRONZE', 'IRON', 'SEPIA']), 2.6, 'metal'), op = g.is('open') || g.is('empty'); g.R(-9.5, 0, 19, 4.4, M('TIMBER', 2.6, 'wood')); if (op) { g.R(-9, -1.4, 18, 3.4, M('TIMBER', 3.6, 'wood')); g.D(-8, 2, 16, 1.6, DARK); if (!g.is('empty')) { g.D(-6.4, 2, 3, 0.9, M('GRASS', 4)); g.D(-1, 2, 2.6, 0.8, BRASS); g.D(3, 2, 3, 0.9, M('GRASS', 4)); } } else g.D(-1, 2, 2, 1, BRASS);
    g.P([[-8.6, 4.4], [8.6, 4.4], [7.6, 10], [6, 15], [-6, 15], [-7.6, 10]], m); g.R(-7, 15, 14, 5, m); g.R(-5.4, 16, 10.8, 2.8, M('PAPER', 3), { e: 0 }); for (const [u, w] of [[-4, 1], [-2, 2.2], [1, 2.2]]) g.D(u, 16.6, w, 1.7, M('PAPER', 0)); for (let j = 0; j < 3; j++) for (let i = 0; i < 5; i++) g.D(-5.6 + i * 2.5 - j * 0.2, 6 + j * 2.6, 1.5, 1.4, i === 4 ? M('RED', 2) : CHINA, { n: [0, -0.7] }); g.L(8.6, 8, 11, 10, STEEL); g.D(10.4, 10, 1.6, 1.8, M('TIMBER', 2));
  } },
  basket: { size: [16, 14], states: ['empty', 'laundry', 'apples', 'eggs', 'wood'], art(g) { const m = M(g.pick('wood', ['SAND', 'SEPIA']), 3, 'wicker'); if (g.is('laundry')) g.P([[-7, 7], [-4, 11], [0, 9.4], [4, 11.6], [7, 7]], WHITE); if (g.is('apples')) for (let i = 0; i < 6; i++) g.E(-5 + i * 2, 7.6 + (i % 2), 1.5, 1.5, M(i % 3 ? 'OXBLOOD' : 'GRASS', 4)); if (g.is('eggs')) for (let i = 0; i < 5; i++) g.E(-4.6 + i * 2.2, 7.4, 1.3, 1.3, M('PAPER', 3)); if (g.is('wood')) for (let i = 0; i < 4; i++) g.L(-5 + i * 3, 5, -3 + i * 3.4, 12 + (i % 2), M('TIMBER', 3), 1.8); g.P([[-6, 0], [6, 0], [7.6, 7], [-7.6, 7]], m); g.R(-8, 6.4, 16, 1.4, more(m, 0.6, { x: 'wicker' })); if (!g.is('laundry') && !g.is('wood')) { g.L(-7, 7.6, -3.4, 12.4, m); g.L(-3.4, 12.6, 3.4, 12.6, m); g.L(7, 7.6, 3.4, 12.4, m); } } },
  bucket: { size: [12, 15], states: ['empty', 'water', 'catching', 'tipped'], art(g) { const m = g.h('m') > 0.4 ? M('STEEL', 3.2, 'metal') : M(g.pick('color', ['OXBLOOD', 'NAVY']), 3, 'enamel'); if (g.is('tipped')) { g.P([[-5, 0], [5, 1], [5, 9], [-5, 10]], m, { round: 'y' }); g.E(5, 5, 2, 4.4, DARK); g.D(6, -0.6, 14, 0.8, M('BRINE', 3)); return; } g.P([[-4, 0], [4, 0], [5.4, 9.4], [-5.4, 9.4]], m, { round: 'x' }); g.R(-5.7, 9, 11.4, 1, more(m, 0.8)); g.D(-4.6, 9.4, 9.2, 0.8, g.is('empty') ? DARK : M('BRINE', 3.6), { n: [0, -0.8] }); g.L(-5.4, 9.4, -6.4, 4, IRON); g.L(-6.4, 3.6, -2, 2, IRON); },
    live(q, t, s) { if (!/catching/.test(s.state ?? '')) return; const c = t % 1.9; if (c < 0.5) { const v = 90 * (1 - (c / 0.5) ** 2); if (v > 10) q.r(0, v, 1, 2, 'RAIN', 3, 40); } else if (c < 0.66) { q.r(-2, 10.6, 1, 1, 'RAIN', 3, 40); q.r(2, 11, 1, 1, 'RAIN', 3, 40); } } },
  boots: { size: [13, 11], states: ['', 'muddy', 'one'], art(g) { const m = M(g.pick('color', ['SEPIA', 'IRON', 'TIMBER']), 2.2, 'leather'); for (const u of g.is('one') ? [0] : [-4.4, 2]) { g.P([[u - 1.6, 1], [u + 2, 1], [u + 1.8, 9], [u - 1.8, 9.4]], m); g.P([[u - 1.6, 0.6], [u + 5, 0.6], [u + 5, 2.4], [u + 2, 4], [u - 1.6, 4]], m); g.D(u - 1.8, 0, 7, 0.8, RUBBER); g.L(u + 1, 4, u + 1, 7, M('SAND', 3)); if (g.is('muddy')) g.D(u, 0.6, 4.4, 1.2, M('SOIL', 4)); } if (g.is('muddy')) g.D(-7, -0.6, 17, 0.6, M('SOIL', 2)); } },
  broom: { size: [10, 44], states: ['broom', 'mop'], art(g) { g.L(3, 8, -3, 46, M('SAND', 3), 1); if (g.is('mop')) { for (let i = 0; i < 6; i++) g.L(3, 8, -1 + i * 1.8, 0.4, M('CLOTH', 4 - (i % 2))); } else { g.P([[0, 0], [7.4, 0], [5, 8], [2.4, 8]], M('SAND', 3.6, 'stripe', { c: 1, t2: 2.4 })); g.D(2.2, 5.6, 3.2, 0.9, M('OXBLOOD', 3)); } } },
  birthday_cards: { size: [14, 7], art(g) { for (let i = 0; i < 3; i++) { const u = -6 + i * 4.4; g.P([[u, 0], [u + 3.4, 0], [u + 4, 5.4 + i % 2], [u + 0.6, 5 + i % 2]], M(['CREAM', 'AQUA', 'PAPER'][i], 4)); g.D(u + 1.2, 2, 1.4, 1.6, M('OXBLOOD', 3.4)); } } },
};

// ---- the big things --------------------------------------------------------------------------------------------------------
const WOODS = ['TIMBER', 'SEPIA', 'SOIL', 'BARK'].filter((n) => R_[n]), CLOTHS = ['OXBLOOD', 'PINE', 'NAVY', 'SAND', 'CREAM', 'TILE'];
const wood = (/** @type {Art} */ g, t = 3, c = 99) => M(g.pick('wood', WOODS), t - 0.35, 'wood', { c });
const upright = (/** @type {Mat} */ m) => ({ ...m, x: 'woodY' });
/** what a mattress and its bedding look like from the side @param {Art} g @param {number} a @param {number} b @param {number} v where the mattress lies @param {number} d */
function bedding(g, a, b, v, d) {
  const q = M(g.pick('color', CLOTHS), 3.4, g.pick('pattern', ['lay', 'patch', 'stripe', 'plaid']), { c: 5, r2: 'CLOTH', t2: 4.4 }), tick = M('CLOTH', 4, 'stripe', { c: 2, r2: 'NAVY', t2: 3.6 }), up = g.rise(v + 6, d), W = b - a, x = g.sx(d);
  const old = g.is('dirty') || g.wear > 0.7;
  g.R(a, v, W, 6, tick); g.P([[a, v + 6], [b, v + 6], [b + x, v + 6 + up], [a + x, v + 6 + up]], g.is('stripped') ? more(tick, 0.5) : WHITE, { n: [0, -0.85], e: 0 });
  if (old) { g.D(a + W * 0.4, v + 2, W * 0.14, 3, M('SEPIA', 4)); g.P([[a + W * 0.4, v + 6], [a + W * 0.62, v + 6], [a + W * 0.58 + x, v + 6 + up], [a + W * 0.44 + x, v + 6 + up]], M('SEPIA', 4.6), { n: [0, -0.8], e: 0 }); }
  if (g.is('stripped')) { if (g.is('slashed')) { g.P([[a + W * 0.3, v + 5], [a + W * 0.6, v + 6.6], [a + W * 0.5, v + 3]], M('SAND', 5)); g.D(a + W * 0.45, v + 7, 4, 2, M('SAND', 5)); g.D(a + W * 0.5, 0, 5, 1.4, M('SAND', 4)); } return; }
  const pillow = (/** @type {number} */ u, /** @type {number} */ vv) => { g.P([[u - 8, vv], [u + 6, vv], [u + 7, vv + 3.4], [u + 4, vv + 5.6], [u - 5, vv + 5], [u - 9, vv + 2.4]], M('CLOTH', 5.4, 'lay'), { e: 0.8 }); g.L(u - 2, vv + 4, u + 1, vv + 2.4, M('CLOTH', 3.6)); };
  const top = v + 6 + up * 0.5;
  if (g.is('unmade')) {
    pillow(b - 11 + x * 0.5, top); if (g.h('p2') > 0.4) pillow(b - 15 + x * 0.3, top + 2);
    g.hang(a + W * 0.45, v + 6.6, W * 0.5, 4, M('CLOTH', 5, 'cloth', { c: 5 }));
    const u = a + W * 0.1; g.P([[u - 3, v + 1], [u + 20, v - 4], [u + 30, v + 4], [u + 27, v + 11], [u + 17, v + 13.6], [u + 9, v + 11], [u + 2, v + 12.4], [u - 4, v + 8]], q); g.P([[u + 2, v + 12.4], [u + 9, v + 11], [u + 12, v + 8], [u + 3, v + 8.6]], more(q, 1)); g.L(u + 9, v + 11, u + 14, v + 3, more(q, -1.4)); g.L(u + 20, v + 12, u + 19, v + 2, more(q, -1.2));
    g.P([[u + 4, v - 2], [u + 18, v - 4], [u + 15, v - 9], [u + 8, v - 7.4]], more(q, -0.3));
    return;
  }
  pillow(b - 10 + x * 0.5, top);
  const e = b - 19, hang = 8 + g.h('hang') * 4; g.P([[a - 1, v + 6.4], [e, v + 6.4], [e + x, v + 7.4 + up], [a - 1 + x, v + 7.4 + up]], more(q, 0.8), { n: [0, -0.85], e: 0 }); g.hang(a - 1, v + 7, e - a + 1, hang, q);
  g.P([[e - 6 + x, v + 7.4 + up], [e + 0.6 + x, v + 7.4 + up], [e + 0.6, v + 6.6], [e + 0.6, v + 0.4], [e - 6, v + 1.4], [e - 6, v + 6.6]], M('CLOTH', 5.2, 'lay'), { e: 0.6 });
  if (g.h('thr') > 0.5) g.hang(a + 3, v + 7.6, 17, hang - 3, M(g.pick('throw', ['SEPIA', 'GREEN', 'OXBLOOD', 'NAVY']), 3, 'plaid', { r2: 'SAND', t2: 4, c: 6 }));
}
/** clothes that hang from (u, v) */
function garment(/** @type {Art} */ g, /** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ w, /** @type {number} */ h, /** @type {string} */ r, t = 2.8) {
  const m = M(r, t, 'cloth', { c: w * 0.36 }); g.P([[u - w * 0.16, v], [u + w * 0.16, v], [u + w * 0.5, v - 3], [u + w * 0.52, v - h], [u - w * 0.5, v - h + 1], [u - w * 0.48, v - 3]], m);
  g.L(u, v - 2, u + 0.4, v - h + 1, more(m, -1.5)); g.P([[u - w * 0.5, v - 3.4], [u - w * 0.3, v - 3], [u - w * 0.34, v - h * 0.66], [u - w * 0.6, v - h * 0.64]], more(m, -0.6));
}
/** the burning bars of a grate, drawn live */
const FIRE = (/** @type {Live} */ q, /** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ w, /** @type {number} */ h, /** @type {number} */ t) => { for (let i = 0; i < w / 2.2; i++) { const n = Math.floor(t * 9 + i * 3.7), a = q.n(i, n) * 0.5 + q.n(i, n >> 2) * 0.5, hh = h * (0.35 + 0.65 * a) * (1 - Math.abs((i * 2.2) / w - 0.5) * 0.9); q.r(u + i * 2.2, v, 2.2, hh, 'FLAME', 1, 60); q.r(u + i * 2.2, v, 2.2, hh * 0.66, 'FLAME', 2, 90); if (a > 0.35) q.r(u + i * 2.2 + 0.4, v, 1.4, hh * 0.36, 'FLAME', 3, 130); } };
/** a pane of a window: what one sees through it */
function pane(/** @type {Art} */ g, /** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ w, /** @type {number} */ h, /** @type {string} */ view) {
  const V = { night: ['BRINE', 1, 0], moon: ['NAVY', 2, 20], day: ['SNOW', 5, 120], dusk: ['OXBLOOD', 4, 70], lit: ['GLOW', 2, 110], rain: ['BRINE', 1.6, 10], dark: ['INK', 1, 0], fog: ['MIST', 2, 40], snow: ['SNOW', 4, 60] }[view] ?? ['BRINE', 1, 0], m = M(/** @type {string} */ (V[0]), /** @type {number} */ (V[1]), 'glass');
  g.R(u, v, w, h, m, { e: 0, emis: /** @type {number} */ (V[2]), under: 2 });
  if (view === 'moon') { g.E(u + w * 0.7, v + h * 0.72, 2.6, 2.6, M('SALT', 3), { emis: 100 }); }
  if (view === 'day' || view === 'dusk' || view === 'moon' || view === 'snow') { let x = u; while (x < u + w) { const q = g.h(`t${x}`), ww = Math.min(u + w - x, 3 + q * 5); g.R(x, v, ww, h * (0.16 + 0.2 * q), M(view === 'moon' ? 'NAVY' : 'PINE', view === 'moon' ? 0.6 : 2.6), { e: 0, emis: 0 }); x += ww; } }
  if (view === 'rain') for (let i = 0; i < w * h / 26; i++) g.D(u + 1 + g.h(`r${i}`) * (w - 2), v + 1 + g.h(`s${i}`) * (h - 4), 0.7, 1 + g.h(`q${i}`) * 3, M('RAIN', 1));
}

/** @type {Record<string, { size: [number, number], states?: string[], art: (g: Art) => void, live?: (q: Live, t: number, s: any) => void, lights?: (s: any) => any[], seat?: [number, number | null], lie?: number, hang?: number, loop?: (s: any) => any, wide?: number, cast?: number[][], tween?: string, front?: (g: Art) => void }>} */
export const BIG = {
  // ---- to sleep in
  bed: { size: [80, 42], states: ['made', 'unmade', 'stripped', 'stripped slashed', 'dirty', 'frame', 'collapsed'], lie: 16, cast: [[-36, 15, 72, 1]], art(g) {
    const d = 30, iron = g.pick('style', ['iron', 'wood', 'iron']) === 'iron', I = M(g.h('i') > 0.5 ? 'IRON' : 'CLOTH', g.h('i') > 0.5 ? 2.6 : 4, 'enamel'), m = upright(wood(g, 2.8, 8)), br = g.is('collapsed'), lo = g.rise(0, d), v = 9;
    g.ground(-37, 4); g.ground(33, 5); g.R(-34, 1 + lo, 68, 3, M('INK', 0.6), { e: 0 });
    if (g.h('under') > 0.45) g.h('u2') > 0.5 ? g.put('boots', -8, lo * 0.6) : g.R(2, lo * 0.5, 20, 7, M('SEPIA', 2, 'leather'));
    // head (right) and foot, each a far and a near post
    const sx = g.sx(d), end = (/** @type {number} */ u, /** @type {number} */ h, /** @type {boolean} */ near) => {
      if (iron) {
        const far = more(I, -0.9); g.R(u + sx, lo, 1.8, h, far, { round: 'x' }); for (const q of [0.25, 0.5, 0.75]) g.L(u + 1 + sx * q, 12 + lo * q, u + 1 + sx * q, h - 5 + lo * q, far); g.L(u + 1, h - 4, u + 1 + sx, h - 4 + lo, I, 1.2); g.L(u + 1, 13, u + 1 + sx, 13 + lo, far, 1);
        if (near) { g.R(u, 0, 2.2, h, I, { round: 'x' }); g.E(u + 1.1, h + 1, 1.8, 1.8, BRASS, { round: 'ball' }); g.R(u - 0.3, h - 5, 2.8, 1.2, BRASS); g.E(u + 1 + sx, h + lo + 1, 1.5, 1.5, BRASS, { round: 'ball' }); }
      } else { g.P([[u + 1.5, 5], [u + 1.5 + sx, 5 + lo], [u + 1.5 + sx, h - 1 + lo], [u + 1.5 + sx * 0.5, h + 2 + lo * 0.5], [u + 1.5, h - 1]], more(m, -0.9), { n: [sx > 0 ? 0.5 : -0.5, 0] }); if (near) { g.R(u, 0, 3, h, m); g.R(u - 0.5, h, 4, 2, more(m, 0.5)); } }
    };
    if (sx > 0) end(34, 38, false); else end(-36, 25, false);
    if (br) { // the foot has given way: the frame lies on the floor there, the bedding slid after it
      const fr = iron ? I : m, tk = M('CLOTH', 4, 'stripe', { c: 2, r2: 'NAVY', t2: 3.6 }), x = g.sx(d), up = g.rise(8, d); g.ground(-38, 34); if (x < 0) end(34, 38, true);
      g.P([[-39, 0.4], [-36, 0], [-44, 13], [-46, 12]], fr); g.P([[-34, 1], [34, 9], [34, 12], [-34, 3.4]], fr); g.P([[-35, 3.4], [33, 12], [33, 18], [-35, 9]], tk); g.P([[-35, 9], [33, 18], [33 + x, 18 + up], [-35 + x, 9 + up]], more(WHITE, -0.6), { n: [-0.2, -0.8], e: 0 });
      const c = M(g.pick('color', CLOTHS), 3, 'lay'); g.P([[-38, 0], [-20, 0], [-8, 5], [2, 13], [-4 + x * 0.6, 15 + up], [-28 + x, 11 + up], [-36, 9]], c); g.L(-30, 10, -24, 1, more(c, -1.5)); g.L(-16, 14, -12, 4, more(c, -1.2)); g.P([[-36, 9], [-28 + x, 11 + up], [-20 + x, 12 + up], [-30, 8]], more(c, 0.9)); g.P([[-24, 11], [-12, 13], [-11, 18], [-22, 17.6]], M('CLOTH', 5.2, 'lay'));
      if (x > 0) { end(34, 38, false); end(34, 38, true); } else g.R(34, 0, iron ? 2.2 : 3, 38, fr); return; }
    const ends = () => { if (sx > 0) { end(34, 38, true); g.R(-36, 0, iron ? 2.2 : 3, 25, iron ? I : m, iron ? { round: 'x' } : {}); if (iron) g.E(-35, 26, 1.8, 1.8, BRASS, { round: 'ball' }); } else { end(-36, 25, true); g.R(34, 0, iron ? 2.2 : 3, 38, iron ? I : m, iron ? { round: 'x' } : {}); if (iron) g.E(35, 39, 1.8, 1.8, BRASS, { round: 'ball' }); } };
    g.R(-34, v - 2, 68, 3, iron ? I : m);
    if (g.is('frame')) { for (let i = 0; i < 16; i++) g.L(-33 + i * 4.2, v + 1, -32.4 + i * 4.2, v + 1 + g.rise(v, d), IRON); g.L(-34, v + 1 + g.rise(v, d), 34, v + 1 + g.rise(v, d), iron ? I : m, 1); ends(); return; }
    if (sx < 0) end(34, 38, true); else end(-36, 25, true); bedding(g, -33.5, 33.5, v + 1, d); ends();
  } },
  bunk: { size: [78, 66], states: ['made', 'unmade', 'stripped', 'empty top'], lie: 14, cast: [[-36, 12, 72, 1], [-36, 44, 72, 1]], art(g) {
    const d = 28, m = g.h('m') > 0.5 ? M('STEEL', 3.2, 'enamel') : upright(wood(g, 2.8)), lo = g.rise(0, d); g.ground(-37, 3); g.ground(34, 3);
    for (const u of [-33, 37]) g.R(u, lo, 1.6, 62, more(m, -1.2), { e: 0 });
    for (const v of [8, 41]) { const s = g.s; if (v > 20 && g.is('empty')) { g.R(-34, v, 68, 2.6, m); continue; } g.at(0, 0, () => { bedding(g, -33.5, 33.5, v, d); }); g.R(-35, v - 2, 70, 2.6, m); g.s = s; }
    for (const u of [-36.5, 34.5]) { g.R(u, 0, 2.4, 64, m); } g.R(-34, 52, 20, 1.4, m); g.R(-15, 46, 1.4, 7, m); for (let i = 0; i < 6; i++) g.R(18, 6 + i * 7.6, 10, 1.3, m, { e: 0.5 }); g.R(17, 0, 1.5, 50, m); g.R(27.6, 0, 1.5, 50, m);
    if (g.h('towel') > 0.4) g.hang(-8, 41, 9, 13, M('CLOTH', 4.6, 'cloth', { c: 3 })); g.put('boots', -22, -0.4);
  } },
  cradle: { size: [34, 30], states: ['made', 'empty', 'rocking', 'overturned'], cast: [[-14, 4, 28, 14]], loop: (s) => (/rocking/.test(s.state) ? { hold: 0.34, frames: [{ tilt: 0 }, { tilt: 0.07 }, { tilt: 0.1 }, { tilt: 0.07 }, { tilt: 0 }, { tilt: -0.07 }, { tilt: -0.1 }, { tilt: -0.07 }] } : null), art(g) {
    const m = wood(g, 3, 5), c = M(g.pick('color', ['CLOTH', 'TILE', 'CREAM', 'OXBLOOD']), 4.4, 'lay'); g.ground(-10, 20);
    if (g.is('overturned')) { g.P([[-16, 0], [14, 0], [17, 14], [-12, 17]], m); g.P([[-16, 0], [14, 0], [12, 4], [-13, 5]], DARK); g.hang(4, 6, 16, 6, c); g.L(-13, 17, -6, 21, m, 1.4); return; }
    g.tilt = g.s.tilt ?? 0; g.P([[-13, 2.6], [-9, 0.6], [0, 0], [9, 0.6], [13, 2.6], [12, 4], [0, 1.8], [-12, 4]], more(m, -0.5)); g.P([[-12, 4], [12, 4], [15, 16], [-15, 16]], m); g.D(-14.6, 15, 29, 1.2, more(m, 1)); g.P([[12, 4], [15, 16], [15, 27], [9, 28.6], [6, 24], [7, 16]], more(m, -0.4)); g.P([[9, 16], [14, 16], [14, 25], [9, 26]], DARK);
    if (!g.is('empty')) { g.P([[-14, 15.4], [9, 15.4], [7, 19], [-2, 18], [-12, 18.6]], c); g.hang(-11, 16.6, 13, 6, more(c, -0.4)); g.E(8.6, 18, 2.6, 2, M('CLOTH', 5.4)); } else g.D(-12, 15.6, 22, 1.2, M('CLOTH', 4)); g.tilt = 0;
  } },
  mattress: { size: [70, 14], states: ['made', 'unmade', 'stripped', 'dirty'], lie: 6, art(g) { g.ground(-34, 68); bedding(g, -33, 33, 0, 30); g.put(g.h('a') > 0.5 ? 'bottle' : 'candle', 39, 0); if (g.h('b') > 0.4) g.put('book', -39, 0); } },

  // ---- to sit on
  chair: { size: [19, 36], states: ['', 'fallen', 'broken', 'jacket', 'cushion'], seat: [0, null], cast: [[-7, 15, 14, 1]], art(g) {
    const st = g.pick('style', ['ladder', 'spindle', 'steel', 'ladder']), m = st === 'steel' ? M('STEEL', 4, 'metal') : upright(wood(g, 3)), se = st === 'steel' ? M(g.pick('color', ['OXBLOOD', 'GREEN', 'SAND']), 3.4, 'leather') : m, d = 13, lo = g.rise(0, d), H = 16;
    if (g.is('fallen') || g.is('broken')) { // it lies on its back
      const b = g.is('broken'), f = more(m, -1), up = 3.4; g.ground(-17, 33);
      g.L(-15, up + 0.6, 4, up + 1.6, f, 1.2); for (let j = 0; j < 3; j++) g.L(-14 + j * 4.6, 1, -13.6 + j * 4.6, up + 0.8, more(m, -0.3), 1.6); g.L(-16, 0.8, 4, 1.2, m, 1.7); // the back, flat on the floor
      g.P([[5.4, up], [8, up], [10.6, 15.6], [8, 16]], f); g.P([[2.6, 0.4], [5, 0.4], [8, 14.6], [5.6, 15]], more(se, 0.4)); g.P([[5, 0.4], [7.6, 3], [10.4, 15.6], [8, 14.6]], se, { n: [0.7, 0] }); // the seat on its edge
      g.L(9, 5, 21, 4, f, 1.2); g.L(11, 15.4, b ? 14 : 23, b ? 15.8 : 16.6, f, 1.2); g.L(7, 1.4, 20, 0.8, m, 1.7); if (!b) { g.L(8, 13, 21, 13.6, m, 1.7); g.L(15, 1, 16, 13, more(m, -0.4), 1); g.L(17.4, 4.4, 18.6, 16, f, 1); } else { g.D(14, 15.2, 1.4, 1.4, more(m, 2)); g.L(8, 13, 11, 13.4, m, 1.7); g.D(11, 12.4, 1.2, 2, more(m, 2)); g.L(22, 0.8, 30, 2, m, 1.6); g.D(29.6, 1.4, 1.2, 1.4, more(m, 2)); g.L(-24, 1, -18, 0.6, m, 1.2); }
      return;
    }
    g.ground(-7.5, 3); g.ground(6, 3);
    // far legs, near legs, rungs, seat, back
    const q = g.sx(d); g.L(-6.6 + q, lo, -6.6 + q, H, more(m, -1.2), 1.2); g.L(6.6 + q, lo, 6.6 + q, H, more(m, -1.2), 1.2); g.L(-6.6 + q, 6 + lo, 6.6 + q, 6 + lo, more(m, -1)); g.L(6.6, 7, 6.6 + q, 7 + lo, more(m, -0.8));
    for (let i = 0; i < 1; i++) { const back = 33 + g.h('bh') * 2; if (st === 'spindle') { for (let j = 4; j >= 0; j--) g.L(-7.4 + q * j / 4, H + 1, -9 + q * j / 4, back, j % 4 ? more(m, -0.8) : m, j % 4 ? 0 : 1.2); g.P([[-9.4, back - 3], [-8.6 + q, back - 2], [-8.8 + q, back + 1.4], [-10, back + 0.6]], m); }
      else if (st === 'steel') { g.L(-7.4, H, -8.8, back, m, 1); g.L(-7.4 + q, H, -8.8 + q, back + 1, m, 1); g.P([[-8.6, back - 9], [-8.4 + q, back - 8], [-8.8 + q, back + 1], [-9.4, back]], se); }
      else { g.L(-7.6 + q, H + 1, -9 + q, back + 1, more(m, -1), 1.2); g.L(-7.6, H, -9, back, m, 1.6); for (let j = 0; j < 3; j++) { const a = -8.8 + j * 0.25, t = back - 1.6 - j * 5.4; g.P([[a, t], [a + q, t + 1], [a + q, t - 2], [a, t - 3]], more(m, -0.2), { n: [0.5, 0] }); } } }
    g.slab(-8.4, H + 0.6, 16.4, 1.9, d, se); g.R(-7.6, 0, 1.7, H - 1, m, { e: 0.5 }); g.R(5.8, 0, 1.7, H - 1, m, { e: 0.5 }); g.R(-6, 5, 12, 1, more(m, -0.4), { e: 0 });
    if (g.is('cushion')) g.P([[-7.4, H + 1], [7, H + 1], [6.4, H + 3.6], [-6.6, H + 3.6]], M(g.pick('color', CLOTHS), 3.4, 'plaid', { r2: 'CLOTH', t2: 4.4, c: 5 }));
    if (g.is('jacket')) { const c = M(g.pick('color', ['SLATE', 'SEPIA', 'PINE', 'NAVY']), 2.8, 'cloth', { c: 4 }); g.P([[-11, 34], [-6, 34.6], [-4.4, 28], [-5, 17], [-9, 13], [-12.4, 14], [-12, 26]], c); g.L(-8, 33, -8.4, 15, more(c, -1.4)); g.P([[-5.6, 31], [-3.4, 27], [-3.6, 18], [-5.4, 18]], more(c, 0.5)); }
  } },
  armchair: { size: [34, 36], states: ['', 'covered', 'torn', 'blanket'], seat: [0, null], cast: [[-14, 2, 28, 18]], art(g) {
    const c = M(g.pick('color', ['OXBLOOD', 'PINE', 'SEPIA', 'NAVY']), 2.8, g.pick('pattern', ['leather', 'floral', 'lay']), { r2: 'SAND', t2: 4 }); g.ground(-15, 30);
    if (g.is('covered')) { const w = M('CLOTH', 4.4, 'cloth', { c: 8 }); g.P([[-15, 0], [15, 0], [15.6, 18], [12, 21], [3, 20], [-3, 33], [-9, 35.6], [-15, 33], [-16, 14]], w); g.L(-3, 31, 4, 19, more(w, -1.3)); g.L(4, 19, 5, 2, more(w, -1)); return; }
    g.R(-13, 0, 2, 3, wood(g, 2)); g.R(11, 0, 2, 3, wood(g, 2)); g.P([[-15, 3], [-5, 3], [-4, 30], [-7, 35], [-12, 35.6], [-16, 31]], c, { round: 'x' }); g.P([[-6, 15], [13, 15], [13, 19.4], [-5.4, 20]], more(c, 0.8), { n: [0, -0.6] });
    if (g.h('anti') > 0.35) g.P([[-15, 27], [-5, 27], [-6.4, 35], [-13.4, 35.8]], M('CLOTH', 5, 'lay')); if (g.h('hole') < g.wear) g.D(3, 17, 4, 1.3, M('SAND', 4.6));
    if (g.is('torn')) { g.P([[-11, 20], [-7, 27], [-6, 18]], M('SAND', 5)); g.D(4, 17, 5, 2.6, M('SAND', 5)); g.L(6, 19, 7, 21.6, STEEL); } if (g.is('blanket')) g.hang(-15, 34, 11, 20, M('SAND', 3.6, 'plaid', { r2: 'OXBLOOD', t2: 3.4, c: 6 }));
  }, front(g) { const c = M(g.pick('color', ['OXBLOOD', 'PINE', 'SEPIA', 'NAVY']), 2.8, g.pick('pattern', ['leather', 'floral', 'lay']), { r2: 'SAND', t2: 4 }); if (g.is('covered')) return; g.P([[-13, 3], [14.6, 3], [14.6, 20], [12.6, 23], [-10, 24], [-13, 21]], c); g.P([[-12, 21], [14, 20], [13, 23.4], [-10, 24.4]], more(c, 0.9), { n: [0, -0.8], e: 0 }); g.E(13, 20.4, 2.6, 3, more(c, 0.3), { round: 'ball' }); g.D(-12, 3, 26, 1.2, more(c, -1.4)); for (let i = 0; i < 5; i++) g.D(14, 5 + i * 3, 0.8, 0.8, BRASS); } },
  sofa: { size: [74, 32], states: ['', 'covered', 'torn', 'blanket'], seat: [0, null], lie: 15, cast: [[-34, 2, 68, 18]], art(g) {
    const c = M(g.pick('color', ['PINE', 'OXBLOOD', 'SEPIA', 'TILE']), 2.8, g.pick('pattern', ['lay', 'leather', 'floral']), { r2: 'SAND', t2: 4 }); g.ground(-35, 70);
    if (g.is('covered')) { const w = M('CLOTH', 4.4, 'cloth', { c: 9 }); g.P([[-36, 0], [36, 0], [36, 20], [32, 22], [30, 30], [4, 29], [-28, 31], [-31, 22], [-36, 20]], w); g.L(-30, 20, 30, 18, more(w, -1.2)); g.L(-4, 29, -5, 18, more(w, -1)); return; }
    for (const u of [-33, 31]) g.R(u, 0, 2, 3, wood(g, 2)); g.P([[-32, 12], [32, 12], [32, 28], [26, 30.6], [1, 30], [-25, 31], [-32, 28]], c); g.L(0, 30, 0, 16, more(c, -1.6));
    const sag = g.h('sag') > 0.5 ? 1 : -1; for (const s of [-1, 1]) { const lo = s === sag ? 1.3 : 0; g.P([[s < 0 ? -29 : 0.6, 10], [s < 0 ? -0.6 : 29, 10], [s < 0 ? -0.6 : 29, 17 - lo], [s < 0 ? -15 : 15, 16.4 - lo * 1.4], [s < 0 ? -29 : 0.6, 17]], more(c, 0.5)); } g.R(-30, 3, 60, 7.4, more(c, -0.5));
    for (const u of [-36, 29]) { g.R(u, 3, 7, 16, c); g.E(u + 3.5, 19.4, 3.9, 3, more(c, 0.3), { round: 'ball' }); }
    g.P([[-27, 17], [-17, 16], [-16, 25], [-25, 27]], M(g.pick('cushion', ['SAND', 'OXBLOOD', 'NAVY']), 3.4, 'plaid', { r2: 'CREAM', t2: 4, c: 5 })); if (g.h('news') > 0.5) g.P([[12, 16.6], [22, 16], [23, 18], [13, 19]], M('PAPER', 3, 'paper')); if (g.is('torn')) { g.P([[6, 20], [14, 27], [13, 19]], M('SAND', 5)); g.D(16, 15, 6, 2, M('SAND', 5)); g.L(18, 17, 20, 20.6, STEEL); }
    if (g.is('blanket')) g.hang(3, 30.4, 19, 19, M('OXBLOOD', 3, 'plaid', { r2: 'SAND', t2: 4, c: 6 }));
  } },
  stool: { size: [13, 18], states: ['', 'fallen'], seat: [0, null], art(g) { const m = upright(wood(g, 3)); if (g.is('fallen')) { g.ground(-8, 16); g.P([[-8, 1], [-5.4, 0], [-3, 11], [-6, 12]], m); g.L(-5, 2, 8, 0.8, m, 1.2); g.L(-4, 9.6, 8, 11, m, 1.2); g.L(-4, 6, 7, 6, more(m, -1), 1); return; } g.ground(-6, 12); g.L(-3, g.rise(0, 9), -2.6, 15, more(m, -1.2), 1); g.L(4, g.rise(0, 9), 3, 15, more(m, -1.2), 1); g.slab(-6, 16.6, 12, 1.8, 10, m); g.L(-4, 14.6, -5.4, 0, m, 1.4); g.L(4, 14.6, 5.4, 0, m, 1.4); g.L(-4.6, 6, 4.8, 6, m); } },
  rocking_chair: { size: [26, 38], states: ['', 'rocking', 'shawl'], seat: [0, null], loop: (s) => (/rocking/.test(s.state) ? { hold: 0.22, frames: [0, 0.05, 0.085, 0.1, 0.085, 0.05, 0, -0.04, -0.06, -0.04].map((tilt) => ({ tilt })) } : null), art(g) {
    const m = upright(wood(g, 2.8)); g.ground(-9, 18); g.tilt = g.s.tilt ?? 0; g.P([[-16, 3.6], [-9, 1], [0, 0], [8, 0.8], [13, 3], [12.6, 4.4], [0, 1.6], [-15, 5]], more(m, -0.4)); g.L(-6, 2.4, -7, 15, m, 1.3); g.L(6.6, 2, 6.4, 15, m, 1.3); for (let j = 0; j < 4; j++) g.L(-6.4 + j, 17, -10.6 + j, 35, j ? more(m, -0.9) : m, j ? 0 : 1.4); g.P([[-12.4, 32], [-6.6, 33], [-7.4, 37.6], [-12.8, 36.6]], m); g.slab(-8.4, 16.8, 17, 1.8, 13, m); g.L(-9, 25, 7, 24, m, 1.3); g.L(6.4, 24, 6.4, 17, m);
    if (g.is('shawl') || g.h('sh') > 0.6) { const c = M(g.pick('color', CLOTHS), 3.2, 'plaid', { r2: 'SAND', t2: 4, c: 6 }); g.hang(-13, 36.6, 7.4, 16, c); } g.tilt = 0;
  } },

  // ---- tables
  table: { size: [56, 30], states: ['meal', 'tea', 'work', 'cards', 'empty', 'spilled', 'overturned', 'drink'], cast: [[-26, 26, 52, 1]], art(g) {
    const w = (g.s.w ?? 52) / 2, d = 26, m = wood(g, 3, 7), H = 27, lo = g.rise(0, d), st = ` ${g.s.state ?? 'meal'} `;
    if (/overturned/.test(st)) { // on its back, the legs in the air
      const x = g.sx(d); g.ground(-w, w * 2); for (const u of [-w + 3 + x, w - 6 + x]) g.R(u, 2 + lo, 2.6, 19, more(upright(m), -1.2)); g.P([[-w, 2.4], [w, 2.4], [w + x, 2.4 + lo], [-w + x, 2.4 + lo]], more(m, -1.4), { n: [0, -0.8], e: 0 }); g.R(-w + 2 + x * 0.8, 2 + lo * 0.8, w * 2 - 4, 3.6, more(m, -1)); g.R(-w, 0, w * 2, 2.4, more(m, 0.3)); g.R(-w + 2, 2.4, w * 2 - 4, 3.8, more(m, -0.4)); g.P([[-w + 1.6, 2.4], [-w + 4.6, 2.4], [-w + 4.2, 23], [-w + 1.8, 23]], upright(m)); g.P([[w - 4.6, 2.4], [w - 1.6, 2.4], [w - 2, 14], [w - 3, 12.4], [w - 4.4, 15]], upright(m)); g.R(w + 3, 0, 9, 2.2, upright(m)); g.D(w + 12, 0.4, 1.4, 1.4, more(m, 2)); g.put('plate', w + 9, -0.5, { state: 'broken' }); g.put('cup', -w - 7, -0.5, { state: 'tipped' }); return; }
    g.ground(-w + 1, 4); g.ground(w - 5, 4); for (const u of [-w + 3 + g.sx(d), w - 4 + g.sx(d)]) g.L(u, lo, u, H - 2, more(upright(m), -1.3), 1.6);
    if (g.s.chairs) { for (const s of g.s.chairs > 1 ? [-1, 1] : [1]) g.at(s * (w * 0.5), lo * 0.5, () => { const o = g.s, dd = g.dir; g.s = { state: '', style: 'ladder' }; BIG.chair.art(g); g.s = o; g.dir = dd; }); }
    for (const u of [-w + 1.5, w - 4.5]) g.R(u, 0, 3, H - 4, upright(m)); g.R(-w + 2, H - 6, w * 2 - 4, 4, more(m, -0.6), { under: 2 }); if (w > 20 && g.h('dr') > 0.4) { g.D(-6, H - 5, 12, 0.7, more(m, -2)); g.D(-0.6, H - 4.4, 1.4, 1.4, BRASS); }
    g.slab(-w, H, w * 2, 2.2, d, m); const up = g.rise(H, d);
    if (g.s.cloth ?? g.h('cl') > 0.62) { const c = M(g.pick('color', ['CLOTH', 'OXBLOOD', 'CREAM', 'TILE']), 4.4, 'check', { r2: 'CLOTH', t2: 5.2, c: 2 }); g.P([[-w + 5, H], [w - 5, H], [w - 6 + g.sx(d), H + up], [-w + 6 + g.sx(d), H + up]], c, { n: [0, -0.85], e: 0 }); g.P([[-w + 5, H], [w - 5, H], [w - 8, H - 6], [w - 15, H - 3.4], [0, H - 7], [-w + 14, H - 3.2], [-w + 7, H - 6.4]], c, { e: 0.6 }); }
    const y = H + up * 0.3, z = H + up * 0.72, bk = g.sx(d) * 0.6, put0 = g.put.bind(g); g.cx += 0;
    const put = (/** @type {string} */ n, /** @type {number} */ u, /** @type {number} */ vv, /** @type {any} */ o) => put0(n, u + (vv > y ? bk : 0), vv, o);
    if (/meal/.test(st)) { put('jar', -5, z); put('candle', 2, z, { state: g.s.candle ?? 'out' }); put('bread', w - 11, z - 0.6, { state: 'cut' }); put('plate', -w + 9, y); put('cup', -w + 17, y); put('bowl', 7, y); } else if (/tea/.test(st)) { put('teapot', -2, z); put('cup', -w + 9, y); put('cup', 9, y); put('milk', 15, z); put('cake', -w + 20, z, { state: 'cut' }); }
    else if (/work/.test(st)) { put('table_lamp', w - 8, z, { state: g.s.lamp ?? 'on' }); put('letter', -4, y, { state: 'pile' }); put('book', -w + 9, z, { state: 'stack' }); put('book', 6, y, { state: 'open' }); put('cup', -w + 19, y); } else if (/cards/.test(st)) { for (let i = 0; i < 9; i++) g.D(-15 + i * 3.3 + g.h(i), y + g.h(i + 4) * 2, 2.2, 1.1, i % 3 ? CHINA : M('RED', 1), { n: [0, -0.8] }); put('bottle', 14, z); put('cup', -18, y); put('cup', 18, y); }
    else if (/drink/.test(st)) { put('bottle', -3, z, { state: 'empty' }); put('bottle', 1.4, z, { state: 'empty' }); put('bottle', 9, y, { state: 'fallen' }); put('cup', -10, y, { state: 'empty' }); } else if (/spilled/.test(st)) { put('cup', 4, y, { state: 'tipped' }); g.hang(-6, H, 5, 9, M('SEPIA', 1.4)); put('plate', -14, y); } else if (g.h('e') > 0.4) put(g.h('e2') > 0.5 ? 'vase' : 'newspaper', 3, z, {});
  }, lights: (s) => (/work/.test(s.state) && s.lamp !== 'off' ? [{ kind: 'glow', u: 18, v: 40, radius: 110, color: 'lamp', k: 1.1 }] : s.candle === 'lit' ? [{ kind: 'glow', u: 2, v: 39, radius: 90, color: 'fire', k: 1, flicker: 'flame' }] : []) },
  desk: { size: [56, 44], states: ['work', 'tidy', 'drawer', 'ransacked'], cast: [[-26, 2, 52, 24]], art(g) {
    const m = wood(g, 2.8, 8), d = 24, H = 27, op = g.is('drawer') || g.is('ransacked'), up = g.rise(H, d), y = H + up * 0.35, z = H + up * 0.72; g.ground(-26, 20); g.ground(21, 5);
    g.R(-25, 0, 50, H - 2, DARK, { e: 0 }); g.R(-9, 6, 32, H - 9, more(m, -1.8, { x: 'woodY' }), { e: 0 }); g.R(-26, 1, 18, H - 3, m); g.drawer(-25, 2.4, 16, 7, m, g.is('ransacked') ? 0.9 : 0, BRASS, PAPER); g.drawer(-25, 10.6, 16, 6.4, m, 0, BRASS); g.drawer(-25, 18, 16, 5.6, m, op ? 1 : 0, BRASS, PAPER); g.drawer(-7, 19.4, 28, 4.4, m, 0); g.R(22, 0, 3.4, H - 2, upright(m)); g.slab(-27, H, 54, 2.2, d, m);
    if (g.h('blot') > 0.3) g.P([[-4, H + 0.5], [16, H + 0.5], [15, z + 0.6], [-3.4, z + 0.6]], M('PINE', 2.6), { n: [0, -0.8], e: 0 });
    g.put('table_lamp', -20, z, { state: g.s.lamp ?? 'on', color: 'GREEN' }); if (g.is('ransacked')) { for (let i = 0; i < 7; i++) { const u = -34 + g.h(`pa${i}`) * 64, w = 5 + g.h(`pw${i}`) * 3, v = -1 + g.h(`pv${i}`) * 2.4; g.P([[u, v], [u + w, v - 0.4], [u + w + 2, v + 1.4], [u + 1.6, v + 1.8]], M('PAPER', 2 + g.h(`pt${i}`) * 1.8), { n: [0, -0.8] }); } g.P([[-17, 0], [-4, 1], [-5, 6], [-16, 5]], m); g.D(-11, 3, 1.4, 1.2, BRASS); g.put('book', 12, y, { state: 'open' }); g.put('cup', 2, y, { state: 'tipped' }); return; }
    g.put('book', 6, y, { state: 'open' }); g.put('telephone', 19, z, { state: '' }); if (!g.is('tidy')) { g.put('letter', -8, y, { state: 'pile' }); g.put('cup', 13.4, y); g.put('photo_frame', -7, z, {}); g.put('book', 24, H, { state: 'closed' }); } g.L(9, y + 1, 12, y + 2.6, M('BRONZE', 4));
  }, lights: (s) => (s.lamp === 'off' ? [] : [{ kind: 'glow', u: -20, v: 38, radius: 115, color: 'lamp', k: 1.15 }]) },
  nightstand: { size: [18, 42], states: ['lamp on', 'lamp off', 'drawer'], cast: [[-8, 1, 16, 20]], art(g) { const m = wood(g, 2.9), H = 21; g.ground(-8, 16); g.R(-8, 2, 16, H - 3, m); g.R(-8, 0, 2, 3, m); g.R(6, 0, 2, 3, m); g.drawer(-7, 13.4, 14, 5, m, g.is('drawer') ? 1 : 0, BRASS, M('CLOTH', 4)); g.panel(-6, 3.4, 12, 8.4, m); g.D(3.4, 7.4, 1.2, 1.4, BRASS); g.slab(-9, H, 18, 1.7, 14, m); const z = H + g.rise(H, 14) * 0.5; g.put('table_lamp', -2.4, z, { state: g.is('off') ? 'off' : 'on' }); g.put('alarm_clock', 5.4, H + 0.4, { time: g.s.time }); if (g.h('g') > 0.5) g.put('medicine', -6, H + 0.2); },
    lights: (s) => (/off/.test(s.state) ? [] : [{ kind: 'glow', u: -2, v: 32, radius: 105, color: 'lamp', k: 1.1 }]) },

  // ---- to keep things in
  bookshelf: { size: [40, 72], states: ['full', 'sparse', 'empty', 'ransacked'], cast: [[-19, 0, 38, 70]], art(g) {
    const m = wood(g, 2.6), full = g.is('sparse') || g.is('ransacked') ? 0.5 : 0.93, H = 70; g.ground(-20, 40); g.box(-20, 0, 40, H, 9, upright(m), { o: { e: 1 } }); g.R(-18, 3, 36, H - 5, more(m, -1.9), { e: 0, under: 2 }); let v = 3;
    for (let i = 0; i < 5; i++) { const h = [15, 13.4, 12.4, 12, 11.4][i]; if (!g.is('empty')) g.at(0, 0, () => g.books(-17.6, v, 35, h - 2, i === 2 ? full - 0.3 : full)); if (i === 2 && !g.is('empty')) g.put(g.h('o') > 0.6 ? 'music_box' : g.h('o') > 0.3 ? 'photo_frame' : 'hand_bell', 11, v); g.R(-18, v + h - 1.7, 36, 1.7, m, { e: 0.8 }); v += h; }
    if (g.is('ransacked')) { g.put('book', -12, -0.5, { state: 'open' }); g.put('book', 8, -0.5, { state: 'stack' }); g.put('book', 25, -0.5, { state: 'open' }); } g.box(-21, H - 1, 42, 2.4, 11, m); if (g.h('t') > 0.4) { g.R(-15, H + 1.4, 16, 7, M('SAND', 3, 'card')); g.D(-9, H + 4, 4, 1.6, PAPER); }
  } },
  wall_shelf: { size: [44, 18], hang: 46, states: ['jars', 'books', 'empty', 'photos', 'tins'], art(g) { const m = wood(g, 3), y = 44; for (const u of [-16, 14]) { g.P([[u, y - 2], [u + 2, y - 2], [u + 2, y - 8], [u, y - 6]], more(m, -0.6)); } g.slab(-21, y, 42, 1.9, 8, m); const z = y + 0.3; if (g.is('empty')) { g.D(-10, z, 14, 0.7, more(m, 1.4)); return; } if (g.is('books')) { g.books(-19, z, 30, 10, 0.9); g.put('alarm_clock', 15, z); return; } if (g.is('photos')) { g.put('photo_frame', -14, z, { state: 'family' }); g.put('photo_frame', -3, z, { state: 'person' }); g.put('vase', 7, z, { state: 'dead' }); g.put('photo_frame', 16, z, { state: 'child' }); return; }
    if (g.is('tins')) { let x = -19; for (let i = 0; i < 8; i++) { const w = 3.4 + g.h(i) * 2.4, h = 5 + g.h(i + 9) * 4; g.R(x, z, w, h, M(['OXBLOOD', 'SAND', 'PINE', 'NAVY', 'CREAM'][Math.floor(g.h(i + 30) * 5)], 3.4, 'metal'), { round: 'x' }); g.D(x + 0.5, z + h * 0.35, w - 1, h * 0.3, PAPER); x += w + 0.4 + g.h(i + 50) * 1.4; if (x > 17) break; } return; }
    const k = ['jam', 'pickles', 'buttons', 'empty', 'jam']; for (let i = 0; i < 5; i++) g.put('jar', -17 + i * 6.6 + g.h(i) * 1.4 + (i > 2 ? 3 : 0), z, { state: k[(i + Math.floor(g.h('j') * 5)) % 5] }); g.put('kettle', 17.5, z); } },
  cupboard: { size: [46, 72], states: ['closed', 'open', 'bare', 'smashed'], cast: [[-22, 0, 44, 70]], art(g) { // a kitchen dresser: doors and drawers below, plates on a rack above
    const m = g.h('paint') > 0.5 ? M(g.pick('color', ['CREAM', 'GREEN', 'TILE']), 3.6, 'paint', { c: 9 }) : wood(g, 3, 9), H = 30, op = g.is('open'); g.ground(-22, 44); g.R(-20, H, 40, 38, more(m, -1.6, { x: 'woodY' }), { e: 0 }); g.box(-22, 2, 44, H - 2, 16, m); g.R(-21, 0, 42, 2, more(m, -2), { e: 0 });
    g.drawer(-20.6, 21, 20, 6, m, 0); g.drawer(0.8, 21, 20, 6, m, g.is('smashed') ? 1 : 0, BRASS, WHITE);
    for (const s of [-1, 1]) { const u = s < 0 ? -20.6 : 0.8; if (op && s > 0) { g.R(u, 3.4, 20, 16, DARK, { e: 0 }); g.put('pot', u + 6, 3.4); g.put('jar', u + 15, 3.4); g.P([[20.8, 3.4], [29, 1], [29, 21], [20.8, 19.4]], more(m, -0.7)); } else { g.R(u, 3.4, 20, 16, m); g.panel(u + 3, 6, 14, 11, m); g.D(s < 0 ? u + 18 : u + 0.6, 11, 1.3, 1.6, BRASS); } }
    for (const u of [-21, 19]) g.R(u, H, 2.4, 38, upright(m)); g.P([[-23, 68], [23, 68], [21, 72], [-21, 72]], m);
    for (const v of [H + 13, H + 26]) { if (!g.is('bare')) { const br = g.is('smashed'); for (let i = 0; i < 4; i++) { if (g.h(v + i) < (br ? 0.75 : 0.1)) continue; const u = -14 + i * 9 + g.h(i + v) * 1.4, c = M(g.pick('china', ['SALT', 'TILE', 'CREAM']), 3); g.E(u, v + 5.6, 4.3, 4.3, c); g.E(u, v + 5.6, 2.7, 2.7, more(c, -0.8), { e: 0.4 }); if (g.h('blue') > 0.4) g.D(u - 1.2, v + 5, 2.4, 1.2, M('NAVY', 4)); } } g.R(-19, v, 38, 1.5, m, { e: 0.8 }); g.D(-19, v + 3, 38, 0.6, more(m, -0.4)); for (let i = 0; i < 4; i++) if (!g.is('bare') && !g.is('smashed') && g.h(i + v * 3) > 0.35) { const u = -14 + i * 9.4; g.D(u, v - 1, 0.7, 1, BRASS); g.R(u - 1.5, v - 4.4, 3.2, 3.2, CHINA, { round: 'x' }); } }
    g.slab(-23, H, 46, 2, 16, m); if (g.is('smashed')) { g.put('plate', -26, -0.5, { state: 'broken' }); g.put('plate', -12, -0.5, { state: 'broken' }); g.put('cup', 4, H, { state: 'broken' }); } else if (!g.is('bare')) { g.put('bowl', -12, H + 1); g.put('bread', 6, H + 1); }
  } },
  wardrobe: { size: [46, 78], states: ['closed', 'ajar', 'open', 'open empty', 'nailed', 'mirror'], cast: [[-22, 0, 44, 74]], art(g) {
    const m = wood(g, 2.6, 11), H = 73, op = g.is('open'), aj = g.is('ajar'); g.ground(-22, 44); g.box(-22, 3, 44, H - 3, 20, upright(m)); g.R(-22, 0, 44, 3, more(m, -0.8)); g.P([[-24, H - 1], [24, H - 1], [22, H + 3], [-22, H + 3]], m);
    const leaf = (/** @type {number} */ u, /** @type {boolean} */ glass) => { g.R(u, 12, 20, H - 15, upright(m)); if (glass) { g.R(u + 3, 18, 14, H - 26, M('BRINE', 3, 'glass')); } else { g.panel(u + 3, 42, 14, H - 50, upright(m)); g.panel(u + 3, 15, 14, 23, upright(m)); } };
    if (op) { g.R(-20, 12, 40, H - 15, DARK, { e: 0, under: 3 }); g.L(-20, H - 7, 20, H - 7, BRASS, 1); if (!g.is('empty')) { const c = ['STEEL', 'OXBLOOD', 'SEPIA', 'GREEN', 'CLOTH', 'TILE', 'SAND'], off = Math.floor(g.h('co') * 7); for (let i = 0; i < 6; i++) { const u = -16 + i * 5.4 + g.h(i) * 1.6; if (i === 4 && g.h('gap') > 0.4) continue; garment(g, u, H - 8, 7.4, 26 + g.h(i + 7) * 18, c[(off + i * 3) % 7], 3 + g.h(i + 30)); } g.put('boots', -8, 12); g.put('hat', 9, 12); } else { for (const u of [-9, 1, 4]) { g.L(u, H - 8, u - 3, H - 11, BRASS); g.L(u, H - 8, u + 3, H - 11, BRASS); } g.D(2, 12, 7, 1, M('PAPER', 2)); }
      g.P([[-22, 12], [-31, 9], [-31, H - 1], [-22, H - 3]], more(upright(m), -0.6), { n: [-0.4, 0] }); g.P([[22, 12], [33, 8.6], [33, H - 0.6], [22, H - 3]], g.is('mirror') ? M('BRINE', 3, 'glass') : more(upright(m), 0.3), { n: [0.3, 0] }); g.D(-30.4, 38, 1.2, 1.6, BRASS);
    } else { leaf(-20.6, g.is('mirror')); if (aj) { g.R(0.4, 12, 20, H - 15, DARK, { e: 0 }); garment(g, 4, H - 8, 7, 40, 'CLOTH', 3); g.P([[5, 10.6], [20.6, 12], [20.6, H - 3], [5, H - 1.4]], upright(m)); g.P([[8, 16], [17.4, 17], [17.4, 38], [8, 38.4]], more(upright(m), -0.9)); g.D(6, 38, 1.2, 2, BRASS); } else { leaf(0.6, false); g.D(-2.2, 38, 1.3, 2, BRASS); g.D(1.4, 38, 1.3, 2, BRASS); } }
    g.drawer(-20, 4, 40, 7, m, 0); if (g.is('nailed')) { const p = M('SAND', 3, 'wood'); g.P([[-25, 30], [25, 37], [25, 42], [-25, 35]], p); g.P([[-25, 55], [25, 49], [25, 54], [-25, 60]], p); for (const [u, v] of [[-22, 33], [22, 39], [-22, 57.6], [22, 52]]) g.D(u, v, 1, 1, IRON); }
    if (g.h('top') > 0.35) { g.R(-14, H + 3, 20, 7, M('SEPIA', 2.6, 'leather')); g.D(-5, H + 9.6, 4, 1, M('SEPIA', 1)); g.D(-10, H + 3, 1, 7, BRASS); }
  } },
  dresser: { size: [42, 64], states: ['closed', 'drawer', 'ransacked'], cast: [[-20, 2, 40, 30]], art(g) { const m = wood(g, 2.9, 8), H = 33, open = g.is('ransacked') ? [1, 0.5, 0.9] : g.is('drawer') ? [1, 0, 0] : [0, 0, 0]; g.ground(-20, 40); g.P([[-15, H + 4], [15, H + 4], [15, H + 24], [10, H + 29], [-10, H + 29], [-15, H + 24]], m); g.P([[-12.6, H + 5.4], [12.6, H + 5.4], [12.6, H + 23], [9, H + 26.6], [-9, H + 26.6], [-12.6, H + 23]], M('BRINE', 3, 'glass')); g.R(-17, H, 2, 20, m); g.R(15, H, 2, 20, m);
    g.box(-20, 3, 40, H - 4, 17, m); g.R(-20, 0, 3, 4, m); g.R(17, 0, 3, 4, m); for (let i = 2; i >= 0; i--) g.drawer(-18.6, 4.6 + (2 - i) * 9, 37, 8, m, open[i], BRASS, M(['CLOTH', 'OXBLOOD', 'TILE'][i], 4)); g.slab(-21, H, 42, 1.8, 17, m); const z = H + g.rise(H, 17) * 0.4; g.hang(-9, H + 0.6, 18, 3.4, M('CLOTH', 5.2, 'lay')); g.put('photo_frame', -13, z, {}); g.put('music_box', 1, z, { state: 'closed' }); g.put(g.h('v') > 0.5 ? 'bottle' : 'candle', 11, z, { state: 'out' }); if (g.is('ransacked')) { g.hang(-16, 3, 15, 3, M('CLOTH', 5, 'lay')); g.P([[10, 0], [24, 0], [20, 4], [14, 3]], M('OXBLOOD', 3, 'lay')); } } },
  coat_rack: { size: [44, 62], hang: 40, states: ['full', 'one', 'empty', 'hat only'], art(g) { const m = wood(g, 2.8), y = 57; g.R(-21, y, 42, 4, m); for (let i = 0; i < 5; i++) { g.D(-18 + i * 8.6, y - 0.6, 1.4, 2.6, BRASS); } if (g.is('empty')) return; if (g.is('hat')) { g.put('hat', 8, y - 1); return; } if (!g.is('one')) { garment(g, -17.4, y + 0.4, 14, 38, g.pick('color', ['SLATE', 'PINE', 'SEPIA']), 2.8); garment(g, 8.6, y + 0.4, 10, 22, 'OXBLOOD', 3.4); g.put('hat', 17, y - 0.4); } garment(g, -5, y + 0.4, 14.5, 41, g.pick('coat', ['SAND', 'NAVY', 'IRON']), 3); g.L(-8, y - 4, -7, y - 26, M('CLOTH', 4.6), 1.6); g.put('boots', -14, 0, {}); g.L(13, 0, 16, 24, M('IRON', 2), 1.4); g.P([[12, 2], [15, 2], [17.4, 19], [14, 19]], M('IRON', 2.4, 'cloth', { c: 2 })); } },
  suitcase: { size: [28, 20], states: ['closed', 'open', 'empty'], art(g) { const m = M(g.pick('color', ['SEPIA', 'OXBLOOD', 'PINE', 'SAND']), 2.8, 'leather'); if (!g.is('closed')) { g.ground(-13, 26); g.P([[-13, 5], [13, 5], [14.6, 21], [-11.4, 21]], more(m, -0.5)); g.P([[-11.4, 6.4], [11.6, 6.4], [12.8, 19.6], [-10, 19.6]], M('SAND', 3.4, 'stripe', { c: 3, r2: 'SAND', t2: 4 })); g.R(-13, 0, 26, 6, m); if (!g.is('empty')) { g.P([[-11, 5.6], [-8, 9], [-3, 7.6], [1, 9.6], [7, 8], [11, 5.6]], M('CLOTH', 4.6, 'lay')); g.P([[1, 5.6], [3, 9], [9, 8.4], [11, 5.6]], M('OXBLOOD', 3.4, 'lay')); g.hang(-7, 6, 5, 4, M('NAVY', 3)); } } else { g.ground(-13, 26); g.box(-13, 0, 26, 17, 7, m); g.L(-3, 18.6, 3, 18.6, M('SEPIA', 1.6), 1); g.D(-3.4, 17, 1, 1.6, BRASS); g.D(2.6, 17, 1, 1.6, BRASS); g.R(-9.4, 0, 2.2, 17, more(m, -1)); g.R(7.2, 0, 2.2, 17, more(m, -1)); g.D(-8.8, 11, 1.1, 1.8, BRASS); g.D(7.8, 11, 1.1, 1.8, BRASS); g.R(-4.6, 4, 6, 3.6, PAPER); g.R(2, 9, 4, 3, M('OXBLOOD', 4)); } for (const [u, v] of [[-13, 0], [11, 0]]) g.R(u, v, 2, 2, BRASS, { e: 0.5 }); } },
  trunk: { size: [42, 26], states: ['closed', 'open', 'chained'], cast: [[-20, 0, 40, 18]], art(g) { const m = M(g.pick('color', ['PINE', 'NAVY', 'SEPIA', 'OXBLOOD']), 2.6, 'paint', { c: 12 }), b = M('TIMBER', 3.6, 'wood'); g.ground(-20, 40); if (g.is('open')) { g.P([[-20, 16], [20, 16], [22, 34], [-18, 34]], more(m, -1.2)); g.P([[-18, 17], [18, 17], [20, 32], [-16, 32]], M('CREAM', 3, 'floral', { r2: 'OXBLOOD', t2: 3.4 })); g.R(-20, 0, 40, 16, m); g.D(-19, 15, 38, 1.6, DARK); g.P([[-16, 15.6], [-10, 19.6], [-2, 17.4], [4, 20.4], [13, 17], [16, 15.6]], M('CLOTH', 4.4, 'lay')); g.put('book', 8, 17); } else { g.box(-20, 0, 40, 14, 17, m); g.P([[-20, 14.6], [20, 14.6], [20, 18], [17, 21.6], [-17, 21.6], [-20, 18]], m, { round: 'y' }); g.D(-20, 14, 40, 0.9, M('INK', 1)); }
    for (const u of [-14, 11]) g.R(u, 0, 3, g.is('open') ? 16 : 21, b); g.R(-20, 0, 40, 1.8, b); for (const u of [-20, 17.6]) { g.R(u, 0, 2.4, 3, BRASS); g.R(u, 11.6, 2.4, 2.6, BRASS); } g.R(-2.4, 9.6, 5, 6, BRASS); g.D(-0.4, 11, 1, 2, DARK); g.L(-20, 8, -21, 5.4, M('SEPIA', 2), 1.4); if (g.is('chained')) { for (let i = 0; i < 20; i++) { g.D(-20 + i * 2, 6 + i * 0.5, 1.5, 1.2, STEEL, { t: i % 2 ? -1 : 0.4 }); g.D(-20 + i * 2, 16 - i * 0.5, 1.5, 1.2, STEEL, { t: i % 2 ? 0.4 : -1 }); } g.R(-2.6, 8, 5.4, 5, BRASS); g.L(-1.4, 13, 1.6, 15, STEEL, 1); } } },
  cardboard_box: { size: [26, 20], states: ['closed', 'open', 'stack', 'crushed', 'wet'], cast: [[-11, 0, 22, 14]], art(g) { const m = M('SAND', g.is('wet') ? 2 : 3, 'card'), one = (/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ w, /** @type {number} */ h, /** @type {boolean} */ op) => { const s = g.sd(undefined) || 1; if (op) { g.R(u, v, w, h, m); g.P([[u, v + h], [u + w, v + h], [u + w - 1, v + h + 2], [u + 1, v + h + 2]], DARK); g.P([[u, v + h], [u - 4, v + h - 2], [u - 3, v + h + 1.6], [u + 1, v + h + 2]], more(m, 0.6)); g.P([[u + w, v + h], [u + w + 4.4, v + h + 3], [u + w + 3, v + h + 5], [u + w - 1, v + h + 2]], more(m, 0.9)); } else { g.box(u, v, w, h, 13, m, { side: s }); g.D(u + w * 0.44, v + h * 0.6, 2.4, h * 0.4, M('SAND', 4.6)); g.P([[u + w * 0.44, v + h], [u + w * 0.44 + 2.4, v + h], [u + w * 0.44 + 2.6, v + h + g.rise(v + h, 13)], [u + w * 0.44 + 1, v + h + g.rise(v + h, 13)]], M('SAND', 5), { e: 0 }); } g.D(u + w * 0.12, v + h * 0.3, w * 0.25, 0.8, M('INK', 2)); g.D(u + w * 0.12, v + h * 0.3 + 1.5, w * 0.16, 0.8, M('INK', 2)); };
    g.ground(-11, 23); if (g.is('crushed')) { g.P([[-12, 0], [11, 0], [13, 7], [4, 9], [-2, 6], [-11, 10]], m); g.L(-2, 6, 0, 1, more(m, -1.6)); g.L(4, 9, 7, 2, more(m, -1.4)); g.P([[-11, 10], [-16, 12], [-15, 8]], more(m, 0.6)); return; } if (g.is('stack')) { one(-13, 0, 24, 14, false); one(-9, 14, 18, 11, false); one(-6, 25, 15, 9, g.h('o') > 0.4); return; } one(-11, 0, 22, 13 + g.h('h') * 3, g.is('open')); if (g.is('open')) { g.put('teddy', -4, 10 + g.h('h') * 3, { state: '' }); g.R(-11, 0, 22, 13 + g.h('h') * 3, m); g.D(-7, 4, 6, 0.8, M('INK', 2)); } if (g.is('wet')) g.D(-10.6, 0, 21, 4, M('SEPIA', 2)); } },
};
Object.assign(BIG, /** @type {typeof BIG} */ ({
  // ---- kitchen and wash-house
  stove: { size: [50, 62], states: ['lit', 'cold', 'open', 'smoking'], cast: [[-20, 2, 40, 26]], art(g) { // a cast-iron range: fire box, oven, hot plate, warming shelf, pipe
    const m = M('IRON', 2.4, 'iron'), ni = M('STEEL', 4, 'metal'), H = 27, lit = !g.is('cold'), up = g.rise(H, 20), x = g.sx(20); g.ground(-21, 42); for (const u of [-20, 16]) g.P([[u + 1, 0], [u + 3, 0], [u + 4, 5], [u, 5]], m);
    g.R(-15 + x, H, 7, 60, more(m, 0.2), { round: 'x' }); for (const v of [H + 14, H + 31]) g.R(-15.6 + x, v, 8.2, 1.4, more(m, 0.9)); // the pipe
    g.R(-20 + x * 0.8, H + up, 40, 19, m); g.R(-20 + x * 0.8, H + up + 18, 40, 1.4, ni); g.slab(-21 + x * 0.8, H + up + 15, 42, 1.6, 7, m); g.put('jar', 10 + x * 0.8, H + up + 15.4, { state: 'buttons' }); g.put('alarm_clock', 2 + x * 0.8, H + up + 15.4); g.hang(-3 + x * 0.8, H + up + 14, 9, 10, M(g.pick('color', ['CLOTH', 'OXBLOOD']), 4.4, 'check', { r2: 'OXBLOOD', t2: 3.4, c: 2 }));
    g.box(-20, 4, 40, H - 6, 20, m); g.slab(-22, H, 44, 2.2, 20, more(m, 0.4), more(m, 0.9)); g.D(-22, H - 1.4, 44, 0.8, ni);
    for (const u of [-9, 5]) g.E(u + x * 0.5, H + up * 0.5, 5, Math.max(0.8, up * 0.3), more(m, -1.4), { e: 0 });
    g.R(-18.6, 14, 11, 9, m, { e: 1.2 }); if (lit) for (let i = 0; i < 4; i++) g.D(-17 + i * 2.4, 16, 1.2, 5, M('FLAME', 2), { emis: 150 }); else for (let i = 0; i < 4; i++) g.D(-17 + i * 2.4, 16, 1.2, 5, DARK); g.R(-18.6, 5.4, 11, 6.6, m, { e: 1 }); g.D(-14, 8.4, 3, 1, ni);
    if (g.is('open')) { g.R(-5, 6, 23, 16.4, DARK, { e: 0 }); g.D(-4, 13, 21, 0.9, ni); g.put('bread', 6, 13); g.P([[-6, 6], [19, 6], [20, 2], [-7, 2]], m, { n: [0, -0.6] }); } else { g.R(-5, 6, 23, 16.4, m, { e: 1.2 }); g.R(-2, 9, 17, 10, more(m, -0.4), { e: 0.6 }); g.D(-3.6, 20.6, 20, 1, ni); g.text(g.k > 0.95 ? 'HELM' : '', 6.6, 16, M('STEEL', 5)); }
    g.put('kettle', -9, H + up * 0.35, { state: lit ? 'iron' : 'iron' }); if (g.h('p') > 0.35) g.put('pot', 7, H + up * 0.4, { state: 'closed' }); g.R(21, 0, 12, 7, M('SEPIA', 2.4, 'wicker')); for (let i = 0; i < 3; i++) g.E(23.4 + i * 3.6, 7.6 + (i % 2), 2, 2, M('SAND', 3.4)); g.L(-24, 0, -22, 20, IRON, 1);
  }, live(q, t, s) { if (/cold/.test(s.state)) return; q.steam(-2, 41, t, 1.1); for (let i = 0; i < 4; i++) { const a = q.n(i, Math.floor(t * 7)); q.r(-17 + i * 2.4, 16, 1.2, 1.4 + a * 3, 'FLAME', a > 0.5 ? 3 : 2, 150); } if (/smoking/.test(s.state)) for (let i = 0; i < 3; i++) q.steam(-14 + i * 12, 46 + i * 4, t + i * 1.3, 2); }, lights: (s) => (/cold/.test(s.state) ? [] : [{ kind: 'glow', u: -13, v: 16, radius: 84, color: 'fire', k: 0.95, flicker: 'flame' }]) },
  cooker: { size: [28, 46], states: ['off', 'on', 'open', 'greasy'], cast: [[-12, 1, 24, 30]], art(g) { const m = M(g.pick('color', ['CREAM', 'STEEL', 'GREEN']), 4.4, 'enamel'), H = 32, up = g.rise(H, 20), x = g.sx(20); g.ground(-12, 24); g.R(-12 + x, H + up, 24, 12, m); g.R(-11 + x, H + up + 8, 10, 2, PAPER); g.slab(-12 + x, H + up + 12, 24, 1.2, 6, m); g.put('jar', -7 + x, H + up + 12); g.put(g.h('b') > 0.5 ? 'thermos' : 'milk', 5 + x, H + up + 12);
    g.box(-12, 3, 24, H - 4, 20, m); g.R(-11, 0, 22, 3, DARK, { e: 0 }); g.slab(-12.6, H, 25.2, 1.6, 20, m, M('IRON', 2.4, 'iron')); for (const u of [-6, 6]) g.R(u - 4 + x * 0.4, H + up * 0.4, 8, 1, M('IRON', 1.4)); for (let i = 0; i < 4; i++) { g.E(-9 + i * 5, H - 4, 1.4, 1.4, M('IRON', 2)); g.D(-9.3 + i * 5, H - 4, 0.7, 1.4, CHINA); }
    if (g.is('open')) { g.R(-10, 6, 20, 18, DARK); g.D(-9, 14, 18, 0.8, STEEL); g.put('cake', 0, 14.4); g.P([[-10.4, 6], [10.4, 6], [11.4, 1], [-11.4, 1]], m, { n: [0, -0.6] }); } else { g.R(-10, 6, 20, 18, m); g.R(-7, 10, 14, 9, M('IRON', 1, 'glass')); g.D(-8, 22, 16, 1.2, STEEL); }
    g.put('kettle', -5 + x * 0.4, H + up * 0.45, { state: 'enamel' }); if (g.is('on')) g.put('pan', 5 + x * 0.4, H + up * 0.4); if (g.is('greasy')) { g.hang(-9, H - 1, 5, 9, M('SEPIA', 2)); g.hang(4, H - 1, 3, 14, M('SEPIA', 2)); } g.hang(5, 23, 7, 9, M('OXBLOOD', 3.6, 'check', { r2: 'CLOTH', t2: 5, c: 2 }));
  }, live(q, t, s) { if (!/on\b/.test(s.state)) return; for (let i = 0; i < 5; i++) q.r(-9 + i * 1.7, 33, 1, 1.4 + q.n(i, Math.floor(t * 9)), 'TAB_GLOW', 2, 130); q.steam(2, 42, t, 1.2); }, lights: (s) => (/^on/.test(s.state) ? [{ kind: 'glow', u: -4, v: 34, radius: 50, color: 'tab', k: 0.6 }] : []) },
  sink: { size: [52, 46], states: ['dripping', 'dry', 'full', 'dishes'], cast: [[-25, 2, 50, 28]], art(g) { const m = M('SALT', 2, 'enamel'), w = M(g.pick('color', ['CREAM', 'GREEN', 'TILE']), 3.4, 'paint', { c: 9 }), H = 31, x = g.sx(18), up = g.rise(H, 18); g.ground(-25, 50);
    g.R(-25 + x, H + up, 50, 12, M(g.pick('tile', ['TILE', 'GREEN', 'CREAM']), 4, 'tile', { c: 5 }), { e: 0.4 }); for (const u of [-3, 5]) { g.L(u + x, H + up + 2, u + x, H + up + 10, BRASS, 1); g.D(u - 1 + x, H + up + 5, 3, 1.2, BRASS); } g.L(-3 + x, H + up + 6.6, 5 + x, H + up + 6.6, BRASS, 1); g.L(1 + x, H + up + 6, 1 + x * 0.6, H + up + 2, BRASS, 1.2); g.D(0.6 + x * 0.6, H + up + 1.2, 1.4, 1.4, BRASS);
    g.R(-25, 2, 16, H - 4, w); g.panel(-22.6, 5, 11, 20, w); g.D(-11.4, 15, 1.2, 1.6, BRASS); g.R(-9, 2, 34, H - 12, DARK, { e: 0 }); g.L(1, 2, 1, 20, M('IRON', 3), 2); g.put('bucket', 15, 1, { state: 'empty' }); g.hang(-9, H - 9, 15, 18, M(g.pick('curtain', ['OXBLOOD', 'CREAM', 'NAVY']), 3.8, 'cloth', { c: 3 })); g.L(-9, H - 9.4, 25, H - 9.4, BRASS);
    g.slab(-26, H, 20, 2, 18, M('TIMBER', 3.4, 'wood')); g.R(-7, H - 9, 32, 9, m, { e: 1 }); g.P([[-7, H], [25, H], [25 + x, H + up], [-7 + x, H + up]], m, { n: [0, -0.8] }); g.P([[-4.6, H + up * 0.2], [22.6, H + up * 0.2], [22 + x * 0.8, H + up * 0.84], [-4 + x * 0.8, H + up * 0.84]], g.is('full') ? M('BRINE', 3.4) : M('STEEL', 2.6), { n: [0, 0.4], e: 0 }); g.D(-1, H - 9, 1, 8, M('RUST', 4));
    if (g.is('dishes') || g.h('d') > 0.6) { g.put('plate', -17, H + 1, { state: 'stack' }); g.put('cup', -12, H + 1, { state: 'empty' }); g.put('pot', 10, H + up * 0.3, { state: 'open' }); } else { for (let i = 0; i < 4; i++) g.E(-21 + i * 2.6, H + up * 0.5 + 4, 1, 4, CHINA); g.L(-23, H + up * 0.5 + 1, -11, H + up * 0.5 + 1, STEEL); } g.D(18 + x * 0.6, H + up, 3, 1.8, M('SAND', 4)); g.hang(21, H - 1, 5, 9, M('CLOTH', 4.6, 'lay'));
  }, live(q, t, s) { if (!/dripping|full/.test(s.state)) return; const c = (t % 1.7) / 0.34, x = (s.side ?? 0) * 2.8; if (c < 1) q.r(1 + x, 38 - c * c * 5, 1, 1.4, 'RAIN', 3, 50); else if (c < 1.5) { q.r(-0.6 + x, 33.4, 1, 1, 'RAIN', 2, 30); q.r(2.6 + x, 33.4, 1, 1, 'RAIN', 2, 30); } } },
  fridge: { size: [30, 66], states: ['closed', 'open', 'open empty', 'ajar'], cast: [[-13, 0, 26, 60]], art(g) { const m = M(g.pick('color', ['CREAM', 'STEEL', 'TILE']), 4.6, 'enamel'), H = 60; g.ground(-13, 26); const s = g.sd(undefined) || 1, sw = 20 * 0.26 * s; g.P([[s * 13, 2], [s * 13 + sw, 2 + g.rise(2, 20)], [s * 13 + sw, H - 2], [s * 13, H - 1]], more(m, -1), { n: [s * 0.7, 0] }); g.R(-12, 0, 24, 3, DARK, { e: 0 });
    const body = [[-13, 3], [13, 3], [13, H - 5], [11, H - 1.6], [7, H], [-7, H], [-11, H - 1.6], [-13, H - 5]];
    if (g.is('open')) { g.P(body, more(m, -0.4)); g.R(-10.6, 5, 21.2, H - 9, M('CLOTH', 5.4), { e: 0, emis: 86 }); g.D(-4, H - 6.6, 8, 1.6, M('SALT', 3), { emis: 190 }); for (const v of [18, 30, 42]) g.D(-10.6, v, 21.2, 0.9, STEEL); if (!g.is('empty')) { const e = { emis: 50 }; g.R(-9, 18.8, 6, 7, M('OXBLOOD', 4), e); g.R(-1, 18.8, 4.4, 8, M('SAND', 4), e); g.put('milk', 7, 18.8); g.put('bowl', -5, 30.8); g.put('jar', 5, 30.8, { state: 'pickles' }); g.R(-9, 42.8, 7, 3, M('SAND', 5), e); g.put('bottle', 4, 42.8); g.R(-9, 6, 18, 6, M('GRASS', 4, 'stone'), e); } else { g.put('bottle', -5, 18.8, { state: 'empty' }); g.D(3, 30.8, 3, 1.2, M('GRASS', 3)); } const d = -s; g.P([[d * 13, 3], [d * 25, 0], [d * 25, H + 1], [d * 13, H - 2]], m, { n: [d * 0.5, 0] }); for (const v of [12, 26, 40]) g.P([[d * 14.4, v], [d * 23.6, v - 1], [d * 23.6, v + 2], [d * 14.4, v + 3]], more(m, 0.6)); }
    else { g.P(body, m, { e: 1.2 }); g.D(-13, 41, 26, 1, more(m, -2)); g.R(-10.4, 26, 1.6, 9, STEEL); g.R(-10.4, 44, 1.6, 7, STEEL); g.text(g.k > 0.95 ? 'NEVE' : '', 4, 55, M('STEEL', 3)); g.R(0, 27, 6, 8, PAPER, { e: 0.4 }); g.D(2, 34, 1.6, 1.6, M('RED', 2)); if (g.h('n') > 0.4) g.P([[7, 20], [11.4, 21], [10.8, 26], [6.4, 25]], M('CREAM', 5)); if (g.is('ajar')) { g.D(12, 4, 1.4, 36, M('SALT', 3), { emis: 140 }); } } if (g.h('t') > 0.3 && !g.is('open')) g.put(g.h('t2') > 0.5 ? 'radio' : 'bread', 0, H, { state: '' });
  }, lights: (s) => (/^open/.test(s.state) ? [{ kind: 'glow', u: 0, v: 34, radius: 120, color: 'cold', k: 1.2 }] : /ajar/.test(s.state) ? [{ kind: 'glow', u: 14, v: 26, radius: 46, color: 'cold', k: 0.8 }] : []) },
  washing_machine: { size: [32, 42], states: ['full', 'empty', 'flooded'], cast: [[-12, 0, 24, 26]], art(g) { const m = M(g.pick('color', ['CREAM', 'GREEN', 'STEEL']), 4.2, 'enamel'); g.ground(-11, 22); for (const u of [-9, 7]) g.R(u, 0, 2, 7, IRON); g.P([[-10, 6], [10, 6], [12, 25], [-12, 25]], m, { round: 'x' }); g.R(-12.6, 24, 25.2, 1.8, STEEL); g.D(-11, 25.4, 22, 1.2, g.is('empty') ? DARK : M('SALT', 2), { n: [0, -0.8] }); g.D(-10.4, 12, 21, 1, STEEL); g.R(6, 24, 3, 9, IRON); g.R(-9, 33, 20, 2.4, STEEL); g.R(-8, 30.4, 18, 2.4, M('PAPER', 3), { round: 'y' }); g.R(-8, 35.4, 18, 2.4, M('PAPER', 3), { round: 'y' }); g.L(12, 34, 15, 29, IRON, 1); g.D(14, 27, 2, 2.4, M('TIMBER', 3)); if (!g.is('empty')) { g.P([[-6, 33.6], [4, 33.6], [3, 26], [1, 22], [-5, 25]], M('CLOTH', 4.6, 'cloth', { c: 3 })); g.put('basket', 24, 0, { state: 'laundry' }); } if (g.is('flooded')) { g.P([[-20, -2], [24, -2], [20, 1.4], [-16, 1.4]], M('BRINE', 3), { n: [0, -0.8] }); g.D(-10, 0.4, 12, 1, M('SALT', 3)); } } },
  ironing_board: { size: [50, 34], states: ['shirt', 'empty', 'burnt'], art(g) { const m = M('TIMBER', 3.4, 'wood'); g.ground(-14, 28); g.L(-15, 0, 12, 27, m, 1.2); g.L(14, 0, -12, 27, more(m, -0.6), 1.2); g.P([[-24, 28], [20, 28], [24, 30], [20, 31.4], [-20, 31.4], [-24, 30.4]], M('CLOTH', 4.6, 'lay')); g.D(-23, 27.2, 43, 1, M('CLOTH', 3)); if (!g.is('empty')) { const c = M(g.pick('color', ['TILE', 'CREAM', 'OXBLOOD']), 4, 'lay'); g.hang(-12, 31, 22, 11, c); g.P([[-12, 31], [10, 31], [8, 32.6], [-10, 32.6]], more(c, 0.6)); if (g.is('burnt')) { g.D(-3, 23, 5, 6, M('SEPIA', 1)); } } g.P([[13, 31.4], [21, 31.4], [19, 34], [14, 34.4]], STEEL); g.L(14, 36.4, 19, 36.4, DARK, 1); g.D(14, 34, 1, 2.4, IRON); } },
  radiator: { size: [30, 26], states: ['', 'leaking'], art(g) { const m = M(g.pick('color', ['CREAM', 'STEEL', 'GREEN']), 3.8, 'enamel'); for (let i = 7; i >= 0; i--) { const u = -14 + i * 3.6; g.R(u, 3, 3, 20 + (i === 0 || i === 7 ? 0 : 0.8), m, { round: 'x' }); g.D(u + 2.8, 4, 0.9, 18, more(m, -2)); } g.D(-14, 7, 28.4, 1, more(m, -0.7)); g.D(-14, 18, 28.4, 1, more(m, 0.5)); for (const u of [-13.6, 11.4]) g.D(u, 0, 2, 3, m); g.L(14.6, 5, 17, 5, IRON, 1); g.L(17, 5, 17, -0.4, IRON, 1); g.R(14.6, 4, 2.4, 2.6, BRASS); if (g.h('s') > 0.4) g.hang(-9, 24.4, 9, 8, M('CLOTH', 4.4, 'lay')); if (g.is('leaking')) g.P([[8, -1.6], [24, -1.6], [20, 1], [11, 1]], M('BRINE', 3), { n: [0, -0.8] }); } },
  heater: { size: [18, 17], states: ['on', 'off'], art(g) { const m = M(g.pick('color', ['GREEN', 'STEEL', 'IRON']), 3, 'enamel'), on = !g.is('off'); g.ground(-8, 16); g.R(-7.6, 0, 2, 2, IRON); g.R(5.6, 0, 2, 2, IRON); g.R(-8.6, 2, 17.2, 13, m); g.R(-7, 3.6, 14, 9.6, more(STEEL, on ? 0.4 : -1), { e: 0, emis: on ? 24 : 0 }); for (const v of [5.4, 9.6]) g.D(-6.4, v, 12.8, 1.5, on ? M('FLAME', 2) : M('CREAM', 3), { emis: on ? 180 : 0 }); for (let i = 0; i < 4; i++) g.D(-6 + i * 3.8, 3.6, 0.7, 9.6, IRON); g.L(-8, 1, -13, 0, IRON); }, lights: (s) => (/off/.test(s.state) ? [] : [{ kind: 'glow', u: 0, v: 8, radius: 92, color: 'fire', k: 0.9 }]) },
  fireplace: { size: [58, 62], states: ['lit', 'embers', 'cold', 'boarded'], cast: [[-27, 0, 54, 42]], art(g) { const b = M(g.pick('color', ['BRICK', 'STONE', 'BRICK']), 3.4, 'brick'), m = wood(g, 2.8), H = 42; g.ground(-31, 62); g.P([[-32, 0], [32, 0], [29, 3], [-29, 3]], M('STONE', 3, 'stone'), { n: [0, -0.7] }); g.R(-27, 1, 54, H, b); g.P([[-15, 2], [15, 2], [15, 23], [11, 27], [-11, 27], [-15, 23]], SOOT); g.P([[-18, 23], [-12, 29], [12, 29], [18, 23], [15, 23], [11, 26.4], [-11, 26.4], [-15, 23]], more(b, -1, { x: 'stone' }));
    if (g.is('boarded')) { for (let i = 0; i < 5; i++) g.R(-15.6, 2 + i * 5.2, 31, 4.8, M('SAND', 2.6, 'wood'), { e: 0.9 }); g.D(-13, 5, 1, 1, IRON); g.D(12, 15, 1, 1, IRON); } else { const em = g.is('embers'); g.R(-11, 3, 22, 1, IRON); for (let i = 0; i < 5; i++) { g.R(-9.4 + i * 4, 3, 0.9, 6 + (i % 2), IRON); } g.R(-9, 4, 17, 3.2, M('TIMBER', g.is('cold') ? 1.4 : 2), { round: 'y' }); g.P([[-7, 7], [6, 9], [7, 11], [-6, 9.4]], M('TIMBER', g.is('cold') ? 1.4 : 2)); if (!g.is('cold')) for (let i = 0; i < 7; i++) g.D(-8 + i * 2.3, 4 + (i % 3), 1.6, 1, M('FLAME', em ? 1 : 2), { emis: em ? 110 : 160 }); else g.P([[-12, 2], [11, 2], [6, 4.4], [-5, 5]], M('STEEL', 2.4, 'stone')); }
    g.R(-29, H, 58, 3.4, m); const H2 = H + 3.4; g.slab(-31, H2 + 1.4, 62, 1.6, 9, m); g.put('alarm_clock', 0, H2 + 1.8, { time: g.s.time }); g.put('candle', -23, H2 + 1.8, { state: 'out' }); g.put('photo_frame', -12, H2 + 1.8, { state: 'couple' }); g.put(g.h('v') > 0.5 ? 'vase' : 'bottle', 14, H2 + 1.8, {}); g.put('letter', 23, H2 + 1.8, { state: 'standing' }); g.L(27, 2, 29.6, 24, IRON, 1); g.L(30, 2, 30.6, 21, BRASS, 1); if (g.h('so') > 0.4) for (let i = 0; i < 2; i++) g.R(-20 + i * 5, 33, 3.6, 8, M(i ? 'OXBLOOD' : 'CLOTH', 3.8, 'lay'));
  }, live(q, t, s) { if (/lit/.test(s.state)) FIRE(q, -9, 6, 18, 14, t); else if (/embers/.test(s.state)) for (let i = 0; i < 5; i++) if (q.n(i, Math.floor(t * 3)) > 0.5) q.r(-7 + i * 3, 5 + (i % 2), 1.4, 1, 'FLAME', 3, 170); }, lights: (s) => (/lit/.test(s.state) ? [{ kind: 'glow', u: 0, v: 11, radius: 190, color: 'fire', k: 1.5, flicker: 'flame' }] : /embers/.test(s.state) ? [{ kind: 'glow', u: 0, v: 8, radius: 86, color: 'fire', k: 0.9, flicker: 'flame' }] : []) },
  toilet: { size: [24, 62], states: ['', 'broken'], art(g) { const m = M('SALT', 2, 'enamel'); g.ground(-6, 14); g.R(-11, 48, 14, 9, M(g.h('c') > 0.5 ? 'SALT' : 'IRON', 2.2, 'enamel')); g.R(-5.4, 20, 2, 28, M('STEEL', 3, 'metal'), { round: 'x' }); g.L(2, 49, 5, 36, STEEL); g.D(4.4, 33, 1.6, 3, M('TIMBER', 3)); g.P([[-4, 0], [6, 0], [4.6, 6], [8.6, 14], [-7, 14], [-4, 6]], m, { round: 'x' }); g.R(-7.6, 13.6, 17, 1.8, M('TIMBER', 2.4, 'wood')); if (g.is('broken')) { g.L(-3, 12, 2, 5, M('INK', 1)); g.P([[10, 0], [16, 0], [14, 3]], m); } else g.P([[-7.6, 15], [-4.4, 15.4], [-6, 27], [-9, 26]], M('TIMBER', 2.4, 'wood')); g.R(13, 20, 5, 4, PAPER, { round: 'y' }); } },
  bathtub: { size: [66, 34], states: ['full', 'empty', 'curtain', 'overflowing', 'murky'], lie: 8, cast: [[-28, 4, 56, 12]], art(g) { const m = M('SALT', 2.2, 'enamel'), up = g.rise(21, 24), x = g.sx(24) * 0.5; g.ground(-25, 50); for (const u of [-25, 21]) { g.P([[u, 0], [u + 3, 0], [u + 4, 5], [u - 1, 5]], BRASS); } g.P([[-31 + x, 21], [31 + x, 21], [29 + x, 21 + up], [-29 + x, 21 + up]], more(m, 0.4), { n: [0, -0.8] }); g.P([[-28 + x, 21 + up * 0.2], [28 + x, 21 + up * 0.2], [27 + x, 21 + up * 0.8], [-27 + x, 21 + up * 0.8]], g.is('empty') ? M('STEEL', 2.6) : g.is('murky') ? M('RUST', 2.4) : M('AQUA', 3.6), { e: 0, n: [0, -0.5] }); g.P([[-31, 19], [31, 19], [27, 8], [22, 4], [-22, 4], [-27, 8]], m, { e: 1.2 }); g.R(-32, 19, 64, 2.4, more(m, 0.5), { round: 'y' }); g.D(-24, 5, 40, 2, M('CREAM', 3)); g.L(26 + x, 22, 26 + x, 31, BRASS, 1.2); g.L(26 + x, 31, 21 + x, 31, BRASS, 1); g.L(21 + x, 31, 21 + x, 28.6, BRASS, 1); g.D(24 + x, 32, 5, 1, BRASS); g.hang(-20, 21.6, 10, 13, M(g.pick('color', ['CLOTH', 'OXBLOOD', 'TILE']), 4, 'stripeX', { c: 4, r2: 'CLOTH', t2: 5 })); if (g.is('curtain')) { g.L(-30, 70, 30, 70, BRASS, 1); g.hang(-30, 70, 34, 60, M('CREAM', 4, 'cloth', { c: 5 })); } if (g.is('overflowing')) { g.hang(-6, 21, 16, 19, M('BRINE', 4)); g.P([[-36, -2], [34, -2], [28, 1.4], [-30, 1.4]], M('BRINE', 3), { n: [0, -0.8] }); } }, live(q, t, s) { if (/overflowing/.test(s.state)) { for (let i = 0; i < 6; i++) { const v = 20 - ((t * 26 + i * 7) % 20); q.r(-5 + i * 2.5, v, 1, 2.4, 'RAIN', 2 + (i & 1), 30); } } } },
  washstand: { size: [26, 62], states: ['', 'cracked'], art(g) { const m = M('SALT', 2.2, 'enamel'), H = 29; g.ground(-5, 10); g.P([[-3.6, 0], [3.6, 0], [2.6, 18], [-2.6, 18]], m, { round: 'x' }); g.P([[-12, H], [12, H], [9, 21], [4, 18], [-4, 18], [-9, 21]], m); g.slab(-12.6, H + 1, 25.2, 1.8, 14, m); g.D(-8, H + 1.6, 16, 0.9, M('STEEL', 2.4)); for (const u of [-5, 4]) { g.R(u, H + 2, 1.6, 3, BRASS); } g.L(0, H + 2, 0, H + 6, BRASS, 1); g.R(-9, H + 15, 18, 23, wood(g, 3)); g.R(-7.4, H + 16.6, 14.8, 19.6, M('BRINE', 3, 'glass')); if (g.is('cracked')) { g.L(-7, H + 34, 1, H + 26, M('SALT', 3)); g.L(1, H + 26, 7, H + 30, M('SALT', 3)); g.L(1, H + 26, -1, H + 17, M('SALT', 3)); g.L(1, H + 26, 6, H + 18, M('SALT', 3)); } g.slab(-9, H + 11, 18, 1, 5, m); g.R(-6, H + 11.4, 2.6, 4, M('BRINE', 3.6, 'glass')); g.L(-4.6, H + 12, -3.4, H + 18, M('OXBLOOD', 4)); g.R(3, H + 11.4, 2.4, 2.4, M('SAND', 4)); g.hang(9, H - 2, 6, 15, M(g.pick('color', ['CLOTH', 'TILE', 'SAND']), 4.4, 'lay')); g.L(9, H - 2, 15, H - 2, STEEL); } },

  // ---- on walls, in walls, over floors
  mirror: { size: [26, 58], states: ['whole', 'cracked', 'papered', 'covered', 'handprint', 'wall'], art(g) { const m = wood(g, 2.8), wall = g.is('wall') || g.s.hang, b = wall ? 34 : 6; if (!wall) { g.ground(-12, 24); g.L(-11.6, 0, -11.6, 40, m, 1.6); g.L(11.6, 0, 11.6, 40, m, 1.6); g.L(-15, 0.4, -8, 0.4, m, 1.4); g.L(8, 0.4, 15, 0.4, m, 1.4); g.L(-11, 5, 11, 5, m, 1); g.E(-11.6, 41.4, 1.6, 1.6, m); g.E(11.6, 41.4, 1.6, 1.6, m); } const h = wall ? 30 : 50, S = (/** @type {number} */ q) => [[-10 + q, b + q], [10 - q, b + q], [10 - q, b + h - 6], [7 - q * 0.6, b + h - 1 - q], [-7 + q * 0.6, b + h - 1 - q], [-10 + q, b + h - 6]];
    if (g.is('covered')) { g.P([[-12, b - 2], [12, b - 1], [11, b + h - 2], [5, b + h + 1], [-6, b + h + 1], [-11, b + h - 3]], M('CLOTH', 4, 'cloth', { c: 5 })); return; } g.P(S(0), m); g.P(S(1.8), M('BRINE', 2.8, 'glass'), { e: 0.5 }); g.D(-7, b + 3, 14, h * 0.2, M('BRINE', 1.6)); if (g.is('papered')) { g.P([[-7.6, b + 4], [7.6, b + 3], [7, b + h - 6], [-7, b + h - 4]], M('SEPIA', 3.4, 'card')); for (const [u, v] of [[-8, b + 5], [5.6, b + h - 9], [-7.6, b + h - 8], [6, b + 5]]) g.D(u, v, 3, 1.8, M('PAPER', 3)); }
    if (g.is('cracked')) { const c = M('SALT', 3); g.L(-2, b + h * 0.55, -8, b + h * 0.8, c); g.L(-2, b + h * 0.55, 6, b + h * 0.86, c); g.L(-2, b + h * 0.55, 8, b + h * 0.4, c); g.L(-2, b + h * 0.55, -5, b + 3, c); g.L(-2, b + h * 0.55, -8, b + h * 0.4, c); g.P([[-2, b + h * 0.55], [8, b + h * 0.4], [7, b + h * 0.2], [1, b + h * 0.3]], DARK); g.P([[5, 0], [9, 0], [8, 1.6]], M('BRINE', 5)); g.D(-3, 0, 2, 1, M('BRINE', 5)); } if (g.is('handprint')) { const c = M('SALT', 1), v = b + h * 0.34; g.R(-2.6, v, 5, 4.6, c, { e: 0 }); for (let i = 0; i < 4; i++) g.D(-2.8 + i * 1.5, v + 4.6, 0.9, 3.4 - Math.abs(i - 1.4) * 0.5, c); g.L(2.6, v + 1, 4.8, v + 3.4, c, 1); g.hang(-1.6, v, 1, 5, c); } } },
  rug: { size: [74, 8], states: ['flat', 'rolled', 'folded back', 'stained'], art(g) { const c = g.pick('color', ['OXBLOOD', 'NAVY', 'PINE', 'SEPIA']), m = M(c, 3, 'lay'), d = 34, lo = -1.6, hi = g.rise(0, d) * 0.9 - 1.2, x = g.sx(d); if (g.is('rolled')) { g.ground(-34, 68); g.R(-34, 0, 68, 7, m, { round: 'y' }); g.E(34, 3.5, 2, 3.5, M(c, 4)); g.E(34, 3.5, 1, 1.8, DARK); for (const u of [-20, 16]) g.D(u, 0, 1.2, 7.4, M('SAND', 3)); return; }
    const at = (/** @type {number} */ u, /** @type {number} */ q) => [u + x * q, lo + (hi - lo) * q], band = (/** @type {number} */ a, /** @type {number} */ b, /** @type {number} */ p, /** @type {number} */ q, /** @type {Mat} */ mm) => g.P([at(a, p), at(b, p), at(b, q), at(a, q)], mm, { n: [0, -0.85], e: 0 }), R0 = g.is('folded') ? 8 : 36; g.pb.brush({ mat: NO_RIM }); band(-36, R0, 0, 1, m); band(-32, R0 - 3, 0.14, 0.86, M('SAND', 3)); band(-30, R0 - 5, 0.24, 0.76, more(m, -0.8)); for (let i = 0; i < 5; i++) { const u = -24 + i * 12; if (u + 5 < R0 - 5) { band(u, u + 6, 0.36, 0.64, M('SAND', 3)); band(u + 2, u + 4, 0.44, 0.56, m); } } for (let i = 0; i < 9; i++) { const q = at(-36, i / 8); g.D(q[0] - 1.6, q[1], 1.6, 0.6, M('SAND', 4)); }
    if (g.is('folded')) { band(10, 34, 0.12, 0.88, M('TIMBER', 2, 'wood')); band(12, 32, 0.2, 0.8, M('TIMBER', 3.4, 'wood')); g.D(20 + x * 0.5, lo + (hi - lo) * 0.45, 3, 1, IRON); g.P([at(2, 0), at(R0, 0), [R0 + 3 + x * 0.3, 3], [R0 + 3 + x, hi + 3], at(R0, 1), at(3, 1)], M('SEPIA', 3.4, 'lay')); } if (g.is('stained')) band(-8, 10, 0.2, 0.7, M(c, 1)); g.pb.brush({ mat: null }); } },
  curtain: { size: [56, 62], hang: 44, states: ['open', 'closed', 'torn', 'blown'], loop: (s) => (/blown/.test(s.state) ? { hold: 0.2, frames: [0, 0.03, 0.07, 0.1, 0.08, 0.04, 0.01, 0.02].map((sway) => ({ sway })) } : null), art(g) { const c = M(g.pick('color', CLOTHS), 3.4, 'cloth', { c: 5 }), T = 76, B = 8; g.R(-29, T, 58, 1.6, BRASS, { round: 'y' }); g.E(-29.6, T + 0.8, 1.6, 1.6, BRASS); g.E(29.6, T + 0.8, 1.6, 1.6, BRASS); const w = g.is('closed') ? 27 : 13, sw = (g.s.sway ?? 0) * 90; for (const s of [-1, 1]) { const a = s * 27, b = s * (27 - w); if (g.is('closed') || g.is('blown')) g.P([[a, T + 1], [b, T + 1], [b + sw * 0.4, (T + B) / 2], [b + sw, B + sw * 0.5], [a + sw * 0.7, B]], c); else if (g.is('torn') && s > 0) g.P([[a, T + 1], [b, T - 8], [b - 2, 50], [a - 7, 44], [b + 2, 36], [a - 5, 22], [a, 28]], c); else g.P([[a, T + 1], [b, T + 1], [b + s * 1, 48], [a - s * 3.4, 37], [b + s * 3, 24], [b + s * 1.4, B], [a, B]], c); if (!g.is('closed') && !g.is('blown') && !(g.is('torn') && s > 0)) g.P([[a, 36], [a - s * 6, 38.4], [a - s * 6, 36.6], [a, 34]], BRASS); for (let i = 0; i < 4; i++) g.D(a + (b - a) * (i / 4) - 0.5, T, 1.1, 2, BRASS); } } },
  door: { size: [40, 80], states: ['closed', 'ajar', 'open', 'open lit', 'boarded', 'broken', 'chained', 'light under', 'glass'], tween: 'open', wide: 20, art(g) { const fr = M(g.pick('frame', ['TIMBER', 'CREAM', 'SOIL']), 2.8, 'woodY'), paint = g.h('pt') > 0.45, m = paint ? M(g.pick('color', ['GREEN', 'OXBLOOD', 'CREAM', 'NAVY', 'TILE']), 3, 'paint') : upright(wood(g, 2.8)), W = 30, H = 72, a = g.s.open ?? (g.is('open') ? 1 : g.is('ajar') ? 0.3 : g.is('broken') ? 0.25 : 0), lit = g.is('lit') || g.is('light'); g.ground(-19, 38);
    g.R(-19, 0, 4, H + 4, fr); g.R(15, 0, 4, H + 4, fr); g.R(-20, H, 40, 5, { ...fr, x: 'wood' }); g.D(-15, 0, W, 1, M('STONE', 2)); if (a > 0.02) { const e = (/** @type {number} */ n) => ({ e: 0, emis: lit ? n : 0 }), F = lit ? M('BRONZE', 3.6) : M('INK', 0.6);
      g.R(-15, 12, W, H - 12, F, e(62)); g.P([[-15, 0], [15, 0], [15, 12], [-15, 12]], M(lit ? 'TIMBER' : 'INK', lit ? 4 : 1.8, 'wood', { c: 3 }), e(44)); // the far room: its wall and boards
      if (lit) { g.R(-15, 12, W, 2, M('TIMBER', 2), e(20)); g.R(-15, H * 0.72, W, H * 0.28, more(F, -0.7), e(44)); g.D(-15, 36, W, 1, more(F, -1), e(40)); const fx = 1 + g.h('far') * 3; g.R(fx, 40, 10, 12, M('SEPIA', 1.6), e(8)); g.R(fx + 1.4, 41.4, 7.2, 9.2, M('SAND', 4), e(40)); g.R(4, 9, 11, 17, M('SEPIA', 1.4), e(6)); g.D(4, 25, 11, 1.4, M('TIMBER', 4.4), e(40)); g.R(8, 26.4, 2, 5, M('SEPIA', 1), e(6)); g.L(-4, H, -4, 62, DARK); g.P([[-8, 59], [0, 59], [-2.4, 62.6], [-5.6, 62.6]], M('GLOW', 4), e(150)); } else { g.D(-15, 11, W, 1.2, M('INK', 2.4)); g.R(5, 9, 10, 15, M('INK', 1.2), { e: 0.6 }); } }
    // the leaf: hung on the left, it comes toward us as it opens
    const w = W * Math.cos(a * 1.25), dr = a * 4.4, A = (/** @type {number} */ u, /** @type {number} */ v) => { const q = (u + 15) / W; return [-15 + q * w, v + (v / H - 0.35) * dr * q * 1.3 - dr * q * 0.35]; }, Q = (/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ ww, /** @type {number} */ h, /** @type {Mat} */ mm, /** @type {any} */ o = {}) => { if (a < 0.02) g.R(u, v, ww, h, mm, o); else g.P([A(u, v), A(u + ww, v), A(u + ww, v + h), A(u, v + h)], mm, o); };
    Q(-15, 0.6, W, H - 0.8, m, { n: a > 0.1 ? [0.35, 0] : undefined }); const gl = g.is('glass') || g.h('style') > 0.72, pl = more(m, -0.7); if (gl) { Q(-11, 37, 22, 29, M('BRINE', 2.6, 'glass')); Q(-0.7, 37, 1.4, 29, m); Q(-11, 51, 22, 1.4, m); } else for (const u of [-12, 1.6]) { Q(u, 38, 10.4, 29, pl); Q(u + 1.4, 39.4, 7.6, 26, m, { e: 0.4 }); } for (const u of [-12, 1.6]) { Q(u, 6, 10.4, 24, pl); Q(u + 1.4, 7.4, 7.6, 21, m, { e: 0.4 }); } const kn = A(11.6, 33); g.R(kn[0], kn[1], 2.2, 5, BRASS); g.E(kn[0] + 1, kn[1] + 3, 1.3, 1.3, more(BRASS, 0.6), { round: 'ball' }); Q(-14, 1, 28 - a * 3, 4.6, M('BRONZE', 2, 'metal')); if (g.h('num') > 0.6 && g.k > 1) { const q = A(-2, 69); g.D(q[0], q[1] - 1, 4, 2.4, BRASS); } for (const v of [12, 58]) g.D(-15.6, v, 1.4, 4, IRON);
    if (g.is('light')) g.D(-14.6, 0, 29, 1.1, M('GLOW', 3), { emis: 190 }); if (g.is('boarded')) { const p = M('SAND', 2.8, 'wood'); for (const [v, t] of [[14, 3], [32, -4], [52, 2.4]]) { g.P([[-22, v], [22, v + t], [22, v + t + 5.4], [-22, v + 5.4]], p, { t: t > 2.5 ? 0.5 : 0 }); for (const u of [-19, 17]) g.D(u, v + 2 + (u > 0 ? t : 0), 1.1, 1.1, IRON); } } if (g.is('broken')) { g.P([[-4, 30], [4, 34], [6, 46], [0, 52], [-5, 44]], DARK); g.L(0, 52, 2, 61, M('INK', 1)); g.L(-4, 30, -6, 20, M('INK', 1)); g.P([[8, 0], [20, 0], [17, 3], [10, 2]], m); g.P([[-24, 0], [-18, 0], [-20, 4]], m); g.D(15, 30, 3.4, 7, M('SAND', 5)); }
    if (g.is('chained')) { for (let i = 0; i < 13; i++) { g.D(-17 + i * 2.6, 38 - Math.sin(i / 12 * 3.14) * 5, 1.9, 1.5, STEEL, { t: i % 2 ? -1 : 0.4 }); } g.R(-3, 27, 7, 7, BRASS); g.L(-1.4, 34, 2.4, 36, STEEL, 1.2); }
  }, between: (a, b) => { const o = (/** @type {any} */ s) => s.open ?? (/open/.test(s.state) ? 1 : /ajar/.test(s.state) ? 0.3 : 0), p = o(a), q = o(b); return Math.abs(p - q) < 0.1 ? [] : [0.12, 0.32, 0.56, 0.78, 0.94].map((k) => ({ open: p + (q - p) * k, state: /lit/.test(a.state + b.state) ? 'open lit' : 'open' })); }, lights: (s) => (/lit/.test(s.state) ? [{ kind: 'glow', u: 0, v: 34, radius: 150, color: s.light ?? 'lamp', k: 1.2 }, { kind: 'lamp', u: 0, v: 40, radius: 150, angle: 50, color: s.light ?? 'lamp', k: 0.7, scatter: 0.2 }] : /light/.test(s.state) ? [{ kind: 'glow', u: 0, v: 0, radius: 54, color: s.light ?? 'lamp', k: 1, aspect: 0.5 }] : []) },
  window: { size: [40, 50], hang: 52, states: ['night', 'day', 'moon', 'dusk', 'rain', 'lit', 'fog', 'snow', 'dark', 'open', 'broken', 'boarded', 'papered', 'curtained'], art(g) { const fr = M(g.pick('frame', ['CREAM', 'TIMBER', 'SOIL']), 3.6, 'paint'), b = 29, W = 32, H = 42, view = ['day', 'moon', 'dusk', 'rain', 'lit', 'fog', 'snow', 'dark'].find((v) => g.is(v)) ?? 'night', op = g.is('open'); g.R(-W / 2 - 3, b - 1, W + 6, H + 5, fr); pane(g, -W / 2, b + 1, W, H, view); g.R(-W / 2, b + H / 2, W, 1.8, fr, { e: 0.7 }); g.R(-0.8, b + 1, 1.6, H, fr, { e: 0.7 }); if (op) { g.R(-W / 2, b + 1, W, H * 0.4, M('INK', 0.6), { e: 0 }); g.R(-W / 2, b + H * 0.44, W, 1.8, fr); } g.slab(-W / 2 - 5, b, W + 10, 2, 7, fr);
    if (g.is('broken')) { g.P([[2, b + 6], [7, b + 3], [13, b + 8], [10, b + 15], [14, b + 19], [5, b + 17]], M('INK', 0.4)); g.L(7, b + 16, 4, b + 20, M('SALT', 3)); g.L(10, b + 15, 15, b + 12, M('SALT', 3)); g.P([[3, 0], [8, 0], [6, 2]], M('BRINE', 5)); g.D(-4, 0, 2.4, 0.9, M('BRINE', 5)); g.D(12, 0, 1.6, 0.9, M('BRINE', 4)); } if (g.is('boarded')) { const p = M('SAND', 2.6, 'wood'); for (const [v, t] of [[3, 2], [14, -2], [24, 3], [34, 0]]) { g.P([[-W / 2 - 4, b + v], [W / 2 + 4, b + v + t], [W / 2 + 4, b + v + t + 6], [-W / 2 - 4, b + v + 6]], p, { t: t > 1 ? 0.5 : -0.3 }); for (const u of [-W / 2 - 2, W / 2 + 1]) g.D(u, b + v + 2 + (u > 0 ? t : 0), 1, 1, IRON); } } if (g.is('papered')) for (let i = 0; i < 4; i++) g.R(-W / 2 + (i % 2) * 15.5 - 0.5, b + 1 + (i >> 1) * 20, 17, 21.4, M('PAPER', 1.8 + g.h(i) * 1.2, 'paper'), { e: 0.6 });
    if (g.h('sill') > 0.35 && !op) g.put(g.pick('sill', ['vase', 'candle', 'radio', 'bottle', 'jar']), g.h('sx') > 0.5 ? 9 : -8, b + 0.4, {}); const c = M(g.pick('color', CLOTHS), 3.4, 'cloth', { c: 4 }); if (g.is('curtained') || g.h('cu') > 0.45) { const w = g.is('curtained') ? 20 : 9; g.R(-22, b + H + 5, 44, 1.4, BRASS); for (const s of [-1, 1]) g.P([[s * 21, b + H + 6], [s * (21 - w), b + H + 6], [s * (22 - w), b + 22], [s * (g.is('curtained') ? 22 - w : 19), b + 12], [s * (g.is('curtained') ? 22 - w : 18), b - 7], [s * 22, b - 7]], c); } }, lights: (s) => (/day|moon|dusk|lit|snow/.test(s.state) ? [{ kind: 'window', u: 0, v: 50, radius: 150, color: /moon/.test(s.state) ? 'moon' : /dusk/.test(s.state) ? 'amber' : /lit/.test(s.state) ? 'lamp' : 'day', k: 1 }] : []) },
  picture: { size: [30, 26], hang: 60, states: ['landscape', 'portrait', 'ship', 'saint', 'family', 'tilted', 'gone', 'slashed', 'fallen'], art(g) { const f = g.h('f') > 0.5 ? BRASS : wood(g, 2.8), tall = g.is('portrait') || g.is('saint') || g.h('tall') > 0.75, w = tall ? 19 : 28, h = tall ? 25 : 20, fl = g.is('fallen'), b = fl ? 0 : 60 - h / 2; if (g.is('gone')) { g.pb.brush({ mat: NO_RIM }); g.R(-w / 2, b, w, h, M(g.s.wall ?? 'CREAM', 3.6), { e: 0 }); g.pb.brush({ mat: null }); g.D(0, b + h + 2, 1, 1.2, IRON); return; }
    g.tilt = g.is('tilted') ? 0.09 : fl ? 0.16 : 0; if (!fl) { g.L(0, b + h + 4, -w * 0.3, b + h, M('IRON', 2)); g.L(0, b + h + 4, w * 0.3, b + h, M('IRON', 2)); } g.R(-w / 2, b, w, h, f, { e: 1.2 }); const u = -w / 2 + 2.2, v = b + 2.2, W = w - 4.4, H = h - 4.4; if (g.is('portrait') || g.is('saint')) { g.R(u, v, W, H, M(g.is('saint') ? 'BRONZE' : 'SEPIA', g.is('saint') ? 3 : 1.4, 'stone'), { e: 0 }); const c = M(g.is('saint') ? 'NAVY' : 'IRON', 2); g.P([[u + W * 0.1, v], [u + W * 0.9, v], [u + W * 0.66, v + H * 0.42], [u + W * 0.34, v + H * 0.42]], c, { e: 0.4 }); if (g.is('saint')) g.E(u + W / 2, v + H * 0.62, 5, 5, BRASS, { e: 0 }); g.E(u + W / 2, v + H * 0.6, 2.9, 3.7, M('SKIN', 3.6), { e: 0.4 }); g.E(u + W / 2, v + H * 0.72, 3, 2.1, M('HAIR', 1), { e: 0 }); g.D(u + W / 2 - 1.8, v + H * 0.6, 1, 0.9, DARK); g.D(u + W / 2 + 0.9, v + H * 0.6, 1, 0.9, DARK); } else if (g.is('family')) { const s = g.s; g.s = { state: 'family' }; g.portrait(u, v, W, H); g.s = s; }
    else { const sea = g.is('ship') || g.h('sea') > 0.6; g.R(u, v, W, H, M('TILE', 4), { e: 0 }); g.D(u, v + H * 0.62, W, H * 0.2, M('SAND', 4.4)); if (sea) { g.R(u, v, W, H * 0.42, M('SEA', 3.6, 'stone'), { e: 0 }); const c = u + W * 0.55; g.P([[c - 5, v + H * 0.4], [c + 6, v + H * 0.42], [c + 4, v + H * 0.24], [c - 4, v + H * 0.24]], M('TIMBER', 2)); g.P([[c, v + H * 0.44], [c, v + H * 0.9], [c - 4.4, v + H * 0.5]], M('CLOTH', 5)); g.P([[c + 0.8, v + H * 0.44], [c + 0.8, v + H * 0.82], [c + 5, v + H * 0.5]], M('CLOTH', 4)); } else { g.P([[u, v], [u + W, v], [u + W, v + H * 0.5], [u + W * 0.7, v + H * 0.72], [u + W * 0.4, v + H * 0.44], [u + W * 0.15, v + H * 0.6], [u, v + H * 0.5]], M('PINE', 3.4), { e: 0.4 }); g.R(u, v, W, H * 0.28, M('GRASS', 3.6, 'stone'), { e: 0 }); g.D(u + W * 0.6, v + H * 0.2, 3.4, 2.6, M('CREAM', 4.6)); g.D(u + W * 0.6, v + H * 0.36, 3.4, 1, M('OXBLOOD', 3)); } } if (g.is('slashed')) { g.L(u + 2, v + H, u + W - 4, v + 1, DARK, 1); g.P([[u + W * 0.5, v + H * 0.5], [u + W * 0.8, v + H * 0.4], [u + W * 0.7, v + H * 0.1]], M('SAND', 4)); } g.tilt = 0; if (fl) for (let i = 0; i < 4; i++) g.D(-16 + i * 9, 0, 1.6, 0.8, M('BRINE', 5)); } },
  wall_clock: { size: [17, 17], hang: 68, states: ['', 'stopped', 'station', 'cuckoo'], art(g) { if (g.is('cuckoo')) { const m = wood(g, 2.2); g.P([[-7, 60], [7, 60], [7, 70], [10, 70], [0, 79], [-10, 70], [-7, 70]], m); g.E(0, 66, 4, 4, M('CREAM', 4.4)); g.hands(0, 66, 3.6, g.s.time); g.D(-1.4, 71.4, 3, 3, DARK); g.L(-3, 60, -3, 44, BRASS); g.L(3, 60, 3, 50, BRASS); g.E(-3, 43, 1.1, 2.4, M('SEPIA', 2)); g.E(3, 49, 1.1, 2.4, M('SEPIA', 2)); return; } g.E(0, 68, 8, 8, g.is('station') || g.h('m') > 0.5 ? M('IRON', 2.4) : wood(g, 2.8), { round: 'ball' }); g.E(0, 68, 6.3, 6.3, PAPER, { e: 0.6 }); for (let i = 0; i < 12; i++) { const a = (i / 12) * 6.2832; if (g.k > 0.8 || i % 3 === 0) g.D(Math.sin(a) * 5 - 0.5, 68 + Math.cos(a) * 5 - 0.5, 0.9, 0.9, M('INK', i % 3 ? 2 : 0)); } g.hands(0, 68, 5, g.s.time); g.D(-4, 71, 2, 0.8, M('SALT', 3)); if (g.is('stopped')) g.L(-3, 73, 2, 64, M('SALT', 3)); } , live(q, t, s) { if (/stopped|cuckoo/.test(s.state)) return; const a = Math.floor(t) / 60 * 6.2832 * 1; for (const k of [0.35, 0.6, 0.85]) q.r(Math.sin(a) * 5 * k - 0.4, 68 + Math.cos(a) * 5 * k - 0.4, 0.8, 0.8, 'RED', 2); } },
  grandfather_clock: { size: [24, 84], states: ['', 'stopped', 'open'], cast: [[-9, 0, 18, 78]], art(g) { const m = upright(wood(g, 2.5)); g.ground(-11, 22); g.box(-11, 0, 22, 15, 12, m); g.panel(-7, 3, 14, 9, m); g.box(-8, 15, 16, 40, 10, m); g.R(-5, 20, 10, 31, DARK, { e: 0.6 }); if (g.is('stopped') || g.is('open')) { g.L(0, 50, 0, 28, BRASS); g.E(0, 27, 2.8, 2.8, BRASS, { round: 'ball' }); } if (g.is('open')) { g.P([[5, 19], [13, 16], [13, 54], [5, 52]], M('BRINE', 2.6, 'glass')); g.L(13, 16, 13, 54, m, 1); } g.L(-3, 50, -3, 36, BRASS); g.L(3, 50, 3, 40, BRASS); g.R(-4, 32, 2, 5, BRASS, { round: 'x' }); g.R(2, 36, 2, 5, BRASS, { round: 'x' }); g.box(-10.4, 55, 20.8, 20, 12, m); g.R(-8, 57, 16, 16, BRASS); g.E(0, 65, 7, 7, PAPER); for (let i = 0; i < 12; i++) { const a = (i / 12) * 6.2832; g.D(Math.sin(a) * 5.7 - 0.5, 65 + Math.cos(a) * 5.7 - 0.5, 1, 1, M('INK', i % 3 ? 2 : 0)); } g.hands(0, 65, 5.4, g.s.time); g.P([[-12, 75], [12, 75], [9, 79], [3, 79], [0, 84], [-3, 79], [-9, 79]], m); g.E(0, 84.6, 1.4, 1.4, BRASS); }, live(q, t, s) { if (/stopped|open/.test(s.state)) return; const a = Math.sin(t * Math.PI) * 3.3; for (let i = 0; i < 6; i++) q.r(a * (i / 6) - 0.4, 50 - i * 3.7 - 3.7, 0.8, 3.7, 'BRONZE', 3); q.r(a - 2, 25, 4, 4, 'BRONZE', 4); q.r(a - 1.2, 24, 2.6, 6, 'BRONZE', 3); q.r(a - 1.2, 27, 1.2, 1.2, 'BRONZE', 6); } },
  calendar: { size: [14, 22], hang: 54, states: ['', 'crossed', 'torn'], art(g) { const b = 43; g.R(-6.5, b, 13, 20, PAPER); g.R(-6, b + 10, 12, 9.4, M(g.pick('color', ['TILE', 'SAND', 'PINE']), 3.6), { e: 0.4 }); g.P([[-6, b + 10.4], [0, b + 15], [6, b + 11]], M('GRASS', 3)); g.D(-5, b + 8, 10, 1, M('OXBLOOD', 3.4)); for (let j = 0; j < 3; j++) for (let i = 0; i < 6; i++) { const x = g.is('crossed') && j * 6 + i < 11; g.D(-5.2 + i * 1.8, b + 5.6 - j * 2, 1, 0.9, x ? M('RED', 2) : M('PAPER', 0)); } g.D(-0.5, b + 20, 1, 1.4, IRON); if (g.is('torn')) g.P([[1, b], [6.6, b], [6.6, b + 7], [4, b + 4]], M('CREAM', 3)); } },
  wall_phone: { size: [13, 24], hang: 52, states: ['idle', 'ringing', 'hanging'], art(g) { const w = g.h('w') > 0.5, m = w ? wood(g, 2.8) : M('IRON', 2), b = 42; if (w) { g.R(-5.5, b, 11, 20, m); g.slab(-6, b + 4, 12, 1, 7, m); g.E(-2.4, b + 16, 1.6, 1.6, BRASS, { round: 'ball' }); g.E(2.4, b + 16, 1.6, 1.6, BRASS, { round: 'ball' }); g.P([[-1, b + 9], [1, b + 9], [2.4, b + 12], [-2.4, b + 12]], M('IRON', 1.6)); } else { g.R(-5, b, 10, 16, m); g.E(0, b + 6, 3.6, 3.6, STEEL); g.E(0, b + 6, 1.4, 1.4, PAPER); g.D(2, b + 13, 2, 1, STEEL); } g.L(5.5, b + 14, 7.6, b + 14, STEEL); if (g.is('hanging')) { g.L(-5, b + 2, -6.6, b - 18, M('IRON', 1.4)); g.R(-8, b - 25, 2.8, 8, M('IRON', 1.8)); } else { g.R(-8.4, b + 7, 2.6, 9, M('IRON', 1.8)); g.L(-7, b + 7, -5.6, b - 2, M('IRON', 1.4)); g.L(-5.6, b - 2, -3, b, M('IRON', 1.4)); } g.P([[7, b + 2], [13, b + 3], [12.6, b + 12], [7, b + 11]], M('PAPER', 3, 'paper')); }, live(q, t, s) { if (/ringing/.test(s.state) && t % 3 < 1.6 && Math.floor(t * 12) % 2) { q.r(-10, 62, 1, 2, 'SALT', 3, 70); q.r(-7, 64, 1, 2, 'SALT', 3, 70); q.r(8, 62, 1, 2, 'SALT', 3, 70); } } },
  // ---- lamps
  ceiling_lamp: { size: [20, 30], hang: 84, states: ['on', 'off', 'swinging', 'bare', 'broken'], loop: (s) => (/swinging/.test(s.state) ? { hold: 0.14, frames: Array.from({ length: 16 }, (_, i) => ({ tilt: Math.round(Math.sin((i / 16) * Math.PI * 2) * 20) / 100 })) } : null), art(g) { const on = !g.is('off') && !g.is('broken'), top = g.s.cord ?? 116, b = 80, off = (/** @type {number} */ v) => (g.s.tilt ?? 0) * (top - v); g.L(0, top, off(b + 9), b + 9, M('IRON', 1.6)); const x = off(b + 4); if (g.is('bare')) { g.R(x - 1.2, b + 6, 2.4, 4, BRASS); g.E(x, b + 3.4, 2.4, 3, on ? M('GLOW', 4) : M('BRINE', 4), { emis: on ? 190 : 0, e: 0 }); return; } const m = M(g.pick('color', ['GREEN', 'CREAM', 'IRON', 'OXBLOOD']), 3, 'enamel'); g.R(x - 1.4, b + 8, 2.8, 2.6, IRON); g.P([[x - 9, b + 2], [x + 9, b + 2], [x + 3, b + 8.4], [x - 3, b + 8.4]], m); g.D(x - 9, b + 1.2, 18, 1, more(m, 1)); if (g.is('broken')) { g.P([[x + 3, b + 2], [x + 9, b + 2], [x + 6, b + 5]], DARK); g.L(x, b + 2, x + 1, b - 3, IRON); } else g.R(x - 2.6, b - 0.6, 5.2, 2, on ? M('GLOW', 4) : M('BRINE', 4), { e: 0, emis: on ? 190 : 0 }); }, lights: (s) => (/off|broken/.test(s.state) ? [] : [{ kind: 'lamp', u: 0, v: 80, radius: 250, color: s.light ?? 'lamp', k: 1, angle: 68, scatter: 0.3, flicker: s.flicker }]) },
  floor_lamp: { size: [18, 64], states: ['on', 'off', 'fallen'], art(g) { const on = g.is('on'), sh = M(g.pick('color', ['CREAM', 'SAND', 'OXBLOOD']), 3.8, 'cloth', { c: 2 }); if (g.is('fallen')) { g.ground(-30, 56); g.L(-28, 2, 18, 4, BRASS, 1); g.E(-29, 4, 1.8, 5, BRASS); g.P([[17, 0], [29, 1], [28, 15], [18, 11]], sh); return; } g.ground(-6, 12); g.P([[-6, 0], [6, 0], [2, 2.4], [-2, 2.4]], BRASS); g.R(-0.7, 2, 1.5, 48, BRASS, { e: 0 }); g.E(0, 22, 1.5, 1.5, BRASS, { round: 'ball' }); g.P([[-9, 48], [9, 48], [5.6, 62], [-5.6, 62]], sh, { emis: on ? 84 : 0, t: on ? 1.2 : 0 }); g.D(-9, 47.4, 18, 1.2, more(sh, on ? 2 : -1), { emis: on ? 110 : 0 }); for (let i = 0; i < 9; i++) g.D(-8.6 + i * 2, 45.6, 0.7, 2, M('SAND', 3)); g.L(3, 47, 3, 42, BRASS); }, lights: (s) => (/^on/.test(s.state) ? [{ kind: 'glow', u: 0, v: 52, radius: 150, color: s.light ?? 'lamp', k: 1.25, flicker: s.flicker }, { kind: 'lamp', u: 0, v: 50, radius: 130, angle: 64, color: s.light ?? 'lamp', k: 0.6, scatter: 0.14, flicker: s.flicker }] : []) },

  // ---- machines and music
  television: { size: [32, 44], states: ['off', 'static', 'on', 'face', 'broken'], cast: [[-14, 0, 28, 20]], art(g) { const m = wood(g, 2.9), on = /static|on|face/.test(g.s.state), b = 16; g.ground(-14, 28); for (const u of [-13, 11]) g.L(u + (u < 0 ? -1.4 : 2.6), 0, u + 1, 9, m, 1.4); g.slab(-15, 10, 30, 1.6, 15, m); g.put('newspaper', -2, 10); g.D(-13, 15, 26, 1, DARK); g.box(-15, b, 30, 24, 15, m); g.R(-13, b + 3, 20, 18, M('IRON', 1.4)); g.P([[-12, b + 5], [-10.6, b + 4], [4.6, b + 4], [6, b + 5], [6, b + 19], [4.6, b + 20], [-10.6, b + 20], [-12, b + 19]], on ? M('CRT', 2.4) : M('BRINE', 1.2, 'glass'), { e: 0, emis: on ? 90 : 0 }); if (g.is('broken')) { g.P([[-7, b + 7], [0, b + 5], [4, b + 11], [-1, b + 17], [-8, b + 14]], DARK); g.L(-7, b + 7, -11, b + 4, M('SALT', 2)); g.L(4, b + 11, 6, b + 15, M('SALT', 2)); g.P([[-10, b - 1], [-4, b - 1], [-6, b + 1]], M('BRINE', 5)); } for (const v of [b + 18, b + 13.4]) g.E(10.6, v, 1.8, 1.8, CHINA, { round: 'ball' }); for (let i = 0; i < 4; i++) g.D(8.6, b + 4 + i * 1.8, 4, 0.8, M('SEPIA', 1)); g.L(-1, b + 24, -9, b + 37, STEEL); g.L(1, b + 24, 10, b + 35, STEEL); g.R(-2.4, b + 24, 4.8, 1.6, IRON); if (g.h('p') > 0.4) g.put('photo_frame', 9, b + 24.4, {}); },
    live(q, t, s) { const b = 20.4; if (/static/.test(s.state)) { const n = Math.floor(t * 10); for (let j = 0; j < 7; j++) for (let i = 0; i < 6; i++) { const a = q.n(i + j * 9, n); q.r(-11.4 + i * 2.8, b + j * 2.1, 2.8, 1.3, 'CRT', a > 0.66 ? 3 : a > 0.3 ? 2 : 1, 110); } const y = (t * 7) % 15; q.r(-11.4, b + y, 17, 1.4, 'CRT', 3, 120); } else if (/face/.test(s.state)) { const j = Math.floor(t * 8) % 13 === 0 ? 1 : 0; q.r(-7 + j, b + 2, 8, 10, 'CRT', 3, 130); q.r(-6 + j, b + 12, 6, 1.6, 'CRT', 3, 130); q.r(-5.4 + j, b + 7.6, 1.6, 1.8, 'CRT', 0, 0); q.r(-1.4 + j, b + 7.6, 1.6, 1.8, 'CRT', 0, 0); q.r(-4.6 + j, b + 3.6, 3.6, t % 2 < 1 ? 1 : 1.8, 'CRT', 0, 0); q.r(-11.4, b + ((t * 5) % 15), 17, 0.8, 'CRT', 1, 60); } else if (/on/.test(s.state)) { const n = Math.floor(t / 2.4), a = q.n(n, 4); q.r(-11.4, b, 17, 5, 'CRT', 1, 70); q.r(-9 + a * 6, b + 2, 4, 7 + a * 3, 'CRT', 3, 120); q.r(-8.4 + a * 6, b + 9 + a * 3, 2.8, 3, 'CRT', 3, 120); if (a > 0.5) q.r(2, b + 3, 3, 6, 'CRT', 3, 110); } }, lights: (s) => (/static|on|face/.test(s.state) ? [{ kind: 'glow', u: -3, v: 28, radius: 110, color: 'cold', k: 0.8, flicker: /static/.test(s.state) ? 'flame' : undefined }] : []) },
  piano: { size: [58, 52], states: ['open', 'closed', 'dusty', 'broken'], cast: [[-27, 0, 54, 44]], art(g) { const m = wood(g, 2.2), H = 46, x = g.sx(18); g.ground(-28, 56); g.box(-28, 2, 56, H - 2, 18, m); g.R(-28, 0, 56, 2.4, more(m, -1)); g.panel(-24, 29, 20, 13, m); g.panel(4, 29, 20, 13, m); g.panel(-24, 4, 48, 15, m); g.D(-3, 30, 6, 10, more(m, 0.6)); for (const u of [-19, 16]) { g.L(u, 35, u, 38, BRASS); g.L(u, 35, u + 3, 34.4, BRASS); g.R(u + 2.2, 34.4, 1.6, 5, M('CREAM', 5)); }
    g.slab(-29, 22.6, 58, 3.4, 9, m); g.R(-29, 19, 4, 6, m); g.R(25, 19, 4, 6, m); for (const u of [-27, 24]) g.P([[u, 2], [u + 3, 2], [u + 2.4, 19], [u + 0.4, 19]], m); if (g.is('closed')) g.P([[-26, 23], [26, 23], [25, 27.6], [-25, 27.6]], m, { n: [0, -0.5] }); else { const br = g.is('broken'); g.P([[-26, 22.8], [26, 22.8], [25, 26.4], [-25, 26.4]], M('SALT', 2), { n: [0, -0.8], e: 0 }); for (let i = 0; i < 26; i++) { const u = -25.6 + i * 2; if (br && g.h(i) > 0.74) g.D(u, 22.8, 1.7, 3.6, DARK); else { g.D(u, 22.8, 0.5, 2, M('SALT', 0)); if ([1, 2, 4, 5, 6].includes(i % 7)) g.D(u - 0.5, 24.2, 1.2, 2.2, M('INK', 0)); } } g.R(-7, 27, 14, 9, M('PAPER', 3, 'paper')); } for (const u of [-3, 0, 3]) g.D(u - 0.5, 1, 1.4, 1.2, BRASS); const z = H + g.rise(H, 18) * 0.5; g.put('photo_frame', -19 + x * 0.5, z, { state: 'child' }); g.put('vase', 15 + x * 0.5, z, { state: g.is('dusty') || g.is('broken') ? 'dead' : 'flowers' }); g.hang(-9, H + 0.6, 18, 5, M('CLOTH', 4.6, 'lay')); if (g.is('dusty')) g.P([[28, H], [28, 20], [20, H - 1], [14, H]], M('MIST', 2)); } },
  sewing_machine: { size: [38, 42], states: ['', 'work', 'running'], cast: [[-17, 24, 34, 1]], art(g) { const m = wood(g, 3), H = 26, I = IRON; g.ground(-16, 32); for (const u of [-14, 12]) { g.L(u, 0, u + 2, 23, I, 1.4); g.L(u + 4, 0, u + 1, 23, I, 1); g.L(u - 1, 0.6, u + 6, 0.6, I, 1); } g.L(-12, 12, 14, 12, I, 1); g.L(-10, 21, 12, 5, I); g.L(-10, 5, 12, 21, I); g.P([[-7, 3.4], [8, 3.4], [9, 5], [-6, 5]], I); g.E(9, 12, 5, 5, I); g.E(9, 12, 3.4, 3.4, DARK); g.L(9, 7, 9, 17, I); g.L(4, 12, 14, 12, I); g.slab(-18, H, 36, 2, 16, m); g.R(-17, H - 7, 9, 5, m); g.D(-13, H - 5, 1.4, 1.2, BRASS); const b = M('IRON', 1.4); const y = H + 0.6; g.R(-9, y, 18, 1.6, b); g.R(5, y, 4, 9, b); g.P([[-9, y + 7], [9, y + 7], [9, y + 10.6], [-7, y + 11], [-9, y + 9]], b); g.R(-9, y + 3, 2.6, 6, b); g.L(-7.6, y + 3, -7.6, y + 1, STEEL); g.E(11, y + 7, 2.8, 3.4, b); g.E(11, y + 7, 1.4, 1.7, STEEL); g.D(-5, y + 8.6, 9, 0.9, BRASS); g.R(1, y + 11, 1.8, 2.6, M(g.pick('thread', ['OXBLOOD', 'NAVY', 'SAND']), 4)); if (!g.is('empty')) { const c = M(g.pick('color', CLOTHS), 3.6, 'lay'); g.P([[-16, y], [-4, y], [-5, y + 2.2], [-15, y + 2.8]], c); g.hang(-17, y + 0.6, 9, 11, c); } }, live(q, t, s) { if (!/running/.test(s.state)) return; const a = Math.floor(t * 14) % 2; q.r(-8, 27.6 + a * 1.6, 0.8, 2, 'STEEL', 5); const w = [[0, 3], [2.4, 1.6], [2.4, -1.6], [0, -3], [-2.4, -1.6], [-2.4, 1.6]][Math.floor(t * 12) % 6]; q.r(11 + w[0] * 0.6, 33.4 + w[1] * 0.7, 1, 1, 'STEEL', 5); } },
  vending_machine: { size: [34, 66], states: ['on', 'off', 'broken', 'dispensing', 'empty'], cast: [[-15, 0, 30, 62]], art(g) { const on = !g.is('off') && !g.is('broken'), m = M(g.pick('color', ['OXBLOOD', 'NAVY', 'SEPIA', 'STEEL']), 3, 'enamel'), H = 63, hot = (g.s.style ?? (g.h('hot') > 0.5 ? 'coffee' : 'snacks')) === 'coffee'; g.ground(-15, 30); g.box(-15, 2, 30, H - 2, 24, m); g.R(-14, 0, 28, 2, DARK, { e: 0 }); const e = on ? { emis: 92 } : {}; g.R(-13, H - 13, 26, 10.6, on ? M('GLOW', 2) : M('CREAM', 2), { ...e }); g.text(hot ? 'COFFEE' : 'SNACKS', 0, H - 5.4, M('OXBLOOD', on ? 2 : 0), on ? { emis: 30 } : {});
    if (hot) { g.P([[-9, H - 13], [3, H - 13], [1, H - 22], [-7, H - 22]], M('CREAM', 4), on ? { emis: 50 } : {}); g.P([[-8, H - 14.4], [2, H - 14.4], [1.6, H - 17], [-7.6, H - 17]], M('SEPIA', 1.4)); g.R(-12, 17, 14, 17, M('IRON', 1)); g.D(-8, 30, 5, 2.4, STEEL); g.D(-11, 18, 12, 1, STEEL); if (!g.is('empty')) g.put('cup', -5, 18.6, { state: g.is('dispensing') ? 'empty' : 'full', color: 'PAPER' }); for (let j = 0; j < 5; j++) for (let i = 0; i < 3; i++) g.R(4.6 + i * 2.8, 20 + j * 3.2, 2.2, 2.2, i === 1 && j === 2 ? M('RED', 2) : CHINA, { e: 0.6, ...(on ? { emis: 26 } : {}) }); g.R(4.4, 38, 8.4, 4, on ? M('CRT', 2) : DARK, { e: 0, emis: on ? 90 : 0 }); } else { g.R(-13, 16, 18, H - 31, on ? M('CLOTH', 4) : M('INK', 2), { e: 0, emis: on ? 60 : 0 }); const C = ['OXBLOOD', 'SAND', 'PINE', 'NAVY', 'CREAM', 'COPPER']; for (let j = 0; j < 4; j++) { g.D(-13, 16 + j * 8, 18, 0.9, STEEL); if (!g.is('empty')) for (let i = 0; i < 4; i++) if (g.h(j * 4 + i) > 0.16) g.R(-12 + i * 4.3, 17 + j * 8, 3.2, 5.4, M(C[(j + Math.floor(g.h(j) * 6)) % 6], 3.8), { e: 0.6, emis: on ? 34 : 0 }); } for (let j = 0; j < 3; j++) for (let i = 0; i < 2; i++) g.R(7 + i * 3, 30 + j * 3, 2.2, 2, CHINA, { e: 0.5 }); g.R(-12, 6, 17, 7, M('IRON', 1)); g.D(-11, 11.4, 15, 1, STEEL); }
    g.R(8, 14, 4.6, 4, STEEL); g.D(9.8, 15, 0.9, 2, DARK); g.L(-14, 46, -14, 20, more(m, -0.8)); if (g.is('broken')) { g.P([[-10, 24], [-2, 21], [3, 30], [-4, 36]], DARK); g.L(3, 30, 5, 36, M('SALT', 3)); g.L(-10, 24, -13, 20, M('SALT', 3)); g.P([[-8, 0], [-2, 0], [-4, 2]], M('BRINE', 5)); } if (g.h('note') > 0.5) { g.P([[-3, 41], [3, 41.6], [3, 46], [-3, 45.4]], M('PAPER', 3.4, 'paper')); } if (g.h('mess') > 0.3) { g.put('cup', 19, 0, { state: 'tipped', color: 'PAPER' }); } },
    live(q, t, s) { if (/dispensing/.test(s.state)) { q.r(-5.6, 22, 1.2, 9, 'SEPIA', 2); q.steam(-5, 23, t, 0.8); } }, lights: (s) => (/off|broken/.test(s.state) ? [] : [{ kind: 'glow', u: 0, v: 48, radius: 125, color: s.light ?? 'head', k: 1.1, flicker: s.flicker }]) },
  // ---- the shop
  shop_counter: { size: [78, 46], states: ['', 'bare', 'looted'], cast: [[-37, 0, 74, 30]], art(g) { const m = wood(g, 2.8, 12), H = 31, up = g.rise(H, 20), z = H + up * 0.5; g.ground(-37, 74); g.box(-37, 0, 74, H - 2, 20, upright(m)); for (let i = 0; i < 2; i++) g.panel(-34 + i * 17, 5, 14, 19, m); g.R(1, 5, 33, 20, g.is('looted') ? DARK : M('BRINE', 1.6, 'glass'), { e: 1 }); g.D(1, 14, 33, 0.9, m); if (!g.is('looted')) { for (let i = 0; i < 6; i++) { const u = 3 + i * 5; g.R(u, 15, 3 + g.h(i), 3 + g.h(i + 6) * 4, M(['OXBLOOD', 'SAND', 'CREAM', 'PINE'][Math.floor(g.h(i + 3) * 4)], 3.6), { e: 0.6 }); g.R(u + g.h(i + 9), 6, 3.4, 2 + g.h(i + 12) * 4, M(['NAVY', 'CREAM', 'COPPER', 'SAND'][Math.floor(g.h(i + 15) * 4)], 3.4), { e: 0.6 }); } } else { g.P([[4, 7], [13, 5], [20, 12], [12, 21]], M('BRINE', 4)); g.D(6, 0, 3, 1, M('BRINE', 5)); g.D(20, 0, 4, 1, M('BRINE', 5)); }
    g.R(-38, 0, 76, 2.4, more(m, -1)); g.slab(-39, H, 78, 2.4, 20, m); if (g.is('bare')) { g.put('hand_bell', -6, z); return; } g.put('till', -22, z, { state: g.is('looted') ? 'empty' : 'closed' }); if (g.is('looted')) return; g.put('scales', 2, z); g.put('jar', 15, z, { state: 'buttons' }); g.put('jar', 21.6, z, { state: 'jam', color: 'OXBLOOD' }); g.put('newspaper', 31, H + 0.6, { state: 'pile' }); g.put('hand_bell', -9.4, H + 0.6); } },
  shop_shelf: { size: [58, 80], states: ['stocked', 'sparse', 'bare', 'fallen stock'], cast: [[-28, 0, 56, 76]], art(g) { const m = wood(g, 2.6), H = 78; g.ground(-28, 56); g.box(-28, 0, 56, H, 9, upright(m)); g.R(-26, 3, 52, H - 5, more(m, -1.8), { e: 0 }); const full = g.is('bare') ? 0 : g.is('sparse') || g.is('fallen') ? 0.42 : 0.93, C = ['OXBLOOD', 'SAND', 'PINE', 'NAVY', 'CREAM', 'COPPER', 'TILE', 'GREEN']; for (let j = 0; j < 6; j++) { const v = 3 + j * 12.4; let u = -25.4, n = 0; while (u < 22) { const c = C[Math.floor(g.h(`c${j}${n}`) * 8)], t = g.h(`t${j}${n}`), rep = 2 + Math.floor(g.h(`n${j}${n}`) * 4), w = t < 0.5 ? 3 : t < 0.8 ? 4.6 : 6, h = t < 0.5 ? 5 : t < 0.8 ? 8 : 4; for (let i = 0; i < rep && u + w < 26; i++) { if (g.h(`g${j}${n}${i}`) < full) { g.R(u, v, w - 0.4, h, M(c, 3.2, t < 0.5 ? 'metal' : ''), t < 0.5 ? { round: 'x' } : { e: 0.7 }); g.D(u + 0.5, v + h * 0.36, w - 1.3, h * 0.3, PAPER); if (t < 0.35 && g.h(`s${j}${n}${i}`) > 0.4) g.R(u, v + h, w - 0.4, 4.4, M(c, 3.2, 'metal'), { round: 'x' }); } u += w; } u += g.h(`w${j}${n}`) * 2.4; n++; } g.R(-26, v - 1.8, 52, 1.8, m, { e: 0.9 }); g.D(-20 + g.h(j) * 30, v - 1.6, 4, 1.2, PAPER); } if (g.is('fallen')) { for (let i = 0; i < 7; i++) g.R(-34 + i * 10 + g.h(i) * 5, 0, 5, 3, M(C[i], 3.2, 'metal'), { round: 'y' }); } } },
  // ---- more from the scripts: what hangs by the stove, stands by the door, lies on the bed
  pan_rack: { size: [44, 30], hang: 56, states: ['full', 'bare'], art(g) { const y = 64, I = M('IRON', 3); g.R(-21, y, 42, 1.4, I, { round: 'y' }); for (const u of [-20, 19]) g.R(u, y - 1, 1.6, 4, I); if (g.is('bare')) { for (let i = 0; i < 5; i++) g.L(-16 + i * 8, y, -15 + i * 8, y - 2, I); return; } let u = -17; const ks = ['pan', 'ladle', 'pan', 'sieve', 'pot', 'fork', 'towel'], off = Math.floor(g.h('o') * 7);
    for (let i = 0; i < 7 && u < 18; i++) { const k = ks[(i * 3 + off) % 7], m = g.h(`m${i}`) > 0.6 ? M('BRONZE', 3, 'metal') : M(g.h(`m${i}`) > 0.3 ? 'IRON' : 'STEEL', 2.8, 'metal'), L = 7 + g.h(`l${i}`) * 4; g.L(u, y, u, y - 1.6, I);
      if (k === 'pan') { const r = 3.4 + g.h(`r${i}`) * 1.6; g.L(u, y - 1, u, y - L, m, 1.2); g.E(u, y - L - r, r, r, m); g.E(u, y - L - r, r - 1.3, r - 1.3, more(m, -1.2), { e: 0.4 }); u += r + 5.4; } else if (k === 'ladle') { g.L(u, y - 1, u, y - L - 5, STEEL); g.E(u + 0.6, y - L - 6, 1.8, 1.5, STEEL); u += 4; } else if (k === 'sieve') { g.L(u, y - 1, u, y - L, TIN, 1); g.E(u, y - L - 3, 3, 3, M('STEEL', 2.6, 'wicker')); u += 7; } else if (k === 'pot') { g.R(u - 3.6, y - 12, 7.2, 7, M('OXBLOOD', 3.2, 'enamel'), { round: 'x' }); g.L(u - 3, y - 4.6, u, y - 1, I); g.L(u + 3, y - 4.6, u, y - 1, I); u += 7.6; } else if (k === 'fork') { g.L(u, y - 1, u, y - L - 4, M('TIMBER', 3.4)); g.D(u - 1, y - L - 7, 0.7, 3.4, STEEL); g.D(u + 0.7, y - L - 7, 0.7, 3.4, STEEL); u += 4; } else { g.hang(u - 2.6, y - 1, 5.6, 14, M('CLOTH', 4.6, 'plaid', { r2: 'OXBLOOD', t2: 3, c: 5 })); u += 6.4; } } } },
  umbrella: { size: [18, 36], states: ['stand', 'dripping', 'open', 'broken'], art(g) { const c = M(g.pick('color', ['INK', 'NAVY', 'OXBLOOD', 'PINE']), 2.6, 'cloth', { c: 2 }); if (g.is('open')) { g.ground(-12, 20); g.P([[-16, 1], [-15, 11], [-9, 20], [0, 24], [7, 22], [11, 17]], c); g.L(-16, 1, 11, 17, more(c, -1.6), 1); g.L(-9, 20, -3, 9, more(c, -1)); g.L(0, 24, 1, 12, more(c, -1)); g.L(-3, 9, 9, -0.4, STEEL); g.L(9, 0, 12, 1.4, M('TIMBER', 3), 1); return; } if (g.is('broken')) { g.L(-13, 1, 10, 2, STEEL, 1); g.P([[-13, 0], [-2, 0], [2, 5], [-5, 8], [-11, 4]], c); g.L(-5, 8, -2, 13, STEEL); g.L(2, 5, 7, 10, STEEL); g.L(10, 2, 13, 3.4, M('TIMBER', 3), 1); return; }
    g.ground(-5, 10); g.P([[1, 6], [3, 6], [5.6, 24], [2.4, 24]], c); g.L(4, 24, 4.8, 29, M('TIMBER', 3), 1); g.L(4.8, 29, 7.4, 29, M('TIMBER', 3), 1); g.L(7.4, 29, 7.4, 27, M('TIMBER', 3), 1); g.L(-3, 6, -4.6, 31, M('TIMBER', 2.4), 1.3); g.E(-4.6, 32, 1.5, 1.3, BRASS, { round: 'ball' }); const m = M(g.pick('pot', ['STONE', 'BRONZE', 'NAVY']), 3, 'enamel'); g.P([[-4.6, 0], [4.6, 0], [5.4, 15], [-5.4, 15]], m, { round: 'x' }); g.R(-6, 14.4, 12, 1.4, more(m, 0.9)); if (g.is('dripping')) { g.P([[-9, -1.4], [12, -1.4], [9, 0.8], [-6, 0.8]], M('BRINE', 3), { n: [0, -0.8] }); } } },
  key_hooks: { size: [20, 12], hang: 54, states: ['full', 'one missing', 'empty'], art(g) { const m = wood(g, 3), y = 56; g.R(-10, y, 20, 5, m); for (let i = 0; i < 5; i++) { const u = -8 + i * 3.9; g.D(u, y + 0.6, 1, 1.2, BRASS); if (g.k > 0.8) g.D(u - 0.4, y + 3, 1.8, 0.9, PAPER); if (g.is('empty') || (g.is('missing') && i === 3)) continue; const k = g.h(i) > 0.5 ? BRASS : STEEL, L = 4 + g.h(i + 7) * 3; g.E(u + 0.5, y - 1, 1.4, 1.4, k, { e: 0 }); g.D(u + 0.1, y - 1.4, 0.8, 0.8, DARK); g.D(u + 0.1, y - L - 1, 0.9, L - 1, k); g.D(u + 0.9, y - L - 0.6, 1, 1, k); } if (g.is('missing')) g.D(3.9, y - 6, 0.8, 5.4, M('SAND', 1.4)); } },
  folded_blanket: { size: [20, 10], states: ['folded', 'heap'], art(g) { const c = M(g.pick('color', CLOTHS), 3.2, 'plaid', { r2: 'SAND', t2: 4, c: 6 }), d = M(g.pick('second', ['CLOTH', 'SAND', 'GREEN']), 4, 'lay'); g.ground(-10, 20); if (g.is('heap')) { g.P([[-14, 0], [13, 0], [11, 4], [5, 9], [-1, 7], [-6, 10], [-12, 5]], c); g.L(-6, 10, -2, 1, more(c, -1.6)); g.L(5, 9, 7, 2, more(c, -1.3)); g.P([[-6, 10], [-1, 7], [2, 4], [-4, 6]], more(c, 0.8)); return; } g.R(-10, 0, 20, 4.4, d, { round: 'y' }); g.R(-9.4, 4.4, 19, 4.6, c, { round: 'y' }); g.D(-9, 2, 18, 0.7, more(d, -1.4)); g.D(-9, 6.4, 18, 0.7, more(c, -1.4)); g.P([[-9.4, 9], [9.6, 9], [11, 11], [-8, 11]], more(c, 0.6), { n: [0, -0.8], e: 0 }); } },
}));

// ---- what moves ----------------------------------------------------------------------------------------------------------------
/** The same units as Art, drawn into r.batch for one frame. */
class Live {
  /** @param {any} r @param {number} ox @param {number} oy @param {number} k @param {number} dir @param {number} z @param {number} seed */
  constructor(r, ox, oy, k, dir, z, seed) { this.b = r.batch; this.ox = ox; this.oy = oy; this.k = k; this.dir = dir; this.z = z; this.seed = seed; this.up = 0; this.last = -1; this.b.style({ z, occ: 0, emis: 0, nx: 0, ny: 0 }); }
  /** a rectangle of a ramp's step @param {number} u @param {number} v @param {number} w @param {number} h @param {string} ramp @param {number} step @param {number} [emis] */
  r(u, v, w, h, ramp, step, emis = 0) {
    const k = this.k, a = this.ox + this.dir * Math.round(u * k), b = this.ox + this.dir * Math.round((u + w) * k), x = Math.min(a, b), W = Math.max(1, Math.abs(b - a)), y1 = this.oy - Math.round((v + this.up) * k), y0 = Math.min(y1 - 1, this.oy - Math.round((v + this.up + h) * k)), c = R_[ramp];
    if (emis !== this.last) { this.b.style({ z: this.z, occ: 0, emis }); this.last = emis; }
    this.b.rect(x, y0, W, y1 - y0, c[clamp(Math.round(step), 0, c.length - 1)]);
  }
  n(/** @type {number} */ a, /** @type {number} */ b) { return hash2(a, b, this.seed); }
  /** a flame of a wick, in held steps of 1/10 s */
  flame(/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ k, /** @type {number} */ t) { const n = Math.floor(t * 10), a = this.n(n, 1), b = this.n(n >> 2, 2); this.r(u - 0.9 * k, v, 1.8 * k, (2.2 + a) * k, 'FLAME', 2, 150); this.r(u - 0.5 * k + (b > 0.7 ? 0.5 : b < 0.2 ? -0.5 : 0), v + 1.6 * k, k, (1.4 + a * 1.4) * k, 'FLAME', 3, 170); this.r(u - 0.4 * k, v, 0.9 * k, 1.2 * k, 'FLAME', 4, 190); }
  /** steam: a few small rags that rise, lean and go */
  steam(/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ t, /** @type {number} */ k) { for (let i = 0; i < 4; i++) { const c = (t * 0.45 + i * 0.25 + this.n(i, 3) * 0.1) % 1, n = Math.floor(t * 0.45 + i * 0.25 + this.n(i, 3) * 0.1), s = Math.floor(c * 8) / 8, lean = Math.round((this.n(i, n) - 0.5) * 3 + s * 3); if (s > 0.86) continue; this.r(u + lean * k, v + s * 11 * k, (s < 0.3 ? 1 : 2) * k, (s < 0.6 ? 2 : 1) * k, 'MIST', s < 0.4 ? 4 : 3); } }
  /** music in the air, as comics show it */
  notes(/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ t) { for (let i = 0; i < 2; i++) { const c = (t * 0.32 + i * 0.5) % 1, s = Math.floor(c * 9) / 9; if (s > 0.8) continue; const x = u + i * 3 + Math.round(Math.sin(s * 9) * 1.2), y = v + s * 13; this.r(x, y, 1.6, 1.3, 'SALT', s < 0.5 ? 3 : 1); this.r(x + 1, y + 1, 0.8, 3, 'SALT', s < 0.5 ? 3 : 1); this.r(x + 1.2, y + 3.4, 1.6, 0.8, 'SALT', s < 0.5 ? 3 : 1); } }
}

// ---- from a painter to a kind ----------------------------------------------------------------------------------------------------
/** what was found out about a thing when it was painted: its scale, and its pictures when it changes @type {WeakMap<object, any>} */
const INFO = new WeakMap();
/** whose lights the runtime puts up itself, since it told lights() the lane; those of the others are put up in draw(), where the size is known */
const LATE = new WeakSet();
/** the ramps of what is drawn live, by kind: for the palette of the chapter @type {Map<string, Set<number[]>>} */
const USED = new Map();
const wallDepth = (/** @type {any} */ o) => o.depth ?? 0;
/** the thing as it is from step i on (-1: from the start) @param {any} K @param {any} o @param {any} step */
function stateOf(K, o, step) {
  const { steps, p, kind, id, x, y, depth, ...rest } = o, s = { ...rest, ...(step ? Object.fromEntries(Object.entries(step).filter(([k]) => k !== 'p' && k !== 'f')) : {}) };
  s.state ??= K.states?.[0] ?? '';
  if (K.states) for (const w of String(s.state).split(' ')) if (w && !K.states.some((/** @type {string} */ q) => q.split(' ').includes(w))) throw new Error(`${o.kind ?? 'object'}: no state "${w}" (have: ${K.states.map((/** @type {string} */ q) => q || "''").join(', ')})`);
  return s;
}
/** all the states a thing goes through @returns {{ s: any, at: number | null }[]} at: the paragraph, with its fraction */
function statesOf(/** @type {any} */ K, /** @type {any} */ o) {
  let s = stateOf(K, o, null); const out = [{ s, at: /** @type {number | null} */ (null) }];
  for (const q of [...(o.steps ?? [])].sort((a, b) => a.p + (a.f ?? 0) - b.p - (b.f ?? 0))) { s = { ...s, ...stateOf(K, { ...o, ...s, steps: undefined }, q) }; out.push({ s, at: q.p + (q.f ?? 0) }); }
  return out;
}
const groupOf = (/** @type {any} */ o, /** @type {number} */ i) => `thing_${o.kind}_${Math.round(o.x)}_${Math.round(o.y)}_${o.depth ?? 0}_${i}`;
const seedOf = (/** @type {any} */ o) => (o.seed ?? Math.round((o.x ?? 0) * 7)) | 0;
/** px per unit and the eye of a lane @param {any} ctx @param {any} o */
function viewOf(ctx, o) {
  const sp = ctx.space, d = wallDepth(o), lane = ctx.lane ?? ctx.laneOf?.(d) ?? { p: 1, y: ctx.ground, z: 0.38, size: 62 }, size = o.scale ?? 1;
  if (sp) { const Z = sp.lane + d; return { lane, k: (sp.f / Z / U) * size, eye: (sp.eye * U) / size, far: (Z * U) / size, Z, d }; }
  return { lane, k: (lane.size / 62) * size, eye: 62, far: 300, Z: 0, d };
}
/** paints one state into pb, its foot at (ox, oy) @param {any} K @param {any} pb @param {number} ox @param {number} oy @param {any} V @param {any} o @param {any} s @param {boolean} [front] */
function paintOne(K, pb, ox, oy, V, o, s, front = false) {
  const g = new Art(pb, ox, oy, V.k, { dir: o.dir ?? 1, seed: seedOf(o), wear: s.wear ?? 0.25 + 0.5 * hash2(seedOf(o), 3, 5), eye: V.eye, far: V.far, s });
  g.s = { ...s, side: s.side ?? V.side ?? 0 };
  const up = (o.up ?? 0) / V.k, stand = standOf(K, o, V);
  g.cy += up;
  if (stand) { g.put2(stand); g.cy += STANDS[stand]; }
  (front ? K.front : K.art)(g);
}
/** height of the little stands under small things */
const STANDS = /** @type {Record<string, number>} */ ({ stool: 17, crate: 13, table: 24 });
function standOf(/** @type {any} */ K, /** @type {any} */ o, /** @type {any} */ V) { if (!K.small) return null; const w = o.stand ?? 'auto'; if (w === 'none' || o.up) return null; if (w !== 'auto') { if (!STANDS[w]) throw new Error(`stand "${w}" (have: none ${Object.keys(STANDS).join(' ')})`); return w; } return K.floor || Math.abs(o.y - V.lane.y) > 2 ? null : K.size[0] > 13 ? 'table' : hash2(seedOf(o), 9, 2) > 0.3 ? 'stool' : 'crate'; }
Object.assign(Art.prototype, { put2(/** @type {string} */ w) {
  const g = /** @type {any} */ (this), s = g.s; g.s = { state: '', side: 0 };
  if (w === 'stool') BIG.stool.art(g);
  else if (w === 'crate') { // a box that something came in: slats with dark between them, or boards with a mark on them
    const m = M(g.pick('crate', ['TIMBER', 'SAND', 'SEPIA', 'SOIL']), 2.3, 'wood'), w = 8 + g.h('cw') * 2.4, f = g.h('ck'); g.ground(-w, w * 2); g.R(-w, 0, w * 2, 12.4, more(m, -1.8), { e: 0 }); if (f > 0.45) { for (let i = 0; i < 3; i++) g.R(-w, i * 4.3, w * 2, 3.3, more(m, (g.h(`c${i}`) - 0.5) * 1.2), { e: 0.7 }); } else g.R(-w, 0, w * 2, 12.4, { ...m, c: 6 });
    for (const u of [-w, w - 2]) g.R(u, 0, 2, 12.4, more(m, 0.4), { e: 0.6 }); g.slab(-w, 13, w * 2, 1, 13, more(m, 0.2)); if (f <= 0.2) g.P([[-w + 3, 1], [-w + 5, 1], [w - 3, 11.4], [w - 5, 11.4]], more(m, 0.5)); else if (f < 0.45) { g.D(-4, 5.4, 5 + g.h('cl') * 3, 0.9, M('INK', 1)); g.D(-4, 3.6, 3, 0.9, M('INK', 1)); } }
  else { const m = wood(g, 2.5); g.ground(-11, 22); g.slab(-12, 24, 24, 1.8, 15, m); g.R(-10, 18, 20, 3.6, more(m, -0.5), { under: 2 }); g.R(-11, 0, 2, 22, upright(m)); g.R(9, 0, 2, 22, upright(m)); }
  g.s = s;
} });

/** the px of a picture as runs of one colour and one normal: x, y, n, colour, normal, emis, material @param {any} pb @param {number} ox @param {number} oy @param {Set<number>} seen */
function runsOf(pb, ox, oy, seen) {
  /** @type {number[]} */ const out = []; const A = pb.albedo, B = pb.aux, M0 = pb.mat;
  for (let y = 0; y < pb.h; y++) for (let x = 0; x < pb.w;) {
    const i = (y * pb.w + x) * 4; if (!B[i]) { x++; continue; }
    const c = (A[i] << 16) | (A[i + 1] << 8) | A[i + 2], e = B[i + 1], n = B[i + 2] | (B[i + 3] << 8), m = M0 ? M0[i >> 1] : 0; let q = x + 1;
    while (q < pb.w) { const j = (y * pb.w + q) * 4; if (!B[j] || ((A[j] << 16) | (A[j + 1] << 8) | A[j + 2]) !== c || B[j + 1] !== e || (B[j + 2] | (B[j + 3] << 8)) !== n || (M0 ? M0[j >> 1] : 0) !== m) break; q++; }
    out.push(x - ox, y - oy, q - x, c, n, e, m); seen.add(c); x = q;
  }
  return out;
}

/** @param {string} kind @param {any} K */
function kindOf(kind, K) {
  const hw = Math.ceil(K.size[0] / 2) + 16, top = K.size[1] + (K.hang ? K.hang + 22 : 18), low = 5;
  // (lane: what the runtime may hand over, { p, size }; before paint() nothing else tells how large a person is here: a room is the likely place)
  const at = (/** @type {any} */ o, /** @type {any} */ lane = null) => INFO.get(o) ?? { k: (o.scale ?? 1) * (lane ? lane.size / 62 : 1.2 * (o.depth ? 7 / (7 + o.depth) : 1)), p: o.depth ? 7 / (7 + o.depth) : 1, up: 0 };
  return {
    size: K.size, states: K.states ?? [''], lie: K.lie, ...(K.seat ? { seat: K.seat } : {}),
    get ramps() { return [...(USED.get(kind) ?? [])]; },
    mark(/** @type {any} */ o, /** @type {any} */ lane) { const q = at(o, lane), h = K.hang ?? K.size[1] / 2 + (K.small && !o.up && !K.floor && o.stand !== 'none' ? 8 : 0); return [o.x, Math.round(o.y - (h * q.k + (o.up ?? 0)))]; },
    paint(/** @type {any} */ ctx, /** @type {any} */ o) {
      const V = viewOf(ctx, o), sp = ctx.space, lane = V.lane, steps = (o.steps ?? []).map((/** @type {any} */ q) => ({ t: ctx.clock ? ctx.clock.at(q.p, q.f ?? 0) : 0, q })).sort((/** @type {any} */ a, /** @type {any} */ b) => a.t - b.t);
      // (which end face: the one toward the middle of the view it is mostly seen in, unless it stands against something)
      /** @type {any} */ (V).side = o.side ?? (hash2(seedOf(o), 21, 4) > 0.5 ? 1 : -1);
      const W = Math.ceil(hw * 2 * V.k), H = Math.ceil((top + low) * V.k) + Math.ceil(Math.abs(o.up ?? 0)), ox = W >> 1, oy = H - Math.ceil(low * V.k), z = V.d ? lane.z : o.front ? 0.35 : 0.3955;
      const info = /** @type {any} */ ({ k: V.k, p: lane.p, lane, z, up: standOf(K, o, V) ? STANDS[/** @type {string} */ (standOf(K, o, V))] : 0, steps, pics: null }); INFO.set(o, info);
      const alive = steps.length > 0 || o.p !== undefined || K.loop?.(stateOf(K, o, null));
      if (alive) {
        const seen = new Set(), pic = (/** @type {any} */ s) => { const pb = new PixelBuf(W, H); pb.brush({ z: 0.4, occ: 0, emis: 0 }); paintOne(K, pb, ox, oy, V, o, s); const runs = [runsOf(pb, ox, oy, seen)]; if (K.front) { const f = new PixelBuf(W, H); f.brush({ z: 0.4, occ: 0, emis: 0 }); paintOne(K, f, ox, oy, V, o, s, true); runs.push(runsOf(f, ox, oy, seen)); } return runs; };
        let before = stateOf(K, o, null), t0 = -1e9;
        info.pics = [{ t: null, q: null }, ...steps].map((/** @type {any} */ e) => {
          const s = e.q ? { ...before, ...stateOf(K, { ...o, ...before, steps: undefined }, e.q) } : before, lp = K.loop?.(s), pr = { t: e.q ? e.t : t0, s, frames: /** @type {any[]} */ ([]), hold: lp?.hold ?? 1, way: /** @type {any[]} */ ([]) };
          if (e.q && K.between) for (const b of K.between(before, s) ?? []) pr.way.push(pic({ ...s, ...b }));
          pr.frames = lp ? lp.frames.map((/** @type {any} */ f) => pic({ ...s, ...f })) : [pic(s)]; before = s; return pr;
        });
        const set = USED.get(kind) ?? new Set(); USED.set(kind, set); for (const r of Object.values(R_)) if (Array.from(r).filter((c) => seen.has(c)).length >= Math.min(2, seen.size)) set.add(r);
      } else {
        const s = stateOf(K, o, null);
        if (V.d && sp) {
          const u = V.k * U, lift = (lane.y - o.y) / u;
          sp.sprite({ x: sp.X(o.x), y: lift - (H - oy) / u, z: V.Z, w: W / u, h: H / u, paint(/** @type {any} */ pb, /** @type {number} */ w, /** @type {number} */ h) { paintOne(K, pb, w >> 1, h - (H - oy), V, o, s); if (K.front) paintOne(K, pb, w >> 1, h - (H - oy), V, o, s, true); } });
        } else if (ctx.L?.surface) {
          const pb = ctx.L.surface, x = Math.round(o.x * lane.p), y = Math.round(o.y); pb.brush({ z, occ: 0, emis: 0, nx: 0, ny: 0 }); paintOne(K, pb, x, y, V, o, s);
          if (K.front) { pb.brush({ z: 0.362, occ: 0, emis: 0, nx: 0, ny: 0 }); paintOne(K, pb, x, y, V, o, s, true); }
          pb.brush({ z: 0.42, occ: 0, emis: 0, nx: 0, ny: 0 });
        }
      }
      // its light on the room itself: baked, with shadows (people get theirs from lights()). Dim it with the chapter's lights: { group: o.group ?? o.id, p, k }
      if (sp?.lamp && K.lights) statesOf(K, o).forEach((e, i, all) => {
        for (const l of K.lights(e.s)) {
          const px = sp.f / V.Z, up = info.up * V.k + (o.up ?? 0) + lane.y - o.y;
          info.room = true; const down = l.kind === 'lamp';
          sp.lamp({ kind: down ? 'down' : 'bulb', ...(down ? { angle: l.angle ?? 54, beam: false } : {}), x: sp.X(o.x) + (l.u * (o.dir ?? 1) * V.k) / px, y: Math.max(0.12, (l.v * V.k + up) / px), z: V.Z - 0.32, color: l.color, k: (l.k ?? 1) * (o.k ?? 1) * (l.kind === 'window' ? 0.5 : down ? 1.9 : 0.85), r: (((l.radius ?? 100) * V.k) / px) * 1.25, fixture: false, mark: false, people: false,
            flicker: o.flicker ?? l.flicker, group: all.length > 1 || o.p !== undefined ? groupOf(o, i) : o.group ?? (o.flicker || l.flicker ? undefined : o.id) });
        }
      });
      // what the lamps of the place must go round: unseen boards, as wide and high as it is
      if (sp?.face && Math.abs(o.y - lane.y) < 3) for (const [u, v, w, h] of K.cast ?? []) {
        const X = sp.X(o.x), q = V.k * U / (sp.f / V.Z) / U, no = { mat: 'black', both: true, shadow: true, cut: () => false }, a = (o.dir ?? 1) < 0 ? -(u + w) : u;
        if (h > 2) sp.face([X + a * q, v * q, V.Z + 0.12], [1, 0, 0], [0, 1, 0], w * q, h * q, { ...no, n: [0, 0, -1] });
        sp.face([X + a * q, (v + h) * q, V.Z + 0.1], [1, 0, 0], [0, 0, 1], w * q, 0.45, { ...no, n: [0, 1, 0] });
      }
    },
    draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ o) {
      const q = INFO.get(o); if (!q) return;
      const x = Math.round(o.x * q.p), y = Math.round(o.y), b = r.batch; let s = null, since = 1e9;
      if (q.pics) {
        let pr = q.pics[0]; for (const e of q.pics) if (e.t <= t + 1e-4) pr = e;
        since = t - pr.t; const way = Math.floor(since * 12), runs = way >= 0 && way < pr.way.length ? pr.way[way] : pr.frames[Math.floor((((t / pr.hold) % pr.frames.length) + pr.frames.length)) % pr.frames.length]; s = pr.s;
        runs.forEach((/** @type {number[]} */ R, /** @type {number} */ layer) => { let e = -1, m = -1; for (let i = 0; i < R.length; i += 7) { if (R[i + 5] !== e || R[i + 6] !== m) { e = R[i + 5]; m = R[i + 6]; b.style({ z: layer ? 0.362 : q.z, occ: 0, emis: e, nx: 0, ny: 0, mat: m }); } b.facet(x + R[i], y + R[i + 1], R[i + 2], 1, R[i + 3], R[i + 4]); } });
        b.style({ shade: 'flat', mat: 0 });
      } else s = q.s ??= stateOf(K, o, null);
      if (K.live) {
        const sd = seedOf(o), L = new Live(r, x, y, q.k, o.dir ?? 1, q.z - 0.006, sd), g = new Art(null, 0, 0, 1, { seed: sd }); L.up = q.up + (o.up ?? 0) / q.k;
        K.live(L, t, { ...s, since, h: (/** @type {string} */ n) => g.h(n) }); b.style({ shade: 'flat' });
      }
      if (K.lights && r.addLight && !LATE.has(o)) for (const l of K.lights(s)) { const e = lamp(l, o, q, K), cx = (r.camera?.x ?? 0) + 240; if (!Number.isFinite(cx) || Math.abs(e.x - cx) < 250 + e.radius) addSetLight(r, e, t); }
    },
    lights(/** @type {any} */ o, /** @type {any} */ lane) { if (!K.lights) return [];
      if (o.steps?.length || o.p !== undefined) { // (people get theirs in draw; here only: which of its lamps burns when)
        const all = statesOf(K, o), has = all.map((e) => K.lights(e.s).length > 0), out = /** @type {any[]} */ ([]);
        has.forEach((on, i) => { if (!on) return; const group = groupOf(o, i); out.push({ group, k: 0 }); if (all[i].at === null) out.push({ group, p: o.p, k: 1 }); else out.push({ group, p: [all[i].at, 1e6], k: 1 }); if (i + 1 < all.length) out.push({ group, p: [all[i + 1].at, 1e6], k: 0 }); if (Array.isArray(o.p) || o.p !== undefined) { const e = Math.floor(Array.isArray(o.p) ? o.p[1] : o.p) + 1; out.push({ group, p: [e, 1e6], k: 0 }); } });
        return out;
      }
      if (!lane) return [];
      LATE.add(o); const q = at(o, lane); return K.lights(stateOf(K, o, null)).map((/** @type {any} */ l) => { const e = lamp(l, o, q, K); return { ...e, x: e.x / q.p, radius: e.radius / (q.p || 1) }; }); },
  };
}
/** a light of a painter in px of the world */
function lamp(/** @type {any} */ l, /** @type {any} */ o, /** @type {any} */ q, /** @type {any} */ K) { const { u, v, flicker, ...rest } = l, e = { ...rest, x: o.x * q.p + u * (o.dir ?? 1) * q.k, y: o.y - (v + (q.up ?? 0)) * q.k - (o.up ?? 0), radius: Math.round((l.radius ?? 100) * q.k), seed: seedOf(o) % 97 }; if (o.k) e.k = (l.k ?? 1) * o.k; if (flicker) e.flicker = flicker; if (o.flicker) e.flicker = o.flicker; if (o.depth) e.z = q.z; if (q.room) { e.on = [0.34, 0.4015]; e.scatter = l.kind === 'lamp' ? 0.12 : 0; } return e; }

const FLOOR = ['toy_train', 'toy_blocks', 'bucket', 'basket', 'boots', 'broom'];
/** Everything here by name: the table objects.js reads. @type {Record<string, any>} */
export const THINGS = Object.fromEntries([...Object.entries(BIG).map(([n, K]) => [n, kindOf(n, K)]), ...Object.entries(SMALL).map(([n, K]) => [n, kindOf(n, { ...K, small: true, floor: FLOOR.includes(n) })])]);
