// @ts-check
// Things: institution. Hospital, laboratory, control room, archive and guard post: what stands in the rooms the stories turn on.
//
// Every thing is built in centimetres out of small pictures that stand in the real space of scene3d.js: a front, sides and a top, so side faces
// open and close as the camera slides, floors take its shadow, and it is right at every depth. A picture is drawn by a Pen at the px per metre of its
// own distance: nothing is scaled afterwards. What moves or blinks (traces, reels, lamps) is drawn live over it, on the same px.
//
//   { kind: 'hospital_bed', x: 300, state: 'empty', era: 'iron' }
// for all kinds: x (middle) · depth (metres behind the hero's lane, < 0 in front) · y or up (cm over the floor) · yaw (radians) · flip · wear 0..1 · seed
//   p: what glows, turns or blinks does so in these paragraphs only (without p: always, unless on: false) · group: name of its lamp for { group, k, p } lights
// Anything on the hero's lane stands a step behind him, so he passes in front of it. Things for a wall: give them the depth of that wall.
// The states of each kind are in the line over it.

import { PixelBuf } from '../../engine/pixelcore.js';
import { RAMPS, addSetLight } from '../palette.js';

const clamp = (/** @type {number} */ v, /** @type {number} */ a, /** @type {number} */ b) => (v < a ? a : v > b ? b : v);
const h1 = (/** @type {number} */ n) => { let x = Math.imul(n | 0, 0x9E3779B1); x ^= x >>> 15; x = Math.imul(x, 0x85EBCA6B); x ^= x >>> 13; x = Math.imul(x, 0xC2B2AE35); return ((x ^ (x >>> 16)) >>> 0) / 4294967296; };
const h2 = (/** @type {number} */ a, /** @type {number} */ b, /** @type {number} */ s) => h1((Math.imul(a | 0, 73856093) ^ Math.imul(b | 0, 19349663) ^ Math.imul(s | 0, 83492791)) | 0);
function noise(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ s) {
  const i = Math.floor(x), j = Math.floor(y), a = x - i, b = y - j, u = a * a * (3 - 2 * a), v = b * b * (3 - 2 * b), p = h2(i, j, s), q = h2(i + 1, j, s), r = h2(i, j + 1, s), t = h2(i + 1, j + 1, s);
  return p + (q - p) * u + (r - p) * v + (p - q - r + t) * u * v;
}
const ramp = (/** @type {any} */ R) => { const q = typeof R === 'string' ? /** @type {any} */ (RAMPS)[R] : R; if (!q) throw new Error(`institution: no ramp "${R}"`); return q; };
const tone = (/** @type {any} */ R, /** @type {number} */ t) => R[clamp(Math.round(t), 0, R.length - 1)];

// ---- letters of 3 x 5 px, for stencils and plates ---------------------------------------------------------------------------
const GLYPHS = /** @type {Record<string, string>} */ ({
  A: '757 55', B: '656 56', C: '744 47', D: '655 56', E: '746 47', F: '746 44', G: '745 57', H: '557 55', I: '722 27', J: '111 57', K: '556 55', L: '444 47', M: '577 55', N: '755 55', O: '755 57', P: '757 44', Q: '755 71', R: '756 55', S: '747 17', T: '722 22',
  U: '555 57', V: '555 52', W: '557 75', X: '552 55', Y: '552 22', Z: '712 47', 0: '755 57', 1: '262 27', 2: '717 47', 3: '717 17', 4: '557 11', 5: '747 17', 6: '747 57', 7: '711 11', 8: '757 57', 9: '757 17', '-': '007 00', '.': '000 02', '/': '112 44', '!': '222 02', '?': '712 02', ' ': '000 00',
});

// ---- the pen -----------------------------------------------------------------------------------------------------------------
/** One picture, w x h cm, drawn at s px a metre. u goes right from its left edge, v up from its foot. t = step of a ramp (may be a fraction). */
class Pen {
  constructor(/** @type {number} */ w, /** @type {number} */ h, /** @type {number} */ s, /** @type {number} */ seed, flip = false, wear = 0.5) {
    this.s = s; this.k = s / 100; this.w = w; this.h = h; this.W = Math.max(1, Math.round(w * this.k)); this.H = Math.max(1, Math.round(h * this.k));
    this.pb = new PixelBuf(this.W, this.H); this.pb.brush({ z: 0.42, occ: 0, emis: 0, nx: 0, ny: 0 });
    this.seed = seed | 0; this.n = seed * 131; this.id = 0; this.flip = flip; this.wear = wear;
    /** small marks are left out when it stands far away */
    this.fine = s >= 27;
  }
  rnd() { return h1(this.n++); }
  X(/** @type {number} */ u) { return Math.round(u * this.k); }
  Y(/** @type {number} */ v) { return this.H - Math.round(v * this.k); }
  /** px columns and rows of a rectangle, at least one of each */
  span(/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ w, /** @type {number} */ h) {
    const x0 = this.X(u), x1 = Math.max(x0 + 1, this.X(u + w)), y1 = this.Y(v), y0 = Math.min(y1 - 1, this.Y(v + h));
    return [x0, y0, x1, y1];
  }
  put(/** @type {number} */ x, /** @type {number} */ y, /** @type {any} */ R, /** @type {number} */ t) { this.pb.put(x, y, tone(R, t)); }
  /** a flat mark @param {any} R */
  r(/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ w, /** @type {number} */ h, R, /** @type {number} */ t) {
    if (!this.fine && Math.max(w, h) * this.k < 1.2) return this;
    const [x0, y0, x1, y1] = this.span(u, v, w, h), c = tone(ramp(R), t);
    this.pb.rect(x0, y0, x1 - x0, y1 - y0, c);
    return this;
  }
  /**
   * A piece of stuff: calm patches, a lit upper edge, a dark lower one, chips where hands and wheels hit it, dirt at the foot.
   * @param {any} R
   * @param {{ vary?: number, bevel?: number, chip?: number, under?: any, dirt?: number, grain?: 'h' | 'v' | null, weave?: boolean, nx?: number, ny?: number }} [o]
   */
  fill(/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ w, /** @type {number} */ h, R, /** @type {number} */ t, o = {}) {
    const [x0, y0, x1, y1] = this.span(u, v, w, h), q = ramp(R), id = this.seed * 7 + ++this.id * 31, pb = this.pb, W = x1 - x0, H = y1 - y0;
    const bevel = o.bevel ?? 1, chip = (o.chip ?? 0.5) * this.wear, dirt = (o.dirt ?? 0) * (0.5 + this.wear), vary = R === 'INK' ? 0 : o.vary ?? 0.5, U = ramp(o.under ?? 'IRON'), nx = o.nx ?? 0, ny = o.ny ?? 0, dh = H * (0.1 + 0.16 * dirt), fall = H > 9 && vary > 0 && !o.weave ? Math.min(0.42, H / 70) : 0;
    for (let y = y0; y < y1; y++) for (let x = x0; x < x1; x++) {
      const i = x - x0, j = y - y0;
      let a = t + ((noise(i / 7 + 3, j / 9, id) - 0.5) * 0.45 + (h2(Math.floor((i + 3 * h1(j + id)) / 4), j, id + 6) - 0.5) * 0.5) * vary + fall * (j < H * 0.13 ? 0.9 : j < H * 0.2 && h2(i >> 1, j, id) > 0.5 ? 0.9 : j > H * 0.8 ? -0.7 : j > H * 0.74 && h2(i >> 1, j, id) > 0.5 ? -0.7 : 0), n1 = nx, n2 = ny, Q = q;
      if (o.grain) { const l = o.grain === 'h' ? i : j, c = o.grain === 'h' ? j : i, g = h2(Math.floor(l / 5 + h1(c + id) * 4), c, id + 5); a += g > 0.84 ? -0.9 : g < 0.08 ? 0.7 : 0; }
      if (o.weave && ((i + j) & 3) === 0 && h2(i >> 1, j >> 1, id) > 0.4) a -= 0.7;
      if (dirt > 0 && j > H - dh * (0.3 + 0.55 * noise(i / 7, 1, id + 2) + 0.28 * h2(i >> 1, 1, id + 2))) a -= 0.85;
      if (bevel > 0) {
        if (j === 0 && H > 1) { a += bevel; n2 = -0.5; } else if (j === H - 1 && H > 3) { a -= bevel; n2 = 0.4; }
        if (W > 4) { if (i === 0) { a += bevel * 0.4; n1 = -0.45; } else if (i === W - 1) { a -= bevel * 0.8; n1 = 0.45; } }
      }
      if (chip > 0 && this.fine) {
        const e = Math.min(i, j, W - 1 - i, H - 1 - j), along = e === Math.min(i, W - 1 - i) ? j : i;
        if (e < 2 && noise(i / 9 + 7, j / 9, id + 11) > 0.6 && h2(along >> 1, e === i ? 1 : e === j ? 2 : 3, id + 9) > 1 - chip * (e === 0 ? 0.62 : 0.3)) { Q = U; a = e === 0 ? 2.4 : 1.6; }
      }
      pb.brush({ nx: n1, ny: n2 }); pb.put(x, y, tone(Q, a));
    }
    pb.brush({ nx: 0, ny: 0 });
    // what trolleys and keys did to it: a few short scratches, most of them low down, all leaning one way
    if (chip > 0.12 && this.fine && W > 13 && H > 9) { const n = Math.floor((W * H / 420) * chip * (0.4 + h1(id + 70))), lean = h1(id + 71) > 0.5 ? 1 : -1; for (let c = 0; c < n; c++) { const l = 2 + Math.floor(5 * h1(id + c * 5)), x = x0 + 2 + Math.floor((W - l - 4) * h1(id + c * 5 + 1)), y = y1 - 3 - Math.floor((H - 7) * h1(id + c * 5 + 2) ** 1.6), d = h1(id + c * 5 + 3) > 0.35 ? 1 : -0.9; for (let g = 0; g < l; g++) { const e = y + lean * (g >> 1); if (e > y0 + 1 && e < y1 - 1) pb.put(x + g, e, tone(q, t + d)); } } }
    return this;
  }
  /** boards: p = width of one, cm */
  wood(/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ w, /** @type {number} */ h, /** @type {number} */ t, /** @type {any} */ o = {}) {
    const [x0, y0, x1, y1] = this.span(u, v, w, h), q = ramp(o.R ?? 'TIMBER'), id = this.seed * 7 + ++this.id * 37, flat = o.dir !== 'v', p = Math.max(3, (o.p ?? 12) * this.k), pb = this.pb;
    for (let y = y0; y < y1; y++) for (let x = x0; x < x1; x++) {
      const l = flat ? x - x0 : y - y0, c = flat ? y - y0 : x - x0, b = Math.floor(c / p), g = h2(Math.floor(l / 6 + h1(c * 3 + id) * 5), c, id);
      let a = t + (h2(b, 1, id) - 0.5) * (o.vary ?? 1.1) + (g > 0.86 ? -0.9 : g < 0.07 ? 0.7 : 0);
      if (b > 0 && c - Math.round(b * p) === 0) a = t - 1.5;
      if (y === y0) a += 1; else if (y === y1 - 1 && y1 - y0 > 3) a -= 1;
      pb.brush({ nx: x === x0 ? -0.4 : x === x1 - 1 ? 0.4 : 0, ny: y === y0 ? -0.5 : 0 }); pb.put(x, y, tone(q, a));
    }
    pb.brush({ nx: 0, ny: 0 });
    return this;
  }
  /** a soft line through points: a cable, a hose, something coiled. d2: width at its end @param {number[][]} P @param {any} R */
  curve(P, /** @type {number} */ d, R, /** @type {number} */ t, d2 = d) {
    const at = (/** @type {number} */ i) => P[Math.max(0, Math.min(P.length - 1, i))], n = 6, N = (P.length - 1) * n; let [a, b] = P[0];
    for (let i = 1; i <= N; i++) { const k = Math.min(P.length - 2, Math.floor(i / n)), e = i / n - k, [p0, p1, p2, p3] = [at(k - 1), at(k), at(k + 1), at(k + 2)], f = (/** @type {number} */ q) => 0.5 * (2 * p1[q] + (p2[q] - p0[q]) * e + (2 * p0[q] - 5 * p1[q] + 4 * p2[q] - p3[q]) * e * e + (3 * p1[q] - p0[q] - 3 * p2[q] + p3[q]) * e * e * e), x = f(0), y = f(1); this.tube(a, b, x, y, d + (d2 - d) * (i / N), R, t); a = x; b = y; }
    return this;
  }
  /** a round body, standing (axis v) or lying (h) @param {any} R */
  cyl(/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ w, /** @type {number} */ h, R, /** @type {number} */ t, /** @type {any} */ o = {}) {
    const [x0, y0, x1, y1] = this.span(u, v, w, h), q = ramp(R), flat = o.axis === 'h', n = flat ? y1 - y0 : x1 - x0, id = this.seed * 5 + ++this.id * 41, pb = this.pb, chip = (o.chip ?? 0.4) * this.wear, U = ramp(o.under ?? 'RUST');
    for (let y = y0; y < y1; y++) for (let x = x0; x < x1; x++) {
      const c = flat ? y - y0 : x - x0, l = flat ? x - x0 : y - y0, e = (c + 0.5) / n;
      let a = t + (n < 3 ? (c === 0 ? 0.6 : 0) : e < 0.14 ? -0.2 : e < 0.4 ? 0.9 : e < 0.66 ? 0 : e < 0.86 ? -0.9 : -1.6), Q = q;
      a += (noise(c / 4, l / 7, id) - 0.5) * 0.7;
      if (chip > 0 && this.fine && h2(c >> 1, l >> 1, id + 3) > 1 - chip * 0.06) { Q = U; a = 2.6; }
      pb.brush(flat ? { nx: 0, ny: (e - 0.5) * 1.3 } : { nx: (e - 0.5) * 1.5, ny: 0 }); pb.put(x, y, tone(Q, a));
    }
    pb.brush({ nx: 0, ny: 0 });
    return this;
  }
  /** a tube or a bar from point to point, d cm thick @param {any} R */
  tube(/** @type {number} */ u0, /** @type {number} */ v0, /** @type {number} */ u1, /** @type {number} */ v1, /** @type {number} */ d, R, /** @type {number} */ t) {
    const q = ramp(R), n = Math.max(1, Math.round(d * this.k)), x0 = this.X(u0), y0 = this.Y(v0) - 1, x1 = this.X(u1), y1 = this.Y(v1) - 1, steep = Math.abs(y1 - y0) >= Math.abs(x1 - x0);
    for (let i = 0; i < n; i++) { this.pb.brush({ nx: steep && n > 1 ? (i === 0 ? -0.5 : 0.4) : 0, ny: !steep && n > 1 ? (i === 0 ? -0.5 : 0.3) : 0 }); this.pb.line(x0 + (steep ? i : 0), y0 + (steep ? 0 : i), x1 + (steep ? i : 0), y1 + (steep ? 0 : i), tone(q, n === 1 ? t : i === 0 ? t + 0.9 : i === n - 1 ? t - 0.8 : t)); }
    this.pb.brush({ nx: 0, ny: 0 });
    return this;
  }
  /** a disc: rim of its own tone if given @param {any} R */
  disc(/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ ru, R, /** @type {number} */ t, /** @type {any} */ o = {}) {
    const q = ramp(R), cx = u * this.k, cy = this.H - v * this.k, a = Math.max(0.5, ru * this.k), b = Math.max(0.5, (o.rv ?? ru) * this.k), E = o.rim !== undefined ? ramp(o.rimR ?? R) : null;
    for (let y = Math.floor(cy - b); y <= cy + b; y++) for (let x = Math.floor(cx - a); x <= cx + a; x++) {
      const e = Math.hypot((x + 0.5 - cx) / a, (y + 0.5 - cy) / b); if (e > 1.02) continue;
      const k = E && e > 1 - 1.3 / a; this.pb.brush({ nx: o.ball ? clamp((x + 0.5 - cx) / a, -0.8, 0.8) : 0, ny: o.ball ? clamp((y + 0.5 - cy) / b, -0.8, 0.8) : 0 });
      this.pb.put(x, y, k ? tone(E, o.rim) : tone(q, t + (o.ball ? ((x + 0.5 - cx) / a + (y + 0.5 - cy) / b < -0.45 ? 1 : (x + 0.5 - cx) / a + (y + 0.5 - cy) / b > 0.55 ? -1 : 0) : 0)));
    }
    this.pb.brush({ nx: 0, ny: 0 });
    return this;
  }
  /** a shape of straight sides; f(x, y) may bend its tone @param {number[][]} P @param {any} R @param {(u: number, v: number) => number} [f] */
  poly(P, R, /** @type {number} */ t, f) {
    const q = ramp(R), S = P.map((p) => [p[0] * this.k, this.H - p[1] * this.k]), lo = Math.floor(Math.min(...S.map((p) => p[1]))), hi = Math.ceil(Math.max(...S.map((p) => p[1]))), id = this.seed * 3 + ++this.id * 43;
    for (let y = lo; y <= hi; y++) {
      const c = y + 0.5, X = /** @type {number[]} */ ([]);
      for (let i = 0, j = S.length - 1; i < S.length; j = i++) if ((S[i][1] > c) !== (S[j][1] > c)) X.push(S[j][0] + ((c - S[j][1]) * (S[i][0] - S[j][0])) / (S[i][1] - S[j][1]));
      X.sort((a, b) => a - b);
      for (let i = 0; i + 1 < X.length; i += 2) for (let x = Math.round(X[i]); x < Math.max(Math.round(X[i]) + 1, Math.round(X[i + 1])); x++) this.pb.put(x, y, tone(q, t + (f ? f(x / this.k, (this.H - c) / this.k) : (noise(x / 9, y / 5, id) - 0.5) * 0.8)));
    }
    return this;
  }
  /** take a hole out */
  hole(/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ w, /** @type {number} */ h) { const [x0, y0, x1, y1] = this.span(u, v, w, h); for (let y = y0; y < y1; y++) for (let x = x0; x < x1; x++) if (x >= 0 && y >= 0 && x < this.W && y < this.H) this.pb.erase(x, y); return this; }
  /** letters, 3 x 5 px each; far away a broken line stands for them. v = top edge. Returns its width in cm @param {any} R */
  text(/** @type {number} */ u, /** @type {number} */ v, /** @type {string} */ str, R, /** @type {number} */ t) {
    const c = tone(ramp(R), t), S = String(str).toUpperCase(), y0 = this.Y(v), n = S.length * 4 - 1;
    let x = this.X(u);
    if (this.s < 30) { for (let i = 0; i < n; i++) if (h2(i >> 1, 3, n + this.seed) > 0.3) this.pb.put(x + i, y0 + 1, c); return n / this.k; }
    // (a mirrored picture still has letters that read)
    for (let i = 0; i < S.length; i++) {
      const g = (GLYPHS[this.flip ? S[S.length - 1 - i] : S[i]] ?? GLYPHS['?']).replace(' ', '');
      for (let r = 0; r < 5; r++) for (let b = 0; b < 3; b++) if ((Number(g[r]) >> (this.flip ? b : 2 - b)) & 1) this.pb.put(x + b, y0 + r, c);
      x += 4;
    }
    return n / this.k;
  }
  /** lines of writing nobody can read: ragged ends, a word gap now and then @param {any} R */
  lines(/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ w, /** @type {number} */ h, R, /** @type {number} */ t, every = 2) {
    const [x0, y0, x1, y1] = this.span(u, v, w, h), c = tone(ramp(R), t), id = this.seed + ++this.id * 17;
    for (let y = y0, k = 0; y < y1; y += every, k++) { const e = x0 + (x1 - x0) * (0.55 + 0.45 * h2(k, 1, id)); for (let x = x0; x < e; x++) if (h2(x >> 1, k, id) > 0.2) this.pb.put(x, y, c); }
    return this;
  }
  /** a sheet of paper with something on it */
  paper(/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ w, /** @type {number} */ h, t = 2.6, /** @type {any} */ o = {}) {
    this.fill(u, v, w, h, o.R ?? 'PAPER', t, { vary: 0.3, chip: 0, bevel: 0.6 });
    if (this.fine && o.lines !== false) this.lines(u + w * 0.16, v + h * 0.14, w * 0.68, h * 0.66, o.ink ?? 'IRON', o.inkT ?? 2.6);
    if (o.pin) this.r(u + w * 0.45, v + h - 2.5, 2.6, 2.6, o.pin, 2.4);
    return this;
  }
  /** glass: dark, with a slant of the room in it; crack: a star */
  glass(/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ w, /** @type {number} */ h, /** @type {any} */ o = {}) {
    const [x0, y0, x1, y1] = this.span(u, v, w, h), q = ramp(o.R ?? 'NAVY'), t = o.t ?? 1.6, off = this.seed % 7;
    for (let y = y0; y < y1; y++) for (let x = x0; x < x1; x++) { const d = (x - x0 + (y - y0) * 0.6 + off) % 19; this.put(x, y, q, t + (d > 11 && d < 15 ? 1.3 : d > 16 && d < 18 ? 0.8 : 0) + (y - y0 < 1 ? -0.8 : 0)); }
    return this;
  }
  /** a star of cracks */
  crack(/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ r, R = 'SALT', t = 2, rays = 6) {
    for (let i = 0; i < rays; i++) {
      let a = (i / rays) * 6.283 + this.rnd() * 0.8, x = u, y = v; const n = 2 + Math.floor(this.rnd() * 2), l = (r / n) * (0.6 + this.rnd() * 0.6);
      for (let k = 0; k < n; k++) { const X = x + Math.cos(a) * l, Y = y + Math.sin(a) * l; this.pb.line(this.X(x), this.Y(y), this.X(X), this.Y(Y), tone(ramp(R), t - k)); x = X; y = Y; a += (this.rnd() - 0.5) * 1.3; }
    }
    return this;
  }
  /** light that slides over a pane: a broad band and a thin one beside it, broken, no two panes the same; some have none. k = how bright */
  glint(/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ w, /** @type {number} */ h, k = 0, R = 'TILE') {
    const [x0, y0, x1, y1] = this.span(u, v, w, h), W = x1 - x0, H = y1 - y0, id = this.seed + ++this.id * 23, a = h1(id), q = ramp(R); if (a < 0.16 || W < 4) return this;
    const lean = 0.3 + 0.35 * h1(id + 1), l = Math.round(Math.min(H * (0.28 + 0.4 * h1(id + 2)), 15 + 14 * h1(id + 5))), top = Math.round((H - l) * (0.1 + 0.8 * h1(id + 3))), b = 1 + (W > 12 ? 1 : 0) + (W > 26 && a > 0.5 ? 1 : 0), left = x0 + (W - l * lean) * (0.05 + 0.7 * h1(id + 4));
    for (let j = 0; j < l; j++) { const x = Math.round(left + (l - j) * lean), y = y0 + top + j; for (let i = 0; i < b + 3; i++) { if (i === b || i === b + 1 || (i === b + 2 && (a > 0.7 || j < l * 0.25 || j > l * 0.7)) || h2(j >> 2, i, id) < 0.12 || x + i < x0 || x + i >= x1) continue; this.put(x + i, y, q, (i < b ? 3.9 : 3.2) + k); } }
    return this;
  }
  /** soot, or damp: what is there gets darker, in tongues that reach up. k = how dark its middle is */
  soot(/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ ru, /** @type {number} */ rv, k = 0.3) {
    const [x0, y0, x1, y1] = this.span(u - ru, v - rv, ru * 2, rv * 2), id = this.seed + ++this.id * 29, W = x1 - x0, H = y1 - y0;
    this.pb.recolorRect(x0, y0, W, H, (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ c) => { const a = (x + 0.5 - x0) / W * 2 - 1, b = (y + 0.5 - y0) / H * 2 - 1, d = Math.hypot(a, b > 0 ? b * 1.3 : b) + (noise(x / 2.6, y / 7, id) - 0.5) * 0.8 + (h2(x >> 1, y, id) - 0.5) * 0.14, m = d < 0.62 ? k : d < 0.92 ? (k + 1) * 0.42 : 1; return m === 1 ? c : (Math.round((c >> 16) * m) << 16) | (Math.round(((c >> 8) & 255) * m) << 8) | Math.round((c & 255) * m); });
    return this;
  }
  /** a plate as long as its word, the word in its middle. u = middle, v = top of the letters @param {any} P @param {any} R */
  plate(/** @type {number} */ u, /** @type {number} */ v, /** @type {string} */ str, P, /** @type {number} */ pt, R, /** @type {number} */ t) {
    const n = String(str).length * 4 - 1, x = Math.round(u * this.k - n / 2), y = this.Y(v); this.pb.rect(x - 2, y - 1, n + 4, this.s < 30 ? 3 : 7, tone(ramp(P), pt)); this.pb.rect(x - 2, y - 1, n + 4, 1, tone(ramp(P), pt + 0.9)); this.text(x / this.k, v, str, R, t); return this;
  }
  /** rust or damp that runs down from a spot @param {any} R */
  run(/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ l, R = 'RUST', t = 2.6) { const [x, y0, , y1] = this.span(u, v - l, 0.5, l); for (let y = y0; y < y1; y++) { if (x < this.W && x >= 0) this.pb.put(x, y, tone(ramp(R), t - (y - y0) / (y1 - y0) * 0.9)); if (y < y0 + (y1 - y0) * 0.35 && x + 1 < this.W) this.pb.put(x + 1, y, tone(ramp(R), t - 0.6)); } return this; }
  /** darker where it meets the floor or the thing above it */
  shade(/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ w, /** @type {number} */ h, k = 0.62) { const [x0, y0, x1, y1] = this.span(u, v, w, h); this.pb.recolorRect(x0, y0, x1 - x0, y1 - y0, (_x, _y, c) => (Math.round((c >> 16) * k) << 16) | (Math.round(((c >> 8) & 255) * k) << 8) | Math.round((c & 255) * k)); return this; }
}

// ---- a thing in its place ------------------------------------------------------------------------------------------------------
/** what was built for a record: its live marks and lamps @type {WeakMap<object, any>} */
const MADE = new WeakMap();
/** @type {Map<string, any>} */ const PLAIN = new Map();
const plain = (/** @type {string} */ R, /** @type {number} */ t) => { const k = `${R}${t}`; let m = PLAIN.get(k); if (!m) PLAIN.set(k, m = { k: 'plain', ramp: R, tone: t }); return m; };

class Build {
  constructor(/** @type {any} */ ctx, /** @type {any} */ o, deep = 0, up = 0) {
    const sp = this.sp = ctx.space, L = sp.lane, depth = o.depth ?? 0;
    this.o = o; this.seed = Math.floor(h1(((o.seed ?? Math.round(o.x * 3 + depth * 11)) | 0) * 7 + 13) * 99991); this.n = this.seed * 977 + 5; this.pics = 0; this.ctx = ctx;
    // (who stands on the lane passes before it; what is nearer than the lane is wholly nearer)
    const want = L + depth; this.Z = depth < 0 ? Math.min(want, 0.85 * L - deep / 100) : Math.max(want, 1.035 * L);
    this.ppm = sp.ppm; this.P = o.x / sp.ppm;
    const at = sp.laneAt(L + depth), row = ctx.lane?.y ?? at.y, over = o.y === undefined ? 0 : (row - o.y) / (sp.ppm * at.scale); this.base = over + (o.up ?? (Math.abs(over) < 0.03 ? up : 0)) / 100;
    this.c = Math.cos(o.yaw ?? 0); this.sn = Math.sin(o.yaw ?? 0); this.m = o.flip ? -1 : 1;
    this.wear = clamp(o.wear ?? 0.3 + 0.45 * this.rnd(), 0, 1);
    this.on = o.on !== false; this.live = o.p !== undefined;
    /** @type {any[]} */ this.marks = []; /** @type {any[]} */ this.acts = []; /** @type {any[]} */ this.lamps = [];
  }
  rnd() { return h1(this.n++); }
  may(k = 0.5) { return this.rnd() < k; }
  /** @template T @param {T[]} a @returns {T} */
  pick(a) { return a[Math.floor(this.rnd() * a.length)]; }
  /** local cm (x from the middle, y from its foot, z away from us) → metres */
  at(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ z) { const a = (x * this.m) / 100, b = z / 100; return /** @type {[number, number, number]} */ ([this.P + a * this.c - b * this.sn, this.base + y / 100, this.Z + a * this.sn + b * this.c]); }
  pen(/** @type {number} */ w, /** @type {number} */ h, /** @type {number} */ s) { return new Pen(w, h, s, this.seed * 3 + ++this.pics * 19, this.m < 0, this.wear); }
  face(/** @type {any} */ p, /** @type {any} */ p0, /** @type {any} */ eu, /** @type {any} */ ev, /** @type {any} */ n, /** @type {any} */ q) {
    if (this.m < 0 && q.mirror !== false) mirror(p.pb);
    this.sp.face(p0, eu, ev, p.W / p.s, p.H / p.s, { spr: { pb: p.pb, w: p.W, h: p.H, s: p.s }, n, mat: 'black', both: q.both ?? false, cut: true, shadow: q.shadow ?? false });
    return { p0, s: p.s, W: p.W, H: p.H, pen: p, eu, n };
  }
  /**
   * A picture that faces us: x = its middle, y = its foot, z = how far behind the front. Returns a handle for lit() and act().
   * turn: painted upright (w x h), then laid on its left side.
   * @param {{ x?: number, y?: number, z?: number, w: number, h: number, shadow?: boolean, turn?: boolean }} q @param {(p: Pen) => void} paint
   */
  card(q, paint) {
    const C = this.at(q.x ?? 0, q.y ?? 0, q.z ?? 0), s = this.sp.f / C[2], p = this.pen(q.w, q.h, s); paint(p); if (q.turn) lay(p);
    const U = p.W / s / 2; return this.face(p, [C[0] - U * this.c, C[1], C[2] - U * this.sn], [this.c, 0, this.sn], [0, 1, 0], [this.sn, 0, -this.c], { both: true, shadow: q.shadow });
  }
  /**
   * A box with a front, sides and a top. side, top: a paint, or [ramp, step]. Its faces throw shadows.
   * @param {{ x?: number, y?: number, z?: number, w: number, h: number, d: number, side?: any, top?: any, shadow?: boolean }} q @param {(p: Pen) => void} front
   */
  block(q, front) {
    const y = q.y ?? 0, z = q.z ?? 0, C = this.at(q.x ?? 0, y, z), s = this.sp.f / C[2], ex = [this.c, 0, this.sn], ez = [-this.sn, 0, this.c], f = this.pen(q.w, q.h, s); front(f);
    const U = f.W / s, V = f.H / s, D = Math.max(1, Math.round(q.d * s / 100)) / s, A = [C[0] - (U / 2) * ex[0], C[1], C[2] - (U / 2) * ex[2]], B = [A[0] + U * ex[0], A[1], A[2] + U * ex[2]], shadow = q.shadow !== false;
    const ref = this.face(f, A, ex, [0, 1, 0], [ez[0] * -1, 0, ez[2] * -1], { shadow });
    if (y < 8 && shadow && q.w > 14) this.under(q.x ?? 0, z, q.w, Math.min(q.d, 24), 0.9);
    const paint = (/** @type {any} */ how, /** @type {Pen} */ p, /** @type {number} */ h) => { if (typeof how === 'function') how(p); else p.fill(0, 0, p.w, h, how[0], how[1], { chip: 0.25, dirt: how[2] ?? 0.4 }); };
    for (const k of [1, -1]) { const p = this.pen(D * 100, q.h, s); paint(q.side ?? ['STEEL', 2], p, q.h); const P0 = k > 0 ? B : [A[0] + D * ez[0], A[1], A[2] + D * ez[2]]; this.face(p, P0, k > 0 ? ez : [-ez[0], 0, -ez[2]], [0, 1, 0], [ex[0] * k, 0, ex[2] * k], { shadow, mirror: false }); }
    if (C[1] + V < this.sp.eye + 0.6) { const p = this.pen(q.w, D * 100, s); paint(q.top ?? ['STEEL', 3.4, 0], p, D * 100); this.face(p, [A[0], A[1] + V, A[2]], ex, ez, [0, 1, 0], { shadow }); }
    return ref;
  }
  /** a picture on a plane that runs away from us, from z on: w = how deep @param {(p: Pen) => void} paint */
  side(/** @type {{ x: number, y?: number, z?: number, w: number, h: number }} */ q, paint) {
    const C = this.at(q.x, q.y ?? 0, q.z ?? 0), s = this.sp.f / C[2], p = this.pen(q.w, q.h, s); paint(p);
    return this.face(p, C, [-this.sn, 0, this.c], [0, 1, 0], [this.c * (C[0] < this.P ? 1 : -1), 0, 0], { both: true, mirror: false });
  }
  /** something that throws a shadow and is not seen: for legs, wheels and nets */
  caster(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ z, /** @type {number} */ w, /** @type {number} */ d) { if (y < 100 && w > 24) this.under(x, z, w, d, y < 24 ? 1 : 0.62); const A = this.at(x - (w / 2) * this.m, y, z); this.sp.face(A, [this.c, 0, this.sn], [-this.sn, 0, this.c], w / 100, d / 100, { mat: 'black', n: [0, 1, 0], shadow: true, cut: () => false }); return this; }
  /** the dark a thing stands in: dense in its middle and along its back, in broken runs to its rim. k = how dense */
  under(/** @type {number} */ x, /** @type {number} */ z, /** @type {number} */ w, /** @type {number} */ d, k = 1) {
    if (Math.abs(this.base) > 0.03 || this.o.shade === false) return this;
    const W = w * 1.05, D = d + 12, id = this.seed + ++this.pics;
    this.floor(x, z - 9, W, D, (p) => { const q = ramp('IRON'), cut = Math.max(2, 0.05 * p.W); for (let j = 0; j < p.H; j++) for (let i = 0; i < p.W; i++) { const b = 1 - (j + 0.5) / p.H, e = Math.min(i + 0.5, p.W - i - 0.5) / cut, m = k * Math.min(1, e * (0.5 + b), 0.5 + b * 2.4, (1 - b) * p.H * 0.4 + 0.3), r = h2(Math.floor((i + 9 * h1(Math.floor((1 - b) * 9) + id)) / 5), Math.floor((1 - b) * 9), id + 3); if (m > 0.3 + r * 0.55) p.pb.put(i, p.H - 1 - j, q[m > 0.55 + r * 0.45 ? 1 : 2]); } });
    return this;
  }
  /** a stain, a shard, a cable on the floor: w x d cm, drawn from above @param {(p: Pen) => void} paint */
  floor(/** @type {number} */ x, /** @type {number} */ z, /** @type {number} */ w, /** @type {number} */ d, paint) { const C = this.at(x - (w / 2) * this.m, 0.6, z), s = this.sp.f / C[2], p = this.pen(w, d, s); paint(p); return this.face(p, C, [this.c, 0, this.sn], [-this.sn, 0, this.c], [0, 1, 0], { both: true }); }
  /**
   * A mark with light of its own on a picture: always there, or live when it blinks or the record has a p.
   * @param {any} ref @param {string} R @param {{ e?: number, blink?: (t: number) => number | boolean }} [q] e = how bright, 1 = a screen
   */
  lit(ref, /** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ w, /** @type {number} */ h, R, /** @type {number} */ t, q = {}) {
    if (!this.on) return this;
    const p = ref.pen; if (!p.fine && Math.max(w, h) * p.k < 0.7) return this;
    let [x0, y0, x1, y1] = p.span(u, v, w, h); if (this.m < 0) [x0, x1] = [p.W - x1, p.W - x0];
    if (this.live || q.blink) { this.marks.push({ ref, x: x0, y: y0, w: x1 - x0, h: y1 - y0, c: tone(ramp(R), t), e: Math.min(250, Math.round((q.e ?? 1) * 110)), blink: q.blink ?? null }); return this; }
    const o = 0.004, a = ref.p0, e = ref.eu, n = ref.n;
    this.sp.face([a[0] + e[0] * x0 / ref.s + n[0] * o, a[1] + (ref.H - y1) / ref.s, a[2] + e[2] * x0 / ref.s + n[2] * o], e, [0, 1, 0], (x1 - x0) / ref.s, (y1 - y0) / ref.s, { mat: plain(R, t), n, shadow: false, glow: q.e ?? 1 });
    return this;
  }
  /** draw live: f(rect, t) with rect(u, v, w, h, ramp, step, e) in the cm of the picture @param {any} ref @param {(rect: Function, t: number) => void} f */
  act(ref, f) { if (this.on && Math.abs(this.sn) < 0.02) this.acts.push({ ref, f }); return this; }
  /** the light it gives: baked into the place, or a lamp of the paragraphs of the record */
  lamp(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ z, /** @type {string} */ color, k = 0.7, r = 2.4, /** @type {any} */ q = {}) {
    if (!this.on) return this;
    const C = this.at(x, y, z), o = this.o;
    if (this.live || q.live) { this.lamps.push({ C, l: { kind: 'glow', color, k: k * 0.8, flicker: q.flicker }, r, blink: q.blink ?? null, more: q.more ?? null }); return this; }
    this.sp.lamp({ x: C[0], y: C[1], z: C[2], color, k, r, kind: 'bulb', fixture: false, streak: false, ...(o.group ? { group: o.group } : {}), ...(q.flicker ? { flicker: q.flicker } : {}) });
    return this;
  }
  done() { MADE.set(this.o, { sp: this.sp, marks: this.marks, acts: this.acts, lamps: this.lamps, depth: this.o.depth ?? 0 }); }
}
/** a quarter turn to the left: what was up points left */
function lay(/** @type {Pen} */ p) {
  const a = p.pb, w = a.w, h = a.h, b = new PixelBuf(h, w);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const i = (y * w + x) * 4, j = ((w - 1 - x) * h + y) * 4; for (let k = 0; k < 4; k++) { b.albedo[j + k] = a.albedo[i + k]; b.aux[j + k] = a.aux[i + k]; } b.aux[j + 2] = a.aux[i + 3]; b.aux[j + 3] = a.aux[i + 2] ? 256 - a.aux[i + 2] & 255 : 128; }
  p.pb = b; p.W = h; p.H = w; const t = p.w; p.w = p.h; p.h = t;
}
function mirror(/** @type {any} */ pb) {
  const { w, h, albedo: A, aux: U } = pb;
  for (let y = 0; y < h; y++) for (let x = 0; x < w >> 1; x++) { const a = (y * w + x) * 4, b = (y * w + w - 1 - x) * 4; for (let k = 0; k < 4; k++) { let t = A[a + k]; A[a + k] = A[b + k]; A[b + k] = t; t = U[a + k]; U[a + k] = U[b + k]; U[b + k] = t; } }
  for (let i = 2; i < U.length; i += 4) if (U[i]) U[i] = 256 - U[i] & 255;
}

/** the live part: on the very px the baked picture has under this camera */
function drawLive(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ o) {
  const m = MADE.get(o); if (!m || (!m.marks.length && !m.acts.length && !m.lamps.length)) return;
  const sp = m.sp, W = sp.W, p = m.depth ? sp.lane / (sp.lane + m.depth) : 1, cx = Math.round(r.camera.x), cy = Math.round(r.camera.y);
  // (the runtime hands over a renderer that is moved by whole px for other lanes: the camera of the picture, from the one it shows)
  const camX = m.depth ? Math.round((cx + W / 2) / p - W / 2) : cx, camY = m.depth ? Math.round(cy / p) : cy, CX = (camX + W / 2) / sp.ppm, eye = sp.eye - camY / sp.ppm, b = r.batch;
  const origin = (/** @type {any} */ f) => { const q = f.o ??= {}; if (q.camX !== camX || q.cy !== cy) { q.camX = camX; q.cy = cy; q.x = Math.ceil(W / 2 - 0.5 + (f.p0[0] - CX) * f.s - 1e-3) + cx; q.y = Math.floor(sp.horizon + (eye - f.p0[1]) * f.s - 0.5 + 1e-3) - f.H + 1 + cy; q.z = sp.depthOf(f.p0[2]) - 0.006; } return q; };
  for (const q of m.marks) { const k = q.blink ? Number(q.blink(t)) : 1; if (k <= 0) continue; const a = origin(q.ref); if (a.x > cx + W || a.x + q.ref.W < cx) continue; b.style({ z: a.z, occ: 0, emis: Math.round(q.e * k) }).rect(a.x + q.x, a.y + q.y, q.w, q.h, q.c); }
  for (const q of m.acts) {
    const a = origin(q.ref), P = q.ref.pen; if (a.x > cx + W || a.x + q.ref.W < cx) continue;
    q.f((/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ w, /** @type {number} */ h, /** @type {any} */ R, /** @type {number} */ st, e = 1) => { let [x0, y0, x1, y1] = P.span(u, v, w, h); if (P.flip) [x0, x1] = [P.W - x1, P.W - x0]; b.style({ z: a.z - 0.001, occ: 0, emis: Math.min(250, Math.round(e * 110)) }).rect(a.x + x0, a.y + y0, x1 - x0, y1 - y0, tone(ramp(R), st)); }, t);
  }
  b.style({ emis: 0 });
  for (const q of m.lamps) {
    const s = sp.f / q.C[2], x = Math.round(W / 2 + (q.C[0] - CX) * s), k = q.blink ? Number(q.blink(t)) : 1;
    if (k > 0 && x > -60 && x < W + 60) addSetLight(r, { ...q.l, k: q.l.k * k, x: x + cx, y: Math.round(sp.horizon + (eye - q.C[1]) * s) + cy, radius: Math.round(q.r * s * 0.9), z: sp.depthOf(q.C[2]), ...(q.more ? q.more(t) : {}) }, t);
  }
}

/**
 * @param {[number, number]} size w, h in cm @param {(T: Build, o: any) => void} build
 * @param {{ deep?: number, seat?: [number, number], ramps?: any[], up?: number }} [more] deep: cm it reaches back · seat: [x, height] in cm
 */
function thing(size, build, more = {}) {
  const k = 0.354;
  return {
    size: [Math.round(size[0] * k), Math.round(size[1] * k)],
    ...(more.seat ? { seat: [Math.round(more.seat[0] * k), -Math.round(more.seat[1] * k)], seatCm: more.seat } : {}),
    ...(more.ramps ? { ramps: more.ramps.map(ramp) } : {}),
    paint(/** @type {any} */ ctx, /** @type {any} */ o) { if (!ctx.space) return; const T = new Build(ctx, o, more.deep ?? 60, typeof more.up === 'function' ? more.up(o) : more.up ?? 0); build(T, o); T.done(); },
    draw: drawLive,
  };
}
/** folds of cloth, no two of a width: a tone to add at u, v. lean: how far they run sideways on the way down */
function folds(/** @type {number} */ seed, /** @type {number} */ wide = 9, lean = 0.15, run = 13) {
  const at = [-60]; for (let i = 0; at[at.length - 1] < 420; i++) at.push(at[at.length - 1] + wide * (0.45 + 1.3 * h2(i, 1, seed)));
  return (/** @type {number} */ u, /** @type {number} */ v) => { const x = u + v * lean; let i = 0; while (at[i + 1] < x) i++; const e = (x - at[i]) / (at[i + 1] - at[i]), k = h2(i, 2, seed); if (noise(i * 2.7 + 4, v / run + i, seed + 5) < (run > 40 ? 0.3 : 0.44)) return 0; return e < 0.28 ? 0.4 + k : e > 0.74 ? -0.5 - k : 0; };
}
/** how a body lies under cloth, head at the left: [cm along, cm high], and the points that hold the cloth up */
const LYING = [[0, 9], [5, 19], [13, 23], [21, 20], [29, 14], [40, 20], [54, 23], [70, 22], [82, 24], [92, 20], [108, 15], [122, 16], [138, 12], [152, 13], [160, 23], [166, 26], [171, 22], [175, 9]], PEAKS = [[13, 2], [54, 2], [82, 3], [122, 2], [165, 3]];
/**
 * A sheet over somebody who lies still. Cloth hangs from what holds it up: few long folds run down from head, chest, hands, knees and feet; below the edge of the bed it falls in pipes to an uneven hem.
 * edge = height of the bed's edge over the foot of the picture (0: the sheet ends on the bed)
 */
function sheet(/** @type {Pen} */ p, /** @type {number} */ edge, /** @type {any} */ R, /** @type {number} */ t, /** @type {number} */ seed, high = 1) {
  const q = ramp(R), pipes = folds(seed, 12, 0, 90), U = p.w / 175, top = (/** @type {number} */ u) => { const x = clamp(u / U, 0, 175); let i = 0; while (i < LYING.length - 2 && LYING[i + 1][0] < x) i++; const [a, b] = LYING[i], [c, d] = LYING[i + 1], e = (x - a) / (c - a), g = e * e * (3 - 2 * e); return edge + (b + (d - b) * g) * high; };
  const hem = (/** @type {number} */ u) => (edge < 3 ? 0 : clamp(edge * (0.15 + 0.5 * noise(u / 31, 2, seed)) + pipes(u, 0) * 2 - (u < 14 || u > p.w - 16 ? 5 : 0), 0, edge));
  for (let x = 0; x < p.W; x++) {
    const u = (x + 0.5) / p.k, a = top(u), b = hem(u), s = clamp((top(u + 4) - top(u - 4)) / 8, -1, 1);
    for (let y = 0; y < p.H; y++) {
      const v = (p.H - y - 0.5) / p.k, d = a - v; if (d < 0 || v < b) continue;
      let c = t + (d < 2.6 ? 1 : d < 7 ? 0.5 : 0) + s * 1.3 * clamp(1 - d / 20, 0, 1) + (noise(x / 6, y / 4, seed) - 0.5) * 0.5;
      if (v < edge) c += pipes(u, v) * 0.85 - 0.5 * (1 - (v - b) / (edge - b + 0.1)); else c -= 0.5 * clamp((d - 9) / 14, 0, 1);
      p.pb.brush({ nx: clamp(-s * 0.7, -0.7, 0.7), ny: d < 4 ? -0.5 : 0 }); p.put(x, y, q, c);
    }
  }
  p.pb.brush({ nx: 0, ny: 0 });
  let n = seed; for (const [u0, m] of PEAKS) for (let i = 0; i < m; i++) {
    const a = (u0 + 5 * (h1(n++) - 0.5)) * U, e = (i - (m - 1) / 2) * (15 + 12 * h1(n++)) + 9 * (h1(n++) - 0.5), v0 = top(a) - 3, v1 = edge * 0.72 + (edge ? 0 : 1), sag = 4 * h1(n++), N = Math.ceil((v0 - v1) * p.k * 1.5);
    for (let k = 0; k <= N; k++) { const g = k / N, u = a + e * g ** 1.7, v = v0 + (v1 - v0) * g - sag * Math.sin(g * 3.14); if (v > top(u) - 1.6 || v < 0) continue; const x = p.X(u), y = p.Y(v); p.put(x, y, q, t - 1.3 + 0.5 * g); if (g > 0.12 && g < 0.8) p.put(x - 1, y, q, t + 0.9); }
  }
}
/** a wheel on a fork, foot at v = 0 */
const castor = (/** @type {Pen} */ p, /** @type {number} */ u, r = 4) => { p.tube(u, r, u, r * 2.6, 2, 'STEEL', 3); p.disc(u, r, r, 'IRON', 1.4, { rim: 2.6 }); p.r(u - 0.6, r - 0.6, 1.6, 1.6, 'STEEL', 4); };
/**
 * What people leave on a desk, a cabinet, a console: small things standing at odd places on a top of height y, from x0 to x1 cm, none evenly spaced.
 * only: names to choose from
 */
function clutter(/** @type {Build} */ T, /** @type {number} */ x0, /** @type {number} */ x1, /** @type {number} */ y, /** @type {number} */ z, /** @type {number} */ n, /** @type {string[]} */ only = ['mug', 'folders', 'papers', 'pens', 'books', 'ashtray', 'box', 'radio', 'plant', 'spike', 'lunch']) {
  const at = []; for (let i = 0; i < n; i++) at.push(x0 + (x1 - x0) * ((i + 0.15 + 0.7 * T.rnd()) / n));
  const bag0 = only.slice();
  for (const x of at) {
    const k = bag0.length ? bag0.splice(Math.floor(T.rnd() * bag0.length), 1)[0] : T.pick(only), zz = z + 14 * T.rnd();
    const put = (/** @type {number} */ w, /** @type {number} */ h, /** @type {(p: Pen) => void} */ f) => T.card({ x, y, z: zz, w, h }, f);
    if (k === 'mug') put(12, 11, (p) => { const R = p.rnd() > 0.5 ? 'OXBLOOD' : 'CREAM'; p.cyl(0, 0, 8.6, 10, R, 3.6, { chip: 0 }); p.tube(9, 3, 11, 5, 1, R, 3); p.tube(11, 5, 9, 8, 1, R, 4); p.r(1, 9, 6, 1, 'SEPIA', 1); });
    else if (k === 'folders') { const m = 2 + Math.floor(T.rnd() * 4); put(32, m * 3 + 3, (p) => { for (let i = 0; i < m; i++) { const u = 5 * p.rnd(), c = p.rnd(); p.fill(u, i * 3, 24 + 2 * p.rnd(), 3.2, c < 0.6 ? 'SAND' : c < 0.8 ? 'OXBLOOD' : 'PAPER', c < 0.6 ? 3.6 : 2.6, { chip: 0, vary: 0.2 }); if (p.rnd() > 0.5) p.r(u + 20, i * 3 + 1, 8, 1, 'PAPER', 3); } }); } else if (k === 'papers') put(30, 8, (p) => { p.poly([[0, 0], [26, 0], [30, 3], [5, 3.6]], 'PAPER', 2.8); p.r(4, 2.6, 22, 2, 'PAPER', 3.4); p.r(18, 4, 8, 2, 'IRON', 3); });
    else if (k === 'pens') put(9, 18, (p) => { p.cyl(1, 0, 7, 9, 'IRON', 3, { chip: 0 }); p.tube(3, 9, 1, 16, 1, 'TARP', 4); p.tube(5, 9, 5, 17, 1, 'OXBLOOD', 4); p.tube(6, 9, 8, 14, 1, 'NAVY', 4); });
    else if (k === 'books') put(26, 24, (p) => { let u = 0; for (let i = 0; i < 4; i++) { const w = 3.4 + 3 * p.rnd(), h = 16 + 7 * p.rnd(), R = ['OXBLOOD', 'PINE', 'SEPIA', 'NAVY'][Math.floor(p.rnd() * 4)]; if (i === 3) p.poly([[u, 0], [u + 4, 0], [u + 9, 17], [u + 5, 19]], R, 3.4); else { p.fill(u, 0, w, h, R, 3.2, { chip: 0 }); p.r(u, h * 0.7, w, 1.6, 'BRONZE', 4); } u += w + 0.3; } });
    else if (k === 'ashtray') put(14, 12, (p) => { p.cyl(0, 0, 13, 3.4, 'AQUA', 4, { axis: 'h', chip: 0 }); p.tube(5, 3, 2, 7, 1, 'PAPER', 3.6); p.r(8, 3, 2.4, 1.6, 'SEPIA', 2); p.r(5, 4, 3, 1, 'STEEL', 4); });
    else if (k === 'box') put(26, 17, (p) => { p.fill(0, 0, 26, 15, 'SEPIA', 3.4, { chip: 0 }); p.fill(0, 11, 26, 5, 'SEPIA', 4.2, { chip: 0 }); p.r(7, 3, 11, 6, 'PAPER', 2.8); p.r(9, 5, 7, 1, 'IRON', 2); });
    else if (k === 'radio') put(28, 30, (p) => { p.fill(0, 0, 26, 16, 'TIMBER', 3.4, { chip: 0.3 }); p.fill(2, 3, 13, 10, 'SAND', 3, { chip: 0, weave: true }); p.disc(20, 9, 2.6, 'BRONZE', 4); p.tube(22, 16, 27, 29, 0.8, 'STEEL', 5); });
    else if (k === 'plant') put(20, 30, (p) => { p.poly([[5, 0], [14, 0], [16, 9], [3, 9]], 'RUST', 3.6); for (const [a, b] of [[2, 26], [7, 29], [13, 27], [18, 20], [0, 16]]) { p.tube(9, 9, a, b, 1.4, 'GRASS', 3.6); p.r(a - 1.4, b - 2, 3.4, 2.4, 'GRASS', 4.4); } if (p.rnd() > 0.5) p.r(16, 9, 3, 2, 'SEPIA', 4); });
    else if (k === 'spike') put(14, 16, (p) => { p.r(6, 0, 1, 16, 'STEEL', 5); p.r(2, 0, 10, 2, 'IRON', 2); for (let i = 0; i < 3; i++) p.r(1 + 3 * p.rnd(), 3 + i * 3.4, 9, 2, 'PAPER', 2.6 + (i & 1)); });
    else if (k === 'lunch') put(22, 15, (p) => { p.poly([[2, 0], [18, 0], [19, 11], [15, 14], [4, 13]], 'SEPIA', 4, (u) => (u > 13 ? -1 : 0)); p.r(6, 10, 9, 1, 'SEPIA', 2.4); });
    else if (k === 'phone') put(26, 15, (p) => phone(p, 0, 0));
    else if (k === 'lamp') put(30, 40, (p) => {
      const a = p.rnd() > 0.5, u = (/** @type {number} */ v) => (a ? v : 29 - v), e = 5 * p.rnd(), R = p.rnd(), S = R < 0.4 ? 'PINE' : R < 0.7 ? 'IRON' : 'OXBLOOD', B = p.rnd() > 0.4 ? 'BRONZE' : 'STEEL';
      p.cyl(u(12) - 7, 0, 14, 2.4, 'IRON', 2.6, { axis: 'h', chip: 0 }); p.tube(u(12), 2, u(7), 19 + e, 1.8, B, 4); p.tube(u(7), 19 + e, u(15), 31 + e, 1.8, B, 4); p.poly([[u(11), 34 + e], [u(18), 35 + e], [u(27), 22 + e], [u(12), 22 + e]], S, 3.4, (_u, v) => (v > 31 + e ? 1 : 0)); p.r(Math.min(u(13), u(25)), 21 + e, 12, 1.4, 'PAPER', 2.6);
    });
  }
}
/** a desk telephone with a dial */
const phone = (/** @type {Pen} */ p, /** @type {number} */ u, /** @type {number} */ v, R = 'IRON', off = false) => { p.poly([[u + 2, v], [u + 23, v], [u + 19, v + 9], [u + 6, v + 9]], R, 2.6, (a, b) => (b > v + 7 ? 1 : 0)); p.disc(u + 12.5, v + 5, 3.6, 'PAPER', 2.4, { rim: 3, rimR: R }); if (!off) { p.fill(u, v + 9.5, 25, 3.2, R, 3, { chip: 0 }); p.r(u, v + 8, 5, 3, R, 2); p.r(u + 20, v + 8, 5, 3, R, 2); } else { p.r(u + 7, v + 9, 2, 2.4, R, 3.4); p.r(u + 16, v + 9, 2, 2.4, R, 3.4); } };
/** a reel of tape: its spokes at angle a */
const reelAt = (/** @type {(u: number, v: number, w: number, h: number, R: any, t: number, e?: number) => void} */ dot, /** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ r, /** @type {number} */ a, e = 0.25) => { for (let i = 0; i < 3; i++) { const b = a + i * 2.094; for (const q of [0.34, 0.56, 0.78]) dot(u + Math.cos(b) * r * q - 1.1, v + Math.sin(b) * r * q - 1.1, 2.2, 2.2, 'STEEL', q > 0.7 ? 3.4 : 4.4, e); } };
/** sheets that fell on the floor, n of them, lying each its own way */
const papers = (/** @type {Build} */ T, /** @type {number} */ x, /** @type {number} */ z, /** @type {number} */ w, /** @type {number} */ d, /** @type {number} */ n) => T.floor(x, z, w, d, (p) => { for (let i = 0; i < n; i++) { const u = 8 + (w - 30) * p.rnd(), v = 2 + (d - 10) * p.rnd(), s = 4 * p.rnd(), c = p.rnd(); p.poly([[u + s, v], [u + 13 + s, v + 1], [u + 15 - s, v + 7], [u - s, v + 6]], c > 0.85 ? 'SAND' : 'PAPER', c > 0.5 ? 3 : 2.4); if (c > 0.6) p.r(u + 3, v + 3, 7, 1, 'IRON', 2.6); } });
/** a portable reel recorder standing at x, y, z: its lid off, a microphone before it */
function reelDeck(/** @type {Build} */ T, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ z, /** @type {boolean} */ run, spin = 1) {
  T.block({ x, y, z, w: 42, h: 11, d: 30, side: ['OXBLOOD', 2], top: ['STEEL', 3, 0] }, (p) => { p.fill(0, 0, 42, 11, 'OXBLOOD', 3, { chip: 0.6, under: 'SAND' }); for (let i = 0; i < 5; i++) p.r(4 + i * 4.4, 2, 3, 3, 'CREAM', i === 2 ? 2 : 4); p.disc(37, 5.6, 2.4, 'IRON', 3, { rim: 4.4 }); });
  const c = T.card({ x, y: y + 11, z: z + 18, w: 42, h: 24 }, (p) => { p.fill(0, 0, 42, 23, 'STEEL', 2.8, { chip: 0 }); for (const [u, r] of [[10.5, 8.6], [31, 8.6]]) { p.disc(u, 13, r, 'STEEL', 4, { rim: 5 }); p.disc(u, 13, u < 20 ? 7 : 5, 'SEPIA', 2); p.disc(u, 13, 2.4, 'PAPER', 3); } p.r(17, 2, 8, 4, 'IRON', 1.6); p.tube(6, 5, 18, 4, 0.8, 'SEPIA', 4); p.tube(36, 5, 24, 4, 0.8, 'SEPIA', 4); });
  T.card({ x: x + 30, y, z: z - 6, w: 16, h: 9 }, (p) => { p.r(4, 0, 6, 2, 'IRON', 2); p.tube(7, 2, 5, 6, 1, 'STEEL', 4); p.disc(4.6, 7, 2.4, 'STEEL', 4, { rim: 2.4 }); });
  if (run) { T.act(c, (rect, t) => { const a = Math.round(t * 2.4 * spin * 4) / 4; reelAt(rect, 10.5, 13, 8, a, 0.2); reelAt(rect, 31, 13, 8, a * 1.25 + 0.6, 0.2); rect(18, 2.6, 2 + 5 * noise(t * 7, 1, T.seed), 2, 'CRT', 3, 1); rect(37, 20, 1.8, 1.8, 'RED', 3, t % 1.4 < 0.9 ? 1.4 : 0.3); }); }
  return c;
}
/** a large spoked wheel */
const wheel = (/** @type {Pen} */ p, /** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ r, d = 0) => {
  const n = Math.max(20, Math.round(r * p.k * 7)), put = (/** @type {number} */ q, /** @type {any} */ R, /** @type {number} */ t) => { for (let i = 0; i < n; i++) { const a = (i / n) * 6.2832; p.put(Math.floor(u * p.k + Math.cos(a) * q * p.k), Math.floor(p.H - v * p.k - Math.sin(a) * q * p.k - 0.01), ramp(R), t + (Math.sin(a) > 0.5 ? 0.8 : 0)); } };
  for (let i = 0; i < 7; i++) { const a = (i / 7) * 6.2832 + 0.3; p.tube(u, v, u + Math.cos(a) * (r - 2), v + Math.sin(a) * (r - 2), 0.5, 'STEEL', 2.4 + d); }
  put(r - 0.5, 'IRON', 1.4 + d * 0.5); put(r - 1.6, 'IRON', 2 + d * 0.5); put(r - 4.4, 'STEEL', 4 + d); p.disc(u, v, 3, 'STEEL', 4 + d);
};
/** a closed bag of rubbered cloth, something long and heavy in it */
function bag(/** @type {Build} */ T, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ z, /** @type {any} */ o) {
  const R = o.color ?? T.pick(['IRON', 'NAVY', 'IRON']), f = folds(T.seed + 9, 11, 0.7), t = R === 'IRON' ? 2.6 : 2.4, L = 182, a = 1 + 2.4 * T.rnd();
  T.caster(x, y + 14, z + 4, 170, 44);
  T.card({ x, y, z: z + 2, w: L, h: 34, shadow: true }, (p) => {
    p.poly([[2, 3], [0, 9], [6, 20], [18, 27], [30, 25], [38, 20], [52, 27], [76, 30], [98, 25], [124, 21], [146, 18], [156, 24], [166, 25], [175, 16], [181, 8], [180, 2], [150, 0], [60, 0], [20, 0]], R, t, (u, v) => (v > 15 + 7 * Math.sin(u * 0.045) ? 1.1 : v < 6 ? -1 : 0) + f(u, v * 1.4) * 0.7);
    // the zip runs along the top edge of the near side, its tag hangs at the head end
    for (let u = 12; u < 168; u += 2.4) p.r(u, 15 + a * Math.sin(u * 0.03 + T.seed % 5), 1.4, 1, 'STEEL', (Math.round(u / 2.4) % 3) ? 3.4 : 5); p.r(12, 15, 3, 4, 'BRONZE', 4);
    for (const u of [44, 136]) { p.r(u, 2, 7, 12, R, t + 1.6); p.r(u + 2, 3, 3, 9, R, t - 1); }
    if (o.tag !== false) { p.tube(170, 12, 173, 8, 0.6, 'PAPER', 3); p.r(169, 1, 9, 7, 'PAPER', 2.8); p.r(171, 4, 5, 1, 'IRON', 2); }
  });
}

/** @type {Record<string, any>} */
export const THINGS = {

  // ======================================================================== the ward
  // state: made | unmade | stripped | covered (a form under the sheet) | empty (rails only) · era: iron | crank · straps · end: seen from its foot end
  hospital_bed: thing([212, 112], (T, o) => {
    const era = o.era ?? T.pick(['iron', 'iron', 'crank']), st = o.state ?? T.pick(['made', 'unmade', 'made']), F = era === 'iron' ? (o.frame ?? T.pick(['PLASTER', 'PLASTER', 'GREEN'])) : 'STEEL', ft = F === 'PLASTER' ? 4 : 3.4, B = o.blanket ?? T.pick(['PINE', 'CLOTH', 'OXBLOOD', 'NAVY']);
    const bars = (/** @type {Pen} */ p, /** @type {number} */ h, /** @type {number} */ n) => {
      const w = p.w; p.tube(1, 0, 1, h - 5, 3.4, F, ft); p.tube(w - 4, 0, w - 4, h - 5, 3.4, F, ft); p.tube(3, h - 2, w - 5, h - 2, 3.4, F, ft + 0.4); p.tube(3, 30, w - 5, 30, 2.4, F, ft - 0.6);
      for (let i = 1; i < n; i++) p.tube((w / n) * i - 1, 30, (w / n) * i - 1, h - 3, 1.6, F, ft - (i % 2 ? 0.6 : 1.2));
      p.run(3, h * 0.5, 9); p.r(0, 0, 5, 4, 'IRON', 1);
    };
    if (o.end) {                                                                            // head to the wall, foot to us
      T.card({ y: 0, z: 200, w: 92, h: 112 }, (p) => bars(p, 112, 6));
      if (st !== 'empty') T.block({ y: 44, z: 6, w: 88, h: 15, d: 190, side: ['CLOTH', 3.4], top: (/** @type {Pen} */ p) => { p.fill(0, 0, p.w, p.h, 'CLOTH', 4.6, { chip: 0 }); if (st !== 'stripped') { p.fill(0, 0, p.w, p.h * 0.68, B, 3.4, { chip: 0, vary: 0.9 }); p.fill(0, p.h * 0.64, p.w, p.h * 0.08, 'CLOTH', 5.4, { chip: 0 }); } else { p.disc(40, 90, 22, 'SEPIA', 3.2, { rv: 30 }); } } }, (p) => p.fill(0, 0, p.w, p.h, 'CLOTH', 3.6, { chip: 0, weave: true }));
      if (st !== 'empty' && st !== 'stripped') T.block({ x: 2, y: 59, z: 150, w: 62, h: 10, d: 36, side: ['CLOTH', 4], top: ['CLOTH', 5.6, 0] }, (p) => p.fill(0, 0, p.w, p.h, 'CLOTH', 4.8, { chip: 0, vary: 0.8 }));
      if (st === 'covered') for (const [z, h, w] of [[14, 20, 34], [50, 16, 46], [104, 24, 56], [146, 17, 24]]) T.block({ x: 0, y: 59, z, w, h, d: 34, side: ['CLOTH', 3.4, 0], top: ['CLOTH', 5, 0] }, (p) => p.fill(0, 0, p.w, p.h, 'CLOTH', 4.4, { chip: 0, vary: 1.1 }));
      T.card({ y: 0, z: 0, w: 92, h: 88, shadow: true }, (p) => { bars(p, 88, 6); if (st !== 'empty' && o.chart !== false) { p.fill(30, 48, 24, 32, 'IRON', 3); p.paper(32, 49, 20, 27, 2.8); } });
      return;
    }
    const L = 206, hh = 108, fh = 84;
    // the far rail and legs, then mattress, bedding, the near rail
    T.card({ z: 88, w: L, h: 46 }, (p) => { p.tube(4, 40, L - 4, 40, 3, F, ft - 1.4); p.tube(4, 0, 4, 40, 3, F, ft - 1.6); p.tube(L - 7, 0, L - 7, 40, 3, F, ft - 1.6); });
    T.caster(0, 40, 4, L, 86);
    if (st !== 'empty') {
      const sag = 2, slept = st === 'unmade', fold = folds(T.seed, 12, 0.25);
      T.block({ y: 44, z: 3, w: L - 10, h: 17, d: 82, side: ['CLOTH', 3.2], top: (/** @type {Pen} */ p) => {
        p.fill(0, 0, p.w, p.h, 'CLOTH', 4.8, { chip: 0, vary: 0.8 });
        if (st === 'stripped') { p.disc(96, 40, 30, 'SEPIA', 3.4, { rv: 22 }); p.disc(150, 30, 12, 'SEPIA', 3.8, { rv: 12 }); } else if (slept) p.poly([[70, 0], [196, 0], [196, 82], [104, 82], [88, 44]], B, 3.6); else p.fill(52, 0, p.w, p.h, B, 3.7, { chip: 0, vary: 0.8 });
      } }, (p) => {
        p.fill(0, 0, p.w, p.h, 'CLOTH', st === 'stripped' ? 3.8 : 4.2, { chip: 0, vary: 0.8, weave: st === 'stripped' });
        if (st === 'stripped') { for (let u = 14; u < p.w; u += 27 + 5 * p.rnd()) p.r(u, 5 + 3 * p.rnd(), 2.6, 3, 'NAVY', 2); p.r(0, 8, p.w, 0.5, 'CLOTH', 2.6); }
      });
      if (st !== 'stripped') {
        // what hangs over the near side: a tucked edge, or a blanket pushed to the foot that drags on the floor
        if (slept) { const y0 = T.rnd() > 0.4 ? 3 : 20; T.card({ x: 34, y: y0, z: 0, w: 118, h: 66 - y0 }, (p) => { const H = p.h; p.poly([[6, H - 6], [26, H], [58, H - 4], [92, H - 1], [117, H - 6], [115, 30], [104, 22], [96, 2], [62, 0], [52, 14], [34, 18], [24, 34], [10, 36]], B, 3, (u, v) => fold(u, v) + (v > H - 7 ? 0.8 : 0)); p.poly([[6, H - 6], [26, H], [40, H - 3], [30, H - 14], [10, H - 18]], 'CLOTH', 5); }); } else if (st !== 'covered')
          T.card({ x: 24, y: 32, z: 1, w: 146, h: 31 }, (p) => { p.fill(0, 4 + sag, p.w, p.h, B, 3, { chip: 0, vary: 1 }); p.hole(0, 0, 40, 5); p.hole(96, 0, 30, 6); p.fill(0, 10, 11, 21, 'CLOTH', 5, { chip: 0 }); for (const u of [33, 71, 88, 124]) p.r(u, 4, 1.4, 16 + 8 * p.rnd(), B, 2); });
        // pillow: dented when slept in
        T.block({ x: -80, y: 61, z: 22, w: 42, h: 12, d: 44, side: ['CLOTH', 4, 0], top: ['CLOTH', 5.6, 0] }, (p) => { p.fill(0, 0, p.w, p.h, 'CLOTH', 4.8, { chip: 0, vary: 0.7 }); p.hole(0, p.h - 2.5, 4, 3); p.hole(p.w - 4, p.h - 2.5, 5, 3); if (slept) p.hole(15, p.h - 3, 14, 4); p.r(6, 3, 9, 1, 'CLOTH', 3.6); });
      }
      if (st === 'covered') T.card({ x: -3, y: 46, z: 1, w: 186, h: 44, shadow: true }, (p) => sheet(p, 15, 'CLOTH', 4.3, T.seed + 3));
    } else T.block({ y: 37, z: 4, w: L - 8, h: 2, d: 80, shadow: false, side: () => {}, top: (/** @type {Pen} */ p) => {          // the net of wire links: it hangs through in the middle, a few links are out
      const q = ramp('STEEL'), f = Math.max(3, Math.round(7 * p.k)); for (let y = 0; y < p.H; y++) for (let x = 0; x < p.W; x++) { const g = Math.sin((x / p.W) * 3.14), y1 = y + Math.round(g * 3); if (((x + y1) % f === 0 || (x - y1 + 900) % f === 0) && h2(Math.floor(x / f), Math.floor(y / f), T.seed) > 0.1) p.put(x, y, q, 3.6 - g * 1.2 + (h2(x, y, 3) > 0.85 ? 1 : 0)); }
      for (let u = 3; u < p.w; u += 9) { p.r(u, 0, 1.6, 5, 'STEEL', 4.4); p.r(u, p.h - 5, 1.6, 5, 'STEEL', 2.6); }
    } }, () => {});
    T.card({ z: 0, w: L, h: 46 }, (p) => { p.fill(2, 36, L - 4, 5, F, ft, { chip: 0.9, under: 'RUST' }); if (era === 'crank') { p.tube(150, 12, 196, 30, 2, 'IRON', 3); p.r(192, 26, 8, 2, 'IRON', 4); p.tube(40, 30, 60, 14, 2, 'IRON', 2.4); } });
    // head and foot ends, seen nearly on their edge
    const end = (/** @type {number} */ x, /** @type {number} */ h) => { T.card({ x, z: 86, w: 5, h }, (p) => p.cyl(0, 0, 4, h, F, ft - 1)); T.card({ x, z: 44, w: 4, h: h - 10 }, (p) => p.cyl(0, 32, 2, h - 42, F, ft - 1.2)); T.card({ x, z: 0, w: 5, h, shadow: true }, (p) => { p.cyl(0, 6, 4.4, h - 9, F, ft); p.disc(2.2, h - 2, 2.8, F, ft + 1, { ball: true }); p.disc(2.4, 3, 3, 'IRON', 1.4); p.run(2, h * 0.55, 12); }); T.side({ x, y: 0, z: 2, w: 84, h }, (p) => { p.r(0, h - 9, 84, 4, F, ft); p.r(0, 34, 84, 3.4, F, ft - 1); for (const u of [26, 56]) p.r(u, 36, 5, h - 45, F, ft - 1.2); }); };
    end(-L / 2 + 2, hh); end(L / 2 - 2, fh);
    if (o.straps) for (const x of [-36, 46]) T.card({ x, y: 30, z: -1, w: 9, h: 34 }, (p) => { p.fill(1, 0, 6, 34, 'SEPIA', 3.2, { vary: 0.3 }); p.r(1, 9, 6, 4, 'STEEL', 5); p.r(2.6, 10, 2.5, 2, 'SEPIA', 1); });
    if (st !== 'empty' && era === 'iron' && o.chart !== false) T.card({ x: L / 2 - 1, y: 42, z: -2, w: 16, h: 30 }, (p) => { p.fill(0, 0, 15, 27, 'IRON', 2.6); p.paper(1.5, 1, 12, 21, 2.8); p.r(4, 23, 7, 3, 'STEEL', 4.6); });
    // what stands under it or beside it: slippers kicked off, a bedpan, a case packed to go home, or nothing
    const left = o.slippers === true ? 0 : o.slippers === false ? 1 : T.rnd(), lx = -60 + 110 * T.rnd();
    if (left < 0.24) { const C = T.pick(['OXBLOOD', 'SEPIA', 'NAVY']), g = 20 + 16 * T.rnd(); T.card({ x: lx, z: -4, w: 15, h: 7 }, (p) => { p.poly([[0, 0], [15, 0], [14, 3], [8, 6], [4, 4], [0, 3]], C, 3.4); p.r(1, 2, 4, 1, C, 1.4); }); T.card({ x: lx + g, z: 6 + 10 * T.rnd(), w: 10, h: 7 }, (p) => { p.poly([[0, 0], [9, 0], [10, 4], [6, 6], [1, 5]], C, 2.8); p.r(3, 2, 4, 2, 'INK', 1); }); } else if (left > 0.72 && left < 0.84) T.card({ x: lx, z: 30, w: 30, h: 13 }, (p) => { p.poly([[0, 11], [26, 11], [22, 0], [5, 0]], 'PLASTER', 4); p.r(0, 11, 28, 2, 'NAVY', 3); }); else if (left >= 0.84) T.block({ x: lx, z: 26, w: 56, h: 17, d: 34, side: ['SEPIA', 2], top: ['SEPIA', 3, 0], shadow: false }, (p) => { p.fill(0, 0, 56, 17, 'SEPIA', 3, { chip: 0.8, under: 'SAND' }); p.r(0, 9, 56, 1, 'SEPIA', 1.4); p.r(22, 12, 12, 2.4, 'IRON', 3); for (const u of [8, 44]) p.r(u, 7, 4, 4, 'BRONZE', 4); });
  }, { deep: 90, seat: [20, 62] }),
  // load: none | sheet (a form under it) | bag (a closed body bag) | linen · straps
  gurney: thing([200, 96], (T, o) => {
    const load = o.load ?? T.pick(['none', 'sheet', 'linen']), L = 190, fold = folds(T.seed, 9, 0.5);
    T.card({ z: 52, w: L, h: 72 }, (p) => { castor(p, 24, 6); castor(p, L - 24, 6); p.tube(24, 14, 152, 64, 3.6, 'STEEL', 2); p.tube(L - 24, 14, 38, 64, 3.6, 'STEEL', 2); });
    T.caster(0, 30, 2, L - 10, 52);
    T.block({ y: 70, z: 2, w: L - 8, h: 9, d: 50, side: ['NAVY', 2.6], top: ['NAVY', 3.6, 0] }, (p) => { p.fill(0, 0, p.w, p.h, 'NAVY', 2.8, { chip: 0, vary: 0.6 }); p.r(60, 1, 1, 7, 'NAVY', 1.4); p.r(124, 0, 9, 3, 'CLOTH', 4); });
    T.card({ w: L, h: 74, shadow: true }, (p) => {
      castor(p, 22, 7); castor(p, L - 22, 7); p.tube(L - 22, 15, 36, 65, 4.6, 'STEEL', 3); p.tube(22, 15, L - 36, 65, 4.6, 'STEEL', 4); p.tube(22, 18, L - 22, 18, 3, 'STEEL', 3); p.disc(95, 40.5, 4, 'IRON', 2.4, { rim: 4, rimR: 'STEEL' }); if (T.seed % 3) { p.cyl(70, 20, 46, 10, T.seed % 3 > 1 ? 'PINE' : 'IRON', 3, { axis: 'h', chip: 1 }); p.r(116, 23, 6, 4, 'BRONZE', 4); p.r(80, 18, 2, 13, 'STEEL', 4); p.r(105, 18, 2, 13, 'STEEL', 4); }
      p.fill(0, 66, L, 5, 'STEEL', 3.6, { chip: 0.7 }); p.tube(2, 71, 2, 74, 3, 'IRON', 2);
    });
    T.block({ x: -L / 2 + 24, y: 79, z: 12, w: 34, h: 7, d: 30, side: ['CLOTH', 3.6], top: ['CLOTH', 5, 0] }, (p) => p.fill(0, 0, p.w, p.h, 'CLOTH', 4.4, { chip: 0 }));
    if (load === 'sheet') T.card({ x: 2, y: 47, z: -1, w: 184, h: 60, shadow: true }, (p) => sheet(p, 32, 'CLOTH', 4.2, T.seed + 3));
    if (load === 'bag') bag(T, 4, 79, 4, o);
    if (load === 'linen') T.card({ x: 30, y: 78, z: 6, w: 70, h: 30 }, (p) => { p.poly([[0, 0], [4, 14], [18, 23], [34, 19], [50, 27], [64, 16], [70, 0]], 'CLOTH', 4.3, (u, v) => fold(u, v)); p.r(38, 6, 12, 4, 'GREEN', 4); });
    if (o.straps ?? load === 'sheet') for (const [x, h] of [[-37, 29], [28, 22]]) T.card({ x, y: load === 'none' ? 64 : 72, z: -2, w: 6, h: load === 'none' ? 17 : h }, (p) => { p.fill(0, 0, 5, p.h, 'OXBLOOD', 3, { chip: 0 }); p.r(0, 6, 5, 3, 'STEEL', 5); });
  }, { deep: 60, seat: [40, 80] }),
  // a closed body bag on the floor. tag · zip: how far open 0..0.25 (nothing to see in it)
  body_bag: thing([186, 30], (T, o) => { bag(T, 0, 0, 0, o); }, { deep: 60 }),
  // load: bottle | bag | both | none · spilled · era
  drip_stand: thing([46, 196], (T, o) => {
    const load = o.load ?? T.pick(['bottle', 'bag', 'bottle']), lvl = o.level ?? 0.25 + 0.6 * T.rnd();
    T.card({ z: 18, w: 40, h: 12 }, (p) => { p.tube(20, 10, 4, 5, 2, 'STEEL', 2); p.disc(4, 3, 3, 'IRON', 1.4); p.tube(20, 10, 36, 5, 2, 'STEEL', 2); p.disc(36, 3, 3, 'IRON', 1.4); });
    const c = T.card({ w: 46, h: 196, shadow: true }, (p) => {
      p.tube(23, 10, 9, 5, 2.4, 'STEEL', 3); p.disc(8, 3, 3, 'IRON', 1.6); p.tube(23, 10, 38, 5, 2.4, 'STEEL', 2.6); p.disc(38, 3, 3, 'IRON', 1.6);
      p.cyl(20.6, 8, 4.8, 92, 'STEEL', 3.8, { chip: 0.9 }); p.cyl(21.6, 100, 2.6, 86, 'STEEL', 4.6); p.r(20, 98, 6, 5, 'IRON', 2.6); p.r(26, 99, 4, 2, 'IRON', 3.4);
      p.tube(11, 187, 35, 187, 2, 'STEEL', 4); p.r(10, 185, 2, 5, 'STEEL', 4.6); p.r(35, 185, 2, 5, 'STEEL', 3.4);
      if (load === 'bottle' || load === 'both') { p.fill(4, 152, 12, 26, 'AQUA', 3.4, { chip: 0, vary: 0.2 }); p.fill(5, 153, 10, 24 * lvl, o.fluid ?? 'PAPER', 1.6, { chip: 0, vary: 0.2, bevel: 0.6 }); p.r(4, 160, 12, 8, 'PAPER', 3); p.lines(5, 161, 9, 6, 'IRON', 2.4); p.r(7, 148, 6, 4, 'OXBLOOD', 3); p.r(8, 178, 4, 8, 'STEEL', 3); p.r(9, 138, 3, 8, 'AQUA', 4.6); }
      if (load === 'bag' || load === 'both') { p.fill(30, 156, 13, 24, 'CLOTH', 4, { chip: 0, vary: 0.3 }); p.fill(31, 157, 11, 22 * lvl, o.fluid ?? 'TILE', 4, { chip: 0, vary: 0.2 }); p.r(33, 165, 7, 6, 'NAVY', 2); p.r(35, 180, 2, 6, 'STEEL', 3); p.r(35, 150, 3, 6, 'AQUA', 4.4); }
      // the line hangs in a long bow, and ends where somebody pulled it out
      if (load !== 'none') { const a = load === 'bag' ? 36 : 10, P = [[a, 148], [a + 3, 116], [a - 2, 80], [a + 9, 54], [a + 18, 62]]; p.curve(P, 0.8, 'CLOTH', 4); p.r(a + 17, 58, 3, 5, 'PAPER', 3.4); }
      p.r(17, 120, 12, 2, 'TARP', 4); p.r(25, 112, 6, 10, 'PAPER', 2.6);
    });
    if (load !== 'none') T.act(c, (rect, t) => { const k = (t + T.seed) % 1.7, a = load === 'bag' ? 36 : 9.6; if (k < 0.5) rect(a, 145 - 5 * k * 2, 1, 2, 'SALT', 3, 0.3); });
    if (o.spilled) T.floor(14, -14, 50, 16, (p) => { p.disc(24, 8, 20, 'AQUA', 2.4, { rv: 6 }); p.disc(38, 11, 8, 'AQUA', 3, { rv: 3 }); for (let i = 0; i < 5; i++) p.r(8 + 36 * p.rnd(), 3 + 9 * p.rnd(), 3, 2, 'SALT', 2.6); });
  }, { ramps: ['SALT'] }),
  // state: closed | open | half | torn · color: a ramp · w: cm
  ward_curtain: thing([190, 214], (T, o) => {
    const w = o.w ?? 180, st = o.state ?? T.pick(['half', 'closed', 'open']), R = o.color ?? T.pick(['GREEN', 'TILE', 'CREAM']), fold = folds(T.seed + 4, 17, 0.02, 80), cw = st === 'closed' || st === 'torn' ? w - 4 : st === 'half' ? w * 0.56 : w * 0.2;
    T.card({ z: 2, w: w + 8, h: 214, shadow: false }, (p) => { p.cyl(0, 206, p.w, 2.6, 'STEEL', 3.6, { axis: 'h' }); for (const u of [1, p.w - 4]) { p.cyl(u, 0, 3, 212, 'STEEL', 3); p.r(u - 1, 0, 5, 3, 'IRON', 1.4); } for (let u = 6; u < p.w - 4; u += u < cw ? 9 : 23 + 20 * p.rnd()) p.r(u, 203, 2, 4, 'IRON', 3); });
    T.card({ x: -w / 2 + cw / 2, y: 18, z: 0, w: cw, h: 186, shadow: true }, (p) => {
      const tight = st === 'open' ? folds(T.seed, 9, 0, 80) : fold, H = p.h;
      p.poly([[0, H], [cw, H], [cw, 4], [cw * 0.9, 0], [cw * 0.7, 3], [cw * 0.52, 1], [cw * 0.3, 4], [cw * 0.14, 0], [0, 3]], R, 3.4, (u, v) => tight(u, v) * (0.5 + 0.6 * (1 - v / H)) + (v > H - 7 ? 0.8 : 0) + (v < 14 ? -0.7 : 0));
      if (st === 'torn') { p.hole(cw * 0.55, H - 30, cw * 0.2, 31); p.hole(cw * 0.58, H - 46, cw * 0.12, 17); p.poly([[cw * 0.52, H - 28], [cw * 0.76, H - 30], [cw * 0.72, H - 74], [cw * 0.6, H - 58]], R, 1.8); }
      if (o.stain ?? p.rnd() > 0.55) { const u = cw * (0.15 + 0.7 * p.rnd()), v = 14 + 60 * p.rnd(); p.soot(u, v, 9 + 6 * p.rnd(), 12 + 8 * p.rnd(), 0.84); }          // an old stain
    });
  }, { deep: 10 }),
  // three leaves of cloth in a tube frame. flip, yaw
  folding_screen: thing([150, 170], (T, o) => {
    const R = o.color ?? T.pick(['CREAM', 'GREEN', 'CLOTH']), f = folds(T.seed, 13, 0, 80), yaw = T.sn, c = T.c;
    for (const [x, a] of [[-50, 0.5], [0, -0.42], [48, 0.36]]) { T.c = Math.cos(Math.atan2(yaw, c) + a); T.sn = Math.sin(Math.atan2(yaw, c) + a); const s = T.P; T.P += (x / 100) * c * T.m; T.card({ z: 0, w: 52, h: 168, shadow: true }, (p) => { p.fill(3, 22, 46, 138, R, 3.4, { chip: 0, vary: 0.4 }); p.poly([[3, 22], [49, 22], [49, 160], [3, 160]], R, 3.4, (u, v) => f(u + x, v) * 0.8 + (v > 150 ? 0.6 : 0)); for (const u of [1, 48]) { p.cyl(u, 4, 3, 162, 'PLASTER', 4); castor(p, u + 1.5, 2); } p.tube(2, 162, 50, 162, 3, 'PLASTER', 4.6); p.tube(2, 21, 50, 21, 2.4, 'PLASTER', 3); }); T.P = s; }
    T.c = c; T.sn = yaw;
  }, { deep: 30 }),
  // state: shut | open | broken | looted · a glass front, bottles behind it
  medicine_cabinet: thing([84, 178], (T, o) => {
    const st = o.state ?? T.pick(['shut', 'shut', 'open']), R = o.color ?? 'PLASTER', few = st === 'looted' ? 0.72 : st === 'broken' ? 0.4 : 0.12;
    const inside = (/** @type {Pen} */ p, /** @type {number} */ u0, /** @type {number} */ w) => {
      p.fill(u0, 62, w, 108, 'TILE', 1.4, { chip: 0, bevel: 0 });
      [62, 89, 116, 143].forEach((v, row) => {
        p.r(u0, v, w, 2, 'TILE', 3.6);
        for (let u = u0 + 2; u < u0 + w - 5;) {
          const k = p.rnd(), bw = 4 + 5 * p.rnd(), bh = 8 + 12 * p.rnd(), C = p.rnd();
          if (k > few) { if (row === 1 && k > 0.8) { p.fill(u, v + 2, 11, 7, 'PAPER', 2.6, { chip: 0 }); p.r(u + 3, v + 5, 5, 2, 'RED', 2); u += 12; continue; } const Q = C < 0.4 ? 'SEPIA' : C < 0.7 ? 'AQUA' : C < 0.88 ? 'PAPER' : 'PINE'; p.cyl(u, v + 2, bw, bh, Q, Q === 'PAPER' ? 2 : 3, { chip: 0 }); p.r(u + bw * 0.3, v + 2 + bh, bw * 0.5, 2.4, 'IRON', 3); if (bw > 6) p.r(u, v + 5, bw, 4, 'PAPER', 2.8); } else if (st !== 'shut' && p.rnd() > 0.6) { p.cyl(u, v + 2, 11, 4, 'SEPIA', 2.6, { axis: 'h', chip: 0 }); u += 6; }
          u += bw + 1.4 + 3 * p.rnd();
        }
      });
    };
    const c = T.block({ w: 78, h: 176, d: 36, side: [R, 2.8, 0.8], top: [R, 4, 0] }, (p) => {
      p.fill(0, 0, 78, 176, R, 3.4, { chip: 0.8, dirt: 0.7, under: 'RUST' });
      inside(p, 5, 68);
      for (const u of [3, 41]) { p.fill(u, 6, 35, 46, R, 3.6, { chip: 0.5 }); p.r(u + 4, 10, 27, 0.8, R, 2.4); } p.r(36, 30, 2, 7, 'STEEL', 5); p.r(42, 30, 2, 7, 'STEEL', 5);
      const leaf = (/** @type {number} */ u, /** @type {boolean} */ gone) => { for (const [a, b, d, e] of [[u, 59, 3.4, 114], [u + 31, 59, 3.4, 114], [u, 59, 34, 3.4], [u, 169.6, 34, 3.4]]) p.fill(a, b, d, e, R, 4, { chip: 0.4 }); if (!gone) p.glint(u + 3.4, 62, 28, 107, 0.3); };
      if (st !== 'open') leaf(4, false); leaf(39, st === 'broken' || st === 'looted');
      if (st === 'broken' || st === 'looted') { p.poly([[42, 62], [50, 62], [45, 80]], 'SNOW', 4); p.poly([[70, 170], [70, 150], [60, 170]], 'SNOW', 4.4); p.poly([[70, 62], [62, 62], [70, 74]], 'SNOW', 3.6); p.crack(18, 118, 14, 'SNOW', 5); }
      p.r(36, 108, 2, 8, 'STEEL', 5); if (st === 'shut') p.r(37, 104, 4, 5, 'BRONZE', 4);
      p.r(20, 51, 6, 6, 'RED', 2); p.r(22, 49.4, 2, 9, 'PAPER', 3.4); p.r(18, 53, 10, 2, 'PAPER', 3.4);
    });
    if (st === 'open' || st === 'looted') T.side({ x: -37, y: 59, z: -33, w: 33, h: 114 }, (p) => { p.fill(0, 0, 33, 114, R, 3.6, { chip: 0.5 }); p.glass(4, 4, 25, 106, { R: 'TILE', t: 2.4 }); });
    if (T.may(0.75)) clutter(T, -28, 28, 176, 6, 1 + (T.seed % 3 === 0 ? 1 : 0), ['box', 'folders', 'books', 'box']);
    if (st === 'broken' || st === 'looted') T.floor(6, -26, 84, 22, (p) => { for (let i = 0; i < 16; i++) p.r(4 + 74 * p.rnd(), 2 + 17 * p.rnd(), 1.5 + 4 * p.rnd(), 2.4, i % 4 ? 'SNOW' : 'SEPIA', i % 4 ? 4.6 : 3); });
  }, { deep: 40 }),
  // state: on | flat | off | alarm · its trace runs live
  vital_monitor: thing([54, 132], (T, o) => {
    const st = o.state ?? 'on', R = o.color ?? 'CRT', on = st !== 'off'; if (!on) T.on = false;
    T.card({ z: 34, w: 46, h: 82 }, (p) => { castor(p, 5, 4); castor(p, 41, 4); p.cyl(3, 10, 3, 72, 'STEEL', 2); p.cyl(40, 10, 3, 72, 'STEEL', 2); });
    T.block({ y: 42, z: 2, w: 46, h: 4, d: 36, side: ['STEEL', 2.4], top: ['STEEL', 3, 0] }, (p) => p.fill(0, 0, 46, 4, 'STEEL', 3.6));
    T.card({ y: 46, z: 8, w: 40, h: 26 }, (p) => { p.fill(4, 0, 26, 15, 'IRON', 2.6); for (let i = 0; i < 4; i++) p.r(7 + i * 5, 4, 2.6, 2.6, 'STEEL', 4); p.fill(12, 15, 20, 5, 'PAPER', 2, { chip: 0 }); });
    T.card({ w: 50, h: 82 }, (p) => { castor(p, 5, 4.4); castor(p, 43, 4.4); p.cyl(3.4, 10, 3.4, 72, 'STEEL', 3.6); p.cyl(41, 10, 3.4, 72, 'STEEL', 3.2); p.tube(4, 18, 44, 18, 2.4, 'STEEL', 2.6); p.tube(44, 30, 30, 12, 1, 'IRON', 1.6); });
    const c = T.block({ y: 80, z: 0, w: 50, h: 40, d: 40, side: ['CREAM', 2.6, 0.6], top: ['CREAM', 4, 0] }, (p) => {
      p.fill(0, 0, 50, 40, 'CREAM', 3.6, { chip: 0.4, dirt: 0.4 }); p.fill(3, 7, 33, 30, 'IRON', 1.6, { chip: 0, bevel: 0.6 }); p.fill(5, 9, 29, 26, 'INK', 1, { chip: 0, bevel: 0, vary: 0.2 }); p.r(7, 30, 7, 2, 'INK', 3);
      for (let i = 0; i < 3; i++) { p.disc(43, 32 - i * 9, 2.6, 'IRON', 3.4, { ball: true }); } p.r(5, 2.4, 12, 3, 'IRON', 3); p.r(20, 2, 5, 3.4, 'STEEL', 4.6); p.r(40, 3, 6, 3, 'OXBLOOD', 3);
    });
    const beat = (/** @type {number} */ x) => { const k = ((x % 1) + 1) % 1; return st === 'flat' ? 0 : k < 0.1 ? 0.9 : k < 0.17 ? -5 : k < 0.24 ? 9 : k < 0.3 ? -3 : k > 0.48 && k < 0.6 ? 2 : 0; }, rate = st === 'alarm' ? 2.2 : 1.1;
    if (on) { T.lit(c, 5, 9, 29, 26, R, 0.6, { e: 0.5 }); T.act(c, (rect, t) => { rect(5, 9, 29, 26, R, 0, 0.5); rect(5, 15, 29, 0.6, R, 1, 0.6); rect(5, 28, 29, 0.6, R, 1, 0.6); const step = 100 / c.s, head = (t * 14) % 29; let last = null; for (let u = 0; u < 29; u += step) { const age = ((head - u) % 29 + 29) % 29; if (age > 25) { last = null; continue; } const v = 21 + beat((t - age / 14) * rate), a = last === null ? v : last; rect(5 + u, Math.min(a, v), step, Math.abs(a - v) + step, R, age < 4 ? 4 : 2.8, age < 4 ? 1.7 : 1.1); last = v; } rect(42, 31, 3, 3, st === 'on' ? 'CRT' : 'RED', 3, st === 'on' ? 1 : (t * 2) % 1 < 0.5 ? 1.8 : 0.3); }); T.lamp(-6, 96, -24, st === 'alarm' || st === 'flat' ? 'red' : 'crt', 0.34, 1.8); }
    T.card({ x: -12, y: 118, z: 12, w: 20, h: 12 }, (p) => { p.r(2, 0, 9, 7, 'AQUA', 3.6); p.r(4, 7, 5, 1.6, 'AQUA', 5); });
    T.card({ x: 27, y: 30, z: -1, w: 16, h: 62 }, (p) => { const P = [[2, 60], [8, 40], [4, 20], [10, 4], [15, 12]]; p.curve(P, 1, 'IRON', 2.4); });
  }, { deep: 50, ramps: ['CRT', 'RED', 'TAB_GLOW'] }),
  // state: ready | folded | tipped · a blanket left on it
  wheelchair: thing([104, 96], (T, o) => {
    const st = o.state ?? 'ready', far = (/** @type {Pen} */ p, d = 0) => { wheel(p, 34, 30, 29, d); castor(p, 84, 8); };
    const chair = (/** @type {Pen} */ p) => {
      wheel(p, 34, 30, 29, 0); castor(p, 84, 8);
      p.tube(14, 92, 26, 46, 4.4, 'STEEL', 4.6); p.tube(4, 92, 14, 92, 4, 'IRON', 3); p.tube(20, 66, 58, 66, 4, 'IRON', 3.4); p.tube(58, 66, 62, 46, 3.6, 'STEEL', 4.4); p.tube(24, 46, 64, 46, 3.6, 'STEEL', 4.6); p.tube(64, 46, 84, 18, 4.2, 'STEEL', 4.4); p.tube(62, 46, 74, 46, 2, 'STEEL', 3);
      p.fill(80, 9, 20, 3, 'IRON', 3.4); p.tube(84, 18, 96, 12, 2, 'STEEL', 3.6); p.r(12, 74, 9, 14, 'NAVY', 3.4);
    };
    if (st === 'tipped') { T.caster(0, 20, 4, 90, 60); T.card({ x: 4, z: 40, w: 104, h: 96, turn: true }, (p) => { wheel(p, 34, 30, 29, -1); }); T.card({ w: 104, h: 96, turn: true, shadow: true }, (p) => { chair(p); p.poly([[18, 88], [26, 88], [34, 50], [60, 50], [60, 45], [27, 45]], 'NAVY', 3.2); }); T.card({ x: 46, z: -12, w: 58, h: 12 }, (p) => p.poly([[0, 0], [4, 7], [16, 11], [28, 6], [44, 8], [58, 0]], 'OXBLOOD', 3.2, folds(T.seed, 6, 1))); return; }
    T.card({ z: 52, w: 104, h: 62 }, (p) => far(p, -1)); T.caster(-4, 44, 4, 60, 50);
    T.card({ x: -24, y: 46, z: 26, w: 30, h: 48 }, (p) => p.poly([[0, 46], [12, 48], [22, 2], [10, 0]], 'NAVY', 2.8));
    T.block({ x: 2, y: 45, z: 5, w: 44, h: 5, d: 44, side: ['NAVY', 2], top: ['NAVY', 4, 0] }, (p) => p.fill(0, 0, 44, 5, 'NAVY', 3.2, { chip: 0 }));
    if (o.blanket ?? T.rnd() > 0.35) { const f = folds(T.seed, 7, 0.3), R = T.pick(['OXBLOOD', 'PINE', 'SEPIA']); T.card({ x: 8, y: 26, z: 3, w: 42, h: 32 }, (p) => p.poly([[0, 24], [8, 32], [24, 30], [38, 26], [40, 8], [32, 0], [22, 6], [12, 2], [6, 12]], R, 3.2, (u, v) => f(u, v) + (v > 24 ? 0.6 : 0))); }
    T.card({ w: 104, h: 96, shadow: true }, chair);
  }, { deep: 60, seat: [2, 50] }),
  // state: shut | open · what the patient left on it
  bedside_locker: thing([48, 84], (T, o) => {
    const st = o.state ?? T.pick(['shut', 'open', 'shut']), R = o.color ?? T.pick(['CREAM', 'PLASTER', 'GREEN']);
    T.block({ y: 6, w: 46, h: 70, d: 40, side: [R, 2.4, 1], top: (/** @type {Pen} */ p) => p.fill(0, 0, p.w, p.h, 'TILE', 4, { chip: 0 }) }, (p) => {
      p.fill(0, 0, 46, 70, R, 3.4, { chip: 0.9, dirt: 0.8, under: 'RUST' }); p.fill(3, 54, 40, 13, R, 3.8, { chip: 0.5 }); p.r(18, 59, 10, 2.6, 'STEEL', 5); p.r(18, 57.4, 10, 1.4, R, 1.6);
      if (st === 'open') { p.fill(4, 4, 38, 46, 'IRON', 0.8, { chip: 0, bevel: 0 }); p.r(4, 26, 38, 1.6, R, 2.2); p.fill(8, 4, 15, 9, 'OXBLOOD', 2.6, { chip: 0 }); p.fill(25, 28, 13, 6, 'CLOTH', 3.6, { chip: 0 }); p.r(25, 34, 11, 3, 'CLOTH', 4.4); } else { p.fill(3, 3, 40, 48, R, 3.6, { chip: 0.7 }); p.r(37, 28, 2.6, 7, 'STEEL', 5); for (let i = 0; i < 3; i++) p.r(14, 42 - i * 3.4, 18, 1, R, 1.8); }
    });
    T.card({ z: 2, w: 46, h: 7 }, (p) => { for (const u of [4, 42]) { p.disc(u, 3, 3, 'IRON', 1.4); } });
    if (st === 'open') T.side({ x: -22, y: 9, z: -36, w: 37, h: 47 }, (p) => p.fill(0, 0, 37, 47, R, 3, { chip: 0.6 }));
    T.card({ x: 2, y: 76, z: 10, w: 44, h: 26 }, (p) => {
      const k = T.seed % 3; p.cyl(4, 0, 7, 11, 'AQUA', 4, { chip: 0 }); p.r(5, 0, 5, 6, 'AQUA', 5);
      if (k === 0) { p.cyl(22, 0, 8, 10, 'TILE', 4, { chip: 0 }); const C = ['OXBLOOD', 'TARP', 'PAPER'][T.seed % 7 % 3]; p.tube(25, 9, 23, 20, 1.8, 'GRASS', 4); p.tube(27, 9, 31, 15, 1.8, 'GRASS', 3.4); p.r(27, 12, 4, 2.4, 'GRASS', 4.4); p.disc(23, 21, 3, C, 4, { ball: true }); p.disc(32, 15, 2.6, C, 2.8); p.r(17, 0, 3, 1.6, C, 3); } else if (k === 1) { p.fill(18, 0, 18, 4, 'OXBLOOD', 3, { chip: 0 }); p.fill(20, 4, 15, 3, 'PAPER', 2.4, { chip: 0 }); p.r(23, 7, 9, 1.4, 'IRON', 3); } else { p.fill(20, 0, 14, 18, 'BRONZE', 3, { chip: 0 }); p.fill(22, 2, 10, 14, 'PAPER', 1.4, { chip: 0 }); p.disc(27, 10, 2.6, 'SEPIA', 3); p.r(24, 3, 6, 4, 'SEPIA', 2); }
    });
  }, { deep: 40 }),
  // instruments under a cloth: state: laid | used (things askew, a cloth on the floor) | tipped
  instrument_trolley: thing([78, 94], (T, o) => {
    const st = o.state ?? 'laid';
    const tray = (/** @type {number} */ y) => T.block({ y, z: 3, w: 70, h: 3.4, d: 42, side: ['STEEL', 3], top: ['STEEL', 4.4, 0] }, (p) => p.fill(0, 0, 70, 3.4, 'STEEL', 4, { chip: 0.5 }));
    T.card({ z: 44, w: 74, h: 88 }, (p) => { castor(p, 4, 4); castor(p, 70, 4); for (const u of [3, 69]) p.cyl(u, 10, 2.4, 78, 'STEEL', 2); });
    tray(30); T.card({ y: 33, z: 14, w: 66, h: 24 }, (p) => { p.cyl(6, 0, 22, 12, 'PLASTER', 4.4, { under: 'IRON', chip: 1 }); p.r(5, 11, 24, 2, 'NAVY', 3); p.fill(36, 0, 24, 9, 'CLOTH', 3.6, { chip: 0 }); p.fill(38, 9, 20, 6, 'CLOTH', 4.4, { chip: 0 }); });
    tray(78); T.caster(0, 78, 3, 70, 42);
    T.card({ y: 81, z: 12, w: 68, h: 22 }, (p) => {
      if (st === 'used') { p.fill(2, 0, 20, 3, 'CLOTH', 4, { chip: 0 }); p.tube(26, 1, 40, 4, 1, 'STEEL', 5.6); p.tube(34, 4, 46, 1, 1, 'STEEL', 5); } else { p.fill(1, 0, 42, 2, 'GREEN', 4, { chip: 0 }); for (let u = 4; u < 38; u += 4.6) p.r(u, 2, 1.4, 1.6 + 2 * p.rnd(), 'STEEL', 6); }
      p.cyl(48, 0, 9, 15, 'AQUA', 3.4, { chip: 0 }); p.r(49, 15, 7, 2.4, 'STEEL', 5); p.tube(50, 15, 48, 21, 1, 'STEEL', 5); p.tube(54, 15, 57, 20, 1, 'STEEL', 6); p.cyl(60, 0, 7, 6, 'PLASTER', 5, { chip: 0 });
    });
    T.card({ w: 76, h: 92, shadow: false }, (p) => { castor(p, 4, 4.4); castor(p, 71, 4.4); for (const u of [2.6, 69.6]) p.cyl(u, 10, 3, 78, 'STEEL', 4); p.tube(70, 86, 75, 90, 2.4, 'STEEL', 4.6); if (st === 'laid') p.poly([[6, 82], [30, 82], [28, 66], [20, 63], [10, 68]], 'GREEN', 3.6, folds(T.seed, 5, 0.1)); });
    if (st === 'used') { T.floor(10, -18, 44, 16, (p) => { p.poly([[4, 2], [20, 0], [38, 6], [34, 14], [18, 12], [8, 15]], 'CLOTH', 3.8, folds(T.seed, 5, 1)); p.tube(40, 3, 30, 1, 1, 'STEEL', 5); }); }
  }, { deep: 50 }),
  // on · broken: the head hangs and is dark
  exam_lamp: thing([92, 206], (T, o) => {
    const dead = o.broken || o.on === false; if (o.broken) T.on = false;
    T.card({ z: 20, w: 52, h: 12 }, (p) => { castor(p, 6, 3.6); castor(p, 46, 3.6); p.tube(6, 9, 46, 9, 3, 'IRON', 2); });
    T.card({ x: -18, w: 56, h: 172, shadow: true }, (p) => { castor(p, 8, 4); castor(p, 50, 4); p.tube(8, 9, 50, 9, 4, 'IRON', 3); p.fill(21, 8, 16, 10, 'IRON', 2.6); p.cyl(27, 16, 4, 92, 'STEEL', 3.4, { chip: 0.9 }); p.cyl(27.6, 108, 2.8, 62, 'STEEL', 4.2); p.r(25, 105, 8, 6, 'IRON', 2); p.disc(29, 168, 4, 'IRON', 2.6, { ball: true }); });
    const c = T.card({ x: 8, y: dead && o.broken ? 92 : 132, z: -2, w: 76, h: 74 }, (p) => {
      if (o.broken) { p.tube(24, 72, 44, 66, 3, 'STEEL', 4); p.tube(44, 66, 46, 40, 3, 'STEEL', 3.6); p.poly([[30, 32], [44, 42], [58, 30], [52, 6], [36, 8]], 'PLASTER', 3.6); p.crack(44, 20, 9, 'SALT', 3); return; }
      p.tube(6, 36, 30, 64, 3.4, 'STEEL', 4); p.tube(30, 64, 54, 57, 3, 'STEEL', 3.6); p.disc(30, 64, 3, 'IRON', 3, { ball: true }); p.poly([[50, 50], [62, 48], [64, 58], [53, 60]], 'IRON', 2.8); p.poly([[24, 30], [30, 42], [40, 50], [52, 54], [64, 51], [71, 43], [74, 32], [73, 20]], 'PLASTER', 4, (u, v) => (v - 0.5 * u > 22 ? 1 : u > 64 ? -1.3 : v < 27 + (74 - u) * 0.16 ? -0.9 : 0)); p.poly([[24, 30], [73, 20], [66, 15], [48, 15], [31, 21]], 'IRON', 2.4); p.tube(74, 26, 76, 16, 2, 'IRON', 3);
    });
    if (!dead) { T.lit(c, 34, 21, 10, 4, 'GLOW', 3, { e: 0.7 }); T.lit(c, 42, 17.6, 18, 5, 'GLOW', 4, { e: 1.05 }); T.lit(c, 60, 18, 6, 3, 'GLOW', 3, { e: 0.6 }); T.lamp(14, 142, -6, 'head', 0.9, 3); }
  }, { deep: 40, ramps: ['GLOW'] }),
  // R: PINE, IRON, OXBLOOD … · mask: hangs over the valve · tipped
  gas_cylinder: thing([40, 148], (T, o) => {
    const R = o.color ?? T.pick(['IRON', 'PINE', 'OXBLOOD', 'GREEN']), R2 = R === 'IRON' ? 'PLASTER' : 'CLOTH';
    if (o.tipped) { T.caster(0, 16, 2, 130, 22); T.card({ w: 142, h: 26, shadow: true }, (p) => { p.cyl(0, 1, 112, 22, R, 3, { axis: 'h', chip: 1 }); p.cyl(110, 4, 12, 16, R2, 3.6, { axis: 'h' }); p.r(122, 9, 9, 6, 'BRONZE', 4); p.r(128, 6, 3, 12, 'BRONZE', 3); }); return; }
    T.card({ z: 16, w: 40, h: 26 }, (p) => { p.disc(7, 9, 8, 'IRON', 1.4, { rim: 2.4 }); });
    T.card({ w: 42, h: 150, shadow: true }, (p) => {
      p.cyl(10, 5, 22, 112, R, 3, { chip: 1 }); p.cyl(12, 117, 18, 6, R2, 3.8); p.cyl(15, 122, 12, 5, R2, 4); p.cyl(18, 126, 6, 5, 'BRONZE', 3.4); p.r(14, 131, 14, 3, 'BRONZE', 4.4); p.r(24, 127, 9, 3, 'BRONZE', 3.6); p.disc(34, 131, 5, 'IRON', 2, { rim: 4, rimR: 'BRONZE' }); p.disc(34, 131, 3, 'PAPER', 3); p.r(34, 131, 2, 1, 'RED', 2);
      p.text(14, 86, 'O2', 'PAPER', 3.2); p.r(10, 55, 22, 2.4, 'IRON', 1.6); p.r(10, 96, 22, 2.4, 'IRON', 1.6);
      p.tube(6, 8, 6, 104, 2.6, 'STEEL', 3.6); p.tube(6, 104, 1, 110, 2.6, 'STEEL', 4); p.r(4, 2, 30, 3, 'STEEL', 3); p.disc(7, 9, 8.6, 'IRON', 1.8, { rim: 3 }); p.disc(7, 9, 2.4, 'STEEL', 4);
      if (o.mask ?? T.rnd() > 0.4) { const P = [[32, 128], [38, 112], [34, 90], [39, 70]]; p.curve(P, 1.2, 'AQUA', 4); p.poly([[33, 72], [41, 70], [40, 58], [35, 56], [32, 64]], 'AQUA', 4.6); p.tube(34, 72, 30, 60, 0.8, 'CLOTH', 4); }
    });
  }, { deep: 26 }),
  // tap: drip | run | off · mirror: whole | cracked | gone | covered (a towel over it)
  scrub_sink: thing([96, 176], (T, o) => {
    const mir = o.mirror ?? T.pick(['whole', 'cracked', 'whole']), tap = o.tap ?? T.pick(['drip', 'off']);
    T.card({ z: 40, w: 96, h: 176 }, (p) => {
      for (let v = 60; v < 102; v += 8) for (let u = 4; u < 92; u += 8) p.fill(u, v, 7.6, 7.6, 'TILE', 3.6 + (p.rnd() > 0.85 ? -1 : 0), { chip: 0.4, vary: 0.1, bevel: 0.5 });
      p.cyl(46, 2, 5, 62, 'STEEL', 2.6); p.cyl(30, 0, 3, 66, 'RUST', 3); p.r(28, 30, 7, 4, 'IRON', 3);
      if (mir !== 'gone') { p.fill(18, 112, 56, 58, 'STEEL', 4, { chip: 0.8, under: 'RUST' }); p.glass(21, 115, 50, 52, { R: 'TILE', t: 2.6 }); for (let i = 0; i < 6; i++) p.r(22 + 46 * p.rnd(), 115 + 5 * p.rnd(), 3, 2, 'TILE', 1.2); } else { p.fill(18, 112, 56, 58, 'PLASTER', 3, { chip: 0, bevel: 0 }); for (const [u, v] of [[20, 114], [68, 114], [20, 164], [68, 164]]) p.r(u, v, 3, 3, 'RUST', 2); }
      if (mir === 'cracked') p.crack(54, 146, 24, 'SNOW', 5, 7); if (mir === 'covered') p.poly([[14, 172], [78, 173], [76, 118], [66, 110], [40, 114], [18, 108]], 'CLOTH', 3.8, folds(T.seed, 8, 0.05));
      p.r(78, 116, 11, 15, 'STEEL', 4); p.r(80, 114, 7, 3, 'IRON', 2); p.r(4, 120, 10, 2, 'STEEL', 4); p.poly([[4, 120], [14, 121], [13, 92], [5, 94]], 'CLOTH', 4, folds(T.seed + 2, 4, 0));
    });
    T.block({ y: 66, z: 0, w: 72, h: 18, d: 40, side: ['PLASTER', 3.4], top: (/** @type {Pen} */ p) => { p.fill(0, 0, p.w, p.h, 'PLASTER', 5, { chip: 0 }); p.disc(36, 20, 28, 'PLASTER', 2.6, { rv: 13 }); } }, (p) => { p.fill(0, 0, 72, 18, 'PLASTER', 4.4, { chip: 0.8, under: 'IRON' }); p.hole(0, 0, 4, 5); p.hole(68, 0, 4, 5); p.run(40, 14, 9, 'RUST', 3.4); });
    const c = T.card({ x: 0, y: 82, z: 26, w: 30, h: 22 }, (p) => { p.r(2, 2, 26, 3, 'BRONZE', 3); p.r(3, 5, 5, 4, 'STEEL', 5); p.r(22, 5, 5, 4, 'STEEL', 5); p.tube(15, 4, 15, 18, 2.4, 'STEEL', 4.4); p.tube(15, 18, 11, 18, 2.4, 'STEEL', 5); p.r(9, 13, 3, 5, 'STEEL', 4); });
    if (tap !== 'off') T.act(c, (rect, t) => { if (tap === 'run') rect(9.6, -6, 1.6, 19, 'RAIN', 2.4 + ((t * 9) % 1 > 0.5 ? 0.6 : 0), 0.25); else { const k = (t * 0.6 + (T.seed % 7) / 7) % 1; if (k < 0.2) rect(9.6, 12 - k * 90, 1.4, 2.4, 'RAIN', 3, 0.3); else if (k > 0.72) rect(9.6, 11.6, 1.4, 1.6, 'RAIN', 2, 0.2); } });
  }, { deep: 46, ramps: ['RAIN'] }),
  // a light box on the wall with a film or two. on: false · films: chest | hand | skull | odd
  xray_viewer: thing([96, 62], (T, o) => {
    const F = o.films ?? T.pick([['chest', 'hand'], ['skull', 'chest'], ['chest', 'odd']]), on = o.on !== false;
    const c = T.block({ w: 94, h: 58, d: 9, side: ['STEEL', 2.4], top: ['STEEL', 3.6, 0] }, (p) => { p.fill(0, 0, 94, 58, 'STEEL', 3, { chip: 0.7 }); p.fill(4, 7, 42, 47, on ? 'TILE' : 'STEEL', on ? 5 : 3.6, { chip: 0, vary: 0.3 }); p.fill(48, 7, 42, 47, on ? 'TILE' : 'STEEL', on ? 5 : 3.6, { chip: 0, vary: 0.3 }); p.r(82, 2, 5, 3, 'RED', 2); });
    if (on) { T.lit(c, 4, 7, 42, 47, 'SALT', 2.4, { e: 1 }); T.lit(c, 48, 7, 42, 47, 'SALT', 2, { e: 0.9 }); T.lamp(0, 30, -30, 'cold', 0.5, 2.6); }
    F.forEach((/** @type {string} */ f, /** @type {number} */ i) => T.card({ x: -21.5 + i * 44, y: 9 + i * 2, z: -1, w: 34, h: 43 }, (p) => {
      p.fill(0, 0, 34, 43, 'INK', 2, { chip: 0, bevel: 0.5, vary: 0.2 }); const b = (/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ w, /** @type {number} */ h, t = 2.6) => p.r(u, v, w, h, 'RAIN', t);
      if (f === 'chest') { b(16, 5, 2.4, 33, 1.4); for (let k = 0; k < 5; k++) { b(6 + k * 0.6, 30 - k * 5, 9, 1.6, 2 - (k % 2) * 0.7); b(20, 30 - k * 5, 9 - k * 0.5, 1.6, 2 - (k % 2) * 0.7); } b(5, 34, 11, 1.8); b(19, 34, 11, 1.8); p.disc(20, 17, 4, 'RAIN', 1); } else if (f === 'hand') { b(12, 6, 10, 9, 1); for (let k = 0; k < 4; k++) { b(9 + k * 4.6, 17, 2, 8 + (k === 1 ? 2 : 0)); b(9 + k * 4.6, 27 + (k === 1 ? 2 : 0), 2, 6); } b(23, 11, 7, 2); } else if (f === 'skull') { p.disc(17, 24, 11, 'RAIN', 1.4, { rv: 12 }); p.disc(13, 23, 2.6, 'INK', 1); p.disc(21, 23, 2.6, 'INK', 1); b(12, 9, 10, 4, 1.6); b(13, 12, 8, 1.6, 0); } else { b(16, 5, 2.4, 33, 1.4); for (let k = 0; k < 6; k++) b(6, 32 - k * 4.4, 22, 1.4, 1.6); p.disc(24, 20, 5, 'RAIN', 3, { rim: 1 }); b(23, 18, 3, 5, 0); }
      p.r(2, 2, 9, 3, 'PAPER', 2.6); p.r(11, 40, 4, 3, 'STEEL', 5);
    }));
  }, { deep: 10, up: 128, ramps: ['SALT'] }),
  // steel table with a gutter. load: none | sheet · hose drips · a scale hangs over it
  autopsy_table: thing([214, 210], (T, o) => {
    const load = o.load ?? 'none', f = folds(T.seed, 9, 0.4);
    T.caster(0, 60, 4, 200, 70);
    T.block({ x: -26, y: 0, z: 22, w: 34, h: 76, d: 34, side: ['STEEL', 2.2, 1], top: ['STEEL', 3, 0] }, (p) => { p.fill(0, 0, 34, 76, 'STEEL', 3, { chip: 0.6, dirt: 0.8 }); p.fill(7, 28, 20, 30, 'STEEL', 3.6, {}); p.r(23, 40, 2, 6, 'IRON', 2); p.run(6, 74, 26, 'RUST', 3); });
    T.card({ x: 62, z: 30, w: 12, h: 76 }, (p) => p.cyl(3, 0, 6, 76, 'STEEL', 2.6));
    T.block({ y: 76, w: 206, h: 9, d: 76, side: ['STEEL', 3], top: (/** @type {Pen} */ p) => { p.fill(0, 0, p.w, p.h, 'STEEL', 4.6, { chip: 0, vary: 0.3 }); p.fill(8, 9, p.w - 16, p.h - 18, 'STEEL', 3.6, { chip: 0, vary: 0.8 }); p.disc(30, 38, 5, 'IRON', 1); } }, (p) => { p.fill(0, 0, 206, 9, 'STEEL', 4, { chip: 0.4 }); p.r(0, 3.4, 206, 0.8, 'STEEL', 2.6); });
    T.card({ x: -96, y: 84, z: 40, w: 20, h: 34 }, (p) => { p.tube(6, 0, 6, 28, 2.4, 'STEEL', 4); p.tube(6, 28, 15, 30, 2.4, 'STEEL', 5); p.r(14, 22, 3, 8, 'STEEL', 4); p.r(3, 8, 3, 3, 'OXBLOOD', 3); });
    T.card({ x: -98, y: 8, z: -1, w: 26, h: 78 }, (p) => { const P = [[14, 76], [20, 52], [12, 26], [18, 8], [25, 14]]; p.curve(P, 2.2, 'OXBLOOD', 2.6); });
    if (load === 'sheet') T.card({ x: 10, y: 55, z: -1, w: 180, h: 58, shadow: true }, (p) => sheet(p, 30, 'CLOTH', 4.3, T.seed + 3)); else T.card({ x: 46, y: 85, z: 14, w: 90, h: 14 }, (p) => { p.fill(2, 0, 30, 6, 'STEEL', 5, { chip: 0 }); p.r(4, 6, 20, 1.4, 'STEEL', 6); p.cyl(44, 0, 13, 9, 'PLASTER', 4.6, { under: 'IRON', chip: 1 }); p.r(64, 0, 20, 1.6, 'IRON', 3); });
    if (o.scale !== false) T.card({ x: 84, y: 84, z: 62, w: 44, h: 124 }, (p) => { p.cyl(35, 0, 3.4, 118, 'STEEL', 3.4, { chip: 0.8 }); p.r(33, 0, 8, 4, 'IRON', 2.6); p.r(33.4, 60, 7, 4, 'IRON', 3); p.tube(37, 116, 15, 119, 2.6, 'STEEL', 4.4); p.tube(36, 100, 22, 116, 1.4, 'STEEL', 3); }); if (o.scale !== false) T.card({ x: 78, y: 118, z: 60, w: 34, h: 88 }, (p) => { p.r(16, 62, 1, 22, 'IRON', 3); p.disc(16.5, 52, 11, 'STEEL', 4, { rim: 3 }); p.disc(16.5, 52, 8, 'PAPER', 3); p.r(16, 52, 1.4, 7, 'RED', 1); p.tube(16, 41, 6, 20, 0.8, 'IRON', 3); p.tube(17, 41, 28, 20, 0.8, 'IRON', 3); p.poly([[3, 20], [31, 20], [26, 10], [8, 10]], 'STEEL', 4.4); });
  }, { deep: 80, seat: [20, 86] }),
  // rows x cols of doors in a wall. open: index of the drawer that stands out, or -1 · covered: a form under a sheet in it
  morgue_drawers: thing([212, 196], (T, o) => {
    const cols = o.cols ?? 3, rows = 3, W = cols * 68 + 8, open = o.open ?? T.pick([4, -1, 1]) ?? -1;
    T.block({ w: W, h: 194, d: 30, side: ['STEEL', 2], top: ['STEEL', 3, 0] }, (p) => {
      p.fill(0, 0, W, 194, 'STEEL', 2.4, { chip: 0.3, dirt: 0.6, vary: 0.8 });
      for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
        const u = 6 + c * 68, v = 8 + r * 61, n = r * cols + c;
        if (n === open) { p.fill(u, v, 62, 55, 'INK', 0.6, { chip: 0, bevel: 0 }); p.r(u, v, 62, 2, 'STEEL', 3); continue; }
        p.fill(u, v, 62, 55, 'STEEL', 3.6, { chip: 0.5, vary: 0.8, dirt: r ? 0 : 0.8 }); p.fill(u + 4, v + 4, 54, 47, 'STEEL', 3.3, { chip: 0, bevel: 0.6 });
        p.fill(u + 44, v + 22, 5, 13, 'IRON', 3.4, { chip: 0 }); p.r(u + 38, v + 30, 14, 3, 'STEEL', 5.6); for (const q of [6, 44]) p.r(u - 1, v + q, 4, 5, 'IRON', 3);
        if (h2(n, 3, T.seed) > 0.25) { p.r(u + 10, v + 33, 18, 9, 'PAPER', 2.6); p.lines(u + 12, v + 35, 13, 6, 'IRON', 2.4); } else p.r(u + 10, v + 33, 18, 9, 'STEEL', 2);
        if (h2(n, 5, T.seed) > 0.7) p.run(u + 8 + 30 * h2(n, 6, 1), v + 4, 9, 'RUST', 3);
      }
      p.plate(W * 0.64, 191.4, 'COLD', 'PAPER', 2.2, 'IRON', 1.6);
    });
    if (open >= 0) {
      const x = -W / 2 + 37 + (open % cols) * 68, y = 8 + Math.floor(open / cols) * 61, D = 95;
      T.block({ x, y: y + 4, z: -D, w: 56, h: 5, d: D, side: ['STEEL', 3], top: ['STEEL', 4, 0] }, (p) => p.fill(0, 0, 56, 5, 'STEEL', 4.4, {}));
      if (o.covered !== false) for (const [z, h, w] of [[-90, 19, 26], [-66, 12, 38], [-30, 17, 44]]) T.block({ x, y: y + 9, z, w, h, d: 30, side: ['CLOTH', 3.4, 0], top: ['CLOTH', 5, 0] }, (p) => { p.fill(0, 0, p.w, p.h, 'CLOTH', 4.4, { chip: 0, vary: 1.1 }); p.hole(0, p.h - 4, 4, 5); p.hole(p.w - 4, p.h - 4, 5, 5); });
      T.card({ x: x + 11, y: y - 1, z: -D - 1, w: 9, h: 12 }, (p) => { p.r(4, 8, 0.6, 4, 'IRON', 3); p.r(1, 0, 7, 8, 'PAPER', 2.8); p.r(2.6, 3, 4, 1, 'IRON', 2); });
      T.side({ x: x + 31, y, z: -55, w: 55, h: 55 }, (p) => p.fill(0, 0, 55, 55, 'STEEL', 3, { chip: 0.5 }));
    }
  }, { deep: 110 }),
  // state: shut | open | sealed (chain and lock) | humming (a cold line of light round its door)
  specimen_fridge: thing([74, 176], (T, o) => {
    const st = o.state ?? T.pick(['shut', 'sealed', 'open']), R = o.color ?? T.pick(['PLASTER', 'CREAM', 'PLASTER']);
    const c = T.block({ y: 4, w: 72, h: 168, d: 64, side: [R, 2.6, 1], top: [R, 4, 0] }, (p) => {
      p.fill(0, 0, 72, 168, R, 3.6, { chip: 0.7, dirt: 1, under: 'RUST', vary: 0.4 });
      if (st === 'open') {
        p.fill(5, 8, 62, 154, 'TILE', 4, { chip: 0, bevel: 0 });
        [10, 46, 80, 112].forEach((v, r) => { p.r(6, v, 60, 1.6, 'STEEL', 5); for (let u = 8; u < 56;) { const k = p.rnd(), w = 7 + 5 * p.rnd(), h = 11 + 12 * p.rnd(); if (k > 0.22) { p.cyl(u, v + 1.6, w, h, ['AQUA', 'OXBLOOD', 'SAND', 'AQUA'][Math.floor(p.rnd() * 4)], 3, { chip: 0 }); p.r(u, v + 1.6 + h, w, 2, 'IRON', 3); p.r(u + 1, v + 5, w - 2, 4, 'PAPER', 3); } u += w + 2; } if (r === 3) p.fill(44, v + 2, 18, 9, 'PAPER', 2.4, { chip: 0 }); });
      } else {
        p.fill(2, 126, 68, 39, R, 3.9, { chip: 0.5 }); p.fill(2, 4, 68, 119, R, 3.7, { chip: 0.6, dirt: 0.8 }); for (const [v, h] of [[92, 22], [132, 14]]) { p.fill(61, v, 4, h, 'STEEL', 5, { chip: 0 }); p.r(60, v - 1, 1, h + 1, R, 1.6); }
        p.r(8, 148, 17, 5, 'STEEL', 4.6); const a = p.rnd(), q = 8 + 22 * p.rnd(), v = 62 + 24 * p.rnd(); if (a > 0.3) p.paper(q, v, 20, 26, 2.7); if (a < 0.75) { p.poly([[q + 22, v + 10], [q + 35, v + 13], [q + 37, v - 2], [q + 23, v - 4]], 'TARP', 4); p.lines(q + 24, v + 1, 9, 8, 'IRON', 1.6); } if (a < 0.6) p.text(8, 122, o.label ?? (a < 0.3 ? 'NO FOOD' : 'B-' + Math.floor(10 + 80 * p.rnd())), 'OXBLOOD', 3); else { p.disc(18, 108, 7, 'RED', 2, { rim: 3, rimR: 'PAPER' }); p.r(12, 107, 12, 2, 'PAPER', 3); }
      }
    });
    T.card({ y: 0, z: 1, w: 70, h: 5 }, (p) => { p.r(2, 0, 66, 4, 'INK', 0); });
    if (st === 'open') { T.lit(c, 5, 160, 62, 2, 'SALT', 3, { e: 1.2 }); T.lamp(0, 110, -20, 'cold', 0.8, 2.6); T.side({ x: -35, y: 6, z: -66, w: 66, h: 162 }, (p) => { p.fill(0, 0, 66, 162, R, 3, { chip: 0.6 }); for (const v of [20, 60, 96]) { p.r(4, v, 58, 2, 'STEEL', 4); p.r(10, v + 2, 9, 14, 'SEPIA', 3); p.r(30, v + 2, 7, 10, 'AQUA', 3); } }); }
    if (st === 'humming') { for (const [u, v, a, b, q, e] of [[70, 8, 1.4, 34, 1, 0.5], [70, 46, 1.4, 50, 2, 0.9], [70, 100, 1.4, 16, 1, 0.5], [30, 3, 39, 1.4, 2, 0.8], [14, 3, 12, 1.4, 1, 0.4], [44, 123.6, 24, 1.4, 1, 0.5]]) T.lit(c, u, v, a, b, 'TAB_GLOW', q, { e }); T.lamp(38, 40, -16, 'tab', 0.5, 2); }
    if (st === 'sealed') T.card({ y: 60, z: -2, w: 78, h: 30 }, (p) => { for (let u = 0; u < 78; u += 3.4) p.r(u, 16 - 8 * Math.sin((u / 78) * 3.14), 2.6, 2.4, 'STEEL', (Math.round(u / 3.4) & 1) ? 5 : 3); p.fill(33, 0, 11, 9, 'BRONZE', 4, { chip: 0 }); p.r(36, 9, 5, 3, 'STEEL', 5); p.r(38, 3, 2, 3, 'INK', 0); });
    if (T.may(0.7)) clutter(T, -26, 26, 172, 8, 1 + (T.seed & 1), ['box', 'radio', 'folders', 'plant', 'lunch']);
  }, { deep: 66, ramps: ['SALT', 'TAB_GLOW'] }),
  // ======================================================================== the laboratory
  // state: work | bare | wrecked · a sink at one end, a rack over it, glass in use
  lab_bench: thing([236, 190], (T, o) => {
    const st = o.state ?? 'work', w = o.w ?? 230, f = st === 'wrecked';
    T.block({ w, h: 84, d: 66, side: ['CREAM', 2.4, 1], top: (/** @type {Pen} */ p) => { p.fill(0, 0, p.w, p.h, 'IRON', 3, { chip: 0, vary: 0.8 }); p.disc(70, 20, 7, 'IRON', 1.6, { rv: 5 }); } }, (p) => {
      p.fill(0, 0, w, 78, 'CREAM', 2.8, { chip: 0.5, dirt: 1 }); p.fill(0, 78, w, 6, 'IRON', 3.4, { chip: 0.4 }); p.r(0, 0, w, 7, 'INK', 1);
      let u = 4; while (u < w - 40) { const k = p.rnd(), bw = 38 + 8 * Math.floor(p.rnd() * 3); if (k < 0.3) { p.fill(u, 9, bw, 66, 'INK', 1, { chip: 0, bevel: 0 }); p.cyl(u + 6, 9, 13, 28, 'PINE', 3); p.r(u + 9, 37, 7, 4, 'BRONZE', 4); p.fill(u + 22, 9, bw - 24, 14, 'SEPIA', 3, { chip: 0 }); } else if (k < 0.65) for (let d = 0; d < 3; d++) { const out = d === 1 && f ? 2 : 0; p.fill(u, 10 + d * 22 - out, bw, 20, 'CREAM', 3.5, { chip: 0.8, vary: 0.4 }); p.r(u + bw / 2 - 5, 19 + d * 22, 10, 2, 'STEEL', 5); if (d === 2) p.r(u + 4, 20 + d * 22, 8, 5, 'PAPER', 2.8); } else { p.fill(u, 9, bw, 66, 'CREAM', 3.4, { chip: 0.8, dirt: 0.6 }); p.r(u + bw - 7, 44, 2, 8, 'STEEL', 5); if (p.rnd() > 0.5) { p.poly([[u + 10, 60], [u + 20, 60], [u + 15, 69]], 'TARP', 4); p.r(u + 14, 62, 2, 4, 'IRON', 1); } } u += bw + 2; }
    });
    // the rack at the back: two shelves of bottles, and the tap
    if (o.rack !== false) T.card({ x: -18, y: 84, z: 52, w: w - 50, h: 86 }, (p) => {
      const W = p.w; for (const u of [2, W * 0.5, W - 5]) p.r(u, 0, 3, 84, 'TIMBER', 2.6); for (const v of [34, 64]) p.wood(0, v, W, 4, 3.4);
      for (const v of [38, 68]) for (let u = 5; u < W - 10;) { const k = p.rnd(), bw = 5 + 7 * p.rnd(), h = 9 + 11 * p.rnd(); if (k > (f ? 0.6 : 0.2)) { const R = ['SEPIA', 'AQUA', 'AQUA', 'PAPER', 'PINE', 'TILE'][Math.floor(p.rnd() * 6)]; p.cyl(u, v, bw, h, R, R === 'PAPER' ? 2 : 3, { chip: 0 }); p.cyl(u + bw * 0.3, v + h, bw * 0.4, 4, R, 3.6, { chip: 0 }); if (bw > 7) p.r(u + 1, v + 3, bw - 2, 4, 'PAPER', 2.8); } u += bw + 1 + 5 * p.rnd() * p.rnd(); }
      if (!f) { p.r(8, 6, 26, 22, 'PAPER', 2.4); p.lines(10, 8, 20, 17, 'IRON', 2.6, 3); }
    });
    T.card({ x: w / 2 - 26, y: 78, z: 30, w: 44, h: 48 }, (p) => { p.fill(0, 0, 44, 8, 'PLASTER', 4.6, { under: 'IRON' }); p.tube(22, 8, 22, 34, 2.6, 'STEEL', 4); p.tube(22, 34, 30, 40, 2.6, 'STEEL', 5); p.tube(30, 40, 36, 30, 2.6, 'STEEL', 4); p.r(17, 20, 4, 2, 'OXBLOOD', 3); });
    if (st === 'bare') return;
    if (f) { T.card({ x: -30, y: 84, z: 8, w: 110, h: 22 }, (p) => { p.poly([[2, 0], [18, 0], [15, 9], [7, 12]], 'SNOW', 4); p.poly([[30, 0], [40, 0], [33, 7]], 'SNOW', 5); p.cyl(54, 0, 22, 8, 'SEPIA', 3, { axis: 'h', chip: 0 }); p.r(84, 0, 20, 1.6, 'AQUA', 3.4); }); T.floor(-20, -22, 120, 20, (p) => { p.disc(50, 9, 34, 'AQUA', 2, { rv: 7 }); for (let i = 0; i < 18; i++) p.r(10 + 100 * p.rnd(), 2 + 15 * p.rnd(), 2 + 4 * p.rnd(), 2, 'SNOW', 4 + (i & 1)); }); return; }
    const c = T.card({ x: -58, y: 84, z: 12, w: 62, h: 62 }, (p) => {                     // a stand, a flask over a flame, a coil
      p.r(2, 0, 22, 2.6, 'IRON', 2); p.r(6, 2, 1.8, 58, 'STEEL', 4); p.r(7, 42, 14, 1.6, 'STEEL', 3); p.disc(24, 30, 9, 'AQUA', 3.4, { rim: 4.6 }); p.disc(24, 27, 6.4, o.fluid ?? 'OXBLOOD', 3, { rv: 4 }); p.r(22, 38, 4, 12, 'AQUA', 4); p.r(13, 18, 22, 1.4, 'IRON', 3); p.r(14, 0, 1.4, 18, 'IRON', 3); p.r(33, 0, 1.4, 18, 'IRON', 3);
      p.cyl(21, 0, 6, 3, 'BRONZE', 3, { chip: 0 }); p.cyl(22.6, 3, 2.6, 6, 'BRONZE', 4, { chip: 0 }); p.tube(26, 48, 44, 40, 1.4, 'AQUA', 4); p.tube(44, 40, 46, 16, 1.4, 'AQUA', 4); p.poly([[40, 0], [56, 0], [50, 11], [50, 17], [46, 17], [46, 11]], 'AQUA', 3.6); p.poly([[41, 0], [55, 0], [52, 5], [44, 5]], o.fluid ?? 'OXBLOOD', 2.6);
    });
    T.act(c, (rect, t) => { const k = Math.floor(t * 7 + T.seed) % 3; rect(22.6, 9, 2.6, 5 + k, 'FLAME', 3, 1.3); rect(23.4, 9, 1, 3, 'TAB_GLOW', 2, 1); const q = (t * 0.9) % 1; rect(21 + 5 * ((Math.floor(t * 0.9) * 0.37) % 1), 25 + q * 6, 1.4, 1.4, 'SALT', 2, 0.3); });
    T.card({ x: 18, y: 84, z: 16, w: 44, h: 20 }, (p) => { p.wood(0, 3, 40, 2.6, 3.4); p.wood(0, 11, 40, 2, 3.8); p.r(0, 0, 2, 13, 'TIMBER', 3); p.r(38, 0, 2, 13, 'TIMBER', 3); for (let i = 0; i < 6; i++) if (i !== 4) { p.r(4 + i * 6, 2, 2.6, 16, 'AQUA', 4); p.r(4 + i * 6, 3, 2.6, 6 + 5 * p.rnd(), ['OXBLOOD', 'SAND', 'PINE'][i % 3], 3.4); } });
    clutter(T, 44, 76, 84, 20, 1, ['papers', 'folders', 'mug']);
  }, { deep: 70, ramps: ['FLAME', 'TAB_GLOW', 'SALT'] }),
  // on its own small table, with a lamp at its mirror and a stool pushed back. era: brass | grey
  microscope: thing([110, 132], (T, o) => {
    const B = (o.era ?? T.pick(['brass', 'grey'])) === 'brass';
    T.block({ y: 74, w: 104, h: 5, d: 56, side: ['TIMBER', 2.6], top: (/** @type {Pen} */ p) => p.wood(0, 0, p.w, p.h, 4, { p: 20 }) }, (p) => p.wood(0, 0, 104, 5, 3.4));
    T.card({ z: 52, w: 104, h: 75 }, (p) => { p.r(3, 0, 5, 75, 'TIMBER', 1.6); p.r(96, 0, 5, 75, 'TIMBER', 1.6); });
    T.card({ w: 104, h: 75 }, (p) => { p.wood(0, 0, 6, 75, 3, { dir: 'v' }); p.wood(98, 0, 6, 75, 3, { dir: 'v' }); p.wood(6, 60, 92, 14, 2.8); p.fill(36, 62, 32, 11, 'TIMBER', 3.6, { chip: 0.3 }); p.disc(52, 67, 1.8, 'BRONZE', 4); });
    T.card({ x: 38, z: -16, w: 38, h: 56 }, (p) => { p.disc(19, 51, 18, 'TIMBER', 3.4, { rv: 4 }); p.wood(1, 46, 36, 5, 3); p.tube(7, 46, 3, 0, 3, 'TIMBER', 3); p.tube(31, 46, 35, 0, 3, 'TIMBER', 2.6); p.tube(5, 16, 33, 16, 2, 'TIMBER', 2.4); });
    const c = T.card({ x: -14, y: 79, z: 12, w: 62, h: 50 }, (p) => {
      const R = B ? 'BRONZE' : 'STEEL', D = B ? 'IRON' : 'IRON';
      p.poly([[14, 0], [42, 0], [38, 4], [18, 4]], D, 2.4); p.poly([[34, 4], [40, 4], [42, 18], [38, 32], [30, 38], [28, 34], [34, 28], [36, 16]], D, 2.8, (u) => (u > 38 ? 1 : 0));
      p.fill(16, 14, 20, 2.6, D, 3.4, { chip: 0 }); p.r(22, 16.6, 8, 1, 'SNOW', 5); p.disc(25, 7, 3.4, 'SNOW', 4, { rim: 3, rimR: R }); p.disc(40, 24, 3, R, 4, { rim: 2 }); p.disc(39, 16, 2, R, 4);
      p.tube(24, 18, 23, 24, 2.4, R, 4); p.tube(28, 20, 27, 25, 2.2, R, 3); p.poly([[20, 24], [30, 26], [24, 48], [15, 46]], R, 3.6, (u, v) => (u + v * 0.35 < 31 ? 1 : u + v * 0.35 > 37 ? -1 : 0)); p.poly([[14, 45], [25, 48], [24, 50], [13, 48]], D, 3);
      p.r(50, 0, 10, 3, 'IRON', 2); p.cyl(53, 3, 3, 9, 'IRON', 3); p.fill(48, 12, 12, 8, 'IRON', 2.6, { chip: 0 });
    });
    T.lit(c, 47, 13.5, 2, 5, 'GLOW', 4, { e: 1.7 }); T.lamp(0, 94, -4, 'lamp', 0.4, 1.5);
    T.card({ x: 28, y: 79, z: 8, w: 34, h: 9 }, (p) => { p.fill(0, 0, 20, 5, 'TIMBER', 3.4, { chip: 0 }); for (let i = 0; i < 5; i++) p.r(2 + i * 3.4, 4, 1.4, 3, 'SNOW', 4); p.paper(22, 0, 12, 2, 3, { lines: false }); });
  }, { deep: 56, seat: [38, 54], ramps: ['GLOW'] }),
  // a doctor's or a loading dock's scale. kind2: person | freight · load: a crate on it · needle trembles
  platform_scale: thing([72, 156], (T, o) => {
    const big = (o.model ?? T.pick(['person', 'freight'])) === 'freight', w = big ? 84 : 52;
    T.block({ y: 0, z: 0, w, h: big ? 14 : 11, d: big ? 70 : 46, side: ['IRON', 2], top: (/** @type {Pen} */ p) => { p.fill(0, 0, p.w, p.h, 'IRON', 3.4, { chip: 0 }); for (let u = 4; u < p.w - 4; u += 6) p.r(u, 6, 2, p.h - 12, 'IRON', 2.4); } }, (p) => { p.fill(0, 0, p.w, p.h, big ? 'PINE' : 'PLASTER', 3, { chip: 1, dirt: 1 }); p.r(4, 0, 6, 3, 'IRON', 1); p.r(p.w - 10, 0, 6, 3, 'IRON', 1); });
    if (big) {
      const c = T.card({ x: 30, y: 12, z: 62, w: 52, h: 142 }, (p) => { p.fill(20, 0, 12, 92, 'PINE', 3, { chip: 1 }); p.disc(26, 114, 25, 'PINE', 2.6); p.disc(26, 114, 22, 'PAPER', 3, { rim: 3.4, rimR: 'STEEL' }); for (let i = 0; i < 12; i++) { const a = i * 0.5236; p.r(26 + Math.cos(a) * 17 - 0.8, 114 + Math.sin(a) * 17 - 0.8, 1.6, 1.6, 'IRON', 1); } });
      const a0 = o.load ? 0.6 : 2.2; T.act(c, (rect, t) => { const a = a0 + 0.06 * Math.sin(t * 5.3) * (Math.sin(t * 0.7) > 0.4 ? 1 : 0); for (let q = 0; q < 16; q += 2) rect(26 + Math.cos(a) * q - 0.8, 114 + Math.sin(a) * q - 0.8, 1.8, 1.8, 'RED', 2, 0.3); });
      if (o.load) T.block({ x: -10, y: 14, z: 10, w: 46, h: 40, d: 44, side: ['TIMBER', 2.4], top: ['TIMBER', 3.6, 0] }, (p) => { p.wood(0, 0, 46, 40, 3.2); p.r(0, 34, 46, 3, 'IRON', 3); p.r(0, 4, 46, 3, 'IRON', 3); p.paper(12, 13, 18, 14, 2.8); });
      return;
    }
    T.card({ x: 0, y: 9, z: 40, w: 66, h: 148, shadow: true }, (p) => {
      p.cyl(30, 0, 7, 112, 'PLASTER', 4, { chip: 1, under: 'IRON' }); p.r(32, 112, 3, 34, 'STEEL', 5); p.tube(20, 144, 34, 144, 2, 'STEEL', 5); p.r(18, 138, 3, 6, 'STEEL', 4);
      p.fill(4, 110, 58, 5, 'STEEL', 4, { chip: 0 }); p.fill(4, 104, 58, 4, 'STEEL', 3.4, { chip: 0 }); for (let u = 7; u < 60; u += 4) p.r(u, 111, 0.8, 2, 'IRON', 2); p.fill(38, 108, 6, 9, 'IRON', 2.4, { chip: 0 }); p.fill(15, 102, 4, 7, 'IRON', 2.6, { chip: 0 }); p.r(61, 106, 5, 9, 'IRON', 3); p.fill(26, 96, 15, 8, 'PLASTER', 4.6, { chip: 0 });
    });
  }, { deep: 64, ramps: ['RED'] }),
  // a shelf of jars, things in them that are only shapes. state: whole | gap (one is gone, a ring in the dust) | broken · lit
  specimen_shelf: thing([126, 196], (T, o) => {
    const st = o.state ?? T.pick(['whole', 'gap', 'whole']), w = 122, rows = [8, 54, 98, 140], odd = T.seed % 9;
    T.card({ z: 36, w, h: 190 }, (p) => { p.fill(0, 0, w, 190, 'TIMBER', 1.4, { chip: 0, bevel: 0 }); });
    for (const x of [-w / 2 + 2, w / 2 - 2]) T.block({ x, w: 4, h: 192, d: 38, side: ['TIMBER', 2.4, 1], top: ['TIMBER', 3.4, 0] }, (p) => p.wood(0, 0, 4, 192, 3.2, { dir: 'v', p: 4 }));
    T.block({ y: 188, w, h: 6, d: 40, side: ['TIMBER', 2], top: ['TIMBER', 3, 0] }, (p) => p.wood(0, 0, w, 6, 3.6));
    let n = 0; const live = /** @type {any[]} */ ([]);
    for (const v of rows) {
      T.block({ y: v - 3, z: 2, w: w - 6, h: 3, d: 34, side: ['TIMBER', 2], top: ['TIMBER', 3, 0], shadow: false }, (p) => p.wood(0, 0, w - 6, 3, 3.6));
      const c = T.card({ y: v, z: 10, w: w - 8, h: 40 }, (p) => {
        for (let u = 2 + 5 * p.rnd(); u < p.w - 14;) {
          const k = p.rnd(), jw = k > 0.76 ? 19 : 11 + 5 * p.rnd(), jh = k > 0.76 ? 33 : 16 + 12 * p.rnd(), q = n++; if (u + jw > p.w - 1) break;
          if (q === odd && st !== 'whole') { if (st === 'broken') { p.poly([[u, 0], [u + jw, 0], [u + jw, 8], [u + jw * 0.7, 3], [u + jw * 0.4, 10], [u + jw * 0.2, 4]], 'AQUA', 4); } u += jw + 3; continue; }
          const F = ['SAND', 'AQUA', 'SAND', 'PINE', 'GREEN'][Math.floor(p.rnd() * 5)], t = F === 'SAND' ? 3.4 : 3;
          p.fill(u, 0, jw, jh, F, t, { chip: 0, vary: 0.5, bevel: 0.6 }); p.r(u, jh - 4, jw, 4, 'TILE', 4); p.r(u + 1.6, 2, 1.4, jh - 5, F, t + 1.8); p.r(u + 1, jh, jw - 2, 3, k > 0.5 ? 'IRON' : 'BRONZE', 3);
          const m = u + jw / 2, h = jh - 6, s = Math.floor(p.rnd() * 5), D = F === 'SAND' ? 'SEPIA' : 'PAPER', d = F === 'SAND' ? 2 : 1;      // curled, a root, an eye, a hand of stalks, a cloud
          if (s === 0) { p.disc(m, h * 0.62, jw * 0.24, D, d); p.tube(m + jw * 0.1, h * 0.5, m - jw * 0.15, h * 0.2, 2, D, d); } else if (s === 1) { p.tube(m, h * 0.9, m, h * 0.4, 2, D, d); p.tube(m, h * 0.5, m - jw * 0.25, h * 0.14, 1, D, d); p.tube(m, h * 0.5, m + jw * 0.25, h * 0.2, 1, D, d); } else if (s === 2) { p.disc(m, h * 0.45, jw * 0.27, 'PAPER', 3); p.disc(m + 1, h * 0.45, jw * 0.11, 'NAVY', 1); } else if (s === 3) for (let i = -1; i < 2; i++) p.tube(m + i * 2.4, 2, m + i * 3.4, h * (0.6 + 0.2 * i), 1.4, D, d + 0.6); else p.disc(m, h * 0.3, jw * 0.34, D, d + 0.6, { rv: h * 0.16 });
          p.r(u + 1, 3, jw - 2, 5, 'PAPER', 2.6); p.r(u + 3, 5, jw - 6, 1, 'IRON', 2);
          if (q === odd + 2 && o.stirs) live.push({ u: m, v: h * 0.45, r: 1.4 });
          u += jw + 1.5 + 9 * p.rnd() * p.rnd();
        }
      });
      for (const q of live.splice(0)) T.act(c, (rect, t) => { const k = (t * 0.31) % 1; rect(q.u - 2 + (k > 0.5 ? 1.6 : 0), q.v, q.r * 2, k > 0.94 ? 0.5 : q.r * 2, 'INK', 0, 0); });
    }
    if (o.lit) { T.lit(T.card({ y: 184, z: 4, w: w - 12, h: 4 }, (p) => p.fill(0, 0, p.w, 4, 'STEEL', 3)), 2, 0.5, w - 18, 2, 'SALT', 3, { e: 1.4 }); T.lamp(0, 170, 8, 'cold', 0.6, 2.4); }
    if (st === 'broken') T.floor(-10, -20, 70, 18, (p) => { p.disc(30, 9, 24, 'SAND', 2, { rv: 6 }); for (let i = 0; i < 9; i++) p.r(6 + 56 * p.rnd(), 3 + 11 * p.rnd(), 3.4, 2, 'SNOW', 4.4); });
  }, { deep: 42 }),
  // state: calm | dark | drained | broken | cracked · holds: shape | hand | coil | nothing · fluid: a ramp of light (TAB_GLOW, CRT, RED, GLOW)
  specimen_tank: thing([104, 226], (T, o) => {
    const st = o.state ?? 'calm', G = o.fluid ?? 'TAB_GLOW', lit = st === 'calm' || st === 'cracked', holds = o.holds ?? T.pick(['shape', 'coil', 'shape']), wet = st !== 'drained' && st !== 'broken', r0 = 41, h0 = 138;
    if (!lit) T.on = false;
    const F = G === 'GLOW' ? 'SAND' : G === 'RED' ? 'OXBLOOD' : G === 'CRT' ? 'GREEN' : 'AQUA';
    T.card({ x: -48, z: 50, w: 24, h: 222 }, (p) => { p.cyl(8, 0, 7, 214, 'IRON', 2.4); p.cyl(2, 120, 14, 5, 'IRON', 3, { axis: 'h' }); p.disc(11, 94, 6, 'OXBLOOD', 3, { rim: 2 }); });
    const c = T.card({ w: 100, h: 222, z: 4, shadow: true }, (p) => {
      // the glass: a column of liquid, darker to its edges
      const [x0, y0, x1, y1] = p.span(50 - r0, 34, r0 * 2, h0), q = ramp(wet ? F : 'NAVY');
      for (let y = y0; y < y1; y++) for (let x = x0; x < x1; x++) { const e = (x + 0.5 - x0) / (x1 - x0), j = (y - y0) / (y1 - y0); let a = (wet ? 2.7 : 1.5) + (e < 0.1 || e > 0.9 ? -1.2 : e < 0.2 || e > 0.8 ? -0.4 : 0.3) + (noise(x / 7, y / 12, T.seed) - 0.5) * 0.9 + (wet && lit && j < 0.2 ? 0.8 : 0); if (wet && j < 0.045) a = 4.4; if (e > 0.13 && e < 0.17) a += 1.6; if (e > 0.77 && e < 0.79) a += 1; p.pb.brush({ nx: (e - 0.5) * 1.5 }); p.put(x, y, q, a); } p.pb.brush({ nx: 0 });
      // what hangs in it
      const D = wet ? F : 'SEPIA', t = 0.6;
      if (holds === 'shape' && wet) { p.disc(52, 126, 8, D, t, { rv: 10 }); p.poly([[44, 116], [60, 117], [64, 92], [58, 70], [47, 70], [40, 94]], D, t); p.tube(43, 112, 36, 84, 4, D, t); p.tube(61, 112, 66, 92, 4, D, t); p.tube(66, 92, 58, 82, 3.4, D, t); p.tube(50, 72, 45, 46, 5, D, t); p.tube(56, 72, 60, 50, 5, D, t); p.tube(56, 134, 62, 166, 1, 'IRON', 2); } else if (holds === 'hand' && wet) { p.poly([[42, 40], [58, 40], [60, 92], [40, 92]], D, t); for (let i = 0; i < 4; i++) p.tube(42 + i * 5, 90, 39 + i * 7, 116 + (i % 3) * 5, 4, D, t); p.tube(41, 74, 30, 92, 4, D, t); } else if (holds === 'coil' && wet) { const P = [[30, 44], [66, 54], [34, 70], [68, 86], [38, 102], [62, 120], [50, 142]]; p.curve(P, 9, D, t, 3); p.disc(51, 144, 5, D, t); } else if (st === 'drained') { p.poly([[24, 34], [70, 34], [60, 42], [40, 46]], 'SEPIA', 1.6); p.run(30, 120, 60, 'AQUA', 2.4); p.run(64, 150, 80, 'AQUA', 2); }
      if (st === 'broken') { p.poly([[14, 60], [26, 92], [22, 128], [40, 150], [66, 140], [84, 156], [80, 110], [88, 80], [70, 50], [40, 58]], 'INK', 1.4); p.crack(24, 130, 22, 'SNOW', 5); p.crack(80, 96, 20, 'SNOW', 5); for (let i = 0; i < 5; i++) { const u = 18 + i * 14; p.poly([[u, 34], [u + 9, 34], [u + 3 + 4 * p.rnd(), 46 + 14 * p.rnd()]], 'SNOW', 4); } }
      if (st === 'cracked') { p.crack(62, 104, 30, 'SNOW', 5.4, 7); p.run(62, 100, 40, 'SNOW', 4); }
      // collars, bolts, foot and lid
      const ring = (/** @type {number} */ v, /** @type {number} */ h, /** @type {number} */ w, /** @type {number} */ k) => p.cyl(50 - w / 2, v, w, h, 'STEEL', k, { under: 'RUST', chip: 0.8 }); ring(0, 24, 98, 2.6); ring(22, 6, 92, 3.8); ring(27, 7, 88, 2.8); ring(h0 + 32, 8, 90, 3); ring(h0 + 39, 6, 94, 3.8); ring(h0 + 44, 20, 84, 2.6);
      for (let i = 0; i < 7; i++) { p.r(9 + i * 13, 24, 3, 3, 'IRON', 2); p.r(9 + i * 13, h0 + 41, 3, 3, 'IRON', 2); } p.cyl(38, h0 + 64, 10, 20, 'IRON', 3); p.cyl(62, h0 + 64, 7, 20, 'OXBLOOD', 3); p.r(0, 0, 100, 3, 'IRON', 1);
      p.fill(34, 5, 30, 14, 'IRON', 2.4, { chip: 0 }); p.r(37, 8, 9, 8, 'PAPER', 2.8); p.r(51, 12, 3, 3, 'STEEL', 4); p.r(57, 12, 3, 3, 'STEEL', 4); p.r(70, 8, 16, 9, 'TARP', 3.4); p.r(72, 11, 12, 1.4, 'IRON', 1);
    });
    if (lit) {
      // light comes up from the collar; bubbles; now and then it turns a little
      T.lit(c, 16, 34, 68, 2.4, G, 3, { e: 1.3 }); T.lit(c, 18, h0 + 28, 64, 1.8, G, 2, { e: 0.8 }); T.lit(c, 51, 8, 3, 2, 'RED', 2, { e: 1.2, blink: (t) => (t % 1.6 < 0.8 ? 1 : 0.2) });
      const col = G === 'RED' ? 'red' : G === 'CRT' ? 'crt' : G === 'GLOW' ? 'lamp' : 'tab'; T.lamp(0, 46, -24, col, 0.55, 2.6); T.lamp(0, 128, -30, col, 0.5, 2.8);
      T.act(c, (rect, t) => { for (let i = 0; i < 7; i++) { const sp = 0.11 + 0.07 * h1(i * 7 + T.seed), q = (t * sp + h1(i + T.seed * 3)) % 1, u = 20 + 60 * h1(i * 3 + Math.floor(t * sp + h1(i + T.seed * 3)) * 11 + T.seed); rect(u + 2 * Math.sin(q * 20), 38 + q * (h0 - 12), i % 3 ? 1.6 : 2.6, i % 3 ? 1.6 : 2.6, G, 2 + (i & 1), 0.6); } });
    }
    if (st === 'broken') { T.floor(4, -44, 150, 44, (p) => { p.disc(74, 24, 66, F, 1.8, { rv: 16 }); p.disc(110, 16, 30, F, 2.4, { rv: 7 }); for (let i = 0; i < 26; i++) p.r(8 + 130 * p.rnd(), 3 + 36 * p.rnd(), 2 + 5 * p.rnd(), 2.4, 'SNOW', 4 + (i % 2)); }); }
  }, { deep: 70, ramps: ['TAB_GLOW', 'CRT', 'RED', 'GLOW'] }),
  // a cupboard with a sash of glass and a lamp in it. state: work | shut | scorched
  fume_hood: thing([148, 224], (T, o) => {
    const st = o.state ?? 'work', w = 144;
    const c = T.block({ w, h: 84, d: 74, side: ['TILE', 2.2, 1], top: ['IRON', 3, 0] }, (p) => { p.fill(0, 0, w, 84, 'TILE', 3, { chip: 0.5, dirt: 1 }); p.fill(0, 79, w, 5, 'IRON', 3); for (const u of [5, 74]) { p.fill(u, 8, 65, 62, 'TILE', 3.5, { chip: 0.6, dirt: 0.5 }); p.r(u + (u < 20 ? 56 : 5), 46, 2, 10, 'STEEL', 5); } for (let i = 0; i < 4; i++) p.disc(18 + i * 9 + (i > 1 ? 50 : 0), 75, 2, ['OXBLOOD', 'NAVY', 'TARP', 'PINE'][i], 4); });
    void c;
    T.card({ y: 84, z: 66, w: w - 8, h: 96 }, (p) => { p.fill(0, 0, w - 8, 96, 'TILE', 3.4, { chip: 0, dirt: 1 }); for (let v = 20; v < 96; v += 24) p.r(0, v, w - 8, 1, 'TILE', 2.2); if (st === 'scorched') { p.soot(68, 34, 62, 60, 0.22); } });
    T.card({ y: 84, z: 24, w: 112, h: 42 }, (p) => { if (st === 'scorched') { p.poly([[30, 0], [44, 0], [38, 9]], 'SNOW', 3); p.cyl(60, 0, 20, 7, 'IRON', 2, { axis: 'h' }); return; } p.cyl(8, 0, 15, 20, 'SEPIA', 3.4, { chip: 0 }); p.r(12, 20, 7, 5, 'IRON', 3); p.r(9, 6, 13, 7, 'PAPER', 2.8); p.poly([[36, 0], [58, 0], [50, 17], [50, 27], [44, 27], [44, 17]], 'AQUA', 4); p.poly([[37, 0], [57, 0], [54, 7], [40, 7]], 'CRT', 2); p.cyl(74, 0, 26, 10, 'PLASTER', 4.4, { chip: 0 }); p.r(72, 10, 30, 2, 'STEEL', 4); });
    for (const x of [-w / 2 + 5, w / 2 - 5]) T.block({ x, y: 84, w: 10, h: 96, d: 74, side: ['TILE', 2.4], top: ['TILE', 3, 0] }, (p) => p.fill(0, 0, 10, 96, 'TILE', 3.2, { chip: 0.5 }));
    const hd = T.block({ y: 180, w, h: 40, d: 74, side: ['TILE', 2.2], top: ['TILE', 3, 0] }, (p) => { p.fill(0, 0, w, 40, 'TILE', 3, { chip: 0.4 }); p.fill(8, 8, 42, 22, 'IRON', 2.2, { chip: 0 }); p.disc(20, 19, 6, 'PAPER', 3, { rim: 2, rimR: 'STEEL' }); p.r(20, 19, 1, 5, 'RED', 1); p.r(34, 20, 4, 4, 'STEEL', 4); p.r(34, 12, 4, 4, 'RED', 2); p.plate(w * 0.72, 27, 'FUMES', 'TARP', 3.4, 'IRON', 1); });
    T.card({ x: 30, y: 218, z: 20, w: 40, h: 60 }, (p) => p.cyl(6, 0, 28, 60, 'STEEL', 2.8));
    T.card({ y: st === 'shut' ? 84 : 122 + 14 * T.rnd(), z: 1, w: w - 18, h: 60 }, (p) => { const W = p.w; for (const [u, v, a, b] of [[0, 0, W, 4], [0, 56, W, 3], [0, 0, 3, 60], [W - 3, 0, 3, 60], [W / 2, 0, 2, 60]]) p.r(u, v, a, b, 'STEEL', 4.4); p.glint(4, 5, W / 2 - 6, 50, 0.4); p.glint(W / 2 + 3, 5, W / 2 - 7, 50, 0.2); if (st === 'scorched') p.crack(40, 30, 26, 'SNOW', 5); p.r(W / 2 - 8, 1, 16, 3, 'IRON', 3); });
    if (st !== 'scorched') { const g = T.card({ y: 176, z: 40, w: w - 30, h: 4 }, (p) => p.fill(0, 0, p.w, 4, 'STEEL', 3)); T.lit(g, 2, 0, w - 34, 3, 'SALT', 3, { e: 1.5 }); T.lamp(0, 160, 30, 'cold', 0.7, 2.2); } void hd;
  }, { deep: 76, ramps: ['SALT', 'CRT'] }),

  // ======================================================================== the control room
  // state: on | off | alarm | dead · size: w cm · a slope of dials and keys, a hood with lamps; the log book and somebody's mug on it
  control_console: thing([214, 142], (T, o) => {
    const st = o.state ?? 'on', w = o.w ?? 206, R = o.color ?? T.pick(['GREEN', 'STEEL', 'CREAM']), al = st === 'alarm'; if (st === 'off' || st === 'dead') T.on = false;
    T.block({ z: 20, w: w - 10, h: 70, d: 62, side: [R, 2, 1], top: [R, 3, 0] }, (p) => { p.fill(0, 0, p.w, 70, R, 2, { chip: 0.8, dirt: 1.2 }); p.r(0, 0, p.w, 8, 'INK', 1); let u = 6; while (u < p.w - 30) { const a = 34 + 16 * p.rnd(); p.fill(u, 12, Math.min(a, p.w - u - 5), 52, R, 2.5, { chip: 0.6 }); for (let i = 0; i < 4; i++) p.r(u + 7, 18 + i * 3.6, a - 16, 1.2, R, 1); p.r(u + 4, 58, 2, 2, 'STEEL', 5); u += a + 2; } });
    T.caster(0, 74, -4, w, 60);
    // the desk, and the slope behind it seen from above as a band of its own
    T.block({ y: 70, z: -6, w, h: 6, d: 34, side: [R, 2.6], top: [R, 3.8, 0] }, (p) => p.fill(0, 0, w, 6, R, 3.6, { chip: 1 }));
    const c = T.card({ y: 76, z: 24, w, h: 36 }, (p) => {
      p.fill(0, 0, w, 36, R, 3, { chip: 0.5, vary: 0.4, ny: -0.4 }); let u = 5;
      while (u < w - 20) {
        const k = p.rnd(), a = 20 + 20 * Math.floor(p.rnd() * 2.4), W = Math.min(a, w - u - 4); p.fill(u, 3, W, 30, 'IRON', 2.5, { chip: 0.3, vary: 0.3, ny: -0.4 });
        if (k < 0.34) for (let y = 6; y < 30; y += 6) for (let x = u + 3; x < u + W - 3; x += 5) { if (p.rnd() > 0.16) p.r(x, y, 3.2, 3.4, p.rnd() > 0.88 ? 'OXBLOOD' : p.rnd() > 0.4 ? 'PAPER' : 'STEEL', p.rnd() > 0.5 ? 2.2 : 3); } else if (k < 0.7) { for (let x = u + 9; x < u + W - 6; x += 16) { p.disc(x, 22, 6.4, 'PAPER', 2.6, { rim: 1.6, rimR: 'IRON' }); p.tube(x, 20, x - 3 + 6 * p.rnd(), 26, 0.8, 'RED', 1); p.disc(x, 9, 2.6, 'IRON', 4, { ball: true }); } } else for (let x = u + 4; x < u + W - 3; x += 6) { p.r(x + 1, 6, 1, 22, 'INK', 0); p.r(x, 8 + 14 * p.rnd(), 3.4, 3.4, 'STEEL', 4.6); }
        if (p.rnd() > 0.55) p.r(u + 2, 31, W * 0.5, 2.4, 'PAPER', 3);                 // tape with somebody's handwriting
        u += W + 2;
      }
    });
    const hood = T.block({ y: 108, z: 38, w, h: 32, d: 40, side: [R, 2.2], top: [R, 3.6, 0] }, (p) => { p.fill(0, 0, w, 32, R, 2.8, { chip: 0.5 }); p.fill(6, 5, w * 0.42, 22, 'IRON', 1.8, { chip: 0 }); p.fill(w * 0.47, 5, w * 0.23, 22, 'INK', 1, { chip: 0, bevel: 0.6 }); p.fill(w * 0.73, 5, w * 0.24, 22, 'IRON', 2, { chip: 0 }); for (let i = 0; i < 3; i++) { const u = w * 0.77 + i * 16; p.disc(u, 16, 7, 'PAPER', 2.4, { rim: 2, rimR: 'STEEL' }); if (!T.on) p.tube(u, 15, u - 5, 13, 0.8, 'RED', 1); } });
    for (let i = 0; i < 16; i++) { const u = 10 + (i % 8) * ((w * 0.42 - 8) / 8), v = i < 8 ? 17 : 8, k = h1(i * 5 + T.seed), C = al ? (k > 0.35 ? 'RED' : 'GLOW') : k > 0.84 ? 'RED' : k > 0.5 ? 'GLOW' : 'CRT'; if (k > 0.24) T.lit(hood, u, v, 6.4, 5, C, 2.4, { e: 0.9, blink: al ? (t) => ((t * 2.2 + k) % 1 < 0.55 ? 1 : 0.16) : k > 0.9 ? (t) => ((t * 0.8 + k) % 1 < 0.5 ? 1 : 0.2) : undefined }); }
    if (T.on) {
      T.act(hood, (rect, t) => { const u0 = w * 0.47 + 2, W = w * 0.23 - 4, n = Math.floor(t * 9); for (let i = 0; i < 22; i++) { const q = noise((i + n) / 2.6, 3, T.seed) * (al ? 17 : 9) + 2; rect(u0 + (i / 22) * W, 7 + q, W / 22, 1.6, al ? 'RED' : 'CRT', 3, 1.1); } for (let i = 0; i < 3; i++) { const a = 2.6 - (al ? 2.1 : 0.9 + 0.3 * i) + 0.12 * Math.sin(t * (3 + i) + i); for (const q of [2, 4, 5.4]) rect(w * 0.77 + i * 16 + Math.cos(a) * q - 0.6, 14 + Math.sin(a) * q, 1.4, 1.4, 'RED', 1, 0.3); } });
      T.lamp(-w * 0.25, 116, 20, al ? 'red' : 'lamp', 0.5, 2.2, al ? { live: true, blink: (/** @type {number} */ t) => 0.55 + 0.45 * Math.sin(t * 3.4) } : {}); T.lamp(w * 0.1, 116, 20, al ? 'red' : 'crt', 0.35, 1.8);
      for (let i = 0; i < 7; i++) T.lit(c, 10 + (w - 20) * h1(i * 9 + T.seed), 7 + 6 * (i % 4), 2.6, 2.6, ['RED', 'CRT', 'GLOW'][i % 3], 3, { e: 1.2 });
    }
    T.card({ x: -w * 0.2, y: 76, z: -2, w: 40, h: 6 }, (p) => { p.poly([[0, 0], [19, 0], [20, 4], [3, 5]], 'PAPER', 3); p.poly([[20, 0], [39, 0], [37, 5], [20, 4]], 'PAPER', 2.6); p.r(6, 2, 10, 1, 'IRON', 2); });
    clutter(T, w * 0.1, w * 0.45, 76, -4, 2, ['mug', 'ashtray', 'phone', 'pens', 'lunch']);
    if (st === 'dead') { T.card({ x: -w * 0.3, y: 70, z: -8, w: 60, h: 74 }, (p) => { p.poly([[2, 72], [56, 70], [58, 8], [44, 0], [30, 8], [14, 2], [0, 12]], 'CLOTH', 2.8, folds(T.seed, 9, 0.1, 40)); }); }
  }, { deep: 80, ramps: ['CRT', 'RED', 'GLOW', 'TAB_GLOW'] }),
  // a terminal on a steel table. state: text | prompt | static | off | broken · lines: two words of four letters fit
  crt_terminal: thing([112, 128], (T, o) => {
    const st = o.state ?? 'text', G = o.color ?? T.pick(['CRT', 'CRT', 'GLOW']); if (st === 'off' || st === 'broken') T.on = false;
    T.block({ y: 70, w: 108, h: 4, d: 64, side: ['STEEL', 2.4], top: ['TILE', 3.6, 0] }, (p) => p.fill(0, 0, 108, 4, 'STEEL', 4)); T.card({ z: 60, w: 108, h: 70 }, (p) => { p.r(2, 0, 4, 70, 'STEEL', 1.6); p.r(102, 0, 4, 70, 'STEEL', 1.6); });
    T.card({ w: 108, h: 71 }, (p) => { p.fill(0, 0, 4, 70, 'STEEL', 3.4); p.fill(104, 0, 4, 70, 'STEEL', 3); p.fill(68, 30, 35, 40, 'STEEL', 3, { chip: 0.7 }); p.fill(70, 51, 31, 17, 'STEEL', 3.5, {}); p.fill(70, 32, 31, 17, 'STEEL', 3.5, {}); p.r(80, 60, 11, 2, 'STEEL', 5); p.r(80, 41, 11, 2, 'STEEL', 5); });
    T.card({ x: -30, y: 0, z: 58, w: 30, h: 74 }, (p) => { const P = [[6, 72], [10, 40], [4, 12], [18, 2], [30, 4]]; p.curve(P, 1.2, 'IRON', 1.6); });
    T.block({ x: -18, y: 74, z: 20, w: 46, h: 7, d: 38, side: ['CREAM', 2], top: ['CREAM', 3, 0] }, (p) => { p.fill(0, 0, 46, 7, 'CREAM', 2.8, {}); p.r(6, 3, 20, 1, 'CREAM', 1.4); });
    const c = T.block({ x: -18, y: 81, z: 14, w: 50, h: 40, d: 44, side: ['CREAM', 2.4, 0], top: ['CREAM', 4, 0] }, (p) => { p.fill(0, 0, 50, 40, 'CREAM', 3.4, { chip: 0.4 }); p.fill(4, 7, 42, 30, 'IRON', 1.6, { chip: 0 }); p.fill(6, 9, 38, 26, 'INK', 1, { chip: 0, bevel: 0, vary: 0.2 }); p.tube(32, 33, 41, 24, 1, 'INK', 3); if (st === 'broken') { p.poly([[14, 14], [30, 12], [36, 26], [24, 32], [12, 26]], 'IRON', 0); p.crack(24, 22, 18, 'SNOW', 4); } p.r(38, 2, 5, 2.6, 'IRON', 3); });
    T.block({ x: -16, y: 74, z: 0, w: 46, h: 4, d: 16, side: ['CREAM', 2], top: (/** @type {Pen} */ p) => { p.fill(0, 0, p.w, p.h, 'CREAM', 3, { chip: 0 }); for (let u = 2; u < p.w - 3; u += 4) p.r(u, 3, 2.6, p.h - 6, 'IRON', 3.4); } }, (p) => p.fill(0, 0, 46, 4, 'CREAM', 2.8));
    if (T.on) {
      T.lit(c, 6, 9, 38, 26, G, 0, { e: 0.5 }); T.lamp(-18, 100, -14, G === 'CRT' ? 'crt' : 'lamp', 0.45, 2);
      const say = (o.lines ?? []).slice(0, Math.floor((24 * c.s) / 600)).map((/** @type {any} */ q) => String(q).toUpperCase().slice(0, Math.floor((38 * c.s) / 400)));
      T.act(c, (rect, t) => {
        rect(6, 9, 38, 26, G, 0, 0.5);
        if (st === 'static') { const n = Math.floor(t * 8); for (let i = 0; i < 46; i++) rect(6 + 36 * h2(i, n, 1), 9 + 24 * h2(i, n, 2), 3.4, 1.2, 'SALT', h2(i, n, 3) * 2.4, 0.5); return; }
        const d = 100 / c.s;
        if (say.length) say.forEach((/** @type {string} */ q, /** @type {number} */ r) => { for (let i = 0; i < q.length; i++) { const g = (GLYPHS[q[i]] ?? GLYPHS['?']).replace(' ', ''); for (let y = 0; y < 5; y++) for (let x = 0; x < 3; x++) if ((Number(g[y]) >> (2 - x)) & 1) rect(7.4 + (i * 4 + x) * d, 33 - (r * 6 + y + 1) * d, d * 0.9, d * 0.9, G, 3, 1.1); } });
        else { const n = Math.floor(t / 1.3); if (st === 'text') for (let r = 0; r < 6; r++) { const q = h2(r + n, 1, T.seed); rect(8, 31 - r * 3.8, 7 + 24 * q, 1.4, G, r === 5 ? 3 : 2, 0.9); if (q > 0.5) rect(13 + 8 * q, 31 - r * 3.8, 2, 1.4, G, 0, 0.5); } }
        if (t % 1 < 0.55) rect(st === 'prompt' ? 8 : 8 + 9 * h1(Math.floor(t / 1.3)), 10.4, 3, 2.4, G, 3, 1.3);
      });
    }
    clutter(T, 18, 46, 74, 12, 1, ['folders', 'mug', 'books', 'papers', 'plant']);
  }, { deep: 66, ramps: ['CRT', 'GLOW', 'SALT'] }),
  // a bank of screens. cols, rows · state: live | static | dark | one (all dark but one) · face: on one screen somebody stands quite still
  monitor_wall: thing([232, 204], (T, o) => {
    const cols = o.cols ?? 4, rows = o.rows ?? 2, st = o.state ?? 'live', cw = 52, rh = 46, w = cols * cw + 14, odd = o.odd ?? 1 + (T.seed % Math.max(1, cols * rows - 1)); if (st === 'dark') T.on = false;
    T.block({ y: 0, z: 6, w, h: 74, d: 60, side: ['STEEL', 2, 1], top: ['STEEL', 3, 0] }, (p) => { p.fill(0, 0, w, 74, 'STEEL', 2.3, { chip: 0.5, dirt: 1 }); for (let u = 5; u < w - 40; u += 54) { p.fill(u, 8, 50, 58, 'STEEL', 2.7, { chip: 0.5 }); p.r(u + 42, 36, 3, 8, 'IRON', 3); for (let i = 0; i < 3; i++) p.r(u + 8, 14 + i * 4, 26, 1.4, 'STEEL', 1); } });
    T.block({ y: 74, z: -6, w, h: 5, d: 40, side: ['STEEL', 2.6], top: ['STEEL', 3.6, 0] }, (p) => p.fill(0, 0, w, 5, 'STEEL', 3.6, { chip: 1 }));
    const c = T.block({ y: 86, z: 28, w, h: rows * rh + 12, d: 40, side: ['IRON', 2], top: ['IRON', 3, 0] }, (p) => {
      p.fill(0, 0, w, p.h, 'IRON', 2, { chip: 0.5 });
      for (let r = 0; r < rows; r++) for (let q = 0; q < cols; q++) { const u = 8 + q * cw, v = 6 + r * rh; p.fill(u, v, cw - 4, rh - 4, 'STEEL', 2.6 + (h2(r, q, T.seed) > 0.7 ? 0.8 : 0), { chip: 0.4 }); p.fill(u + 4, v + 5, cw - 16, rh - 12, 'INK', 1, { chip: 0, vary: 0.2, bevel: 0.6 }); p.tube(u + 25, v + 32, u + 35, v + 20, 1, 'INK', 3); p.disc(u + cw - 8, v + 28, 1.8, 'STEEL', 4); p.disc(u + cw - 8, v + 21, 1.8, 'STEEL', 4); p.r(u + 6, v + 1, 12, 2.6, 'PAPER', 2.8); }
    });
    if (T.on) {
      T.act(c, (rect, t) => {
        for (let r = 0; r < rows; r++) for (let q = 0; q < cols; q++) {
          const n = r * cols + q, u = 12 + q * cw, v = 11 + r * rh, W = cw - 16, H = rh - 12, k = h1(n * 7 + T.seed);
          if (st === 'one' ? n !== odd : k > 0.88 && n !== odd) continue;
          if (st === 'static' ? n !== odd : k < 0.14 && n !== odd) { const f = Math.floor(t * 8) + n; rect(u, v, W, H, 'TAB_GLOW', 0, 0.45); for (let i = 0; i < 16; i++) rect(u + (W - 5) * h2(i, f, 1), v + (H - 1) * h2(i, f, 2), 5, 1.3, 'SALT', 1 + h2(i, f, 3), 0.45); continue; }
          // a corridor, a gate, a yard: three flat tones and a clock of dashes
          const R = 'TAB_GLOW'; rect(u, v, W, H, R, 0, 0.3);
          if (n % 3 === 0) { rect(u, v, W, H * 0.34, R, 1, 0.5); rect(u + W * 0.38, v + H * 0.34, W * 0.24, H * 0.36, R, 2, 0.6); rect(u + W * 0.46, v + H * 0.34, W * 0.08, H * 0.24, R, 0, 0.4); } else if (n % 3 === 1) { rect(u, v, W, H * 0.26, R, 1, 0.5); for (let i = 0; i < 5; i++) rect(u + 3 + i * W * 0.19, v + H * 0.26, 1.4, H * 0.4, R, 2, 0.5); rect(u, v + H * 0.64, W, 1.4, R, 2, 0.5); } else { rect(u, v + H * 0.3, W, H * 0.34, R, 1, 0.5); rect(u + W * 0.6, v + H * 0.3, W * 0.22, H * 0.5, R, 2, 0.5); rect(u + W * 0.66, v + H * 0.56, W * 0.09, H * 0.14, R, 3, 0.9); }
          if (o.face !== false && n === odd) { rect(u + W * 0.5, v + H * 0.16, 4, H * 0.42, 'INK', 0, 0); rect(u + W * 0.5 + 0.6, v + H * 0.56, 3, 4, 'INK', 0, 0); }
          rect(u + 2, v + H - 3.4, 7, 1.4, 'SALT', 2, 0.6); const s = (t * 0.35 + k) % 1; rect(u, v + H * (1 - s) - 1, W, 1.2, R, 2, 0.5);
        }
      });
      T.lamp(0, 120, -10, 'tab', 0.6, 3);
    }
    clutter(T, -w * 0.4, w * 0.4, 79, -2, 3, ['mug', 'phone', 'papers', 'ashtray', 'folders', 'lunch']);
  }, { deep: 70, ramps: ['TAB_GLOW', 'SALT', 'INK'] }),
  // state: on | off | burnt · open: its door stands open, cables out
  server_rack: thing([72, 206], (T, o) => {
    const st = o.state ?? 'on'; if (st !== 'on') T.on = false; const w = 66, rows = /** @type {any[]} */ ([]);
    const c = T.block({ w, h: 202, d: 86, side: ['IRON', 1.8, 1], top: ['IRON', 2.8, 0] }, (p) => {
      p.fill(0, 0, w, 202, 'IRON', 2, { chip: 0.5, dirt: 0.8 }); p.fill(5, 6, w - 10, 188, 'INK', 1, { chip: 0, bevel: 0 });
      for (let v = 10; v < 184;) { const k = p.rnd(), h = k < 0.4 ? 9 : k < 0.8 ? 15 : 24; if (v + h > 190) break; if (k > 0.14 || v < 20) { p.fill(6, v, w - 12, h - 1.6, 'IRON', 2.6 + (k > 0.7 ? 0.7 : 0), { chip: 0.2, vary: 0.3 }); p.r(7, v + h * 0.4, 1.6, 1.6, 'STEEL', 4); p.r(w - 9, v + h * 0.4, 1.6, 1.6, 'STEEL', 4); if (h > 20) for (let i = 0; i < 6; i++) p.fill(11 + i * 7, v + 3, 5.6, h - 8, 'IRON', 3.2, { chip: 0 }); else for (let u = 24; u < w - 12; u += 3.4) p.r(u, v + 3, 1.4, h - 7, 'INK', 1); rows.push([v, h, k]); if (p.rnd() > 0.72) p.r(12, v + h - 5, 11, 2.6, 'PAPER', 2.8); } v += h; }
      if (st === 'burnt') { p.soot(30, 128, 34, 74, 0.22); p.fill(11, 92, 42, 11, 'RUST', 2, { chip: 1, under: 'INK' }); for (let i = 0; i < 5; i++) p.r(13 + 36 * p.rnd(), 84 + 8 * p.rnd(), 3, 6 + 8 * p.rnd(), 'INK', 1); }
    });
    rows.forEach(([v, h, k], i) => { for (let j = 0; j < (h > 20 ? 6 : 3); j++) { const q = h2(i, j, T.seed), C = q > 0.86 ? 'RED' : q > 0.4 ? 'CRT' : q > 0.2 ? 'TAB_GLOW' : 'GLOW'; T.lit(c, h > 20 ? 13 + j * 7 : 11 + j * 3.6, v + 2.4, 1.8, 1.8, C, 3, { e: 1.2, blink: q > 0.35 ? (t) => (h2(Math.floor(t * (2 + 5 * k) + j * 3), i * 9 + j, 4) > 0.42 ? 1 : 0.12) : undefined }); } });
    if (T.on) T.lamp(0, 110, -22, 'crt', 0.24, 1.6);
    if (o.open || st === 'burnt') { T.side({ x: -w / 2, y: 4, z: -60, w: 60, h: 192 }, (p) => { p.fill(0, 0, 60, 192, 'IRON', 2.6, { chip: 0.5 }); p.glass(8, 16, 44, 160, { t: 1.2 }); }); T.card({ x: 6, y: 0, z: -4, w: 64, h: 120 }, (p) => { for (const [a, b, R, e] of [[14, 96, 'NAVY', 40], [26, 112, 'OXBLOOD', 56], [34, 74, 'TARP', 22]]) { const u = Number(a), v = Number(b), P = [[u, v], [u + 7, v - 24], [u + 2, 20], [u + 9, 3], [Number(e) + 8, 1]]; p.curve(P, 1.6, R, 3.6); } }); }
    T.card({ x: 8, y: 202, z: 20, w: 46, h: 14 }, (p) => { p.r(4, 0, 30, 4, 'IRON', 2); p.cyl(6, 2, 34, 6, 'NAVY', 2.6, { axis: 'h', chip: 0 }); p.cyl(0, 7, 40, 5, 'IRON', 3, { axis: 'h', chip: 0 }); });
  }, { deep: 90, ramps: ['CRT', 'RED', 'GLOW', 'TAB_GLOW'] }),
  // the tall cabinet of an old computer: two reels that start and stop. state: run | stop | spill (tape on the floor)
  tape_mainframe: thing([84, 190], (T, o) => {
    const st = o.state ?? 'run', w = 80, R = o.color ?? T.pick(['TILE', 'CREAM', 'TILE']); if (st !== 'run') T.on = T.on && st === 'run';
    const c = T.block({ w, h: 186, d: 74, side: [R, 2.4, 1], top: [R, 3.8, 0] }, (p) => {
      p.fill(0, 0, w, 186, R, 3.4, { chip: 0.6, dirt: 0.9 }); p.fill(4, 70, w - 8, 94, 'IRON', 2, { chip: 0 }); p.fill(6, 72, w - 12, 90, 'NAVY', 1.6, { chip: 0, bevel: 0.6 });
      for (const [u, v] of [[24, 140], [56, 140]]) { p.disc(u, v, 14, 'IRON', 2.4, { rim: 4, rimR: 'STEEL' }); p.disc(u, v, 11, 'SEPIA', 2); p.disc(u, v, 4.4, 'STEEL', 4, { rim: 2 }); }
      p.tube(12, 132, 18, 104, 0.8, 'SEPIA', 4); p.tube(68, 132, 62, 104, 0.8, 'SEPIA', 4); p.fill(26, 92, 28, 14, 'STEEL', 3.4, { chip: 0 }); p.r(32, 96, 16, 6, 'IRON', 1.6); p.fill(16, 74, 8, 36, 'IRON', 2.6, { chip: 0 }); p.fill(56, 74, 8, 36, 'IRON', 2.6, { chip: 0 });
      p.fill(4, 168, w - 8, 13, 'IRON', 2.6, { chip: 0 }); p.text(8, 178, 'T-' + (1 + T.seed % 9), 'PAPER', 3); for (let v = 10; v < 60; v += 4) p.r(10, v, w - 20, 1.4, R, v < 20 ? 1.6 : 2.2); p.r(w - 12, 62, 6, 3, 'STEEL', 5); p.r(7, 63, 20, 3, 'PAPER', 2.8);
    });
    if (st === 'run') {
      for (let i = 0; i < 5; i++) T.lit(c, 36 + i * 7, 172, 3.6, 3.6, i === 4 ? 'RED' : 'GLOW', 3, { e: 1, blink: i < 4 ? (t) => (h2(Math.floor(t * 4), i, T.seed) > 0.5 ? 1 : 0.15) : undefined });
      T.act(c, (rect, t) => { const k = Math.floor(t / 1.7), f = t / 1.7 - k, run = h1(k + T.seed) > 0.3, a = (k * 2.1 + (run ? f * 4.6 : 0)) * (h1(k + 90) > 0.5 ? 1 : -1), q = Math.round(a * 4) / 4; reelAt(rect, 24, 140, 12, q); reelAt(rect, 56, 140, 12, q * 0.86 + 1); rect(36, 98, 8, 2, run ? 'RED' : 'IRON', 2, run ? 0.9 : 0); });
      T.lamp(0, 174, -12, 'lamp', 0.2, 1.3);
    }
    if (st === 'spill') { T.card({ x: 6, y: 0, z: -5, w: 70, h: 132 }, (p) => { const P = [[22, 130], [30, 90], [18, 60], [28, 30], [14, 10], [34, 2], [52, 7], [44, 14], [60, 3], [68, 1]]; p.curve(P, 1, 'SEPIA', 4); }); T.floor(16, -26, 90, 24, (p) => { for (let i = 0; i < 12; i++) p.tube(6 + 76 * p.rnd(), 3 + 17 * p.rnd(), 6 + 76 * p.rnd(), 3 + 17 * p.rnd(), 1, 'SEPIA', 3 + (i & 1)); }); }
  }, { deep: 76, ramps: ['RED', 'GLOW', 'STEEL', 'IRON'] }),
  // the operator's board: cords and jacks. state: on | dead · a headset on its hook
  switchboard: thing([124, 156], (T, o) => {
    const st = o.state ?? 'on', w = 118; if (st !== 'on') T.on = false;
    T.block({ z: 16, w, h: 152, d: 44, side: ['TIMBER', 2.2, 1], top: ['TIMBER', 3.6, 0] }, (p) => p.wood(0, 0, w, 152, 2.6, { dir: 'v', p: 16 }));
    const c = T.card({ y: 82, z: 14, w: w - 10, h: 64 }, (p) => { p.fill(0, 0, p.w, 64, 'IRON', 2, { chip: 0.3 }); for (let v = 8; v < 58; v += 7) { if (v > 29 && v < 36) { p.r(4, v, p.w - 8, 3, 'PAPER', 2.4); continue; } for (let u = 6; u < p.w - 6; u += 6) { p.r(u, v, 3.2, 3.2, 'BRONZE', 3.4); p.r(u + 1, v, 1.4, 1.4, 'INK', 0); } } });
    T.block({ y: 70, z: -14, w, h: 8, d: 32, side: ['TIMBER', 2.6], top: ['IRON', 2.6, 0] }, (p) => p.wood(0, 0, w, 8, 3.6));
    T.card({ y: 78, z: -6, w: w - 12, h: 76 }, (p) => {
      for (let i = 0; i < 9; i++) { const u = 8 + i * 11; p.cyl(u, 0, 3, 6, i % 4 === 2 ? 'OXBLOOD' : 'BRONZE', 3.6, { chip: 0 }); }
      // the cords that are in: each from its plug up to a jack, sagging
      for (const [a, b, v, R] of [[1, 5.2, 46, 'OXBLOOD'], [3, 1.4, 30, 'PINE'], [4, 7.3, 58, 'SEPIA'], [6, 8.2, 24, 'OXBLOOD'], [7, 3.1, 52, 'SEPIA']]) { const u0 = 9.5 + Number(a) * 11, u1 = Number(b) * 11 + 6, h = Number(v); let x = u0, y = 6; for (let i = 1; i <= 8; i++) { const q = i / 8, X = u0 + (u1 - u0) * q + Math.sin(q * 3.14) * 5, Y = 6 + (h - 6) * q - Math.sin(q * 3.14) * 7; p.tube(x, y, X, Y, 1.5, R, 3.6); x = X; y = Y; } p.r(u1 - 1.6, h, 3.4, 4, 'BRONZE', 4.6); }
    });
    T.card({ z: -14, w, h: 70 }, (p) => { p.wood(0, 0, 7, 70, 3, { dir: 'v' }); p.wood(w - 7, 0, 7, 70, 2.8, { dir: 'v' }); });
    T.card({ x: w / 2 + 3, y: 96, z: 4, w: 14, h: 34 }, (p) => { p.tube(4, 30, 10, 30, 1.6, 'IRON', 3); p.tube(4, 30, 2, 16, 1.6, 'IRON', 3); p.disc(4, 14, 3.6, 'IRON', 2, { rim: 4 }); p.tube(4, 10, 9, 0, 1, 'SEPIA', 3); });
    for (let i = 0; i < 8; i++) { const k = h1(i * 3 + T.seed); if (k > 0.4) T.lit(c, 7 + Math.floor(k * 15) * 6, 8 + 7 * (i % 7 === 3 ? 4 : i % 7), 2, 2, k > 0.8 ? 'RED' : 'GLOW', 3, { e: 1.3, blink: k > 0.7 ? (t) => ((t + k * 5) % 1.4 < 0.7 ? 1 : 0.1) : undefined }); } if (T.on) T.lamp(0, 110, -12, 'lamp', 0.25, 1.6);
  }, { deep: 60, seat: [0, 48], ramps: ['RED', 'GLOW'] }),
  // ======================================================================== office, records, interview
  // drawers: 3 | 4 | 5 · state: shut | open (which: a drawer, 0 = top) | sealed (tape and a seal) | dented | tipped
  filing_cabinet: thing([52, 136], (T, o) => {
    const n = o.drawers ?? T.pick([4, 4, 3, 5]), st = o.state ?? T.pick(['shut', 'shut', 'open', 'dented']), R = o.color ?? T.pick(['GREEN', 'STEEL', 'CREAM', 'SEPIA']), h = n * 31 + 8, which = o.which ?? 1 + (T.seed % Math.max(1, n - 1));
    const front = (/** @type {Pen} */ p, /** @type {number} */ i, /** @type {number} */ v) => { p.fill(2, v, 43, 29, R, 3.3, { chip: 0.9, vary: 0.5, dirt: i === n - 1 ? 1 : 0 }); p.r(14, v + 18, 17, 6, 'STEEL', 3.6); p.r(15.4, v + 19, 14, 4, 'PAPER', h2(i, 2, T.seed) > 0.25 ? 2.8 : 1); p.r(16, v + 9, 13, 2.6, 'STEEL', 5); p.r(16, v + 6.6, 13, 2, R, 1.2); if (h2(i, 4, T.seed) > 0.8) p.r(32, v + 12, 8, 7, 'TARP', 4); };
    if (st === 'tipped') { T.caster(0, 20, 4, 120, 50); T.block({ w: h, h: 47, d: 62, side: [R, 2.4], top: [R, 3.4] }, (p) => { p.fill(0, 0, h, 47, R, 2.6, { chip: 1, dirt: 0.4 }); for (let i = 0; i < n; i++) { const u = 4 + i * 31; if (i === 1) { p.fill(u, 2, 29, 43, 'INK', 1, { chip: 0, bevel: 0 }); for (let j = 0; j < 4; j++) p.poly([[u + 3 + j * 5, 2], [u + 9 + j * 5, 2], [u + 5 + j * 6, 20 + 9 * p.rnd()], [u + 2 + j * 6, 17]], j & 1 ? 'PAPER' : 'SAND', 2.8); continue; } p.fill(u, 2, 29, 43, R, 3.3, { chip: 0.9 }); p.r(u + 9, 16, 2.6, 13, 'STEEL', 5); p.r(u + 11, 16, 1.6, 13, R, 1.2); p.r(u + 18, 15, 6, 15, 'STEEL', 3.6); p.r(u + 19, 16, 4, 13, 'PAPER', 2.6); } });
      T.block({ x: -h / 2 + 50, y: 1, z: -34, w: 29, h: 40, d: 34, side: [R, 2], top: [R, 3] }, (p) => { p.fill(0, 0, 29, 40, R, 3.4, { chip: 1 }); p.r(9, 13, 2.6, 13, 'STEEL', 5); p.r(18, 12, 6, 15, 'PAPER', 2.6); });
      T.card({ x: 34, z: -4, w: 76, h: 16 }, (p) => { for (let i = 0; i < 7; i++) p.poly([[4 + i * 9, 0], [24 + i * 7, 0], [20 + i * 8, 4 + 7 * p.rnd()], [6 + i * 8, 3 + 5 * p.rnd()]], i % 3 ? 'SAND' : 'PAPER', 3 + (i % 2)); }); papers(T, 20, -24, 150, 26, 18); return; }
    const c = T.block({ w: 47, h, d: 62, side: [R, 2.3, 1], top: [R, 3.8, 0] }, (p) => {
      p.fill(0, 0, 47, h, R, 2.6, { chip: 0.6 }); p.r(0, 0, 47, 3, 'INK', 1);
      for (let i = 0; i < n; i++) { const v = h - 4 - (i + 1) * 31 + 1; if (st === 'open' && i === which) { p.fill(2, v, 43, 29, 'INK', 0.5, { chip: 0, bevel: 0 }); continue; } front(p, i, v); }
      p.disc(42, h - 5, 1.4, 'STEEL', 5);
      if (st === 'dented') { const v = h - 4 - 2 * 31; p.poly([[10, v + 2], [30, v + 6], [38, v + 20], [20, v + 26], [8, v + 14]], R, 2.2); p.tube(12, v + 5, 30, v + 22, 1.6, R, 4.6); }
      if (st === 'sealed') { const v = h - 4 - 31 * 1.5; p.fill(0, v, 47, 5, 'PAPER', 2.8, { chip: 0 }); p.r(4, v + 2, 8, 1.4, 'OXBLOOD', 3); p.r(36, v + 2, 8, 1.4, 'OXBLOOD', 3); p.disc(24, v + 2, 5, 'OXBLOOD', 4, { rim: 2 }); }
    });
    if (st === 'open') {
      const v = h - 4 - (which + 1) * 31 + 1, D = 46;
      T.block({ y: v + 2, z: -D, w: 41, h: 20, d: D, side: [R, 2], top: (/** @type {Pen} */ p) => { p.fill(0, 0, p.w, p.h, 'INK', 1, { chip: 0 }); for (let y = 2; y < p.h - 3; y += 3.4) p.r(3, y, p.w - 6, 2, p.rnd() > 0.2 ? 'SAND' : p.rnd() > 0.5 ? 'OXBLOOD' : 'PAPER', 2.4 + 1.4 * p.rnd()); } }, () => {});
      T.card({ y: v + 20, z: -D + 12, w: 38, h: 16 }, (p) => { for (let i = 0; i < 4; i++) p.fill(1 + 5 * p.rnd(), i * 1.6, 30, 7 + 5 * p.rnd(), i === 2 ? 'PAPER' : 'SAND', 2.8 + i * 0.3, { chip: 0 }); p.r(8, 12, 8, 2.4, 'PAPER', 3.4); });
      T.card({ y: v, z: -D - 1, w: 47, h: 30, shadow: true }, (p) => { const q = h - 4 - 31; void q; front(p, which, 0); });
    }
    clutter(T, -18, 18, h, 12, 1 + (T.seed % 3 === 0 ? 1 : 0), ['folders', 'box', 'plant', 'books', 'lamp', 'mug']); void c;
  }, { deep: 64 }),
  // a wall of small drawers. one is out: open: true | index
  card_catalog: thing([128, 148], (T, o) => {
    const cols = 6, rows = 7, w = cols * 20 + 6, open = o.open === false ? -1 : o.open === undefined || o.open === true ? 8 + (T.seed % 20) : o.open;
    T.block({ w, h: 28, d: 44, side: ['TIMBER', 2], top: ['TIMBER', 3] }, (p) => { p.fill(0, 0, w, 28, 'INK', 1, { chip: 0, bevel: 0 }); for (const u of [0, w / 2 - 3, w - 6]) p.wood(u, 0, 6, 28, 3, { dir: 'v' }); });
    T.block({ y: 28, w, h: rows * 15 + 6, d: 44, side: ['TIMBER', 2.4, 0], top: ['TIMBER', 3.8, 0] }, (p) => { p.wood(0, 0, w, p.h, 2.4); for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) { const u = 4 + c * 20, v = 3 + r * 15, i = r * cols + c; if (i === open) { p.fill(u, v, 18, 13, 'INK', 0, { chip: 0, bevel: 0 }); continue; } p.fill(u, v, 18, 13, 'TIMBER', 3.3 + (h2(i, 1, T.seed) - 0.5), { chip: 0.3, under: 'SEPIA' }); p.r(u + 5, v + 6.6, 8, 4, 'PAPER', h2(i, 2, T.seed) > 0.12 ? 2.6 : 1); p.r(u + 7, v + 2, 4, 3, 'BRONZE', 4); } });
    if (open >= 0) { const x = -w / 2 + 13 + (open % cols) * 20, y = 31 + Math.floor(open / cols) * 15; T.caster(x, y, -34, 17, 34); T.block({ x, y: y - 1, z: -34, w: 18, h: 13, d: 34, side: ['TIMBER', 2.4], top: ['PAPER', 2.8] }, (p) => { p.fill(0, 0, 18, 13, 'TIMBER', 4.4, { chip: 0 }); p.r(5, 6, 8, 4, 'PAPER', 2.8); p.r(7, 2, 4, 3, 'BRONZE', 4); }); T.card({ x: x + 2, y: y + 11, z: -24, w: 13, h: 11 }, (p) => { p.poly([[0, 0], [11, 0], [12, 9], [1, 10]], 'PAPER', 3); p.r(3, 5, 6, 1.4, 'IRON', 2); }); }
    clutter(T, -w * 0.4, w * 0.42, 28 + rows * 15 + 6, 8, 2, ['lamp', 'books', 'box', 'spike', 'folders', 'plant']);
  }, { deep: 46 }),
  // steel shelves of boxes and ledgers. state: full | gap | collapsed (one shelf has gone) · kind of load: boxes | ledgers | mixed
  archive_shelf: thing([128, 214], (T, o) => {
    const st = o.state ?? T.pick(['full', 'gap', 'full']), load = o.load ?? 'mixed', w = 122, lv = [8, 50, 92, 134, 176], bad = st === 'collapsed' ? 2 : -1;
    T.card({ z: 42, w, h: 212 }, (p) => { p.r(0, 0, 4, 212, 'STEEL', 1.4); p.r(w - 4, 0, 4, 212, 'STEEL', 1.4); p.tube(4, 10, w - 4, 100, 1.4, 'STEEL', 1.4); p.tube(4, 100, w - 4, 10, 1.4, 'STEEL', 1.4); });
    lv.forEach((v, r) => {
      if (r === bad) { T.card({ y: v - 24, z: 6, w: w - 6, h: 30 }, (p) => p.tube(0, 26, w - 8, 3, 3, 'STEEL', 4)); return; }
      T.block({ y: v - 3, z: 1, w: w - 4, h: 3, d: 42, side: ['STEEL', 2], top: ['STEEL', 3, 0], shadow: r % 2 === 0 }, (p) => p.fill(0, 0, w - 4, 3, 'STEEL', 3.8, { chip: 0.8, under: 'RUST' }));
      T.card({ y: v, z: 24, w: w - 10, h: 36 }, (p) => p.fill(0, 0, p.w, 34, 'INK', 1, { chip: 0, bevel: 0 }));
      T.card({ y: v, z: 6, w: w - 10, h: 39 }, (p) => {
        for (let u = 1 + 6 * p.rnd(); u < p.w - 8;) {
          const k = p.rnd(), L = load === 'ledgers' ? 1 : load === 'boxes' ? 0 : r < 2 ? 0.2 : 0.6;
          if (st === 'gap' && r === 3 && u > 34 && u < 62) { u = 64; continue; }
          if (p.rnd() > L) { const bw = 25 + 6 * p.rnd(), bh = 23 + 8 * p.rnd(); if (u + bw > p.w) break; const C = k < 0.55 ? 'SEPIA' : k < 0.8 ? 'SAND' : 'STEEL', t = 2.8 + p.rnd(); p.fill(u, 0, bw, bh, C, t, { chip: 0.4, under: 'IRON', vary: 0.5 }); p.fill(u - 0.6, bh - 6, bw + 1.2, 7, C, t + 0.7, { chip: 0 }); p.r(u + 7, 8, 12, 7, 'PAPER', 2.7); p.r(u + 9, 11, 7, 1, 'IRON', 2); if (k > 0.9) p.r(u, 4, bw, 2, 'OXBLOOD', 3); u += bw + 0.6 + 6 * p.rnd() * p.rnd(); } else {
            const m = 3 + Math.floor(5 * p.rnd()); for (let i = 0; i < m && u < p.w - 6; i++) { const bw = 3.6 + 3 * p.rnd(), bh = 24 + 9 * p.rnd(), C = ['OXBLOOD', 'PINE', 'SEPIA', 'NAVY', 'SEPIA', 'SAND'][Math.floor(p.rnd() * 6)]; p.fill(u, 0, bw, bh, C, 3, { chip: 0, vary: 0.4 }); p.r(u, bh * 0.72, bw, 3, 'PAPER', 2.6); u += bw + 0.2; } if (p.rnd() > 0.5) { p.poly([[u, 0], [u + 5, 0], [u + 13, 24], [u + 8, 26]], 'SEPIA', 3.4); u += 14; }
          }
        }
      });
    });
    T.card({ w, h: 214, shadow: true }, (p) => { for (const u of [0, w - 4]) { p.fill(u, 0, 4, 212, 'STEEL', 3.4, { chip: 1, under: 'RUST' }); for (let v = 12; v < 206; v += 9) p.r(u + 1, v, 1.4, 2.6, 'INK', 1); } if (st !== 'collapsed') { p.r(52, 131, 16, 4, 'PAPER', 2.8); p.r(20, 89, 14, 4, 'PAPER', 2.6); } });
    T.card({ x: -20, y: 178, z: 12, w: 50, h: 30 }, (p) => { p.fill(0, 0, 32, 20, 'SEPIA', 3, { chip: 0 }); p.r(8, 5, 12, 7, 'PAPER', 2.6); });
    if (st === 'gap') T.act(T.card({ x: -2, y: 134, z: 20, w: 30, h: 30 }, () => {}), () => {});
    if (st === 'collapsed') { T.card({ x: 20, z: -2, w: 84, h: 34 }, (p) => { p.poly([[4, 0], [30, 4], [26, 28], [0, 22]], 'SEPIA', 3.4); p.poly([[36, 0], [66, 0], [66, 20], [36, 20]], 'SAND', 3); p.r(42, 7, 12, 7, 'PAPER', 2.8); for (let i = 0; i < 4; i++) p.poly([[62 + i * 3, 0], [78 + i * 2, 0], [76, 3 + i * 2], [64, 4 + i * 2]], i & 1 ? 'PAPER' : 'OXBLOOD', 2.8); }); papers(T, 0, -22, 140, 24, 14); }
  }, { deep: 44 }),
  // state: shut | ajar | open (empty, or what: cash | files | jar)
  office_safe: thing([78, 104], (T, o) => {
    const st = o.state ?? T.pick(['shut', 'shut', 'open']), R = o.color ?? T.pick(['IRON', 'PINE', 'NAVY']), w = 72;
    T.card({ z: -1, w: 70, h: 7 }, (p) => { for (const u of [6, 62]) { p.disc(u, 3, 3, 'IRON', 2.4, { rim: 4 }); } });
    const c = T.block({ y: 5, w, h: 94, d: 62, side: [R, 1.9, 1], top: [R, 3.4, 0] }, (p) => {
      p.fill(0, 0, w, 94, R, 2.6, { chip: 0.8, under: 'STEEL' }); p.fill(4, 4, w - 8, 86, R, 2, { chip: 0 });
      if (st === 'open') { p.fill(8, 8, w - 16, 78, 'INK', 0.7, { chip: 0, bevel: 0 }); for (const v of [30, 56]) p.r(8, v, w - 16, 2, 'STEEL', 2.6); const k = o.what ?? T.pick(['files', 'jar', 'empty']); if (k === 'files') { p.fill(12, 32, 30, 10, 'SAND', 3, { chip: 0 }); p.fill(14, 42, 26, 4, 'OXBLOOD', 3, { chip: 0 }); p.fill(14, 8, 24, 14, 'SEPIA', 3, { chip: 0 }); } if (k === 'jar') { p.cyl(30, 32, 13, 17, 'AQUA', 3.4, { chip: 0 }); p.r(31, 49, 11, 3, 'IRON', 3); p.disc(36.5, 39, 3.6, 'PAPER', 2); } if (k === 'cash') { for (let i = 0; i < 5; i++) p.fill(12 + (i % 3) * 13, 32 + Math.floor(i / 3) * 5, 12, 5, 'PINE', 4, { chip: 0 }); } p.r(44, 58, 9, 12, 'PAPER', 2); } else {
        p.fill(7, 7, w - 14, 80, R, 3, { chip: 0.6, under: 'STEEL', vary: 0.7 }); p.poly([[10, 10], [w - 10, 10], [w - 10, 11], [10, 11]], 'BRONZE', 3); p.poly([[10, 82], [w - 10, 82], [w - 10, 83], [10, 83]], 'BRONZE', 4);
        p.disc(30, 54, 8, 'STEEL', 3.4, { rim: 2 }); p.disc(30, 54, 5, 'IRON', 2.4, { rim: 4 }); for (let i = 0; i < 8; i++) p.r(30 + Math.cos(i * 0.785) * 7 - 0.5, 54 + Math.sin(i * 0.785) * 7 - 0.5, 1.4, 1.4, 'PAPER', 3);
        for (let i = 0; i < 3; i++) { const a = i * 2.094 + 0.5; p.tube(46, 42, 46 + Math.cos(a) * 9, 42 + Math.sin(a) * 9, 2, 'STEEL', 5); } p.disc(46, 42, 3, 'STEEL', 4); p.r(20, 72, 28, 6, 'BRONZE', 3.6); for (const v of [16, 70]) p.r(3, v, 5, 11, 'STEEL', 3.4);
      }
    });
    void c;
    if (st === 'open') T.side({ x: -w / 2, y: 9, z: -58, w: 58, h: 84 }, (p) => { p.fill(0, 0, 58, 84, R, 2.6, { chip: 0.6, under: 'STEEL' }); p.fill(6, 6, 46, 72, 'STEEL', 2.8, { chip: 0 }); for (const v of [18, 42, 66]) p.r(0, v, 6, 5, 'STEEL', 5); });
    clutter(T, -22, 24, 99, 12, 1 + (T.seed & 1), ['box', 'lamp', 'books', 'folders', 'mug']);
  }, { deep: 64 }),
  // a clerk's steel desk. state: work | clear | ransacked · chair: in | out | over (tipped) | none
  office_desk: thing([164, 128], (T, o) => {
    const st = o.state ?? 'work', R = o.color ?? T.pick(['GREEN', 'STEEL', 'CREAM']), w = 156, ch = o.chair ?? 'out', wild = st === 'ransacked';
    if (ch !== 'none' && ch !== 'over') T.card({ x: ch === 'in' ? 6 : 24, z: 62, w: 52, h: 96 }, (p) => { p.fill(4, 50, 42, 42, 'OXBLOOD', 2.4, { chip: 0, vary: 0.8 }); p.r(8, 88, 34, 2, 'OXBLOOD', 4); p.cyl(22, 12, 5, 40, 'IRON', 2); p.fill(2, 42, 46, 8, 'OXBLOOD', 2, { chip: 0 }); });
    T.caster(0, 40, 4, w, 64);
    T.card({ z: 62, w, h: 72 }, (p) => p.fill(2, 20, w - 4, 52, R, 1.8, { chip: 0 }));
    const ped = (/** @type {number} */ x, /** @type {boolean} */ lock) => T.block({ x, y: 0, z: 2, w: 42, h: 70, d: 60, side: [R, 2, 1], top: [R, 3] }, (p) => { p.fill(0, 0, 42, 70, R, 2.6, { chip: 0.6, dirt: 0.6 }); p.r(0, 0, 42, 4, 'INK', 1); const H = lock ? [22, 22, 18] : [42, 20]; let v = 5; H.forEach((h, i) => { const out = wild && i === H.length - 1; p.fill(2, v, 38, h - 1.4, out ? 'INK' : R, out ? 0.6 : 3.4, { chip: out ? 0 : 0.8 }); if (!out) { p.r(14, v + h * 0.55, 14, 2.4, 'STEEL', 5); p.r(14, v + h * 0.55 - 2, 14, 1.4, R, 1.4); } v += h; }); });
    ped(-w / 2 + 22, true); ped(w / 2 - 22, false);
    T.block({ y: 70, w, h: 5, d: 66, side: ['STEEL', 2.6], top: (/** @type {Pen} */ p) => { p.fill(0, 0, p.w, p.h, R === 'GREEN' ? 'PINE' : 'TILE', R === 'GREEN' ? 3 : 2.8, { chip: 0, vary: 0.5 }); p.fill(44, 8, 60, 30, 'GREEN', 2, { chip: 0 }); } }, (p) => p.fill(0, 0, w, 5, 'STEEL', 4, { chip: 0.6 }));
    if (st === 'clear') return;
    if (wild) { T.card({ x: -w / 2 + 22, y: 46, z: -26, w: 40, h: 21 }, (p) => p.fill(0, 0, 38, 20, R, 3.4, { chip: 1 })); T.block({ x: -w / 2 + 22, y: 48, z: -24, w: 36, h: 14, d: 26, side: [R, 2], top: ['SAND', 3] }, () => {}); papers(T, 10, -24, 200, 34, 26); T.card({ x: 10, y: 75, z: 14, w: 90, h: 24 }, (p) => { p.poly([[4, 0], [30, 2], [26, 7], [2, 5]], 'PAPER', 3); p.poly([[40, 0], [62, 0], [70, 12], [46, 14]], 'SAND', 3); phone(p, 62, 0, 'IRON', true); }); T.card({ x: 64, y: 30, z: -2, w: 30, h: 48 }, (p) => p.curve([[4, 46], [10, 30], [6, 16], [14, 4], [20, 8]], 1, 'IRON', 2)); } else {
      T.card({ x: -14, y: 75, z: 8, w: 70, h: 10 }, (p) => { p.poly([[2, 0], [34, 0], [37, 3], [7, 3.4]], 'PAPER', 3); p.lines(8, 0, 22, 3, 'IRON', 2.6, 2); p.tube(40, 1, 52, 2.4, 1, 'OXBLOOD', 4); });
      clutter(T, -66, -34, 75, 14, 1, ['folders', 'books', 'spike']); clutter(T, 30, 66, 75, 16, 2, ['phone', 'mug', 'pens', 'ashtray', 'photo', 'lunch', 'plant'].filter((q) => q !== 'photo'));
      if (o.lamp !== false) { const l = T.card({ x: -40, y: 75, z: 30, w: 46, h: 48 }, (p) => { p.r(6, 0, 16, 2.6, 'BRONZE', 3); p.cyl(12, 2, 3, 26, 'BRONZE', 4, { chip: 0 }); p.poly([[0, 26], [44, 26], [40, 34], [36, 38], [8, 38], [4, 34]], 'PINE', 3.8, (u, v) => (v > 35 ? 1.2 : 0)); }); if (T.on) { T.lit(l, 9, 24, 26, 2, 'GLOW', 3, { e: 1.2 }); T.lamp(-40, 92, 6, 'lamp', 1, 2); } }
    }
    if (ch === 'over') T.card({ x: 50, z: -16, w: 92, h: 52, shadow: true }, (p) => { p.poly([[2, 2], [44, 2], [46, 11], [6, 13]], 'OXBLOOD', 3.6, (u, v) => (v > 9 ? 1 : 0)); p.poly([[40, 2], [50, 2], [52, 42], [44, 44]], 'OXBLOOD', 2.8, (u) => (u > 47 ? -1 : 0)); p.tube(50, 21, 70, 23, 5, 'IRON', 3.6); p.tube(70, 23, 78, 44, 4.4, 'STEEL', 3.4); p.tube(70, 23, 80, 5, 4.4, 'STEEL', 2.8); p.tube(70, 23, 88, 26, 4, 'STEEL', 4); for (const [u, v] of [[79, 46], [81, 4], [88, 26]]) p.disc(u, v, 3.6, 'IRON', 1.6, { rim: 3 }); });
  }, { deep: 70, seat: [24, 48], ramps: ['GLOW'] }),
  // a small table with a machine on it, a sheet in the roller. state: typing (keys move, nobody there) | idle | cleared · text: two words on the sheet
  typing_table: thing([98, 124], (T, o) => {
    const st = o.state ?? 'idle', M = o.color ?? T.pick(['IRON', 'PINE', 'STEEL']);
    T.block({ y: 64, w: 92, h: 5, d: 52, side: ['TIMBER', 2.4], top: (/** @type {Pen} */ p) => p.wood(0, 0, p.w, p.h, 3.8, { p: 18 }) }, (p) => p.wood(0, 0, 92, 5, 3.6));
    T.card({ z: 48, w: 92, h: 66 }, (p) => { p.r(3, 0, 4, 66, 'TIMBER', 1.6); p.r(85, 0, 4, 66, 'TIMBER', 1.6); }); T.card({ w: 92, h: 66 }, (p) => { p.wood(0, 0, 5, 66, 3, { dir: 'v' }); p.wood(87, 0, 5, 66, 3, { dir: 'v' }); p.wood(5, 54, 82, 11, 2.8); });
    T.card({ x: 2, y: 84, z: 26, w: 30, h: 32 }, (p) => { p.fill(0, 0, 26, 30, 'PAPER', 3, { chip: 0, vary: 0.2 }); p.lines(3, 12, 19, 15, 'IRON', 2.2, 2); p.poly([[26, 30], [26, 24], [20, 30]], 'PAPER', 2); });
    const c = T.card({ x: 0, y: 69, z: 12, w: 50, h: 24 }, (p) => {
      p.poly([[2, 0], [46, 0], [44, 6], [40, 14], [8, 14], [4, 6]], M, 2.8, (u, v) => (v > 11 ? 1 : v < 2 ? -1 : 0)); p.cyl(1, 14, 46, 5, 'IRON', 3, { axis: 'h', chip: 0 }); p.disc(1.6, 16, 2.6, 'STEEL', 4); p.disc(47, 16, 2.6, 'STEEL', 4); p.tube(1, 18, -2, 22, 1.4, 'STEEL', 5); p.r(12, 13, 24, 2, 'BRONZE', 3);
      for (let r = 0; r < 3; r++) for (let i = 0; i < 9 - r; i++) p.r(7 + r * 1.6 + i * 3.9, 2 + r * 3, 2.4, 1.8, 'PAPER', 3 - r * 0.4); p.r(17, 0, 15, 1.4, 'IRON', 4);
    });
    if (st === 'typing') T.act(c, (rect, t) => { const k = Math.floor(t * 6.5), go = h1(Math.floor(k / 11) + T.seed) > 0.25; if (go) { const r = Math.floor(3 * h2(k, 1, T.seed)), i = Math.floor((9 - r) * h2(k, 2, T.seed)); rect(7 + r * 1.6 + i * 3.9, 2 + r * 3, 2.4, 1.8, M, 1, 0); rect(23, 14, 2, 5, 'STEEL', 5, 0.3); } });
    if (st === 'cleared') return;
    T.card({ x: -36, y: 69, z: 16, w: 20, h: 12 }, (p) => { for (let i = 0; i < 4; i++) p.fill(1 + 2 * p.rnd(), i * 2, 16, 2.4, 'PAPER', 2.4 + (i & 1) * 0.6, { chip: 0 }); }); clutter(T, 28, 44, 69, 10, 1, ['mug', 'ashtray', 'pens']);
    if (o.balls ?? T.may()) T.floor(6, -16, 90, 20, (p) => { for (const [u, v, r] of [[14, 9, 4], [40, 14, 3.4], [66, 6, 4]]) { p.disc(u, v, r, 'PAPER', 2.6); p.r(u - 1, v, 3, 1.4, 'PAPER', 3.6); } });
  }, { deep: 54, seat: [0, 46], ramps: ['PINE', 'STEEL', 'IRON'] }),
  // the table of an interview: two chairs, a recorder running, an ashtray, a file. state: ready | live (reels turn) | over (a chair down)
  interview_table: thing([196, 104], (T, o) => {
    const st = o.state ?? 'live', w = 124, ch = (/** @type {Pen} */ p, k = 0) => { p.tube(13, 6, 14, 44, 3, 'STEEL', 2); p.tube(31, 6, 31, 44, 3, 'STEEL', 2); p.tube(6, 0, 8, 44, 4.4, 'STEEL', 4); p.tube(38, 0, 36, 44, 4.4, 'STEEL', 3.6); p.fill(4, 42, 37, 7, 'NAVY', 4 - k, { chip: 0 }); p.tube(7, 46, 4, 88, 4.4, 'STEEL', 4.4); p.fill(0, 60, 9, 28, 'NAVY', 3.8 - k, { chip: 0 }); };
    T.pen(1, 1, 1); T.card({ x: -78, z: 14, w: 44, h: 90, shadow: true }, (p) => ch(p)); const flip = T.flip;
    if (st === 'over') T.card({ x: 84, z: 4, w: 90, h: 44, turn: false, shadow: true }, (p) => { p.fill(2, 3, 28, 5, 'NAVY', 3, { chip: 0 }); p.tube(28, 5, 50, 9, 2.6, 'STEEL', 4); p.fill(46, 7, 5, 34, 'NAVY', 2.8, { chip: 0 }); p.tube(50, 12, 86, 16, 2.6, 'STEEL', 3.6); p.tube(50, 36, 86, 38, 2.6, 'STEEL', 3); }); else { T.flip = !flip; T.card({ x: 78, z: 18, w: 44, h: 90, shadow: true }, (p) => ch(p, 0.3)); T.flip = flip; }
    T.card({ z: 62, w, h: 72 }, (p) => { p.r(4, 0, 5, 72, 'STEEL', 1.8); p.r(w - 9, 0, 5, 72, 'STEEL', 1.8); });
    T.block({ y: 72, w, h: 4, d: 66, side: ['STEEL', 2.2], top: ['TILE', 3.2, 0] }, (p) => p.fill(0, 0, w, 4, 'STEEL', 4.4, { chip: 0.9 })); T.card({ w, h: 73 }, (p) => { p.fill(0, 0, 5, 72, 'STEEL', 3.4, {}); p.fill(w - 5, 0, 5, 72, 'STEEL', 3, {}); p.r(5, 66, w - 10, 6, 'STEEL', 2); if (o.cuffs ?? true) { p.disc(80, 62, 4, 'STEEL', 5); p.disc(80, 62, 2, 'IRON', 1); p.r(79, 66, 2, 5, 'STEEL', 4); } });
    const r = reelDeck(T, -6, 76, 22, st === 'live' && T.on, o.spin);
    T.card({ x: 34, y: 76, z: 10, w: 36, h: 8 }, (p) => { p.poly([[0, 0], [30, 0], [34, 4], [4, 4]], 'SAND', 3.6); p.poly([[5, 2], [26, 2], [28, 5], [8, 5]], 'PAPER', 3); }); T.card({ x: -42, y: 76, z: 20, w: 14, h: 12 }, (p) => { p.cyl(2, 0, 9, 10, 'PAPER', 3, { chip: 0 }); });
    T.card({ x: 46, y: 76, z: 30, w: 12, h: 9 }, (p) => { p.cyl(0, 0, 11, 3.4, 'AQUA', 4, { axis: 'h', chip: 0 }); p.tube(5, 3, 2, 7, 1, 'PAPER', 3.6); }); const s = T.card({ x: 41, y: 82, z: 30, w: 6, h: 30 }, () => {});
    if (st === 'live') T.act(s, (rect, t) => { for (let i = 0; i < 7; i++) { const q = (t * 0.28 + i / 7) % 1; rect(2 + Math.sin(q * 9 + t) * (0.6 + q * 2), q * 28, 1.4, 2.4, 'CLOTH', 3.4 - q * 2, 0.1); } }); void r;
  }, { deep: 68, seat: [-76, 48], ramps: ['STEEL', 'CRT', 'RED', 'CLOTH', 'IRON'] }),
  // the recorder alone, for a desk or a crate (give up: cm). state: run | stop | open
  reel_recorder: thing([46, 42], (T, o) => { reelDeck(T, 0, 0, 2, (o.state ?? 'run') === 'run' && T.on, o.spin); }, { deep: 34, ramps: ['CRT', 'RED', 'STEEL', 'IRON'] }),
  // a film projector on its stand; the beam goes to the right. state: run | off | burnt
  film_projector: thing([92, 162], (T, o) => {
    const st = o.state ?? 'run'; if (st !== 'run') T.on = false;
    T.card({ z: 26, w: 70, h: 96 }, (p) => { p.tube(12, 0, 24, 94, 3, 'IRON', 1.8); p.tube(58, 0, 46, 94, 3, 'IRON', 1.8); });
    T.block({ y: 92, w: 62, h: 4, d: 40, side: ['IRON', 2], top: ['IRON', 3.4, 0] }, (p) => p.fill(0, 0, 62, 4, 'IRON', 3.6)); T.block({ y: 42, z: 4, w: 52, h: 3, d: 30, side: ['IRON', 2], top: ['IRON', 3, 0] }, (p) => p.fill(0, 0, 52, 3, 'IRON', 3.4));
    T.card({ w: 76, h: 94, shadow: true }, (p) => { p.tube(4, 0, 16, 94, 3.6, 'IRON', 3.4); p.tube(72, 0, 58, 94, 3.6, 'IRON', 3); });
    T.card({ y: 45, z: 10, w: 46, h: 28 }, (p) => { for (let i = 0; i < 4; i++) { p.cyl(3 + 3 * (i % 2), i * 5, 30, 4.4, 'STEEL', 3.4, { axis: 'h' }); p.r(12, i * 5 + 1, 9, 2, 'PAPER', 2.8); } });
    const c = T.card({ x: 2, y: 96, z: 8, w: 84, h: 66 }, (p) => {
      p.poly([[16, 4], [54, 4], [56, 26], [50, 33], [20, 33], [14, 24]], 'PINE', 3, (u, v) => (v > 30 ? 1 : v < 7 ? -1 : 0)); p.r(18, 0, 34, 4, 'IRON', 2); for (let i = 0; i < 4; i++) p.r(22, 12 + i * 4, 12, 1.6, 'INK', 1); p.disc(45, 14, 3, 'STEEL', 4); p.cyl(55, 17, 13, 8, 'STEEL', 3.6, { axis: 'h', chip: 0 }); p.cyl(67, 16, 5, 10, 'IRON', 3, { axis: 'h', chip: 0 });
      p.tube(44, 32, 58, 48, 2, 'IRON', 3); p.tube(24, 32, 14, 44, 2, 'IRON', 3); for (const [u, v, r] of [[62, 51, 13], [12, 47, 11]]) { p.disc(u, v, r, 'STEEL', 3, { rim: 4.4 }); p.disc(u, v, r * 0.72, 'SEPIA', 1.6); p.disc(u, v, r * 0.3, 'STEEL', 4); } p.tube(56, 40, 48, 30, 0.8, 'SEPIA', 4); p.tube(16, 37, 26, 30, 0.8, 'SEPIA', 4); if (st === 'burnt') p.soot(36, 28, 20, 20, 0.3);
    });
    if (st === 'run') {
      T.act(c, (rect, t) => { const a = Math.round(t * 2.2 * 4) / 4; reelAt(rect, 62, 51, 12, a); reelAt(rect, 12, 47, 10, a * 1.2); });
      T.lit(c, 71, 17.6, 2.6, 6, 'GLOW', 4, { e: 1.9 }); T.lit(c, 22, 30, 14, 1.4, 'GLOW', 3, { e: 1 }); T.lamp(42, 116, 2, 'lamp', 0.5, 1.6, { flicker: 'tube' });
      // the beam: a thin fan of lit dust, denser at the lens
      if (o.beam !== false) { const b = T.card({ x: 46 + 75, y: 76, z: 9, w: 150, h: 90 }, () => {}); T.act(b, (rect, t) => { for (let i = 0; i < 17; i++) { const u = 20 + 126 * ((h1(i + 3) + t * 0.012 * (h1(i) + 0.4)) % 1), v = 41 + (h1(i * 5 + 1) * 2 - 1) * (2 + u * 0.19) + Math.sin(t * 0.7 + i) * 1.4; rect(u, v, 1.4, 1.4, 'STEEL', 4.4 - u / 90, 0.25 * (1 - u / 160)); } }); }
    }
  }, { deep: 42, ramps: ['GLOW', 'STEEL'] }),
  // a screen on three legs. state: blank | lit | burnt · show: figure | leader | hills
  projection_screen: thing([172, 204], (T, o) => {
    const st = o.state ?? 'lit'; if (st !== 'lit') T.on = false; const show = o.show ?? 'figure';
    T.card({ z: 30, w: 90, h: 60 }, (p) => { p.tube(45, 56, 30, 0, 2.6, 'IRON', 2); });
    T.card({ z: 3, w: 130, h: 204, shadow: true }, (p) => { p.cyl(63, 20, 4, 182, 'IRON', 3); p.tube(65, 52, 20, 1, 2.8, 'IRON', 3.4); p.tube(65, 52, 112, 1, 2.8, 'IRON', 3); });
    const c = T.card({ y: 66, w: 168, h: 132, shadow: true }, (p) => { p.fill(0, 4, 168, 122, 'IRON', 1.4, { chip: 0 }); p.fill(4, 8, 160, 114, 'CLOTH', 4.4, { chip: 0, vary: 0.4 }); p.cyl(-1, 0, 170, 7, 'IRON', 3, { axis: 'h' }); p.cyl(0, 124, 168, 5, 'STEEL', 3.4, { axis: 'h' }); if (st === 'burnt') { p.disc(96, 70, 24, 'SEPIA', 3, { rv: 30 }); p.disc(97, 70, 17, 'INK', 1, { rv: 23 }); } p.poly([[10, 12], [34, 12], [20, 18]], 'CLOTH', 3); });
    if (T.on) {
      T.act(c, (rect, t) => {
        const f = Math.floor(t * 12), j = h1(f) > 0.8 ? 1 : 0, lum = 1 + (h1(Math.floor(t * 6) + 5) - 0.5) * 0.08, R = 'GLOW', d = (/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ w, /** @type {number} */ h, /** @type {number} */ q) => rect(u, v + j, w, h, 'PAPER', q, (0.16 + 0.1 * q) * lum);
        rect(4, 8, 160, 114, 'PAPER', 1.6, 0.42 * lum);
        if (show === 'leader') { const n = 5 - (Math.floor(t) % 5); d(4, 64, 160, 1.6, 0); d(83, 8, 1.6, 113, 0); for (let i = 0; i < 40; i++) { const a = i * 0.157; d(84 + Math.cos(a) * 44 - 1, 65 + Math.sin(a) * 44 - 1, 2.6, 2.6, 0); } const g = GLYPHS[String(n)].replace(' ', ''); for (let y = 0; y < 5; y++) for (let x = 0; x < 3; x++) if ((Number(g[y]) >> (2 - x)) & 1) d(70 + x * 10, 85 - y * 10, 10, 10, 0); } else if (show === 'hills') { d(4, 8, 160, 40, 1); for (let u = 4; u < 164; u += 6) d(u, 48, 6, 12 + 16 * noise(u / 30, 2, T.seed), 1); d(118, 84, 14, 14, 3); } else { d(4, 8, 160, 24, 1); d(20, 32, 44, 58, 1); d(28, 38, 28, 46, 0); const s = Math.floor(t / 2.6) % 4 === 3 ? 1 : 0; d(104 + s * 5, 28, 15, 46, 0); d(107 + s * 5, 74, 9, 11, 0); d(101 + s * 5, 38, 4, 30, 0); d(119 + s * 5, 38, 4, 30, 0); }
        for (let i = 0; i < 3; i++) { const q = h2(f, i, 7); if (q > 0.5) rect(8 + 150 * h2(Math.floor(f / 3), i, 8), 12 + (i === 0 ? 0 : 90 * q), 1, i === 0 ? 104 : 2.6, 'PAPER', i === 0 ? 1 : 0, 0.3); } void R;
      });
      T.lamp(0, 130, -30, 'lamp', 0.7, 3.4, { flicker: 'tube' });
    }
  }, { deep: 34, ramps: ['PAPER', 'GLOW'] }),
  // writing: sums | map | words | tally | wiped | figure · text: up to ~10 letters big
  chalkboard: thing([204, 196], (T, o) => {
    const k = o.writing ?? T.pick(['sums', 'figure', 'tally', 'wiped']), w = 196;
    T.card({ z: 22, w, h: 190 }, (p) => { p.r(8, 0, 4, 60, 'TIMBER', 1.8); p.r(w - 12, 0, 4, 60, 'TIMBER', 1.8); });
    T.card({ w, h: 194, shadow: true }, (p) => {
      for (const u of [2, w - 9]) { p.wood(u, 0, 7, 190, 3.2, { dir: 'v' }); p.disc(u + 3.5, 3, 3.4, 'IRON', 2, { rim: 4 }); } p.wood(8, 20, w - 16, 5, 2.8);
      p.wood(4, 66, w - 8, 122, 3.4); p.fill(9, 71, w - 18, 112, 'PINE', 1.9, { chip: 0, vary: 1, bevel: 0.6 });
      for (let i = 0; i < 5; i++) { const u = 20 + 130 * p.rnd(), v = 80 + 80 * p.rnd(); for (let j = 0; j < 9; j++) p.r(u + j * 4, v + j * 1.5 * (i % 2 ? 1 : -1) + 2 * p.rnd(), 7, 3, 'PINE', 2.7); }        // where a sleeve wiped it
      const C = (/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ W, /** @type {number} */ h, t = 3.4) => p.r(u, v, W, h, 'PAPER', t), q = (/** @type {number} */ a, /** @type {number} */ b, /** @type {number} */ c, /** @type {number} */ d, t = 3) => p.tube(a, b, c, d, 0.8, 'PAPER', t);
      if (o.text) p.text(22, 168, String(o.text), 'PAPER', 3.4);
      if (k === 'sums') {
        const A = 10 + Math.floor(80 * p.rnd()), B = 10 + Math.floor(80 * p.rnd()), D = 2 + Math.floor(7 * p.rnd()), say = [`${A} X ${D}`, `${A * D}`, `-${B}`, `${A * D - B}`], top = o.text ? 146 : 172; let low = 0;
        say.forEach((q0, i) => { const v = top - i * 20 - 2 * p.rnd(), u = Math.max(14, 82 - q0.length * 4 / p.k + 3 * p.rnd()); if (v < 84) return; if (i === 3) q(40, v + 4, 86, v + 5.4); p.text(u, v, q0, 'PAPER', i === 2 ? 2.6 : 3.2); low = v; }); p.text(112, 89, 'T-' + (4 + D) + ' HRS', 'PAPER', 2.6);
        q(52, low - 15, 86, low - 14); q(57, low - 18.5, 82, low - 18);                                                           // the answer, underlined twice
        p.disc(150, 120, 20, 'PAPER', 2.6, { rim: 2.6 }); p.disc(150, 120, 18.4, 'PINE', 2); q(150, 120, 164, 132); q(132, 96, 172, 104); } else if (k === 'figure') { p.disc(100, 156, 11, 'PAPER', 3); p.disc(100, 156, 9, 'PINE', 2); q(100, 145, 100, 108); q(100, 138, 78, 118); q(100, 138, 124, 116); q(100, 108, 86, 78); q(100, 108, 116, 78); q(78, 118, 66, 88); q(124, 116, 136, 84); C(140, 140, 22, 1.4); C(140, 133, 15, 1.4); q(112, 152, 138, 141); C(26, 126, 20, 1.4); q(48, 126, 74, 120); C(26, 119, 13, 1.4); } else if (k === 'tally') for (let r = 0; r < 4; r++) for (let i = 0; i < (r === 3 ? 3 : 7); i++) { const u = 18 + i * 24, v = 156 - r * 22; for (let j = 0; j < 4; j++) { const e = 2 * p.rnd(); C(u + j * 4, v - e, 1.4, 13); } if (!(r === 3 && i === 2)) q(u - 2, v + 1, u + 15, v + 11); } else if (k === 'map') { q(20, 90, 70, 110); q(70, 110, 96, 160); q(70, 110, 130, 96); q(130, 96, 176, 130); q(130, 96, 140, 76); C(66, 106, 8, 8); C(126, 92, 8, 8); q(108, 130, 120, 142, 4); q(120, 130, 108, 142, 4); C(150, 150, 24, 1.4); C(150, 144, 16, 1.4); }
      p.wood(6, 62, w - 12, 5, 4); C(40, 67, 6, 2); C(52, 67, 3, 2); p.fill(120, 67, 15, 5, 'SEPIA', 3, { chip: 0 }); p.r(120, 67, 15, 1.6, 'PAPER', 2);
    });
  }, { deep: 26 }),
  // on the wall. area: island | coast | valley | world · pins and threads · torn
  wall_map: thing([172, 122], (T, o) => {
    const w = o.w ?? 168, h = o.h ?? 116, a = o.area ?? T.pick(['coast', 'island', 'valley']), sd = T.seed + 31;
    const c = T.card({ w, h, shadow: true }, (p) => {
      const W = p.W, H = p.H, land = ramp('SAND'), sea = ramp('TILE');
      const e = (/** @type {number} */ x, /** @type {number} */ y) => { const u = x / W, v = y / H, n = noise(u * 4, v * 3, sd) * 0.6 + noise(u * 11, v * 8, sd + 1) * 0.3 + noise(u * 26, v * 18, sd + 2) * 0.1; return a === 'island' ? n + 0.34 - 1.5 * Math.hypot(u - 0.46, (v - 0.52) * 0.8) : a === 'valley' ? n + 0.2 : n + (v - 0.45) * 0.9 - (u - 0.5) * 0.3; };
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const q = e(x, y), on = q > 0.36, m = Math.floor(q * 9); let t = on ? 3.6 + (m % 2) * 0.5 + (q > 0.72 ? -0.9 : 0) : 3.4; if (on && e(x, y - 1) <= 0.36 || on && e(x - 1, y) <= 0.36) t = 1.6; if (!on && e(x + 1, y + 1) > 0.36) t = 4.6; if (x % Math.max(6, Math.round(W / 7)) === 0 || y % Math.max(6, Math.round(H / 5)) === 0) t -= 0.6; if (x === Math.round(W / 2) || x === Math.round(W / 4)) t -= 0.5; if (y === 0 || x === 0) t += 0.8; if (y === H - 1 || x === W - 1) t -= 1.4; p.put(x, y, on ? land : sea, t); }
      p.curve([[w * 0.1, h * 0.3], [w * 0.3, h * 0.42], [w * 0.46, h * 0.34], [w * 0.7, h * 0.5], [w * 0.9, h * 0.44]], 1, 'OXBLOOD', 2); p.r(5, 5, 32, 17, 'PAPER', 2.6); p.r(8, 16, 20, 2, 'IRON', 2); p.r(8, 11, 24, 1, 'IRON', 2.6); p.r(8, 8, 14, 1, 'IRON', 2.6);
      const P = [[0.3, 0.44], [0.46, 0.35], [0.62, 0.62], [0.72, 0.5], [0.4, 0.66]].map(([u, v], i) => [w * (u + 0.05 * h2(i, 1, sd)), h * (v + 0.06 * h2(i, 2, sd))]);
      if (o.threads ?? true) for (let i = 1; i < P.length; i++) p.tube(P[i - 1][0], P[i - 1][1], P[i][0], P[i][1], 0.7, 'RED', 1.6); for (const [u, v] of P) { p.r(u - 1.6, v - 1.6, 3.6, 3.6, 'RED', 2.4); p.r(u - 1.6, v + 1, 1.6, 1.6, 'RED', 3); } p.r(P[2][0] + 5, P[2][1] - 8, 12, 14, 'PAPER', 2.8); p.r(P[2][0] + 7, P[2][1] - 2, 8, 6, 'IRON', 2);
      if (o.torn) { p.hole(w - 34, 0, 34, 22); p.hole(w - 24, 20, 24, 14); p.poly([[w - 40, 0], [w - 30, 0], [w - 34, 20], [w - 22, 34], [w - 30, 36]], 'PAPER', 3); }
      for (const [u, v] of [[2, h - 4], [w - 5, h - 4]]) p.r(u, v, 3, 3, 'BRONZE', 4);
    }); void c;
  }, { deep: 4, up: 96 }),
  // cork with papers pinned at odd heights. topic: duty | missing | case (photographs and thread) | bare (only marks)
  pin_board: thing([150, 104], (T, o) => {
    const w = o.w ?? 146, h = 98, k = o.topic ?? T.pick(['duty', 'case', 'missing']);
    T.block({ w, h, d: 4, side: ['TIMBER', 2.4], top: ['TIMBER', 3.6, 0] }, (p) => {
      p.wood(0, 0, w, h, 3.2); p.fill(5, 5, w - 10, h - 10, 'SEPIA', 3.4, { chip: 0, vary: 0.9, weave: true }); for (let i = 0; i < 20; i++) p.r(8 + (w - 20) * p.rnd(), 8 + (h - 18) * p.rnd(), 1.4, 1.4, 'SEPIA', 1.6);
      const at = []; let u = 8, row = 0;
      while (row < 2) { const g = p.rnd(), pw = 15 + 15 * p.rnd(), ph = 17 + 17 * p.rnd(), v = row ? 9 + 8 * p.rnd() : h - 12 - ph - 9 * p.rnd(); if (u + pw > w - 8) { u = 10 + 8 * p.rnd(); row++; continue; }
        if (k === 'bare') { p.fill(u, v, pw, ph, 'SEPIA', 4.2, { chip: 0, bevel: 0, vary: 0.2 }); p.r(u + pw / 2, v + ph - 2, 2, 2, 'STEEL', 4); } else if (k === 'case' ? g < 0.6 : k === 'missing' ? g < 0.8 : g < 0.12) { p.fill(u, v, pw * 0.8, ph, 'PAPER', 3, { chip: 0 }); p.fill(u + 2, v + 5, pw * 0.8 - 4, ph - 8, 'IRON', 2, { chip: 0, bevel: 0 }); p.disc(u + pw * 0.4, v + ph * 0.6, 3.2, 'SAND', 3); p.r(u + pw * 0.4 - 4, v + 5, 8.4, ph * 0.28, 'IRON', 3.4); at.push([u + pw * 0.4, v + ph - 1]); } else { const C = g > 0.9 ? 'TARP' : g > 0.82 ? 'GREEN' : 'PAPER'; p.fill(u, v, pw, ph, C, C === 'PAPER' ? 2.9 : 4, { chip: 0, vary: 0.2 }); p.lines(u + 2.4, v + 3, pw - 6, ph - 7, 'IRON', 2.4); if (g > 0.66 && C === 'PAPER') p.r(u + 2.4, v + ph - 5, pw * 0.6, 2.6, 'OXBLOOD', 3); } p.r(u + pw * 0.4, v + ph - 2, 2.4, 2.4, g > 0.5 ? 'RED' : 'BRONZE', g > 0.5 ? 2 : 4); u += pw + 2 + 8 * p.rnd(); }
      if (k === 'case') for (let i = 1; i < at.length; i++) p.tube(at[i - 1][0], at[i - 1][1], at[i][0], at[i][1], 0.8, 'RED', 1.8);
    });
  }, { deep: 8, up: 108 }),
  // ======================================================================== gates, doors, cells
  // a reader on the wall. state: locked | granted | dead | torn (hangs on its wires)
  badge_reader: thing([22, 40], (T, o) => {
    const st = o.state ?? 'locked'; if (st === 'dead' || st === 'torn') T.on = false;
    const c = T.block({ x: st === 'torn' ? 3 : 0, y: st === 'torn' ? -9 : 0, w: 19, h: 32, d: 7, side: ['IRON', 2], top: ['IRON', 3.6, 0], shadow: true }, (p) => { p.fill(0, 0, 19, 32, 'STEEL', 3, { chip: 0.8 }); p.fill(3, 14, 13, 13, 'IRON', 2, { chip: 0 }); p.r(5, 17, 9, 7, 'PAPER', 2); p.r(6, 21, 3, 3, 'NAVY', 3); for (let i = 0; i < 6; i++) p.r(4 + (i % 3) * 4.4, 3 + Math.floor(i / 3) * 5, 2.6, 2.6, 'PAPER', 2.4); });
    if (st === 'torn') T.card({ y: 20, z: 1, w: 22, h: 20 }, (p) => { p.r(2, 14, 14, 5, 'INK', 0); p.curve([[6, 16], [3, 8], [8, 0]], 1, 'OXBLOOD', 4); p.curve([[9, 16], [12, 9], [11, 0]], 1, 'TARP', 4); p.curve([[12, 16], [17, 10], [14, 1]], 1, 'NAVY', 4); });
    if (T.on) { T.lit(c, 7, 28, 5, 2.4, st === 'granted' ? 'CRT' : 'RED', 3, { e: 1.4, blink: st === 'granted' ? undefined : (t) => (t % 2.4 < 1.9 ? 1 : 0.25) }); T.lamp(0, 28, -8, st === 'granted' ? 'crt' : 'red', 0.16, 0.8); }
  }, { deep: 8, up: 108, ramps: ['RED', 'CRT'] }),
  // a waist-high barrier with three arms. state: shut | open · n: how many side by side
  turnstile: thing([112, 106], (T, o) => {
    const st = o.state ?? 'shut';
    for (const x of [-38, 38]) T.block({ x, w: 20, h: 98, d: 88, side: ['STEEL', 2.3, 1], top: ['STEEL', 4, 0] }, (p) => { p.fill(0, 0, 20, 98, 'STEEL', 3.4, { chip: 0.6, dirt: 1 }); p.fill(3, 70, 14, 20, 'IRON', 2.4, { chip: 0 }); p.r(5, 76, 10, 2, 'INK', 0); p.r(3, 12, 14, 30, 'STEEL', 2.6); });
    T.card({ x: 2, y: 54, z: 34, w: 64, h: 44 }, (p) => { p.disc(7, 24, 7, 'STEEL', 3, { rim: 5 }); if (st === 'shut') { p.tube(8, 24, 58, 25, 5, 'STEEL', 4.8); p.tube(8, 24, 26, 2, 4.6, 'STEEL', 3); } else { p.tube(8, 24, 20, 2, 3.4, 'STEEL', 4.4); p.tube(8, 24, 10, 1, 3, 'STEEL', 2.6); } p.disc(7, 24, 3, 'IRON', 2.4); });
    const c = T.card({ x: 38, y: 98, z: -2, w: 16, h: 12 }, (p) => p.fill(0, 0, 14, 9, 'IRON', 2.6, { chip: 0 })); if (T.on) { T.lit(c, 3, 2.6, 8, 4, st === 'open' ? 'CRT' : 'RED', 3, { e: 1.2 }); T.lamp(38, 104, -6, st === 'open' ? 'crt' : 'red', 0.2, 1); }
  }, { deep: 90, ramps: ['RED', 'CRT'] }),
  // bars, floor to lintel. w, h cm · state: shut | ajar | open (slid aside) | bent (two bars forced apart)
  barred_gate: thing([190, 236], (T, o) => {
    const w = o.w ?? 176, h = o.h ?? 228, st = o.state ?? 'shut', R = o.color ?? T.pick(['STEEL', 'IRON', 'STEEL']), lw = w / 2, bar = (/** @type {Pen} */ p, /** @type {number} */ u0, /** @type {number} */ u1, bent = false) => { const n = Math.round((u1 - u0) / 14), m = Math.floor(n / 2); for (let i = 0; i <= n; i++) { const u = u0 + ((u1 - u0 - 3) * i) / n; if (bent && (i === m || i === m + 1)) { const s = i === m ? -1 : 1; p.curve([[u + 1.5, 4], [u + 1.5, 50], [u + 1.5 + s * 11, 92], [u + 1.5 + s * 9, 118], [u + 1.5, 160], [u + 1.5, h - 20]], 4.6, R, 4.2); } else p.cyl(u, 4, 4.4, h - 20, R, 3.6, { chip: 0.5 }); } for (const v of [4, 104, h - 20]) { if (bent && v === 104) { p.fill(u0, v, (u1 - u0) * 0.26, 7, R, 4.2, { chip: 1, under: 'RUST' }); p.fill(u0 + (u1 - u0) * 0.74, v, (u1 - u0) * 0.26, 7, R, 4.2, { chip: 1, under: 'RUST' }); } else p.fill(u0, v, u1 - u0, 7, R, 4.2, { chip: 1, under: 'RUST' }); } };
    T.card({ w, h, shadow: true }, (p) => {
      p.fill(0, 0, 6, h, R, 2.8, { chip: 0.8, under: 'RUST' }); p.fill(w - 6, 0, 6, h, R, 2.6, { chip: 0.8, under: 'RUST' }); p.fill(0, h - 9, w, 9, R, 3, { chip: 0.6, under: 'RUST' }); p.r(0, 0, w, 2.4, R, 2);
      bar(p, 6, lw, st === 'bent'); if (st === 'shut' || st === 'bent') bar(p, lw, w - 6); if (st !== 'open') p.fill(lw - 3, 92, 15, 24, 'STEEL', 3, { chip: 0.8 }); if (st !== 'open') { p.disc(lw + 4, 104, 2.4, 'INK', 0); p.r(lw + 3.4, 98, 1.6, 5, 'INK', 0); }
    });
    if (st === 'ajar') T.side({ x: w / 2 - 6, y: 0, z: -72, w: 72, h: h - 10 }, (p) => { const k = h; void k; for (let u = 1; u < 70; u += 11) p.cyl(u, 4, 3.2, h - 20, R, 3, { chip: 0.5 }); for (const v of [4, 104, h - 20]) p.fill(0, v, 72, 7, R, 3.2, { chip: 1, under: 'RUST' }); });
    if (st === 'open') T.card({ x: -w / 4 + 3, z: 5, w: lw - 4, h }, (p) => { for (let u = 5; u < p.w - 3; u += 11.5) p.cyl(u, 4, 3, h - 20, R, 2.2, { chip: 0 }); });
    if (o.sign ?? T.may(0.6)) T.card({ x: -w / 4, y: 128, z: -1, w: 34, h: 20 }, (p) => { p.fill(0, 0, 33, 19, 'PAPER', 2.8, { chip: 0.5, under: 'RUST' }); p.r(4, 12, 24, 3, 'OXBLOOD', 2.6); p.r(4, 7, 19, 1.6, 'IRON', 2); });
  }, { deep: 10 }),
  // the heavy door. state: shut | ajar | open | dented (from inside) | failed (light out, a gap) · no: its number · w, h cm
  containment_door: thing([212, 254], (T, o) => {
    const st = o.state ?? 'shut', w = 196, h = 246, R = o.color ?? T.pick(['STEEL', 'GREEN', 'STEEL']), no = o.no ?? 2 + (T.seed % 8), gap = st === 'ajar' ? 26 : st === 'open' ? 118 : st === 'failed' ? 9 : 0; if (st === 'failed') T.on = false;
    const dw = w - 44;
    T.card({ z: 3, w, h }, (p) => { p.hole(0, 0, 1, 1); p.fill(20, 0, dw + 4, h - 22, 'INK', 0.6, { chip: 0, bevel: 0 }); if (gap) { p.fill(20, 0, gap + 6, h - 24, 'INK', o.beyond ? 2 : 0.3, { chip: 0, bevel: 0 }); } });
    // the leaf slides to the right, behind its frame
    const leaf = T.card({ x: gap / 2, z: 1, w: dw - gap, h: h - 24 }, (p) => {
      const W = dw, H = h - 24; p.fill(0, 0, W, H, R, 3, { chip: 0.9, under: 'RUST', dirt: 1, vary: 0.45 });
      for (const [u, v, a, b] of [[8, 8, W - 16, 62], [8, 76, W - 16, 60], [8, 142, W - 16, H - 150]]) { p.fill(u, v, a, b, R, 3.3, { chip: 0.3, vary: 0.4 }); for (let i = 0; i < 6; i++) { p.r(u + 3 + i * ((a - 8) / 5), v + 2.4, 2.4, 2.4, R, 1.6); p.r(u + 3 + i * ((a - 8) / 5), v + b - 5, 2.4, 2.4, R, 4.6); } }
      for (let u = 0; u < W; u += 5) for (let v = 0; v < 7; v += 2.4) { const on = Math.floor((u + v * 1.4) / 10) % 2 === 0; p.r(u, 1 + v, 5.4, 2.6, on ? 'TARP' : 'IRON', on ? 3.6 : 1.6); }
      p.r(0, 0, 3, H, R, 4.4); p.text(W * 0.34, 198, String(no).padStart(2, '0'), 'PAPER', 2.8); if (p.k > 0.3) p.text(W * 0.34 + 0.5, 198, String(no).padStart(2, '0'), 'PAPER', 3); p.fill(W * 0.34, 150, 46, 17, 'IRON', 2.4, { chip: 0 }); p.fill(W * 0.34 + 3, 153, 40, 11, 'INK', 1, { chip: 0, bevel: 0 }); p.tube(W * 0.34 + 10, 153, W * 0.34 + 20, 164, 1, 'INK', 3);
      p.disc(W * 0.5, 106, 20, 'IRON', 2.6, { rim: 3.8, rimR: 'STEEL' }); p.disc(W * 0.5, 106, 14, R, 2.2); for (let i = 0; i < 4; i++) { const a = i * 1.571 + 0.5; p.tube(W * 0.5, 106, W * 0.5 + Math.cos(a) * 17, 106 + Math.sin(a) * 17, 2.6, 'STEEL', 4.6); } p.disc(W * 0.5, 106, 4, 'STEEL', 4); for (const u of [10, W - 32]) p.cyl(u, 103, 24, 6, 'STEEL', 4, { axis: 'h' });
      if (st === 'dented') for (const [u, v, r] of [[46, 62, 15], [92, 92, 11], [110, 44, 9]]) { p.disc(u + 2, v - 2.4, r, R, 1.5, { rv: r * 1.1 }); p.disc(u, v, r, R, 3.4, { rv: r * 1.1 }); p.disc(u - r * 0.25, v + r * 0.35, r * 0.55, R, 4.8, { rv: r * 0.5 }); p.tube(u + r * 0.7, v - r * 0.6, u + r * 1.7, v - r * 1.2, 1, R, 1.4); p.tube(u - r * 0.8, v + r * 0.7, u - r * 1.5, v + r * 1.5, 1, R, 4.6); }
      if (o.scratches) for (let i = 0; i < 4; i++) p.tube(54 + i * 5, 88 - i * 2, 44 + i * 5, 40 + i * 4, 0.8, 'STEEL', 5);
    });
    T.card({ z: -4, w, h, shadow: true }, (p) => {
      for (const u of [0, w - 22]) { p.fill(u, 0, 22, h, R === 'GREEN' ? 'STEEL' : 'IRON', 2.9, { chip: 0.9, under: 'RUST', dirt: 1 }); for (let v = 10; v < h - 20; v += 27) p.r(u + 9, v, 4, 4, 'STEEL', 4); } p.fill(0, h - 24, w, 24, R === 'GREEN' ? 'STEEL' : 'IRON', 3, { chip: 0.6, under: 'RUST' }); p.r(22, h - 26, w - 44, 2, 'INK', 1);
      p.fill(w * 0.5 - 24, h - 19, 48, 14, 'IRON', 1.6, { chip: 0 }); p.run(30, h - 24, 16, 'RUST', 2.6); p.fill(w - 20, 104, 17, 27, 'STEEL', 3.6, { chip: 0.4 }); p.fill(w - 17, 117, 11, 10, 'IRON', 2, { chip: 0 }); for (let i = 0; i < 6; i++) p.r(w - 17 + (i % 3) * 4, 107 + Math.floor(i / 3) * 4, 2.6, 2.6, 'PAPER', 2.4);
    });
    const f = T.card({ z: -5, w, h }, () => {}); T.card({ z: -6, y: h - 19, w: 50, h: 14 }, (p) => { for (const u of [11, 23, 35]) p.r(u, 1, 2.2, 12, 'IRON', 2); p.r(3, 6, 43, 2, 'IRON', 2.6); });
    if (T.on) { const red = st === 'shut' || st === 'dented'; T.lit(f, w * 0.5 - 21, h - 16, 42, 8, red ? 'RED' : 'GLOW', 2.6, { e: 1.3, blink: red ? undefined : (t) => 0.45 + 0.55 * Math.max(0, Math.sin(t * 4)) }); T.lit(f, w - 15, 119, 7, 2, red ? 'RED' : 'CRT', 3, { e: 1.3 }); T.lamp(0, h - 12, -16, red ? 'red' : 'amber', 0.5, 2.4, red ? {} : { live: true, blink: (/** @type {number} */ t) => 0.45 + 0.55 * Math.max(0, Math.sin(t * 4)) }); } void leaf;
    if (gap > 20 && o.beyond) T.lamp(-dw / 2 + gap / 2, 120, 20, o.beyond, 0.8, 3);
  }, { deep: 12, ramps: ['GLOW', 'RED', 'CRT'] }),
  // a cell's door in its wall. state: shut | open | hatch (the food hatch is down) | light (light under it) · eyes: for a moment, at the slot
  cell_door: thing([132, 236], (T, o) => {
    const st = o.state ?? 'shut', w = 124, h = 228, R = o.color ?? T.pick(['GREEN', 'IRON', 'STEEL']), no = o.no ?? 1 + (T.seed % 30);
    T.card({ z: 2, w, h }, (p) => { p.fill(0, 0, w, h, 'STONE', 2.8, { chip: 0, vary: 0.9 }); p.fill(12, 0, w - 24, h - 14, 'INK', 0.6, { chip: 0, bevel: 0 }); });
    const leafW = w - 28;
    const draw = (/** @type {Pen} */ p) => {
      const W = leafW, H = h - 17; p.fill(0, 0, W, H, R, 2.9, { chip: 1, under: 'RUST', dirt: 1, vary: 0.8 }); for (const v of [6, 70, H - 20]) { p.fill(0, v, W, 11, R, 3.4, { chip: 0.8, under: 'RUST' }); for (let u = 5; u < W; u += 14) p.r(u, v + 4, 3, 3, R, 4.8); }
      p.fill(W * 0.3, 150, W * 0.4, 14, 'IRON', 3, { chip: 0 }); p.fill(W * 0.3 + 3, 153, W * 0.4 - 6, 7, 'INK', 0.5, { chip: 0, bevel: 0 });
      if (st === 'hatch') { p.fill(W * 0.24, 90, W * 0.52, 24, 'INK', 0.5, { chip: 0, bevel: 0 }); } else { p.fill(W * 0.24, 90, W * 0.52, 24, R, 3.5, { chip: 0.6 }); p.r(W * 0.46, 110, 8, 2, 'STEEL', 5); }
      p.fill(W - 20, 118, 17, 24, 'IRON', 2.8, { chip: 0.6 }); p.disc(W - 12, 131, 2.4, 'INK', 0); p.cyl(W - 34, 127, 30, 6, 'STEEL', 4, { axis: 'h' }); p.text(8, 196, String(no).padStart(2, '0'), 'PAPER', 2.8); if (T.seed % 3 === 0) p.paper(W * 0.5, 172, 18, 14, 2.7);
      if (o.scratches) for (let i = 0; i < 5; i++) p.tube(20 + i * 5, 62, 16 + i * 5, 30 + i * 3, 0.8, 'STEEL', 4.6);
    };
    if (st === 'open') T.side({ x: -w / 2 + 14, y: 1, z: -leafW, w: leafW, h: h - 17 }, draw); const c = st === 'open' ? null : T.card({ y: 1, w: leafW, h: h - 17, shadow: true }, draw);
    T.card({ z: -2, w, h, shadow: true }, (p) => { for (const u of [0, w - 13]) { p.fill(u, 0, 13, h, 'STEEL', 2.6, { chip: 0.9, under: 'RUST', dirt: 1 }); } p.fill(0, h - 15, w, 15, 'STEEL', 2.8, { chip: 0.6, under: 'RUST' }); if (st !== 'open') for (const v of [28, 176]) p.cyl(9, v, 6, 18, 'IRON', 3); });
    if (st === 'hatch') { T.block({ x: 0, y: 88, z: -20, w: leafW * 0.52, h: 2.6, d: 19, side: [R, 2], top: [R, 3.6, 0] }, (p) => p.fill(0, 0, p.w, 3, R, 4)); T.card({ y: 91, z: -12, w: 30, h: 9 }, (p) => { p.r(0, 0, 28, 2, 'STEEL', 4); p.cyl(3, 2, 8, 6, 'STEEL', 5, { chip: 0 }); p.r(14, 2, 10, 3, 'SEPIA', 4); }); }
    if (st === 'light' && c) { T.lit(c, 2, -1, leafW - 4, 2, 'GLOW', 3, { e: 1.2 }); T.lamp(0, 6, -8, 'lamp', 0.5, 1.2); }
    if (o.eyes && c) T.act(c, (rect, t) => { const k = t % 7.3; if (k < 4 || k > 6.6 || (k > 5.2 && k < 5.34)) return; const u = leafW * 0.5 - 5; rect(u, 155.6, 2.6, 2.6, 'PAPER', 3, 0.5); rect(u + 8, 155.6, 2.6, 2.6, 'PAPER', 3, 0.5); rect(u + 0.8, 155.6, 1.2, 2, 'INK', 0, 0); rect(u + 8.8, 155.6, 1.2, 2, 'INK', 0, 0); });
  }, { deep: 8, ramps: ['GLOW', 'PAPER', 'INK'] }),
  // thick glass into another room. state: lit | dark | cracked | fogged (a hand was there) · behind: chair | bed | nothing | shape
  observation_window: thing([232, 148], (T, o) => {
    const st = o.state ?? 'lit', w = o.w ?? 224, h = 138, b = o.behind ?? T.pick(['chair', 'bed', 'shape']), lit = st === 'lit' || st === 'cracked'; if (!lit) T.on = false;
    const g = T.card({ z: 8, y: 8, w: w - 20, h: h - 18 }, (p) => {
      const W = p.w, H = p.h, t = lit ? 3.4 : 1.2; p.fill(0, 0, W, H, 'TILE', t, { chip: 0, bevel: 0 }); p.r(0, 0, W, 26, 'TILE', t - 1.2); for (let u = 9; u < W; u += 18) { p.r(u, 26, 1, H - 26, 'TILE', t - 0.6); p.tube(u, 26, W / 2 + (u - W / 2) * 1.5, 0, 0.8, 'TILE', t - 1.8); } for (let v = 42; v < H; v += 18) p.r(0, v, W, 1, 'TILE', t - 0.6); if (lit) p.poly([[W * 0.3, H], [W * 0.7, H], [W * 0.84, 26], [W * 0.16, 26]], 'TILE', t + 0.8);
      const D = 'NAVY', d = lit ? 1.4 : 0.6; if (b === 'chair') { p.fill(W * 0.46, 20, 26, 5, D, d, { chip: 0 }); p.r(W * 0.46, 20, 5, 44, D, d); p.r(W * 0.46 + 1, 2, 3, 20, D, d); p.r(W * 0.46 + 22, 2, 3, 20, D, d); p.r(W * 0.46 - 3, 40, 10, 3, 'OXBLOOD', 2.4); } if (b === 'bed') { p.fill(W * 0.3, 16, 84, 12, 'CLOTH', lit ? 4 : 2, { chip: 0 }); p.r(W * 0.3, 2, 3, 40, D, d + 1); p.r(W * 0.3 + 82, 2, 3, 30, D, d + 1); p.fill(W * 0.3 + 4, 28, 20, 6, 'CLOTH', lit ? 5 : 3, { chip: 0 }); } if (b === 'shape') { const u = W * 0.62; p.disc(u, 82, 7, D, d, { rv: 9 }); p.poly([[u - 12, 74], [u + 12, 74], [u + 9, 4], [u - 9, 4]], D, d); p.tube(u - 11, 70, u - 13, 34, 5, D, d); p.tube(u + 11, 70, u + 13, 34, 5, D, d); }
    });
    T.card({ w, h, shadow: true }, (p) => {
      const R = 'STEEL'; p.fill(0, 0, w, 11, R, 3.2, { chip: 0.7, under: 'RUST' }); p.fill(0, h - 11, w, 11, R, 3, { chip: 0.7, under: 'RUST' }); p.fill(0, 0, 11, h, R, 3, { chip: 0.7, under: 'RUST' }); p.fill(w - 11, 0, 11, h, R, 2.8, { chip: 0.7, under: 'RUST' }); p.fill(w * 0.62, 11, 6, h - 22, R, 3, { chip: 0.3 }); for (let u = 4; u < w; u += 21) { p.r(u, 4, 3, 3, R, 4.8); p.r(u, h - 7, 3, 3, R, 4.8); } for (let v = 22; v < h - 10; v += 21) { p.r(4, v, 3, 3, R, 4.8); p.r(w - 7, v, 3, 3, R, 4.6); }
      p.glint(14, 13, w * 0.62 - 16, h - 26, 0.2); p.glint(w * 0.62 + 7, 13, w * 0.38 - 20, h - 26, -0.2);
      if (st === 'cracked') { p.crack(w * 0.34, 74, 44, 'SNOW', 5.4, 9); p.crack(w * 0.34, 74, 18, 'SNOW', 4.4, 7); } if (st === 'fogged') { for (let i = 0; i < 260; i++) { const a = p.rnd() * 6.28, r = 40 * Math.sqrt(p.rnd()); if (r < 12) continue; p.r(w * 0.3 + Math.cos(a) * r, 62 + Math.sin(a) * r * 0.8, 3, 2.4, 'CLOTH', 2.6 + p.rnd()); } const u = w * 0.3, v = 56; p.disc(u, v, 6, 'INK', 1); for (let i = 0; i < 4; i++) p.tube(u - 5 + i * 3.6, v + 4, u - 8 + i * 5.4, v + 17 - Math.abs(i - 1.5) * 2, 2, 'INK', 1); }
      if (o.plate !== false) { p.fill(w * 0.66, h - 9, 34, 8, 'PAPER', 2.6, { chip: 0 }); p.r(w * 0.66 + 4, h - 6, 24, 2, 'IRON', 2); }
    });
    if (lit) { T.lit(g, w * 0.3, h - 25, 60, 2.4, 'SALT', 3, { e: 1.2 }); T.lamp(0, 90, -14, 'cold', 0.7, 3); }
  }, { deep: 12, up: 78, ramps: ['SALT'] }),
  // a small room of glass and steel that stands by itself. state: sealed | open | breached · holds: crate | pedestal | nothing
  isolation_chamber: thing([222, 238], (T, o) => {
    const st = o.state ?? 'sealed', w = 212, h = 226, holds = o.holds ?? T.pick(['pedestal', 'crate']), G = o.color ?? 'tab'; if (st === 'breached') T.on = false;
    T.card({ y: 20, z: 92, w: w - 16, h: h - 42 }, (p) => { p.fill(0, 0, p.w, p.h, 'TILE', T.on ? 2.6 : 1.4, { chip: 0, dirt: 1 }); for (let u = 26; u < p.w; u += 27) p.r(u, 0, 1.4, p.h, 'TILE', 1.4); p.fill(70, 70, 46, 34, 'IRON', 2, { chip: 0 }); p.r(76, 78, 34, 3, 'INK', 1); p.r(76, 88, 34, 3, 'INK', 1); });
    T.block({ w, h: 20, d: 96, side: ['STEEL', 2], top: ['STEEL', 3, 0] }, (p) => { p.fill(0, 0, w, 20, 'STEEL', 3, { chip: 1, dirt: 1 }); for (let u = 0; u < w; u += 12) { p.poly([[u, 5], [u + 6, 5], [u + 11, 14], [u + 5, 14]], 'TARP', 3.6); } });
    if (holds === 'pedestal') { T.block({ y: 20, z: 34, w: 38, h: 66, d: 34, side: ['IRON', 2], top: ['IRON', 4, 0] }, (p) => { p.fill(0, 0, 38, 66, 'IRON', 3, {}); p.r(8, 40, 22, 9, 'PAPER', 2.6); }); if (o.object !== false) T.card({ y: 86, z: 46, w: 26, h: 26 }, (p) => { p.disc(13, 11, 10, 'INK', 2, { ball: true }); p.r(7, 15, 3, 3, 'SALT', 2); }); } if (holds === 'crate') T.block({ x: 6, y: 20, z: 30, w: 66, h: 54, d: 44, side: ['TIMBER', 2.2], top: ['TIMBER', 3.4, 0] }, (p) => { p.wood(0, 0, 66, 54, 3); p.r(6, 0, 7, 54, 'TIMBER', 4); p.r(53, 0, 7, 54, 'TIMBER', 4); p.r(0, 24, 66, 3, 'IRON', 3); });
    for (const x of [-w / 2 + 5, w / 2 - 5]) T.block({ x, y: 20, z: 82, w: 9, h: h - 40, d: 9, side: ['STEEL', 2], top: ['STEEL', 3, 0] }, (p) => p.fill(0, 0, 9, p.h, 'STEEL', 2.4));
    const lid = T.block({ y: h - 20, w, h: 18, d: 96, side: ['STEEL', 2], top: ['STEEL', 3, 0] }, (p) => { p.fill(0, 0, w, 18, 'STEEL', 3, { chip: 0.6 }); p.fill(w * 0.5 - 20, 4, 40, 10, 'IRON', 2, { chip: 0 }); });
    T.card({ x: -40, y: h - 2, z: 40, w: 30, h: 40 }, (p) => { p.cyl(2, 0, 9, 40, 'STEEL', 3); p.cyl(17, 0, 7, 40, 'OXBLOOD', 2.8); });
    T.card({ y: 20, z: -1, w, h: h - 40, shadow: true }, (p) => {
      const H = p.h; for (const u of [0, w * 0.34, w * 0.66, w - 9]) p.fill(u, 0, 9, H, 'STEEL', 3.4, { chip: 0.7, under: 'RUST' });
      const pane = (/** @type {number} */ u, /** @type {number} */ W, /** @type {boolean} */ gone) => { if (gone) { p.poly([[u, 0], [u + W * 0.5, 0], [u + W * 0.3, 20], [u, 46]], 'SNOW', 4); p.poly([[u + W, H], [u + W * 0.6, H], [u + W, H - 50]], 'SNOW', 4.4); p.poly([[u + W, 0], [u + W * 0.7, 0], [u + W, 26]], 'SNOW', 3.6); return; } p.glint(u + 1, 4, W - 2, H - 8, 0.2); p.r(u, H - 2, W, 2, 'TILE', 4); };
      pane(9, w * 0.34 - 9, false); pane(w * 0.66 + 9, w * 0.34 - 18, st === 'breached'); if (st !== 'open') { pane(w * 0.34 + 9, w * 0.32 - 9, false); p.fill(w * 0.6, 78, 9, 26, 'IRON', 2.6, { chip: 0 }); p.r(w * 0.6 + 2, 84, 4, 12, 'STEEL', 5); } if (st === 'breached') p.crack(w * 0.18, 100, 34, 'SNOW', 5, 8);
      p.fill(w * 0.14, 64, 24, 17, 'PAPER', 2.8, { chip: 0 }); p.r(w * 0.14 + 3, 74, 18, 3, 'OXBLOOD', 3); p.lines(w * 0.14 + 3, 66, 18, 7, 'IRON', 2.2);
    });
    if (st === 'open') T.side({ x: -w * 0.16 + 4, y: 20, z: -64, w: 64, h: h - 40 }, (p) => { for (const [u, v, a, b] of [[0, 0, 6, p.h], [58, 0, 6, p.h], [0, 0, 64, 6], [0, p.h - 6, 64, 6]]) p.fill(u, v, a, b, 'STEEL', 3, { chip: 0.5 }); p.tube(12, 20, 50, 130, 1.2, 'TILE', 4.6); });
    if (T.on) { T.lit(lid, w * 0.5 - 17, 6, 34, 6, st === 'open' ? 'GLOW' : 'RED', 2.4, { e: 1.2, blink: st === 'open' ? (t) => 0.4 + 0.6 * Math.max(0, Math.sin(t * 4)) : undefined }); T.lamp(0, h - 34, 40, G, 0.9, 2.6); }
    if (st === 'breached') T.floor(70, -30, 110, 28, (p) => { for (let i = 0; i < 30; i++) p.r(6 + 94 * p.rnd(), 2 + 22 * p.rnd(), 2 + 5 * p.rnd(), 2.4, 'SNOW', 3.6 + 1.6 * p.rnd()); });
  }, { deep: 100, ramps: ['RED', 'GLOW', 'SALT'] }),
  // a room of wire for things that are counted. state: locked | open | empty
  supply_cage: thing([202, 226], (T, o) => {
    const st = o.state ?? 'locked', w = 194, h = 218;
    T.card({ z: 74, w, h: 210 }, (p) => p.fill(0, 0, w, 210, 'INK', 1, { chip: 0, bevel: 0 }));
    if (st !== 'empty') for (const v of [6, 64, 118]) { T.block({ y: v, z: 30, w: w - 12, h: 3, d: 40, side: ['STEEL', 2], top: ['STEEL', 3, 0], shadow: false }, (p) => p.fill(0, 0, p.w, 3, 'STEEL', 3)); T.card({ y: v + 3, z: 34, w: w - 18, h: 50 }, (p) => { for (let u = 2 + 9 * p.rnd(); u < p.w - 34;) { const k = p.rnd(); if (k < 0.34) { const a = 26 + 16 * p.rnd(), b = 20 + 20 * p.rnd(); p.fill(u, 0, a, b, k < 0.18 ? 'PINE' : 'SEPIA', 3, { chip: 0.5 }); p.r(u + 5, b * 0.4, 11, 6, 'PAPER', 2.6); p.r(u, b - 5, a, 1.4, 'IRON', 2); u += a; } else if (k < 0.56) { p.cyl(u, 0, 17, 26, 'STEEL', 3.2, {}); p.r(u + 6, 26, 6, 4, 'IRON', 3); u += 18; } else if (k < 0.74) { for (let i = 0; i < 3; i++) p.fill(u + (i % 2) * 2, i * 9, 30, 8, 'CLOTH', 3 + (i % 2) * 0.6, { chip: 0 }); u += 33; } else if (k < 0.88) { for (let i = 0; i < 4; i++) { p.tube(u + i * 6, 0, u + 2 + i * 6, 42, 2, 'IRON', 3); p.r(u + i * 6, 0, 4, 15, 'TIMBER', 3.4); } u += 26; } else { p.disc(u + 13, 13, 13, 'OXBLOOD', 3, { rim: 4 }); p.disc(u + 13, 13, 5, 'INK', 1); u += 28; } u += 2 + 10 * p.rnd(); } }); }
    const mesh = (/** @type {Pen} */ p, /** @type {number} */ u0, /** @type {number} */ W, /** @type {number} */ H) => { const [x0, y0, x1, y1] = p.span(u0, 4, W, H - 8), n = Math.max(5, Math.round(15 * p.k)); for (let y = y0; y < y1; y++) for (let x = x0; x < x1; x++) if ((x + y) % n === 0 || (x - y + 9000) % n === 0) p.put(x, y, ramp('STEEL'), 2.4 + noise(x / 9, y / 9, T.seed) * 1.2); };
    for (const x of [-w / 2 + 2, w / 2 - 2]) T.side({ x, w: 74, h: 210 }, (p) => { mesh(p, 0, 74, 210); for (const v of [0, 102, 204]) p.fill(0, v, 74, 5, 'STEEL', 2.6, { chip: 0.5 }); });
    T.card({ w, h, shadow: true }, (p) => { const d0 = w * 0.56, dW = 66; mesh(p, 4, d0 - 4, h); mesh(p, d0 + dW, w - d0 - dW - 4, h); if (st === 'locked') mesh(p, d0, dW, h); for (const u of [0, d0 - 4, d0 + dW, w - 5]) p.fill(u, 0, 5, h, 'STEEL', 3.2, { chip: 0.8, under: 'RUST' }); for (const v of [0, h - 6]) p.fill(0, v, w, 6, 'STEEL', 3.2, { chip: 0.6, under: 'RUST' }); p.fill(0, 102, d0, 4, 'STEEL', 3, {}); if (st === 'locked') { p.fill(d0, 102, dW, 4, 'STEEL', 3, {}); p.fill(d0 + dW - 12, 94, 16, 20, 'IRON', 2.6, { chip: 0 }); p.fill(d0 + dW - 8, 84, 10, 10, 'BRONZE', 4, { chip: 0 }); } p.fill(24, 134, 42, 25, 'PAPER', 2.8, { chip: 0.5, under: 'RUST' }); p.r(29, 149, 32, 4, 'OXBLOOD', 3); p.lines(29, 138, 30, 9, 'IRON', 2); });
    if (st !== 'locked') T.side({ x: w * 0.56 - w / 2 + 64, z: -64, y: 0, w: 64, h }, (p) => { mesh(p, 4, 56, h); for (const u of [0, 59]) p.fill(u, 0, 5, h, 'STEEL', 3, { chip: 0.8, under: 'RUST' }); for (const v of [0, 102, h - 6]) p.fill(0, v, 64, 5, 'STEEL', 3, {}); });
  }, { deep: 78 }),
  // n doors. state: shut | open (one stands open, which) | forced | taped · what hangs in it
  steel_lockers: thing([136, 194], (T, o) => {
    const n = o.n ?? 4, dw = 31, w = n * dw + 4, h = 184, st = o.state ?? T.pick(['shut', 'open', 'forced']), which = o.which ?? (1 + T.seed) % n, R = o.color ?? T.pick(['GREEN', 'STEEL', 'NAVY', 'OXBLOOD']);
    T.block({ y: 0, w, h, d: 48, side: [R, 2, 1], top: [R, 3.6, 0] }, (p) => {
      p.fill(0, 0, w, h, R, 2.2, { chip: 0.4 }); p.r(0, 0, w, 7, 'INK', 1);
      for (let i = 0; i < n; i++) {
        const u = 2 + i * dw, k = h2(i, 1, T.seed);
        if ((st === 'open' || st === 'forced') && i === which) { p.fill(u, 9, dw - 1, h - 13, 'INK', 0.7, { chip: 0, bevel: 0 }); p.r(u, 146, dw - 1, 2, R, 3); if (st === 'open') { p.poly([[u + 7, 138], [u + 22, 138], [u + 26, 126], [u + 25, 60], [u + 5, 58], [u + 4, 126]], o.hangs ?? 'CLOTH', 3.4, folds(T.seed, 7, 0, 60)); p.tube(u + 8, 138, u + 15, 143, 1, 'STEEL', 4); p.fill(u + 5, 9, 19, 9, 'SEPIA', 2.4, { chip: 0 }); p.fill(u + 6, 148, 15, 8, 'OXBLOOD', 3, { chip: 0 }); } else { p.run(u + 8, 140, 50, 'RUST', 2); p.r(u + 3, 9, 14, 3, 'PAPER', 2); } continue; }
        p.fill(u, 9, dw - 1, h - 13, R, 3.2 + (k - 0.5) * 0.5, { chip: 0.9, vary: 0.6, dirt: 0.6 }); for (const v of [160, 30]) for (let j = 0; j < 4; j++) p.r(u + 8, v - j * 4, 14, 1.6, R, 1.2); p.r(u + dw - 8, 94, 3, 11, 'STEEL', 5); p.r(u + 9, 130, 12, 6, 'PAPER', k > 0.2 ? 2.7 : 1); if (k > 0.72) p.fill(u + dw - 9, 88, 5, 5, 'BRONZE', 4, { chip: 0 }); if (k > 0.4 && k < 0.56) { p.disc(u + 12, 74, 7, R, 2.2, { rv: 11 }); p.r(u + 7, 82, 9, 1.4, R, 4.6); } if (k < 0.16) { p.r(u + 7, 108, 10, 9, 'TARP', 4); }
        if (st === 'taped' && i === which) { p.tube(u - 1, 70, u + dw, 110, 4, 'TARP', 4); p.tube(u - 1, 110, u + dw, 70, 4, 'TARP', 3.6); }
      }
    });
    if (st === 'open' || st === 'forced') T.side({ x: -w / 2 + 2 + which * dw, y: 9, z: -29, w: 29, h: h - 13 }, (p) => { p.fill(0, 0, 29, h - 13, R, 2.8, { chip: 0.6 }); if (st === 'open') { p.fill(8, 120, 13, 16, 'PAPER', 2.6, { chip: 0 }); p.r(10, 124, 9, 8, 'SEPIA', 2.4); } else { p.poly([[20, 80], [29, 76], [29, 104], [22, 100]], 'INK', 1); } });
    T.card({ x: -w * 0.2, y: h, z: 14, w: 58, h: 24 }, (p) => { if (T.seed & 1) { p.poly([[0, 0], [44, 0], [46, 12], [38, 19], [8, 18], [0, 10]], 'PINE', 3, folds(T.seed, 9, 0.4)); p.tube(12, 18, 32, 18, 2, 'PINE', 4.6); } else { p.fill(4, 0, 30, 18, 'SEPIA', 3.2, { chip: 0 }); p.r(10, 5, 11, 6, 'PAPER', 2.6); } });
  }, { deep: 50 }),

  // ======================================================================== on walls, on floors: warning and help
  // state: hung | gone (only its hook and its outline) | used (on the floor, powder round it)
  fire_extinguisher: thing([30, 66], (T, o) => {
    const st = o.state ?? 'hung', body = (/** @type {Pen} */ p) => { p.cyl(5, 0, 15, 42, 'OXBLOOD', 4, { under: 'STEEL', chip: 0.8 }); p.cyl(7, 42, 11, 4, 'OXBLOOD', 4.6, { chip: 0 }); p.r(10, 46, 5, 5, 'BRONZE', 4); p.r(8, 50, 13, 2.4, 'IRON', 3); p.r(9, 53, 11, 2, 'IRON', 4); p.curve([[10, 48], [2, 44], [1, 24], [4, 14]], 1.6, 'IRON', 2.4); p.r(6, 17, 13, 13, 'PAPER', 2.8); p.r(8, 25, 9, 2, 'OXBLOOD', 3); if (st !== 'used') p.lines(8, 18, 8, 6, 'IRON', 2.4); else p.r(10, 19, 2, 4, 'SEPIA', 2.4); };
    if (st === 'used') { T.caster(0, 6, 4, 50, 14); T.floor(10, -14, 110, 26, (p) => { for (let i = 0; i < 120; i++) { const a = p.rnd() * 6.28, r = Math.sqrt(p.rnd()); p.r(54 + Math.cos(a) * r * 50, 12 + Math.sin(a) * r * 10, 4, 2, 'CLOTH', 3.4 + 1.6 * p.rnd()); } }); T.card({ w: 24, h: 56, turn: true, shadow: true }, body); return; }
    if (o.board !== false) T.card({ x: 0, y: -6, z: 3, w: 28, h: 74 }, (p) => { p.fill(0, 0, 27, 72, 'PLASTER', 3.6, { chip: 0.8, under: 'SEPIA' }); p.r(4, 64, 19, 5, 'OXBLOOD', 3); });
    if (st === 'gone') { T.card({ x: 0, z: 2, w: 26, h: 54 }, (p) => { p.r(5, 0, 15, 44, 'PLASTER', 2.4); p.r(9, 44, 7, 8, 'PLASTER', 2.4); p.r(10, 46, 6, 3, 'STEEL', 4); }); return; } T.card({ w: 24, h: 56, shadow: true }, body);
  }, { deep: 16, up: (/** @type {any} */ o) => (o.state === 'used' ? 0 : 66) }),
  // a lamp that turns behind its glass. color: RED | GLOW (amber) | TAB_GLOW · state: on | off | broken
  warning_beacon: thing([30, 36], (T, o) => {
    const st = o.state ?? 'on', G = o.color ?? 'RED', D = G === 'RED' ? 'OXBLOOD' : G === 'GLOW' ? 'TARP' : 'AQUA'; if (st !== 'on') T.on = false;
    const c = T.card({ w: 30, h: 36, shadow: true }, (p) => { p.fill(3, 0, 22, 6, 'IRON', 3, {}); p.cyl(6, 6, 16, 3, 'STEEL', 3.6, { chip: 0 }); if (st === 'broken') { p.poly([[6, 9], [22, 9], [21, 15], [17, 11], [13, 18], [9, 12], [7, 20]], D, 3.6); p.r(13, 9, 2, 6, 'STEEL', 4); } else { p.cyl(6, 9, 16, 17, D, 3, { chip: 0 }); p.cyl(8, 26, 12, 3, D, 3.6, { chip: 0 }); p.r(9, 12, 2, 11, D, 5); } for (const u of [4, 13.4, 22.6]) p.r(u, 8, 1.2, 21, 'IRON', 2.4); p.r(5, 29, 18, 1.6, 'IRON', 3.4); p.r(4, 17, 19, 1.2, 'IRON', 2.4); });
    if (!T.on) return;
    const sp = o.speed ?? 2.4, col = G === 'RED' ? 'red' : G === 'GLOW' ? 'amber' : 'tab';
    T.act(c, (rect, t) => { const a = t * sp, x = Math.sin(a), q = Math.cos(a) > 0; rect(7, 10, 14, 15, G, 1, 0.7); rect(12 + x * 5, 10, 4, 15, G, q ? 4 : 2, q ? 1.7 : 0.9); });
    // the beam goes round: a fan of light over the wall, out to the left, then out to the right, gone while the mirror looks at the wall behind it
    T.lamp(0, 18, -14, col, 2.6, (o.reach ?? 3.4) * 1.6, { live: true, blink: (/** @type {number} */ t) => 0.9 * Math.abs(Math.sin(t * sp)) ** 1.5, more: (/** @type {number} */ t) => ({ kind: 'lamp', dir: (Math.sin(t * sp) * T.m > 0 ? 0.16 : Math.PI - 0.16), angle: 17 + 16 * Math.abs(Math.cos(t * sp)), edge: 14, width: 10, scatter: 0.3, front: 4, gi: 0 }) });
  }, { deep: 12, up: 226, ramps: ['RED', 'GLOW', 'TAB_GLOW'] }),
  // a horn on the wall or a pole's top. kind: horn | box · sounding: it shakes
  alarm_horn: thing([44, 40], (T, o) => {
    const bx = (o.model ?? T.pick(['horn', 'box'])) === 'box';
    T.card({ w: 42, h: 40, shadow: true }, (p) => { if (bx) { p.fill(4, 2, 32, 34, 'STEEL', 3.2, { chip: 1, under: 'RUST' }); p.disc(20, 19, 13, 'IRON', 2, { rim: 3.6 }); for (let v = 10; v < 30; v += 4) p.r(11, v, 18, 1.4, 'INK', 1); p.r(6, 31, 10, 3, 'PAPER', 2.6); } else { p.fill(2, 10, 9, 18, 'IRON', 2.6, {}); p.cyl(10, 15, 9, 9, 'STEEL', 3, { axis: 'h' }); p.poly([[18, 15], [34, 3], [37, 3], [37, 36], [34, 36], [18, 24]], 'CREAM', 3.4, (u, v) => (v > 28 ? 1 : v < 11 ? -1.4 : 0)); p.r(36, 2, 3, 35, 'CREAM', 4.8); p.disc(34, 19, 4, 'IRON', 1.4, { rv: 9 }); p.run(30, 9, 8, 'RUST', 2.6); } p.curve([[6, 12], [3, 4], [8, 0]], 1, 'IRON', 2); });
    if (o.sounding && T.on) { const c = T.card({ x: 30, z: -1, w: 26, h: 40 }, () => {}); T.act(c, (rect, t) => { const k = Math.floor(t * 5) % 3; for (let i = 0; i <= k; i++) for (let v = -1; v <= 1; v++) rect(5 + i * 7 - Math.abs(v) * 2, 18 + v * (5 + i * 4), 1.6, 4, 'PAPER', 3 - i, 0.5); }); }
  }, { deep: 18, up: 214, ramps: ['PAPER'] }),
  // it looks at somebody. sweep: true turns slowly · state: on | off | smashed
  cctv_camera: thing([54, 46], (T, o) => {
    const st = o.state ?? 'on'; if (st !== 'on') T.on = false;
    const c = T.card({ w: 54, h: 48, shadow: true }, (p) => { p.fill(0, 20, 6, 24, 'IRON', 2.6, {}); p.tube(5, 32, 20, 34, 3.4, 'IRON', 3.4); p.r(18, 28, 6, 8, 'IRON', 2.4); if (st === 'smashed') { p.poly([[18, 30], [30, 26], [38, 4], [28, 0], [16, 22]], 'PLASTER', 3); p.curve([[36, 6], [42, 2], [40, -2]], 1, 'OXBLOOD', 4); return; } p.poly([[13, 24], [42, 12], [46, 22], [17, 34]], 'PLASTER', 3.8, (u, v) => (v + u * 0.4 > 36 ? 1 : v + u * 0.4 < 30.4 ? -1.2 : 0)); p.poly([[41, 10], [47, 8], [51, 18], [46, 23]], 'IRON', 2); p.disc(48, 15, 3, 'INK', 1, { rim: 3, rimR: 'NAVY' }); p.poly([[14, 35], [48, 21], [49, 23], [15, 37]], 'PLASTER', 5); });
    if (T.on) { T.lit(c, 40, 13, 2, 2, 'RED', 3, { e: 1.5, blink: (t) => (t % 1.5 < 0.9 ? 1 : 0.1) }); if (o.sweep !== false) T.act(c, (rect, t) => { const k = Math.sin(t * 0.5) > 0 ? 1 : 0; rect(47 + k, 14 - k * 0.5, 1.6, 1.6, 'SALT', 2, 0.5); }); }
  }, { deep: 20, up: 214, ramps: ['RED', 'SALT'] }),
  // the guard's line: a handset and a row of keys. state: hung | off (the handset hangs) | ringing | cut
  guard_phone: thing([32, 74], (T, o) => {
    const st = o.state ?? 'hung', R = o.color ?? T.pick(['IRON', 'OXBLOOD', 'CREAM']);
    const c = T.card({ y: 34, w: 30, h: 38, shadow: true }, (p) => { p.fill(3, 0, 23, 36, R, 3, { chip: 0.7, under: 'STEEL' }); p.fill(6, 4, 17, 17, 'IRON', 2, { chip: 0 }); for (let i = 0; i < 9; i++) p.r(7.6 + (i % 3) * 5, 5.4 + Math.floor(i / 3) * 5, 3, 3, 'PAPER', 2.8); p.r(6, 23, 17, 2.4, 'PAPER', 2.6); p.r(4, 30, 4, 4, 'STEEL', 4); p.r(20, 30, 4, 4, 'STEEL', 4); });
    const hs = (/** @type {Pen} */ p) => { p.fill(0, 3, 27, 4.4, R, 3.6, { chip: 0 }); p.fill(0, 0, 7, 8, R, 3, { chip: 0 }); p.fill(20, 0, 7, 8, R, 2.6, { chip: 0 }); };
    if (st === 'hung' || st === 'ringing') T.card({ x: 0, y: 61, z: -3, w: 28, h: 9 }, hs); T.card({ x: 10, y: 0, z: -1, w: 22, h: 40 }, (p) => p.curve(st === 'cut' ? [[2, 38], [8, 32], [6, 26], [9, 24]] : st === 'off' ? [[2, 38], [12, 30], [4, 24], [12, 18], [6, 12], [9, 6]] : [[2, 38], [12, 30], [6, 24], [14, 22], [10, 34], [8, 38]], 1, 'IRON', 2.6)); if (st === 'off') T.card({ x: 10, y: -22, z: -2, w: 10, h: 28 }, (p) => { p.fill(3, 2, 4.4, 24, R, 3.6, { chip: 0 }); p.fill(0, 0, 8, 7, R, 3, { chip: 0 }); p.fill(0, 20, 8, 7, R, 3.4, { chip: 0 }); });
    if (st === 'ringing') { T.lit(c, 11, 26.4, 7, 3, 'RED', 3, { e: 1.5, blink: (t) => (t % 3 < 1.5 && (t * 5) % 1 < 0.6 ? 1 : 0.12) }); }
  }, { deep: 12, up: 96, ramps: ['RED'] }),
  // stencilled steel or paper on a wall. sign: caution | hazard | noentry | quiet | word (text: up to 2 words) · torn
  wall_sign: thing([72, 54], (T, o) => {
    const k = o.sign ?? T.pick(['caution', 'hazard', 'noentry', 'quiet']), t = o.text ? String(o.text).toUpperCase().split(' ') : null, w = o.w ?? 64, h = o.h ?? 46;
    T.card({ w, h, shadow: true }, (p) => {
      const Y = k === 'caution' || k === 'hazard'; p.fill(0, 0, w, h, Y ? 'TARP' : 'PAPER', Y ? 3.8 : 2.9, { chip: 1, under: 'RUST', vary: 0.5 }); p.r(0, h - (Y ? 13 : 12), w, Y ? 13 : 12, Y ? 'IRON' : k === 'quiet' ? 'NAVY' : 'OXBLOOD', Y ? 1.6 : 2.8);
      if (t) t.slice(0, 2).forEach((q, i) => p.text(4, h - 15 - i * (6.4 / p.k), q, 'IRON', 1)); else if (k === 'hazard') { p.poly([[w * 0.5 - 15, 5], [w * 0.5 + 15, 5], [w * 0.5, 31]], 'IRON', 1); p.poly([[w * 0.5 - 9, 8], [w * 0.5 + 9, 8], [w * 0.5, 25]], 'TARP', 4); p.r(w * 0.5 - 1.4, 13, 3, 8, 'IRON', 1); p.r(w * 0.5 - 1.4, 9.4, 3, 2.4, 'IRON', 1); } else if (k === 'noentry') { p.disc(w * 0.5, 17, 13, 'OXBLOOD', 4); p.r(w * 0.5 - 8, 15, 16, 4.4, 'PAPER', 3.4); } else { p.r(6, 22, w - 14, 4, 'IRON', 1.6); p.r(6, 14, w - 24, 3, 'IRON', 2); p.r(6, 8, w - 18, 3, 'IRON', 2); }
      for (const [u, v] of [[2, 2], [w - 5, 2], [2, h - 5], [w - 5, h - 5]]) p.r(u, v, 2.6, 2.6, 'STEEL', 4); if (o.torn) { p.hole(w - 17, 0, 17, 13); p.hole(w - 9, 12, 9, 9); } if (T.seed % 3 === 0) p.run(5, h - 4, 18, 'RUST', 3);
    });
  }, { deep: 2, up: 132 }),
  // the clock of a corridor: white, black hands; time: hours (8.25); stopped; runs: seconds move
  ward_clock: thing([40, 40], (T, o) => {
    const h = o.time ?? 0.3 + 11 * T.rnd(), R = T.pick(['IRON', 'STEEL', 'TIMBER', 'CREAM']), old = T.rnd(), c = T.card({ w: 38, h: 38, shadow: true }, (p) => { p.disc(19, 19, 18, R, 2.6, { rim: 4 }); p.disc(19, 19, 15, 'PAPER', 2.5 + 0.6 * old); if (old < 0.6) p.disc(13 + 10 * p.rnd(), 10 + 6 * p.rnd(), 4 + 3 * p.rnd(), 'PAPER', 2); for (let i = 0; i < 12; i++) { const a = i * 0.5236; p.r(19 + Math.cos(a) * 12.4 - 0.9, 19 + Math.sin(a) * 12.4 - 0.9, 1.8, 1.8, 'IRON', i % 3 ? 2.6 : 1); } if (o.broken) p.crack(14, 24, 13, 'IRON', 2, 5); });
    T.act(c, (rect, t) => { const m = (h % 1) * 60 + (o.stopped || o.broken ? 0 : Math.floor(t) / 60), hand = (/** @type {number} */ a, /** @type {number} */ L, /** @type {number} */ W, /** @type {any} */ R, /** @type {number} */ q) => { for (let i = 0; i <= L; i += 1.6) rect(19 + Math.sin(a) * i - W / 2, 19 + Math.cos(a) * i - W / 2, W, W, R, q); }; hand((h % 12) * 0.5236, 7, 2.2, 'IRON', 0); hand(m * 0.10472, 11, 1.8, 'IRON', 0); if (!o.stopped && !o.broken) hand(Math.floor(t) * 0.10472, 11, 0.9, 'RED', 2); });
  }, { deep: 6, up: 206, ramps: ['RED', 'IRON'] }),
  // a punch clock with its rack of cards. one card of odd colour
  time_clock: thing([92, 74], (T, o) => {
    T.block({ x: -22, w: 34, h: 52, d: 20, side: ['IRON', 2], top: ['IRON', 3.6, 0] }, (p) => { p.fill(0, 0, 34, 52, 'IRON', 2.8, { chip: 0.7, under: 'STEEL' }); p.disc(17, 36, 12, 'STEEL', 4); p.disc(17, 36, 10, 'PAPER', 3); p.tube(17, 36, 17, 44, 1, 'IRON', 1); p.tube(17, 36, 22, 33, 1, 'IRON', 1); p.fill(6, 8, 22, 9, 'STEEL', 3.4, { chip: 0 }); p.r(9, 13, 16, 1.6, 'INK', 0); p.r(13, 15, 9, 6, 'PAPER', 3); });
    T.card({ x: 24, y: -6, w: 42, h: 74, shadow: true }, (p) => { p.wood(0, 0, 41, 72, 2.6); for (let c = 0; c < 2; c++) for (let r = 0; r < 6; r++) { const u = 3 + c * 19, v = 4 + r * 11; p.r(u, v, 16, 9, 'INK', 1); const k = h2(r, c, T.seed); if (k > 0.24) { p.r(u + 2, v + 2, 12, 9, k > 0.94 || r * 2 + c === T.seed % 12 ? 'OXBLOOD' : 'PAPER', k > 0.6 ? 3 : 2.4); p.r(u + 4, v + 7, 7, 1.4, 'IRON', 2); } p.r(u, v, 16, 3, 'TIMBER', 4); } });
  }, { deep: 20, up: 106 }),
  // suits on hooks, masks above, boots under. gone: one hook is empty · n
  hazmat_rack: thing([172, 204], (T, o) => {
    const n = o.n ?? 3, w = n * 52 + 12, gone = o.gone ?? (T.may(0.6) ? T.seed % n : -1), R = o.color ?? T.pick(['TARP', 'CLOTH', 'TARP']);
    T.block({ y: 0, z: 2, w, h: 34, d: 36, side: ['STEEL', 2], top: ['TIMBER', 3.6, 0] }, (p) => { p.fill(0, 28, w, 6, 'TIMBER', 3.4, {}); p.fill(0, 0, 5, 28, 'STEEL', 3, {}); p.fill(w - 5, 0, 5, 28, 'STEEL', 2.8, {}); for (let i = 0; i < n; i++) if (i !== gone) for (const d of [0, 14]) p.poly([[14 + i * 52 + d, 0], [26 + i * 52 + d, 0], [25 + i * 52 + d, 6], [22 + i * 52 + d, 8], [22 + i * 52 + d, 21], [14 + i * 52 + d, 21]], 'PINE', 2.6); });
    const off = (/** @type {number} */ i) => 15 * (h2(i, 4, T.seed) - 0.5), slid = Math.floor(h2(1, 8, T.seed) * n), away = (slid + 1 + Math.floor(h2(2, 8, T.seed) * (n - 1))) % n;
    T.card({ y: 140, z: 8, w, h: 64, shadow: true }, (p) => { p.fill(0, 18, w, 9, 'TIMBER', 3.2, {}); for (let i = 0; i < n; i++) { p.r(24 + i * 52, 19, 5, 5, 'STEEL', 5); p.r(20 + i * 52, 28, 16, 4, 'PAPER', 2.6); } p.fill(0, 32, w, 3, 'STEEL', 3.4, {});
      for (let i = 0; i < n; i++) if (i !== gone) {
        const u = 13 + i * 52 + off(i) * 0.7; if (i === away && n > 1) { p.poly([[u, 35], [u + 4, 49], [u + 13, 54], [u + 23, 49], [u + 25, 36]], 'IRON', 2.8, (_a, b) => (b > 49 ? 1 : 0)); p.disc(u + 6, 40, 4, 'AQUA', 3, { rim: 2, rimR: 'IRON' }); p.cyl(u - 5, 35, 7, 7, 'STEEL', 3.6, { chip: 0 }); p.r(u + 8, 44, 16, 1.6, 'IRON', 1.4); continue; }          // face turned away
        const v = i === slid && n > 1 ? 26 : 35; if (v < 30) p.tube(u + 13, 33, u + 13, 46, 1.6, 'IRON', 1.6);                                     // this one hangs by its strap
        p.disc(u + 13, v + 11, 12, 'IRON', 2.6, { rv: 13 }); p.disc(u + 8, v + 14, 4, 'AQUA', 3.6, { rim: 2, rimR: 'IRON' }); p.disc(u + 19, v + 14, 4, 'AQUA', 3, { rim: 2, rimR: 'IRON' }); p.cyl(u + 8, v, 11, 7, 'STEEL', 3.4, { chip: 0 });
      } });
    for (let i = 0; i < n; i++) if (i !== gone && i === slid && n > 1) T.card({ x: -w / 2 + 32 + i * 52 + off(i), y: 34, z: 3, w: 54, h: 128, shadow: true }, (p) => {      // off one shoulder: it sags from a single hook and folds on the bench
      const f = folds(T.seed + i * 7, 8, 0.28, 60), t0 = (R === 'CLOTH' ? 4 : 3.4); p.poly([[20, 124], [27, 125], [32, 108], [41, 92], [45, 58], [44, 30], [50, 12], [47, 2], [30, 0], [12, 3], [4, 0], [2, 9], [12, 20], [14, 52], [13, 84], [17, 108]], R, t0, (u, v) => f(u, v) * 0.9 + (v > 108 ? 0.6 : v < 12 ? -0.5 : 0)); p.poly([[40, 88], [46, 84], [49, 50], [44, 46], [39, 62]], R, t0 - 0.9); p.tube(24, 104, 30, 30, 1.4, R, 1.8); p.tube(14, 50, 44, 44, 2.4, 'IRON', 2.2); p.r(18, 82, 8, 5, 'PAPER', 2.8);
    }); else if (i !== gone) T.card({ x: -w / 2 + 32 + i * 52 + off(i), y: 34, z: 3, w: 50, h: 128, shadow: true }, (p) => { const f = folds(T.seed + i * 7, 10, 0.05, 60), j = 7 * h2(i, 5, T.seed), lean = 9 * (h2(i, 6, T.seed) - 0.5), t0 = (R === 'CLOTH' ? 4 : 3.6) - 0.9 * h2(i, 7, T.seed); p.poly([[18, 124], [30, 124], [33, 116], [44, 106 - j], [49 + lean * 0.3, 64 - j], [41 + lean * 0.3, 62 - j], [36, 90], [37, 52], [38 + lean, 2 + j], [27 + lean, j], [24, 44], [21 + lean * 0.4, 0], [10 + lean * 0.4, 3], [12, 54], [12, 90], [8, 60 + j * 0.5], [0, 62 + j * 0.5], [5, 106], [15, 116]], R, t0, (u, v) => f(u, v) * 0.8 + (v > 112 ? 0.6 : 0)); p.r(23.4, 46, 1.4, 70, R, 1.8); p.r(12, 70, 25, 3, 'IRON', 2.4); p.disc(33, 98, 3.4, 'IRON', 2); p.r(13, 98, 8, 5, 'PAPER', 2.8); if (o.stain !== false && h2(i, 9, T.seed) > 0.6) p.soot(18, 30, 9, 15, 0.7); });
    else T.card({ x: -w / 2 + 32 + i * 52, y: 150, z: 6, w: 20, h: 12 }, (p) => p.r(6, 2, 9, 6, 'PAPER', 2.6));
  }, { deep: 40 }),
  // a board on the floor: wet | closed | tape (a ribbon between two posts)
  floor_sign: thing([150, 92], (T, o) => {
    const k = o.sign ?? 'wet';
    if (k === 'tape') { for (const x of [-64, 62]) T.card({ x, w: 26, h: 92, shadow: true }, (p) => { p.disc(13, 3, 12, 'IRON', 2.4, { rv: 3 }); p.cyl(11, 4, 4, 82, 'STEEL', 3.6); p.disc(13, 88, 3.4, 'STEEL', 4.6); }); T.card({ x: -1, y: 62, z: -1, w: 130, h: 26 }, (p) => { const W = p.W; for (let x = 0; x < W; x++) { const e = x / W, y = Math.round(p.H - (20 - 9 * Math.sin(e * 3.14)) * p.k), on = Math.floor((x + 2) / Math.max(3, Math.round(9 * p.k))) % 2; for (let j = 0; j < Math.max(2, Math.round(5.4 * p.k)); j++) p.put(x, y + j, ramp(on ? 'TARP' : 'IRON'), (on ? 4 : 1.6) - j * 0.4); } }); return; }
    T.card({ x: 4, z: 26, w: 44, h: 62 }, (p) => p.poly([[6, 0], [34, 0], [28, 60], [12, 60]], 'TARP', 2.4)); T.card({ w: 46, h: 64, shadow: true }, (p) => { p.poly([[2, 0], [42, 0], [33, 62], [11, 62]], k === 'closed' ? 'OXBLOOD' : 'TARP', 4, (u, v) => (v > 58 ? 1 : 0)); p.hole(17, 53, 10, 4); p.hole(8, 0, 28, 3); if (k === 'wet') { p.poly([[11, 14], [33, 14], [22, 36]], 'IRON', 1); p.r(20.6, 20, 3, 8, 'TARP', 4); p.r(20.6, 16, 3, 2, 'TARP', 4); p.r(11, 42, 22, 4, 'IRON', 1); p.r(9, 7, 25, 2, 'IRON', 1.6); } else { p.r(8, 24, 28, 6, 'PAPER', 3); p.r(13, 42, 18, 3, 'PAPER', 3); } });
  }, { deep: 30 }),
  // what the night cleaner left. state: stood | tipped (the water ran out)
  mop_bucket: thing([72, 148], (T, o) => {
    const st = o.state ?? 'stood', R = T.pick(['TARP', 'STEEL', 'STEEL']), a = 8 + 9 * T.rnd();
    if (st === 'tipped') {
      T.floor(16, -18, 92, 34, (p) => { const q = ramp('AQUA'); for (let y = 0; y < p.H; y++) for (let x = 0; x < p.W; x++) { const u = (x + 0.5) / p.W * 2 - 1, v = (y + 0.5) / p.H * 2 - 1, d = Math.hypot(u, v) + (noise(x / 9, y / 2, T.seed) - 0.5) * 0.7; if (d < 0.72) p.put(x, y, q, d < 0.3 && h2(x >> 2, y, 3) > 0.7 ? 3.4 : 1.8); } });
      T.card({ x: -14, z: 0, w: 50, h: 42, shadow: true }, (p) => { p.poly([[3, 7], [36, 0], [38, 41], [3, 33]], R, 3.2, (_u, v) => (v > 34 ? 0.3 : v > 24 ? 1 : v < 7 ? -1.6 : v < 14 ? -0.8 : 0)); p.r(12, 5, 1.4, 31, R, 1.8); p.r(27, 2, 1.4, 37, R, 4.2); p.disc(38, 20.5, 6, R, 4.2, { rv: 20.5 }); p.disc(38.6, 20, 4, 'INK', 1, { rv: 17 }); p.curve([[38, 39], [47, 26], [45, 5]], 1.4, 'STEEL', 4); });
      T.card({ x: 20, z: -6, w: 100, h: 12 }, (p) => { p.tube(0, 3, 76, 6, 2.6, 'TIMBER', 4); for (let j = 0; j < 9; j++) p.tube(76, 6, 84 + 13 * p.rnd(), 1 + 8 * p.rnd(), 2, 'CLOTH', 2.6 + 1.6 * p.rnd()); });
      return;
    }
    T.caster(0, 0, 2, 40, 28); T.under(0, 2, 46, 26, 1);
    T.card({ x: 2, y: 30, z: 20, w: 46, h: 118 }, (p) => { const u = 20, v = u + a; p.tube(u, 0, v, 114, 3.4, 'TIMBER', 4); p.tube(v - 0.6, 106, v, 116, 4, 'IRON', 2.4); });
    T.card({ y: 7, z: 2, w: 50, h: 40, shadow: true }, (p) => {
      p.poly([[7, 0], [41, 0], [48, 31], [1, 31]], R, 3.2, (u) => { const c = (u - 24) / 22; return c < -0.72 ? -0.7 : c < -0.3 ? 1 : c > 0.66 ? -1.5 : c > 0.3 ? -0.7 : 0; }); p.r(5, 9, 38, 1.4, R, 1.8); p.r(4, 20, 40, 1.4, R, 4.2); for (let i = 0; i < 4; i++) p.r(9 + 28 * p.rnd(), 2 + 16 * p.rnd(), 3, 2, 'RUST', 2.6);
      p.disc(24.5, 32, 23.5, R, 4.4, { rv: 5 }); p.disc(24.5, 32, 21, 'INK', 1, { rv: 3.4 }); p.r(12, 30.6, 15, 1.2, 'AQUA', 2.4);          // the mouth, and the water that stands in it
    });
    T.card({ x: 4, y: 20, z: -1, w: 46, h: 32 }, (p) => { p.poly([[17, 31], [27, 31], [29, 25], [14, 25]], 'IRON', 2.8); for (let j = 0; j < 15; j++) { const u = 15 + j, e = 3 + 38 * (j / 14), v = (j > 9 ? 1 : 15) + 7 * p.rnd(); p.curve([[u, 26], [(u + e) / 2 + 2, 21], [e, v]], 2, 'CLOTH', 2.2 + 2 * p.rnd()); } });      // its grey strings: most in the pail, some over the rim
    if (o.cloth ?? T.rnd() > 0.4) T.card({ x: 16, y: 24, z: -1, w: 15, h: 16 }, (p) => p.poly([[0, 14], [14, 15], [13, 4], [9, 0], [5, 3], [1, 1]], 'OXBLOOD', 2.8, (u) => (u > 5 && u < 8 ? -1 : 0)));
  }, { deep: 36 }),
  // a clipboard on its nail, a pencil on a string, and the nail beside it that lacks one. state: there | gone
  clipboard_hook: thing([58, 42], (T, o) => {
    const st = o.state ?? 'there', n = T.rnd() > 0.5 ? 2 : 1, tilt = 5 * (T.rnd() - 0.5);
    T.card({ w: 56, h: 42 }, (p) => {
      p.wood(0, 34, 56, 6, 3); for (const u of [13, 41]) p.r(u, 36, 2.4, 3, 'STEEL', 5); const has = st === 'gone' ? [] : n > 1 ? [0, 1] : [T.seed % 2];
      for (const i of [0, 1]) { const u = 2 + i * 28, e = i ? tilt : -tilt * 0.6; if (!has.includes(i)) { p.r(u + 2, 6, 21, 27, 'PLASTER', 2); p.r(u + 2, 6, 21, 1, 'PLASTER', 1.4); continue; }
        p.poly([[u, 1 + e * 0.3], [u + 24, 1 - e * 0.3], [u + 24 + e * 0.4, 34], [u + e * 0.4, 34]], 'SEPIA', 2.6); p.r(u + 2, 4, 20, 27, 'PAPER', i ? 2.4 : 3); p.lines(u + 4, 8, 16, 18, 'IRON', 2.2); p.r(u + 7, 30, 10, 4, 'STEEL', 4.4); if (i === T.seed % 2) { p.r(u + 4, 14, 13, 2, 'OXBLOOD', 3); p.tube(u + 23, 30, u + 25, 9, 0.8, 'IRON', 3); p.tube(u + 25, 9, u + 24, 2, 1.8, 'TARP', 4); } else p.poly([[u + 15, 4], [u + 22, 4], [u + 22, 12]], 'SAND', 2.4); }
    });
  }, { deep: 6, up: 118 }),
  // a wheeled bag of washing. load: full | empty | odd (something in it is not washing)
  linen_cart: thing([104, 108], (T, o) => {
    const k = o.load ?? T.pick(['full', 'full', 'odd']);
    T.card({ z: 50, w: 92, h: 96 }, (p) => { castor(p, 8, 4); castor(p, 82, 4); p.cyl(3, 10, 3, 84, 'STEEL', 2); p.cyl(85, 10, 3, 84, 'STEEL', 2); p.tube(3, 92, 88, 92, 3, 'STEEL', 2.6); p.fill(8, 20, 76, 66, 'CLOTH', 2, { chip: 0 }); });
    if (k !== 'empty') T.card({ y: 74, z: 20, w: 84, h: 36 }, (p) => { const f = folds(T.seed, 9, 0.6); p.poly([[0, 0], [2, 14], [12, 22], [22, 18], [34, 29], [48, 24], [60, 31], [74, 20], [84, 12], [84, 0]], 'CLOTH', 4.2, f); p.poly([[40, 8], [56, 26], [66, 24], [60, 6]], 'GREEN', 3.6); if (k === 'odd') { p.tube(20, 16, 12, 30, 4, 'SEPIA', 3); p.r(8, 28, 8, 5, 'SEPIA', 2.4); p.r(9, 24, 6, 1.6, 'STEEL', 5); } });
    T.card({ w: 94, h: 98, shadow: true }, (p) => { castor(p, 8, 4.6); castor(p, 84, 4.6); const f = folds(T.seed + 3, 12, 0.04, 60); p.poly([[6, 84], [87, 84], [85, 24], [76, 15], [50, 12], [20, 14], [9, 22]], 'CLOTH', 3.3, (u, v) => f(u, v) * 0.8 + (v > 78 ? 0.8 : v < 24 ? -0.8 : 0)); p.cyl(3, 10, 3.4, 84, 'STEEL', 4); p.cyl(86, 10, 3.4, 84, 'STEEL', 3.6); p.cyl(2, 82, 88, 4, 'STEEL', 4.4, { axis: 'h' }); p.tube(4, 13, 88, 13, 3, 'STEEL', 3); p.r(34, 46, 24, 13, 'NAVY', 2.6); if (p.k > 0.3) p.text(36, 57.6, 'B3', 'PAPER', 3); });
  }, { deep: 52 }),
  // wood, iron bands, paper seals, a stencil. state: sealed | open (lid off, straw) | broken | chained · size: s | m | l
  sealed_crate: thing([124, 116], (T, o) => {
    const st = o.state ?? T.pick(['sealed', 'sealed', 'chained']), q = o.size ?? T.pick(['m', 'l', 's']), [w, h, d] = q === 's' ? [58, 46, 44] : q === 'l' ? [116, 100, 84] : [86, 70, 62];
    const c = T.block({ w, h, d, side: (/** @type {Pen} */ p) => { p.wood(0, 0, p.w, h, 2.4, { p: 14 }); p.wood(0, 0, p.w, 8, 3); p.wood(0, h - 8, p.w, 8, 3); }, top: (/** @type {Pen} */ p) => { if (st === 'open' || st === 'broken') { p.fill(0, 0, p.w, p.h, 'INK', 0.6, { chip: 0 }); for (let i = 0; i < 90; i++) p.r(4 + (p.w - 10) * p.rnd(), 4 + (p.h - 10) * p.rnd(), 5, 1.6, 'SAND', 2.4 + 2 * p.rnd()); } else p.wood(0, 0, p.w, p.h, 3.8, { p: 14 }); } }, (p) => {
      p.wood(0, 0, w, h, 3, { p: 15, vary: 1.5 }); for (const u of [0, w - 9]) p.wood(u, 0, 9, h, 3.7, { dir: 'v' }); p.wood(9, 0, w - 18, 8, 3.8); p.wood(9, h - 8, w - 18, 8, 4); if (q === 'l') p.tube(9, 8, w - 9, h - 8, 8, 'TIMBER', 3.6); for (const [u, v] of [[3, 3], [w - 6, 3], [3, h - 6], [w - 6, h - 6]]) p.r(u, v, 3, 3, 'IRON', 2.4);
      for (const u of [w * 0.24, w * 0.72]) { p.fill(u, 0, 4.4, h, 'IRON', 3, { chip: 0.6, under: 'RUST' }); }
      if (st !== 'broken') p.text(w * 0.34, h * 0.62, o.mark ?? (T.seed % 2 ? 'NO ' + (1 + (T.seed % 9)) : 'L-' + (10 + (T.seed % 80))), 'PAPER', 2.5); if (st === 'sealed') { p.poly([[w * 0.42, h], [w * 0.56, h], [w * 0.55, h * 0.7], [w * 0.43, h * 0.72]], 'PAPER', 2.9); p.disc(w * 0.49, h * 0.8, 4.6, 'OXBLOOD', 4, { rim: 2.4 }); }
      if (st === 'broken') { p.poly([[w * 0.34, 10], [w * 0.68, 12], [w * 0.62, h * 0.66], [w * 0.4, h * 0.58]], 'INK', 0.6); p.poly([[w * 0.3, h * 0.2], [w * 0.5, h * 0.24], [w * 0.47, h * 0.33], [w * 0.3, h * 0.3]], 'TIMBER', 4); }
    });
    if (st === 'sealed') T.card({ x: w * -0.01, y: h, z: 0, w: 14, h: 2 }, (p) => p.r(0, 0, 12, 2, 'PAPER', 3)); if (st === 'chained') T.card({ y: h * 0.34, z: -2, w: w + 3, h: 24 }, (p) => { for (let u = 0; u < p.w; u += 3.4) p.r(u, 13 - 5 * Math.sin((u / p.w) * 3.14), 2.6, 2.6, 'STEEL', (Math.round(u / 3.4) & 1) ? 5 : 3); p.fill(p.w / 2 - 6, 0, 12, 10, 'BRONZE', 4, { chip: 0 }); });
    if (st === 'open') T.side({ x: w / 2 + 16, y: 0, z: -4, w: d, h: h * 0.9 }, (p) => p.wood(0, 0, d, h * 0.9, 3, { p: 14 })); if (st === 'broken') T.floor(0, -24, w + 30, 22, (p) => { for (let i = 0; i < 40; i++) p.r(6 + w * p.rnd(), 2 + 16 * p.rnd(), 6, 2, 'SAND', 2.6 + 2 * p.rnd()); p.poly([[w * 0.5, 4], [w * 0.9, 7], [w * 0.88, 12], [w * 0.48, 9]], 'TIMBER', 4); }); void c;
  }, { deep: 86 }),
  // a drum of steel. mark: none | hazard | number · state: shut | leaking | tipped · n: how many together
  waste_drum: thing([124, 92], (T, o) => {
    const n = o.n ?? T.pick([1, 2, 3]), st = o.state ?? 'shut', drum = (/** @type {number} */ x, /** @type {number} */ z, /** @type {number} */ i) => { const R = o.color ?? ['TARP', 'NAVY', 'STEEL', 'PINE'][Math.floor(4 * h2(i, 1, T.seed))]; T.caster(x, 40, z + 4, 54, 50); T.card({ x, z: z + 16, w: 60, h: 92, shadow: true }, (p) => { p.disc(30, 84, 28, R, 2, { rv: 5 }); p.cyl(2, 3, 56, 81, R, 3, { chip: 1 }); p.disc(30, 84, 28, R, 4, { rv: 4.4, rim: 2.4 }); p.disc(18, 84, 3, 'IRON', 2, { rv: 1.6 }); for (const v of [3, 29, 56, 81]) { p.cyl(1, v, 58, 2.6, R, 4, { chip: 0.5 }); p.r(2, v - 1.4, 56, 1.2, R, 1.4); } if ((o.mark ?? (h2(i, 3, T.seed) > 0.4 ? 'hazard' : 'number')) === 'hazard') { p.poly([[20, 33], [42, 33], [31, 53]], R === 'TARP' ? 'IRON' : 'TARP', R === 'TARP' ? 1.4 : 4); p.r(29.6, 38, 3, 7, R === 'TARP' ? 'TARP' : 'IRON', R === 'TARP' ? 4 : 1); } else { p.fill(18, 34, 24, 16, 'PAPER', 2.7, { chip: 0 }); p.r(21, 42, 16, 4, 'IRON', 2); } if (st === 'leaking' && i === 0) { p.poly([[40, 30], [44, 30], [46, 4], [38, 4]], 'CRT', 1); } }); };
    if (st === 'tipped') { T.caster(0, 24, 4, 84, 52); T.floor(-60, -18, 90, 26, (p) => { p.disc(46, 13, 40, o.fluid ?? 'CRT', 1, { rv: 9 }); p.disc(60, 9, 16, o.fluid ?? 'CRT', 2, { rv: 4 }); }); T.card({ w: 92, h: 60, shadow: true }, (p) => { const R = o.color ?? 'TARP'; p.cyl(8, 1, 78, 56, R, 3, { axis: 'h', chip: 1 }); for (const u of [30, 56, 84]) p.cyl(u, 0, 3, 58, R, 4, { axis: 'h' }); p.disc(8, 29, 6, R, 2.6, { rv: 28, rim: 4 }); p.disc(8, 20, 1.8, 'INK', 0, { rv: 4 }); }); return; }
    const P = n === 1 ? [[0, 0]] : n === 2 ? [[-30, 4], [32, 12]] : [[0, 56], [-34, 4], [30, 10]]; P.forEach(([x, z], i) => drum(x, z, n - 1 - i)); if (st === 'leaking') { T.floor(n > 1 ? 30 : 10, -20, 84, 28, (p) => { p.disc(40, 14, 36, 'CRT', 1, { rv: 10 }); p.disc(50, 10, 16, 'CRT', 2, { rv: 4 }); }); T.lamp(12, 6, -14, 'crt', 0.3, 1.4); }
  }, { deep: 62, ramps: ['CRT'] }),
  // a small steel case that somebody set down. state: shut | open (foam, one place empty) · seal
  specimen_case: thing([64, 62], (T, o) => {
    const st = o.state ?? 'shut'; if (st === 'open') T.card({ z: 30, w: 62, h: 62 }, (p) => { p.fill(0, 20, 60, 38, 'STEEL', 2.8, { chip: 0.4 }); p.fill(4, 24, 52, 30, 'IRON', 2, { chip: 0, weave: true }); p.paper(20, 30, 18, 20, 2.7); });
    T.block({ w: 60, h: 24, d: 34, side: ['STEEL', 2.4], top: (/** @type {Pen} */ p) => { if (st === 'open') { p.fill(0, 0, p.w, p.h, 'IRON', 1.8, { chip: 0, weave: true }); p.fill(6, 6, 12, 22, 'AQUA', 3.4, { chip: 0 }); p.fill(24, 6, 12, 22, 'INK', 0.5, { chip: 0 }); p.fill(42, 6, 12, 22, 'AQUA', 3, { chip: 0 }); } else { p.fill(0, 0, p.w, p.h, 'STEEL', 4.4, { chip: 0.4 }); p.r(4, 10, p.w - 8, 2, 'STEEL', 3); p.r(4, 22, p.w - 8, 2, 'STEEL', 3); } } }, (p) => { p.fill(0, 0, 60, 24, 'STEEL', 3.6, { chip: 0.7 }); p.r(0, 15, 60, 1.4, 'IRON', 2); for (const u of [10, 44]) p.fill(u, 11, 6, 8, 'BRONZE', 4, { chip: 0 }); p.r(22, 5, 15, 7, 'PAPER', 2.8); p.r(24, 8, 10, 2, 'OXBLOOD', 3); if (o.seal ?? st === 'shut') p.r(28, 12, 5, 12, 'PAPER', 3); });
    if (st !== 'open') T.card({ y: 24, z: 14, w: 26, h: 9 }, (p) => p.curve([[3, 0], [4, 6], [13, 7], [22, 6], [23, 0]], 2, 'IRON', 3));
  }, { deep: 34 }),
  // ======================================================================== more of the corridor
  // a row of seats against the wall. seats: n · state: whole | torn (one seat split) | broken (one seat gone) · left: a hat, a paper, a bag
  waiting_bench: thing([216, 92], (T, o) => {
    const n = o.seats ?? 4, w = n * 52, st = o.state ?? T.pick(['whole', 'torn', 'whole', 'broken']), R = o.color ?? T.pick(['OXBLOOD', 'GREEN', 'NAVY']), bad = T.seed % n;
    T.card({ z: 40, w, h: 46 }, (p) => { for (const u of [16, w - 22]) p.tube(u + 3, 0, u + 3, 42, 4, 'STEEL', 2); }); T.caster(0, 40, 2, w, 40);
    for (let i = 0; i < n; i++) { const x = -w / 2 + 26 + i * 52, gone = st === 'broken' && i === bad; if (gone) continue;
      T.card({ x, y: 50, z: 42, w: 48, h: 42 }, (p) => { p.fill(0, 0, 47, 40, R, 3.1 + 0.5 * h2(i, 1, T.seed), { chip: 0, vary: 0.8 }); p.hole(0, 38, 3, 3); p.hole(44, 38, 4, 3); p.r(4, 36, 38, 2, R, 4.6); for (const u of [15, 31]) p.r(u, 4, 1, 30, R, 2); });
      T.block({ x, y: 40, z: 2, w: 47, h: 8, d: 42, side: [R, 2], top: [R, 4, 0] }, (p) => { p.fill(0, 0, 47, 8, R, 3.2, { chip: 0, vary: 0.6 }); if (st === 'torn' && i === bad) { p.poly([[12, 2], [30, 3], [26, 8], [15, 8]], 'SAND', 4); p.r(18, 0, 3, 4, 'SAND', 3); } }); }
    T.card({ w, h: 44 }, (p) => { p.cyl(0, 35, w, 5, 'STEEL', 4, { axis: 'h' }); for (const u of [16, w - 22]) { p.tube(u + 3, 0, u + 3, 36, 4.6, 'STEEL', 4); p.tube(u - 5, 1, u + 11, 1, 3, 'IRON', 3); } });
    const k = o.left ?? T.pick(['paper', 'hat', 'bag', 'none']), x = -w / 2 + 26 + ((bad + 1) % n) * 52; if (k === 'hat') T.card({ x, y: 48, z: 14, w: 34, h: 17 }, (p) => { p.disc(16, 3, 15, 'SEPIA', 2.6, { rv: 2.6 }); p.poly([[7, 4], [25, 4], [23, 15], [16, 13], [9, 15]], 'SEPIA', 3.4); p.r(7, 4, 18, 3, 'IRON', 2); }); if (k === 'paper') T.card({ x, y: 48, z: 12, w: 36, h: 12 }, (p) => { p.poly([[0, 0], [30, 0], [34, 5], [18, 9], [3, 5]], 'PAPER', 2.9); p.lines(5, 1, 22, 5, 'IRON', 2.4, 2); }); if (k === 'bag') T.card({ x, y: 48, z: 12, w: 36, h: 32 }, (p) => { p.poly([[1, 0], [33, 0], [31, 17], [26, 21], [8, 21], [3, 17]], 'SEPIA', 3, (u, v) => (v > 18 ? 1 : 0)); p.curve([[11, 20], [13, 28], [21, 28], [23, 20]], 2, 'SEPIA', 2); p.r(14, 17, 6, 4, 'BRONZE', 4); });
  }, { deep: 48, seat: [-24, 48] }),
  // a heavy chair with straps. state: ready | undone | torn (a strap ripped out) · cap: the thing over its head
  restraint_chair: thing([92, 150], (T, o) => {
    const st = o.state ?? 'ready', R = o.color ?? T.pick(['OXBLOOD', 'SEPIA', 'GREEN']);
    T.block({ y: 0, z: 2, w: 66, h: 7, d: 62, side: ['IRON', 2], top: ['IRON', 3.2, 0] }, (p) => p.fill(0, 0, 66, 7, 'IRON', 3, { chip: 1, under: 'RUST' })); T.card({ z: 30, w: 30, h: 44 }, (p) => { p.cyl(8, 6, 13, 36, 'STEEL', 3); p.cyl(5, 6, 19, 6, 'IRON', 3, {}); });
    T.card({ y: 48, z: 48, w: 62, h: 102 }, (p) => { p.poly([[4, 0], [56, 0], [54, 72], [44, 78], [44, 98], [16, 98], [16, 78], [6, 72]], R, 3, (u, v) => (v > 94 ? 1.2 : u < 9 ? 0.6 : u > 51 ? -0.9 : 0)); for (let v = 14; v < 70; v += 15) p.r(8, v, 44, 1.2, R, 1.8); for (const [u, v] of [[20, 21], [38, 21], [20, 36], [38, 36], [20, 51], [38, 51]]) p.r(u, v, 2.4, 2.4, R, 1.2); p.r(14, 82, 32, 5, 'SEPIA', 3.6); p.r(27, 81, 6, 7, 'STEEL', 5); });
    T.block({ y: 42, z: 4, w: 58, h: 11, d: 48, side: [R, 2], top: [R, 4, 0] }, (p) => { p.fill(0, 0, 58, 11, R, 3.1, { chip: 0, vary: 0.6 }); if (st === 'torn') p.poly([[34, 2], [46, 3], [42, 11], [36, 10]], 'SAND', 4); });
    for (const x of [-36, 36]) { T.block({ x, y: 66, z: 2, w: 10, h: 6, d: 46, side: [R, 2], top: [R, 4, 0] }, (p) => p.fill(0, 0, 10, 6, R, 3.4, { chip: 0 })); T.card({ x, y: 7, z: 8, w: 8, h: 60 }, (p) => p.cyl(1, 0, 5, 60, 'STEEL', 3.6)); }
    T.card({ z: -1, w: 92, h: 84 }, (p) => { if (st === 'ready') for (const u of [5, 77]) { p.fill(u, 62, 12, 13, 'SEPIA', 3.8, { chip: 0 }); p.r(u + 3, 66, 6, 4, 'STEEL', 5); } else { p.curve([[9, 72], [4, 62], [10, 46], [6, 34]], 3, 'SEPIA', 3.8); p.r(4, 30, 5, 5, 'STEEL', 5); if (st === 'undone') { p.curve([[83, 72], [88, 60], [82, 48], [85, 40]], 3, 'SEPIA', 3.4); p.r(83, 36, 5, 5, 'STEEL', 5); } else { p.r(80, 70, 6, 3, 'SEPIA', 3); p.curve([[80, 72], [83, 76], [88, 75]], 2, 'SEPIA', 4); } } p.fill(22, 10, 48, 5, 'IRON', 3, {}); p.fill(28, 22, 9, 15, 'SEPIA', 3.4, { chip: 0 }); p.fill(54, 22, 9, 15, 'SEPIA', 3.2, { chip: 0 }); });
    if (o.cap) T.card({ y: 140, z: 40, w: 44, h: 56 }, (p) => { p.disc(22, 6, 15, 'STEEL', 4, { rv: 9 }); p.r(6, 0, 32, 3, 'IRON', 2); p.curve([[18, 14], [14, 26], [20, 40], [19, 56]], 2.8, 'IRON', 2.4); p.curve([[27, 13], [33, 24], [24, 40], [24, 56]], 1.4, 'OXBLOOD', 3); });
  }, { deep: 66, seat: [0, 54] }),
  // the counter of a hospital or a station: bell, book, a glass with a hole. state: open | shut (blind down) · glass: false
  reception_counter: thing([236, 212], (T, o) => {
    const st = o.state ?? 'open', w = o.w ?? 226, gl = o.glass !== false;
    if (gl) T.card({ y: 104, z: 50, w: w - 16, h: 96 }, (p) => { p.fill(0, 0, p.w, 96, st === 'shut' ? 'CREAM' : 'TILE', st === 'shut' ? 3 : 1.6, { chip: 0, dirt: 0.5 }); if (st !== 'shut') { for (let r = 0; r < 4; r++) for (let c = 0; c < 9; c++) { const u = 12 + c * 12, v = 26 + r * 15; p.r(u, v, 11, 13, 'TIMBER', 2); p.r(u + 1, v + 1, 9, 9, 'INK', 1); if (h2(r, c, T.seed) > 0.45) p.r(u + 2, v + 1, 7, 4 + 4 * h2(c, r, 2), h2(c, r, 5) > 0.8 ? 'OXBLOOD' : 'PAPER', 2.6); } p.fill(134, 20, 30, 48, 'PAPER', 2, { chip: 0 }); p.r(138, 52, 22, 10, 'NAVY', 3); p.lines(138, 24, 22, 24, 'IRON', 2.4); } });
    T.caster(0, 60, 4, w, 50);
    T.block({ z: 4, w: w - 8, h: 102, d: 50, side: ['TIMBER', 2.2, 1], top: ['TIMBER', 3] }, (p) => { p.wood(0, 0, p.w, 102, 2.8, { dir: 'v', p: 26 }); p.fill(0, 0, p.w, 12, 'IRON', 2, { chip: 0.5 }); for (let u = 8; u < p.w - 30; u += 44) { p.r(u, 18, 36, 1.4, 'TIMBER', 1.6); p.r(u, 92, 36, 1.4, 'TIMBER', 4.4); p.r(u, 18, 1.4, 74, 'TIMBER', 1.6); } p.run(40, 90, 40, 'TIMBER', 1.6); });
    T.block({ y: 102, w, h: 5, d: 58, side: ['TIMBER', 2.6], top: ['TIMBER', 4.4, 0] }, (p) => p.wood(0, 0, w, 5, 4.2));
    clutter(T, -w * 0.42, -w * 0.08, 107, 8, 2, ['phone', 'pens', 'plant', 'spike', 'folders']);
    T.card({ x: 34, y: 107, z: 8, w: 52, h: 9 }, (p) => { p.poly([[0, 0], [25, 0], [25, 5], [4, 5]], 'PAPER', 3.2); p.poly([[25, 0], [50, 0], [46, 5], [25, 5]], 'PAPER', 2.6); p.r(7, 2, 12, 1, 'IRON', 2); p.tube(32, 2, 42, 6, 1, 'OXBLOOD', 3); }); T.card({ x: 72, y: 107, z: 6, w: 14, h: 9 }, (p) => { p.disc(6, 2, 6, 'BRONZE', 4, { rv: 5 }); p.r(5, 7, 2, 2, 'BRONZE', 5); p.r(0, 0, 13, 2, 'IRON', 2); });
    if (gl) T.card({ y: 107, z: 26, w, h: 104, shadow: true }, (p) => { for (const u of [0, w * 0.36, w * 0.7, w - 6]) p.wood(u, 0, 6, 102, 3.4, { dir: 'v' }); p.wood(0, 94, w, 9, 3.6); if (st === 'shut') { p.fill(6, 4, w - 12, 90, 'CREAM', 3.2, { chip: 0, vary: 0.3 }); for (let v = 8; v < 92; v += 6) p.r(6, v, w - 12, 1.4, 'CREAM', 2.2); p.fill(w * 0.42, 40, 44, 18, 'PAPER', 3, { chip: 0 }); p.r(w * 0.42 + 5, 46, 34, 5, 'OXBLOOD', 2.4); } else { p.glint(7, 4, w * 0.36 - 8, 89, 0.3); p.glint(w * 0.36 + 7, 4, w * 0.34 - 8, 89, 0); p.glint(w * 0.7 + 7, 4, w * 0.3 - 14, 89, 0.1); } p.plate(w * 0.5, 104, o.text ?? T.pick(['DESK', 'INQUIRIES', 'PASSES', 'RECORDS']), 'IRON', 2, 'BRONZE', 4.4); });
    if (T.on && st !== 'shut') { const l = T.card({ y: 196, z: 44, w: 70, h: 5 }, (p) => p.fill(0, 0, 70, 5, 'STEEL', 3)); T.lit(l, 2, 0.6, 66, 2.6, 'SALT', 3, { e: 1.2 }); T.lamp(0, 176, 34, 'cold', 0.7, 2.4); }
  }, { deep: 64, ramps: ['SALT'] }),
  // where the guard sits: a box of steel and glass. state: manned (light on, a cap on the sill, nobody) | dark | smashed
  guard_booth: thing([152, 246], (T, o) => {
    const st = o.state ?? 'manned', w = 142, h = 232, R = o.color ?? T.pick(['GREEN', 'STEEL', 'CREAM']); if (st !== 'manned') T.on = false; const a = T.on ? 2.8 : 1.3;
    T.card({ y: 90, z: 96, w: w - 8, h: 130 }, (p) => { p.fill(0, 0, p.w, 130, 'PLASTER', a, { chip: 0, dirt: 0 }); p.fill(12, 56, 40, 38, 'SEPIA', a + 0.4, { chip: 0 }); for (let i = 0; i < 8; i++) { const u = 16 + (i % 4) * 9, v = 62 + Math.floor(i / 4) * 15; p.r(u, v + 4, 3, 2, 'BRONZE', 4); p.r(u + 1, v, 1.4, 5, 'STEEL', 4); } p.fill(66, 50, 22, 32, 'PAPER', 2, { chip: 0 }); p.r(68, 70, 18, 9, 'NAVY', 3); p.tube(104, 96, 104, 58, 2, 'IRON', 2); p.poly([[98, 92], [112, 92], [116, 40], [96, 40]], 'NAVY', a - 0.6); });
    T.block({ w, h: 90, d: 100, side: [R, 2.2, 1], top: [R, 3, 0] }, (p) => { p.fill(0, 0, w, 90, R, 3, { chip: 0.9, under: 'RUST', dirt: 1 }); p.fill(8, 12, w - 16, 66, R, 3.3, { chip: 0.4 }); p.r(0, 0, w, 6, 'IRON', 1.6); });
    T.block({ y: 90, z: -10, w: w + 6, h: 4, d: 28, side: ['STEEL', 2.4], top: ['STEEL', 4, 0] }, (p) => p.fill(0, 0, w + 6, 4, 'STEEL', 4, {}));
    for (const x of [-w / 2 + 4, w / 2 - 4]) for (const z of [0, 92]) T.card({ x, y: 90, z, w: 8, h: 126 }, (p) => p.fill(0, 0, 8, 126, R, z ? 2 : 3.2, { chip: 0.5, under: 'RUST' }));
    T.card({ y: 94, z: 2, w: w - 14, h: 122 }, (p) => { p.r(p.w * 0.5 - 2, 0, 4, 122, R, 3); if (st === 'smashed') { p.poly([[0, 0], [30, 0], [14, 26], [0, 40]], 'SNOW', 4); p.poly([[p.w * 0.5 - 2, 122], [p.w * 0.5 - 30, 122], [p.w * 0.5 - 2, 84]], 'SNOW', 4.4); p.crack(p.w * 0.76, 62, 28, 'SNOW', 5, 8); } else { p.glint(2, 2, p.w * 0.5 - 6, 116, 0.3); p.glint(p.w * 0.5 + 3, 2, p.w * 0.5 - 6, 116, 0); } p.disc(p.w * 0.25, 30, 6, 'IRON', 2, { rim: 3.4, rimR: 'STEEL' }); });
    T.block({ y: 214, z: -6, w: w + 12, h: 14, d: 114, side: [R, 2], top: [R, 3, 0] }, (p) => { p.fill(0, 0, w + 12, 14, R, 3, { chip: 0.8, under: 'RUST' }); p.plate(w * 0.42, 12.6, o.text ?? 'POST ' + (1 + (T.seed % 6)), 'IRON', 2, 'PAPER', 3); });
    if (st !== 'smashed') { T.card({ x: 32, y: 94, z: -4, w: 30, h: 14 }, (p) => { p.poly([[2, 4], [26, 4], [28, 11], [14, 13], [2, 10]], 'NAVY', 3.6, (u, v) => (v > 10 ? 1 : 0)); p.r(4, 2, 22, 3, 'INK', 2); p.r(12, 7, 4, 3, 'BRONZE', 5); }); clutter(T, -54, -10, 94, -6, 1, ['mug', 'phone', 'ashtray']); }
    if (T.on) { const l = T.card({ y: 206, z: 60, w: 60, h: 5 }, (p) => p.fill(0, 0, 60, 5, 'STEEL', 3)); T.lit(l, 2, 0.6, 56, 2.6, 'GLOW', 3, { e: 1.3 }); T.lamp(0, 176, 40, 'lamp', 1, 3); } if (st === 'smashed') T.floor(-10, -26, 110, 20, (p) => { for (let i = 0; i < 24; i++) p.r(5 + 96 * p.rnd(), 2 + 14 * p.rnd(), 2 + 5 * p.rnd(), 2.2, 'SNOW', 4 + p.rnd()); });
  }, { deep: 110, ramps: ['GLOW'] }),
  // a tube under the ceiling. state: on | flicker | off | hanging (one chain gone) · color: cold | lamp | red
  tube_light: thing([136, 58], (T, o) => {
    const st = o.state ?? 'on', col = o.color ?? 'cold', hang = st === 'hanging', G = col === 'red' ? 'RED' : col === 'lamp' ? 'GLOW' : 'SALT'; if (st === 'off' || (hang && o.on !== true)) T.on = false;
    const c = T.card({ w: 134, h: 60 }, (p) => { if (hang) { p.cyl(112, 42, 2, 18, 'IRON', 2.6); p.curve([[12, 60], [10, 50], [15, 44], [12, 38]], 1, 'IRON', 3); p.poly([[6, 0], [2, 9], [122, 46], [128, 38]], 'STEEL', 4.4, (u, v) => (v > 7 + u * 0.3 ? 1 : 0)); p.poly([[9, 0], [6, 3], [122, 37.6], [125, 34]], 'TILE', 5); p.r(4, 2, 5, 5, 'IRON', 2); return; } p.cyl(20, 9, 2, 51, 'IRON', 2.6); p.cyl(112, 9, 2, 51, 'IRON', 2.6); p.poly([[2, 3], [132, 3], [122, 11], [12, 11]], 'STEEL', 3.2, (u, v) => (v > 9 ? 1 : 0)); p.r(6, 0, 4, 4, 'IRON', 2); p.r(124, 0, 4, 4, 'IRON', 2); p.r(10, 0, 114, 2.6, 'TILE', 3.6); for (let i = 0; i < 4; i++) p.r(14 + 100 * p.rnd(), 4 + 4 * p.rnd(), 5 + 9 * p.rnd(), 2, i & 1 ? 'RUST' : 'STEEL', 2.2); });
    if (!T.on) return; const bad = st === 'flicker', gate = bad ? (/** @type {number} */ t) => (h1(Math.floor(t * 4) + T.seed) > 0.34 ? 1 : 0.22) : undefined;
    T.lit(c, 10, 0, 114, 2.8, G, 3, { e: 1.7, ...(gate ? { blink: gate } : {}) }); T.lamp(0, -6, -6, col, o.k ?? 1, o.reach ?? 5, gate ? { live: true, blink: gate } : {});
  }, { deep: 16, up: 246, ramps: ['SALT', 'GLOW', 'RED'] }),
  // the board that says which room is calling. rooms: n · calling: index, -1 none · all: every lamp at once
  call_board: thing([92, 62], (T, o) => {
    const n = 12, call = o.calling ?? T.seed % n;
    const c = T.block({ w: 88, h: 58, d: 9, side: ['TIMBER', 2.4], top: ['TIMBER', 3.8, 0] }, (p) => { p.wood(0, 0, 88, 58, 3); p.fill(5, 5, 78, 48, 'IRON', 2, { chip: 0 }); for (let i = 0; i < n; i++) { const u = 8 + (i % 4) * 19, v = 38 - Math.floor(i / 4) * 15; p.fill(u, v, 16, 12, 'PAPER', i === (T.seed >> 3) % n ? 1 : 2, { chip: 0 }); p.r(u + 2, v + 2, 7, 2, 'IRON', 2); } });
    if (!T.on) return; for (let i = 0; i < n; i++) if (o.all || i === call) T.lit(c, 8 + (i % 4) * 19, 38 - Math.floor(i / 4) * 15, 16, 12, 'RED', 2.6, { e: 1.2, blink: (t) => ((t * 0.9 + (o.all ? h1(i) : 0)) % 1 < 0.6 ? 1 : 0.14) }); if (call >= 0 || o.all) T.lamp(0, 28, -14, 'red', 0.3, 1.4);
  }, { deep: 10, up: 128, ramps: ['RED'] }),
  // wire cages on a rack, straw in them. state: kept (something small breathes) | empty | open | burst
  lab_cages: thing([142, 176], (T, o) => {
    const st = o.state ?? 'kept', w = 136, rows = 3, cols = 2, out = T.seed % 6; const c = T.card({ z: 40, w, h: 170 }, (p) => p.fill(0, 12, w, 156, 'INK', 1.2, { chip: 0, bevel: 0 }));
    for (let r = 0; r < rows; r++) T.block({ y: 14 + r * 52, z: 1, w, h: 4, d: 44, side: ['STEEL', 2], top: ['SAND', 2.6, 0], shadow: false }, (p) => p.fill(0, 0, w, 4, 'STEEL', 3.6, { chip: 0.6, under: 'RUST' }));
    const f = T.card({ w, h: 174, shadow: true }, (p) => {
      for (let r = 0; r < rows; r++) for (let q = 0; q < cols; q++) { const i = r * 2 + q, u = 5 + q * 65, v = 18 + r * 52, W = 61, H = 44; for (let j = 0; j < 14; j++) p.r(u + 2 + 54 * p.rnd(), v + 3 * p.rnd(), 7, 1.6, 'SAND', 2.6 + 1.6 * p.rnd());
        if ((st === 'kept' && h2(i, 2, T.seed) > 0.4) || (st !== 'empty' && st !== 'kept' && i !== out && h2(i, 2, T.seed) > 0.5)) { const a = u + 10 + 26 * h2(i, 3, T.seed); p.disc(a + 7, v + 5, 9, i % 2 ? 'SEPIA' : 'CLOTH', i % 2 ? 2.6 : 3.4, { rv: 6.4 }); p.disc(a + 15, v + 7, 4, i % 2 ? 'SEPIA' : 'CLOTH', i % 2 ? 2.6 : 3.4); p.r(a + 16, v + 8, 1.6, 1.6, 'OXBLOOD', 3); } p.cyl(u + W - 11, v + 14, 5, 12, 'AQUA', 4, { chip: 0 });
        const gone = (st === 'open' || st === 'burst') && i === out; if (!gone) for (let x = u; x < u + W; x += 100 / p.s * 3) p.r(x, v, 0.6, H, 'STEEL', 3); else if (st === 'burst') for (let x = 0; x < 6; x++) p.curve([[u + 4 + x * 10, v], [u + 4 + x * 10 + (x - 2.5) * 3, v + 14], [u + 4 + x * 10 + (x - 2.5) * 7, v + 20 + 8 * p.rnd()]], 1, 'STEEL', 4); p.r(u, v + H * 0.5, W, gone ? 0.1 : 1, 'STEEL', 3); p.r(u, v + H - 1, W, 2, 'STEEL', 4); if (!gone) { p.fill(u + 20, v + H - 11, 15, 8, 'PAPER', 2.8, { chip: 0 }); p.r(u + 22, v + H - 7, 10, 1.4, 'IRON', 2); } }
      for (const u of [0, 65, w - 5]) p.fill(u, 6, 4.4, 168, 'STEEL', 3.4, { chip: 0.7, under: 'RUST' }); p.fill(0, 170, w, 4, 'STEEL', 4, {}); castor(p, 2, 3.6); castor(p, w - 4, 3.6);
    });
    if (st === 'open') T.side({ x: -w / 2 + 5 + (out % 2) * 65, y: 18 + Math.floor(out / 2) * 52, z: -44, w: 44, h: 44 }, (p) => { for (let x = 0; x < 44; x += 7) p.r(x, 0, 0.8, 44, 'STEEL', 3); for (const v of [0, 21, 42]) p.r(0, v, 44, 2, 'STEEL', 4); });
    if (st === 'burst') T.floor(0, -18, 90, 16, (p) => { for (let i = 0; i < 24; i++) p.r(6 + 74 * p.rnd(), 2 + 10 * p.rnd(), 7, 1.8, 'SAND', 2.6 + 1.6 * p.rnd()); });
    if (st === 'kept') T.act(f, (rect, t) => { for (let i = 0; i < 6; i++) if (h2(i, 2, T.seed) > 0.4) { const a = 5 + (i % 2) * 65 + 10 + 26 * h2(i, 3, T.seed), v = 18 + Math.floor(i / 2) * 52, up = (t * 1.3 + i * 0.37) % 1 < 0.5; if (up) rect(a + 2, v + 10.6, 9, 1.6, i % 2 ? 'SEPIA' : 'CLOTH', i % 2 ? 2.8 : 3.6); } }); void c;
  }, { deep: 46, ramps: ['SEPIA', 'CLOTH'] }),
  // a sloping desk with the register on it, a pen on a chain. state: open | shut | torn (pages gone) · lamp
  register_stand: thing([66, 128], (T, o) => {
    const st = o.state ?? 'open';
    T.caster(0, 60, 2, 44, 36); T.block({ z: 2, w: 48, h: 7, d: 40, side: ['TIMBER', 2], top: ['TIMBER', 3.4, 0] }, (p) => p.wood(0, 0, 48, 7, 3)); T.card({ z: 14, w: 24, h: 96 }, (p) => { p.wood(2, 5, 20, 90, 2.8, { dir: 'v', p: 7 }); p.r(2, 48, 20, 2, 'TIMBER', 4.4); });
    T.card({ y: 92, z: 0, w: 62, h: 26, shadow: true }, (p) => { p.poly([[2, 0], [58, 0], [54, 22], [6, 22]], 'TIMBER', 3.6, (u, v) => (v < 4 ? -1 : v > 20 ? 1 : 0)); p.r(1, 0, 58, 4, 'TIMBER', 2.6); if (st === 'shut') { p.poly([[10, 5], [50, 5], [47, 20], [13, 20]], 'OXBLOOD', 3); p.r(22, 11, 16, 4, 'BRONZE', 4); return; } p.poly([[8, 5], [30, 5], [30, 19], [11, 19]], 'PAPER', 3.2); p.poly([[30, 5], [52, 5], [49, 19], [30, 19]], 'PAPER', 2.5); p.r(29.4, 5, 1.4, 14, 'PAPER', 1); if (st === 'torn') { p.poly([[31, 6], [50, 6], [44, 11], [47, 15], [38, 13], [36, 18], [31, 18]], 'PAPER', 1.4); } else p.lines(33, 6, 14, 12, 'IRON', 2.4, 3); p.lines(12, 6, 15, 12, 'IRON', 2.4, 3); });
    T.card({ x: 28, y: 64, z: -2, w: 16, h: 40 }, (p) => { p.curve([[1, 38], [5, 22], [9, 10], [12, 20]], 0.8, 'STEEL', 4); p.tube(12, 20, 14, 32, 1.4, 'OXBLOOD', 4); });
    if (o.lamp) { const l = T.card({ y: 114, z: 12, w: 46, h: 30 }, (p) => { p.tube(22, 0, 22, 22, 2, 'BRONZE', 4); p.poly([[4, 16], [40, 16], [36, 26], [8, 26]], 'PINE', 3.6, (u, v) => (v > 24 ? 1 : 0)); }); if (T.on) { T.lit(l, 8, 14.4, 28, 2, 'GLOW', 3, { e: 1.3 }); T.lamp(0, 124, 0, 'lamp', 0.7, 1.7); } }
  }, { deep: 44 }),
//#KINDS
};
