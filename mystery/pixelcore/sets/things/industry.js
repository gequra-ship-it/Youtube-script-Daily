// @ts-check
// Things of work: pipes, boilers, tools, lifting gear, stores, power, railway, harbour, building site, lifts.
//
//   objects: [{ kind: 'oil_drum', x: 300, wear: 0.8, state: 'tipped' }, { kind: 'rail_signal', x: 700, depth: 3 }]
//
// EVERY KIND TAKES: wear 0..1 (rust, chips, grime; seeded when not given) · seed · depth (metres; the thing is drawn anew at the size of that
// lane, not resampled) · flip · grow (1 = true size) · front: true (stands before the hero) · shadow: false ·
// then: [{ p, f?, ...opts }] : from that paragraph on it is painted with those options as well (a valve is shut, a crate lies broken).
// What a kind has of its own stands over its entry. A design px is a px beside a person of 62 px (35.4 px a metre); x runs from the middle of the
// thing, y up is negative, 0 is the floor.
//
// HOW IT IS PAINTED. A Pad holds ramp, step and normal of each dot. Painters lay parts from back to front; finish() adds what no single part
// knows: the dark line where one part lies on another, the turned-away edge of the silhouette. Tones are the material's own step plus one band of
// form, the lamps do the rest from the normals. Highlights on metal are narrow and abrupt, on wood broad and soft (qa study: pixeljoint critiques).
// On the hero's lane the picture goes into `surface`, in other lanes it is a sprite of the space, so it takes that lane's haze, light and parallax.
// What moves or changes is kept as runs of dots and drawn live.

import { PixelBuf, materialId } from '../../engine/pixelcore.js';
import { RAMPS, addSetLight } from '../palette.js';

const PPM = 62 / 1.75, TAU = Math.PI * 2;
const clamp = (/** @type {number} */ v, /** @type {number} */ a, /** @type {number} */ b) => (v < a ? a : v > b ? b : v);
const h1 = (/** @type {number} */ n) => { let x = Math.imul(n | 0, 0x9E3779B1); x ^= x >>> 15; x = Math.imul(x, 0x85EBCA6B); x ^= x >>> 13; x = Math.imul(x, 0xC2B2AE35); return ((x ^ (x >>> 16)) >>> 0) / 4294967296; };
const h2 = (/** @type {number} */ a, /** @type {number} */ b, /** @type {number} */ s) => h1((Math.imul(a | 0, 73856093) ^ Math.imul(b | 0, 19349663) ^ Math.imul(s | 0, 83492791)) | 0);
/** soft value noise 0..1 */
function noise(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ s) {
  const i = Math.floor(x), j = Math.floor(y), a = x - i, b = y - j, u = a * a * (3 - 2 * a), v = b * b * (3 - 2 * b);
  const p = h2(i, j, s), q = h2(i + 1, j, s), r = h2(i, j + 1, s), t = h2(i + 1, j + 1, s);
  return p + (q - p) * u + (r - p) * v + (p - q - r + t) * u * v;
}

// ---- materials ---------------------------------------------------------------------------------------------------------
/** @typedef {{ r: number, t: number, k: string, shine: number, age: number, u: number }} Mat */
/** @type {ArrayLike<number>[]} */ const RS = [];
const idOf = (/** @type {ArrayLike<number>} */ r) => { const i = RS.indexOf(r); return i < 0 ? RS.push(r) - 1 : i; };
const R = /** @type {any} */ (RAMPS);
/** ramp, step of its body, texture, shine 0..1 (how narrow and bright its light edge is), age 0..1 (how readily it rusts or flakes), u: px of its unit */
const mat = (/** @type {string} */ ramp, /** @type {number} */ t, k = 'plain', shine = 0.3, age = 0, u = 5) => /** @type {Mat} */ ({ r: idOf(R[ramp]), t, k, shine, age, u });
const M = {
  iron: mat('IRON', 3.2, 'cast', 0.5, 0.7), ironDark: mat('IRON', 1.8, 'cast', 0.3, 0.5), ironLight: mat('IRON', 4.2, 'cast', 0.6, 0.6),
  steel: mat('STEEL', 2.9, 'sheet', 0.9, 0.5), steelDark: mat('STEEL', 2.1, 'sheet', 0.5, 0.5), galv: mat('STONE', 2.9, 'sheet', 0.6, 0.35), chrome: mat('CLOTH', 3.7, 'plain', 1, 0),
  rust: mat('RUST', 2.3, 'rust', 0.1, 0), rustDark: mat('RUST', 1.5, 'rust', 0.1, 0),
  brass: mat('BRONZE', 2.7, 'plain', 1, 0), brassDark: mat('BRONZE', 2.1, 'plain', 0.6, 0), copper: mat('COPPER', 3.2, 'sheet', 0.9, 0),
  green: mat('GREEN', 3.1, 'paint', 0.4, 0.9), sage: mat('PINE', 3.4, 'paint', 0.4, 0.9), blue: mat('NAVY', 4.1, 'paint', 0.4, 0.9), navy: mat('NAVY', 2.6, 'paint', 0.4, 0.9), red: mat('OXBLOOD', 3, 'paint', 0.4, 0.9), redDark: mat('OXBLOOD', 2.4, 'paint', 0.4, 0.9),
  yellow: mat('SAND', 3.2, 'paint', 0.4, 0.9), orange: mat('COPPER', 2.8, 'paint', 0.4, 0.9), cream: mat('CREAM', 3.1, 'paint', 0.4, 0.8), grey: mat('PLASTER', 2.3, 'paint', 0.4, 0.8), white: mat('CLOTH', 3.1, 'paint', 0.4, 0.8), teal: mat('AQUA', 2.9, 'paint', 0.4, 0.9), hull: mat('SEA', 3.6, 'paint', 0.4, 0.9),
  wood: mat('TIMBER', 3.5, 'wood', 0, 0.3), woodDark: mat('TIMBER', 2.3, 'wood', 0, 0.3), woodLight: mat('SAND', 2.7, 'wood', 0, 0.3), deal: mat('SAND', 2.1, 'wood', 0, 0.3), greywood: mat('CREAM', 2.5, 'wood', 0, 0.2), sepia: mat('SEPIA', 3.1, 'wood', 0, 0.3), end: mat('SAND', 2.3, 'rings', 0, 0),
  rope: mat('SAND', 3, 'rope'), ropeDark: mat('SEPIA', 2.7, 'rope'), ropeBlue: mat('AQUA', 2.5, 'rope'), sack: mat('SAND', 2.3, 'sack'), sackDark: mat('SEPIA', 3.3, 'sack'), canvas: mat('CREAM', 2.7, 'cloth'), tarp: mat('FOLIAGE', 2.9, 'cloth'), leather: mat('SEPIA', 2.6, 'cloth'),
  brick: mat('BRICK', 3.1, 'brick', 0, 0), fire: mat('BRICK', 2.4, 'brick', 0, 0), stone: mat('STONE', 2.6, 'block', 0, 0, 9), concrete: mat('STONE', 2.6, 'cast', 0, 0),
  rubber: mat('INK', 1.6, 'plain', 0.5), black: mat('INK', 0.4), soot: mat('IRON', 1, 'cast'), coal: mat('IRON', 1.6, 'lump', 0.9), ash: mat('PLASTER', 2, 'lump'),
  straw: mat('SAND', 3.2, 'straw'), salt: mat('SALT', 1.5, 'lump', 0.2), ice: mat('SNOW', 3.8, 'ice', 1), snow: mat('SNOW', 4.3, 'plain'), sand: mat('SAND', 2.8, 'lump'), soil: mat('SOIL', 3, 'lump'), glass: mat('BRINE', 3.4, 'plain', 1), water: mat('BRINE', 2.3, 'plain', 0.8), oil: mat('INK', 1.4, 'plain', 1), paper: mat('PAPER', 1.5), paperOld: mat('PAPER', 1.1, 'plain'),
  weed: mat('FOLIAGE', 2.3), steam: mat('PLASTER', 4.6), verdigris: mat('AQUA', 2.2),
  hot: mat('FLAME', 2.2), hotter: mat('FLAME', 3.2), lamp: mat('GLOW', 3.6), lampOff: mat('BRONZE', 4.4), redLit: mat('RED', 3), redOff: mat('OXBLOOD', 3.4), greenLit: mat('CRT', 3), greenOff: mat('GREEN', 2.6), blueLit: mat('TAB_GLOW', 2.4), coldLit: mat('SALT', 3),
};
/** the same material lighter or darker */
const by = (/** @type {Mat} */ m, /** @type {number} */ d, /** @type {string} */ k = m.k) => ({ ...m, t: m.t + d, k });
const PAINTS = [M.green, M.blue, M.red, M.yellow, M.grey, M.sage, M.cream, M.orange];

// Letters 5 dots high, 4 wide where they have a hole, because a hole of one dot fills up in the light. First number: how wide; then five rows of bits.
const GLYPHS = /** @type {Record<string, number[]>} */ ({ A: [4, 6, 9, 15, 9, 9], B: [4, 14, 9, 14, 9, 14], C: [4, 7, 8, 8, 8, 7], D: [4, 14, 9, 9, 9, 14], E: [3, 7, 4, 7, 4, 7], F: [3, 7, 4, 7, 4, 4], G: [4, 15, 8, 11, 9, 15], H: [4, 9, 9, 15, 9, 9], I: [1, 1, 1, 1, 1, 1], J: [3, 1, 1, 1, 5, 7], K: [4, 9, 10, 12, 10, 9], L: [3, 4, 4, 4, 4, 7], M: [5, 17, 27, 21, 17, 17], N: [5, 17, 25, 21, 19, 17], O: [4, 6, 9, 9, 9, 6], P: [4, 15, 9, 15, 8, 8], Q: [4, 15, 9, 9, 15, 3], R: [4, 14, 9, 14, 10, 9], S: [4, 7, 8, 6, 1, 14], T: [3, 7, 2, 2, 2, 2], U: [4, 9, 9, 9, 9, 15], V: [4, 9, 9, 9, 15, 6], W: [5, 17, 17, 21, 27, 17], X: [5, 17, 10, 4, 10, 17], Y: [3, 5, 5, 7, 2, 2], Z: [3, 7, 1, 2, 4, 7],
  0: [4, 6, 9, 9, 9, 6], 1: [3, 6, 2, 2, 2, 7], 2: [4, 14, 1, 6, 8, 15], 3: [4, 14, 1, 6, 1, 14], 4: [4, 10, 10, 15, 2, 2], 5: [4, 15, 8, 14, 1, 14], 6: [4, 15, 8, 15, 9, 15], 7: [3, 7, 1, 2, 2, 2], 8: [4, 6, 9, 6, 9, 6], 9: [4, 15, 9, 15, 1, 15], '-': [3, 0, 0, 7, 0, 0], '.': [1, 0, 0, 0, 0, 1], '/': [3, 1, 3, 2, 6, 4], ' ': [2, 0, 0, 0, 0, 0] });
const glyph = (/** @type {string} */ c) => GLYPHS[c] ?? GLYPHS['-'];
/** how many dots a line of text is wide */
const textW = (/** @type {string} */ str) => [...str.toUpperCase()].reduce((w, c) => w + glyph(c)[0] + 1, -1);

// ---- the pad ---------------------------------------------------------------------------------------------------------------
/**
 * @typedef {{ tone?: number, n?: number[], bevel?: boolean, emis?: number, dir?: 'h' | 'v', same?: boolean, seed?: number, wear?: number, lid?: Mat | null, sag?: number,
 *   bulge?: number, spokes?: number, a?: number, w?: number, ry?: number, hub?: number, flat?: boolean, top?: number, side?: number, topMat?: Mat, clip?: (x: number, y: number) => boolean }} Opt
 */
class Pad {
  /** @param {number[]} ext left, top, right, bottom in design px @param {number} k px a design px @param {number} seed @param {number} wear @param {number} [ox] buffer px of x 0 @param {number} [oy] */
  constructor(ext, k, seed, wear, ox, oy) {
    this.k = k; this.seed = seed | 0; this.wear = wear;
    this.ox = ox ?? Math.max(1, Math.ceil(-ext[0] * k) + 1); this.oy = oy ?? Math.max(1, Math.ceil(-ext[1] * k) + 1);
    this.w = this.ox + Math.max(1, Math.ceil(ext[2] * k) + 1); this.h = this.oy + Math.max(1, Math.ceil(ext[3] * k) + 1);
    const n = this.w * this.h;
    this.id = new Int16Array(n).fill(-1); this.tone = new Float32Array(n); this.nx = new Float32Array(n); this.ny = new Float32Array(n); this.em = new Uint8Array(n); this.lv = new Int16Array(n); /** dots that are meant alone: letters, wires, needles (the bake joins single dots to what is round them) */ this.fast = new Uint8Array(n); this.pen = 0;
    this.level = 1; this.held = false; this.n = 0;
    /** textures thin out when a thing stands far away */ this.fine = clamp((k - 0.38) / 0.4, 0, 1);
  }
  // chance, all from the seed
  rnd(/** @type {number} */ i) { return h1(this.seed * 131 + i * 977); }
  r(/** @type {number} */ i, /** @type {number} */ a, /** @type {number} */ b) { return a + (b - a) * this.rnd(i); }
  pick(/** @type {number} */ i, /** @type {any[]} */ list) { return list[Math.floor(this.rnd(i) * list.length) % list.length]; }
  chance(/** @type {number} */ i, /** @type {number} */ p) { return this.rnd(i) < p; }
  /** parts painted inside fn lie in one plane: no line of shade between them */
  plane(/** @type {() => void} */ fn) { if (this.held) { fn(); return; } this.level++; this.held = true; fn(); this.held = false; }
  _up() { this.n++; if (!this.held) this.level++; return this.level; }
  X(/** @type {number} */ x) { return this.ox + Math.round(x * this.k); }
  Y(/** @type {number} */ y) { return this.oy + Math.round(y * this.k); }

  /** one dot: material m at step t; lx, ly its place in the part, W, H the part's size, all in real px */
  dot(/** @type {number} */ x, /** @type {number} */ y, /** @type {Mat} */ m, /** @type {number} */ t, /** @type {number} */ nx, /** @type {number} */ ny, /** @type {number} */ lx, /** @type {number} */ ly, /** @type {number} */ W, /** @type {number} */ H, /** @type {number} */ s, /** @type {Opt} */ o) {
    if (x < 0 || y < 0 || x >= this.w || y >= this.h || (o.clip && !o.clip((x - this.ox + 0.5) / this.k, (y - this.oy + 0.5) / this.k))) return;
    const i = y * this.w + x, F = this.fine;
    if (o.same && this.id[i] < 0) return;
    let id = m.r;
    if (F > 0 && m.k !== 'plain') {
      const c = h2(lx >> 1, ly >> 1, s);
      switch (m.k) {
        case 'cast': if (c < 0.035 * F) t -= 0.7; else if (c > 0.98) t += 0.6; break;
        case 'sheet': { const g = h2(lx >> 2, ly, s + 1); if (g < 0.05 * F) t -= 0.7; else if (g > 0.965) t += 0.8; break; }
        case 'paint': { const n = noise(lx / 2.1, ly / 23, s + 2); if (F > 0.4) t += n > 0.84 ? 0.45 : n < 0.17 ? -0.5 : 0; if (ly > H * 0.8 && c < 0.12 * F) t -= 0.5; break; }   // (rain and hands wear paint in streaks)
        case 'rust': { const n = noise(lx / 2.8, ly / 9, s) * 0.5 + noise(lx / 12, ly / 9, s + 4) * 0.5; t += n > 0.64 ? 0.5 : n < 0.36 ? -0.6 : 0; if (c < 0.05 * F) t -= 0.7; break; }
        case 'wood': {
          const v = o.dir === 'v', along = v ? ly : lx, across = v ? lx : ly, u = Math.max(3, Math.round(m.u * this.k)), b = Math.floor(across / u), e = h2(b, 5, s);
          t += (e - 0.5) * 0.9;
          if (across % u === 0 && b > 0) t -= 1.5; else if (F > 0.3 && h2(Math.floor((along + e * 19) / 5), across, s + 3) < 0.12) t -= 0.8; else if (across % u === 1 && u > 3) t += 0.5;
          break;
        }
        case 'rope': t += ((lx + ly * 2) % 4 < 2 ? 0.55 : -0.75); break;
        case 'sack': if (((lx + ly) & 1) === 0 && c < 0.3 * F) t -= 0.6; else if (noise(lx / 6, ly / 4, s) > 0.68) t -= 0.6; break;
        case 'cloth': { const n = noise(lx / 3.4 + ly / 26, ly / 24, s); t += n > 0.68 ? 0.5 : n < 0.34 ? -0.7 : 0; break; }   // (folds that hang)
        case 'brick': {
          const ch = Math.max(3, Math.round(3.2 * this.k)), cw = Math.max(5, Math.round(8 * this.k)), row = Math.floor(ly / ch), q = lx + (row & 1) * (cw >> 1) + Math.floor(h1(row + s) * 2), col = Math.floor(q / cw), e = h2(col, row, s);
          t += e < 0.16 ? -0.9 : e > 0.84 ? 0.8 : 0;
          if (ly % ch === ch - 1 || q % cw === 0) t -= 1.3;
          break;
        }
        case 'block': {
          const ch = Math.max(4, Math.round(m.u * this.k)), cw = Math.round(ch * 1.9), row = Math.floor(ly / ch), q = lx + Math.floor(h1(row * 3 + s) * cw), e = h2(Math.floor(q / cw), row, s);
          t += (e - 0.5) * 1.3; if (ly % ch === ch - 1 || q % cw === 0) t -= 1.3; else if (c < 0.06) t -= 0.7;
          break;
        }
        case 'lump': { const n = noise(lx / 2.4, ly / 2, s); t += n > 0.62 ? 1 : n < 0.38 ? -1.1 : 0; break; }
        case 'straw': { const q = h2(Math.floor((lx + ly * 0.7) / 3), ly, s); t += q > 0.72 ? 1 : q < 0.3 ? -1.4 : 0; break; }
        case 'rings': { const d = Math.hypot(lx - W / 2, ly - H / 2); t += Math.floor(d / 1.5) % 2 ? -0.7 : 0.2; break; }
        case 'ice': { const n = noise((lx + ly) / 5, (lx - ly) / 9, s); t += n > 0.7 ? 0.9 : n < 0.3 ? -1 : 0; if (c > 0.97) t += 1; break; }
      }
    }
    // age: rust and bare places start at edges and seams and run down; the middle of a sheet stays whole
    const wear = o.wear ?? this.wear;
    if (m.age > 0 && wear > 0 && F > 0) {
      const edge = Math.min(lx, ly, W - 1 - lx, H - 1 - ly), nn = noise(x / 4.6, y / 3.4, this.seed + 9), run = noise(x / 1.7, y / 11, this.seed + 12);
      const q = nn * 0.56 + run * 0.22 + (edge <= 0 ? 0.2 : edge <= 1 ? 0.12 : 0) + 0.16 * (ly / Math.max(1, H)) ** 2, lim = 1.02 - 0.47 * wear * (0.5 + 0.5 * m.age);
      if (q > lim) {
        if (m.k === 'wood') t -= 1; else { const deep = q > lim + 0.07; id = M.rust.r; t = (deep ? 1.8 : 2.8) + (c2(lx, ly, s) - 0.5) * 1.2 + (t - m.t) * 0.5; }
      } else if (m.k === 'paint' && q > lim - 0.028) t += 0.9;
    }
    this.id[i] = id; this.tone[i] = t; if (!o.same) { this.nx[i] = nx; this.ny[i] = ny; this.lv[i] = this.level; }
    this.em[i] = o.emis ?? 0; this.fast[i] = this.pen;
  }

  /** a flat side that faces us, x y = its upper left corner */
  face(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {Mat} */ m, /** @type {Opt} */ o = {}) {
    if (!o.same) this._up();
    const x0 = this.X(x), y0 = this.Y(y), W = Math.max(1, this.X(x + w) - x0), H = Math.max(1, this.Y(y + h) - y0), t = m.t + (o.tone ?? 0), s = (o.seed ?? this.n * 7) + this.seed, bev = o.bevel ?? (W > 3 && H > 3), n = o.n ?? [0, 0];
    for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) {
      let q = t, nx = n[0], ny = n[1];
      if (bev && !o.same) { if (j === 0) { q += 0.9; ny = -0.7; } else if (j === H - 1) { q -= 0.9; ny = 0.6; } if (i === 0) { q += 0.4; nx = -0.6; } else if (i === W - 1) { q -= 0.8; nx = 0.6; } }
      this.dot(x0 + i, y0 + j, m, q, nx, ny, i, j, W, H, s, o);
    }
    return this;
  }
  /** a colour laid on what is there: a label, a stripe, a stain */
  mark(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {Mat} */ m, /** @type {Opt} */ o = {}) { return this.face(x, y, w, h, m, { wear: 0, ...o, same: true, bevel: false }); }
  /** a box: its front, the top one looks down on, and a side that runs back (side > 0: on the right, < 0: on the left) */
  box(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {Mat} */ m, /** @type {Opt} */ o = {}) {
    const top = o.top ?? 2, side = o.side ?? 0, tm = o.topMat ?? m, s = (o.seed ?? this.n * 7 + 3) + this.seed, T = Math.max(top > 0 ? 1 : 0, Math.round(top * this.k)), S = Math.round(Math.abs(side) * this.k), x0 = this.X(x), y0 = this.Y(y), W = Math.max(1, this.X(x + w) - x0), H = Math.max(1, this.Y(y + h) - y0);
    this._up();
    for (let j = 0; j < T; j++) { const in0 = S ? (side < 0 ? -Math.round((S * (j + 1)) / T) : Math.round((S * (j + 1)) / T)) : 0, cut = S || T < 2 ? 0 : j === T - 1 ? 1 : 0; for (let i = cut; i < W - cut; i++) this.dot(x0 + i + in0, y0 - 1 - j, tm, tm.t + 1.1 + (o.tone ?? 0), 0, -0.85, i, j + 40, W, 99, s + 5, { ...o, dir: 'h', wear: (o.wear ?? this.wear) * 0.7 }); }
    for (let i = 0; i < S; i++) { const up = Math.round((T * (i + 1)) / S), q = side > 0 ? x0 + W + i : x0 - 1 - i; for (let j = -up; j < H - Math.round(up * 0.6); j++) this.dot(q, y0 + j, m, m.t - 1.3 + (o.tone ?? 0), side > 0 ? 0.85 : -0.85, 0, i, j + up, S + 2, H + up, s + 9, o); }
    return this.face(x, y, w, h, m, o);
  }
  /** something round that stands: a drum, a post, a tank. sag = how far its rims dip toward us; lid: what closes it */
  tube(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {Mat} */ m, /** @type {Opt} */ o = {}) {
    this._up();
    const x0 = this.X(x), W = Math.max(1, this.X(x + w) - x0), y0 = this.Y(y), H = Math.max(1, this.Y(y + h) - y0), cx = x0 + W / 2, sg = W < 4 ? 0 : o.sag !== undefined ? o.sag * this.k : Math.max(1, W * 0.075), t = m.t + (o.tone ?? 0), s = (o.seed ?? this.n * 7) + this.seed, band = H <= sg * 1.2 + 1, bulge = o.bulge ?? 0, ex = Math.ceil((W / 2) * bulge), v = o.dir ?? 'v';
    if (o.lid) for (let j = Math.floor(-sg); j <= Math.ceil(sg); j++) for (let i = 0; i < W; i++) { const c = (i + 0.5 - W / 2) / (W / 2), e = (j + 0.5) / (sg + 0.01); if (c * c + e * e <= 1.02) this.dot(x0 + i, y0 + j, o.lid, o.lid.t + 0.9 + (j < 0 ? 0 : 0.3), 0, -0.85, i, j + 60, W, 99, s + 4, { ...o, dir: 'h', lid: null }); }
    for (let j = 0; j < H + Math.ceil(sg); j++) for (let i = -ex; i < W + ex; i++) {
      const rough = clamp(j / H, 0, 1), hw = (W / 2) * (1 + bulge * Math.sin(Math.PI * rough)), c = (x0 + i + 0.5 - cx) / hw;
      if (Math.abs(c) >= 1) continue;
      const dip = sg * Math.sqrt(1 - c * c), a = j - dip + (o.lid || o.sag !== undefined || W >= 4 ? 0 : dip);
      if (a < -0.5 || j >= (band ? H : H - sg) + dip) continue;      // (a hoop is as high in its middle as at its ends)
      const u = Math.asin(c) * hw + hw * 1.6;
      this.dot(x0 + i, y0 + j, m, t + (W < 3 ? 0 : bandOf(c, m.shine)), c * 0.92, 0, Math.floor(v === 'v' ? u : u), Math.round(a), Math.round(hw * 3.2), H, s, { ...o, dir: v });
    }
    return this;
  }
  /** something round that lies: a pipe, an axle */
  pipe(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {Mat} */ m, /** @type {Opt} */ o = {}) {
    this._up();
    const x0 = this.X(x), W = Math.max(1, this.X(x + w) - x0), y0 = this.Y(y), H = Math.max(1, this.Y(y + h) - y0), t = m.t + (o.tone ?? 0), s = (o.seed ?? this.n * 7) + this.seed;
    for (let j = 0; j < H; j++) { const c = H < 2 ? 0 : ((j + 0.5) / H) * 2 - 1, sg = o.sag ? Math.round(o.sag * this.k * Math.sqrt(1 - c * c)) : 0; for (let i = 0; i < W + sg; i++) this.dot(x0 + i, y0 + j, m, t + (H < 3 ? (j === 0 && H > 1 ? 0.5 : 0) : bandOf(c, m.shine)), 0, c * 0.92, i, j, W, H, s, { dir: 'h', ...o }); }
    return this;
  }
  /** a bar between two points, w thick */
  rod(/** @type {number} */ xa, /** @type {number} */ ya, /** @type {number} */ xb, /** @type {number} */ yb, /** @type {number} */ w, /** @type {Mat} */ m, /** @type {Opt} */ o = {}) {
    if (!o.same) this._up();
    const k = this.k, ax = this.ox + xa * k, ay = this.oy + ya * k, bx = this.ox + xb * k, by2 = this.oy + yb * k, W = w * k, t = m.t + (o.tone ?? 0), s = (o.seed ?? this.n * 7) + this.seed, dx = bx - ax, dy = by2 - ay, L = Math.hypot(dx, dy) || 1e-6;
    let px = -dy / L, py = dx / L; if (py > 0 || (py === 0 && px > 0)) { px = -px; py = -py; }                       // (the side that looks up, or left)
    if (W < 1.7) {
      let x0 = Math.floor(ax), y0 = Math.floor(ay); const x1 = Math.floor(bx), y1 = Math.floor(by2), ex = Math.abs(x1 - x0), ey = -Math.abs(y1 - y0), sx = x0 < x1 ? 1 : -1, sy = y0 < y1 ? 1 : -1;
      let e = ex + ey, n = 0; const was = this.pen; if (L > 3) this.pen = 1;
      for (;;) { this.dot(x0, y0, m, t, px * 0.5, py * 0.5, n, 3, 99, 99, s, o); if (x0 === x1 && y0 === y1) break; n++; const e2 = 2 * e; if (e2 >= ey) { e += ey; x0 += sx; } if (e2 <= ex) { e += ex; y0 += sy; } }
      this.pen = was; return this;
    }
    const hw = W / 2;
    for (let y = Math.floor(Math.min(ay, by2) - hw); y <= Math.ceil(Math.max(ay, by2) + hw); y++) for (let x = Math.floor(Math.min(ax, bx) - hw); x <= Math.ceil(Math.max(ax, bx) + hw); x++) {
      const qx = x + 0.5 - ax, qy = y + 0.5 - ay, a = (qx * dx + qy * dy) / L, c = (qx * px + qy * py) / hw;
      if (Math.abs(c) > 1 || (o.flat ? a < 0 || a > L : a < 0 ? qx * qx + qy * qy > hw * hw : a > L && (x + 0.5 - bx) ** 2 + (y + 0.5 - by2) ** 2 > hw * hw)) continue;
      this.dot(x, y, m, t + (W < 2.5 ? (c > 0 ? 0.5 : -0.5) : bandOf(-c, m.shine)), px * c * 0.9, py * c * 0.9, Math.floor(Math.max(0, a)), Math.floor((1 - c) * hw), Math.ceil(L), Math.ceil(W), s, { dir: 'h', ...o });
    }
    return this;
  }
  /** a run of bars through points: a hose, a rope, a bent pipe */
  path(/** @type {number[][]} */ pts, /** @type {number} */ w, /** @type {Mat} */ m, /** @type {Opt} */ o = {}) { this.plane(() => { for (let i = 0; i + 1 < pts.length; i++) this.rod(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], w, m, { seed: 3, ...o }); }); return this; }
  /** a round plate that faces us */
  disc(/** @type {number} */ cx, /** @type {number} */ cy, /** @type {number} */ r, /** @type {Mat} */ m, /** @type {Opt} */ o = {}) {
    if (!o.same) this._up();
    const k = this.k, X = this.ox + cx * k, Y = this.oy + cy * k, rx = Math.max(0.6, r * k), ry = Math.max(0.5, (o.ry ?? r) * k), t = m.t + (o.tone ?? 0), s = (o.seed ?? this.n * 7) + this.seed, n = o.n ?? [0, 0];
    for (let y = Math.floor(Y - ry); y <= Math.ceil(Y + ry); y++) for (let x = Math.floor(X - rx); x <= Math.ceil(X + rx); x++) {
      const a = (x + 0.5 - X) / rx, b = (y + 0.5 - Y) / ry, d = a * a + b * b;
      if (d > 1) continue;
      const lip = rx > 2.4 && !o.flat && Math.sqrt(d) > 1 - 1.1 / Math.min(rx, ry), up = -a * 0.6 - b * 0.8;
      this.dot(x, y, m, t + (lip ? up * 1.1 : 0), lip ? a * 0.7 : n[0], lip ? b * 0.7 : n[1], Math.floor(x - X + rx), Math.floor(y - Y + ry), Math.ceil(rx * 2), Math.ceil(ry * 2), s, o);
    }
    return this;
  }
  /** a round body: a float, a knob */
  ball(/** @type {number} */ cx, /** @type {number} */ cy, /** @type {number} */ r, /** @type {Mat} */ m, /** @type {Opt} */ o = {}) {
    this._up();
    const k = this.k, X = this.ox + cx * k, Y = this.oy + cy * k, rx = Math.max(0.6, r * k), ry = Math.max(0.6, (o.ry ?? r) * k), t = m.t + (o.tone ?? 0), s = (o.seed ?? this.n * 7) + this.seed;
    for (let y = Math.floor(Y - ry); y <= Math.ceil(Y + ry); y++) for (let x = Math.floor(X - rx); x <= Math.ceil(X + rx); x++) {
      const a = (x + 0.5 - X) / rx, b = (y + 0.5 - Y) / ry;
      if (a * a + b * b > 1) continue;
      const q = -a * 0.55 - b * 0.8;
      this.dot(x, y, m, t + (rx < 1.6 ? q * 0.6 : q > 0.62 && m.shine > 0.5 ? 1.9 : q > 0.3 ? 0.9 : q < -0.55 ? -1.5 : q < -0.15 ? -0.7 : 0), a * 0.9, b * 0.9, Math.floor(x - X + rx), Math.floor(y - Y + ry), Math.ceil(rx * 2), Math.ceil(ry * 2), s, o);
    }
    return this;
  }
  /** a hoop that faces us, its bar w thick */
  ring(/** @type {number} */ cx, /** @type {number} */ cy, /** @type {number} */ r, /** @type {number} */ w, /** @type {Mat} */ m, /** @type {Opt} */ o = {}) {
    this._up();
    const k = this.k, X = this.ox + cx * k, Y = this.oy + cy * k, rx = r * k, ry = Math.max(0.6, (o.ry ?? r) * k), W = Math.max(1, w * k), t = m.t + (o.tone ?? 0), s = (o.seed ?? this.n * 7) + this.seed;
    for (let y = Math.floor(Y - ry); y <= Math.ceil(Y + ry); y++) for (let x = Math.floor(X - rx); x <= Math.ceil(X + rx); x++) {
      const a = x + 0.5 - X, b = y + 0.5 - Y, d = Math.hypot(a / rx, b / ry), din = Math.hypot(a / Math.max(0.3, rx - W), b / Math.max(0.3, ry - W));
      if (d > 1 || din < 1) continue;
      const mid = (1 - d) * Math.min(rx, ry) / W, c = mid * 2 - 1, L = Math.hypot(a, b) || 1, q = (-a * 0.55 - b * 0.8) / L * -c;
      this.dot(x, y, m, t + (W < 2 ? (-a * 0.5 - b * 0.7) / L * 0.8 : q > 0.3 ? 0.9 + m.shine * 0.5 : q < -0.3 ? -1 : 0), (a / L) * -c * 0.8, (b / L) * -c * 0.8, Math.floor(Math.atan2(b, a) * rx + 60), Math.floor(mid * W), 200, Math.ceil(W), s, o);
    }
    return this;
  }
  /** a spoked wheel: a handwheel, a pulley, a cart's */
  wheel(/** @type {number} */ cx, /** @type {number} */ cy, /** @type {number} */ r, /** @type {Mat} */ m, /** @type {Opt} */ o = {}) {
    const n = o.spokes ?? 5, w = o.w ?? Math.max(1.6, r * 0.2), a0 = o.a ?? 0.4;
    for (let i = 0; i < n; i++) { const a = a0 + (i / n) * TAU; this.rod(cx, cy, cx + Math.cos(a) * (r - w * 0.6), cy + Math.sin(a) * ((o.ry ?? r) - w * 0.6), Math.max(1, w * 0.62), m, { tone: -0.5, wear: 0 }); }
    this.ring(cx, cy, r, w, m, { ry: o.ry });
    if (o.hub !== 0) this.disc(cx, cy, o.hub ?? Math.max(1.3, r * 0.22), m, { tone: 0.5 });
    return this;
  }
  /** any flat outline */
  poly(/** @type {number[][]} */ pts, /** @type {Mat} */ m, /** @type {Opt} */ o = {}) {
    if (!o.same) this._up();
    const k = this.k, P = pts.map((p) => [this.ox + p[0] * k, this.oy + p[1] * k]), t = m.t + (o.tone ?? 0), s = (o.seed ?? this.n * 7) + this.seed, n = o.n ?? [0, 0], ys = P.map((p) => p[1]), xs = P.map((p) => p[0]), y0 = Math.floor(Math.min(...ys)), y1 = Math.ceil(Math.max(...ys)), xl = Math.floor(Math.min(...xs)), W = Math.ceil(Math.max(...xs)) - xl, H = y1 - y0;
    for (let y = y0; y <= y1; y++) {
      const c = [], sy = y + 0.5;
      for (let i = 0, j = P.length - 1; i < P.length; j = i++) { const a = P[i], b = P[j]; if ((a[1] <= sy && b[1] > sy) || (b[1] <= sy && a[1] > sy)) c.push(a[0] + ((sy - a[1]) / (b[1] - a[1])) * (b[0] - a[0])); }
      c.sort((a, b) => a - b);
      for (let q = 0; q + 1 < c.length; q += 2) { const a = Math.ceil(c[q] - 0.5), b = Math.floor(c[q + 1] - 0.5); for (let x = a; x <= b; x++) this.dot(x, y, m, t + (o.bevel && !o.same ? (x === a ? 0.5 : x === b ? -0.8 : 0) : 0), n[0], n[1], x - xl, y - y0, W, H, s, o); }
    }
    return this;
  }
  /** links from point to point; z px is the width of a link */
  chain(/** @type {number[][]} */ pts, /** @type {number} */ z, /** @type {Mat} */ m, /** @type {Opt} */ o = {}) {
    this.plane(() => {
      const Z = Math.max(2, z * this.k), step = Z * 0.95;
      let left = 0, n = 0;
      for (let i = 0; i + 1 < pts.length; i++) {
        const ax = pts[i][0] * this.k, ay = pts[i][1] * this.k, dx = pts[i + 1][0] * this.k - ax, dy = pts[i + 1][1] * this.k - ay, L = Math.hypot(dx, dy) || 1e-6, ux = dx / L, uy = dy / L;
        let d = left;
        for (; d < L; d += step, n++) {
          const x = (ax + ux * d) / this.k, y = (ay + uy * d) / this.k;
          if (n & 1) this.rod(x, y, x + (ux * step) / this.k, y + (uy * step) / this.k, 1 / this.k, m, { ...o, tone: (o.tone ?? 0) + 0.8, wear: 0 });
          else if (Z >= 3.4) { const px = -uy, py = ux, hw = Z / 2 - 0.5, q = (/** @type {number} */ sgn) => this.rod(x + (px * hw * sgn) / this.k, y + (py * hw * sgn) / this.k, x + (ux * step + px * hw * sgn) / this.k, y + (uy * step + py * hw * sgn) / this.k, 1 / this.k, m, { ...o, tone: (o.tone ?? 0) + (sgn * (px + py) < 0 ? 0.5 : -0.9), wear: 0 }); q(1); q(-1); } else this.rod(x, y, x + (ux * step * 0.7) / this.k, y + (uy * step * 0.7) / this.k, Z / this.k, m, { ...o, flat: true, tone: (o.tone ?? 0) - 0.5, wear: 0 });
        }
        left = d - L;
      }
    });
    return this;
  }
  /** heads of bolts or rivets, one dot and its shade */
  bolts(/** @type {number[][]} */ at, /** @type {Mat} */ m = M.ironLight) { if (this.k >= 0.55) for (const [x, y] of at) { const X = this.X(x), Y = this.Y(y), o = { same: true, wear: 0 }; this.dot(X, Y, m, m.t + 0.8, 0, 0, 0, 0, 9, 9, 1, o); this.dot(X, Y + 1, m, Math.max(0, m.t - 2), 0, 0, 0, 0, 9, 9, 1, o); } return this; }
  /** rust or oil that ran down */
  run(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ len, /** @type {Mat} */ m = M.rust) { const X = this.X(x), Y = this.Y(y), L = Math.round(len * this.k); for (let j = 0; j < L; j++) { this.tint(X, Y + j, m, j < L * 0.6 ? 0 : 0.6); if (j < L * 0.35) this.tint(X + 1, Y + j, m, 0.5); } return this; }
  tint(/** @type {number} */ x, /** @type {number} */ y, /** @type {Mat} */ m, d = 0) { if (x < 0 || y < 0 || x >= this.w || y >= this.h) return; const i = y * this.w + x; if (this.id[i] >= 0 && !this.em[i]) { this.id[i] = m.r; this.tone[i] = m.t + d; } }
  text(/** @type {number} */ x, /** @type {number} */ y, /** @type {string} */ str, /** @type {Mat} */ m, /** @type {{ tone?: number, big?: number, worn?: number }} */ o = {}) {
    const z = Math.max(1, Math.round((o.big ?? 1) * Math.max(1, this.k * 0.85))), X = this.X(x), Y = this.Y(y);
    if (this.k < 0.84) { this.mark(x, y + 1, textW(str), 2, m, { tone: -0.8 }); return this; }
    let px = X; this.pen = 1; for (let j = -1; j <= 5 * z; j++) for (let i = -1; i <= textW(str) * z; i++) { const a = X + i, b = Y + j; if (a >= 0 && b >= 0 && a < this.w && b < this.h) this.fast[b * this.w + a] = 1; }   // (holes and gaps too: the bake would close them)
    [...str.toUpperCase()].forEach((c, n) => { const g = glyph(c), w = g[0]; for (let j = 0; j < 5; j++) for (let i = 0; i < w; i++) if (g[j + 1] & (1 << (w - 1 - i))) for (let a = 0; a < z; a++) for (let b = 0; b < z; b++) if (!(o.worn && z > 1 && h2(n * 7 + i, j, this.seed) < o.worn)) this.dot(px + i * z + a, Y + j * z + b, m, m.t + (o.tone ?? 0), 0, 0, 0, 0, 9, 9, 1, { same: true, wear: 0 }); px += (w + 1) * z; });
    this.pen = 0; return this;
  }
  /** take away */
  cut(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h) { for (let j = this.Y(y); j < this.Y(y + h); j++) for (let i = this.X(x); i < this.X(x + w); i++) if (i >= 0 && j >= 0 && i < this.w && j < this.h) this.id[j * this.w + i] = -1; return this; }
  /** dirt that splashed up from the floor, h high */
  grime(h = 5, /** @type {Mat | null} */ m = null, k = 1) {
    const H = h * this.k;
    for (let y = Math.max(0, Math.floor(this.oy - H * 1.5)); y < this.oy; y++) for (let x = 0; x < this.w; x++) {
      const i = y * this.w + x; if (this.id[i] < 0 || this.em[i]) continue;
      const up = (this.oy - y) / H, n = noise(x / 3.5, y / 2.4, this.seed + 31);
      if (up < 0.2 + n * 1.2 * k) { if (m && up < n * 0.7) { this.id[i] = m.r; this.tone[i] = m.t + (n - 0.5); } else this.tone[i] -= 0.9; }
    }
    return this;
  }
  /** the dark it stands on */
  foot(/** @type {number} */ x0, /** @type {number} */ x1, d = 1) { const a = this.X(x0), b = this.X(x1); for (let x = a - 1; x <= b; x++) for (let j = 0; j < Math.max(1, Math.round(d * Math.min(1, this.k))); j++) { const y = this.oy + j, i = y * this.w + x; if (x < 0 || x >= this.w || y >= this.h || this.id[i] >= 0) continue; if (j && h2(x >> 1, j, this.seed) < 0.35 + 0.3 * j) continue; if ((x < a || x >= b) && j) continue; this.id[i] = M.black.r; this.tone[i] = 0; this.nx[i] = 0; this.ny[i] = 0; this.lv[i] = 30000; } return this; }

  /** what no single part knows, then the colours @returns {PixelBuf} */
  finish(z = 100 / 255, flip = false, dim = 0) {
    const pb = new PixelBuf(this.w, this.h), flat = materialId({ rim: false, cast: false }), mats = pb.needMat(), W = this.w, A = pb.albedo, U = pb.aux, zb = Math.round(z * 255);
    for (let y = 0; y < this.h; y++) for (let x = 0; x < W; x++) {
      const i = y * W + x, id = this.id[i]; if (id < 0) continue;
      let t = this.tone[i]; const e = this.em[i], L = this.lv[i];
      if (!e && L < 30000) {
        const up = y > 0 ? i - W : -1, le = x > 0 ? i - 1 : -1, ul = up > 0 && x > 0 ? up - 1 : -1;
        if ((up >= 0 && this.id[up] >= 0 && this.lv[up] > L && !this.em[up]) || (le >= 0 && this.id[le] >= 0 && this.lv[le] > L && !this.em[le])) t -= 1.1; else if (ul >= 0 && this.id[ul] >= 0 && this.lv[ul] > L && !this.em[ul]) t -= 0.7;
        if (x + 1 >= W || this.id[i + 1] < 0) t -= 0.5;
        if (y + 1 < this.h && this.id[i + W] < 0) t -= 0.5;
      }
      t -= dim;
      const r = RS[id], f = Math.floor(t), c = h2((x + 3) >> 1, y >> 1, this.seed + 77), st = clamp(f + (t - f > 0.42 + 0.16 * c ? 1 : 0), 0, r.length - 1), hex = r[st], X = flip ? W - 1 - x : x, o = (y * W + X) * 4;
      A[o] = hex >> 16; A[o + 1] = (hex >> 8) & 255; A[o + 2] = hex & 255; A[o + 3] = 0;
      if (L === 30000) mats[o >> 1] = flat;            // (the dark at the foot takes no light along its edge)
      U[o] = zb; U[o + 1] = e; U[o + 2] = Math.round((flip ? -1 : 1) * this.nx[i] * 110 + 128); U[o + 3] = Math.round(this.ny[i] * 110 + 128);
    }
    return pb;
  }
}
const c2 = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ s) => h2(x >> 1, y >> 1, s + 5);
/** form of something round: c -1..1 across it, lit from the upper left. Shiny things get a narrow bright line, dull ones a broad soft one */
function bandOf(/** @type {number} */ c, /** @type {number} */ shine) {
  if (c < -0.84) return -0.6;
  if (shine > 0.55 && c > -0.52 && c < -0.28) return 1 + shine;
  if (c < -0.12) return 0.8;
  if (c > 0.84) return shine > 0.55 ? -0.9 : -1.9;
  if (c > 0.42) return -1.2;
  return 0;
}
/** points of a rope that hangs between two places */
function sag(/** @type {number} */ x0, /** @type {number} */ y0, /** @type {number} */ x1, /** @type {number} */ y1, /** @type {number} */ s, n = 8) { return Array.from({ length: n + 1 }, (_, i) => { const t = i / n; return [x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + s * 4 * t * (1 - t)]; }); }
/** points of a round */
const arc = (/** @type {number} */ cx, /** @type {number} */ cy, /** @type {number} */ r, /** @type {number} */ a0, /** @type {number} */ a1, n = 8, ry = r) => Array.from({ length: n + 1 }, (_, i) => { const a = a0 + ((a1 - a0) * i) / n; return [cx + Math.cos(a) * r, cy + Math.sin(a) * ry]; });

// ---- from a painter to an entry of the table ---------------------------------------------------------------------------------
/** @type {Record<string, any>} */
export const THINGS = {};
/** @type {WeakMap<any, any>} */ const MADE = new WeakMap();

/** the dots of a picture as runs of one colour, one normal and one glow */
function runsOf(/** @type {PixelBuf} */ pb, /** @type {number} */ ox, /** @type {number} */ oy) {
  const groups = new Map(), A = pb.albedo, U = pb.aux;
  for (let y = 0; y < pb.h; y++) {
    let x = 0;
    while (x < pb.w) {
      const o = (y * pb.w + x) * 4;
      if (!U[o]) { x++; continue; }
      const c = (A[o] << 16) | (A[o + 1] << 8) | A[o + 2], nx = U[o + 2] >> 4, ny = U[o + 3] >> 4, e = U[o + 1], mat = pb.mat ? pb.mat[o >> 1] : 0;
      let w = 1;
      for (; x + w < pb.w; w++) { const q = o + w * 4; if (!U[q] || ((A[q] << 16) | (A[q + 1] << 8) | A[q + 2]) !== c || U[q + 2] >> 4 !== nx || U[q + 3] >> 4 !== ny || U[q + 1] !== e || (pb.mat && pb.mat[q >> 1] !== mat)) break; }
      const key = (mat * 65536) + ((e << 8) | (nx << 4) | ny); let g = groups.get(key); if (!g) groups.set(key, g = { nx: (nx * 16 + 8 - 128) / 127, ny: (ny * 16 + 8 - 128) / 127, e, mat, q: [] });
      if (nx === 8) g.nx = 0; if (ny === 8) g.ny = 0;
      g.q.push(x - ox, y - oy, w, c); x += w;
    }
  }
  return [...groups.values()];
}
function drawRuns(/** @type {any} */ r, /** @type {any[]} */ runs, /** @type {number} */ X, /** @type {number} */ Y, /** @type {number} */ z) {
  for (const g of runs) { const b = r.batch.style({ z, occ: 0, emis: g.e, nx: g.nx, ny: g.ny, mat: g.mat, outline: null }), q = g.q; for (let i = 0; i < q.length; i += 4) b.rect(X + q[i], Y + q[i + 1], q[i + 2], 1, q[i + 3]); }
}

/**
 * size: its box in design px (w, h over the floor) · ext(o): what the picture needs, when that is more · cast: [w, h, d] of the shadow it throws (0: none) ·
 * live(o) -> [{ n, paint(g, i, o), at(t, o) -> i | -1 }]: pictures that change · lamp(o, t) -> light records in design px · top: hangs (y 0 is where it hangs from)
 * @param {string} kind @param {number[]} size @param {(g: Pad, o: any) => void} paint
 * @param {{ ext?: (o: any) => number[], live?: (o: any) => any[], lamp?: (o: any) => any[], seat?: number[], mark?: (o: any) => number[], cast?: number[] | 0, states?: string[] }} [more]
 */
function K(kind, size, paint, more = {}) {
  const extOf = more.ext ?? (() => [-size[0] / 2 - 6, -size[1] - 8, size[0] / 2 + 6, 3]);
  const padOf = (/** @type {any} */ o, /** @type {number} */ k) => { const e = extOf(o), m = o.flip ? [-e[2], e[1], -e[0], e[3]] : e; const g = new Pad(e, k, o.seed ?? 1, o.wear ?? 0.25 + 0.5 * h1((o.seed ?? 1) * 37 + 5)); return { g, m }; };
  /** one picture: pad → buffer with the place of its origin */
  const shoot = (/** @type {any} */ o, /** @type {number} */ k, /** @type {number} */ z, /** @type {number} */ dim, /** @type {(g: Pad) => void} */ fn) => { const { g } = padOf(o, k); fn(g); const pb = g.finish(z, o.flip, dim); return { pb, g, ox: o.flip ? g.w - g.ox : g.ox, oy: g.oy, w: g.w, h: g.h }; };
  /** @type {Set<number>} */ const used = new Set(), note = (/** @type {Pad} */ g) => { for (const v of g.id) if (v >= 0) used.add(v); };
  const def = {
    size, states: more.states ?? [],
    paint(/** @type {any} */ ctx, /** @type {any} */ q) {
      const depth = q.depth ?? 0, lane = ctx.lane ?? ctx.laneOf?.(depth) ?? { p: 1, scale: 1, y: q.y, z: 0.38 }, sp = ctx.space, k = ((sp ? sp.ppm / PPM : 1) * lane.scale) * (q.grow ?? 1), z = (q.front ? 89 : 100) / 255, y = q.y ?? lane.y ?? ctx.ground, far = depth !== 0 && sp, dim = far && depth <= -1 ? 1.6 : 0;
      const opts = { seed: 7, ...q }, alive = q.then || q.p !== undefined, turns = [{ t: -1, o: opts }];
      let last = opts; for (const c of q.then ?? []) { const { p, f, t, ...rest } = c; last = { ...last, ...rest }; turns.push({ t: t ?? ctx.clock.at(p, f ?? 0), o: last }); }
      const live = turns.map((/** @type {any} */ u) => ({ t: u.t, o: u.o, body: null, kits: (more.live?.(u.o) ?? []).map((/** @type {any} */ v) => ({ at: v.at, runs: Array.from({ length: v.n }, (_, i) => { const s = shoot(u.o, k, z, dim, (g) => { v.paint(g, i, u.o); note(g); }); return runsOf(s.pb, s.ox, s.oy); }) })) }));
      if (alive) turns.forEach((u, i) => { const s = shoot(u.o, k, z, dim, (g) => { paint(g, u.o); note(g); }); live[i].body = /** @type {any} */ (runsOf(s.pb, s.ox, s.oy)); });
      else {
        const s = shoot(opts, k, z, 0, (g) => paint(g, opts));
        if (far) { const px = k * PPM / (q.grow ?? 1), low = s.h - s.oy; sp.sprite({ x: sp.X(q.x) + (s.w / 2 - s.ox) / px, y: (lane.y - y - low) / px, z: sp.lane + depth, w: s.w / px, h: s.h / px, paint(/** @type {any} */ pb) { pb.blit(s.pb, 0, 0); } }); } else {
          const X0 = Math.round(q.x * lane.p) - s.ox, Y0 = y - s.oy, keep = ctx.bake?.keep, f = s.g.fast; ctx.L.surface.blit(s.pb, X0, Y0);
          if (keep) for (let j = 0; j < s.h; j++) for (let i = 0; i < s.w; i++) if (f[j * s.w + (q.flip ? s.w - 1 - i : i)]) keep(X0 + i, Y0 + j);
        }
      }
      // what stands on the floor throws a shadow there: two faces nobody sees
      if (sp?.face && q.shadow !== false && more.cast !== 0 && y >= lane.y - 3) {
        const c = more.cast ?? [size[0] * 0.9, size[1] * 0.94, size[0] * 0.5], g = (q.grow ?? 1) / PPM, w = c[0] * g, h = c[1] * g, d = Math.min(c[2] * g, 0.9), X = sp.X(q.x), Z = sp.lane + depth, none = { mat: 'black', cut: () => false, shadow: true, both: true };
        sp.face([X - w / 2, 0, Z + 0.02], [1, 0, 0], [0, 1, 0], w, h, { ...none, n: [0, 0, -1] }); sp.face([X, 0, Z - d / 2], [0, 0, 1], [0, 1, 0], d, h, { ...none, n: [1, 0, 0] });
      }
      MADE.set(q, { live, k, x: Math.round(q.x * lane.p), y, z: far ? lane.z - 0.004 : z - 1 / 255, depth, w: size[0] * k });
    },
    draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ q) {
      const m = MADE.get(q); if (!m) return;
      let now = m.live[0]; for (const v of m.live) if (v.t <= t + 1e-4) now = v;
      const sx = m.x - (r.camera?.x ?? 0), reach = m.w + 60;
      if (sx > -reach && sx < 480 + reach) {
        let any = false;
        if (now.body) { drawRuns(r, now.body, m.x, m.y, m.z); any = true; }
        for (const v of now.kits) { const i = v.at(t, now.o); if (i >= 0 && v.runs[i]) { drawRuns(r, v.runs[i], m.x, m.y, m.z - 1 / 255); any = true; } }
        if (any) r.batch.style({ emis: 0, occ: 0, nx: 0, ny: 0, mat: 0 });
      }
      if (more.lamp) for (const l of more.lamp(now.o)) {
        const s = m.k, rad = Math.round((l.radius ?? 60) * s); if (sx < -rad - 40 || sx > 520 + rad) continue;
        addSetLight(r, { kind: 'glow', ...l, id: `${q.id ?? kind}_${l.x}_${l.y}`, x: m.x + Math.round((q.flip ? -l.x : l.x) * s), y: m.y + Math.round(l.y * s), radius: rad, on: l.on ?? [0.19, 0.5], dir: l.dir !== undefined && q.flip ? Math.PI - l.dir : l.dir, ...(m.depth ? { z: m.z } : {}) }, t);
      }
    },
    /** the ramps of what is drawn live: those of the objects painted so far (the palette is built after the painting), else of one tried out */
    get ramps() {
      if (used.size) return [...used].sort((a, b) => a - b).map((i) => RS[i]);
      const ids = new Set(), o = { seed: 7 }, { g } = padOf(o, 1); paint(g, o); for (const v of more.live?.(o) ?? []) for (let i = 0; i < v.n; i++) v.paint(g, i, o); for (const v of g.id) if (v >= 0) ids.add(v); return [...ids].map((i) => RS[i]);
    },
    ...(more.seat ? { seat: more.seat } : {}), ...(more.mark ? { mark: more.mark } : {}),
  };
  THINGS[kind] = def;
}
/** ticks: a held step of 1/n s */
const tick = (/** @type {number} */ t, /** @type {number} */ n) => Math.floor(t * n + 1e-4);

// ==== pipes, valves, gauges, pumps, tanks ======================================================================================
/** a dial: v 0..1 where the needle stands; red: from where it is dangerous */
function dial(/** @type {Pad} */ g, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ r, /** @type {number} */ v, red = 0.78, rim = M.brass, face = M.paper) {
  g.disc(x, y, r, rim); g.disc(x, y, r - 1.3, face, { same: true, flat: true, wear: 0, tone: 0.3 });
  if (r * g.k > 3.4) for (let i = 0; i <= 6; i++) { const a = (0.75 + i * 0.25) * Math.PI, q = r - 2.1; g.mark(x + Math.cos(a) * q - 0.5, y + Math.sin(a) * q - 0.5, 1, 1, i / 6 > red ? M.red : M.black); }
  needle(g, x, y, r, v);
}
function needle(/** @type {Pad} */ g, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ r, /** @type {number} */ v) { const a = (0.75 + v * 1.5) * Math.PI; g.rod(x, y, x + Math.cos(a) * (r - 2), y + Math.sin(a) * (r - 2), 0.9, M.black, { same: true, wear: 0 }); g.mark(x - 0.5, y - 0.5, 1, 1, M.redDark); }
/** the needle of a dial, alive: it trembles about v */
const swingKit = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ r, /** @type {number} */ v, /** @type {number} */ s, shake = 0.05, red = 0.78) => ({ n: 3, paint: (/** @type {Pad} */ g, /** @type {number} */ i) => dial(g, x, y, r, clamp(v + (i - 1) * shake, 0, 1.06), red), at: (/** @type {number} */ t) => [1, 1, 2, 1, 0, 1, 1, 0][(tick(t, 5) + s) % 8] });
/** two collars and their bolts where pipes meet; along: 'h' pipe lies */
function flange(/** @type {Pad} */ g, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {Mat} */ m, along = 'h') {
  if (along === 'h') { g.pipe(x - 2, y - w / 2 - 1.5, 1.8, w + 3, m, { tone: 0.4 }); g.pipe(x, y - w / 2 - 1.5, 1.8, w + 3, m); g.bolts([[x - 2, y - w / 2], [x - 2, y + w / 2 - 1]]); } else { g.tube(x - w / 2 - 1.5, y - 2, w + 3, 1.8, m, { sag: 0, tone: 0.4 }); g.tube(x - w / 2 - 1.5, y, w + 3, 1.8, m, { sag: 0 }); g.bolts([[x - w / 2, y - 2], [x + w / 2 - 1, y - 2]]); }
}
/** a valve in a lying pipe with its bonnet and wheel; a: turn of the wheel */
function valveOn(/** @type {Pad} */ g, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {Mat} */ m, /** @type {Mat} */ wheel, a = 0.3, r = w * 1.05) {
  g.ball(x, y, w * 0.85, m, { ry: w * 0.68 }); flange(g, x - w * 0.9, y, w, m); flange(g, x + w * 0.95, y, w, m);
  g.tube(x - w * 0.3, y - w * 1.35, w * 0.6, w * 0.9, m); g.rod(x, y - w * 1.9, x, y - w * 1.2, 1.2, M.steel);
  g.wheel(x, y - w * 2.1, r, wheel, { ry: r * 0.42, a, spokes: 4, w: 1.5 });
}

/** pipe_run: a length of pipe along a wall or over a floor. len, up (its middle over the floor), thick, valve: true, leak: true, state 'burst'; jet: what comes out of the break, 'water' | 'steam' | false */
K('pipe_run', [120, 50], (g, o) => {
  const L = o.len ?? 120, up = o.up ?? 40, w = o.thick ?? 7; if (o.state === 'burst' && o.jet !== false && o.jet !== 'steam') { const b = g.r(8, -12, 12); g.poly([[b - 30, 0], [b - 22, -2], [b - 4, -2.6], [b + 20, -2], [b + 34, 0], [b + 24, 2], [b - 18, 2]], M.water, { n: [0, -0.9] }); g.mark(b - 12, -1, 11, 1, M.glass, { tone: 1.4 }); g.mark(b + 9, 0, 7, 1, M.glass, { tone: 0.8 }); }
  const m = o.paint ? M[/** @type {'green'} */ (o.paint)] : g.pick(1, [M.iron, M.green, M.copper, M.grey]), x0 = -L / 2, lag = g.chance(2, 0.4);
  for (let x = x0 + g.r(3, 8, 16), i = 0; x < L / 2; x += g.r(4 + i, 34, 52), i++) { g.rod(x, -up - w, x, -up + w * 0.5, 1.6, M.ironDark); if (up < 60) { g.rod(x, -up, x, 0, 2, M.ironDark); g.foot(x - 2, x + 2); } }
  if (o.state === 'burst') {
    const b = g.r(8, -12, 12); g.pipe(x0, -up - w / 2, b - x0 - 2, w, m); g.pipe(b + 5, -up - w / 2, L / 2 - b - 5, w, m, { tone: -0.2 });
    g.poly([[b - 4, -up - w / 2], [b + 1, -up - w / 2 - 3], [b - 1, -up - 1], [b + 2, -up + 1], [b - 2, -up + w / 2 + 2], [b - 5, -up + w / 2]], m, { tone: 1 }); g.poly([[b + 5, -up - w / 2], [b + 2, -up], [b + 6, -up + w / 2]], M.soot);
  } else g.pipe(x0, -up - w / 2, L, w, m);
  if (lag) { const a = x0 + L * g.r(12, 0.1, 0.3), l = L * g.r(13, 0.2, 0.34); g.pipe(a, -up - w / 2 - 1.6, l, w + 3.2, M.canvas); for (let x = a + 3; x < a + l - 2; x += 7) g.pipe(x, -up - w / 2 - 1.6, 1, w + 3.2, M.ropeDark); g.run(a + l * 0.7, -up, 4, M.rustDark); }
  for (let x = x0 + g.r(20, 18, 30), i = 0; x < L / 2 - 6; x += g.r(21 + i, 44, 66), i++) if (!(lag && x < x0 + L * 0.64) || i) { flange(g, x, -up, w, m); if (g.chance(30 + i, 0.45)) g.run(x, -up, w, M.rustDark); }
  if (o.valve) valveOn(g, L * 0.24, -up, w, M.ironLight, M.red, o.state === 'open' ? 0.9 : 0.2);
}, { states: ['burst'], ext: (o) => { const L = (o.len ?? 120) / 2 + 4, u = (o.up ?? 40) + (o.state === 'burst' && o.jet === 'steam' ? 56 : 26); return [-L, -u, L, 3]; }, cast: 0, mark: (o) => [o.x, o.y - (o.up ?? 40)],
  live: (o) => (o.state === 'burst' ? (o.jet === false ? [] : [{ n: 4, at: (/** @type {number} */ t) => tick(t, 9) % 4, paint: (/** @type {Pad} */ g, /** @type {number} */ i) => jet(g, g.r(8, -12, 12) + 1, -(o.up ?? 40), i, o.jet === 'steam') }]) : o.leak ? [{ n: 4, at: (/** @type {number} */ t) => tick(t, 6) % 9 > 3 ? -1 : tick(t, 6) % 9, paint: (/** @type {Pad} */ g, /** @type {number} */ i) => { const up = o.up ?? 40; g.rod(4, -up + 5 + i * up * 0.22, 4, -up + 7 + i * up * 0.24, 1.2, M.glass, { tone: 1 }); } }] : []) });

/** what shoots out of a split pipe, picture i of 4: three streams that bend to the floor, or steam that spreads */
function jet(/** @type {Pad} */ g, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ i, steam = false) {
  const o = { wear: 0, bevel: false };
  if (steam) {
    // separate puffs: small and hard at the break, wide and broken up where they thin out
    for (let q = 7; q >= 0; q--) { const u = (q + i / 4) / 8, r = 1.4 + u * 7, a = x + 1 + u * u * 15 + (h2(q, 3, 9) - 0.5) * 9 * u, b = y - 3 - 40 * u; for (let k = 0; k < 4; k++) { const e = h2(q, k, 7) * TAU, d = r * 0.6, rr = r * (0.34 + 0.3 * h2(q, k, 8)); if (u > 0.55 && h2(q, k, 11) < (u - 0.5) * 1.3) continue; g.ball(a + Math.cos(e) * d, b + Math.sin(e) * d * 0.7, rr, M.steam, { ...o, ry: rr * 0.8, tone: 0.6 - u * 2.6 }); } } return; }
  for (const [vx, vy, n] of [[-22, 9, 5], [3, 22, 6], [25, 14, 5]]) for (let q = 0; q < n; q++) { const u = (q + i / 4) / n, v = Math.min(1, u + 0.11), at = (/** @type {number} */ a) => [x + vx * a, y - vy * a * 2 + (vy * 2 - y) * a * a]; const a = at(u), b = at(v); g.rod(a[0], a[1], b[0], b[1], u < 0.55 ? 2.2 : 1.4, M.glass, { ...o, tone: q & 1 ? 0.6 : 1.8 }); }
  for (let q = 0; q < 4; q++) g.face(x + [-24, -17, 20, 28][(q + i) % 4], -2 - ((q + i) & 1) * 2, 2, 1, M.glass, { ...o, tone: 2 });
}

/** pipe_wall: pipes that climb a wall, bend, cross; one of them is wrapped, one is cold. valves: how many */
K('pipe_wall', [84, 104], (g, o) => {
  const ms = [M.iron, M.green, M.copper, M.grey, M.red], H = 104;
  const back = g.pick(1, [-22, 20]); g.tube(back - 6, -H, 12, H, M.ironDark, { sag: 0.6 }); flange(g, back, -58, 12, M.iron, 'v');
  const xs = [-33, -19, -3, 12, 29], order = [3, 0, 4, 1, 2];
  for (const i of order) {
    const x = xs[i] + g.r(i, -2, 2), w = [4, 6, 3, 7, 5][i], m = ms[(i + Math.floor(g.rnd(9) * 5)) % 5], bend = i === 1 || i === 4, y = -[70, 46, 30, 84, 62][i] - g.r(i + 20, 0, 6);
    if (bend) { const to = x + (i === 1 ? -26 : 20); g.tube(x - w / 2, y + w * 0.4, w, -y - w * 0.4, m, { sag: 0 }); g.pipe(Math.min(x, to), y - w / 2, Math.abs(to - x), w, m); g.ball(x, y, w * 0.72, m); } else g.tube(x - w / 2, -H, w, H, m, { sag: 0 });
    flange(g, x, -g.r(i + 30, 14, 24), w, m, 'v');
    if (i === 3) { g.tube(x - w / 2 - 1.8, -76, w + 3.6, 34, M.canvas, { sag: 0.5 }); for (let y2 = -71; y2 < -44; y2 += 7) g.tube(x - w / 2 - 1.9, y2, w + 3.8, 1, M.ropeDark, { sag: 0.5 }); }
  }
  for (const y of [-92, -36]) { g.face(-40, y, 80, 2, M.ironDark); g.bolts([[-36, y], [-10, y], [20, y], [36, y]]); }
  const n = o.valves ?? 2, vs = [[-19, -29, M.red], [29, -44, M.yellow], [12, -24, M.ironLight]];
  for (let i = 0; i < n; i++) { const [x, y, m] = /** @type {any} */ (vs[i]); g.ball(x, y, 4.4, M.ironLight, { ry: 5 }); g.rod(x, y, x + 5, y, 1.6, M.steel); g.wheel(x + 1, y, 6, m, { spokes: 5, a: g.r(40 + i, 0, 1), w: 1.7 }); }
  // (the one telling thing: a rag tied round a joint, a tag on a wire)
  g.poly([[-6, -52], [1, -53], [2, -48], [0, -40], [-3, -47], [-6, -47]], M.sack, { tone: 0.4 }); g.mark(-5, -50, 6, 1, M.ropeDark);
  g.rod(30, -40, 32, -33, 0.8, M.steel); g.face(29, -33, 7, 9, M.paperOld); g.mark(30, -31, 5, 1, M.black); g.mark(30, -29, 3, 1, M.black);
  g.grime(7);
}, { ext: () => [-50, -106, 54, 3] });

/** valve_stand: a big handwheel on a pillar of its own. state: 'shut' | 'open' | 'locked' (a chain and a tag); turning: the wheel goes round */
K('valve_stand', [26, 42], (g, o) => {
  const m = g.pick(1, [M.green, M.grey, M.iron]), open = o.state === 'open';
  g.pipe(-15, -9, 30, 8, M.iron, { tone: -0.4 }); flange(g, -9, -5, 8, M.iron); flange(g, 10, -5, 8, M.iron);
  g.foot(-12, 13); g.tube(-6, -14, 12, 12, m, { lid: m, sag: 1.2 }); g.tube(-3, -28, 6, 16, m, { sag: 0.4 }); g.tube(-4.5, -29, 9, 2.4, m, { sag: 0.5, tone: 0.5 });
  g.rod(0, open ? -40 : -35, 0, -28, 1.8, M.steel);
  if (!o.turning) bigWheel(g, 0, -33, o.state === 'open' ? 0.95 : 0.35);
  if (o.state === 'locked') { g.chain([[-9, -31], [-4, -24], [3, -25], [8, -32]], 2.6, M.steel); g.face(2, -25, 5, 5, M.brass); g.ring(4.5, -26, 2.4, 1, M.steel); g.face(-9, -24, 8, 10, M.red); g.mark(-8, -22, 6, 1, M.paper); g.mark(-8, -20, 6, 1, M.paper); g.mark(-8, -18, 3, 1, M.paper); }
  g.grime(4);
}, { states: ['shut', 'open', 'locked'], live: (o) => (o.turning ? [{ n: 6, at: (/** @type {number} */ t) => tick(t, 7) % 6, paint: (/** @type {Pad} */ g, /** @type {number} */ i) => bigWheel(g, 0, -33, (i / 6) * (TAU / 6)) }] : []) });
function bigWheel(/** @type {Pad} */ g, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ a) { g.wheel(x, y, 11, M.red, { spokes: 6, a, w: 2.2, hub: 2.6, ry: 9.5 }); g.rod(x + Math.cos(a) * 9, y + Math.sin(a) * 8, x + Math.cos(a) * 9, y + Math.sin(a) * 8 - 3, 1.6, M.steel); }

/** gauge_post: one large dial on a pipe that comes out of the floor. v 0..1, steady: true */
K('gauge_post', [20, 48], (g, o) => {
  g.foot(-5, 6); g.tube(-2.5, -34, 5, 34, M.iron, { sag: 0 }); flange(g, 0, -6, 5, M.iron, 'v'); g.pipe(0, -17, 10, 3.4, M.copper); g.ball(10, -15.4, 2.4, M.brass); g.rod(10, -15, 10, -21, 1.4, M.red);
  g.ball(0, -35, 3.4, M.brass); dial(g, 0, -41, 9, o.v ?? 0.4); g.grime(4);
}, { mark: (o) => [o.x, o.y - 41], live: (o) => (o.steady ? [] : [swingKit(0, -41, 9, o.v ?? 0.4, o.seed ?? 3)]) });

/** gauge_panel: a slate board of dials over small cocks and lamps. v: the needles, lit: lamps burn, state 'broken': a glass is out and a needle hangs */
K('gauge_panel', [64, 74], (g, o) => {
  const m = g.pick(1, [M.steelDark, M.green, M.navy]);
  g.foot(-28, 29); g.rod(-25, 0, -25, -40, 3, M.ironDark); g.rod(25, 0, 25, -40, 3, M.ironDark); g.face(-26, -11, 52, 2, M.ironDark);
  for (let i = 0; i < 5; i++) g.tube(-21 + i * 9 + (i === 3 ? 2 : 0), -30, 2, 30 - (i % 2) * 7, i % 2 ? M.copper : M.iron, { sag: 0 });
  g.box(-31, -72, 62, 44, m, { top: 1.5 }); g.bolts([[-29, -70], [28, -70], [-29, -31], [28, -31]]);
  g.face(-22, -71.5, 38, 7, M.brassDark, { bevel: false }); g.text(-20, -70.5, 'BOILER 2', M.black, { tone: 1 });
  const at = PANEL; at.forEach(([x, y, r, v], i) => { if (i || o.steady) dial(g, x, y, r, clamp(v + (o.v ?? 0) * 0.5, 0, 1), i === 1 ? 0.6 : 0.8); });
  if (o.state === 'broken') { const [x, y, r] = at[1]; g.disc(x, y, r, M.brassDark); g.disc(x, y, r - 1.3, M.soot, { same: true, flat: true }); g.rod(x, y, x + 1, y + r + 3, 0.9, M.red); g.mark(x - 4, y - 3, 3, 1, M.glass, { tone: 2 }); g.mark(x + 1, y + 3, 3, 1, M.glass, { tone: 1 }); g.mark(13, -1, 3, 1, M.glass, { tone: 1 }); }
  for (let i = 0; i < 4; i++) { const on = o.lit && i !== 2; g.disc(-22 + i * 7, -36, 1.9, i === 2 ? M.redOff : on ? M.greenLit : M.greenOff, { emis: on ? 90 : 0 }); }
  for (const x of [10, 19]) { g.disc(x, -36, 2.6, M.brass); g.rod(x, -36, x + (x > 12 ? 3 : 0), x > 12 ? -36 : -40, 1.2, M.black); }
  // a card somebody tucked behind the frame, a pencil on a string
  g.face(20, -66, 8, 11, M.paper); g.mark(21, -64, 5, 1, M.black, { tone: 1 }); g.mark(21, -62, 6, 1, M.black, { tone: 1 }); g.mark(21, -60, 4, 1, M.red); g.rod(29, -58, 29, -48, 0.8, M.rope); g.rod(29, -48, 29, -44, 1.2, M.yellow);
}, { states: ['broken'], mark: (o) => [o.x, o.y - 52], live: (o) => (o.steady ? [] : [swingKit(PANEL[0][0], PANEL[0][1], PANEL[0][2], clamp(PANEL[0][3] + (o.v ?? 0) * 0.5, 0, 1), o.seed ?? 2)]), lamp: (o) => (o.lit ? [{ x: -12, y: -36, color: 'crt', radius: 34, k: 0.5 }] : []) });
const PANEL = [[-17, -54, 10, 0.42], [6, -56, 8, 0.3], [12, -43.5, 4.6, 0.55], [1, -42.5, 4, 0.2]];

/** water_pump: the iron pump of a village or a farmyard. state: 'dry' | 'flow' ; bucket: false to leave it away */
K('water_pump', [44, 50], (g, o) => {
  const m = g.pick(1, [M.green, M.iron, M.red]);
  g.foot(-15, 20); g.box(-15, -5, 32, 5, M.stone, { top: 3, side: 3 }); g.mark(5, -6, 9, 1, M.water);
  g.tube(-5, -36, 10, 31, m, { sag: 1 }); g.tube(-6.5, -9, 13, 3.4, m, { sag: 1.2 }); g.tube(-6.5, -37, 13, 3, m, { sag: 1.2, lid: m }); g.tube(-2.5, -43, 5, 6, m, { sag: 0.5, lid: m }); g.ball(0, -44, 2.4, m);
  g.pipe(4, -28, 10, 5, m); g.rod(13, -26, 15, -21, 4.4, m, { flat: true }); g.ring(13.5, -29, 2, 1, M.ironLight);
  g.rod(-1, -40, -14, -43, 1.8, M.iron); g.rod(-14, -43, -20, -24, 2.2, M.iron); g.ball(-20.5, -22, 1.8, M.iron, { tone: 1 }); g.ball(-1, -40, 1.5, M.ironLight);
  if (o.bucket !== false) pail(g, 15, -5, 10, 10, g.chance(2, 0.5) ? M.galv : M.woodDark, M.water);
  g.grime(5, M.greenOff);
}, { states: ['flow'], live: (o) => (o.state === 'flow' ? [{ n: 3, at: (/** @type {number} */ t) => tick(t, 8) % 3, paint: (/** @type {Pad} */ g, /** @type {number} */ i) => { g.rod(15, -20, 15.5, -12, 2, M.glass, { tone: 1 }); g.mark(14 + (i & 1), -20 + i * 2.4, 1.4, 2, M.glass, { tone: 2.4 }); g.rod(11 + i, -14 - i, 11 + i, -14 - i, 1, M.glass, { tone: 2 }); g.rod(19 - i, -13 - (i * 2) % 3, 19 - i, -13 - (i * 2) % 3, 1, M.glass, { tone: 2 }); } }] : []) });
/** a pail whose rim is open */
function pail(/** @type {Pad} */ g, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {Mat} */ m, /** @type {Mat | null} */ full) {
  g.poly([[x - w / 2, y - h], [x + w / 2, y - h], [x + w * 0.38, y], [x - w * 0.38, y]], m, { dir: 'v' }); const hw = w / 2;
  g.poly([[x - hw, y - h], [x - hw * 0.35, y - h], [x - hw * 0.28, y], [x - hw * 0.76, y]], m, { same: true, tone: 0.8 }); g.poly([[x + hw * 0.4, y - h], [x + hw, y - h], [x + hw * 0.76, y], [x + hw * 0.3, y]], m, { same: true, tone: -1 });
  g.disc(x, y - h, hw, full ?? M.soot, { ry: 1.5, flat: true }); g.ring(x, y - h, hw + 0.3, 1, by(m, 1), { ry: 1.9 }); g.mark(x - w * 0.44, y - h * 0.38, w * 0.88, 1, m, { tone: -1.1 });
  g.path(arc(x, y - h, hw, Math.PI, TAU, 8, h * 0.55), 0.8, M.steel, { tone: 0.4 });
}

/** motor_pump: an electric pump on a bed plate, with its pipes. state: 'on' | 'off' | 'flooded' (a tide line) */
K('motor_pump', [66, 40], (g, o) => {
  const m = g.pick(1, [M.blue, M.green, M.grey, M.orange]);
  g.foot(-31, 32); g.box(-31, -5, 62, 5, M.concrete, { top: 2 }); g.face(-27, -8, 52, 3, M.ironDark);
  g.tube(-26, -38, 7, 20, M.iron, { sag: 0 }); flange(g, -22.5, -26, 7, M.iron, 'v'); g.disc(-20, -17, 10, m); g.disc(-20, -17, 4, m, { tone: 0.8 }); g.bolts([[-27, -19], [-20, -25], [-14, -19], [-20, -9]]);
  g.pipe(-31, -19, 6, 6, M.iron); g.pipe(-10, -19, 11, 4, M.steel); g.face(-6, -21, 5, 8, M.yellow, { tone: -0.3 });
  g.pipe(2, -25, 24, 16, m); for (let x = 5; x < 23; x += 3) g.pipe(x, -25, 1, 16, m, { tone: -1 }); g.pipe(25, -24, 4, 14, M.steelDark); g.box(8, -30, 10, 5, m, { top: 1 }); g.face(4, -9, 4, 2, M.ironDark); g.face(20, -9, 4, 2, M.ironDark);
  g.path([[13, -30], [14, -37], [24, -39], [34, -39]], 1.4, M.rubber, { tone: 1 }); g.face(10, -18, 9, 5, M.brass, { same: true, tone: -0.4 }); g.mark(11, -17, 6, 1, M.black); 
  if (o.state === 'flooded') { for (let i = 0; i < 8; i++) g.mark(-30 + i * 7.7 + g.r(i, -1, 1), -20 - g.r(i + 9, 0, 1.5), 7, 1, M.salt, { tone: -1 }); g.grime(20, M.soil, 0.8); } else g.grime(5);
}, { states: ['on', 'flooded'], live: (o) => (o.state === 'on' ? [{ n: 2, at: (/** @type {number} */ t) => tick(t, 12) & 1, paint: (/** @type {Pad} */ g, /** @type {number} */ i) => { g.mark(-10, -19, 1, 1, M.steel); g.pipe(-10, -19 + i * 1.4, 11, 1.2, M.chrome); g.disc(17, -27.4, 1.3, M.greenLit, { emis: 110 }); } }] : []), lamp: (o) => (o.state === 'on' ? [{ x: 17, y: -28, color: 'crt', radius: 24, k: 0.4 }] : []) });

/** steel_tank: a round tank on legs with a ladder, a sight glass and a manhole. v 0..1 level; number: what is painted on it; state 'open' | 'split' */
K('steel_tank', [72, 104], (g, o) => {
  const m = g.pick(1, [M.cream, M.galv, M.sage, M.iron]), n = String(o.number ?? Math.floor(g.r(2, 2, 30)));
  g.foot(-28, 29); for (const x of [-27, -9, 10, 25]) { g.rod(x, 0, x, -24, 3, M.ironDark); g.face(x - 3, -2, 6, 2, M.iron); } g.rod(-26, -6, 9, -20, 1.2, M.ironDark); g.rod(-9, -19, 25, -6, 1.2, M.ironDark);
  g.tube(-3, -24, 6, 22, M.iron, { sag: 0 }); g.ball(0, -12, 4, M.iron); g.wheel(4, -12, 4.6, M.red, { spokes: 4, w: 1.4 });
  g.tube(-31, -96, 62, 76, m, { sag: 4, lid: m }); for (const y of [-74, -48]) { g.tube(-31, y, 62, 1, m, { sag: 4, tone: -0.9 }); g.bolts(Array.from({ length: 9 }, (_, i) => [-26 + i * 6.4, y + 5]), by(m, 0.4)); }
  g.tube(-8, -101, 14, 4, m, { lid: o.state === 'open' ? M.soot : m, sag: 1.4 }); if (o.state === 'open') { g.disc(13, -102, 7, m, { ry: 6 }); } else g.ball(-1, -102.5, 1.6, M.iron);
  g.text(1 - textW(n), -72, n, M.black, { big: 2, tone: 1, worn: g.wear * 0.08 });
  // the sight glass: how full it is
  const v = o.v ?? 0.6; g.rod(20, -84, 20, -32, 3, M.glass, { wear: 0, tone: -1 }); g.rod(20, -34 - 48 * v, 20, -32, 2, M.glass, { wear: 0, tone: 1 }); for (const y of [-85, -31]) g.face(17.5, y, 5, 3, M.brass);
  for (const x of [-25, -16]) g.rod(x, -102, x, -4, 1.3, M.ironLight); for (let y = -98; y < -6; y += 7) g.rod(-25, y, -16, y, 1.1, M.ironLight);
  if (o.state === 'split') { g.path([[8, -62], [11, -55], [9, -50], [13, -43], [11, -36]], 1.6, M.black); for (let i = 0; i < 4; i++) g.run(9 + i, -50 + i * 5, 26 - i * 3, M.water); } else if (g.wear > 0.45) { g.run(7, -47, 15); g.run(-27, -73, 12); }
  g.grime(6);
}, { states: ['open', 'split'], ext: () => [-42, -114, 42, 3], cast: [60, 96, 30] });

/** gas_bottles: cylinders chained to a rail, each at another age. n 1..5; state 'fallen': one lies */
K('gas_bottles', [46, 52], (g, o) => {
  const n = o.n ?? 3, cols = [M.red, M.sage, M.grey, M.black, M.yellow], w = 8.4, down = o.state === 'fallen';
  g.foot(-n * 5 - 1, n * 5); g.face(-n * 5 - 4, -31, n * 10 + 8, 2, M.ironDark);
  for (let i = 0; i < n; i++) {
    const x = -n * 5 + i * 10 + g.r(i, 0, 1.4), h = 42 - (g.chance(i + 9, 0.25) ? 11 : 0), m = cols[(i + Math.floor(g.rnd(3) * 5)) % 5], c = m === M.black ? M.ironDark : m;
    if (down && i === n - 1) { g.pipe(-n * 5 - 12, -7.6, 36, 8, c); g.ball(-n * 5 + 24, -3.6, 4, c); g.pipe(-n * 5 + 27, -5, 4, 3, M.brass); continue; }
    g.tube(x, -h + 5, w, h - 5, c, { sag: 0.6 }); g.ball(x + w / 2, -h + 5, w / 2, c, { ry: 4.6 }); g.tube(x + w / 2 - 1.4, -h - 3, 2.8, 4, M.brass, { sag: 0 }); if (g.chance(i + 20, 0.6)) g.tube(x + w / 2 - 2.4, -h - 4.5, 4.8, 5.6, c, { sag: 0.4, tone: 0.3 }); else g.rod(x + 1, -h - 2, x + w - 1, -h - 2, 1.4, M.steel);
    g.tube(x, -h + 9, w, 3, M.paper, { sag: 0.6, tone: -0.6, wear: 0.3 }); if (g.chance(i + 30, 0.5)) g.mark(x + 2, -h + 17, 4, 5, M.yellow, { tone: 0.3 });
  }
  g.chain(sag(-n * 5 - 2, -29, n * 5 + 1, -29, 3), 2.4, M.steel); g.grime(4);
}, { states: ['fallen'], ext: (o) => [-(o.n ?? 3) * 5 - 20, -56, (o.n ?? 3) * 5 + 14, 3] });

// ==== fire and iron ============================================================================================================
/** glowing coals or flames in an opening, picture i of 4 */
function embers(/** @type {Pad} */ g, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {number} */ i, flames = true) {
  const o = { bevel: false, wear: 0, flat: true };
  g.plane(() => {
    const n = Math.max(3, Math.round(w / 5));
    // tongues: wide at the foot, red at the tip, each with its own height; the middle of the bed burns highest
    if (flames) for (let a = 0; a < n; a++) {
      const c = h2(a, i, 12), q = (a + 0.5) / n, px = x + q * w + (h2(a, i >> 1, 13) - 0.5) * 2, f = h * (0.42 + 0.58 * c) * (1 - 0.9 * Math.abs(q - 0.5)), lean = (h2(a, i, 14) - 0.5) * 4, b = (w / n) * 0.72;
      for (const [k, t, m] of /** @type {any[]} */ ([[1, 1.2, M.hot], [0.66, 2.1, M.hot], [0.36, 3, M.hot]])) g.poly([[px - b * (0.55 + k * 0.45), y], [px - b * 0.5 * k, y - f * k * 0.5], [px + lean * k, y - f * k], [px + b * 0.6 * k, y - f * k * 0.45], [px + b * (0.55 + k * 0.45), y]], { ...m, t }, { ...o, emis: 70 + 50 * (1 - k) });
    }
    for (let a = 0; a < w / 3; a++) { const q = h2(a, i >> 1, 11); g.face(x + a * 3, y - 1.6 - q * 1.8, 3.2, 2 + q * 1.8, { ...M.hot, t: q > 0.72 ? 3 : q > 0.35 ? 2 : 1 }, { ...o, emis: 80 }); }
  });
}
const fireKit = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, flames = true) => ({ n: 6, at: (/** @type {number} */ t) => [0, 3, 1, 4, 2, 5, 1, 3, 0, 4, 2, 5][tick(t, 8) % 12], paint: (/** @type {Pad} */ g, /** @type {number} */ i) => embers(g, x, y, w, h, i, flames) });

/** boiler: type 'shell' (a riveted front in brickwork, two fire doors) | 'upright' | 'school' (cast sections, a jacket). state: 'cold' | 'lit' | 'open' (a fire door stands open); v: pressure */
K('boiler', [104, 104], (g, o) => {
  const type = o.type ?? 'shell', hot = o.state === 'lit' || o.state === 'open', wide = o.state === 'open';
  if (type === 'school') {
    g.foot(-22, 23); g.tube(8, -104, 11, 46, M.iron, { sag: 1 }); flange(g, 13.5, -70, 11, M.iron, 'v');
    g.box(-22, -52, 44, 50, M.cream, { top: 3, side: 6 }); for (let i = 0; i < 5; i++) g.mark(-22 + i * 8.8, -51, 1, 48, M.cream, { tone: -1.2 }); g.face(-20, -2, 40, 2, M.black);
    g.face(-14, -46, 28, 9, M.iron); g.text(-12, -44, 'IDEAL', M.ironLight, { tone: 1 }); fireDoor(g, -10, -33, 16, 13, wide, hot); fireDoor(g, -10, -14, 16, 9, false, false);
    dial(g, 16, -41, 4, o.v ?? 0.35); g.pipe(-36, -44, 14, 5, M.copper); flange(g, -27, -41.5, 5, M.copper); g.tube(-38, -104, 5, 65, M.copper, { sag: 0 }); g.pipe(-38, -12, 16, 5, M.iron); valveOn(g, -31, -9.5, 4.6, M.ironLight, M.red, 0.2, 4.4);
    g.rod(29, 0, 33, -38, 1.5, M.ironDark); g.face(27, -3, 6, 3, M.ironDark); scuttle(g, 33, 0); g.run(-4, -20, 8); g.grime(6, M.soot); return;
  }
  if (type === 'upright') {
    g.foot(-22, 23); g.tube(-5, -104, 10, 26, M.ironDark, { sag: 1 }); g.tube(-22, -80, 44, 78, M.iron, { sag: 4, tone: 0.2 }); g.tube(-14, -86, 28, 9, M.iron, { sag: 3, lid: M.iron, tone: 0.3 }); g.tube(-24, -6, 48, 6, M.ironDark, { sag: 4 });
    for (const y of [-64, -42]) { g.tube(-22.5, y, 45, 2, M.iron, { sag: 4, tone: -0.6 }); g.bolts(Array.from({ length: 9 }, (_, i) => [-19 + i * 4.7, y + 3.6 * Math.sqrt(1 - ((i - 4) / 4.6) ** 2)]), M.ironLight); }
    fireDoor(g, -9, -26, 18, 14, wide, hot); g.face(-7, -10, 14, 4, M.black); dial(g, 0, -60, 6, o.v ?? 0.4); g.rod(-15, -58, -15, -40, 2.4, M.glass, { wear: 0 }); g.face(-17, -59, 4, 2, M.brass); g.face(-17, -40, 4, 2, M.brass);
    g.rod(12, -84, 12, -94, 2, M.brass); g.ball(12, -95, 2.2, M.brass); g.pipe(18, -74, 20, 6, M.canvas); g.tube(34, -73, 6, 73, M.iron, { sag: 0 }); scuttle(g, -33, 0); if (g.wear > 0.3) { g.run(7, -58, 20); g.run(-12, -37, 14); } g.grime(7, M.soot); return;
  }
  // the brick setting, the round front, two furnaces side by side
  g.foot(-52, 52); g.box(-52, -96, 104, 96, M.brick, { top: 3 }); g.box(-54, -100, 108, 5, M.stone, { top: 2 });
  g.disc(0, -51, 41, M.ironDark); g.disc(0, -51, 38.5, M.iron, { tone: 0.2 }); g.bolts(Array.from({ length: 26 }, (_, i) => [Math.cos((i / 26) * TAU) * 39.4, -51 + Math.sin((i / 26) * TAU) * 39.4]), M.ironLight);
  for (const x of [-17, 17]) { g.ring(x, -40, 15.5, 2.5, M.iron, { tone: 0.6 }); g.poly(arc(x, -43, 11, Math.PI, TAU, 8, 9), M.ironDark, { tone: 1, bevel: true }); g.face(x - 11, -31.4, 22, 2.2, M.brass, { bevel: false, tone: -0.4 }); fireDoor(g, x - 9, -45, 18, 14, wide && x > 0, hot); g.face(x - 9, -30, 18, 5, M.black); for (let i = 0; i < 4; i++) g.mark(x - 8 + i * 5, -29, 2, 3, M.iron, { tone: -0.8 }); }
  dial(g, -11, -76, 7, o.v ?? 0.45); dial(g, 6, -79, 4.4, 0.3); for (const x of [18, 24]) { g.rod(x, -82, x, -64, 2.2, M.glass, { wear: 0, tone: x < 20 ? 0 : -0.8 }); g.face(x - 1.8, -83, 3.6, 2.4, M.brass); g.face(x - 1.8, -64, 3.6, 2.4, M.brass); }
  g.tube(-5, -108, 9, 12, M.iron, { sag: 1 }); valveOn(g, 24, -100, 6, M.iron, M.red, 0.4); g.pipe(4, -103, 50, 6, M.iron); g.face(-9, -64, 18, 6, M.brassDark); g.text(-7, -63, 'NO 2', M.black, { tone: 1 });
  g.rod(38, 0, 46, -52, 1.6, M.ironLight); g.rod(46, -52, 49, -50, 1.6, M.ironLight); g.run(-17, -28, 10); if (g.wear > 0.35) { g.run(12, -62, 14); g.run(-26, -66, 20); } g.grime(9, M.soot);
}, { states: ['lit', 'open'], ext: () => [-62, -116, 62, 3], mark: (o) => [o.x, o.y - 45], cast: [90, 96, 20],
  live: (o) => { const lit = o.state === 'lit' || o.state === 'open', type = o.type ?? 'shell', w = o.state === 'open', at = type === 'shell' ? [8, -45, 18, 14] : type === 'upright' ? [-9, -26, 18, 14] : [-10, -33, 16, 13]; return lit ? [w ? fireKit(at[0] + 1.5, at[1] + at[3] - 1, at[2] - 3, at[3] - 3) : { n: 2, at: (/** @type {number} */ t) => tick(t, 4) % 3 === 0 ? 1 : 0, paint: (/** @type {Pad} */ g, /** @type {number} */ i) => { for (const dx of type === 'shell' ? [0, -34] : [0]) { const x = at[0] + dx; for (let q = 0; q < 4; q++) g.face(x + 3 + q * 3.4, at[1] + at[3] * 0.56, 2, 1.4, q === i * 2 ? M.hotter : M.hot, { emis: 110, bevel: false }); g.face(x + 2, at[1] + at[3] + 1.6, at[2] - 4, 1.2, M.hot, { emis: 80, bevel: false }); } } }] : []; },
  lamp: (o) => { const type = o.type ?? 'shell', x = type === 'shell' ? 17 : 0, y = type === 'shell' ? -36 : type === 'upright' ? -18 : -25; return o.state === 'open' ? [{ x: x + 4, y, color: 'fire', radius: 130, k: 1.5, flicker: 'flame' }] : o.state === 'lit' ? [{ x, y: y + 8, color: 'fire', radius: 54, k: 0.6, flicker: 'flame' }] : []; } });
/** a fire chamber seen through its door: dark at the top and the sides, glowing toward the bed */
function glowHole(/** @type {Pad} */ g, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h) {
  g.face(x, y, w, h, M.soot, { bevel: false, wear: 0 });
  for (const [q, t, e] of [[0.22, 0, 24], [0.46, 0.5, 40], [0.68, 1, 56]]) g.poly([[x + w * (0.3 - q * 0.36), y + h], [x + w * (0.34 - q * 0.3), y + h * (q + 0.16)], [x + w * 0.38, y + h * q], [x + w * 0.66, y + h * (q + 0.04)], [x + w * (0.7 + q * 0.28), y + h * (q + 0.2)], [x + w * (0.72 + q * 0.34), y + h]], M.hot, { same: true, tone: t - 2, emis: e, clip: (a) => a >= x && a <= x + w });
}
/** a cast door with its latch, air holes, hinges; open: swung to the left, the grate shows */
function fireDoor(/** @type {Pad} */ g, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, open = false, hot = false) {
  g.face(x - 1.5, y - 1.5, w + 3, h + 3, M.ironDark, { tone: 0.6 });
  if (open) { if (hot) glowHole(g, x, y, w, h); else g.face(x, y, w, h, M.black, { bevel: false }); g.poly([[x - 1, y], [x - 7, y - 2], [x - 7, y + h + 2], [x - 1, y + h]], M.iron, { bevel: true, n: [-0.6, 0], tone: 0.3 }); g.mark(x - 6, y + h / 2, 3, 1, M.ironLight); return; }
  g.face(x, y, w, h, M.iron, { tone: 0.5 }); for (let i = 0; i < 4; i++) g.mark(x + 3 + i * 3.4, y + h * 0.56, 2, 1.4, M.black); g.mark(x + 2, y + 2, w - 4, 1, M.iron, { tone: -0.9 }); g.face(x - 1, y + 2, 4, 1.6, M.ironLight); g.face(x - 1, y + h - 4, 4, 1.6, M.ironLight); g.rod(x + w - 4, y + h * 0.35, x + w + 1.5, y + h * 0.35, 1.7, M.steel);
}
function scuttle(/** @type {Pad} */ g, /** @type {number} */ x, /** @type {number} */ y) { g.poly([[x - 6, y - 9], [x + 8, y - 11], [x + 5, y], [x - 5, y]], M.ironDark, { bevel: true }); g.disc(x + 0.5, y - 10, 6, M.coal, { ry: 2.4 }); g.path(arc(x + 1, y - 9, 6, Math.PI, TAU, 6), 1, M.steel); }

/** bread_oven: a baker's brick oven, mouth, hood, peel against it. state: 'cold' | 'lit' | 'shut' ; bread: loaves on the sill */
K('bread_oven', [96, 92], (g, o) => {
  const lit = o.state === 'lit', shut = o.state === 'shut';
  g.foot(-46, 46); g.box(-46, -84, 92, 84, M.brick, { top: 4 }); g.box(-20, -96, 40, 13, M.brick, { top: 2, tone: -0.5 }); g.poly([[-30, -84], [30, -84], [22, -74], [-22, -74]], M.stone, { tone: -0.3 });
  // (plaster that fell off the corner shows the brick; the front is limewashed)
  g.face(-46, -74, 92, 30, M.cream, { k: undefined, tone: -0.4, bevel: false, clip: (/** @type {number} */ x, /** @type {number} */ y) => noise(x / 7 + 40, y / 5 + 40, g.seed) < 0.66 - (x > 30 ? 0.18 : 0) });
  g.poly(arc(0, -42, 21, Math.PI, TAU, 12, 19).concat([[21, -36], [-21, -36]]), M.fire, { tone: 0.5 }); g.poly(arc(0, -42, 17, Math.PI, TAU, 12, 15).concat([[17, -38], [-17, -38]]), M.black);
  for (let i = 0; i < 9; i++) { const a = Math.PI + ((i + 0.5) / 9) * Math.PI; g.rod(Math.cos(a) * 17, -42 + Math.sin(a) * 15, Math.cos(a) * 21, -42 + Math.sin(a) * 19, 0.9, M.soot, { same: true }); }
  if (shut) { g.poly(arc(0, -42, 16, Math.PI, TAU, 12, 14).concat([[16, -38], [-16, -38]]), M.iron, { bevel: true }); g.rod(-4, -46, 4, -46, 1.8, M.steel); g.face(-13, -40, 26, 2, M.ironLight); } else g.face(-16, -40, 32, 2, M.ash);
  g.box(-28, -38, 56, 5, M.stone, { top: 3 });
  g.mark(-14, -74, 28, 16, M.soot, { clip: (/** @type {number} */ x, /** @type {number} */ y) => noise(x / 5, y / 3, 5) > 0.45 + Math.abs(x) * 0.02 });
  g.face(-18, -26, 36, 22, M.black); for (let i = 0; i < 7; i++) { const x = -16 + i * 5 + g.r(i, -1, 1); g.disc(x + 1, -7 - (i % 3) * 5, 2.8, M.end, { tone: -0.5 }); } for (let i = 0; i < 5; i++) g.disc(-12 + i * 6, -14 - (i % 2) * 3, 2.6, M.end, { tone: -0.9 }); g.box(-20, -28, 40, 3, M.stone, { top: 0 });
  g.rod(40, 0, 52, -88, 1.8, M.woodLight); g.poly([[50, -86], [56, -87], [58, -104], [50, -103]], M.woodLight, { bevel: true });
  if (o.bread !== false) for (const [x, s] of [[-22, 0], [-13, 1], [17, 2]]) { g.ball(x, -43 + (s === 1 ? 0.4 : 0), 4.8, M.copper, { ry: 3, tone: 0.3 }); g.mark(x - 2, -45, 1, 2, M.sack, { tone: 1 }); g.mark(x + 1, -45, 1, 2, M.sack, { tone: 1 }); }
  g.face(-43, -68, 7, 3, M.iron); g.rod(-42, -66, -42, -54, 1, M.iron); g.rod(-38, -66, -38, -58, 1, M.steel); g.grime(8, M.ash);
}, { states: ['lit', 'shut'], ext: () => [-52, -106, 64, 3], mark: (o) => [o.x, o.y - 46], live: (o) => (o.state === 'lit' ? [fireKit(-13, -39, 26, 13)] : []), lamp: (o) => (o.state === 'lit' ? [{ x: 0, y: -44, color: 'fire', radius: 120, k: 1.4, flicker: 'flame' }] : []) });

/** furnace: a steel smelting or burning furnace with a counterweighted door. state: 'cold' | 'open' (white heat) | 'shut' */
K('furnace', [92, 100], (g, o) => {
  const open = o.state === 'open';
  g.foot(-40, 41); g.box(-40, -76, 80, 76, M.iron, { top: 4, side: 5 }); for (const x of [-38, -14, 12, 35]) g.face(x, -76, 4, 76, M.ironDark, { tone: 0.5 }); for (const y of [-74, -14]) g.face(-40, y, 80, 4, M.ironDark, { tone: 0.7 }); g.bolts([[-37, -72], [-13, -72], [13, -72], [36, -72], [-37, -12], [-13, -12], [13, -12], [36, -12]]);
  g.poly([[-16, -76], [16, -76], [9, -90], [-9, -90]], M.iron, { bevel: true }); g.tube(-8, -112, 16, 23, M.rustDark, { sag: 1.2 });
  g.face(-19, -56, 38, 34, M.fire, { tone: 0.4 }); if (open) glowHole(g, -15, -52, 30, 28); else g.face(-15, -52, 30, 28, M.black, { bevel: false });
  const dy = open ? -27 : 0; g.face(-17, -54 + dy, 34, 30, M.rustDark, { tone: 0.9 }); g.face(-14, -51 + dy, 28, 24, M.fire, { tone: -0.3, wear: 0 }); g.face(-17, -54 + dy, 34, 3, M.iron); g.disc(0, -40 + dy, 2.2, open ? M.ironDark : M.hot, { emis: open ? 0 : o.state === 'shut' ? 100 : 0 });
  for (const s of [-1, 1]) { g.chain([[s * 15, -55 + dy], [s * 15, -86], [s * 30, -86], [s * 30, open ? -48 : -66]], 2, M.steel); g.wheel(s * 22, -87, 4, M.ironLight, { spokes: 4, w: 1.3 }); g.face(s * 30 - 4, open ? -48 : -66, 8, 13, M.ironDark, { tone: 0.5 }); }
  g.box(-22, -22, 44, 5, M.iron, { top: 3 }); g.rod(44, 0, 50, -62, 1.6, M.ironLight); g.rod(50, -62, 46, -65, 1.6, M.ironLight); g.poly([[-58, 0], [-34, 0], [-38, -5], [-47, -8], [-54, -4]], M.ash); g.rod(-54, -2, -58, -40, 1.6, M.wood); g.poly([[-58, -2], [-49, -2], [-51, -9], [-56, -9]], M.steel);
  g.run(-16, -22, 10); g.run(20, -60, 16); g.grime(8, M.soot);
}, { states: ['open', 'shut'], ext: () => [-62, -118, 58, 3], mark: (o) => [o.x, o.y - 40], live: (o) => (o.state === 'open' ? [fireKit(-14, -25, 28, 18)] : []), lamp: (o) => (o.state === 'open' ? [{ x: 0, y: -38, color: 'fire', radius: 170, k: 2, flicker: 'flame' }] : o.state === 'shut' ? [{ x: 0, y: -38, color: 'fire', radius: 40, k: 0.5, flicker: 'flame' }] : []) });

/** forge: a smith's hearth of brick under a sheet hood, coals, tongs on the rail, a trough. state: 'cold' | 'lit' */
K('forge', [88, 100], (g, o) => {
  g.foot(-34, 36); g.box(-34, -30, 68, 30, M.brick, { top: 4, side: 4 }); g.box(-36, -33, 72, 4, M.iron, { top: 4 }); g.face(-14, -19, 22, 17, M.black); g.box(-16, -21, 26, 3, M.stone, { top: 0 });
  for (let i = 0; i < 9; i++) g.ball(-16 + i * 3.4, -37 - g.r(i, 0, 2.6) - 2.4 * Math.sin(((i + 0.5) / 9) * Math.PI), 2.6, M.coal);
  g.poly([[-32, -62], [34, -62], [15, -84], [-9, -84]], M.ironLight, { tone: -0.8, bevel: true }); g.face(-33, -64, 68, 4, M.iron); g.tube(-4, -112, 14, 29, M.rustDark, { sag: 1 }); g.rod(-32, -33, -32, -62, 2, M.ironDark); g.rod(33, -33, 33, -62, 2, M.ironDark);
  // the rail: tongs, a swage, a shoe; the gap where a hammer hangs by day
  g.face(-32, -27, 66, 1.6, M.ironLight); for (const [x, l, m] of /** @type {any[]} */ ([[-27, 17, M.iron], [-22, 19, M.steel], [16, 15, M.iron], [28, 18, M.iron]])) { g.rod(x, -27, x + 1, -27 + l, 1.2, m); g.rod(x + 3, -27, x + 1.5, -27 + l, 1.2, m); g.rod(x + 1, -27 + l, x - 1, -24 + l, 1.3, m); } shoe(g, 22.5, -22, 3.6);
  g.box(40, -14, 22, 14, M.woodDark, { top: 3, topMat: M.water }); g.face(40, -11, 22, 1.5, M.iron); g.face(40, -4, 22, 1.5, M.iron); g.grime(7, M.soot);
}, { states: ['lit'], ext: () => [-44, -116, 68, 3], mark: (o) => [o.x, o.y - 42], live: (o) => (o.state === 'lit' ? [fireKit(-13, -36, 23, 11)] : []), lamp: (o) => (o.state === 'lit' ? [{ x: -2, y: -44, color: 'fire', radius: 125, k: 1.5, flicker: 'flame' }] : []) });
function shoe(/** @type {Pad} */ g, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ r, m = M.steel) { g.path(arc(x, y, r, Math.PI * 0.72, Math.PI * 2.28, 9, r * 1.15), Math.max(1.1, r * 0.38), m); }

/** anvil: on an elm stump with a strap, a hammer across it. hammer: false; shoe: a horseshoe lies on the face; state 'hot': a glowing bar */
K('anvil', [34, 30], (g, o) => {
  g.foot(-11, 12); g.tube(-11, -18, 22, 18, M.woodDark, { sag: 1.6, lid: M.end, tone: 0.4 }); g.tube(-11.3, -14, 22.6, 2, M.iron, { sag: 1.6 }); g.tube(-11.3, -5, 22.6, 2, M.iron, { sag: 1.6 }); g.rod(8, -12, 10, -2, 1, M.black, { same: true });
  g.poly([[-9, -18.5], [9, -18.5], [7, -21], [4, -22], [4, -25], [-4, -25], [-4, -22], [-7, -21]], M.ironDark, { tone: 0.8 });
  g.poly([[-17, -29.4], [-9, -30], [-9, -24.6], [-12, -25.6], [-16, -28]], M.iron, { tone: 0.5 }); g.poly([[-9, -30], [13, -30], [13, -26.5], [5, -24.5], [-6, -24.5], [-9, -26]], M.iron, { tone: 0.3 });
  g.mark(-9, -30, 22, 1.2, M.chrome, { tone: -0.3 }); g.mark(-16, -29.4, 7, 1, M.steel, { tone: 0.6 }); g.mark(9, -30, 1.4, 1.2, M.black); g.bolts([[-7, -19], [6, -19]], M.steel);
  if (o.state === 'hot') g.rod(-2, -31, 16, -32, 1.8, M.iron, { tone: 0.5 });
  if (o.shoe) shoe(g, 1, -33, 3.2); else if (o.hammer !== false && o.state !== 'hot') { g.rod(-3, -31.5, 15, -33.5, 1.5, M.woodLight); g.face(-6, -35, 5, 5, M.steel); }
  g.grime(4, M.soot);
}, { states: ['hot'], ext: () => [-22, -42, 24, 3], live: (o) => (o.state === 'hot' ? [{ n: 2, at: (/** @type {number} */ t) => tick(t, 3) & 1, paint: (/** @type {Pad} */ g, /** @type {number} */ i) => g.rod(-9, -30.8, 0, -31.2, 2, i ? M.hotter : M.hot, { emis: 120, tone: 0.5 }) }] : []), lamp: (o) => (o.state === 'hot' ? [{ x: -5, y: -32, color: 'fire', radius: 46, k: 0.8 }] : []) });

/** bellows: the great pear-shaped bellows of a forge in its frame. state 'pumping' */
K('bellows', [68, 62], (g, o) => {
  g.foot(-28, 30); for (const x of [-26, 20]) { g.rod(x, 0, x, -58, 3, M.woodDark); g.rod(x + 7, 0, x + 7, -54, 2.4, M.woodDark, { tone: -0.9 }); } g.face(-29, -59, 60, 3.4, M.wood); g.rod(-26, -14, 20, -14, 2.2, M.woodDark);
  if (o.state !== 'pumping') lung(g, 0); g.rod(-30, -56, 31, -52, 2.2, M.wood); g.rod(32, -52, 32, -24, 1, M.rope); g.rod(29, -23, 35, -23, 2, M.wood); g.grime(4, M.soot);
}, { states: ['pumping'], live: (o) => (o.state === 'pumping' ? [{ n: 4, at: (/** @type {number} */ t) => [0, 1, 2, 3, 3, 2, 1, 1, 0, 0][tick(t, 5) % 10], paint: (/** @type {Pad} */ g, /** @type {number} */ i) => lung(g, i) }] : []) });
function lung(/** @type {Pad} */ g, /** @type {number} */ i) {
  // two bags one over the other, hinged at the nozzle: boards above, between and below, the hide between them in deep pleats
  const up = i * 2.2, dn = (3 - i) * 1.2, top = -45 - up, mid = -28, low = -15 + dn;
  const bag = (/** @type {number} */ a0, /** @type {number} */ a1, /** @type {number} */ b0, /** @type {number} */ b1, t = 0) => {
    const n = 3, e = [], x = 25; for (let q = 0; q < n; q++) { const y0 = b0 + ((b1 - b0) * q) / n, y1 = b0 + ((b1 - b0) * (q + 1)) / n; e.push([x, y0], [x + 3.4, (y0 + y1) / 2]); } e.push([x, b1]);
    g.poly([[-23, a0], ...e, [-23, a1]], M.leather, { tone: t, dir: 'h' });
    for (let q = 0; q < n; q++) { const u = (q + 0.5) / n, v = q / n; g.rod(-20, a0 + (a1 - a0) * u, x + 3, b0 + (b1 - b0) * u, 1.4, M.leather, { same: true, tone: t + 1 }); if (q) g.rod(-20, a0 + (a1 - a0) * v, x, b0 + (b1 - b0) * v, 1.5, M.leather, { same: true, tone: t - 1.5 }); }
    for (let q = 0; q < 5; q++) { const u = 0.2 + q * 0.18, yb = b1 + (a1 - b1) * (1 - u); g.mark(-23 + 48 * u, yb - 1.4, 1, 1, M.brass); }
  };
  bag(-26, -24, mid, low, -0.4); bag(-31, -28, top, mid, 0.3);
  g.rod(-25, -25, 27, low + 1, 2.4, M.wood, { flat: true, tone: -0.6 }); g.rod(-25, -28, 27, mid, 2.2, M.wood, { flat: true, tone: -0.1 }); g.rod(-25, -31, 27, top - 1, 2.6, M.wood, { flat: true, tone: 0.4 });
  g.poly([[-38, -30], [-24, -33], [-22, -28], [-24, -23], [-38, -26]], M.iron, { bevel: true }); g.box(8, top + 1.4 - 5, 9, 4, M.ironDark, { top: 1.4 });   // (an iron weight on the top board presses the blast out)

}

// ==== the workshop =============================================================================================================
/** a hand tool that hangs from or stands at x, y (its head up) */
function tool(/** @type {Pad} */ g, /** @type {string} */ kind, /** @type {number} */ x, /** @type {number} */ y) {
  switch (kind) {
    case 'hammer': g.rod(x, y + 2, x, y + 13, 1.5, M.woodLight); g.face(x - 3.5, y, 7, 3, M.steel); break;
    case 'saw': g.poly([[x - 2, y + 4], [x + 2, y + 4], [x + 4, y + 20], [x - 1, y + 20]], M.steel); g.face(x - 3, y - 1, 6, 5, M.wood); g.mark(x - 1, y + 1, 2, 2, M.black); break;
    case 'spanner': g.rod(x, y + 2, x, y + 12, 1.5, M.chrome, { tone: -1 }); g.ring(x, y + 1, 2.4, 1.2, M.steel); g.face(x - 2, y + 12, 1.4, 3, M.steel); g.face(x + 1, y + 12, 1.4, 3, M.steel); break;
    case 'pliers': g.rod(x - 1, y + 4, x - 2.5, y + 12, 1.3, M.red); g.rod(x + 1, y + 4, x + 2.5, y + 12, 1.3, M.red); g.face(x - 1.5, y, 3, 5, M.steel); break;
    case 'driver': g.rod(x, y, x, y + 4, 2.6, M.yellow); g.rod(x, y + 5, x, y + 12, 1, M.steel); break;
    case 'square': g.face(x - 1, y, 2, 12, M.wood); g.face(x + 1, y, 9, 1.6, M.steel); break;
    case 'coil': g.ring(x, y + 5, 5.4, 2, M.ropeDark); g.ring(x + 0.6, y + 5.6, 4, 1.2, M.rope); break;
    case 'chisel': g.rod(x, y, x, y + 4, 2, M.wood); g.face(x - 1, y + 5, 2, 7, M.steel); break;
    case 'tongs': g.rod(x - 1.5, y + 6, x - 2.5, y + 20, 1.1, M.iron); g.rod(x + 1.5, y + 6, x + 2.5, y + 20, 1.1, M.iron); g.ring(x, y + 3, 3, 1.3, M.iron); break;
    default: throw new Error(`tool "${kind}"`);
  }
}
/** a vise whose jaw hangs over the edge at x, y */
function vise(/** @type {Pad} */ g, /** @type {number} */ x, /** @type {number} */ y, m = M.blue) { g.face(x - 3, y - 4, 8, 4, M.iron); g.box(x - 6, y - 10, 5, 8, m, { top: 1 }); g.box(x + 0, y - 10, 7, 8, m, { top: 1, tone: -0.3 }); g.face(x - 1.4, y - 9, 1.4, 4, M.steel); g.pipe(x - 12, y - 6, 7, 1.8, M.chrome, { tone: -1 }); g.rod(x - 11, y - 9, x - 11, y - 1, 1.1, M.steel); }
function tin(/** @type {Pad} */ g, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {Mat} */ m, label = true) { g.tube(x, y - h, w, h, label ? M.galv : m, { lid: M.galv, sag: 0.8 }); if (label) { g.tube(x, y - h * 0.82, w, h * 0.55, m, { sag: 0.8, tone: 0.2 }); } }

/** workbench: top with a vise and the work of the day, drawers, a shelf of tins. busy 0..1; state: 'wrecked' (swept off, a leg gone); lamp: true: a lamp on an arm */
// (the thing on it is a clock that is being mended, stopped at a quarter past twelve)
K('workbench', [92, 58], (g, o) => {
  const m = g.pick(1, [M.wood, M.woodDark, M.greywood]), bad = o.state === 'wrecked';
  g.foot(-43, 44); for (const x of [-40, 36]) { g.rod(x + 6, -3, x + 6, -26, 2.4, m, { tone: -1.6 }); } g.face(-38, -11, 76, 3, m, { tone: -0.6 });
  // under it: tins, a box of scrap, an old coat somebody never fetched
  tin(g, -31, -11, 7, 8, M.red); tin(g, -22, -11, 6, 7, M.cream); g.box(-12, -17, 16, 6, M.rustDark, { top: 1.5, topMat: M.soot }); g.rod(-8, -17, -3, -22, 1, M.steel); g.rod(0, -17, 2, -21, 1, M.steel); g.poly([[7, -11], [9, -17], [13, -20], [17, -18], [22, -20], [27, -15], [27, -10], [25, -3], [22, -5], [20, -9], [17, -6], [13, -10]], M.tarp); for (const [a, b] of [[12, 15], [17, 18], [23, 23]]) g.rod(a + 1, -17, b, -9, 1, M.tarp, { same: true, tone: -1.3 });
  g.face(-42, -30, 4.4, 30, m); if (bad) { g.poly([[36, -30], [41, -30], [44, -16], [40, -14]], m); g.rod(50, -1, 32, -3, 3.4, m); } else g.face(37, -30, 4.4, 30, m);
  const tilt = (/** @type {() => void} */ f) => f();
  tilt(() => { g.box(-45, -33, 90, 4, m, { top: 4 }); g.face(-36, -29, 24, 7, m, { tone: -0.5 }); g.face(-10, -29, 22, 7, m, { tone: -0.5 }); g.mark(-25, -26, 4, 1, M.brass); g.mark(0, -26, 4, 1, M.brass); });
  g.mark(-12, -35, 9, 1, M.soot, { tone: 1 }); g.mark(8, -36, 6, 1, M.woodLight, { tone: 1 });
  if (!bad) {
    vise(g, 36, -33, g.pick(2, [M.blue, M.red, M.grey])); const b = o.busy ?? 0.7;
    if (b > 0.1) { g.box(-40, -44, 15, 10, M.red, { top: 1.5, tone: -0.4 }); g.path([[-38, -45.5], [-37, -49], [-29, -49], [-28, -45.5]], 1, M.steel); g.mark(-34, -41, 3, 1, M.chrome); }
    if (b > 0.3) { g.disc(-10, -41.4, 7.4, M.woodDark, { tone: 0.5 }); g.disc(-10, -41.4, 5.8, M.paper, { same: true, flat: true, wear: 0 }); for (const [a, b] of [[0, -5], [4.6, 0], [0, 4.4], [-5, 0]]) g.mark(-10.4 + a, -41.8 + b, 1, 1, M.black); g.rod(-10, -41.4, -10, -45, 1, M.black, { same: true, wear: 0 }); g.rod(-10, -41.4, -7.4, -40.4, 1, M.black, { same: true, wear: 0 }); g.disc(-20, -34.4, 2.4, M.brass, { ry: 1.1 }); g.disc(0, -34.6, 1.8, M.brass, { ry: 1 }); }
    if (b > 0.5) { g.rod(1, -36, 13, -36.6, 1.5, M.woodLight); g.face(-1, -38.6, 4, 4.2, M.steel); tin(g, 16, -34, 5, 6, M.yellow); g.rod(18, -40, 19, -46, 1, M.woodLight); g.rod(20, -40, 23, -45, 1, M.red); } if (b > 0.6) { g.mark(-22, -34, 8, 1, M.paper); g.mark(-21, -34, 4, 1, M.black, { tone: 1 }); }
  } else { g.box(20, -8, 15, 8, M.red, { top: 1, tone: -0.4 }); g.rod(-50, -1, -38, -1.4, 1.5, M.woodLight); g.face(-54, -3.6, 5, 4, M.steel); tin(g, 2, -34, 6, 7, M.cream); g.poly([[8, -34], [22, -33], [24, -12], [20, -4], [15, -14], [10, -20]], M.cream, { tone: -0.3, wear: 0 }); }
  if (o.lamp) { g.face(-3, -37, 7, 3, M.ironDark); g.rod(0, -36, -7, -50, 1.3, M.steel); g.rod(-7, -50, 3, -60, 1.3, M.steel); g.poly([[0, -62], [6, -62], [11, -55], [1, -53]], M.green, { bevel: true }); g.mark(2, -55, 8, 1.4, M.lamp, { emis: 120, tone: 1 }); }
  g.grime(4);
}, { states: ['wrecked'], ext: () => [-60, -68, 56, 3], mark: (o) => [o.x, o.y - 36], lamp: (o) => (o.lamp && o.state !== 'wrecked' ? [{ x: 6, y: -50, color: 'lamp', radius: 74, k: 1.2 }] : []) });

/** tool_wall: a board with tools on nails and the painted outline of each. missing: index of the one that is gone (its outline is bare); -1: none */
K('tool_wall', [74, 46], (g, o) => {
  const list = ['saw', 'hammer', 'square', 'spanner', 'coil', 'pliers', 'chisel', 'driver', 'tongs'], gone = o.missing ?? Math.floor(g.rnd(4) * 8), top = -(o.up ?? 88);
  g.face(-37, top, 74, 42, { ...M.woodDark, u: 8 }, { dir: 'h', tone: -0.7, wear: 0 }); g.face(-38, top - 2, 76, 3, M.wood); g.face(-38, top + 41, 76, 2, M.wood);
  let x = -30; list.forEach((k, i) => { const w = k === 'square' ? 9 : k === 'coil' ? 8 : 7, y = top + (i % 3 === 1 ? 7 : 4) + g.r(i, 0, 3); if (i === gone) { g.mark(x - 2, y + 1, 5, 14, M.paper, { tone: -0.5 }); g.mark(x - 1, y + 2, 3, 12, M.woodDark, { tone: -0.9 }); g.mark(x - 4, y, 9, 4, M.paper, { tone: -0.5 }); g.mark(x - 3, y + 1, 7, 2, M.woodDark, { tone: -0.9 }); } else tool(g, k, x, y); g.mark(x, y - 1, 1, 1, M.black); x += w + g.r(i + 20, 0, 1.6); });
  g.face(-32, top + 33, 30, 5, M.woodDark); for (let i = 0; i < 6; i++) tin(g, -31 + i * 4.8, top + 33, 3.8, 4 + (i * 7 % 3), [M.red, M.cream, M.blue, M.brass, M.green, M.yellow][i], false);
  g.face(6, top + 27, 12, 11, M.paperOld); g.mark(8, top + 29, 8, 1, M.black); g.mark(8, top + 32, 6, 1, M.redDark);
}, { ext: (o) => [-44, -(o.up ?? 88) - 8, 44, -(o.up ?? 88) + 50], cast: 0, mark: (o) => [o.x, o.y - (o.up ?? 88) + 22] });

/** toolbox: a steel box. state: 'shut' | 'open' (trays folded out) */
K('toolbox', [26, 16], (g, o) => {
  const m = g.pick(1, [M.red, M.blue, M.green]); g.foot(-12, 13);
  if (o.state === 'open') { g.poly([[-13, -10], [-21, -17], [-19, -20], [-10, -13]], m, { bevel: true }); g.poly([[13, -10], [21, -17], [19, -20], [10, -13]], m, { bevel: true, tone: -0.6 }); g.rod(-6, -11, -1, -19, 1.2, M.steel); g.rod(0, -10, 3, -17, 1.6, M.woodLight); g.rod(5, -10, 8, -15, 1, M.yellow); g.disc(0, -10.5, 11, M.soot, { ry: 2 }); g.box(-13, -10, 26, 10, m, { top: 0 }); } else { g.box(-13, -11, 26, 11, m, { top: 2, side: 2 }); g.path([[-7, -13], [-6, -17], [6, -17], [7, -13]], 1.4, M.steel); g.mark(-13, -8, 26, 1, m, { tone: -1.3 }); g.face(-2, -9, 4, 3, M.chrome); }
  g.mark(-9, -5, 8, 3, M.paperOld); g.grime(3);
}, { states: ['open'], ext: () => [-25, -26, 25, 3] });

/** drill_press: a pillar drill with its belt guard, table, feed wheel. state: 'on' | 'off' */
K('drill_press', [36, 66], (g, o) => {
  const m = g.pick(1, [M.green, M.grey, M.blue]); g.foot(-11, 16); g.box(-11, -4, 26, 4, M.iron, { top: 2 }); g.tube(-7, -58, 5, 55, M.steel, { sag: 0 });
  g.box(-5, -29, 20, 3, M.iron, { top: 2 }); g.face(-9, -31, 8, 7, M.iron); g.rod(-10, -28, -15, -26, 1.2, M.steel); g.ball(-15, -26, 1.2, M.black);
  g.pipe(-21, -60, 12, 11, M.ironDark, { tone: 0.5 }); g.box(-9, -55, 22, 13, m, { top: 1.5 }); g.face(-14, -66, 30, 8, m, { tone: 0.4 }); g.mark(-10, -63, 18, 1, m, { tone: -1.3 }); g.face(-6, -52, 7, 3, M.brass, { bevel: false }); g.mark(-5, -51, 5, 1, M.black, { tone: 1 });
  g.tube(7, -43, 4, 6, M.steel, { sag: 0 }); if (o.state !== 'on') g.rod(9, -37, 9, -31, 1.3, M.steel); for (const a of [-0.5, 1.6, 3.7]) { g.rod(13, -46, 13 + Math.cos(a) * 8, -46 + Math.sin(a) * 8, 1.2, M.steel); g.ball(13 + Math.cos(a) * 8, -46 + Math.sin(a) * 8, 1.3, M.red); }
  g.box(3, -33, 9, 3, M.woodLight, { top: 1 }); for (let i = 0; i < 7; i++) g.mark(-3 + i * 2.6, -5 + (i % 2), 2, 1, M.steel, { tone: 1 }); g.face(-4, -49, 3, 3, M.redOff); g.face(0, -49, 3, 3, M.greenOff); g.grime(5);
}, { states: ['on'], live: (o) => (o.state === 'on' ? [{ n: 2, at: (/** @type {number} */ t) => tick(t, 12) & 1, paint: (/** @type {Pad} */ g, /** @type {number} */ i) => { g.rod(9 + i * 0.9, -37, 9, -32, 1.3, M.chrome); g.mark(10 - i * 2, -33, 1, 1, M.chrome); } }] : []) });

/** grindstone: a wheel in a trough with a treadle. state: 'on' */
K('grindstone', [44, 40], (g, o) => {
  g.foot(-18, 20); for (const s of [0, 1]) { const t = s ? 0 : -1.2; g.rod(-13 + s * 2, -24, -18 + s * 2, 0, 2.6, M.wood, { tone: t }); g.rod(13 + s * 2, -24, 18 + s * 2, 0, 2.6, M.wood, { tone: t }); } if (o.state !== 'on') stoneWheel(g, 0.2); g.box(-20, -26, 40, 5, M.wood, { top: 2 }); g.rod(-15, -5, 14, -2, 2, M.woodDark); g.rod(0, -23, 9, -4, 1.1, M.iron); g.rod(16, -40, 16, -26, 1.2, M.iron); tin(g, 11, -40, 8, 6, M.galv, false); g.grime(4);
}, { states: ['on'], live: (o) => (o.state === 'on' ? [{ n: 4, at: (/** @type {number} */ t) => tick(t, 8) % 4, paint: (/** @type {Pad} */ g, /** @type {number} */ i) => { stoneWheel(g, (i / 4) * Math.PI); g.box(-20, -26, 40, 5, M.wood, { top: 0 }); } }] : []) });
function stoneWheel(/** @type {Pad} */ g, /** @type {number} */ a) { const m = by(M.sand, -0.5, 'cast'); g.disc(3, -27.4, 12.6, m, { tone: -1.5 }); g.disc(0, -27, 13, m, { tone: 0.2 }); g.disc(0, -27, 3, M.iron); g.poly([[-12, -32], [-9, -37], [-7, -35], [-9, -29]], m, { same: true, tone: -1.1 }); g.rod(0, -27, Math.cos(a) * 7, -27 + Math.sin(a) * 7, 1.6, M.iron); g.mark(Math.cos(a + 2) * 9, -27 + Math.sin(a + 2) * 9, 2, 1, M.sand, { tone: -2 }); g.mark(Math.cos(a + 4.4) * 8, -27 + Math.sin(a + 4.4) * 8, 2, 1, M.sand, { tone: 1 }); }

/** press: a screw or hydraulic press. state: 'up' | 'down' ; on 'running' it stamps */
K('press', [54, 74], (g, o) => {
  const m = g.pick(1, [M.green, M.navy, M.grey]), run = o.state === 'running'; g.foot(-26, 27); g.box(-26, -8, 52, 8, M.ironDark, { top: 2 }); for (const x of [-23, 17]) g.tube(x, -64, 6, 56, M.steel, { sag: 0 });
  g.box(-26, -74, 52, 14, m, { top: 2 }); g.bolts([[-23, -71], [22, -71], [-23, -63], [22, -63]]); g.box(-20, -20, 40, 12, m, { top: 2.5, tone: -0.4 }); g.tube(-12, -23, 24, 3, M.steel, { sag: 0.8 }); if (!run) ramHead(g, o.state === 'down' ? 1 : 0); dial(g, 0, -67, 5, o.state === 'down' ? 0.8 : 0.2);
  g.face(27, -40, 8, 14, M.grey); g.disc(31, -36, 1.8, M.greenLit, { emis: 70 }); g.disc(31, -30, 2, M.redLit, { emis: 40 }); g.path([[31, -40], [33, -52], [26, -60]], 1.3, M.rubber, { tone: 1 }); g.face(-20, -14, 40, 2, M.yellow); for (let i = 0; i < 7; i++) g.mark(-19 + i * 6, -14, 3, 2, M.black); g.run(10, -60, 9, M.soot); g.grime(5);
}, { states: ['down', 'running'], ext: () => [-32, -80, 40, 3], live: (o) => (o.state === 'running' ? [{ n: 3, at: (/** @type {number} */ t) => [0, 0, 0, 1, 2, 2, 1, 0, 0, 0][tick(t, 8) % 10], paint: (/** @type {Pad} */ g, /** @type {number} */ i) => ramHead(g, i / 2) }] : []) });
function ramHead(/** @type {Pad} */ g, /** @type {number} */ v) { const y = -46 + v * 14; g.tube(-5, -60, 10, y + 60, M.chrome, { sag: 0, tone: -1 }); g.box(-17, y, 34, 6, M.iron, { top: 1 }); g.tube(-9, y + 6, 18, 3, M.steel, { sag: 0.6 }); }

/** welder: two bottles on a barrow, hoses, a torch hung over the handle, a mask. state: 'lit': the torch burns blue */
K('welder', [34, 54], (g, o) => {
  g.foot(-13, 15); g.rod(-10, -3, -14, -50, 2, M.iron); g.rod(-14, -50, -19, -51, 2, M.iron); g.tube(-10, -46, 9, 43, M.grey, { sag: 0.6 }); g.ball(-5.5, -45, 4.5, M.grey); g.tube(0, -36, 11, 33, M.redDark, { sag: 0.8, tone: 0.7 }); g.ball(5.5, -36, 5.5, M.redDark, { ry: 4, tone: 0.7 }); g.tube(-7, -53, 3, 5, M.brass, { sag: 0 }); g.tube(4, -43, 3, 4, M.brass, { sag: 0 }); dial(g, -1, -51, 2.8, 0.5); dial(g, 11, -42, 2.6, 0.3); g.chain(sag(-11, -28, 12, -27, 2), 2.2, M.steel); g.box(-13, -4, 27, 3, M.iron, { top: 1 }); g.wheel(9, -5, 5, M.ironDark, { spokes: 5, w: 1.6 });
  g.path([[-4, -50], [3, -47], [10, -30], [17, -18], [12, -8], [18, -1], [25, -2]], 1.3, M.red); g.path([[6, -41], [14, -38], [13, -22], [20, -12], [16, -3], [24, -1]], 1.3, M.blue); if (o.state !== 'lit') { g.rod(-19, -48, -22, -34, 1.5, M.brass); g.rod(-22, -34, -20, -30, 1.1, M.copper); }
  g.poly([[-17, -28], [-9, -28], [-8, -20], [-11, -15], [-15, -15], [-18, -20]], M.ironDark, { bevel: true }); g.mark(-16, -25, 7, 3, M.glass, { tone: -1.5 }); g.grime(4);
}, { states: ['lit'], ext: () => [-30, -62, 32, 3], live: (o) => (o.state === 'lit' ? [{ n: 2, at: (/** @type {number} */ t) => tick(t, 10) & 1, paint: (/** @type {Pad} */ g, /** @type {number} */ i) => { g.rod(25, -2, 21, -9, 1.5, M.brass); g.rod(21, -9, 24 + i, -12, 1, M.blueLit, { emis: 126 }); } }] : []), lamp: (o) => (o.state === 'lit' ? [{ x: 24, y: -12, color: 'tab', radius: 46, k: 0.9 }] : []) });

// ==== what goods come in =======================================================================================================
/** barrel: staves and hoops. state: 'shut' | 'open' | 'lying' | 'broken'; holds: 'water' 'salt' 'fish' 'apples' 'oil' 'nothing'; n 1..3 stacks a small group */
K('barrel', [26, 33], (g, o) => {
  const one = (/** @type {number} */ x, /** @type {number} */ s, /** @type {any} */ st) => barrel(g, x, 0, st, o.holds ?? g.pick(s, ['water', 'salt', 'apples', 'nothing']), s);
  const n = o.n ?? 1; if (n > 2) { g.foot(-34, 34); barrel(g, -1, 3, 'back', '', 4); } if (n > 1) { g.foot(-27, 27); one(-14, 1, o.state ?? 'shut'); one(14, 2, n > 2 ? 'open' : 'shut'); } else { g.foot(-10, 11); one(0, 1, o.state ?? 'shut'); } g.grime(4);
}, { states: ['open', 'lying', 'broken'], ext: (o) => [-28 - (o.n ?? 1) * 10, -48, 32 + (o.n ?? 1) * 10, 3] });
function barrel(/** @type {Pad} */ g, /** @type {number} */ x, /** @type {number} */ up, /** @type {string} */ state, /** @type {string} */ holds, /** @type {number} */ s) {
  const m = g.pick(s + 50, [M.wood, M.woodDark, M.sepia, M.greywood]), hoop = g.chance(s + 60, 0.5) ? M.iron : M.rust;
  if (state === 'lying') { g.foot(x - 15, x + 15); g.tube(x - 16, -23, 32, 23, m, { dir: 'h', bulge: 0, sag: 0 }); g.pipe(x - 16, -23, 32, 23, m, { dir: 'h' }); for (const d of [-14, -7, 6, 13]) g.pipe(x + d, -23.4, 1.8, 23.8, hoop); g.disc(x + 16, -11.5, 4, m, { ry: 11.5, tone: -0.8 }); g.disc(x + 1, -21, 1.6, M.black, { ry: 1.1 }); return; }
  if (state === 'broken') {
    // it lies stove in: a black hole among snapped staves, what it held has run out of it, a hoop has sprung off and rolled
    g.foot(x - 15, x + 15); g.pipe(x - 16, -23, 32, 23, m, { dir: 'h', seed: s * 9 }); for (const d of [-14, -7, 13]) g.pipe(x + d, -23.4, 1.8, 23.8, hoop, { wear: g.wear * 0.5 });
    g.poly([[x - 3, -19], [x + 1, -23.6], [x + 5, -21], [x + 9, -23.6], [x + 11.6, -16], [x + 10, -5], [x + 6, -1], [x - 2, -2], [x - 4.6, -9]], M.black, { tone: 0.3 });
    for (const [a, b, c, d, t] of [[-4, -17, 2, -16, 0.6], [-5, -12, 4, -10.6, 0], [-4, -6, 0, -5, -0.6], [12, -19, 7, -18, 0.3], [12, -12, 8, -13, -0.4], [2, -22, 6, -29, 0.9], [8, -22, 13, -27, 0.4]]) g.rod(x + a, b, x + c, d, 2.6, m, { flat: true, tone: t });
    pile(g, x + 9, 0, 30, 9, holds); pile(g, x + 22, 0, 22, 4, holds); g.ring(x - 25, -10, 10, 1.6, hoop, { ry: 10 }); g.path([[x + 18, -1], [x + 27, -3.6], [x + 37, -1.6]], 2.8, m, { tone: 0.3 }); g.rod(x - 14, 0.4, x + 1, -1, 2.6, m, { flat: true, tone: -0.3 }); return;
  }
  const back = state === 'back', open = state === 'open', w = 20, h = 32, y = back ? -4 - h : -h;
  g.tube(x - w / 2, y, w, h, m, { bulge: 0.16, sag: 1.9, dir: 'v', lid: open ? M.soot : m, tone: back ? -1 : 0, seed: s * 9 });
  for (const [d, e] of [[1, 0.35], [7.5, 1.6], [h - 11, 1.6], [h - 4.4, 0.5]]) g.tube(x - w / 2 - e, y + d, w + e * 2, 2, hoop, { sag: 1.9, tone: back ? -1 : 0.3, wear: g.wear * 0.5 });
  if (open && !back) { if (holds === 'water' || holds === 'oil') { g.disc(x, y + 0.4, w / 2 - 1.6, holds === 'oil' ? M.oil : M.water, { ry: 1.3, flat: true, wear: 0 }); g.mark(x - 5, y, 4, 1, M.glass, { tone: 2 }); } else pile(g, x, y + 1.5, w - 3, 4, holds); }
  else if (!back) { g.disc(x + 2, y - 0.2, 1.4, M.woodDark, { ry: 0.8, tone: -1 }); if (g.chance(s + 70, 0.5)) g.text(x - 5, y + 13, g.pick(s + 71, ['SALT', 'RUM', 'OIL', 'X4']), M.black, { tone: 1.2, worn: 0.1 }); }
}
/** a little heap of something, its foot at y */
function pile(/** @type {Pad} */ g, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {string} */ holds) {
  if (holds === 'apples') { for (let i = 0; i < 9; i++) { const q = (i + 0.5) / 9 - 0.5; g.ball(x + q * (w - 3), y - h * (0.9 - 3 * q * q) * (i % 2 ? 1 : 0.5), 2.1, i % 4 === 1 ? M.green : M.red); } return; }
  if (holds === 'fish') { for (let i = 0; i < 6; i++) { const q = (i + 0.5) / 6 - 0.5; g.rod(x + q * w - 3, y - 1, x + q * w + 3, y - h * 0.8 + Math.abs(q) * 3, 2, i % 2 ? M.steel : M.chrome, { tone: -0.3 }); g.mark(x + q * w + 2, y - h * 0.7, 1, 1, M.black); } return; }
  const m = holds === 'salt' ? M.salt : holds === 'coal' ? M.coal : holds === 'water' || holds === 'nothing' ? null : holds === 'sand' ? M.sand : M.straw;
  if (m) g.poly(arc(x, y, w / 2, Math.PI, TAU, 10, h).concat([[x + w / 2, y + 0.6], [x - w / 2, y + 0.6]]), m, { n: [0, -0.5] });
}

/** oil_drum: 200 l. state: 'shut' | 'open' | 'dented' | 'tipped' (it lies and has run out) | 'fire' (a brazier); n 1..4 a group; paint */
K('oil_drum', [23, 32], (g, o) => {
  const n = o.n ?? 1, m0 = o.paint ? M[/** @type {'red'} */ (o.paint)] : null;
  const drum = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ s, /** @type {string} */ st) => {
    const m = m0 ?? g.pick(s + 40, [M.blue, M.red, M.green, M.yellow, M.rust, M.grey]), w = 21, h = 31;
    if (st === 'tipped') { g.poly([[x + 12, y - 1], [x + 40, y - 1.5], [x + 47, y + 1], [x + 20, y + 2]], M.oil, { n: [0, -0.9] }); g.mark(x + 24, y - 1, 8, 1, M.glass, { tone: 0.6 }); g.pipe(x - 18, y - 22, 32, 21, m); for (const d of [-18, -8, 3, 12.6]) g.pipe(x + d, y - 22.6, 1.5, 22.2, m, { tone: 0.6 }); g.disc(x + 14, y - 11.5, 3.6, m, { ry: 10.5, tone: -0.9 }); g.disc(x + 14.4, y - 5, 1, M.black); return; }
    const open = st === 'open' || st === 'fire'; g.tube(x - w / 2, y - h, w, h, m, { lid: open ? M.soot : by(m, -0.5), sag: 1.8, seed: s * 7 }); for (const d of [0, 9.5, 19.5, h - 3]) { if (d && d < 20) g.tube(x - w / 2, y - h + d + 1.4, w, 1.2, m, { sag: 1.8, tone: -1.1, wear: 0 }); g.tube(x - w / 2 - 0.6, y - h + d, w + 1.2, 1.4, m, { sag: 1.8, tone: 0.8 }); }
    if (open) g.ring(x, y - h, w / 2 + 0.4, 1, by(m, 1), { ry: 2.1 }); else { g.disc(x + 5, y - h, 1.5, M.steel, { ry: 0.9 }); g.disc(x - 5, y - h + 0.4, 1, M.steel, { ry: 0.6 }); }
    if (st === 'dented') { g.poly([[x + 2, y - 20], [x + 11, y - 23], [x + 11, y - 9], [x + 5, y - 11]], m, { same: true, tone: -1.5 }); g.poly([[x + 4, y - 10.5], [x + 10.5, y - 9], [x + 10, y - 7]], m, { same: true, tone: 1.4 }); }
    if (st === 'fire') for (let i = 0; i < 7; i++) g.disc(x - 7 + (i * 5) % 15, y - 8 - (i % 3) * 7, 1.1, M.hot, { emis: 100 });
    if (g.chance(s + 90, 0.5)) { g.mark(x - 6, y - 19, 9, 7, M.cream, { wear: 0.4 }); g.mark(x - 5, y - 17, 6, 1, M.black); g.mark(x - 5, y - 15, 4, 1, M.redDark); } else if (g.chance(s + 91, 0.6)) g.run(x - 3 + g.r(s, 0, 7), y - 29, g.r(s + 1, 9, 22));
  };
  if (n > 3) drum(0, -31, 4, 'shut'); if (n > 1) g.foot(-23, 24); else g.foot(-10, 12); if (n > 2) drum(25, 0, 3, 'shut'); if (n > 1) drum(n > 2 ? 0 : 12, 0, 2, 'dented'); drum(n > 2 ? -24 : n > 1 ? -12 : 0, 0, 1, o.state ?? 'shut'); g.grime(4);
}, { states: ['open', 'dented', 'tipped', 'fire'], ext: (o) => [-22 - (o.n ?? 1) * 9, (o.n ?? 1) > 3 ? -74 : -56, 50, 4], live: (o) => (o.state === 'fire' ? [fireKit(-9, -31, 18, 16)] : []), lamp: (o) => (o.state === 'fire' ? [{ x: 0, y: -38, color: 'fire', radius: 110, k: 1.3, flicker: 'flame' }] : []) });

/** one crate with its boards and battens, standing at x with its foot at y */
function crate(/** @type {Pad} */ g, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {number} */ s, /** @type {any} */ o = {}) {
  const m = o.m ?? g.pick(s + 11, [M.deal, M.wood, M.greywood, M.sepia]), open = o.state === 'open', bw = Math.max(4.4, h / Math.max(3, Math.round(h / 6)));
  if (open) { g.face(x - w / 2 + 1, y - h - 3, w - 2, 4, M.woodDark, { tone: -1 }); pile(g, x, y - h + 0.5, w - 3, 5, o.holds ?? 'straw'); g.rod(x + w * 0.2, y - h - 2, x + w * 0.3, y - h - 6, 1.2, M.straw); }
  g.box(x - w / 2, y - h, w, h, { ...m, u: bw }, { top: open ? 0 : 3, side: o.side ?? 0, dir: 'h', seed: s });
  for (const d of [0, w - 3.4]) { g.face(x - w / 2 + d, y - h, 3.4, h, { ...m, k: 'plain' }, { tone: 0.5 }); g.bolts([[x - w / 2 + d + 1, y - h + 2], [x - w / 2 + d + 1, y - 3]], M.steel); }
  const style = o.style ?? Math.floor(g.rnd(s + 13) * 3);
  if (style === 1 && w > 16) g.rod(x - w / 2 + 3.6, y - 1.4, x + w / 2 - 3.6, y - h + 1.4, 2.8, { ...m, k: 'plain' }, { flat: true, tone: 0.3 }); else if (style === 2) { g.face(x - w / 2, y - h, w, 3, { ...m, k: 'plain' }, { tone: 0.6 }); g.face(x - w / 2, y - 3.4, w, 3.4, { ...m, k: 'plain' }, { tone: 0.3 }); }
  if (o.text ?? (style !== 1 && w > 18)) { const t = String(o.text ?? g.pick(s + 14, ['TEA', 'NO 3', 'GLASS', 'L 21', 'NAILS', 'SOAP', 'TOOLS', String(100 + Math.floor(g.rnd(s + 15) * 899)), String(1000 + Math.floor(g.rnd(s + 16) * 8999))])), l = textW(t); if (l < w - (o.text === undefined ? 9 : 2)) g.text(x - l / 2, y - h * 0.58, t, M.black, { tone: 0.8, worn: 0.08 + g.wear * 0.12 }); }
}
/** crate: state 'shut' | 'open' | 'broken'; w, h in design px; holds: 'straw' 'salt' 'apples' 'fish'...; text */
K('crate', [32, 28], (g, o) => {
  const w = o.w2 ?? o.wide ?? 30, h = o.high ?? 25;
  if (o.state === 'broken') {
    // the frame still stands, its boards are stove in from the right; the lid hangs, what was in it runs out
    const m = g.pick(12, [M.deal, M.wood, M.greywood]), p = { ...m, k: 'plain' }, x0 = -w / 2; g.foot(x0, w * 0.55); g.face(x0 + 1, -h + 1, w - 3, h - 1, M.woodDark, { tone: -1.7, bevel: false }); pile(g, w * 0.14, -2, w * 0.7, h * 0.46, o.holds ?? 'straw');
    const n = 4, bh = (h - 3) / n; for (let i = 0; i < n; i++) { const l = w * [0.74, 0.44, 0.32, 0.56][i] + g.r(i, -2, 2), y = -h + 1 + i * bh; g.poly([[x0, y], [x0 + l, y], [x0 + l - 3, y + bh * 0.3], [x0 + l + 1.5, y + bh * 0.5], [x0 + l - 2, y + bh - 1.5], [x0, y + bh - 1.5]], m, { bevel: true, dir: 'h', tone: g.r(i + 5, -0.9, 0.5) }); }
    g.rod(w / 2 - 2, -1, w / 2 + 3, -h + 2, 3.2, p, { flat: true, tone: -0.2 }); g.face(x0, -h, 3.4, h, p, { tone: 0.5 }); g.bolts([[x0 + 1, -h + 2], [x0 + 1, -3]], M.steel); g.face(x0, -3.4, w - 1, 3.4, p, { tone: 0.2 }); g.poly([[x0 - 1, -h - 2.6], [w * 0.12, -h - 1.2], [w * 0.2, -h + 0.6], [w * 0.1, -h + 1.4], [x0 - 1, -h + 0.4]], p, { bevel: true, tone: 0.9 });
    pile(g, w * 0.56, 0, w * 0.6, 4, o.holds ?? 'straw'); g.rod(w * 0.34, -1.4, w * 0.9, -2.4, 3, m, { flat: true, tone: -0.2 }); g.poly([[w * 0.66, -2], [w * 0.74, -2], [w * 0.9, -h * 0.52], [w * 0.84, -h * 0.5], [w * 0.8, -h * 0.58]], m, { bevel: true, tone: 0.3 }); g.rod(w * 0.5, -3, w * 0.52, -8, 1, M.steel); return;
  }
  g.foot(-w / 2, w / 2); crate(g, 0, 0, w, h, 1, o); if (o.state === 'open') { g.rod(w / 2 + 2, 0, w / 2 + 9, -h * 0.94, 2, M.deal, { tone: -0.6 }); g.poly([[w / 2 + 3, 0], [w / 2 + 6, 0], [w / 2 + 12, -h * 0.95], [w / 2 + 9, -h * 0.95]], M.deal, { bevel: true }); } g.grime(3);
}, { states: ['open', 'broken'], ext: (o) => { const w = (o.w2 ?? o.wide ?? 30), h = o.high ?? 25; return [-w, -h - 12, w + 8, 3]; } });

/** crate_stack: five or six crates as men leave them: sizes mixed, one askew, a rope, a lamp or a cap left on top. lamp: true lights it */
K('crate_stack', [84, 78], (g, o) => {
  g.foot(-41, 42); crate(g, -25, 0, 31, 27, 1, { style: 2 }); crate(g, 24, 0, 36, 22, 3, { style: 0 }); crate(g, 2, 0, 20, 16, 2, { style: 1 }); crate(g, -27, -30, 24, 20, 4, { style: 1 }); crate(g, 15, -25, 27, 24, 5, { style: 2, state: o.state === 'open' ? 'open' : 'shut' });
  if (!g.chance(6, 0.4)) crate(g, -24, -53, 17, 14, 6, { style: 0 });
  g.path([[2, -49], [2, -36], [3, -25]], 1.2, M.rope); g.path([[27, -49], [28, -40], [27, -25]], 1.2, M.rope);
  const y = -52; if (o.lamp !== undefined) { g.tube(9, y - 3, 7, 3, M.iron, { lid: M.iron }); g.rod(12.5, y - 11, 12.5, y - 3, 4, o.lamp ? M.lamp : M.glass, { emis: o.lamp ? 120 : 0 }); g.tube(9.5, y - 13, 6, 2, M.iron); g.path(arc(12.5, y - 12, 4, Math.PI, TAU, 6), 0.9, M.iron); } else { g.disc(13, y, 6, M.tarp, { ry: 1.8 }); g.ball(12, y - 2, 4, M.tarp, { ry: 3 }); }
  g.poly([[38, -22], [43, -21], [44, -7], [40, -9]], M.canvas, { tone: -0.3 }); g.grime(4);
}, { states: ['open'], ext: () => [-50, -82, 52, 3], lamp: (o) => (o.lamp ? [{ x: 12, y: -60, color: 'lamp', radius: 90, k: 1.1 }] : []) });

/** pallet: load 'none' | 'sacks' | 'boxes' | 'bricks' | 'leaning' (three empty ones against a wall) */
K('pallet', [46, 40], (g, o) => {
  const load = o.load ?? g.pick(1, ['sacks', 'boxes', 'bricks', 'none']), one = (/** @type {number} */ y, m = M.deal) => { g.box(-22, y - 5, 44, 1.6, m, { top: 2.4 }); for (const x of [-22, -3, 16]) g.face(x, y - 3.4, 6, 2.4, m, { tone: -0.8 }); g.face(-22, y - 1.2, 44, 1.2, m, { tone: -0.3 }); };
  g.foot(-22, 23); if (load === 'leaning') { for (const d of [6, 2, -3]) { const x = -12 + d; for (let i = 0; i < 6; i++) g.rod(x + i * 0.8 + i * 4.6, 0, x + i * 4.6 + 6, -40, 3.4, i % 3 === 1 ? M.greywood : M.deal, { flat: true, tone: d > 0 ? -1 : 0 }); g.rod(x, -5, x + 26, -5, 2, M.deal, { tone: -1 }); g.rod(x + 5, -34, x + 31, -34, 2, M.deal, { tone: -1 }); } return; }
  one(0); if (load === 'none') { one(-6, M.greywood); return; }
  if (load === 'sacks') { for (let r = 0; r < 4; r++) for (let i = 0; i < 3 - (r > 2 ? 1 : 0); i++) sackLying(g, -14 + i * 14.4 + (r & 1) * 3 - 1.5 + (r > 2 ? 5 : 0), -7 - r * 6.6, 15, 7.4, r * 3 + i); } else if (load === 'boxes') { for (const [x, y, w, h] of [[-13, -7, 17, 14], [6, -7, 19, 14], [-14, -21, 15, 12], [4, -21, 20, 12], [-6, -33, 18, 10]]) { g.box(x - w / 2, y - h, w, h, M.sack, { top: 1.5, tone: -0.2 }); g.mark(x - 1, y - h, 2.4, h, M.brass, { tone: -0.9 }); g.mark(x - w / 2 + 2, y - h + 3, 4, 2, M.redDark); } } else { const b = { ...M.brick, k: 'cast' }; for (let r = 0; r < 8; r++) for (let x = -20 - (r & 1) * 3.4, i = 0; x < 20; x += 6.8, i++) { const a = Math.max(-20, x), e = Math.min(20, x + 6.3); if (e - a < 1.5 || (r === 6 && i > 3) || (r === 7 && (i < 1 || i > 2))) continue; g.box(a, -8.6 - (r + 1) * 3.9 + 3.9, e - a, 3.5, b, { top: r > 5 || (r === 5 && i > 3) ? 1.2 : 0, tone: h2(i, r, g.seed) * 1.7 - 0.9, bevel: false }); } g.box(25, -3.6, 7, 3.6, b, { top: 1.2 }); }
  g.grime(3);
}, { mark: (o) => [o.x, o.y - 20] });
function sackLying(/** @type {Pad} */ g, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {number} */ s, m = M.sack) { g.poly([[x - w / 2, y - h * 0.3], [x - w * 0.44, y - h * 0.8], [x - w * 0.2, y - h], [x + w * 0.24, y - h * 0.94], [x + w * 0.46, y - h * 0.74], [x + w / 2, y - h * 0.25], [x + w * 0.42, y], [x - w * 0.42, y]], m, { tone: (h1(s + 3) - 0.5) * 0.9, seed: s }); g.mark(x - w * 0.34, y - h * 0.9, w * 0.55, 1.4, m, { tone: 1 }); g.mark(x - w * 0.4, y - 1.4, w * 0.8, 1.4, m, { tone: -1.2 }); g.mark(x + w * 0.44, y - h * 0.7, 1, h * 0.5, m, { tone: -1.4 }); }

/** sacks: a heap against a wall, one split and running out. holds: 'grain' | 'coal' | 'salt'; n 3..9; state 'split' */
K('sacks', [56, 34], (g, o) => {
  const n = o.n ?? 7, m = o.holds === 'coal' ? M.sackDark : g.pick(1, [M.sack, M.sackDark, M.canvas]); g.foot(-26, 27);
  const at = [[-17, 0], [1, 0], [18, 0], [-9, -8], [9, -8.4], [-1, -16], [-20, -8]]; at.slice(0, n).forEach(([x, y], i) => sackLying(g, x + g.r(i, -1, 1), y, 19, 9.4, i + 3, m));
  if (n > 5) { const x = 30; g.poly([[x - 7, 0], [x - 8, -14], [x - 4, -19], [x - 2, -23], [x + 2, -23], [x + 4, -19], [x + 8, -12], [x + 7, 0]], m, { bevel: true }); g.mark(x - 3.5, -19.6, 7, 1.4, M.ropeDark); g.mark(x + 2, -14, 1.2, 12, m, { tone: -1 }); g.mark(x - 5, -14, 1.2, 9, m, { tone: 0.9 }); if (m !== M.sackDark) g.text(x - 6, -12, g.pick(8, ['RYE', 'B 4', 'NO 1']), M.redDark); }
  if (o.state === 'split') { const c = o.holds === 'coal' ? 'coal' : o.holds === 'salt' ? 'salt' : 'sand'; pile(g, -26, 0, 22, 6, c); g.poly([[-20, -5], [-15, -7], [-17, -2], [-24, 0]], c === 'coal' ? M.coal : c === 'salt' ? M.salt : M.sand); } g.grime(3);
}, { states: ['split'], ext: () => [-42, -34, 44, 3] });

/** jerry_cans: fuel cans; n 1..4; one without its cap */
K('jerry_cans', [34, 18], (g, o) => {
  const n = o.n ?? 3; g.foot(-n * 6, n * 6); for (let i = 0; i < n; i++) { const x = -n * 6 + i * 12 + g.r(i, 0, 1.6), m = [M.red, M.green, M.sage, M.yellow][(i + Math.floor(g.rnd(2) * 4)) % 4]; g.box(x, -15, 10.4, 15, m, { top: 1.4 }); g.rod(x + 1.4, -2, x + 8, -13, 1, m, { same: true, tone: -1 }); g.rod(x + 8, -2, x + 1.4, -13, 1, m, { same: true, tone: 0.9 }); g.face(x + 2, -18, 6, 1.2, m); g.face(x + 2, -17, 1, 2, m); g.face(x + 7, -17, 1, 2, m); g.face(x - 0.6, -17.4, 2.6, 2.4, i === 1 ? M.black : M.brass); } if (n > 1) g.disc(n * 6 + 3, -0.6, 1.6, M.brass, { ry: 0.9 }); g.grime(3);
});

/** paint_tins: tins, a brush, drips of what they painted last. color: a material name ('red', 'green', 'white' ...) */
K('paint_tins', [36, 20], (g, o) => {
  const c = M[/** @type {'red'} */ (o.color ?? 'red')] ?? M.red, t = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {Mat} */ m, open = false) => { g.tube(x - w / 2, y - h, w, h, M.galv, { lid: open ? by(m, 0.8) : M.galv, sag: 1 }); g.tube(x - w / 2, y - h * 0.78, w, h * 0.56, m, { sag: 1 }); if (open) { g.mark(x - w * 0.3, y - h + 1, 1.4, h * 0.7, m, { tone: 0.6 }); g.mark(x - w * 0.1, y - h + 1, 1, h * 0.4, m, { tone: 0.6 }); } g.path(arc(x, y - h, w / 2, 0.2, Math.PI - 0.2, 6, h * 0.5), 0.7, M.steel); };
  g.foot(-16, 17); g.poly([[-13, 0], [-15, -1], [4, -1.4], [9, 0], [6, 1.4], [-8, 1.6]], c, { n: [0, -0.9] }); t(7, -11, 10, 9, M.cream); t(6, 0, 12, 11, M.grey); t(-7, 0, 12, 11, c, true); t(17, 0, 8, 7, M.green); g.rod(-4, -12, 2, -19, 1.6, M.woodLight); g.rod(-15, -11.4, -3, -11.8, 1.2, M.woodLight); g.face(-1, -3, 0, 0, c);
});

/** hand_truck: a sack trolley, loaded or not. load: 'crate' | 'sacks' | 'none' */
K('hand_truck', [30, 50], (g, o) => {
  const m = g.pick(1, [M.red, M.blue, M.iron]); g.foot(-9, 12); g.rod(-7, -3, -13, -48, 2, m, { tone: -0.8 }); g.rod(-4, -3, -10, -48, 2, m); for (const y of [-14, -26, -38]) g.rod(-8 - (-y - 3) * 0.13, y, -5 - (-y - 3) * 0.13 + 2, y, 1.4, m); g.rod(-13, -48, -18, -46, 2, M.rubber); g.rod(-6, -1.4, 12, -1.4, 1.8, M.steel);
  const l = o.load ?? 'crate'; if (l === 'crate') { crate(g, 7, -2.4, 21, 18, 2, {}); crate(g, 4, -23, 18, 14, 3, {}); } else if (l === 'sacks') for (let i = 0; i < 3; i++) sackLying(g, 6 - i, -2.6 - i * 8, 18, 9, i); g.disc(-8, -5, 5, M.rubber); g.disc(-8, -5, 2, M.steel); g.grime(3);
});

/** coal_heap: coal (or 'ore', 'snow', 'sand', 'ash') with a shovel in it. load */
K('coal_heap', [72, 30], (g, o) => {
  const m = o.load === 'snow' ? M.snow : o.load === 'sand' ? M.sand : o.load === 'ash' ? M.ash : o.load === 'ore' ? M.rustDark : M.coal, lump = m === M.coal || m === M.rustDark, top = (/** @type {number} */ q) => 27 * (0.8 * Math.sin(Math.PI * Math.pow(q, 0.82)) ** 1.1 + 0.34 * Math.exp(-(((q - 0.74) / 0.1) ** 2)) * (0.5 + 0.5 * g.rnd(3))), pts = [[-36, 0]]; for (let i = 1; i < 18; i++) { const q = i / 18; pts.push([-36 + 72 * q, -top(q) * (lump ? 0.86 + 0.2 * g.rnd(i) : 1)]); } pts.push([36, 0]);
  g.foot(-36, 36); if (lump) for (let i = 0; i < 24; i++) { const q = 0.04 + (i / 24) * 0.92 + g.r(i + 130, -0.01, 0.01); g.ball(-36 + 72 * q, -top(q) * 0.94, g.r(i + 110, 1.3, 3.2), m, { tone: g.r(i + 150, -0.6, 0.5) }); } g.poly(pts, m, { n: [-0.2, -0.5] }); if (lump) for (let i = 0; i < 30; i++) { const q = g.r(i + 30, 0.06, 0.94); g.ball(-36 + 72 * q, -top(q) * g.rnd(i + 60) * 0.92 - 1, g.r(i + 90, 1.2, 3.4), m, { tone: g.r(i, -0.5, 0.7) }); } else for (let i = 0; i < 7; i++) { const q = g.r(i + 30, 0.15, 0.8), y = -top(q) * g.r(i + 60, 0.3, 0.8); g.rod(-36 + 72 * q, y, -36 + 72 * q + g.r(i + 90, 5, 12), y + 2.4, 1, m, { same: true, tone: i & 1 ? 0.8 : -0.8 }); }
  for (let i = 0; i < 9; i++) if (lump) g.ball(g.r(i + 7, -46, 46), -0.8, g.r(i + 3, 0.8, 1.6), m); if (o.shovel !== false) { g.rod(9, -18, 27, -50, 1.8, M.woodLight); g.rod(24, -51, 30, -48, 1.6, M.woodLight); g.poly([[4, -18], [11, -22], [14, -17], [9, -9], [4, -11]], M.steel); g.poly([[2, -12], [14, -14], [16, -6], [0, -5]], m); }
}, { ext: () => [-50, -58, 50, 3], cast: [60, 20, 18] });

/** ice_blocks: sawn ice in sawdust, a saw and tongs. n 1..6; state 'melting' (a puddle, rounded) */
K('ice_blocks', [64, 42], (g, o) => {
  const n = o.n ?? 5, melt = o.state === 'melting', b = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {number} */ s) => { g.box(x, y - h, w, h, M.ice, { top: 3, side: 3, tone: (g.rnd(s) - 0.5) * 0.8 - 0.3, wear: 0 }); g.mark(x + 2, y - h + 2, 1, h * 0.5, M.ice, { tone: 1 }); g.rod(x + w * 0.4, y - h * 0.8, x + w * 0.62, y - h * 0.2, 1, M.glass, { same: true }); if (melt) { g.cut(x, y - h, 1.4, 1.4); g.cut(x + w - 1.2, y - h, 1.4, 1.4); } };
  if (melt) { g.poly([[-38, 0], [-20, -2], [30, -2], [42, 0], [26, 2], [-24, 2]], M.water, { n: [0, -0.9] }); g.mark(-10, 0, 16, 1, M.glass, { tone: 2 }); } else { g.poly([[-38, 0], [-30, -4], [32, -4], [40, 0]], M.straw, { n: [0, -0.6], tone: -0.6 }); } g.foot(-32, 32);
  const at = [[-30, 0, 25, 17], [-1, 0, 27, 17], [-20, -18, 26, 16], [10, -18, 20, 14], [-8, -35, 20, 12], [30, 0, 12, 12]]; at.slice(0, n).forEach((q, i) => b(q[0], q[1], q[2], q[3], i + 2)); if (!melt) for (let i = 0; i < 9; i++) g.mark(-30 + i * 7, -2 - (i % 3), 5, 1, M.straw); g.path([[-36, 0], [-34, -16], [-38, -24]], 1.4, M.iron); g.path([[-32, 0], [-34, -16], [-30, -24]], 1.4, M.iron);
}, { states: ['melting'], ext: () => [-48, -56, 50, 4] });

// ==== lifting and power ==========================================================================================================
/** the hook of a hoist under x, y */
function hook(/** @type {Pad} */ g, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ r, m = M.steel) { g.box(x - r * 0.8, y, r * 1.6, r * 1.5, M.yellow, { top: 0, tone: -0.3 }); g.ball(x, y + r * 1.9, r * 0.5, m); g.path(arc(x + 0.3, y + r * 3.2, r * 0.95, -Math.PI * 0.5, Math.PI * 0.95, 8), Math.max(1.4, r * 0.55), m); g.mark(x - r * 0.9, y + r * 2.6, 1, 1.4, M.brass); }
/** chain_hoist: a trolley on a beam with a chain and hook that sways. span (beam), drop (how far the hook hangs), up (the beam over the floor); load: 'crate' | 'sack' | 'engine'; state 'still' */
K('chain_hoist', [110, 130], (g, o) => {
  const L = o.span ?? 110, up = -(o.up ?? 128); g.face(-L / 2, up, L, 2.4, M.iron, { tone: 0.8 }); g.face(-L / 2, up + 2.4, L, 5, M.ironDark, { tone: 0.6 }); g.face(-L / 2, up + 7.4, L, 2.4, M.iron, { tone: 0.2 }); g.bolts([[-L / 2 + 5, up + 4], [-L / 2 + 30, up + 4], [L / 2 - 8, up + 4]]); g.text(-L / 2 + 10, up + 3, 'SWL 2T', M.paper, { tone: -1.4 });
  for (const x of [-6, 6]) g.disc(x, up + 7, 3, M.steel); g.box(-9, up + 10, 18, 11, M.yellow, { top: 0 }); g.mark(-6, up + 13, 8, 2, M.black); g.disc(4, up + 17, 3, M.ironDark);
  const hand = [[12, up + 18], [13, up + 46], [14, Math.min(-22, up + 80)], [17, Math.min(-20, up + 82)], [17, up + 46], [14, up + 18]]; g.chain(hand, 1.8, M.steel, { tone: -0.9 });
  if (o.state === 'still') hangLoad(g, o, 0);
}, { states: ['still'], ext: (o) => [-(o.span ?? 110) / 2 - 2, -(o.up ?? 128) - 3, (o.span ?? 110) / 2 + 2, 2], cast: 0, mark: (o) => [o.x, o.y - (o.up ?? 128) + (o.drop ?? 60)], live: (o) => (o.state === 'still' ? [] : [{ n: 5, at: (/** @type {number} */ t) => [2, 2, 3, 4, 4, 4, 3, 2, 1, 0, 0, 1][tick(t, 4.5) % 12], paint: (/** @type {Pad} */ g, /** @type {number} */ i) => hangLoad(g, o, (i - 2) * 0.022) }]) });
function hangLoad(/** @type {Pad} */ g, /** @type {any} */ o, /** @type {number} */ a) {
  const up = -(o.up ?? 128) + 21, d = o.drop ?? 60, x = Math.sin(a) * d, y = up + d; for (const s of [-2, 2]) g.chain([[s, up], [x + s, y]], 2, M.steel, { tone: -0.3 }); hook(g, x, y, 4); if (!o.load) return;
  const ly = y + 16; if (o.load === 'crate') { g.rod(x, ly, x - 13, ly + 12, 1, M.rope); g.rod(x, ly, x + 13, ly + 12, 1, M.rope); crate(g, x, ly + 34, 28, 22, 3, { style: 2 }); g.face(x - 9, ly + 12, 1.4, 22, M.rope); g.face(x + 8, ly + 12, 1.4, 22, M.rope); } else if (o.load === 'sack') { g.poly([[x - 2, ly], [x + 2, ly], [x + 10, ly + 12], [x + 9, ly + 24], [x - 9, ly + 24], [x - 10, ly + 12]], M.canvas, { bevel: true }); g.mark(x - 3, ly + 3, 6, 1.4, M.ropeDark); } else { g.chain([[x, ly], [x - 9, ly + 9]], 2, M.steel); g.chain([[x, ly], [x + 9, ly + 9]], 2, M.steel); g.box(x - 15, ly + 9, 30, 14, M.green, { top: 2 }); g.face(x - 12, ly + 4, 22, 6, M.ironLight); for (let i = 0; i < 4; i++) g.disc(x - 10 + i * 6.4, ly + 15, 2, M.soot); g.disc(x + 15, ly + 17, 6, M.iron); g.run(x - 4, ly + 20, 6, M.soot); }
}

/** hook_rail: a rail with hooks and what hangs there. items: 'coat' 'lantern' 'rope' 'hat' 'apron' 'keys' 'chain' 'none'; up */
K('hook_rail', [66, 44], (g, o) => {
  const up = -(o.up ?? 66), its = o.items ?? ['coat', 'none', 'rope', 'lantern', 'hat', 'keys']; g.box(-33, up, 66, 5, g.pick(1, [M.woodDark, M.wood, M.sepia]), { top: 1 }); const n = its.length;
  its.forEach((/** @type {string} */ k, /** @type {number} */ i) => { const x = -27 + (i * 56) / Math.max(1, n - 1) + g.r(i, -2, 2), y = up + 6; g.rod(x, up + 3, x, y, 1.4, M.steel); g.rod(x, y, x + 2, y - 1, 1.2, M.steel);
    if (k === 'coat') { const m = g.pick(i + 4, [M.tarp, M.navy, M.canvas, M.leather]); g.poly([[x - 2, y], [x + 2, y], [x + 7, y + 5], [x + 8, y + 36], [x - 7, y + 37], [x - 7, y + 5]], m, { bevel: true }); g.rod(x - 6, y + 6, x - 8, y + 26, 3.4, m, { tone: -0.5 }); g.rod(x + 1, y + 8, x + 1, y + 34, 1, m, { same: true, tone: -1.4 }); } else if (k === 'apron') { g.poly([[x - 2, y], [x + 2, y], [x + 7, y + 11], [x + 6, y + 30], [x - 7, y + 30], [x - 6, y + 11]], M.leather, { bevel: true, tone: 0.6 }); g.mark(x - 3, y + 15, 5, 5, M.leather, { tone: -0.9 }); } else if (k === 'hat') { g.ball(x + 1, y + 4, 4.4, M.yellow, { ry: 3.4 }); g.face(x - 5, y + 6, 12, 1.5, M.yellow); } else if (k === 'rope') { g.ring(x, y + 9, 6.4, 2.4, M.rope, { ry: 9 }); g.ring(x + 1, y + 10, 4.6, 1.4, M.ropeDark, { ry: 7 }); g.face(x - 2, y + 4, 4, 3, M.rope, { tone: 0.5 }); } else if (k === 'lantern') { lantern(g, x, y + 16, o.lamp); } else if (k === 'keys') { g.ring(x, y + 2.4, 2.4, 0.9, M.steel); g.rod(x - 1, y + 4, x - 2, y + 9, 1.1, M.brass); g.rod(x + 1, y + 4, x + 1.6, y + 10, 1.1, M.steel); } else if (k === 'chain') g.chain(sag(x - 5, y, x + 5, y, 16), 2.4, M.steel); });
}, { ext: (o) => [-44, -(o.up ?? 66) - 4, 44, -(o.up ?? 66) + 48], cast: 0, mark: (o) => [o.x, o.y - (o.up ?? 66) + 16] });
function lantern(/** @type {Pad} */ g, /** @type {number} */ x, /** @type {number} */ y, lit = false) { g.path(arc(x, y - 9, 4.4, Math.PI, TAU, 6, 7), 0.9, M.steel); g.tube(x - 3, y - 12, 6, 3, M.ironLight, { sag: 0.4 }); g.tube(x - 3, y - 9, 6, 7, lit ? M.lamp : M.glass, { sag: 0.4, emis: lit ? 118 : 0, wear: 0 }); g.rod(x - 4, y - 10, x - 4, y - 1, 0.9, M.iron); g.rod(x + 4, y - 10, x + 4, y - 1, 0.9, M.iron); g.tube(x - 4, y - 2, 8, 3.6, M.redDark, { sag: 0.5, tone: 0.8 }); }

/** winch: a hand winch on a frame, its rope paid out. state: 'turning' | 'snapped' */
K('winch', [56, 34], (g, o) => {
  const m = g.pick(1, [M.iron, M.green, M.red]); g.foot(-22, 23); g.box(-22, -4, 44, 4, M.woodDark, { top: 2 }); for (const x of [-17, 13]) g.poly([[x, -4], [x + 5, -4], [x + 4, -24], [x + 1, -24]], m, { bevel: true });
  g.pipe(-13, -25, 27, 13, M.ropeDark, { tone: 0.3 }); for (let i = 0; i < 12; i++) g.pipe(-13 + i * 2.2, -25, 1, 13, M.rope, { tone: -0.2 }); g.disc(-13.5, -18.5, 2.4, m, { ry: 9 }); g.disc(14, -18.5, 2.4, m, { ry: 9, tone: -0.5 }); if (o.state !== 'turning') crank(g, 0.9);
  if (o.state === 'snapped') { g.path([[-6, -12], [-10, -5], [-20, -3], [-30, -1]], 1.4, M.rope); g.rod(-30, -1, -33, -3, 1, M.rope); g.rod(-30, -1, -33, 0, 1, M.rope); } else g.path([[-8, -13], [-28, -4], [-34, -1]], 1.4, M.rope); g.grime(4);
}, { states: ['turning', 'snapped'], ext: () => [-38, -40, 36, 3], live: (o) => (o.state === 'turning' ? [{ n: 8, at: (/** @type {number} */ t) => tick(t, 7) % 8, paint: (/** @type {Pad} */ g, /** @type {number} */ i) => crank(g, (i / 8) * TAU) }] : []) });
function crank(/** @type {Pad} */ g, /** @type {number} */ a) { g.wheel(18, -20, 8, M.ironLight, { spokes: 5, a, w: 1.6 }); g.rod(20, -20, 20 + Math.cos(a) * 9, -20 + Math.sin(a) * 9, 1.8, M.steel); g.rod(20 + Math.cos(a) * 9, -20 + Math.sin(a) * 9, 27 + Math.cos(a) * 9, -20 + Math.sin(a) * 9, 2.2, M.wood); }

/** cable_drum: a wooden reel of cable. state: 'lying' (used as a table) | 'empty' */
K('cable_drum', [50, 48], (g, o) => {
  const m = g.pick(1, [M.deal, M.greywood, M.wood]); if (o.state === 'lying') { g.foot(-22, 23); g.tube(-22, -4, 44, 4, m, { sag: 2, dir: 'h' }); g.tube(-12, -21, 24, 17, M.rubber, { sag: 1.5 }); for (let i = 0; i < 6; i++) g.tube(-12, -21 + i * 2.8, 24, 1, M.rubber, { sag: 1.5, tone: 1.4 }); g.tube(-23, -25, 46, 4, m, { sag: 3, lid: { ...m, u: 6 }, dir: 'h' }); g.disc(0, -25, 3, M.black, { ry: 1 }); tin(g, 8, -25, 6, 7, M.cream); return; }
  g.foot(-10, 15); g.disc(7, -23, 23, m, { tone: -1.2 }); if (o.state !== 'empty') { g.pipe(-1, -38, 9, 31, M.rubber); for (let i = 0; i < 4; i++) g.pipe(i * 2.2 - 1, -38, 1, 31, M.rubber, { tone: 1.3 }); } g.disc(-3, -23, 23, { ...m, u: 7 }, { tone: 0.3, dir: 'v' }); g.ring(-3, -23, 23, 2, m, { tone: 0.3 }); g.ring(-3, -23, 11, 1, m, { tone: -1.2 }); g.disc(-3, -23, 4, M.iron); g.disc(-3, -23, 1.8, M.black, { same: true }); g.bolts([[-3, -35], [8, -23], [-3, -12], [-15, -23]], M.steel); g.text(-13, -38, 'CABLE', M.redDark, { worn: 0.15 }); if (o.state !== 'empty') g.path([[10, -8], [22, -3], [30, -1], [36, -1]], 1.7, M.rubber, { tone: 0.9 }); g.grime(4);
}, { states: ['lying', 'empty'], ext: () => [-30, -50, 40, 3] });

/** generator: a diesel set on skids. state: 'on' (it shakes, its lamps burn) | 'off' | 'dead' (burnt, its door off) */
K('generator', [84, 52], (g, o) => {
  const m = o.state === 'dead' ? M.rustDark : g.pick(1, [M.yellow, M.orange, M.green, M.blue]); g.foot(-40, 41); g.face(-40, -4, 80, 4, M.ironDark, { tone: 0.5 }); for (const x of [-34, 26]) g.face(x, -3, 8, 3, M.ironDark);
  g.box(-38, -44, 76, 40, m, { top: 3, side: 4 }); g.face(-35, -39, 20, 32, m, { tone: -0.3 }); for (let i = 0; i < 9; i++) g.mark(-33, -36 + i * 3, 16, 1.5, M.black, { tone: 0.6 }); if (o.state === 'dead') { g.face(-10, -39, 20, 32, M.soot); g.face(-8, -24, 15, 15, M.rustDark); g.pipe(-7, -30, 13, 5, M.ironDark); g.poly([[10, -39], [16, -42], [18, -9], [10, -7]], m, { bevel: true, tone: 0.5 }); g.mark(-14, -44, 26, 9, M.soot, { clip: (/** @type {number} */ x, /** @type {number} */ y) => noise(x / 4, y / 3, 6) > 0.4 }); } else { g.face(-11, -39, 21, 32, m, { tone: 0.2 }); g.face(7, -25, 2, 5, M.steel); g.face(-10, -36, 13, 7, M.yellow, { tone: 0.3 }); g.mark(-9, -34, 11, 1, M.black); g.mark(-9, -32, 7, 1, M.black); }
  g.face(14, -39, 21, 19, M.steelDark); dial(g, 19, -34, 3.4, o.state === 'on' ? 0.55 : 0.02); dial(g, 28, -34, 3.4, o.state === 'on' ? 0.5 : 0.02); g.disc(19, -25, 1.6, M.greenOff); g.disc(24, -25, 1.6, M.redOff); g.disc(30, -25, 2.2, M.red); g.face(16, -16, 7, 7, M.black); g.face(25, -16, 7, 7, M.black); g.path([[20, -12], [22, -5], [34, -1], [44, -1]], 2, M.rubber, { tone: 1 });
  g.tube(-31, -56, 4, 13, M.rustDark, { sag: 0.4, lid: M.black }); g.ball(-2, -47.6, 3, M.iron, { ry: 1.4 }); g.path([[-16, -47], [-14, -50], [10, -50], [12, -47]], 1.6, M.ironLight); g.run(-20, -42, 14); g.grime(6);
}, { states: ['on', 'dead'], ext: () => [-48, -72, 52, 3], live: (o) => (o.state === 'on' ? [{ n: 4, at: (/** @type {number} */ t) => tick(t, 7) % 4, paint: (/** @type {Pad} */ g, /** @type {number} */ i) => { g.disc(19, -25, 1.6, M.greenLit, { emis: 110 }); g.poly([[-32, -56], [-26, -57 - (i & 1)], [-27, -58 - (i & 1)], [-33, -57]], M.iron, { tone: 0.5 }); const y = -60 - i * 3; g.ball(-28 + i, y, 1.6 + i * 0.5, M.ironDark, { ry: 1.2 + i * 0.3 }); } }] : []), lamp: (o) => (o.state === 'on' ? [{ x: 22, y: -30, color: 'crt', radius: 30, k: 0.5 }] : []) });

/** switchgear: grey cabinets with meters, lamps, handles. n 1..4; state: 'on' | 'off' | 'open' (one door stands open on its wiring) | 'burnt' */
K('switchgear', [88, 74], (g, o) => {
  const n = o.n ?? 3, m = g.pick(1, [M.grey, M.sage, M.cream]), w = 27; g.foot(-n * w / 2, n * w / 2); g.box(-n * w / 2 - 1, -5, n * w + 2, 5, M.concrete, { top: 1 });
  for (let i = 0; i < n; i++) {
    const x = -n * w / 2 + i * w, bad = (o.state === 'open' || o.state === 'burnt') && i === Math.min(1, n - 1); g.box(x, -72, w - 0.6, 67, m, { top: 2 });
    if (bad) { g.face(x + 2, -68, w - 5, 60, M.black); for (let r = 0; r < 4; r++) { g.face(x + 4, -64 + r * 13, w - 9, 2, M.steelDark); for (let q = 0; q < 4; q++) g.face(x + 5 + q * 4.4, -62 + r * 13, 3.2, 6, q === r ? M.red : M.ironLight); } g.path([[x + 5, -55], [x + 9, -46], [x + 6, -36], [x + 12, -24], [x + 9, -10]], 1, M.red); g.path([[x + 18, -58], [x + 15, -44], [x + 20, -30], [x + 16, -12]], 1, M.yellow); g.path([[x + 12, -58], [x + 17, -40], [x + 11, -20]], 1, M.blue); g.poly([[x + 2, -68], [x - 8, -72], [x - 8, -4], [x + 2, -8]], m, { bevel: true, tone: -0.6, n: [-0.7, 0] }); if (o.state === 'burnt') { g.mark(x - 2, -82, w + 6, 46, M.soot, { clip: (/** @type {number} */ a, /** @type {number} */ b) => noise(a / 5, b / 6, 8) > 0.36 + Math.abs(a - x - 12) * 0.016 }); g.path([[x + 20, -36], [x + 24, -24], [x + 22, -18]], 1.2, M.copper); } continue; }
    g.face(x + 2, -69, w - 5, 62, m, { tone: 0.2 }); const q = i % 3; if (q === 0) { dial(g, x + 9, -60, 5, o.state === 'off' ? 0 : 0.5); dial(g, x + 19, -61, 4, o.state === 'off' ? 0 : 0.35); g.face(x + 5, -50, 15, 4, M.paper); g.mark(x + 6, -49, 10, 1, M.black); } else if (q === 1) { g.face(x + 4, -66, 17, 12, M.ironDark); for (let j = 0; j < 4; j++) g.mark(x + 5, -64 + j * 2.6, 15, 1, M.black); g.poly([[x + 12, -48], [x + 18, -38], [x + 6, -38]], M.yellow, { wear: 0 }); g.mark(x + 11.5, -44, 1.4, 3, M.black); } else for (let j = 0; j < 6; j++) g.face(x + 5 + (j % 3) * 6, -64 + Math.floor(j / 3) * 9, 4, 6, j === 4 ? M.red : M.black, { tone: 0.6 });
    for (let j = 0; j < 3; j++) { const lit = o.state !== 'off' && o.state !== 'burnt'; g.disc(x + 7 + j * 5, -33, 1.6, j === 1 ? (lit && i === 2 ? M.redLit : M.redOff) : lit ? M.greenLit : M.greenOff, { emis: lit && (j !== 1 || i === 2) ? 100 : 0 }); } g.face(x + w - 7, -28, 2.4, 9, M.black, { tone: 1 }); g.mark(x + 4, -16, 14, 1, m, { tone: -1 }); g.mark(x + 4, -13, 14, 1, m, { tone: -1 });
  }
  for (const d of [0.2, 0.5]) { g.tube(-n * w * d, -104, 4, 32, M.steel, { sag: 0 }); g.face(-n * w * d - 1.6, -76, 7, 3, M.steel); } g.rod(n * w / 2 - 6, -76, n * w / 2 - 2, -74, 3, M.yellow); g.grime(5);
}, { states: ['off', 'open', 'burnt'], ext: (o) => [-(o.n ?? 3) * 14 - 12, -106, (o.n ?? 3) * 14 + 6, 3], lamp: (o) => (o.state === 'off' || o.state === 'burnt' ? [] : [{ x: -(o.n ?? 3) * 13 + 12, y: -33, color: 'crt', radius: 34, k: 0.45 }]) });

/** knife_switch: the big two-bladed switch on a slate, with its plate. state: 'on' | 'off' ; up. Throw it with then: [{ p, state: 'on' }] */
K('knife_switch', [26, 34], (g, o) => {
  const u = -(o.up ?? 58), on = o.state !== 'off'; g.face(-13, u, 26, 34, M.steelDark, { tone: -0.4 }); g.face(-11, u + 2, 22, 30, M.ironDark); g.bolts([[-12, u + 1], [11, u + 1], [-12, u + 32], [11, u + 32]], M.brass); for (const x of [-6, 5]) { g.face(x - 1.5, u + 6, 4, 5, M.copper); g.face(x - 1.5, u + 22, 4, 5, M.copper); }
  if (on) { for (const x of [-6, 5]) g.rod(x + 0.5, u + 24, x + 0.5, u + 8, 2, M.copper, { tone: 0.8 }); g.face(-7, u + 13, 14, 2.4, M.black, { tone: 1 }); g.rod(0, u + 14, 0, u + 6, 2.6, M.red); } else { for (const x of [-6, 5]) g.rod(x + 0.5, u + 24, x + 4, u + 31, 2, M.copper, { tone: 0.8 }); g.face(-4, u + 30, 14, 2.4, M.black, { tone: 1 }); g.rod(4, u + 31, 5, u + 39, 2.6, M.red); }
  g.face(-9, u - 7, 18, 6, M.paper); g.text(-6, u - 6.4, on ? 'ON' : 'OFF', on ? M.redDark : M.black); g.tube(-2, u + 34, 3.4, -u - 34, M.steel, { sag: 0 });
}, { states: ['off'], ext: (o) => [-18, -(o.up ?? 58) - 10, 20, 2], cast: 0, mark: (o) => [o.x, o.y - (o.up ?? 58) + 12] });

/** floodlight: a lamp head on a tripod. state: 'on' | 'off' | 'down' (it lies, its glass gone); flip turns it; dir: where the beam goes (radians), angle (degrees), reach */
K('floodlight', [44, 72], (g, o) => {
  if (o.state === 'down') { g.foot(-28, 24); g.rod(-26, -3, 12, -6, 2, M.yellow); g.rod(-26, -3, -34, -14, 1.6, M.steel); g.rod(-26, -3, -36, -1, 1.6, M.steel); g.poly([[12, -14], [26, -12], [28, -1], [14, -1]], M.ironDark, { bevel: true }); g.face(25, -11, 3, 9, M.glass, { tone: -2 }); for (let i = 0; i < 5; i++) g.mark(29 + i * 3, -(i % 2), 2, 1, M.glass, { tone: 1 }); g.path([[13, -3], [2, -1], [-12, 0]], 1.3, M.rubber, { tone: 1 }); return; }
  g.foot(-16, 17); g.rod(0, -26, -16, 0, 1.8, M.steel); g.rod(0, -26, 16, 0, 1.8, M.steel, { tone: -0.6 }); g.rod(0, -26, 3, -2, 1.6, M.steel, { tone: -1 }); g.tube(-1.5, -58, 3, 36, M.yellow, { sag: 0 }); g.tube(-2.4, -40, 4.8, 3, M.ironDark, { sag: 0 }); g.face(-9, -60, 18, 2, M.ironDark); g.rod(-8, -60, -8, -66, 1.4, M.ironDark); g.rod(8, -60, 8, -66, 1.4, M.ironDark);
  g.poly([[-10, -72], [7, -75], [11, -61], [-7, -59]], M.ironDark, { bevel: true, tone: 0.6 }); for (let i = 0; i < 4; i++) g.mark(-7 + i * 3, -71 - i * 0.5, 1, 10, M.ironDark, { tone: -0.6 }); const lit = o.state !== 'off'; g.poly([[7, -76], [10, -76], [14, -60], [11, -60]], lit ? M.lamp : M.glass, { emis: lit ? 128 : 0, tone: lit ? 1 : 0 }); g.path([[-7, -62], [-4, -48], [-3, -30], [-8, -10], [-20, -1], [-30, 0]], 1.2, M.rubber, { tone: 1 }); g.grime(3);
}, { states: ['off', 'down'], ext: () => [-40, -82, 46, 3], mark: (o) => [o.x, o.y - 67], cast: [22, 66, 12], lamp: (o) => (o.state === 'off' || o.state === 'down' ? [] : [{ kind: 'lamp', x: 13, y: -68, dir: o.dir ?? 0.3, angle: o.angle ?? 44, edge: 10, width: 14, scatter: 0.5, front: 2, color: o.color ?? 'key', radius: o.reach ?? 260, k: o.k ?? 1.6 }]) });

/** alarm_siren: a horn or a hand-cranked siren on a pole. type 'horns' | 'crank'; state 'on' */
K('alarm_siren', [34, 118], (g, o) => {
  if (o.type === 'crank') { g.foot(-12, 13); g.rod(0, -26, -12, 0, 2, M.iron); g.rod(0, -26, 12, 0, 2, M.iron, { tone: -0.6 }); g.rod(0, -26, 2, -1, 2, M.iron, { tone: -1.1 }); g.pipe(-9, -40, 18, 15, M.red); for (let i = 0; i < 4; i++) g.face(-7 + i * 3.6, -38, 2, 11, M.black); g.disc(-9, -32.5, 3, M.red, { ry: 8 }); g.rod(9, -32, 15, -32, 1.6, M.steel); g.rod(15, -32, 15, -24, 1.6, M.steel); g.rod(15, -24, 19, -24, 2, M.wood); return; }
  g.foot(-3, 4); g.tube(-2.5, -112, 5, 112, g.pick(1, [M.greywood, M.iron]), { sag: 0.3 }); g.face(-6, -60, 10, 14, M.grey); g.mark(-4, -57, 6, 1, M.black); g.face(2, -52, 1.4, 3, M.steel); g.tube(3, -100, 1.4, 44, M.rubber, { sag: 0, tone: 1 });
  for (const s of [-1, 1]) { g.poly([[s * 3, -112], [s * 3, -107], [s * 15, -102], [s * 15, -117]], M.grey, { bevel: true, tone: s > 0 ? -0.6 : 0.3 }); g.disc(s * 15, -109.5, 2.2, M.soot, { ry: 7.5 }); } g.face(-4, -115, 8, 11, M.iron); if (o.state === 'on') g.disc(0, -118, 2.4, M.redLit, { emis: 110 }); else g.disc(0, -118, 2.4, M.redOff); g.face(-3, -30, 6, 8, M.yellow); g.run(0, -44, 16); g.grime(6);
}, { states: ['on'], mark: (o) => [o.x, o.y - (o.type === 'crank' ? 32 : 110)], ext: () => [-24, -124, 24, 3], cast: [5, 110, 5], lamp: (o) => (o.state === 'on' && o.type !== 'crank' ? [{ x: 0, y: -118, color: 'red', radius: 70, k: 0.9 }] : []) });

/** wall_fan: a ventilator in its frame. state: 'on' | 'still' | 'broken'; up (its middle), r */
K('wall_fan', [44, 44], (g, o) => {
  const y = -(o.up ?? 92), r = o.r ?? 18; g.box(-r - 3, y - r - 3, r * 2 + 6, r * 2 + 6, g.pick(1, [M.iron, M.grey, M.sage]), { top: 2 }); g.disc(0, y, r, M.black); g.bolts([[-r - 1, y - r - 1], [r, y - r - 1], [-r - 1, y + r], [r, y + r]]); if (o.state !== 'on') fanBlades(g, y, r, 0.3, o.state === 'broken'); g.run(-r + 2, y + r - 1, 8);
}, { states: ['still', 'broken'], ext: (o) => { const r = (o.r ?? 18) + 8, u = o.up ?? 92; return [-r, -u - r, r, -u + r + 8]; }, cast: 0, mark: (o) => [o.x, o.y - (o.up ?? 92)], live: (o) => (o.state === undefined || o.state === 'on' ? [{ n: 6, at: (/** @type {number} */ t) => tick(t, o.speed ?? 9) % 6, paint: (/** @type {Pad} */ g, /** @type {number} */ i) => fanBlades(g, -(o.up ?? 92), o.r ?? 18, (i / 6) * (TAU / 5), false) }] : []) });
function fanBlades(/** @type {Pad} */ g, /** @type {number} */ y, /** @type {number} */ r, /** @type {number} */ a0, /** @type {boolean} */ bad) { g.disc(0, y, r, M.black); for (let i = 0; i < 5; i++) { if (bad && i === 2) continue; const a = a0 + (i / 5) * TAU, c = Math.cos(a), s = Math.sin(a), q = r * 0.92; g.poly([[c * 2, y + s * 2], [Math.cos(a - 0.12) * q, y + Math.sin(a - 0.12) * q], [Math.cos(a + 0.42) * q, y + Math.sin(a + 0.42) * q]], M.steelDark, { tone: c < 0 || s < 0 ? 0.5 : -0.6 }); } g.disc(0, y, r * 0.22, M.ironLight); for (const d of [-0.66, 0, 0.66]) { const h = Math.sqrt(1 - d * d) * r; g.rod(-h, y + d * r, h, y + d * r, 1, M.iron); } g.rod(0, y - r, 0, y + r, 1, M.iron); }

// ==== the railway and the mine ===================================================================================================
/** a tuft that came up between the stones */
function weeds(/** @type {Pad} */ g, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ n, /** @type {number} */ h, /** @type {number} */ s) { for (let q = 0; q < n; q++) { const d = (q - (n - 1) / 2), l = h * (0.35 + 0.65 * g.rnd(s * 7 + q + 500)); g.rod(x + d * 0.7, y, x + d * 1.9, y - l, 1, M.weed, { tone: g.r(s * 5 + q + 540, -0.7, 0.8), wear: 0 }); } }
/** rail_track: a length of track seen from the side and above: ballast, sleepers, two rails. len; old: weeds and rust; state 'broken': a rail is out */
K('rail_track', [160, 14], (g, o) => {
  const L = o.len ?? 160, old = o.old ?? g.wear > 0.55, a = -L / 2, b = L / 2, bed = by(M.ash, -1.1), pts = [[a, 1]];
  // ballast runs out past the rails in an uneven tongue; stones lie singly round it
  for (let i = 0; i <= 12; i++) pts.push([a + 3 + ((L - 6) * i) / 12, -12 - 1.8 * g.rnd(i + 700)]); pts.push([b, -6], [b - 2, 1]); for (let i = 1; i < 10; i++) pts.push([b - 2 - ((L - 4) * i) / 10, 1 + 1.6 * g.rnd(i + 720)]); g.poly(pts, bed, { n: [0, -0.7] });
  for (let i = 0; i < L / 1.7; i++) g.ball(a - 3 + g.rnd(i) * (L + 6), 1.4 - 13 * g.rnd(i + 200), g.r(i + 400, 0.8, 1.7), g.chance(i, 0.35) ? M.stone : M.ash, { tone: g.r(i + 600, -1.1, 0.5) });
  for (let x = a + 5, i = 0; x < b - 9; x += 20 + g.r(i, -1.2, 1.2), i++) { const m = g.chance(i + 50, 0.28) ? M.greywood : old ? M.sepia : M.woodDark, d = g.r(i + 40, -0.8, 0.8); g.poly([[x + 1.6, -12.4 + d], [x + 9, -12.4 + d], [x + 9.4, 2], [x, 2]], { ...m, u: 4 }, { bevel: true, dir: 'v', tone: g.r(i + 60, -0.6, 0.4), n: [0, -0.6] }); g.mark(x + 0.5, 1, 9, 1, m, { tone: -1.5 }); if (g.chance(i + 80, 0.3)) g.mark(x + 3, -8, 2, 6, M.soot, { tone: 0.6 }); }
  const head = old ? by(M.rust, 0.4, 'plain') : M.chrome, rail = (/** @type {number} */ y, /** @type {number} */ h, /** @type {number} */ x0, /** @type {number} */ x1) => { const q = { wear: 0, bevel: false }; g.face(x0, y - h, x1 - x0, 1, head, { ...q, tone: h > 2.6 ? 0 : -0.8 }); g.face(x0, y - h + 1, x1 - x0, h - 1, M.rustDark, { ...q, tone: -0.9 }); if (h > 2.6) g.face(x0 - 0.5, y - 0.8, x1 - x0 + 1, 1, M.rustDark, { ...q, tone: -0.3 }); };
  rail(-9, 2.3, a + 3, b - 3); if (o.state === 'broken') { const c = g.r(9, -20, 20); rail(0, 3.6, a, c - 16); g.rod(c - 15, -2, c + 22, 1, 2.4, M.rust); rail(0, 3.6, c + 20, b); } else rail(0, 3.6, a, b);
  for (let x = a + 7.6, i = 0; x < b - 8; x += 20, i++) { g.face(x, -2, 4, 2, M.rust, { bevel: false, tone: 0.5 }); g.face(x + 1, -10, 3, 1, M.rust, { bevel: false }); } for (let x = a + 34; x < b - 8; x += 68) { g.face(x - 5, -3, 11, 2, M.iron, { bevel: false, tone: 0.6 }); g.bolts([[x - 4, -3], [x - 1, -3], [x + 3, -3]]); }
  if (old) for (let i = 0; i < L / 24; i++) weeds(g, a + g.rnd(i + 70) * L, g.chance(i + 75, 0.5) ? 0 : -8, 2 + Math.floor(g.rnd(i + 90) * 4), 7, i);
}, { states: ['broken'], ext: (o) => [-(o.len ?? 160) / 2 - 6, -18, (o.len ?? 160) / 2 + 6, 5], cast: 0 });

/** rail_signal: a semaphore on a lattice or timber post. state: 'stop' | 'clear' ; type 'home' | 'distant'; lit: false puts out its lamp; the arm drops with then: [{ p, state: 'clear' }] */
K('rail_signal', [44, 150], (g, o) => {
  const H = o.high ?? 148, timber = g.chance(1, 0.5), y = -H + 12, far = o.type === 'distant', clear = o.state === 'clear'; g.foot(-5, 6);
  if (timber) { g.poly([[-3.4, 0], [-2, -H], [2, -H], [3.4, 0]], M.white, { bevel: true, tone: -1 }); g.face(-3.4, -18, 7, 18, M.black, { tone: 1 }); } else { g.poly([[-5, 0], [-3.4, 0], [-1.6, -H], [-3, -H]], M.iron); g.poly([[3.4, 0], [5, 0], [3, -H], [1.6, -H]], M.iron, { tone: -0.7 }); for (let q = 0; q < H - 8; q += 11) { const a = 4 - (q / H) * 1.8; g.rod(-a, -q, a - 0.3, -q - 11, 1, M.iron, { tone: -0.4 }); g.rod(a, -q, -a + 0.3, -q - 11, 1, M.iron, { tone: -0.8 }); } }
  g.tube(-2, -H - 9, 4, 9, M.iron, { sag: 0 }); g.ball(0, -H - 10, 2.6, M.redDark); g.face(-3.4, -H - 1, 7, 2, M.iron);
  const a = clear ? 0.86 : 0, c = Math.cos(a), s = Math.sin(a), P = (/** @type {number} */ u, /** @type {number} */ v) => [-u * c + v * s, y + u * s + v * c], m = far ? M.yellow : M.red; // (the arm points left and drops)
  g.poly(far ? [P(2, -3.6), P(40, -4.4), P(35, 0), P(40, 4.4), P(2, 3.6)] : [P(2, -3.6), P(40, -4.4), P(40, 4.4), P(2, 3.6)], m, { bevel: true, tone: 0.2 }); g.poly(far ? [P(27, -4.2), P(32, -4.2), P(28, 0), P(32, 4.2), P(27, 4.2), P(23, 0)] : [P(28, -4.2), P(33, -4.2), P(33, 4.2), P(28, 4.2)], far ? M.black : M.paper, { same: true, tone: 0.6 });
  // spectacle and lamp on the other side
  const e = P(-9, 0), on = o.lit !== false; g.rod(0, y, e[0], e[1], 3, M.iron); g.disc(...P(-8, -4), 4, M.iron); g.disc(...P(-8, 4.6), 4, M.iron); g.disc(...P(-8, -4), 2.6, M.red, { same: true, flat: true }); g.disc(...P(-8, 4.6), 2.6, M.greenOff, { same: true, flat: true, tone: 1 }); g.face(6, y - 2, 6, 9, M.ironDark); g.disc(8, y + 3, 2.4, on ? (clear ? M.greenLit : far ? M.lamp : M.redLit) : M.glass, { emis: on ? 124 : 0 });
  for (let q = 10; q < H - 20; q += 8) g.rod(4 - q * 0.01, -q, 9 - q * 0.01, -q, 1, M.steel, { tone: -0.9 }); g.rod(9, -8, 8, -H + 22, 1, M.steel, { tone: -0.8 }); g.rod(-4, y + 4, -5, -16, 0.9, M.steel, { tone: -0.5 }); g.rod(-2, -14, -14, -11, 1.8, M.iron); g.ball(-15, -11, 3, M.iron); g.face(-3, -66, 7, 9, M.paper); g.text(-2.4, -64, String(g.pick(7, ['7', '4', '2'])), M.black); g.grime(8);
}, { states: ['clear'], ext: (o) => [-46, -(o.high ?? 148) - 16, 18, 3], cast: [7, 140, 7], mark: (o) => [o.x - 12, o.y - (o.high ?? 148) + 12], lamp: (o) => (o.lit === false ? [] : [{ x: 9, y: -(o.high ?? 148) + 15, color: o.state === 'clear' ? 'crt' : o.type === 'distant' ? 'lamp' : 'red', radius: 66, k: 0.9 }]) });

/** rail_switch: a hand lever for the points, its weight and target. state: 'left' | 'right' */
K('rail_switch', [34, 40], (g, o) => {
  const r = o.state === 'right', s = r ? 1 : -1; g.foot(-13, 14); g.box(-14, -3, 28, 3, M.woodDark, { top: 2 }); g.box(-7, -9, 14, 6, M.iron, { top: 1 }); g.rod(0, -8, s * 14, -28, 2, M.ironLight); g.rod(s * 12, -25, s * 16, -31, 2.6, M.red); g.disc(-s * 9, -9, 5.4, M.white); g.mark(-s * 9 - 5, -10, 10, 2, M.black); g.rod(0, -8, -s * 7, -9, 2, M.iron); g.rod(4, -9, 4, -36, 1.4, M.iron, { tone: -0.5 }); if (r) g.face(0.5, -42, 8, 8, M.yellow); else g.poly([[4, -46], [10, -40], [4, -34], [-2, -40]], M.green, { bevel: true }); g.rod(-10, -2, -26, -1, 1.6, M.rust); g.grime(4);
}, { states: ['right'], ext: () => [-28, -50, 24, 3] });

/** lever_frame: the row of polished levers of a signal box. n; pulled: which are thrown (indices); pulled changes with then; shelf: false takes the instruments over it away */
K('lever_frame', [92, 48], (g, o) => {
  const n = o.n ?? 11, pull = o.pulled ?? [2, 7], w = 84 / n, ms = [M.red, M.blue, M.black, M.red, M.yellow, M.white]; g.foot(-44, 45); g.box(-45, -11, 90, 11, M.ironDark, { top: 4, tone: 0.5 }); for (let i = 0; i < n; i++) { const x = -42 + (i + 0.5) * w, t = pull.includes(i), m = ms[h2(i, g.seed, 3) * 6 | 0], top = t ? -36 : -45, dx = t ? 7 : 0; g.face(x - 1, -14, 3, 4, M.black); g.rod(x, -13, x + dx, top + 11, 2, m === M.black ? M.ironDark : m, { tone: m === M.black ? 0.8 : 0 }); g.rod(x + dx, top + 11, x + dx * 1.3, top, 2, M.chrome); g.mark(x + dx * 0.6 - 1, top + 17, 3, 5, M.paper); g.rod(x + 2 + dx, top + 10, x + 2.4 + dx, top + 3, 0.9, M.steel); g.face(x - 2.4, -9, 5, 4, M.brass); g.mark(x - 1, -8, 2, 1, M.black); }
  // the shelf over them: block instruments, a bell, and the one box nobody has wound
  if (o.shelf !== false) { for (const x of [-38, 36]) g.rod(x, -56, x, -84, 1.2, M.steel, { tone: -0.6 }); g.box(-42, -58, 84, 2.6, M.woodDark, { top: 2 }); for (const [x, w, h] of [[-36, 13, 15], [-19, 10, 12], [-3, 14, 16], [25, 12, 14]]) { g.box(x, -60 - h, w, h, M.wood, { top: 1.4, tone: -0.4 }); g.disc(x + w / 2, -60 - h * 0.58, w * 0.3, x === 25 ? M.soot : M.paper, { flat: true }); if (x !== 25) g.rod(x + w / 2, -60 - h * 0.58, x + w / 2 + (x < -30 ? 1.6 : -1.4), -62.4 - h * 0.58, 0.9, M.black, { same: true }); g.mark(x + 2, -62.4, w - 4, 1, M.brass); } g.ball(16, -62.6, 3.4, M.brass, { ry: 2.6 }); g.rod(20, -61, 20, -65, 1, M.steel); }
  const c = pull[0]; if (o.cloth !== false && c !== undefined) g.poly([[-42 + (c + 1.5) * w - 3, -45], [-42 + (c + 1.5) * w + 3, -46], [-42 + (c + 1.5) * w + 4, -35], [-42 + (c + 1.5) * w - 1, -32], [-42 + (c + 1.5) * w - 4, -36]], M.sack, { tone: 0.6 });
}, { ext: () => [-50, -90, 52, 3], cast: [84, 44, 20] });

/** rail_buffer: the end of the line, seen from its side as rail_track is: two frames of bent rail, a baulk across them, two buffers that look down the track (to the left), a red lamp. state 'smashed': run through */
K('rail_buffer', [78, 48], (g, o) => {
  const bad = o.state === 'smashed', far = (/** @type {number[][]} */ p) => p.map(([x, y]) => [x - 13, y - 10]), m = M.rustDark;
  for (let i = 0; i < 34; i++) g.ball(g.r(i, -42, 34), 1 - 12 * g.rnd(i + 50), g.r(i + 90, 0.8, 1.8), g.chance(i, 0.4) ? M.stone : M.ash, { tone: g.r(i + 130, -0.9, 0.3) }); for (const x of [-38, -19, 1, 20]) g.poly([[x, -11.6], [x + 8, -11.6], [x + 9, 2], [x - 0.4, 2]], M.woodDark, { bevel: true, dir: 'v', n: [0, -0.6], tone: g.r(x + 60, -0.2, 0.7) });
  const rail = (/** @type {number} */ y, /** @type {number} */ x0, /** @type {number} */ x1, /** @type {number} */ h) => { g.face(x0, y - h, x1 - x0, 1, M.chrome, { bevel: false, wear: 0.9, tone: h > 3 ? 0 : -0.8 }); g.face(x0, y - h + 1, x1 - x0, h - 1, m, { bevel: false, tone: -0.8 }); }; rail(-9, -42, 25, 2.3);
  const post = [[-2, -1], [-2, -20], [0, -33]], stay = [[28, -1], [12, -20], [1, -31]]; const frame = (/** @type {number} */ t, /** @type {(p: number[][]) => number[][]} */ f) => { g.path(f(stay), 3.4, m, { tone: t - 0.3 }); g.path(f(bad ? [[-2, -1], [1, -14], [12, -25]] : post), 3.8, m, { tone: t + 0.4 }); g.path(f([[-1, -12], [17, -13]]), 2, m, { tone: t - 0.5 }); };
  frame(-1, far); const red = g.pick(3, [M.red, M.redDark]), white = M.paper;
  if (bad) { rail(0, -44, 30, 3.6); frame(0, (p) => p); g.poly([[14, -3], [40, -14], [44, -5], [19, 4]], red, { bevel: true, dir: 'h' }); g.poly([[24, -7], [31, -10], [35, -2], [28, 1]], white, { same: true }); g.pipe(-30, -6, 13, 4, M.steel, { tone: -0.6 }); g.disc(-31, -4, 2, M.ironDark, { ry: 5.6, tone: 0.5 }); g.disc(0, -2.4, 5, M.ironDark, { ry: 2.4, tone: 0.5 }); for (let i = 0; i < 6; i++) g.rod(38 - i * 9, 1, 41 - i * 9, -1, 1.2, M.woodLight); }
  else {
    // the baulk runs away from us: its end, its face toward the track, its top; the far buffer, then the near one
    const e = [[-7, -39], [-22, -50], [-22, -34], [-7, -23]], P = (/** @type {number} */ u, /** @type {number} */ v) => [-7 - 15 * u, -39 - 11 * u + 16 * v];
    g.pipe(-34, -45, 15, 4, M.steel, { tone: -0.9 }); g.disc(-35, -43, 2.2, M.iron, { ry: 6, tone: 0 }); g.poly([[-7, -39], [1, -39], [-14, -50], [-22, -50]], red, { n: [0, -0.8], tone: 0.9 }); g.poly(e, red, { n: [-0.5, 0], tone: -0.5 }); g.poly([P(0.34, 0), P(0.66, 0), P(0.66, 1), P(0.34, 1)], white, { same: true, tone: -0.6 }); g.poly([P(0, 0.9), P(1, 0.9), P(1, 1), P(0, 1)], red, { same: true, tone: -1.8 });
    rail(0, -44, 30, 3.6); frame(0, (p) => p); g.face(-7, -39, 8, 16, red, { tone: 0.3 }); g.bolts([[-5, -36], [-2, -36], [-5, -27], [-2, -27]], M.ironLight); g.pipe(-24, -34.5, 14, 5, M.steel); g.tube(-12, -36.6, 3, 9, M.ironDark, { sag: 0, tone: 0.6 }); g.disc(-25, -32, 2.6, M.ironLight, { ry: 7 }); g.mark(-26, -37, 1, 9, M.chrome);
    const on = o.lit !== false; g.face(-12, -53, 7, 8, M.ironDark, { tone: 0.6 }); g.disc(-10, -49, 2.5, on ? M.redLit : M.redOff, { emis: on ? 120 : 0 }); g.path(arc(-8.4, -53, 2.6, Math.PI, TAU, 5), 0.9, M.iron);
  }
  for (const [x, n] of [[25, 6], [34, 4], [-11, 3]]) weeds(g, x, 1, n, 9, x);
}, { states: ['smashed'], ext: () => [-50, -60, 50, 5], cast: [20, 40, 22], lamp: (o) => (o.lit === false || o.state === 'smashed' ? [] : [{ x: -10, y: -49, color: 'red', radius: 60, k: 0.9 }]) });

/** mine_cart: a tub on its wheels. load 'coal' | 'ore' | 'none' | 'salt'; state 'tipped' */
K('mine_cart', [50, 38], (g, o) => {
  const load = o.load ?? 'coal', m = g.pick(1, [M.iron, M.rust, M.woodDark]), heap = load === 'salt' ? M.salt : load === 'ore' ? M.rustDark : M.coal;
  if (o.state === 'tipped') { g.foot(-22, 20); g.poly([[-20, -2], [-26, -26], [2, -40], [14, -8]], m, { bevel: true }); g.poly([[2, -40], [14, -8], [20, -10], [8, -38]], M.soot); for (const [x, y] of [[-24, -14], [-14, -33]]) { g.disc(x, y, 5.4, M.ironDark, { tone: 0.6 }); g.disc(x, y, 1.8, M.steel); } if (load !== 'none') { g.poly([[6, 0], [12, -10], [22, -13], [36, -6], [44, 0]], heap, { n: [0, -0.5] }); for (let i = 0; i < 9; i++) g.ball(10 + g.rnd(i) * 40, -1 - g.rnd(i + 20) * 8 * (i < 5 ? 1 : 0.1), g.r(i + 40, 1.2, 2.4), heap); } return; }
  g.foot(-19, 20); if (load !== 'none') { g.poly([[-20, -33], [-13, -39], [-4, -38], [3, -42], [12, -38], [20, -33]], heap, { n: [0, -0.5] }); for (let i = 0; i < 8; i++) g.ball(-16 + i * 4.6, -34 - 4 * g.rnd(i), 2, heap, { tone: g.r(i + 9, -0.5, 0.5) }); } else g.face(-21, -36, 42, 4, M.soot);
  g.poly([[-23, -33], [23, -33], [19, -10], [-19, -10]], m, { bevel: true, dir: 'h' }); g.face(-24, -35, 48, 3, m, { tone: 0.8 }); for (const x of [-12, 0, 12]) g.face(x - 1, -32, 2.4, 22, M.iron, { tone: 0.4 }); g.bolts([[-12, -30], [0, -30], [12, -30], [-12, -13], [0, -13], [12, -13]]); g.text(3, -25, String(Math.floor(g.r(5, 11, 99))), M.paper, { worn: 0.15 }); g.face(-20, -10, 40, 3, M.ironDark); for (const x of [-12, 12]) { g.disc(x, -5.4, 5.4, M.ironDark, { tone: 0.8 }); g.wheel(x, -5.4, 4.2, M.iron, { spokes: 5, a: g.r(x + 30, 0, 1), w: 1 }); } g.pipe(-27, -11, 5, 3, M.steel); g.chain([[23, -9], [27, -6], [27, -2]], 2.4, M.steel); g.grime(5, M.soot);
}, { states: ['tipped'], ext: () => [-34, -50, 56, 3], seat: [0, -34] });

/** mine_props: a frame of timber with boards overhead. w, high; state: 'cracked' | 'fallen' */
K('mine_props', [96, 92], (g, o) => {
  const w = o.span ?? 92, h = o.high ?? 90, a = -w / 2, b = w / 2; g.foot(a - 2, a + 9); g.foot(b - 9, b + 2); const leg = (/** @type {number} */ x0, /** @type {number} */ x1, t = 0) => { g.rod(x0, -1, x1, -h + 7, 8, M.woodDark, { flat: true, tone: t, dir: 'h' }); for (let i = 0; i < 4; i++) g.mark(x0 - 3 + g.r(i + x0, 0, 4), -g.r(i * 3 + x0, 12, h - 20), 2, 2, M.woodDark, { tone: -1.5 }); };
  if (o.state === 'fallen') { leg(a + 4, a + 1); g.rod(a, -h + 6, b - 20, -4, 9, M.woodDark, { flat: true }); g.rod(b - 6, -1, b - 4, -32, 8, M.woodDark, { flat: true }); g.poly([[b - 9, -30], [b - 6, -38], [b - 3, -33], [b, -40], [b + 1, -30]], M.woodLight, { tone: -0.5 }); g.poly([[a + 20, 0], [a + 34, -13], [a + 52, -20], [b - 20, -10], [b - 6, 0]], M.stone, { n: [0, -0.4], tone: -0.6 }); for (let i = 0; i < 11; i++) g.ball(a + 24 + i * 5.6, -3 - 11 * Math.sin((i / 10) * Math.PI) * g.rnd(i), g.r(i + 9, 2, 5), M.stone, { tone: g.r(i, -1, 0) }); return; }
  for (let i = 0; i < 5; i++) g.face(a - 4 + i * ((w + 8) / 5), -h - 3, (w + 8) / 5 - 0.6, 4, g.chance(i, 0.3) ? M.greywood : M.wood, { dir: 'h', tone: -0.7 }); leg(a + 3, a + 6); leg(b - 3, b - 6, -0.5); g.rod(a - 2, -h + 3, b + 2, -h + 3, 8, M.woodDark, { flat: true, tone: 0.4 }); g.rod(a + 6, -h + 24, a + 22, -h + 7, 4, M.wood, { flat: true }); g.rod(b - 6, -h + 24, b - 22, -h + 7, 4, M.wood, { flat: true, tone: -0.6 }); g.disc(a - 2, -h + 3, 4, M.end); g.face(b - 9, -h * 0.55, 5, 1.6, M.steel); g.chain([[b - 8, -h * 0.55], [b - 10, -h * 0.4]], 1.8, M.steel); if (o.lamp !== undefined) { lantern(g, a + 24, -h + 24, o.lamp); }
  if (o.state === 'cracked') { g.path([[2, -h - 1], [5, -h + 2], [2, -h + 5], [6, -h + 8]], 1.4, M.black); g.rod(3, -h + 8, 8, -h + 13, 1.4, M.woodLight); g.rod(1, -h + 8, 1, -h + 14, 1, M.woodLight); } g.grime(7, M.soot);
}, { states: ['cracked', 'fallen'], ext: (o) => [-(o.span ?? 92) / 2 - 10, -(o.high ?? 90) - 8, (o.span ?? 92) / 2 + 10, 3], cast: 0, lamp: (o) => (o.lamp && o.state !== 'fallen' ? [{ x: -(o.span ?? 92) / 2 + 24, y: -(o.high ?? 90) + 19, color: 'lamp', radius: 90, k: 1.1 }] : []) });

/** rock_drill: a drill on its column with a hose. state 'on' */
K('rock_drill', [52, 56], (g, o) => {
  g.foot(-14, 16); g.rod(2, -2, 2, -56, 3.4, M.ironLight); g.face(-4, -2, 12, 2, M.iron); g.rod(2, -20, 14, 0, 2, M.iron); g.rod(2, -20, -10, 0, 2, M.iron, { tone: -0.6 }); g.box(-1, -37, 7, 8, M.iron, { top: 1 }); g.pipe(-6, -40, 24, 9, M.green); g.pipe(-10, -39, 4, 7, M.ironDark); g.pipe(18, -37.5, 6, 4, M.steel); if (o.state !== 'on') g.rod(24, -35.6, 40, -35.6, 1.6, M.steel); g.rod(-4, -31, -6, -23, 2, M.black, { tone: 1 }); g.path([[-9, -35], [-17, -28], [-18, -12], [-25, -2], [-34, 0]], 2.2, M.rubber, { tone: 1 }); g.run(4, -32, 8, M.soot); g.grime(6, M.ash);
}, { states: ['on'], ext: () => [-38, -60, 46, 3], live: (o) => (o.state === 'on' ? [{ n: 2, at: (/** @type {number} */ t) => tick(t, 11) & 1, paint: (/** @type {Pad} */ g, /** @type {number} */ i) => { g.rod(24 + i, -35.6, 40 + i, -35.6, 1.6, M.steel); g.mark(30, -36, 2, 1, M.chrome); g.ball(42, -33 + i, 1.4, M.ash, { tone: 1 }); g.ball(41 - i * 2, -29 + i * 2, 1, M.ash); } }] : []) });

/** lift_cage: a pit cage: bars, a gate, a lamp, rope going up. state: 'shut' | 'open' | 'wrecked' */
K('lift_cage', [58, 92], (g, o) => {
  const bad = o.state === 'wrecked', open = o.state === 'open'; g.foot(-26, 27); if (!bad) { g.rod(-1, -130, -1, -98, 1.6, M.steel); g.rod(1, -130, 1, -98, 1.6, M.steel, { tone: -1 }); g.chain([[0, -98], [-22, -84]], 2.6, M.steel); g.chain([[0, -98], [22, -84]], 2.6, M.steel); g.ball(0, -98, 2.6, M.iron); } else { g.path([[0, -84], [6, -92], [14, -88], [17, -78]], 1.6, M.steel); }
  g.face(-25, -80, 50, 76, M.black); g.face(-20, -76, 40, 70, M.soot); for (let i = 0; i < 7; i++) g.mark(-18 + i * 6.4, -76, 1, 70, M.iron, { tone: -1 }); g.box(-28, -86, 56, 7, M.iron, { top: 3 }); g.box(-28, -6, 56, 6, M.iron, { top: 0 }); for (const x of [-28, 24]) g.face(x, -80, 4, 75, M.iron, { tone: 0.3 }); g.bolts([[-27, -84], [-10, -84], [9, -84], [26, -84], [-27, -3], [26, -3]]);
  const lit = o.lit !== false && !bad; g.face(-4, -78, 8, 3, M.ironDark); g.ball(0, -73.4, 2.8, lit ? M.lamp : M.glass, { emis: lit ? 122 : 0 }); g.face(14, -62, 7, 10, M.paper, { tone: -1 }); g.mark(15, -60, 5, 1, M.black); g.mark(15, -58, 5, 1, M.black);
  const gate = (/** @type {number} */ x, /** @type {number} */ n, /** @type {number} */ s) => { for (let i = 0; i < n; i++) g.face(x + i * s, -70, 1.4, 63, M.ironLight, { tone: -0.4 }); for (const y of [-71, -40, -9]) g.face(x - 1, y, n * s, 2.4, M.iron, { tone: 0.6 }); }; if (open) gate(-24, 5, 2.2); else if (bad) { for (let i = 0; i < 8; i++) { const x = -22 + i * 6; g.path([[x, -70], [x + g.r(i, -2, 9), -38], [x + g.r(i + 9, -3, 5), -8]], 1.4, M.ironLight); } g.rod(-24, -52, 20, -30, 2.4, M.iron); g.face(-28, -86, 56, 2, M.rust); } else { gate(-23, 8, 6); g.face(-2, -43, 5, 7, M.brass); } g.face(-15, -85, 29, 7, M.yellow, { tone: -0.3, bevel: false }); g.text(-12, -84, 'MAX 8', M.black); g.grime(6, M.soot);
}, { states: ['open', 'wrecked'], ext: () => [-34, -132, 34, 3], lamp: (o) => (o.lit === false || o.state === 'wrecked' ? [] : [{ x: 0, y: -72, color: 'lamp', radius: 76, k: 1 }]) });

/** lift_doors: the doors of a lift in a wall. state: 'shut' | 'ajar' | 'open' ; floor: what the sign says; lit: the call light; style 'steel' | 'grille'. Cab light falls out when open */
K('lift_doors', [66, 84], (g, o) => {
  const gap = o.state === 'open' ? 19 : o.state === 'ajar' ? 5 : 0, lit = o.lit !== false, grille = o.style === 'grille', dm = grille ? M.brass : M.steel; g.foot(-26, 27); g.box(-27, -82, 54, 82, grille ? M.woodDark : M.stone, { top: 1, tone: -0.4 }); g.face(-22, -77, 44, 77, M.black);
  if (gap > 0) { const cab = lit ? 0 : -2.4; g.face(-gap, -77, gap * 2, 74, grille ? M.wood : M.cream, { tone: cab - 1, bevel: false, emis: lit ? 26 : 0, wear: 0 }); g.mark(-gap, -77, gap * 2, 3, M.lamp, { emis: lit ? 110 : 0, tone: lit ? 0 : -3 }); if (gap > 9) { g.face(-gap, -38, gap * 2, 2, M.brass, { tone: -1 }); g.face(-gap + 1, -72, gap * 2 - 2, 26, M.glass, { tone: cab - 1 }); g.rod(-gap + 5, -70, -gap + 12, -50, 1.4, M.glass, { same: true, tone: cab + 1 }); } g.face(-gap, -4, gap * 2, 4, M.woodDark, { tone: cab }); }
  const leaf = (/** @type {number} */ x) => { const w = 22 - gap; if (w < 1) return; if (grille) { for (let i = 0; i <= 5; i++) g.face(x + (i * (w - 1.4)) / 5, -76, 1.4, 76, dm, { tone: -0.5 }); for (let y = -76; y < -4; y += 9) { g.rod(x, y, x + w, y + 9, 1, dm, { tone: -1 }); g.rod(x + w, y, x, y + 9, 1, dm, { tone: -1.2 }); } } else { g.face(x, -77, w, 77, dm, { dir: 'v' }); g.mark(x + w * 0.24, -74, 1.6, 70, dm, { tone: 1.3 }); g.mark(x + w * 0.24 + 3, -74, 1, 70, dm, { tone: 0.8 }); g.mark(x + 1, -14, w - 2, 1, dm, { tone: -1 }); } }; leaf(-22); leaf(gap);
  g.face(-10, -81, 20, 6, M.black); g.text(-4, -80.4, String(o.floor ?? 'B2'), lit ? M.redLit : M.redOff); g.face(29, -46, 6, 11, M.steelDark); g.disc(32, -43, 1.5, lit ? M.lamp : M.lampOff, { emis: lit ? 110 : 0 }); g.disc(32, -38, 1.5, M.lampOff); if (o.state === 'ajar') g.rod(-4, -1, 7, -3, 2, M.woodLight); g.grime(4);
}, { states: ['ajar', 'open'], ext: () => [-32, -90, 40, 3], cast: 0, lamp: (o) => (o.lit === false ? [] : o.state === 'open' || o.state === 'ajar' ? [{ x: 0, y: -50, color: 'key', radius: o.state === 'open' ? 110 : 54, k: o.state === 'open' ? 1.2 : 0.6 }] : [{ x: 32, y: -43, color: 'lamp', radius: 24, k: 0.4 }]) });

// ==== harbour and deck ===========================================================================================================
/** buoy: a navigation buoy on the quay, or afloat: float: true (it nods). color 'red' | 'green' | 'yellow'; lit: its light turns slowly on and off */
K('buoy', [44, 96], (g, o) => { if (!o.float) { g.foot(-18, 19); buoyBody(g, o, 0); } }, { ext: () => [-34, -102, 34, 6], mark: (o) => [o.x, o.y - 84], cast: [34, 70, 30],
  live: (o) => [...(o.float ? [{ n: 5, at: (/** @type {number} */ t) => [2, 3, 3, 4, 4, 3, 2, 1, 1, 0, 0, 1][tick(t, 3) % 12], paint: (/** @type {Pad} */ g, /** @type {number} */ i) => buoyBody(g, o, (i - 2) * 0.03) }] : []), ...(o.lit ? [{ n: 1, at: (/** @type {number} */ t) => (t % 4 < 1.4 ? 0 : -1), paint: (/** @type {Pad} */ g) => g.tube(-2.4, -90, 5, 6, o.color === 'green' ? M.greenLit : M.redLit, { sag: 0.4, emis: 126 }) }] : [])],
  lamp: (o) => (o.lit ? [{ x: 0, y: -87, color: o.color === 'green' ? 'crt' : 'red', radius: 90, k: 0.9 }] : []) });
function buoyBody(/** @type {Pad} */ g, /** @type {any} */ o, /** @type {number} */ a) {
  const m = o.color === 'green' ? M.green : o.color === 'yellow' ? M.yellow : g.pick(1, [M.red, M.red, M.green]), P = (/** @type {number} */ x, /** @type {number} */ y) => [x * Math.cos(a) - y * Math.sin(a), y * Math.cos(a) + x * Math.sin(a)], rod = (/** @type {number} */ x0, /** @type {number} */ y0, /** @type {number} */ x1, /** @type {number} */ y1, /** @type {number} */ w, /** @type {Mat} */ q, /** @type {Opt} */ e = {}) => g.rod(.../** @type {[number, number]} */ (P(x0, y0)), .../** @type {[number, number]} */ (P(x1, y1)), w, q, e);
  if (o.float) g.tube(-18, -20, 36, 20, m, { sag: 3, lid: by(m, 0.2) }); else { g.tube(-4, -14, 8, 14, M.ironDark, { sag: 0.6 }); g.tube(-19, -34, 38, 24, m, { sag: 3, lid: m }); g.mark(-19, -16, 38, 8, M.greenOff, { clip: (x, y) => noise(x / 3, y / 3, 3) > 0.42 }); for (let i = 0; i < 9; i++) g.ball(-16 + i * 4 + g.r(i, -1, 1), -11 - g.r(i + 9, 0, 4), 1.2, M.cream, { tone: -1 }); g.rod(-14, 0, -4, -12, 3, M.woodDark); g.rod(14, 0, 4, -12, 3, M.woodDark); }
  const b = o.float ? -20 : -34; rod(-13, b, -5, -74, 2, m); rod(13, b, 5, -74, 2, m, { tone: -0.9 }); rod(4, b + 3, 1, -74, 1.8, m, { tone: -0.3 }); for (const [y, w] of [[-48, 9], [-62, 7]]) rod(-w, y, w, y, 1.4, m); rod(-10, -46, 8, -62, 1.1, m, { tone: -0.8 });
  const c = P(0, -56); g.ball(c[0], c[1], 3.6, M.brass, { ry: 4 }); g.mark(c[0] - 3, c[1] + 3, 7, 1, M.brassDark); const t = P(0, -78); g.tube(t[0] - 7, t[1], 14, 3, M.iron, { sag: 0.6, lid: M.iron }); g.tube(t[0] - 2.4, t[1] - 12, 5, 11, M.glass, { sag: 0.4, tone: -1 }); g.tube(t[0] - 3.4, t[1] - 15, 7, 3, M.iron, { sag: 0.4 }); g.text(-4, b + 9, String(g.pick(3, ['7', '12', '3'])), M.paper, { worn: 0.1 }); g.run(9, b + 5, 12);
}

/** anchor: stands against something or lies; chain: false; state 'lying' */
K('anchor', [46, 62], (g, o) => {
  const m = g.wear > 0.5 ? M.rust : M.ironDark, c = by(m, 0.5);
  if (o.state === 'lying') { g.foot(-28, 30); g.rod(-26, -5, 22, -8, 4, c); g.path([[18, -20], [26, -13], [28, -6], [20, 0]], 4, c); g.poly([[14, -24], [23, -18], [17, -15]], c, { bevel: true }); g.ring(-29, -5, 4, 1.5, m); g.rod(-19, -11, -17, 0, 3, M.woodDark); g.chain([[-32, -3], [-38, -1], [-30, 1], [-20, 0]], 4, m); return; }
  g.foot(-14, 16); if (o.chain !== false) { g.chain([[0, -60], [8, -50], [14, -30], [13, -12], [20, -2], [32, -1], [24, 1]], 4.4, M.ironDark, { tone: 0.6 }); } g.rod(0, -52, 1, -6, 4.6, c); g.path(arc(1, -22, 20, Math.PI * 0.1, Math.PI * 0.9, 12, 20), 4.4, c); g.poly([[-24, -18], [-19, -28], [-12, -16], [-17, -15]], c, { bevel: true }); g.poly([[25, -18], [20, -28], [13, -16], [18, -15]], c, { bevel: true, tone: -0.7 }); g.pipe(-17, -51, 34, 4.4, M.woodDark); for (const x of [-15, -4, 3, 13]) g.pipe(x, -51.6, 1.6, 5.6, M.iron); g.ring(0, -58, 5, 1.7, m); g.mark(-3, -36, 4, 7, M.greenOff, { tone: -0.4 }); g.grime(4);
}, { states: ['lying'], ext: () => [-44, -68, 40, 3] });

/** net_rack: nets over a rail with corks; state 'torn': a hole with cut ends hangs in it */
K('net_rack', [84, 60], (g, o) => {
  g.foot(-38, 40); for (const x of [-37, 36]) { g.rod(x - 5, 0, x, -56, 2.6, M.woodDark); g.rod(x + 5, 0, x, -56, 2.6, M.woodDark, { tone: -0.9 }); } g.rod(-41, -54, 41, -55, 3, M.wood); const torn = o.state === 'torn', hole = (/** @type {number} */ x, /** @type {number} */ y) => torn && (x - 7) ** 2 / 130 + (y + 28) ** 2 / 190 < 0.8 + 0.5 * noise(x / 3, y / 3, 4);
  for (const [a, b, d, m] of /** @type {any[]} */ ([[-34, -3, 44, M.ropeDark], [-10, 31, 34, M.ropeBlue]])) { const H = (/** @type {number} */ x) => d + 5 * Math.sin((x - a) * 0.3) - 7 * Math.abs((x - (a + b) / 2) / (b - a)); g.plane(() => { for (let i = 0; i <= (b - a) / 3.4; i++) { const x = a + i * 3.4, h = H(x); let p = [x, -55]; for (let y = 4; y <= h; y += 4) { const n = [x + ((y / 4) & 1 ? 1.5 : -0.5) + Math.sin(i * 1.3 + y * 0.1) * 0.9, -55 + y]; if (!hole(n[0], n[1])) { g.rod(p[0], p[1], n[0], n[1], 1, m, { tone: -0.6 - 0.5 * Math.sin(i * 0.9), wear: 0 }); if ((y / 4) % 2 && i < (b - a) / 3.4) g.rod(n[0], n[1], n[0] + 2.6, n[1] + 1.4, 1, m, { tone: -1, wear: 0 }); } p = n; } } }); for (let x = a + 1; x < b; x += 6.6) g.ball(x, -54, 2.1, g.chance(Math.floor(x + 99), 0.3) ? M.red : M.cream, { ry: 1.7 }); }
  g.poly([[-36, 0], [-30, -7], [-16, -9], [-8, -5], [-3, 0]], M.ropeDark, { k: undefined, tone: 0 }); for (let i = 0; i < 9; i++) g.rod(-33 + i * 3, -1 - (i % 3), -31 + i * 3, -7 + Math.abs(i - 4) * 0.8, 1, M.rope, { same: true, tone: (i % 3) * 0.5 - 1 }); for (let i = 0; i < 4; i++) g.ball(-28 + i * 6, -7 + (i % 2) * 3, 2, M.cream); if (torn) for (let i = 0; i < 5; i++) g.rod(0 + i * 3.4, -38 + (i % 2), -1 + i * 3.6, -33, 1, M.ropeBlue, { tone: 0.6 });
}, { states: ['torn'], ext: () => [-50, -62, 50, 3] });

/** lifeboat: under its davits with a cover. state 'covered' | 'open' | 'gone' (the falls hang empty) | 'holed'; name */
K('lifeboat', [150, 96], (g, o) => {
  const gone = o.state === 'gone'; for (const x of [-52, 50]) { g.foot(x - 5, x + 6); g.tube(x - 4, -14, 8, 14, M.white, { sag: 0.5, tone: -1 }); g.path([[x, -12], [x, -74], [x + 2, -84], [x + 7, -90], [x + 13, -91]], 4, M.white, { tone: -0.9 }); g.disc(x + 13, -90, 2.6, M.ironDark); const by0 = gone ? -24 : -50; g.rod(x + 12, -88, x + 12, by0, 1, M.rope, { wear: 0 }); g.rod(x + 15, -88, x + 15, by0, 1, M.rope, { tone: -1, wear: 0 }); g.face(x + 11, by0 - 2, 5, 5, M.wood); if (gone) { g.path([[x + 12, by0 + 3], [x + 10, -10], [x + 15, -2], [x + 22, -1]], 1, M.rope); } g.ring(x, -30, 4, 2, M.rope, { ry: 6 }); }
  if (!gone) {
    g.poly([[-68, -50], [70, -50], [66, -36], [56, -24], [-50, -24], [-62, -34]], M.white, { bevel: true, dir: 'h', tone: -0.3 }); for (let i = 1; i < 5; i++) g.rod(-67 + i * 3.4, -50 + i * 5.2, 69 - i * 2.6, -50 + i * 5.2, 1, M.white, { same: true, tone: -1.3 }); g.poly([[-69, -52], [71, -52], [70, -48], [-68, -48]], M.woodDark, { bevel: true, tone: 0.6 }); g.poly([[-50, -24], [56, -24], [50, -20], [-44, -20]], M.woodDark); g.poly([[-62, -34], [-50, -24], [56, -24], [66, -36], [62, -36], [54, -28], [-49, -28], [-58, -34]], M.redDark, { same: true, tone: 0.6 });
    for (let x = -60; x < 62; x += 15) g.path(sag(x, -46, x + 15, -46, 4, 5), 1, M.rope); g.text(-44, -42, o.name ?? 'L 12', M.black, { tone: 1 }); for (const x of [-38, 36]) { g.poly([[x - 5, 0], [x + 5, 0], [x + 3, -20], [x - 3, -20]], M.woodDark, { bevel: true }); g.foot(x - 5, x + 5); }
    if (o.state === 'open' || o.state === 'holed') { g.poly([[-66, -52], [68, -52], [62, -55], [-60, -55]], M.soot); for (const x of [-34, 0, 32]) g.face(x - 4, -56, 8, 3, M.wood); g.rod(-50, -56, 20, -60, 1.8, M.woodLight); g.poly([[50, -52], [66, -52], [74, -30], [62, -28], [56, -40]], M.canvas, { tone: 0.3 }); } else { g.poly([[-68, -52], [-40, -60], [0, -64], [38, -61], [70, -52]], M.canvas, { bevel: true, n: [0, -0.4] }); for (let x = -58; x < 62; x += 11) g.rod(x, -52, x * 0.9, -58 - 4 * (1 - Math.abs(x) / 66), 1, M.canvas, { same: true, tone: -1 }); }
    if (o.state === 'holed') { g.poly([[14, -44], [22, -47], [33, -42], [36, -34], [25, -30], [18, -34]], M.black); for (const [x, y, u, v] of [[14, -44, 21, -42], [34, -40, 28, -38], [20, -33, 24, -37]]) g.rod(x, y, u, v, 1.6, M.woodLight); } g.run(-20, -48, 12); g.run(45, -48, 9);
  }
}, { states: ['open', 'gone', 'holed'], ext: () => [-78, -98, 82, 3], mark: (o) => [o.x, o.y - 46], cast: [120, 54, 30] });

/** coil_of_rope: a coil on the floor; big; state 'loose': it runs off */
K('coil_of_rope', [34, 14], (g, o) => {
  const r = o.big ? 17 : 12, m = g.pick(1, [M.rope, M.ropeDark, M.ropeBlue]); g.foot(-r, r); const n = o.big ? 5 : 4, y = -n * 2.6 - 2.8; g.plane(() => { for (let i = 0; i < n; i++) { const x = g.r(i, -0.9, 0.9); g.tube(-r + x, -5.4 - i * 2.6, r * 2, 2.8, by(m, 0, 'plain'), { sag: 3, dir: 'h', tone: (i & 1) * 0.5 - 0.2 }); g.tube(-r + x, -3.4 - i * 2.6, r * 2, 0.8, m, { sag: 3, dir: 'h', tone: -2.4 }); } }); g.disc(0, y, r, m, { ry: 3.4, tone: 0.4, flat: true }); g.ring(0, y, r - 2, 1, m, { ry: 2.6, tone: -1.3 }); g.disc(0, y, r - 6, M.black, { ry: 1.2, flat: true }); g.path(o.state === 'loose' ? [[r - 3, y], [r + 4, -5], [r + 12, -1], [r + 24, 0], [r + 32, -1]] : [[r - 3, y], [r + 2, y + 5], [r + 1, -2], [r + 7, 0]], 2.2, m);
}, { states: ['loose'], ext: () => [-24, -20, 52, 3] });

/** mooring_post: a mooring post with a rope round it; rope: false; state 'parted': the rope has snapped */
K('mooring_post', [24, 24], (g, o) => { const m = g.pick(1, [M.ironDark, M.iron, M.redDark]); g.foot(-9, 10); g.tube(-9, -4, 18, 4, m, { sag: 1.4, lid: m }); g.tube(-5.5, -19, 11, 16, m, { sag: 1 }); g.tube(-8, -23, 16, 5, m, { sag: 1.6, lid: m }); if (o.rope !== false) { for (let i = 0; i < 3; i++) g.tube(-6.6, -14 + i * 3, 13.2, 2.8, M.rope, { sag: 1.2, dir: 'h' }); g.path(o.state === 'parted' ? [[6, -8], [12, -3], [22, -1], [27, -3]] : [[6, -11], [20, -7], [38, -5]], 2.6, M.rope); if (o.state === 'parted') for (const y of [-6, -3, -1]) g.rod(27, -3, 31, y, 1, M.rope, { tone: 0.6 }); } g.mark(-3, -22, 7, 1, M.cream, { tone: -1 }); g.grime(3); }, { states: ['parted'], ext: () => [-14, -28, 42, 3], seat: [0, -23] });

/** lobster_pots: lath pots with round backs, a stack with one on its side; n 1..4; state 'crushed' */
K('lobster_pots', [66, 46], (g, o) => {
  const pot = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ s, bad = false) => { const w = 28, h = bad ? 11 : 19, m = g.pick(s, [M.deal, M.greywood, M.wood]), pts = arc(x, y - h * 0.45, w / 2, Math.PI, TAU, 10, h * 0.55); g.poly([...pts, [x + w / 2, y], [x - w / 2, y]], M.black, { tone: 0.6 }); g.disc(x + 2, y - h * 0.45, 4.6, M.ropeDark, { tone: -1.4 }); for (let i = 0; i < 6; i++) { const a = (i / 6) * TAU; g.rod(x + 2 + Math.cos(a) * 3, y - h * 0.45 + Math.sin(a) * 3, x + 2 + Math.cos(a) * 9, y - h * 0.45 + Math.sin(a) * h * 0.4, 1, M.ropeDark, { tone: -0.5, wear: 0 }); } for (let i = 0; i < 6; i++) { const q = y - 2.4 - i * (h - 3) / 5.4, c = Math.min(1, (y - q - h * 0.45) / (h * 0.55)), hw = q > y - h * 0.45 ? w / 2 : (w / 2) * Math.sqrt(Math.max(0, 1 - c * c)); if (bad && i === 2) continue; g.face(x - hw, q, hw * 2, 1.7, m, { tone: g.r(s * 9 + i, -0.5, 0.5) }); } for (const d of [-0.94, 0, 0.94]) { const e = d * w / 2; g.rod(x + e, y, x + e, y - (d ? h * 0.5 : h), 1.8, m, { tone: 0.5 }); } g.path(pts, 1.8, m, { tone: 0.5 }); g.face(x - w / 2 - 1, y - 1.6, w + 2, 1.8, m, { tone: -0.3 }); };
  const n = o.n ?? 3; g.foot(-31, 32); if (n > 1) pot(16, 0, 2); pot(-15, 0, 1, o.state === 'crushed'); if (n > 2) pot(o.state === 'crushed' ? 14 : -3, -20, 3); if (n > 3) pot(1, -40, 4); g.ball(33, -3, 3.4, M.red, { ry: 4 }); g.ball(-32, -2.6, 2.8, M.yellow); g.path([[33, -6], [27, -12], [20, -16], [14, -24]], 1.1, M.ropeBlue); g.poly([[-26, 0], [-20, -2], [-8, -1], [-4, 1]], M.greenOff, { tone: -0.4 });
}, { states: ['crushed'], ext: (o) => [-44, -66, 44, 3] });

/** oars: a pair leaning on a wall, one crossed; state 'broken' */
K('oars', [26, 84], (g, o) => { const oar = (/** @type {number} */ x0, /** @type {number} */ x1, /** @type {number} */ h, /** @type {Mat} */ m, t = 0) => { const L = (/** @type {number} */ q) => [x0 + (x1 - x0) * q, -h * q], a = L(0), b = L(0.7), c = L(1); g.rod(a[0], a[1], b[0], b[1], 1.9, m, { tone: t }); g.poly([[b[0] - 1, b[1]], [b[0] + 1, b[1]], [c[0] + 2.6, c[1] + 4], [c[0] + 1.6, c[1]], [c[0] - 2, c[1]], [c[0] - 2.6, c[1] + 4]], m, { bevel: true, tone: t }); const d = L(0.9), e = L(0.34); g.mark(d[0] - 3, d[1], 7, 4, M.red, { tone: 0.3 }); g.rod(e[0], e[1], L(0.38)[0], L(0.38)[1], 3, M.leather); }; g.foot(-10, 12); oar(-9, 2, 82, M.woodLight); if (o.state === 'broken') { g.rod(10, 0, 5, -36, 1.9, M.deal); g.poly([[4, -36], [5.4, -42], [6, -37], [7.4, -40], [6.6, -35]], M.woodLight); g.rod(-6, -1, 18, -1.4, 1.9, M.deal); } else oar(10, -4, 79, M.deal, -0.4); }, { states: ['broken'], cast: 0 });

/** harpoon_rack: harpoons, a flensing spade, a line tub. gone: index that is missing */
K('harpoon_rack', [58, 76], (g, o) => { g.foot(-26, 27); for (const y of [-56, -16]) { g.face(-27, y, 54, 4, M.woodDark); } g.face(-28, -62, 3, 62, M.woodDark); g.face(25, -62, 3, 62, M.woodDark); for (let i = 0; i < 5; i++) { if (i === (o.gone ?? 3)) { g.face(-18 + i * 9 - 1, -57, 3, 3, M.black); continue; } const x = -18 + i * 9, h = 68 + g.r(i, -2, 5); g.rod(x, -1, x, -h + 14, 1.9, M.wood); g.rod(x, -h + 14, x, -h, 1.3, M.steel); if (i === 2) { g.poly([[x - 4, -h + 8], [x + 4, -h + 8], [x + 3, -h - 2], [x - 3, -h - 2]], M.steel, { bevel: true }); } else g.poly([[x, -h - 5], [x + 3.4, -h + 3], [x, -h + 1], [x - 3.4, -h + 3]], M.steel, { tone: i & 1 ? 0.5 : 0 }); g.face(x - 1.6, -54, 3.4, 1.4, M.rope); } g.tube(-10, -12, 22, 12, M.wood, { lid: M.ropeDark, sag: 1.6 }); g.tube(-10.4, -8, 22.8, 1.6, M.iron, { sag: 1.6 }); g.ring(1, -12, 8, 1.6, M.rope, { ry: 1.5 }); g.grime(4); }, { ext: () => [-34, -84, 34, 3] });

/** lifering_post: a post with a life ring and a line. state 'gone': only the hook; name on the ring */
K('lifering_post', [26, 58], (g, o) => { g.foot(-3, 4); g.tube(-2.4, -56, 5, 56, g.pick(1, [M.white, M.greywood]), { sag: 0.3, tone: -0.6 }); g.face(-9, -54, 18, 4, M.red, { tone: -0.2 }); if (o.state !== 'gone') { g.ring(0, -38, 11, 4.4, M.red, { ry: 11.5 }); for (let i = 0; i < 4; i++) { const a = 0.8 + i * (Math.PI / 2); g.rod(Math.cos(a) * 7, -38 + Math.sin(a) * 7.4, Math.cos(a) * 10.4, -38 + Math.sin(a) * 11, 4, M.white, { flat: true }); } g.path(arc(0, -38, 12, 0.9, 2.3, 5, 14), 1, M.rope); } else g.rod(0, -50, 3, -46, 1.6, M.steel); g.path([[3, -48], [6, -26], [3, -14], [7, -6]], 1.1, M.rope); g.ring(4, -16, 4, 1.8, M.rope, { ry: 5 }); g.grime(5); }, { states: ['gone'] });

/** rowing_boat: keel up on trestles, or on the strand: state 'upturned' | 'beached' | 'holed' */
K('rowing_boat', [118, 42], (g, o) => {
  const m = g.pick(1, [M.hull, M.greywood, M.white, M.red, M.green]); if (o.state === 'beached' || o.state === 'holed') { g.foot(-40, 42); g.poly([[-56, -24], [-50, -27], [0, -20], [44, -23], [56, -30], [50, -9], [36, 0], [-38, 0], [-50, -10]], m, { bevel: true, dir: 'h' }); for (let i = 1; i < 4; i++) g.path([[-55 + i * 3, -24 + i * 6], [0, -20 + i * 5.4], [54 - i * 3, -27 + i * 7]], 1, m, { same: true, tone: -1.3 }); g.path([[-56, -25], [-50, -27], [0, -20.6], [44, -24], [56, -31]], 2.4, M.wood); g.poly([[-46, -28], [0, -21], [42, -25], [30, -29], [0, -26], [-36, -30]], M.soot); for (const x of [-20, 10]) g.face(x, -27, 8, 3, M.wood); g.text(20, -16, o.name ?? g.pick(4, ['EILA', 'TERN', 'SKUA']), M.paper, {}); if (o.state === 'holed') { g.poly([[-28, -14], [-18, -17], [-10, -12], [-12, -5], [-24, -4]], M.black); g.rod(-28, -13, -20, -11, 1.5, M.woodLight); g.rod(-10, -10, -16, -9, 1.5, M.woodLight); } g.grime(6, M.sand); return; }
  for (const x of [-32, 30]) { g.foot(x - 8, x + 8); g.rod(x - 7, 0, x, -16, 2.6, M.woodDark); g.rod(x + 7, 0, x, -16, 2.6, M.woodDark, { tone: -0.8 }); g.face(x - 9, -18, 18, 3, M.woodDark); } g.poly([[-56, -18], [-50, -27], [-34, -35], [0, -39], [34, -36], [50, -28], [56, -18]], m, { bevel: true, dir: 'h', n: [0, -0.3] }); for (let i = 1; i < 4; i++) g.path([[-55 + i * 2.4, -18 - i * 2.4], [-30, -19 - i * 4.4], [0, -19.6 - i * 5], [30, -19 - i * 4.6], [55 - i * 2.4, -18 - i * 2.6]], 1, m, { same: true, tone: -1.3 }); g.path([[-52, -26], [-34, -36], [0, -40.4], [34, -37], [52, -27]], 2, M.woodDark); g.face(-57, -19, 114, 2.4, M.wood); tin(g, 48, 0, 8, 9, M.redDark); { const x = g.r(6, -18, 6); g.face(x, -33, 13, 8, M.canvas, { same: true, tone: -0.5, n: [0, -0.3] }); g.mark(x, -25.6, 13, 1, M.canvas, { tone: -1.6 }); for (let i = 0; i < 4; i++) { g.mark(x + 1 + i * 3.6, -32, 1, 1, M.brass); g.mark(x + 1 + i * 3.6, -27, 1, 1, M.brass); } g.run(x + 18, -33, 12, M.soot); }   // (a tarred patch with its tacks)
}, { states: ['beached', 'holed'], ext: () => [-64, -46, 64, 3], seat: [0, -40] });

/** deck_hatch: coaming with a cover. state: 'shut' | 'open' (a light or the dark below) | 'forced'; lit: light comes up */
K('deck_hatch', [64, 34], (g, o) => {
  const open = o.state === 'open', forced = o.state === 'forced', m = g.pick(1, [M.grey, M.hull, M.white]); g.foot(-30, 31);
  if (open || forced) {
    // the lid stands up behind on its hinges and shows its ribs; before it the hole, with the heads of the ladder in it
    const k = forced ? 5 : 0, lid = [[-25, -20], [25, -20 - k], [22 + k, -47 - k], [-22 + k, -48]]; g.poly(lid, m, { bevel: true, tone: -1.3, n: [0, 0.35] }); g.path([lid[0], lid[3], lid[2], lid[1]], 2.2, m, { tone: 0.4 }); for (const x of [-9, 8]) g.rod(x, -21, x + k, -46, 2, m, { tone: -0.4 }); g.rod(-23, -34, 23 + k, -34 - k, 2, m, { tone: -0.2 }); g.wheel(k * 0.5, -33, 5, M.ironLight, { spokes: 4, w: 1.3, a: 0.2 });
    g.poly([[-30, -10], [30, -10], [25, -21], [-25, -21]], m, { tone: 1, n: [0, -0.8] }); g.poly([[-27, -11], [27, -11], [23, -20], [-23, -20]], M.black, { n: [0, 0] });
    if (open && o.lit) { g.poly([[-25, -14.6], [25, -14.6], [23, -20], [-23, -20]], M.lampOff, { emis: 46, tone: -2.6 }); g.poly([[-18, -16], [20, -16], [18, -20], [-16, -20]], M.lampOff, { emis: 70, tone: -1.4 }); g.mark(-9, -20, 20, 1.4, M.lamp, { emis: 100, tone: -1 }); }
    for (const x of [-12, -3]) g.path([[x, -11], [x, -24], [x + 1, -27], [x + 3, -27]], 1.5, M.ironLight); g.rod(-12, -15, -3, -15, 1.4, M.ironLight);
    if (!forced) for (const s of [-1, 1]) g.rod(s * 28, -11, s * 23, -36, 1.6, M.steel, { tone: -0.4 });
    g.face(-30, -10, 60, 10, m, { tone: -0.2 }); if (forced) for (const x of [-20, -5, 12]) g.poly([[x, -10], [x + 1, -15], [x + 3, -12], [x + 5, -16], [x + 7, -10]], m, { tone: 1 });
  } else { g.box(-30, -13, 60, 13, m, { top: 5, tone: -0.2 }); g.wheel(0, -18, 6, M.ironLight, { ry: 2, spokes: 4, w: 1.3 }); for (const x of [-22, 20]) g.face(x, -15, 4, 4, M.iron); }
  g.bolts([[-27, -7], [-9, -7], [8, -7], [26, -7]]); g.run(-14, -9, 7); g.run(18, -9, 6); g.grime(3);
}, { states: ['open', 'forced'], ext: () => [-34, -58, 38, 3], lamp: (o) => (o.lit && o.state === 'open' ? [{ x: 0, y: -24, color: 'lamp', radius: 70, k: 1 }] : []) });

/** capstan: ship's capstan with bars; state 'bare' */
K('capstan', [66, 38], (g, o) => { g.foot(-14, 15); g.tube(-14, -5, 28, 5, M.ironDark, { sag: 1.8, lid: M.iron }); g.tube(-9, -26, 18, 22, M.woodDark, { sag: 1.4, tone: 0.5 }); for (let i = 0; i < 5; i++) g.face(-9 + i * 4.2, -25, 1.4, 21, M.wood); for (let i = 0; i < 3; i++) g.tube(-10, -13 + i * 2.8, 20, 2.6, M.rope, { sag: 1.6, dir: 'h' }); if (o.state !== 'bare') { g.rod(0, -31, -32, -33, 2.4, M.woodLight); g.rod(0, -31, 31, -28, 2.4, M.woodLight, { tone: -0.5 }); } g.tube(-13, -35, 26, 9, M.wood, { sag: 1.8, lid: M.wood }); for (const x of [-8, 0, 7]) g.face(x - 1, -32, 3, 3, M.black); g.tube(-13.4, -36, 26.8, 1.6, M.brass, { sag: 1.8 }); g.path([[9, -7], [22, -3], [34, -1]], 2.2, M.rope); g.grime(3); }, { states: ['bare'], ext: () => [-38, -42, 40, 3] });

/** foghorn: a trumpet on its stand over an air vessel. state 'on': a lamp, the mouth trembles */
K('foghorn', [66, 60], (g, o) => { const m = g.pick(1, [M.red, M.black, M.grey]), c = m === M.black ? M.ironDark : m; g.foot(-24, 24); g.pipe(-26, -20, 44, 17, M.iron); g.disc(-26, -11.5, 3, M.iron, { ry: 8.5 }); g.face(-20, -4, 5, 4, M.ironDark); g.face(8, -4, 5, 4, M.ironDark); g.tube(-8, -44, 5, 25, M.copper, { sag: 0 }); dial(g, 6, -25, 4, o.state === 'on' ? 0.7 : 0.1); g.pipe(-10, -48, 12, 6, M.brass); g.poly([[0, -48], [0, -42], [14, -40], [26, -35], [32, -28], [32, -62], [26, -55], [14, -50]], c, { bevel: true }); g.poly([[2, -47], [14, -49], [26, -54], [31, -60], [31, -56], [24, -50], [12, -46]], c, { same: true, tone: 1 }); g.disc(32, -45, 4, M.soot, { ry: 17 }); g.ring(32, -45, 4.6, 1.2, c, { ry: 17.6, tone: 0.6 }); g.rod(12, -41, 10, -20, 2, M.iron); g.wheel(-14, -28, 4, M.red, { spokes: 4, w: 1.2 }); g.grime(4); }, { states: ['on'], mark: (o) => [o.x + (o.flip ? -32 : 32), o.y - 45], ext: () => [-34, -68, 42, 3] });

// ==== building site, road, moving goods ==============================================================================================
/** tall_ladder: leans on a wall. high (design px), lean; state 'down' (it lies) | 'broken' (rungs out) */
K('tall_ladder', [30, 110], (g, o) => {
  const h = o.high ?? 104, d = o.lean ?? 16, m = o.metal ? M.steel : g.pick(1, [M.wood, M.deal, M.greywood]), bad = o.state === 'broken'; if (o.state === 'down') { g.foot(-h / 2, h / 2); g.rod(-h / 2, -4.6, h / 2, -5, 1.8, m, { tone: -1 }); for (let x = -h / 2 + 5; x < h / 2; x += 9) g.rod(x, -1, x + 2.4, -4.6, 1.5, m, { tone: -0.5 }); g.rod(-h / 2 - 2, -1, h / 2 - 2, -1.2, 2.2, m); return; }
  g.foot(-9, 8); g.rod(-8, 0, d - 7, -h, 2, m); g.rod(7, 0, d + 6, -h, 2, m, { tone: -0.5 }); for (let y = 8, i = 0; y < h - 2; y += 9, i++) { const x = (d * y) / h; if (bad && (i === 3 || i === 6)) { g.rod(-7 + x, -y, -3 + x, -y + 2, 1.4, m); if (i === 3) g.rod(6 + x, -y, 4 + x, -y + 5, 1.4, m); continue; } g.rod(-7 + x, -y, 6 + x, -y + (i % 4 === 2 ? 0.8 : 0), 1.5, m, { tone: 0.3 }); } if (!o.metal) { g.face(d * 0.5 - 9, -h * 0.5, 2.4, 3, M.rope); g.mark(-7, -4, 3, 4, M.cream); }
}, { states: ['down', 'broken'], ext: (o) => [-(o.state === 'down' ? (o.high ?? 104) / 2 + 4 : 14), -(o.high ?? 104) - 3, Math.max((o.lean ?? 16) + 12, (o.state === 'down' ? (o.high ?? 104) / 2 + 4 : 14)), 3], cast: 0 });

/** step_ladder: with a tin on its top; state 'folded' leans */
K('step_ladder', [38, 62], (g, o) => { const m = g.pick(1, [M.deal, M.wood, M.steel]); g.foot(-17, 18); if (o.state === 'folded') { g.rod(-6, 0, 2, -62, 2.6, m); g.rod(6, 0, 13, -62, 2.6, m, { tone: -0.5 }); for (let y = 10; y < 60; y += 11) g.face(-5 + y * 0.12, -y, 13, 2.4, m); return; } g.rod(14, 0, 3, -56, 2, m, { tone: -1.2 }); g.rod(20, 0, 8, -56, 2, m, { tone: -1.4 }); g.rod(17, -14, 11, -14, 1.2, m, { tone: -1.4 }); g.rod(-16, 0, -5, -58, 2.6, m); g.rod(0, 0, 7, -58, 2.6, m, { tone: -0.4 }); for (let i = 0; i < 4; i++) { const y = 11 + i * 12; g.box(-15 + y * 0.19, -y, 15 - i * 0.8, 2.4, m, { top: 1.6 }); } g.box(-9, -60, 20, 3, m, { top: 2 }); tin(g, 0, -61, 8, 8, g.pick(4, [M.cream, M.red, M.blue])); g.rod(-6, -62, -1, -62.6, 1.4, M.wood); g.mark(-10, -36, 2, 5, M.cream); g.grime(3); }, { states: ['folded'] });

/** barricade: a striped trestle with a lamp that blinks slowly. text; state 'down' ; lit: false */
K('barricade', [66, 42], (g, o) => {
  const stripes = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h) => { g.face(x, y, w, h, M.white, { tone: -0.3 }); for (let i = -1; i < w / 11; i++) g.poly([[x + i * 11, y + h], [x + i * 11 + 5.5, y + h], [x + i * 11 + 5.5 + h * 0.8, y], [x + i * 11 + h * 0.8, y]], M.red, { same: true, clip: (px) => px >= x && px < x + w }); };
  if (o.state === 'down') { g.foot(-34, 34); g.rod(-30, -2, -12, -12, 2.4, M.yellow); stripes(-32, -8, 62, 7); g.rod(10, -2, 26, -13, 2.4, M.yellow); g.disc(36, -3, 3, M.redOff); return; }
  g.foot(-30, -18); g.foot(18, 30); for (const x of [-26, 22]) { g.rod(x + 1, -36, x + 9, -1, 2, M.yellow, { tone: -1 }); g.rod(x + 1, -36, x - 6, -1, 2.4, M.yellow); } stripes(-33, -34, 66, 8); stripes(-32, -20, 64, 6); if (o.text) { const t = String(o.text), w = textW(t) + 6; g.face(-w / 2, -32, w, 11, M.yellow, { wear: 0.2 }); g.text(-w / 2 + 3, -29, t, M.black); } g.face(-26, -38, 6, 4, M.yellow); g.disc(-23, -41, 3.4, M.redOff); for (const x of [-26, 22]) g.poly([[x - 8, 0], [x - 7, -4], [x + 4, -4], [x + 5, 0]], M.sack, { bevel: true, tone: -0.4 }); g.grime(4);
}, { states: ['down'], ext: () => [-40, -50, 42, 3], live: (o) => (o.lit === false || o.state === 'down' ? [] : [{ n: 1, at: (/** @type {number} */ t) => (t % 2.4 < 1.2 ? 0 : -1), paint: (/** @type {Pad} */ g) => g.disc(-23, -41, 3.4, M.redLit, { emis: 110 }) }]) });

/** road_cones: cones, one knocked over; n 1..4 */
K('road_cones', [60, 22], (g, o) => { const n = o.n ?? 3; for (let i = 0; i < n; i++) { const x = -n * 9 + 9 + i * 18 + g.r(i, -3, 3); if (i === 1 && n > 2) { g.foot(x - 10, x + 8); g.poly([[x - 11, -4], [x - 11, -2.4], [x + 6, 0], [x + 6, -9]], M.orange, { bevel: true }); g.poly([[x - 5, -5.6], [x - 1, -6.6], [x - 1, -1], [x - 5, -1.6]], M.white, { same: true }); g.face(x + 6, -11, 2, 11, M.orange, { tone: -0.5 }); continue; } g.foot(x - 7, x + 7); g.face(x - 7, -2, 14, 2, M.orange, { tone: -0.6 }); g.poly([[x - 5, -2], [x - 1.2, -20], [x + 1.2, -20], [x + 5, -2]], M.orange); g.poly([[x - 3.6, -8], [x - 2.4, -14], [x + 2.4, -14], [x + 3.6, -8]], M.white, { same: true }); g.poly([[x + 1, -20], [x + 1.2, -20], [x + 5, -2], [x + 2, -2]], M.orange, { same: true, tone: -1.4, clip: (px, py) => !(py > -14 && py < -8) }); } g.grime(3); });

/** sandbags: a wall of bags; rows, n; state 'breached' */
K('sandbags', [84, 30], (g, o) => { const rows = o.rows ?? 4, n = o.n ?? 6; g.foot(-n * 7, n * 7); for (let r = 0; r < rows; r++) for (let i = 0; i < n - (r & 1); i++) { const x = -n * 7 + 7 + i * 14 + (r & 1) * 7 + g.r(r * 9 + i, -1, 1); if (o.state === 'breached' && r > 0 && Math.abs(x - 6) < 15 - r) continue; if (r === rows - 1 && g.chance(r * 7 + i, 0.3)) continue; sackLying(g, x, -r * 6.4, 15.4, 7.6, r * 11 + i, g.chance(r * 5 + i + 9, 0.16) ? M.canvas : M.sack); } if (o.state === 'breached') { sackLying(g, 2, 0, 15, 7, 3); pile(g, 14, 0, 20, 4, 'sand'); } g.grime(4); }, { states: ['breached'], ext: (o) => [-(o.n ?? 6) * 7 - 4, -(o.rows ?? 4) * 7 - 4, (o.n ?? 6) * 7 + 6, 3], seat: [0, -26] });

/** cement_mixer: state 'on': the drum turns */
K('cement_mixer', [46, 52], (g, o) => { const m = g.pick(1, [M.orange, M.yellow, M.blue]); g.foot(-17, 18); g.rod(-12, 0, -2, -24, 2.4, m, { tone: -1 }); g.rod(14, 0, 2, -24, 2.4, m, { tone: -1 }); g.rod(-15, -6, 14, -6, 2, m, { tone: -0.6 }); g.box(-20, -26, 12, 13, m, { top: 1.4 }); g.wheel(13, -6, 6, M.ironDark, { spokes: 6, w: 1.8 }); if (o.state !== 'on') mixDrum(g, m, 0); g.poly([[-8, 0], [-2, -3], [10, -2], [20, 0]], M.ash, { n: [0, -0.5] }); g.rod(21, 0, 24, -42, 1.7, M.wood); g.poly([[17, 0], [25, 0], [24, -9], [19, -9]], M.steel); g.grime(6, M.ash); }, { states: ['on'], ext: () => [-28, -60, 30, 3], live: (o) => (o.state === 'on' ? [{ n: 4, at: (/** @type {number} */ t) => tick(t, 6) % 4, paint: (/** @type {Pad} */ g, /** @type {number} */ i) => mixDrum(g, g.pick(1, [M.orange, M.yellow, M.blue]), i) }] : []) });
function mixDrum(/** @type {Pad} */ g, /** @type {Mat} */ m, /** @type {number} */ i) { g.poly([[-12, -24], [4, -18], [17, -30], [21, -44], [8, -50], [-6, -42], [-14, -33]], m, { bevel: true }); g.poly([[-12, -32], [-6, -41], [8, -49], [14, -47], [0, -37], [-9, -27]], m, { same: true, tone: 1 }); g.poly([[4, -18], [17, -30], [21, -44], [17, -45], [12, -31], [0, -20]], m, { same: true, tone: -1.2 }); g.poly([[8, -51], [22, -45], [20, -41], [7, -47]], M.soot); g.path([[-10, -26], [0, -33], [5, -47]], 1.6, m, { tone: -0.9 }); for (let q = 0; q < 2; q++) { const u = ((q * 2 + i) % 4) / 4; g.mark(-4 + u * 16, -38 + u * 15, 3, 3, M.ash, { tone: 1 }); } g.mark(-8, -36, 5, 5, M.ash, { clip: (x, y) => noise(x / 2, y / 2, 5) > 0.5 }); }

/** jackhammer: a breaker with its hose and a small compressor; state 'on' */
K('jackhammer', [78, 44], (g, o) => { const m = g.pick(1, [M.yellow, M.orange, M.blue]); g.foot(-34, 8); g.box(-33, -30, 38, 22, m, { top: 3, side: 2 }); for (let i = 0; i < 5; i++) g.mark(-29, -26 + i * 3, 13, 1.4, M.black); dial(g, -5, -22, 3.6, o.state === 'on' ? 0.6 : 0); g.disc(-23, -6, 6, M.rubber); g.disc(-23, -6, 2.4, M.steel); g.face(-1, -8, 3, 8, M.iron); g.rod(5, -12, 14, -4, 2, M.iron); g.path([[4, -16], [14, -8], [18, -2], [26, -1], [32, -6], [32, -24], [30, -30]], 1.8, M.rubber, { tone: 1 }); if (o.state !== 'on') breaker(g, 0); g.poly([[20, 0], [25, -3], [32, -2], [38, -3], [42, 0]], M.concrete); g.grime(4); }, { states: ['on'], ext: () => [-40, -50, 46, 3], live: (o) => (o.state === 'on' ? [{ n: 2, at: (/** @type {number} */ t) => tick(t, 12) & 1, paint: (/** @type {Pad} */ g, /** @type {number} */ i) => breaker(g, i) }] : []) });
function breaker(/** @type {Pad} */ g, /** @type {number} */ d) { g.rod(31, -14 - d, 31, -1, 1.8, M.steel); g.tube(28, -34 - d, 6.4, 20, M.yellow, { sag: 0.4, tone: -0.4 }); g.tube(27, -18 - d, 8.4, 4, M.ironDark, { sag: 0.4 }); g.rod(22, -36 - d, 40, -36 - d, 2.4, M.black, { tone: 1 }); g.rod(31, -36 - d, 31, -33 - d, 4, M.ironDark); }

/** scaffold: a bay or two of tube with boards, a ladder, a sheet. bays, lifts (storeys); state 'collapsed' */
K('scaffold', [120, 130], (g, o) => {
  const n = o.bays ?? 2, L = o.lifts ?? 2, w = 56, h = 62, x0 = -n * w / 2; if (o.state === 'collapsed') { g.foot(-50, 52); for (let i = 0; i < 9; i++) { const x = -48 + i * 10; g.rod(x, -g.r(i, 0, 4), x + g.r(i + 9, 20, 46), -g.r(i + 20, 10, 44), 2, i % 3 ? M.steel : M.rust, { tone: (i % 3) * 0.5 - 0.7 }); } for (let i = 0; i < 4; i++) g.rod(-40 + i * 20, -3 - i * 4, -4 + i * 22, -14 + i * 3, 3.2, M.deal, { flat: true, tone: -0.4 * i }); g.poly([[-20, 0], [-10, -20], [14, -26], [36, -12], [48, 0]], M.tarp, { bevel: true }); return; }
  for (const back of [1, 0]) for (let i = 0; i <= n; i++) { const x = x0 + i * w + back * 5; if (!back) g.foot(x - 3, x + 3); g.rod(x, -back * 3, x, -L * h - 14, 2, M.steel, { tone: back ? -1.5 : 0.2 }); if (!back) g.face(x - 3, -1.4, 6, 1.4, M.iron); }
  for (let l = 1; l <= L; l++) { const y = -l * h; g.rod(x0 - 4, y + 5, -x0 + 4, y + 5, 1.8, M.steel); for (let i = 0; i < n * 2; i++) g.face(x0 - 3 + i * w / 2, y, w / 2 + 4 - (i % 2) * 3, 2.6, g.chance(l * 9 + i, 0.3) ? M.greywood : M.deal, { dir: 'h' }); g.rod(x0, y - 13, -x0, y - 13, 1.4, M.steel, { tone: -0.3 }); for (let i = 0; i <= n; i++) g.face(x0 + i * w - 2, y + 4, 4, 3, M.iron); } g.rod(x0, 0, x0 + w, -h, 1.5, M.steel, { tone: -0.8 }); if (n > 1) g.rod(x0 + w * 2, -h, x0 + w, -h * 2, 1.5, M.steel, { tone: -0.8 });
  g.rod(-x0 - 22, 0, -x0 - 10, -h - 10, 1.6, M.wood); g.rod(-x0 - 12, 0, -x0 - 1, -h - 10, 1.6, M.wood); for (let q = 7; q < h + 6; q += 8) g.rod(-x0 - 22 + q * 0.17, -q, -x0 - 12 + q * 0.16, -q, 1.2, M.wood); if (o.sheet !== false) { const y = -L * h - 13; g.poly([[x0, y], [x0 + w * 0.9, y + 2], [x0 + w * 0.84, y + 42], [x0 + w * 0.6, y + 50], [x0 + w * 0.3, y + 44], [x0 + 2, y + 52]], M.tarp, { tone: 0.3 }); for (const q of [0.2, 0.45, 0.7]) g.rod(x0 + w * q, y + 2, x0 + w * q - 2, y + 44, 1.4, M.tarp, { same: true, tone: -1.1 }); } pail(g, x0 + w * 1.3, -h, 9, 9, M.black, null); g.rod(x0 + w * 1.3, -h - 14, x0 + w * 1.3, -L * h - 10, 1, M.rope);
}, { states: ['collapsed'], ext: (o) => [-(o.bays ?? 2) * 28 - 14, -(o.lifts ?? 2) * 62 - 18, (o.bays ?? 2) * 28 + 20, 3], cast: 0 });

/** site_barrow: a barrow with its load: load 'none' | 'bricks' | 'sand' | 'salt' | 'coal' | 'straw'; state 'tipped' */
K('site_barrow', [58, 32], (g, o) => { const m = g.pick(1, [M.green, M.galv, M.redDark, M.rust]), load = o.load ?? 'sand'; if (o.state === 'tipped') { g.foot(-16, 18); g.poly([[-18, 0], [-15, -22], [15, -25], [18, 0]], m, { bevel: true }); g.rod(-14, -14, -14, -28, 2, M.woodDark); g.rod(12, -16, 13, -29, 2, M.woodDark); g.disc(0, -27, 6, M.rubber); g.disc(0, -27, 2.4, M.steel); pile(g, 26, 0, 22, 5, load); return; } g.foot(-10, -4); g.foot(17, 24); g.rod(20, -6, -28, -19, 2.2, M.wood, { tone: -1 }); if (load !== 'none') { if (load === 'bricks') for (let i = 0; i < 9; i++) g.box(-12 + (i % 5) * 6, -24 - Math.floor(i / 5) * 4, 6, 4, M.brick, { k: undefined, top: 1, tone: (i % 3) * 0.5 - 0.5 }); else pile(g, 4, -20, 32, 10, load); } g.poly([[-16, -21], [24, -23], [16, -9], [-7, -9]], m, { bevel: true }); g.face(-17, -23, 42, 2.2, m, { tone: 0.7 }); g.rod(22, -6, -29, -17, 2.4, M.wood); g.rod(-29, -17, -33, -16.6, 3, M.black, { tone: 1 }); g.rod(-4, -12, -8, -1, 2, M.iron); g.rod(-8, -1, -4, -1, 2, M.iron); g.disc(21, -6, 6, M.rubber); g.wheel(21, -6, 4.4, M.steel, { spokes: 5, w: 1 }); g.grime(4, M.soil); }, { states: ['tipped'], ext: () => [-38, -40, 40, 3] });

/** shovels: tools that lean together: a shovel, a pick, a rake, a spade; state 'pulled': the spade is gone */
K('shovels', [40, 62], (g, o) => { g.foot(-14, 16); g.rod(-12, -12, -2, -58, 1.8, M.wood); g.poly([[-18, -13], [-8, -11], [-9, -2], [-14, 0], [-18, -3]], M.steel, { bevel: true }); g.mark(-17, -5, 8, 5, M.soil); g.rod(2, 0, 4, -56, 2, M.woodLight, { tone: -0.3 }); g.path([[-8, -50], [-2, -55], [4, -57], [11, -55], [17, -49]], 2.2, M.iron); g.rod(14, 0, 9, -52, 1.6, M.wood, { tone: -0.6 }); g.face(7, -3, 14, 2, M.iron); for (let i = 0; i < 6; i++) g.face(7 + i * 2.5, -2, 1, 3, M.iron); if (o.state !== 'pulled') { g.rod(-3, -14, 0, -42, 1.8, M.woodLight); g.rod(-3, -43, 4, -42, 1.8, M.woodLight); g.face(-7, -14, 8, 13, M.steel); g.mark(-7, -4, 8, 4, M.soil); } }, { states: ['pulled'], ext: () => [-24, -66, 28, 3], cast: 0 });

/** conveyor: a belt on rollers with goods that ride on it. len; goods 'crates' 'coal' 'bags' 'none'; state 'on' | 'off' | 'jammed'; speed px/s */
K('conveyor', [170, 34], (g, o) => { const L = o.len ?? 170; for (let x = -L / 2 + 8; x < L / 2; x += 38) { g.foot(x - 3, x + 4); g.face(x, -20, 3, 20, M.iron); g.rod(x + 1, -3, x + 12, -18, 1.4, M.iron, { tone: -0.8 }); } for (let x = -L / 2 + 14; x < L / 2 - 6; x += 12) g.disc(x, -18, 2, M.steel, { tone: -0.5 }); g.box(-L / 2, -26, L, 3, M.rubber, { top: 3, tone: 0.6 }); g.face(-L / 2 + 2, -23, L - 4, 4, g.pick(1, [M.yellow, M.sage, M.blue]), { tone: -0.3 }); for (const x of [-L / 2 + 1, L / 2 - 1]) { g.disc(x, -23, 4.4, M.ironLight); g.disc(x, -23, 1.4, M.black); } g.box(L / 2 - 36, -18, 14, 9, M.blue, { top: 1 }); g.face(-L / 2 + 20, -17, 6, 8, M.yellow); g.disc(-L / 2 + 23, -13, 2, M.red); if (o.state === 'jammed') { crate(g, 2, -27, 18, 15, 1, { style: 1 }); g.poly([[16, -28], [30, -42], [43, -32], [31, -25]], M.deal, { bevel: true }); crate(g, -18, -27, 16, 13, 3, {}); } else if (o.state === 'off') goods(g, o, 24, L); g.grime(4); }, { states: ['off', 'jammed'], ext: (o) => [-(o.len ?? 170) / 2 - 8, -56, (o.len ?? 170) / 2 + 8, 3], mark: (o) => [o.x, o.y - 30], live: (o) => (o.state === 'off' || o.state === 'jammed' || o.goods === 'none' ? [] : [{ n: 69, at: (/** @type {number} */ t) => tick(t, (o.speed ?? 20) / 2) % 69, paint: (/** @type {Pad} */ g, /** @type {number} */ i) => goods(g, o, i * 2, o.len ?? 170) }]) });
function goods(/** @type {Pad} */ g, /** @type {any} */ o, /** @type {number} */ s, /** @type {number} */ L) { const clip = (/** @type {number} */ x) => x > -L / 2 - 1 && x < L / 2 + 1; for (let n = 0; n < (L / 138 + 2) * 3; n++) { const i = n % 3, x = -L / 2 - 138 + s + Math.floor(n / 3) * 138 + [0, 37, 94][i], [w, h, R] = /** @type {any[]} */ ([[18, 13.6, M.deal], [13, 9.6, M.woodDark], [21, 11.6, M.deal]])[i]; if (x - 12 < -L / 2 || x + 12 > L / 2) continue; if (o.goods === 'coal') pile(g, x, -27.4, 38, 6, 'coal'); else if (o.goods === 'bags') sackLying(g, x, -27.4, 20, 9, 3); else { const y = -27.4 - h; g.box(x - w / 2, y, w, h, R, { top: 2, dir: 'h', seed: 5 + i, clip }); if (i !== 1) g.mark(x - 1.4 - i, y, 3, h, M.woodDark); if (i !== 2) g.mark(x + 2, y + 3, 4, 3, M.paper); } } }

/** bell_post: an alarm or ship's bell. state 'ringing' */
K('bell_post', [24, 66], (g, o) => { g.foot(-4, 5); g.rod(0, 0, 0, -62, 3.6, M.woodDark); g.rod(0, -60, 15, -60, 3, M.woodDark); g.rod(0, -48, 10, -59, 2, M.woodDark); if (o.state !== 'ringing') bell(g, 0); g.grime(4); }, { states: ['ringing'], ext: () => [-16, -68, 28, 3], mark: (o) => [o.x + (o.flip ? -12 : 12), o.y - 50], live: (o) => (o.state === 'ringing' ? [{ n: 3, at: (/** @type {number} */ t) => [0, 1, 2, 1][tick(t, 7) % 4], paint: (/** @type {Pad} */ g, /** @type {number} */ i) => bell(g, (i - 1) * 3) }] : []) });
function bell(/** @type {Pad} */ g, /** @type {number} */ d) { g.rod(12 + d * 0.9, -46, 12 + d * 1.5, -40, 1, M.rope); g.ball(12 - d * 0.6, -46, 1.6, M.iron); g.poly([[10, -58], [14, -58], [16 + d * 0.6, -51], [19 + d, -47], [5 + d, -47], [8 + d * 0.6, -51]], M.brass, { bevel: true }); g.mark(9 + d * 0.6, -55, 1.6, 7, M.brass, { tone: 1.6 }); g.mark(6 + d, -48, 12, 1, M.brass, { tone: -1.4 }); }

/** vent_duct: a duct along a ceiling or wall with a grille; len, up; state 'open': the grille hangs by one screw, black behind it */
K('vent_duct', [110, 26], (g, o) => { const L = o.len ?? 110, y = -(o.up ?? 120); g.face(-L / 2, y, L, 20, M.galv, { tone: -0.6 }); g.mark(-L / 2, y, L, 2, M.galv, { tone: 0.9 }); for (let x = -L / 2 + 22; x < L / 2; x += 34) { g.face(x, y - 1, 3, 22, M.galv, { tone: 0 }); } for (const x of [-L / 3, L / 3]) { g.face(x, y - 12, 1.6, 12, M.steel); } g.face(-13, y + 3, 26, 14, M.black); if (o.state === 'open') { g.poly([[-13, y + 3], [-9, y + 1], [3, y + 24], [-3, y + 27]], M.galv, { bevel: true }); for (let i = 0; i < 4; i++) g.rod(-9 + i * 3, y + 7 + i * 5, -5 + i * 3, y + 5 + i * 5, 1, M.black); } else for (let i = 0; i < 5; i++) g.face(-12, y + 4 + i * 2.7, 24, 1.3, M.galv, { tone: -0.2 }); g.run(-L / 2 + 24, y + 12, 9); g.run(17, y + 15, 6, M.soot); }, { states: ['open'], ext: (o) => [-(o.len ?? 110) / 2 - 2, -(o.up ?? 120) - 14, (o.len ?? 110) / 2 + 2, -(o.up ?? 120) + 34], cast: 0, mark: (o) => [o.x, o.y - (o.up ?? 120) + 10] });
// ==== things the scripts ask for that had no picture yet ===========================================================================
/** yard_crane: the hand crane of a goods yard or a quay: an iron post on its stone, a bent jib, gear and crank, chain and hook. load: 'crate' | 'sack' | 'engine'; drop: how far the hook hangs; state 'still' | 'broken' (the jib is down) */
K('yard_crane', [120, 116], (g, o) => {
  const m = g.pick(1, [M.ironDark, M.iron, M.redDark, M.ironDark]), bad = o.state === 'broken'; g.foot(-58, -12);
  g.tube(-58, -10, 46, 10, M.stone, { sag: 3, lid: M.stone }); g.tube(-50, -14, 30, 4, M.iron, { sag: 2.4, lid: M.iron }); for (let i = 0; i < 5; i++) g.mark(-46 + i * 5.4, -13 + (i === 0 || i === 4 ? 0 : 1), 2, 1, M.rust);
  g.poly([[-42, -14], [-28, -14], [-31, -60], [-34, -66], [-38, -66], [-40, -60]], m, { bevel: true }); g.mark(-38, -58, 2, 42, m, { tone: 0.9 });
  // gear wheels one behind the other, the drum between the cheeks, a crank on the near side
  g.wheel(-44, -34, 12, M.ironLight, { spokes: 6, w: 2, a: 0.1 }); for (let i = 0; i < 20; i++) { const a = (i / 20) * TAU; g.mark(-44 + Math.cos(a) * 12 - 0.5, -34 + Math.sin(a) * 12 - 0.5, 1, 1, M.ironDark); } g.pipe(-38, -40, 11, 9, M.ironDark); for (let i = 0; i < 4; i++) g.pipe(-37 + i * 2.6, -40, 1, 9, M.steel); g.disc(-52, -22, 5, M.iron); g.disc(-52, -22, 1.4, M.steel); g.rod(-52, -22, -60, -28, 1.8, M.steel); g.rod(-60, -28, -63, -28, 3, M.wood);
  if (bad) { g.path([[-34, -18], [-8, -12], [22, -7], [60, -4]], 5, m, { tone: 0.2 }); g.path([[-36, -64], [-30, -40], [-26, -24], [-16, -12]], 1.4, M.steel); g.chain([[60, -6], [66, -2], [56, 0], [44, 1]], 2.4, M.steel); g.disc(60, -5, 4, M.iron); return; }
  const jib = [[-32, -20], [-14, -34], [12, -62], [36, -90], [44, -103]]; g.path(jib, 5.4, m, { tone: -0.1 }); g.path(jib.map(([x, y]) => [x - 1.4, y - 1.6]), 1.2, m, { same: true, tone: 1.1 }); for (const q of [[-14, -34], [12, -62], [34, -87]]) g.ring(q[0], q[1], 4, 1.4, M.iron);
  g.rod(-36, -65, 42, -103, 1.6, M.steel, { tone: -0.3 }); g.rod(-36, -62, 12, -64, 1.4, M.steel, { tone: -0.8 }); g.chain([[-32, -40], [-35, -67], [43, -106]], 1.8, M.steel, { tone: -0.5 }); g.disc(46, -103, 5, M.iron); g.disc(46, -103, 1.6, M.steel); g.face(-39, -68, 7, 4, M.iron);
  g.face(-41, -52, 13, 7, M.paper, { wear: 0.6, bevel: false }); g.text(-39, -51, g.pick(6, ['2T', '3T', 'NO 1']).slice(0, 2), M.black); if (o.state === 'still') yardLoad(g, o, 0); g.grime(6);
}, { states: ['still', 'broken'], ext: () => [-70, -116, 72, 4], cast: [30, 60, 24], mark: (o) => [o.x + (o.flip ? -50 : 50), o.y - 103 + (o.drop ?? 46)], live: (o) => (o.state === 'still' || o.state === 'broken' ? [] : [{ n: 5, at: (/** @type {number} */ t) => [2, 2, 3, 4, 4, 4, 3, 2, 1, 0, 0, 1][tick(t, 4.5) % 12], paint: (/** @type {Pad} */ g, /** @type {number} */ i) => yardLoad(g, o, (i - 2) * 0.026) }]) });
function yardLoad(/** @type {Pad} */ g, /** @type {any} */ o, /** @type {number} */ a) {
  const d = o.drop ?? (o.load ? 42 : 58), x = 51 + Math.sin(a) * d, y = -101 + d; g.chain([[51, -101], [x, y]], 2, M.steel, { tone: -0.2 }); hook(g, x, y, 3.4); if (!o.load) return; const ly = y + 13;
  if (o.load === 'sack') { g.poly([[x - 2, ly], [x + 2, ly], [x + 9, ly + 11], [x + 8, ly + 21], [x - 8, ly + 21], [x - 9, ly + 11]], M.canvas, { bevel: true }); g.mark(x - 3, ly + 3, 6, 1.4, M.ropeDark); } else if (o.load === 'engine') { g.box(x - 13, ly + 9, 26, 13, M.green, { top: 2 }); g.chain([[x, ly], [x - 9, ly + 9]], 1.8, M.steel); g.chain([[x, ly], [x + 9, ly + 9]], 1.8, M.steel); for (let i = 0; i < 4; i++) g.disc(x - 9 + i * 6, ly + 14, 1.8, M.soot); g.disc(x + 13, ly + 16, 5, M.iron); } else { g.rod(x, ly, x - 12, ly + 11, 1, M.rope); g.rod(x, ly, x + 12, ly + 11, 1, M.rope); crate(g, x, ly + 31, 26, 20, 3, { style: 1 }); }
}

/** water_tower: a round tank on timber or iron legs beside a railway or over a town. name: what is painted on it; state: 'leaking' (it drips into a pool) | 'burst' (staves out, dry) */
K('water_tower', [92, 196], (g, o) => {
  const iron = g.chance(1, 0.5), leg = iron ? M.ironDark : M.woodDark, tank = iron ? g.pick(2, [M.galv, M.redDark, M.sage]) : g.pick(2, [M.wood, M.sepia, M.greywood]), T = -104, bad = o.state === 'burst';
  for (const [x0, x1, t] of [[-24, -20, -1.2], [25, 21, -1.4], [-39, -33, 0.2], [39, 33, -0.3]]) { if (Math.abs(x0) > 30) g.foot(x0 - 4, x0 + 4); g.rod(x0, 0, x1, T, Math.abs(x0) > 30 ? 4.4 : 3, leg, { flat: true, tone: t }); if (Math.abs(x0) > 30) g.face(x0 - 4, -3, 8, 3, M.concrete); }
  for (const [y, w] of [[-34, 37], [-69, 35]]) g.rod(-w, y, w, y, 2.6, leg, { tone: 0.1 }); for (const [a, b] of [[-3, -33], [-36, -67], [-71, -102]]) { g.rod(-37, a, 35, b, 1.3, iron ? M.steel : leg, { tone: -0.5 }); g.rod(37, a, -35, b, 1.3, iron ? M.steel : leg, { tone: -0.9 }); }
  g.tube(-3, T, 6, -T, M.iron, { sag: 0.5, tone: -0.5 }); flange(g, 0, -40, 6, M.iron, 'v'); g.pipe(-3, -52, 22, 5, M.iron); g.path([[18, -50], [22, -48], [22, -38], [25, -22], [22, -14]], 3.6, M.canvas, { tone: -0.7 }); g.wheel(8, -56, 4, M.red, { spokes: 4, w: 1.2 }); // (the spout for engines, its leather bag hanging)
  g.box(-44, T - 4, 88, 5, M.woodDark, { top: 3 }); for (let i = 0; i < 9; i++) g.face(-42 + i * 10.2, T + 1, 4, 3, leg, { tone: -0.9 });
  const h = 54, y = T - 6 - h; g.tube(-40, y, 80, h, { ...tank, u: 6 }, { sag: 4, dir: 'v', lid: tank }); for (const d of iron ? [14, 34] : [3, 11, 35, 44, 50]) { g.tube(-40.6, y + d, 81.2, iron ? 1 : 1.6, iron ? tank : M.iron, { sag: 4, tone: iron ? -1 : 0.2 }); if (iron) g.bolts(Array.from({ length: 11 }, (_, i) => [-36 + i * 7.2, y + d + 5 * Math.sqrt(1 - ((i - 5) / 5.6) ** 2)]), by(tank, 0.5)); }
  if (o.roof !== false) { g.poly([[-44, y + 1], [-3, y - 24], [3, y - 24], [44, y + 1], [30, y + 5], [0, y + 7], [-30, y + 5]], iron ? M.rustDark : M.woodDark, { tone: -0.1, n: [0, -0.3] }); for (const q of [-30, -13, 5, 22, 36]) g.rod(q * 0.07, y - 23, q * 1.05, y + 5.6 - Math.abs(q) * 0.1, 1, iron ? M.rustDark : M.woodDark, { same: true, tone: -1.3 }); g.poly([[-3, y - 23], [-44, y + 1], [-32, y + 4], [-10, y + 1]], iron ? M.rustDark : M.woodDark, { same: true, tone: 0.8 }); g.ball(0, y - 25, 2.6, M.iron); }
  const n = String(o.name ?? g.pick(5, ['NO 2', 'WATER', 'C T R'])); g.text(-textW(n), y + 20, n, iron ? M.paper : M.black, { big: 2, worn: 0 });
  for (const x of [28, 35]) g.rod(x, y + 2, x + 2, -14, 1.2, M.steel, { tone: -0.4 }); for (let q = -18; q > y + 6; q -= 7) g.rod(28.6, q, 36.6, q, 1, M.steel, { tone: -0.5 }); g.run(-22, y + 40, 16, M.rustDark); g.run(12, y + 44, 12, M.soot);
  if (bad) { g.poly([[-30, y + 40], [-22, y + 34], [-12, y + 37], [-4, y + 34], [-6, y + 46], [-14, y + 56], [-26, y + 54]], M.black); for (const [a, b, c, d] of [[-28, 42, -21, 46], [-5, 38, -12, 42], [-10, 48, -17, 44], [-24, 54, -30, 70], [-14, 55, -12, 74]]) g.rod(a, y + b, c, y + d, 3, tank, { flat: true }); } if (bad || o.state === 'leaking') g.poly([[-30, 0], [-20, -2], [6, -2], [20, 0], [8, 2], [-18, 2]], M.water, { n: [0, -0.9], tone: bad ? -0.8 : 0 });
  g.grime(7);
}, { states: ['leaking', 'burst'], ext: () => [-54, -196, 54, 4], cast: [70, 60, 30], mark: (o) => [o.x, o.y - 136], live: (o) => (o.state === 'leaking' ? [{ n: 8, at: (/** @type {number} */ t) => tick(t, 10) % 8, paint: (/** @type {Pad} */ g, /** @type {number} */ i) => { for (const [x, d] of [[-16, 0], [-9, 5], [-20, 3]]) { const u = ((i + d) % 8) / 8, y = -100 + 99 * u * u; g.rod(x, y, x, Math.min(-1, y + 2 + u * 5), 1.2, M.glass, { tone: 1.4, wear: 0 }); if (u > 0.8) g.face(x - 4, -2, 8, 1, M.glass, { tone: 1.6, bevel: false, wear: 0 }); } } }] : []) });

/** dynamite_box: an opened case of sticks, the blasting box with its T handle, a reel of wire. state: 'shut' (no wire) | 'wired' | 'fired' (the handle is down) ; then: [{ p, state: 'fired' }] throws it */
K('dynamite_box', [62, 32], (g, o) => {
  const st = o.state ?? 'wired'; g.foot(-31, -4); g.foot(8, 24); crate(g, -17, 0, 27, 16, 4, { style: 0, text: 'TNT', state: st === 'shut' ? 'shut' : 'open', holds: 'straw', m: M.deal }); g.mark(-29, -3.4, 24, 1.6, M.redDark);
  if (st !== 'shut') { for (const [x, d] of [[-26, 0], [-22.6, -1], [-19, 0.4], [-12, -0.6]]) { g.tube(x, -22 + d, 2.8, 6, M.red, { sag: 0.3, wear: 0 }); g.mark(x + 1, -23 + d, 1, 1, M.paper); } g.poly([[-2, 0], [1, 0], [6, -14], [3, -15]], M.deal, { bevel: true }); }
  g.box(9, -15, 15, 15, M.woodDark, { top: 2.4 }); g.face(9, -15, 15, 2, M.brassDark); g.face(9, -3, 15, 2, M.brassDark); g.face(12, -11, 9, 5, M.paperOld, { bevel: false }); g.mark(13, -10, 7, 1, M.redDark); g.mark(13, -8, 5, 1, M.black); const dn = st === 'fired' ? 0 : 11; g.rod(16.5, -17, 16.5, -19 - dn, 1.8, M.steel); g.rod(11.6, -19.6 - dn, 21.4, -19.6 - dn, 2.6, M.woodLight); for (const x of [13, 20]) g.disc(x, -17.6, 1.1, M.brass);
  if (st !== 'shut') { g.path([[20, -17], [26, -12], [25, -2], [34, 0], [44, -1]], 1, M.red); g.path([[13, -17], [5, -12], [7, -2], [18, 1.4], [44, 0.6]], 1, M.yellow, { tone: -0.5 }); } g.tube(33, -9, 12, 2, M.wood, { sag: 0.8 }); g.tube(35, -7.4, 8, 5, M.red, { sag: 0.6, dir: 'h' }); g.tube(33, -2.6, 12, 2.2, M.wood, { sag: 0.8 }); g.grime(3);
}, { states: ['shut', 'wired', 'fired'], ext: () => [-38, -36, 52, 4], mark: (o) => [o.x + (o.flip ? -16 : 16), o.y - 22], seat: [-17, -18] });

/** ship_propeller: taken off its shaft, on timbers in a yard. blades 3..5; r; state 'bent': one blade is folded */
K('ship_propeller', [78, 80], (g, o) => {
  const r = o.r ?? 36, n = o.blades ?? (g.chance(1, 0.4) ? 3 : 4), cy = -r - 6, m = by(M.brassDark, -0.7, 'cast'), a0 = g.r(2, -1.5, -1.2); g.foot(-22, 24); g.face(-24, -7, 46, 7, M.woodDark, { dir: 'h' }); g.disc(-20, -3.4, 2.6, M.end, { flat: true });
  for (let i = 0; i < n; i++) {
    const a = a0 + (i / n) * TAU, c = Math.cos(a), s = Math.sin(a), P = (/** @type {number} */ u, /** @type {number} */ v) => { const k = o.state === 'bent' && i === 0 && u > 0.6 ? (u - 0.6) * 0.9 : 0; return [c * r * (u - k) - s * r * (v + k), cy + s * r * (u - k) + c * r * (v + k)]; };
    const shape = [[0.16, -0.1], [0.42, -0.24], [0.72, -0.34], [0.94, -0.2], [1, 0.02], [0.9, 0.2], [0.62, 0.26], [0.34, 0.16], [0.16, 0.1]], face = -s * 0.7 - c * 0.4; g.poly(shape.map(([u, v]) => P(u, v)), m, { bevel: true, tone: face * 0.9, n: [c * 0.3, s * 0.3] });
    g.poly([P(0.3, -0.14), P(0.7, -0.3), P(0.94, -0.17), P(0.7, -0.14), P(0.36, -0.02)], m, { same: true, tone: face * 0.9 + 1.1 }); g.poly([P(0.5, 0.2), P(0.9, 0.18), P(0.98, 0.04), P(0.7, 0.1), P(0.4, 0.12)], M.verdigris, { same: true, tone: face * 0.7 - 0.3, clip: (x, y) => noise(x / 3, y / 3, g.seed + i) < 0.35 + g.wear * 0.4 });
  }
  g.ball(0, cy, r * 0.27, m, { tone: 0.5 }); g.ring(0, cy, r * 0.17, 1.2, m, { tone: -1.2 }); g.disc(0, cy, r * 0.11, M.soot); g.poly([[-22, -7], [-12, -7], [-20, -14]], M.woodDark, { bevel: true }); g.poly([[22, -7], [13, -7], [21, -13]], M.woodDark, { bevel: true, tone: -0.5 }); g.chain([[10, cy + 6], [22, cy + 20], [34, -4], [44, -1]], 2.6, M.ironDark, { tone: 0.6 }); g.grime(4);
}, { states: ['bent'], ext: (o) => { const r = (o.r ?? 36) + 8; return [-r, -2 * r - 4, r + 6, 4]; }, cast: [50, 64, 14] });

/** hose_reel: a fire hose on its two-wheeled reel. state 'run': the hose has been run out along the floor (to the right), 'on': it is hard and leaks at a joint */
K('hose_reel', [56, 48], (g, o) => {
  const out = o.state === 'run' || o.state === 'on'; g.foot(-16, 17); g.rod(-4, -18, -30, -34, 2.4, M.redDark, { tone: -0.4 }); g.rod(-30, -38, -30, -30, 2, M.iron); g.disc(5, -21, 19, M.red, { tone: -1.6 }); g.disc(2, -21, out ? 9 : 15.4, M.canvas, { tone: -0.3 }); for (let q = 4; q < (out ? 9 : 15); q += 2.6) g.ring(2, -21, q, 1, M.canvas, { tone: q % 5 < 2.6 ? -1.2 : 0.6 });
  g.wheel(0, -21, 20, M.red, { spokes: 8, w: 2, a: 0.2, hub: 4 }); g.disc(0, -21, 2, M.brass); if (!out) { g.path([[14, -14], [20, -10], [21, -4], [26, -2]], 3, M.canvas, { tone: -0.3 }); g.pipe(25, -4, 9, 3, M.brass); } else { g.path([[10, -8], [20, -2], [44, -1.6], [62, 0], [84, -1.4], [104, -1]], o.state === 'on' ? 3.4 : 2.4, M.canvas, { tone: 0.1 }); g.pipe(50, -3.6, 5, 4.4, M.brass); g.pipe(103, -3.2, 9, 3.4, M.brass); } g.grime(4);
}, { states: ['run', 'on'], ext: () => [-38, -48, 116, 4], live: (o) => (o.state === 'on' ? [{ n: 3, at: (/** @type {number} */ t) => tick(t, 8) % 3, paint: (/** @type {Pad} */ g, /** @type {number} */ i) => { for (const [vx, h] of [[-8, 9], [3, 13], [9, 7]]) { const u = (i + 1) / 4; g.rod(53 + vx * (u - 0.2), -4 - h * 4 * (u - 0.2) * (1.2 - u), 53 + vx * u, -4 - h * 4 * u * (1 - u), 1.2, M.glass, { tone: 1.6, wear: 0 }); } } }] : []) });
