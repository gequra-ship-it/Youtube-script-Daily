// @ts-check
// Macro close-ups: devices and things. Each fills its own 480x270 bay like a film insert: cropped by the frame, off the middle, one light,
// the far part out of focus, one thing that tells a story (a dead fly in the clock, a worn key, a name on the tag).
//
// HOW: a software painter. A kind paints what each dot is (ramp, tone, height, shine) into a pad; one or two lamps with a place of their own
// then pick the step of the ramp, so a flame, a turning beacon or a door that opens relights everything. Rough stuff breaks its steps with
// grain, metal keeps hard bands. The finished dots go unlit into the `surface` layer, redrawn 12 times a second, a pure function of the shot's time.
//
// OPTIONS every kind takes (inserts: [{ id, kind, ...opts }]):
//   state     how it is at the start of the shot         to      what it turns into
//   at        seconds into the shot when it does (2.5)    flip    mirrored, for a second use (not where there is lettering)
//   key       colour of the lamp: a LIGHT_COLORS name     seed
// The list of kinds with their states stands at the end of the file (STATES).

import { Z, hash2, materialId } from '../../engine/pixelcore.js';
import * as P from '../palette.js';

const W = 480, H = 270, N = W * H, TAU = Math.PI * 2;
const { SLATE, BRICK, TIMBER, STONE, BRONZE, BRINE, PAPER, RED, GLOW } = P;
const { CREAM, GREEN, TILE, SEPIA, STEEL, SEA, AQUA, SOIL, RUST, OXBLOOD, CLOTH, PLASTER, COPPER, IRON, INK, CRT, FLAME, SNOW, NAVY } = P.SET_RAMPS;
/** own stuffs: bakelite, milk glass, living and dead skin, teeth, warm wax */
const BAKELITE = P.defineRamp('BAKELITE', [0x07080b, 0x0f1115, 0x1a1c21, 0x2a2b30, 0x434347, 0x6d6a68, 0xa8a49c]);
const FLESH = P.defineRamp('FLESH', [0x24130f, 0x43251d, 0x6b4032, 0x95604a, 0xba8464, 0xd6a887, 0xecccb0]);
const PALLID = P.defineRamp('PALLID', [0x141a1e, 0x2a343a, 0x485558, 0x6f7d7c, 0x98a39c, 0xbec3b6, 0xdcdccd]);
const IVORY = P.defineRamp('IVORY', [0x2a2118, 0x54442f, 0x83704f, 0xb09c75, 0xd2c29d, 0xe8ddc0, 0xf6f0de]);

// ---- numbers ---------------------------------------------------------------------------------------------------------------
const clamp = (/** @type {number} */ v, /** @type {number} */ a, /** @type {number} */ b) => (v < a ? a : v > b ? b : v);
const mix = (/** @type {number} */ a, /** @type {number} */ b, /** @type {number} */ u) => a + (b - a) * u;
const ramp01 = (/** @type {number} */ a, /** @type {number} */ b, /** @type {number} */ v) => clamp((v - a) / (b - a), 0, 1);
const ease = (/** @type {number} */ u) => { const c = clamp(u, 0, 1); return c * c * (3 - 2 * c); };
const h2 = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ s) => hash2(x | 0, y | 0, s);
/** grain that comes in dots of two */
const grain = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ s) => h2(x / 2, y / 2, s) - 0.5;
/** smooth noise 0..1 of cell 1 */
function noise(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ s) {
  const i = Math.floor(x), j = Math.floor(y), u = x - i, v = y - j, a = u * u * (3 - 2 * u), b = v * v * (3 - 2 * v);
  return mix(mix(h2(i, j, s), h2(i + 1, j, s), a), mix(h2(i, j + 1, s), h2(i + 1, j + 1, s), a), b);
}
/** (no screen of dots between two tones: an edge of a tone is a hard edge, as everywhere in the film) */
const bayer = (/** @type {number} */ _x, /** @type {number} */ _y) => 0;
/** a wobble that looks like a hand or a machine, never like a sine: held steps of 1/n s, -1..1 */
const jit = (/** @type {number} */ t, /** @type {number} */ n, /** @type {number} */ s) => h2(Math.floor(t * n + 1e-4), 7, s) * 2 - 1;
/** what rings out after a knock: 1 → 0 */
const ring = (/** @type {number} */ t, /** @type {number} */ hz, /** @type {number} */ fade) => (t < 0 ? 0 : Math.cos(t * hz * TAU) * Math.exp(-t / fade));

// ---- outlines: distance to an edge, px, < 0 inside -----------------------------------------------------------------------------
/** @typedef {(x: number, y: number) => number} Fn */
const circle = (/** @type {number} */ cx, /** @type {number} */ cy, /** @type {number} */ r) => (/** @type {number} */ x, /** @type {number} */ y) => Math.hypot(x - cx, y - cy) - r;
const oval = (/** @type {number} */ cx, /** @type {number} */ cy, /** @type {number} */ rx, /** @type {number} */ ry, a = 0) => { const c = Math.cos(a), s = Math.sin(a), m = Math.min(rx, ry); return (/** @type {number} */ x, /** @type {number} */ y) => { const u = (x - cx) * c + (y - cy) * s, v = -(x - cx) * s + (y - cy) * c; return (Math.hypot(u / rx, v / ry) - 1) * m; }; };
const box = (/** @type {number} */ x0, /** @type {number} */ y0, /** @type {number} */ x1, /** @type {number} */ y1, r = 0) => { const cx = (x0 + x1) / 2, cy = (y0 + y1) / 2, hx = (x1 - x0) / 2 - r, hy = (y1 - y0) / 2 - r; return (/** @type {number} */ x, /** @type {number} */ y) => { const a = Math.abs(x - cx) - hx, b = Math.abs(y - cy) - hy; return Math.hypot(Math.max(a, 0), Math.max(b, 0)) + Math.min(Math.max(a, b), 0) - r; }; };
/** a stick with round ends, r0 thick at the first end, r1 at the other */
const stick = (/** @type {number} */ ax, /** @type {number} */ ay, /** @type {number} */ bx, /** @type {number} */ by, /** @type {number} */ r0, r1 = r0) => { const vx = bx - ax, vy = by - ay, l = vx * vx + vy * vy || 1e-6; return (/** @type {number} */ x, /** @type {number} */ y) => { const t = clamp(((x - ax) * vx + (y - ay) * vy) / l, 0, 1); return Math.hypot(x - ax - vx * t, y - ay - vy * t) - r0 - (r1 - r0) * t; }; };
const poly = (/** @type {number[][]} */ q) => (/** @type {number} */ x, /** @type {number} */ y) => {
  let d = 1e9, s = 1;
  for (let i = 0, j = q.length - 1; i < q.length; j = i++) {
    const ex = q[j][0] - q[i][0], ey = q[j][1] - q[i][1], wx = x - q[i][0], wy = y - q[i][1], t = clamp((wx * ex + wy * ey) / (ex * ex + ey * ey || 1e-6), 0, 1), a = wx - ex * t, b = wy - ey * t;
    d = Math.min(d, a * a + b * b);
    const c1 = y >= q[i][1], c2 = y < q[j][1], c3 = ex * wy > ey * wx;
    if ((c1 && c2 && c3) || (!c1 && !c2 && !c3)) s = -s;
  }
  return s * Math.sqrt(d);
};
/** the same outline turned by a and then put at (cx, cy) */
const turned = (/** @type {Fn} */ f, /** @type {number} */ cx, /** @type {number} */ cy, /** @type {number} */ a) => { const c = Math.cos(a), s = Math.sin(a); return (/** @type {number} */ x, /** @type {number} */ y) => f((x - cx) * c + (y - cy) * s, -(x - cx) * s + (y - cy) * c); };
const both = (/** @type {Fn[]} */ ...f) => (/** @type {number} */ x, /** @type {number} */ y) => { let d = -1e9; for (const g of f) d = Math.max(d, g(x, y)); return d; };
const any = (/** @type {Fn[]} */ ...f) => (/** @type {number} */ x, /** @type {number} */ y) => { let d = 1e9; for (const g of f) d = Math.min(d, g(x, y)); return d; };
const less = (/** @type {Fn} */ a, /** @type {Fn} */ b) => (/** @type {number} */ x, /** @type {number} */ y) => Math.max(a(x, y), -b(x, y));
/** points of a soft line through p, n to each piece @param {number[][]} p @param {number} n */
const curve = (p, n) => Array.from({ length: (p.length - 1) * n + 1 }, (_, i) => { const g = (/** @type {number} */ k) => p[clamp(k, 0, p.length - 1)], s = Math.min(p.length - 2, Math.floor(i / n)), u = i / n - s, [a, b, c, d] = [g(s - 1), g(s), g(s + 1), g(s + 2)]; return [0, 1].map((k) => 0.5 * (2 * b[k] + (c[k] - a[k]) * u + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * u * u + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * u * u * u)); });
/** one bar that bends through the points, thinner to its end @param {number[][]} p @param {number} r0 @param {number} r1 */
const bent = (p, r0, r1, n = 5) => { const q = curve(p, n), m = q.length - 1; return any(...q.slice(1).map((e, i) => stick(q[i][0], q[i][1], e[0], e[1], mix(r0, r1, i / m), mix(r0, r1, (i + 1) / m)))); };
/** grown together over k px */
const melt = (/** @type {number} */ k, /** @type {Fn[]} */ ...f) => (/** @type {number} */ x, /** @type {number} */ y) => { let d = f[0](x, y); for (let i = 1; i < f.length; i++) { const e = f[i](x, y), q = Math.max(k - Math.abs(d - e), 0) / k; d = Math.min(d, e) - q * q * k * 0.25; } return d; };

// heights from an outline; < 0 is outside
const dome = (/** @type {Fn} */ f, /** @type {number} */ r, k = 1) => (/** @type {number} */ x, /** @type {number} */ y) => { const d = -f(x, y); return d < 0 ? -1 : d >= r ? r * k : Math.sqrt(r * r - (r - d) * (r - d)) * k; };
const bevel = (/** @type {Fn} */ f, w = 2, k = 1) => (/** @type {number} */ x, /** @type {number} */ y) => { const d = -f(x, y); return d < 0 ? -1 : Math.min(d, w) * k; };
/** a hollow: the edge stands, the middle lies deep */
const dish = (/** @type {Fn} */ f, w = 3, k = 1) => (/** @type {number} */ x, /** @type {number} */ y) => { const d = -f(x, y); return d < 0 ? -1 : 40 - Math.min(d, w) * k; };
const flat = (/** @type {Fn} */ f) => (/** @type {number} */ x, /** @type {number} */ y) => (f(x, y) < 0 ? 1 : -1);
/** round sticks laid together: fingers. Each [ax, ay, bx, by, r0, r1, lift] */
function limbs(/** @type {number[][]} */ list) {
  const q = list.map(([ax, ay, bx, by, r0, r1 = r0, up = 0]) => ({ ax, ay, vx: bx - ax, vy: by - ay, l: (bx - ax) ** 2 + (by - ay) ** 2 || 1e-6, r0, dr: r1 - r0, up }));
  return (/** @type {number} */ x, /** @type {number} */ y) => {
    let s = 0;
    for (const c of q) {
      const t = clamp(((x - c.ax) * c.vx + (y - c.ay) * c.vy) / c.l, 0, 1), r = c.r0 + c.dr * t, a = x - c.ax - c.vx * t, b = y - c.ay - c.vy * t, d = r * r - a * a - b * b;
      if (d > 0) { const h = Math.sqrt(d) + c.up; s += h * h * h * h * h * h; }
    }
    return s > 0 ? Math.pow(s, 1 / 6) : -1;
  };
}

/** somebody who stands there, seen dark: 100 high, 0 the crown, the middle at x 0. The head leans, the arms are a hand too long @type {Fn} */
const someone = (() => {
  const body = melt(3.5, turned(oval(0, 0, 4.9, 6.9), 1.5, 7.2, 0.17), stick(1, 12.5, 0.2, 18, 2.3, 3.6), poly([[-3.2, 15], [4, 14.6], [8.6, 17.2], [11.8, 20.8], [10.8, 32], [8.4, 43], [11, 58], [13.6, 73], [3.4, 75], [1.4, 66], [-0.4, 76.4], [-12.8, 74], [-10.4, 58], [-8.2, 43.5], [-10.8, 32], [-12.2, 21.8], [-8, 17.6]]));
  const arms = any(stick(-11.2, 22.6, -14.6, 41, 3, 2.3), stick(-14.6, 41, -13, 58, 2.3, 1.6), oval(-12.7, 62.4, 1.8, 3.6, 0.1), stick(10.9, 22.2, 14, 42, 3, 2.4), stick(14, 42, 15.6, 62, 2.3, 1.6), oval(15.9, 66.6, 1.9, 4, -0.1)), legs = any(stick(-6.2, 70, -5.6, 96, 4.2, 2.8), stick(5.4, 70, 6.2, 97, 4.2, 2.8), stick(-6, 98, -9.4, 98.8, 2, 1.3), stick(6.4, 98.6, 9.8, 99, 2, 1.3));
  return any(melt(2.4, body, arms), legs);
})();
/** small clouds of steam or breath: n puffs of dots over a Canvas that grow as they go @param {Canvas} c @param {number} x @param {number} y @param {number} a @param {number} far @param {number} q seconds since it began @param {number} k */
function steam(c, x, y, a, far, q, k = 0.5, sd = 2, n = 9) {
  for (let i = 0; i < n; i++) { const life = 0.9, born = (i / n) * life, age = (((q - born) % life) + life) % life; if (q < born) continue; const u = age / life, b = a + (h2(i, Math.floor((q - born) / life), sd) - 0.5) * 0.35, r = 5 + u * 26, px = x + Math.cos(b) * far * ease(u * 0.6 + 0.4 * u), py = y + Math.sin(b) * far * u - u * u * 16;
    for (let v = -r; v <= r; v++) for (let w = -r; w <= r; w++) { const d = Math.hypot(w, v) / r + (noise((px + w) / 7, (py + v) / 7 + q * 2, sd + i) - 0.5) * 0.7; if (d < 1) c.veil(px + w, py + v, v < -r * 0.2 ? 0xc8d2d8 : 0x9aa6b0, k * (1 - u) * (1 - d * 0.6)); } }
}

// ---- letters ----------------------------------------------------------------------------------------------------------------
/** strokes in a cell 1 wide and 1.5 high */
const STROKES = /** @type {Record<string, number[][][]>} */ ({
  0: [[[0.5, 0], [0.16, 0.16], [0, 0.55], [0, 0.95], [0.16, 1.34], [0.5, 1.5], [0.84, 1.34], [1, 0.95], [1, 0.55], [0.84, 0.16], [0.5, 0]]],
  1: [[[0.18, 0.32], [0.58, 0], [0.58, 1.5]]],
  2: [[[0.04, 0.38], [0.18, 0.1], [0.5, 0], [0.84, 0.1], [0.96, 0.4], [0.82, 0.74], [0.02, 1.5], [1, 1.5]]],
  3: [[[0.05, 0.2], [0.4, 0], [0.8, 0.1], [0.92, 0.38], [0.72, 0.66], [0.38, 0.72], [0.8, 0.82], [0.98, 1.12], [0.8, 1.42], [0.4, 1.5], [0.02, 1.3]]],
  4: [[[0.74, 1.5], [0.74, 0], [0, 1.04], [1, 1.04]]],
  5: [[[0.9, 0], [0.18, 0], [0.1, 0.66], [0.5, 0.55], [0.88, 0.7], [0.98, 1.05], [0.78, 1.4], [0.38, 1.5], [0.02, 1.32]]],
  6: [[[0.86, 0.1], [0.5, 0], [0.16, 0.3], [0.02, 0.95], [0.18, 1.38], [0.5, 1.5], [0.84, 1.36], [0.98, 1.02], [0.8, 0.7], [0.46, 0.62], [0.06, 0.9]]],
  7: [[[0.02, 0], [0.98, 0], [0.4, 1.5]]],
  8: [[[0.5, 0.7], [0.14, 0.52], [0.14, 0.16], [0.5, 0], [0.86, 0.16], [0.86, 0.52], [0.5, 0.7], [0.04, 0.94], [0.04, 1.32], [0.5, 1.5], [0.96, 1.32], [0.96, 0.94], [0.5, 0.7]]],
  9: [[[0.14, 1.4], [0.5, 1.5], [0.84, 1.2], [0.98, 0.55], [0.82, 0.12], [0.5, 0], [0.16, 0.14], [0.02, 0.48], [0.2, 0.8], [0.54, 0.88], [0.94, 0.6]]],
  B: [[[0, 0], [0, 1.5], [0.7, 1.5], [0.98, 1.12], [0.7, 0.74], [0, 0.74], [0.66, 0.74], [0.88, 0.36], [0.66, 0], [0, 0]]], G: [[[0.95, 0.25], [0.5, 0], [0.1, 0.3], [0, 0.8], [0.15, 1.3], [0.5, 1.5], [0.95, 1.3], [0.95, 0.85], [0.55, 0.85]]], L: [[[0, 0], [0, 1.5], [0.9, 1.5]]],
  '*': [[[0.1, 0.45], [0.9, 1.05]], [[0.9, 0.45], [0.1, 1.05]], [[0.5, 0.3], [0.5, 1.2]]], '#': [[[0.3, 0.2], [0.2, 1.3]], [[0.8, 0.2], [0.7, 1.3]], [[0, 0.52], [1, 0.52]], [[0, 0.98], [1, 0.98]]], '-': [[[0.1, 0.75], [0.9, 0.75]]],
});
/** print that is small: three dots by five, a row an octal digit, top first */
const FONT = { A: 0o25755, B: 0o65656, C: 0o34443, D: 0o65556, E: 0o74647, F: 0o74644, G: 0o34553, H: 0o55755, I: 0o72227, J: 0o11152, K: 0o55655, L: 0o44447, M: 0o57755, N: 0o65555, O: 0o25552, P: 0o65644, Q: 0o25563, R: 0o65655, S: 0o34216, T: 0o72222, U: 0o55557, V: 0o55552, W: 0o55775, X: 0o55255, Y: 0o55222, Z: 0o71247,
  0: 0o75557, 1: 0o26227, 2: 0o61247, 3: 0o61216, 4: 0o55711, 5: 0o74616, 6: 0o34757, 7: 0o71122, 8: 0o75757, 9: 0o75716, '.': 0o00002, ':': 0o02020, '-': 0o00700, '/': 0o11244, '!': 0o22202, '?': 0o61202 };

// ---- the colour of a step under a lamp ---------------------------------------------------------------------------------------
const RAMP_ID = new Map(), STEPS = 7, SHARES = 4;
/** @type {number[][]} */ const RAMPS7 = [[]];
function rampId(/** @type {ArrayLike<number>} */ r) {
  let i = RAMP_ID.get(r);
  if (i === undefined) {
    i = RAMPS7.length; if (i > 250) throw new Error('devices: too many ramps');
    RAMPS7.push(Array.from({ length: STEPS }, (_, s) => { const a = s * (r.length - 1) / (STEPS - 1), k = Math.floor(a), u = a - k, p = r[k], q = r[Math.min(r.length - 1, k + 1)]; return [16, 8, 0].reduce((h, b) => h | (Math.round(mix((p >> b) & 255, (q >> b) & 255, u)) << b), 0); }));
    RAMP_ID.set(r, i);
  }
  return i;
}
const COLD = [0.84, 0.94, 1.1];
/** @type {Map<string, number>} */ const TINT_ID = new Map();
/** @type {number[][]} */ const TINTS = [];
/** a lamp's colour as a tint: half of the way from white */
function tintId(/** @type {any} */ c) {
  const q = Array.from(/** @type {any} */ (P.lightColor(c))), id = q.join();
  let i = TINT_ID.get(id);
  if (i === undefined) { const top = Math.max(...q), s = q.map((v) => Math.pow(v / top, 1 / 2.2)); i = TINTS.length; TINTS.push(s.map((v) => mix(1, v, 0.62) * 1.06)); TINT_ID.set(id, i); }
  return i;
}
/** @type {Map<number, number>} */ const SHOWN = new Map();
function shown(/** @type {number} */ r, /** @type {number} */ step, /** @type {number} */ tint, /** @type {number} */ share) {
  const key = ((r * STEPS + step) * 64 + tint) * SHARES + share;
  let c = SHOWN.get(key);
  if (c === undefined) {
    const h = RAMPS7[r][step], u = share / (SHARES - 1), T = TINTS[tint], f = (/** @type {number} */ b, /** @type {number} */ i) => clamp(Math.round(((h >> b) & 255) * mix(COLD[i], T[i], u)), 0, 255);
    c = (f(16, 0) << 16) | (f(8, 1) << 8) | f(0, 2); SHOWN.set(key, c);
  }
  return c;
}

// ---- the pad -------------------------------------------------------------------------------------------------------------------
/**
 * @typedef {{ r?: ArrayLike<number>, t?: number, g?: number, metal?: number, rough?: number, em?: number, tex?: (x: number, y: number, h: number) => number,
 *   pick?: (x: number, y: number, h: number) => ArrayLike<number> | null | undefined, keepShade?: boolean, tilt?: [number, number] }} Stuff
 *   r ramp · t tone 0..6 in the light of 1/2 · g shine · metal hard bands of a mirror · rough how much its steps break up · em a step it glows at by itself
 *   tex adds to the tone; NaN leaves the dot out · pick another ramp for a dot · tilt a slope of the whole, added to the form
 */
/** @typedef {{ x: number, y: number, z?: number, k: number, r?: number, c?: any }} Lamp */
const scratch = new Float32Array(N);

class Pad {
  constructor() {
    /** small print: kept dot for dot */ this.fi = new Uint8Array(N); this.rp = new Uint8Array(N); this.tn = new Float32Array(N); this.nx = new Float32Array(N); this.ny = new Float32Array(N);
    this.gl = new Float32Array(N); this.me = new Float32Array(N); this.ro = new Float32Array(N); this.em = new Float32Array(N); this.sh = new Float32Array(N).fill(1);
  }
  clear() { this.rp.fill(0); this.fi.fill(0); this.sh.fill(1); return this; }
  copy(/** @type {Pad} */ q) { for (const k of ['fi', 'rp', 'tn', 'nx', 'ny', 'gl', 'me', 'ro', 'em', 'sh']) /** @type {any} */ (this)[k].set(/** @type {any} */ (q)[k]); return this; }
  /** something with a height: [x0, y0, x1, y1], height (< 0: not there), stuff @param {number[]} b @param {Fn} f @param {Stuff} q */
  form(b, f, q) {
    const x0 = Math.max(0, Math.floor(b[0])), y0 = Math.max(0, Math.floor(b[1])), x1 = Math.min(W, Math.ceil(b[2])), y1 = Math.min(H, Math.ceil(b[3])), w = x1 - x0;
    if (w <= 0 || y1 <= y0) return this;
    const S = scratch, own = rampId(q.r ?? SLATE), tone = q.t ?? 3, tex = q.tex, pick = q.pick, tx = q.tilt?.[0] ?? 0, ty = q.tilt?.[1] ?? 0;
    for (let y = y0, k = 0; y < y1; y++) for (let x = x0; x < x1; x++) S[k++] = f(x + 0.5, y + 0.5);
    for (let y = y0, k = 0; y < y1; y++) for (let x = x0; x < x1; x++, k++) {
      const h = S[k]; if (!(h >= 0)) continue;
      const d = tex ? tex(x + 0.5, y + 0.5, h) : 0; if (d !== d) continue;
      const l = x > x0 ? S[k - 1] : -1, r = x < x1 - 1 ? S[k + 1] : -1, u = y > y0 ? S[k - w] : -1, e = y < y1 - 1 ? S[k + w] : -1;
      const gx = l >= 0 && r >= 0 ? (r - l) / 2 : r >= 0 ? r - h : l >= 0 ? h - l : 0, gy = u >= 0 && e >= 0 ? (e - u) / 2 : e >= 0 ? e - h : u >= 0 ? h - u : 0;
      const a = tx - gx, c = ty - gy, n = 1 / Math.sqrt(a * a + c * c + 1), i = y * W + x, p = pick ? pick(x + 0.5, y + 0.5, h) : null;
      this.rp[i] = p ? rampId(p) : own; this.fi[i] = 0; this.tn[i] = tone + d; this.nx[i] = a * n; this.ny[i] = c * n;
      this.gl[i] = q.g ?? 0; this.me[i] = q.metal ?? 0; this.ro[i] = q.rough ?? 0.5; this.em[i] = q.em ?? 0; if (!q.keepShade) this.sh[i] = 1;
    }
    return this;
  }
  /** the whole frame @param {Stuff} q */
  wall(q) { return this.form([0, 0, W, H], () => 1, q); }
  /** shade that something throws: its outline moved by dx, dy, soft over s px @param {number[]} b @param {Fn} f @param {number} dx @param {number} dy @param {number} [k] @param {number} [s] */
  cast(b, f, dx, dy, k = 0.8, s = 3) {
    const x0 = Math.max(0, Math.floor(b[0] + Math.min(0, dx) - s)), y0 = Math.max(0, Math.floor(b[1] + Math.min(0, dy) - s)), x1 = Math.min(W, Math.ceil(b[2] + Math.max(0, dx) + s)), y1 = Math.min(H, Math.ceil(b[3] + Math.max(0, dy) + s));
    for (let y = y0; y < y1; y++) for (let x = x0; x < x1; x++) { const d = f(x + 0.5 - dx, y + 0.5 - dy); if (d < s) this.sh[y * W + x] *= 1 - k * (d <= -s ? 1 : (s - d) / (2 * s)); }
    return this;
  }
  /** change the tone of what is there @param {number[]} b @param {(x: number, y: number) => number} f */
  tone(b, f) {
    const x0 = Math.max(0, Math.floor(b[0])), y0 = Math.max(0, Math.floor(b[1])), x1 = Math.min(W, Math.ceil(b[2])), y1 = Math.min(H, Math.ceil(b[3]));
    for (let y = y0; y < y1; y++) for (let x = x0; x < x1; x++) { const i = y * W + x; if (this.rp[i]) this.tn[i] += f(x + 0.5, y + 0.5); }
    return this;
  }
  /** a scratch, a crack, a hair: 1 dot wide, and only on `on` when given @param {number[][]} pts @param {number} d @param {ArrayLike<number>} [on] @param {ArrayLike<number>} [to] */
  line(pts, d, on, to) {
    const only = on ? rampId(on) : 0, re = to ? rampId(to) : 0;
    for (let i = 0; i + 1 < pts.length; i++) {
      const [ax, ay] = pts[i], [bx, by] = pts[i + 1], n = Math.max(1, Math.ceil(Math.max(Math.abs(bx - ax), Math.abs(by - ay))));
      for (let k = 0; k <= n; k++) { const x = Math.floor(mix(ax, bx, k / n)), y = Math.floor(mix(ay, by, k / n)), j = y * W + x; if (x < 0 || y < 0 || x >= W || y >= H || !this.rp[j] || (only && this.rp[j] !== only)) continue; if (re) { this.rp[j] = re; this.tn[j] = d; } else this.tn[j] += d; }
    }
    return this;
  }
  /** wear: n short scratches that mostly lie one way @param {number[]} b @param {number} n @param {number} seed @param {{ a?: number, len?: number, d?: number, on?: ArrayLike<number>, spread?: number }} [q] */
  worn(b, n, seed, q = {}) {
    for (let i = 0; i < n; i++) {
      const x = mix(b[0], b[2], h2(i, 1, seed)), y = mix(b[1], b[3], h2(i, 2, seed)), a = (q.a ?? 0.5) + (h2(i, 3, seed) - 0.5) * (q.spread ?? 0.9), l = (q.len ?? 14) * (0.25 + h2(i, 4, seed) ** 2 * 1.6);
      this.line([[x, y], [x + Math.cos(a) * l, y + Math.sin(a) * l]], (q.d ?? 0.8) * (h2(i, 5, seed) < 0.3 ? -0.8 : 1), q.on);
    }
    return this;
  }
  /** a patch with a ragged edge @param {number} cx @param {number} cy @param {number} rx @param {number} ry @param {number} d @param {number} seed @param {ArrayLike<number>} [to] */
  stain(cx, cy, rx, ry, d, seed, to) {
    const re = to ? rampId(to) : 0;
    for (let y = Math.max(0, Math.floor(cy - ry * 1.5)); y < Math.min(H, cy + ry * 1.5); y++) for (let x = Math.max(0, Math.floor(cx - rx * 1.5)); x < Math.min(W, cx + rx * 1.5); x++) {
      const i = y * W + x, e = Math.hypot((x - cx) / rx, (y - cy) / ry) + (noise(x / 9, y / 9, seed) - 0.5) * 0.9 + (noise(x / 3, y / 3, seed + 1) - 0.5) * 0.35;
      if (e < 1 && this.rp[i]) { if (re) this.rp[i] = re; this.tn[i] += d * (e > 0.82 ? 1.35 : 1); }
    }
    return this;
  }
  /** big letters, drawn with a pen w px thick @param {string} s @param {number} x @param {number} y top left @param {number} size height @param {Stuff & { w?: number, a?: number, gap?: number, mirror?: boolean }} q mirror: for a bay that is flipped */
  text(s, x, y, size, q) {
    const u = size / 1.5, pen = (q.w ?? 2) / 2, a = q.a ?? 0, c = Math.cos(a), n = Math.sin(a), adv = u * (1 + (q.gap ?? 0.45));
    for (let i = 0; i < s.length; i++) {
      const g = STROKES[s[i]]; if (!g) continue;
      const n0 = q.mirror ? s.length - 1 - i : i, ox = x + n0 * adv * c, oy = y + n0 * adv * n, pts = (q.mirror ? g.map((l) => l.map(([px, py]) => [1 - px, py])) : g).map((l) => l.map(([px, py]) => [ox + px * u * c - py * u * n, oy + px * u * n + py * u * c])), all = pts.flat();
      const d = (/** @type {number} */ px, /** @type {number} */ py) => { let e = 1e9; for (const l of pts) for (let k = 0; k + 1 < l.length; k++) { const vx = l[k + 1][0] - l[k][0], vy = l[k + 1][1] - l[k][1], t = clamp(((px - l[k][0]) * vx + (py - l[k][1]) * vy) / (vx * vx + vy * vy || 1e-6), 0, 1), aa = px - l[k][0] - vx * t, bb = py - l[k][1] - vy * t; e = Math.min(e, aa * aa + bb * bb); } return Math.sqrt(e) - pen; };
      const xs = all.map((p) => p[0]), ys = all.map((p) => p[1]);
      this.form([Math.min(...xs) - pen - 1, Math.min(...ys) - pen - 1, Math.max(...xs) + pen + 2, Math.max(...ys) + pen + 2], flat(d), { rough: 0.1, keepShade: true, ...q });
    }
    return this;
  }
  /** small print, 3 x 5 dots a letter @param {string} s @param {number} x @param {number} y @param {Stuff} q */
  print(s, x, y, q) {
    for (let i = 0; i < s.length; i++) { const g = /** @type {any} */ (FONT)[s[i]]; if (g === undefined) continue; for (let k = 0; k < 15; k++) if (g >> (14 - k) & 1) this.dot(x + i * 4 + (k % 3), y + Math.floor(k / 3), q, 1); }
    return this;
  }
  /** one dot @param {number} x @param {number} y @param {Stuff} q */
  dot(x, y, q, fine = 0) { x = Math.floor(x); y = Math.floor(y); if (x < 0 || y < 0 || x >= W || y >= H) return this; const i = y * W + x; this.fi[i] = fine; this.rp[i] = rampId(q.r ?? SLATE); this.tn[i] = q.t ?? 3; this.em[i] = q.em ?? 0; this.nx[i] = 0; this.ny[i] = 0; this.gl[i] = q.g ?? 0; this.me[i] = 0; this.ro[i] = q.rough ?? 0; return this; }
}

/** mirror bands of metal: what a polished thing shows of a dark room with one lit side, by how far it leans up (-1) or down (1) */
const bands = (/** @type {number} */ ny, /** @type {number} */ nx) => { const v = ny * 0.85 - nx * 0.5; return v < -0.72 ? -0.5 : v < -0.42 ? 0.9 : v < -0.2 ? 1.6 : v < -0.06 ? 0.3 : v < 0.1 ? -0.5 : v < 0.34 ? -1.5 : v < 0.6 ? -0.7 : v < 0.8 ? 0.5 : -0.9; };

/** slow unevenness of any light: the edge of a pool is never a circle */
const PATCHY = (() => { const a = new Float32Array(N); for (let y = 0, i = 0; y < H; y++) for (let x = 0; x < W; x++, i++) a[i] = (noise(x / 46, y / 38, 301) - 0.5) * 1.1 + (noise(x / 15, y / 13, 302) - 0.5) * 0.7; return a; })();
/** every dot as a colour; 0xff000000 marks one that is not there @param {Pad} p @param {{ amb: number, lamps: Lamp[], rim?: [number, number, number] }} L @param {Int32Array} out @param {Uint8Array} [glow] */
function light(p, L, out, glow) {
  const A = L.amb, Q = L.lamps.map((l) => ({ x: l.x, y: l.y, z: l.z ?? 120, k: l.k, r2: 1 / ((l.r ?? 260) ** 2), c: tintId(l.c ?? 'lamp') })).filter((l) => l.k > 0.001), rim = L.rim ?? [0, 0, 0], rl = Math.hypot(rim[0], rim[1]) || 1, rx = rim[0] / rl, ry = rim[1] / rl, rk = rim[2];
  const none = tintId('lamp');
  for (let y = 0, i = 0; y < H; y++) for (let x = 0; x < W; x++, i++) {
    const r = p.rp[i]; if (!r) { out[i] = -1; if (glow) glow[i] = 0; continue; }
    const e = p.em[i];
    if (e > 0) { const s = clamp(Math.round(e - 1 + p.tn[i] - 3 + bayer(x, y) * p.ro[i]), 0, 6); out[i] = shown(r, s, none, 2); if (glow) glow[i] = e > 4 ? 40 + s * 12 : 0; continue; }
    if (glow) glow[i] = 0;
    const nx = p.nx[i], ny = p.ny[i], nz = Math.sqrt(Math.max(0, 1 - nx * nx - ny * ny)), sh = p.sh[i], g = p.gl[i], m = p.me[i];
    let sum = 0, best = 0, tint = none, spec = 0;
    for (const l of Q) {
      const dx = l.x - x, dy = l.y - y, d2 = dx * dx + dy * dy, d = Math.sqrt(d2 + l.z * l.z), at = l.k * sh / (1 + d2 * l.r2) ** 1.35, nl = (nx * dx + ny * dy + nz * l.z) / d;
      const v = at * Math.max(0, nl * 0.9 + 0.1); sum += v; if (v > best) { best = v; tint = l.c; }
      if (g > 0 && nl > 0) { const hz = l.z / d + 1, hl = Math.sqrt((dx * dx + dy * dy) / (d * d) + hz * hz), nh = (nx * dx / d + ny * dy / d + nz * hz) / hl; const nk = nh + bayer(x, y) * 0.05 * p.ro[i] * (1 - m); if (nh > 0.9) spec = Math.max(spec, g * Math.min(1.2, at) * (nk > 0.993 ? 3.4 : nk > 0.975 ? 2 : nk > 0.95 ? 0.8 : 0)); }
    }
    const fuzz = (bayer(x, y) * 0.34 + PATCHY[i] * 0.1), amb = A * (0.72 - 0.34 * ny) * (0.55 + 0.45 * sh), edge = rk ? Math.max(0, nx * rx + ny * ry - 0.35) * rk : 0, all = sum + amb + edge, share = best / (all + 1e-6) + fuzz;
    let s = p.tn[i] + 1.55 * Math.log2(Math.max(all, 0.02) / 0.5) + spec;
    if (m > 0) s += m * bands(ny, nx);
    s += p.ro[i] * PATCHY[i] * 0.25;
    out[i] = shown(r, clamp(Math.round(s), 0, 6), tint, share > 0.5 ? 3 : share > 0.22 ? 1 : 0);
  }
}

/** sums for a blur of any radius at any dot */
function sums(/** @type {Int32Array} */ c) {
  const S = new Float64Array((W + 1) * (H + 1) * 4);
  for (let y = 0; y < H; y++) { const row = [0, 0, 0, 0]; for (let x = 0; x < W; x++) { const h = c[y * W + x], j = ((y + 1) * (W + 1) + x + 1) * 4, u = j - (W + 1) * 4; if (h >= 0) { row[0] += (h >> 16) & 255; row[1] += (h >> 8) & 255; row[2] += h & 255; row[3] += 1; } for (let k = 0; k < 4; k++) S[j + k] = S[u + k] + row[k]; } }
  return S;
}
/** the mean round a dot: [r, g, b, share that is there] */
function mean(/** @type {Float64Array} */ S, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ r) {
  const x0 = clamp(Math.floor(x - r), 0, W - 1), x1 = clamp(Math.ceil(x + r), x0 + 1, W), y0 = clamp(Math.floor(y - r), 0, H - 1), y1 = clamp(Math.ceil(y + r), y0 + 1, H), a = (y0 * (W + 1) + x0) * 4, b = (y0 * (W + 1) + x1) * 4, c = (y1 * (W + 1) + x0) * 4, d = (y1 * (W + 1) + x1) * 4;
  const v = [0, 1, 2, 3].map((k) => S[d + k] - S[b + k] - S[c + k] + S[a + k]), n = v[3] || 1;
  return [v[0] / n, v[1] / n, v[2] / n, v[3] / ((x1 - x0) * (y1 - y0))];
}
/** what lies far: no lens in this film. Shapes stand in dots of four and few tones @param {Int32Array} c @param {(x: number, y: number) => number} radius @param {boolean} [holes] */
function soften(c, radius, holes = false) {
  const S = sums(c), out = new Int32Array(N);
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const r = radius(x, y), q = r < 1.5 ? 2 : 4, X = Math.floor(x / q) * q, Y = Math.floor(y / q) * q, m = mean(S, X + q / 2, Math.min(H - 1, Y + q / 2), Math.min(3, r * 0.5));
    if (holes ? m[3] < 0.5 : m[3] <= 0) { out[y * W + x] = -1; continue; }
    const f = (/** @type {number} */ v) => clamp(Math.round(v / 16) * 16, 0, 255); out[y * W + x] = (f(m[0]) << 16) | (f(m[1]) << 8) | f(m[2]);
  }
  return out;
}

// ---- a kind --------------------------------------------------------------------------------------------------------------------
/**
 * @typedef {Object} Shape
 * @property {(m: Pad, o: any) => void} [back]      what lies far: painted once, lit, out of focus (omitted: the place of the episode shows through)
 * @property {(x: number, y: number, o: any) => number} [focus]  blur of the back in px (6)
 * @property {(o: any) => [number, number, number, number, string | number, number][]} [bokeh]  lights far away: x, y, radius, strength 0..1, colour, squash
 * @property {(m: Pad, o: any) => void} [still]     the sharp things that never move
 * @property {(m: Pad, t: number, o: any) => void} [live]  those that do; t = seconds of the shot
 * @property {(m: Pad, o: any) => void} [fore]      something dark before the lens
 * @property {(t: number, o: any) => { amb: number, lamps: Lamp[], rim?: [number, number, number], far?: number }} lit   far: how bright the place behind is, 0..1
 * @property {(c: Canvas, t: number, o: any) => void} [over]  on the finished dots: glass, mist, a screen
 * @property {number[]} [keys]  moments whose colours the palette has to hold
 * @property {number} [fps]
 * @property {(t: number, o: any) => any} [key]  moments with the same key look the same (without `over`); undefined: draw it
 * @property {boolean} [dust]  false: none in this air
 * @property {number} [best]  the back is lit as it is this long after the change, not as it is at first
 * @property {[number, number]} [mark]  where the eye goes: a shot with a size closes in there
 * @property {Record<string, any>} [def]
 */
/** the finished picture, to draw glass and mist on */
class Canvas {
  constructor() { /** small print drawn here */ this.fi = new Uint8Array(N); this.c = new Int32Array(N); this.glow = new Uint8Array(N); }
  get(/** @type {number} */ x, /** @type {number} */ y) { return this.c[clamp(y | 0, 0, H - 1) * W + clamp(x | 0, 0, W - 1)]; }
  put(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ h) { x |= 0; y |= 0; if (x >= 0 && y >= 0 && x < W && y < H) this.c[y * W + x] = h; }
  /** some of a colour over what is there; k in quarters, so that few colours are made */
  veil(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ h, /** @type {number} */ k) { x |= 0; y |= 0; if (x < 0 || y < 0 || x >= W || y >= H) return; const i = y * W + x, a = this.c[i], u = clamp(Math.round(k * 6 + bayer(x, y) * 0.9) / 6, 0, 1); if (u <= 0) return; this.c[i] = a < 0 ? h : blend(a, h, u); }
}
const blend = (/** @type {number} */ a, /** @type {number} */ b, /** @type {number} */ u) => (Math.round(mix((a >> 16) & 255, (b >> 16) & 255, u)) << 16) | (Math.round(mix((a >> 8) & 255, (b >> 8) & 255, u)) << 8) | Math.round(mix(a & 255, b & 255, u));
const work = new Pad(), picture = new Canvas();
const hexOf = (/** @type {string | number} */ c) => (typeof c === 'number' ? c : (() => { const q = Array.from(/** @type {any} */ (P.lightColor(c))), top = Math.max(...q); return q.reduce((h, v) => (h << 8) | Math.round(255 * Math.pow(v / top, 1 / 2.2)), 0); })());

/** what of a kind is made once @param {Shape} k @param {any} o */
function prepare(k, o) {
  const first = k.lit(k.best ?? 0, { ...o, ...(k.best !== undefined ? { at: 0 } : {}) });
  /** @type {Int32Array | null} */ let far = null;
  if (k.back) { const p = new Pad(), c = new Int32Array(N); k.back(p, o); light(p, first, c); const f = k.focus; far = soften(c, f ? (x, y) => f(x, y, o) : () => 6); }
  const discs = k.bokeh?.(o) ?? [];
  if (discs.length) {
    far ??= new Int32Array(N).fill(-1);
    for (const [cx, cy, big, s, c, q] of discs) { const h = hexOf(c), r = Math.max(3, big * 0.4); for (let y = Math.floor(cy - r); y <= cy + r; y++) for (let x = Math.floor(cx - r); x <= cx + r; x++) { if (x < 0 || y < 0 || x >= W || y >= H) continue; const d = Math.hypot((x + 0.5 - cx), (y + 0.5 - cy) / (q || 1)); if (d < r) { const i = y * W + x; if (far[i] >= 0) far[i] = blend(far[i], h, clamp(s * 1.3, 0, 1)); } } }
  }
  const still = new Pad(); k.still?.(still, o);
  /** @type {Int32Array | null} */ let near = null;
  if (k.fore) { const p = new Pad(), c = new Int32Array(N); k.fore(p, o); light(p, first, c); near = soften(c, () => 7, true); }
  return { far, still, near };
}
/** the picture in dots of two, the size a dot has in the near shots of the film: a cell takes what most of its four are; of two alike pairs the darker, or the one that glows.
 * What lies far stands in dots of four. Small print stays as it is @param {Int32Array} c @param {Uint8Array} glow @param {Uint8Array | null} fine */
function cells(c, glow, fine) {
  for (let y = 0; y < H; y += 2) for (let x = 0; x < W; x += 2) {
    const i = y * W + x, a = c[i], b = c[i + 1], d = c[i + W], e = c[i + W + 1];
    if (fine && (fine[i] || fine[i + 1] || fine[i + W] || fine[i + W + 1])) continue;
    let v = a, g = glow[i];
    if (a === b || a === d || a === e) { if (b === d && b === e) v = b; else if (a !== b && a === e && b === d || a !== b && a === d && b === e || a === b && d === e && a !== d) { const h = a === b ? d : b, j = a === b ? i + W : i + 1; if (glow[j] > g || (glow[j] === g && dark(h) < dark(a))) { v = h; g = glow[j]; } } }
    else if (b === d || b === e) { v = b; g = glow[i + 1]; } else if (d === e) { v = d; g = glow[i + W]; }
    c[i] = c[i + 1] = c[i + W] = c[i + W + 1] = v; glow[i] = glow[i + 1] = glow[i + W] = glow[i + W + 1] = g;
  }
  // no dot stands alone, except one that glows: it takes the colour of what lies round it
  for (let y = 2; y < H - 2; y += 2) for (let x = 2; x < W - 2; x += 2) {
    const i = y * W + x, a = c[i]; if (glow[i] || (fine && (fine[i] || fine[i + 1] || fine[i + W] || fine[i + W + 1] || fine[i - 1] || fine[i + 2] || fine[i - W] || fine[i + 2 * W]))) continue;
    const l = c[i - 1], r = c[i + 2], u = c[i - W], d = c[i + 2 * W]; if (a === l || a === r || a === u || a === d || a === c[i - 2 * W - 1] || a === c[i - 2 * W + 2] || a === c[i + 2 * W - 1] || a === c[i + 2 * W + 2]) continue;
    const v = l === r || l === u || l === d ? l : r === u || r === d ? r : u === d ? u : a; if (v < 0) continue; c[i] = c[i + 1] = c[i + W] = c[i + W + 1] = v;
  }
}
const dark = (/** @type {number} */ h) => (h < 0 ? 999 : ((h >> 16) & 255) * 0.3 + ((h >> 8) & 255) * 0.59 + (h & 255) * 0.11);
/** dust in the light, near the glass: it drifts a dot at a time and is seen only where something behind it is lit. So no insert ever stands dead still @param {Canvas} p */
function motes(p, /** @type {number} */ t, /** @type {number} */ seed) {
  for (let i = 0; i < 22; i++) {
    const near = i < 5, v = 2.5 + h2(i, 1, seed + 50) * 5, x = Math.floor((((h2(i, 2, seed + 50) * W + t * v * (i & 1 ? 1 : -0.7) + Math.sin(t * 0.7 + i) * 4) % W) + W) % W), y = Math.floor((((h2(i, 3, seed + 50) * H - t * v * 0.45 + Math.sin(t * 0.5 + i * 2) * 3) % H) + H) % H), h = p.get(x, y), l = ((h >> 16) & 255) * 0.3 + ((h >> 8) & 255) * 0.59 + (h & 255) * 0.11;
    if (h < 0 || l < 30 || l > 170) continue; const k = (0.12 + 0.2 * Math.min(1, l / 90)) * (0.6 + 0.4 * Math.sin(t * 1.3 + i * 1.7));
    p.veil(x, y, 0xffeed0, near ? k * 0.7 : k * 1.5); if (near) { p.veil(x + 1, y, 0xffeed0, k * 0.7); p.veil(x, y + 1, 0xffeed0, k * 0.7); p.veil(x + 1, y + 1, 0xffeed0, k * 0.7); }
  }
}
/** the picture at a moment of the shot, into `picture` @param {Shape} k @param {any} o @param {ReturnType<typeof prepare>} made @param {number} t */
function picturesque(k, o, made, t) {
  // (what has the same key has the same dots: kept, the last twelve)
  let fine = made.still.fi; const key = k.key?.(t, o), kept = made.kept ??= new Map(), c = picture.c, had = key === undefined ? null : kept.get(key);
  if (had) { c.set(had.c); picture.glow.set(had.glow); fine = had.fine; } else {
    let p = made.still;
    if (k.live) { p = work.copy(made.still); k.live(p, t, o); fine = p.fi; }
    let L = k.lit(t, o); const dim = o.dim ?? 1; if (dim !== 1) L = { ...L, amb: L.amb * dim, far: (L.far ?? 1) * dim, lamps: L.lamps.map((l) => ({ ...l, r: (l.r ?? 260) * (0.45 + 0.55 * dim), k: l.k * (0.7 + 0.3 * dim) })) };
    light(p, L, c, picture.glow);
    if (made.far) { const g = Math.round((L.far ?? 1) * 8) / 8, f = made.far; for (let i = 0; i < N; i++) if (c[i] < 0) c[i] = g === 1 || f[i] < 0 ? f[i] : blend(0x04060a, f[i], g); }
    if (key !== undefined) { if (kept.size >= 12) kept.delete(kept.keys().next().value); kept.set(key, { c: c.slice(), glow: picture.glow.slice(), fine: fine.slice() }); }
  }
  picture.fi.set(fine); k.over?.(picture, t, o);
  if (k.dust !== false) motes(picture, t, o.seed);
  if (made.near) for (let i = 0; i < N; i++) if (made.near[i] >= 0) { c[i] = made.near[i]; picture.glow[i] = 0; }
  cells(c, picture.glow, picture.fi);
  return picture;
}
/** (a script that names a state and no `to` gets that state for as long as it stands) */
const defaults = (/** @type {Shape} */ k, /** @type {any} */ o) => {
  const q = { at: 2.5, seed: 7, ...(k.def ?? {}), ...(o.state !== undefined ? { to: undefined } : {}), ...o }, has = STATES[o.kind ?? o.id];
  if (has) for (const s of [q.state, q.to]) if (s !== undefined && !has.includes(s)) throw new Error(`insert ${o.kind ?? o.id}: no state "${s}" (it has: ${has.join(' ')})`);
  return q;
};

/** @type {Map<string, any>} the bays of this page */ const BAYS = new Map();
/** the dots to the layer; sky: as the palette should read them @param {any} s @param {number} x0 @param {Canvas} pic @param {boolean} flip @param {number} zb @param {number} mat @param {((x: number, y: number) => boolean) | null} [only] */
function store(s, x0, pic, flip, zb, mat, only = null) {
  const A = s.albedo, U = s.aux, M = s.mat, LW = s.w, high = Math.min(H, s.h);
  for (let y = 0; y < high; y++) for (let x = 0; x < W; x++) {
    if (only && !only(x, y)) continue;
    const i = y * W + (flip ? W - 1 - x : x), c = pic.c[i], j = (y * LW + x0 + x) * 4;
    if (c < 0) { A[j] = A[j + 1] = A[j + 2] = A[j + 3] = 0; U[j] = U[j + 1] = 0; U[j + 2] = U[j + 3] = 128; M[j >> 1] = 0; M[(j >> 1) + 1] = 0; continue; }
    A[j] = (c >> 16) & 255; A[j + 1] = (c >> 8) & 255; A[j + 2] = c & 255; A[j + 3] = 0;
    U[j] = zb; U[j + 1] = zb === 255 ? 0 : pic.glow[i]; U[j + 2] = U[j + 3] = 128; M[j >> 1] = mat; M[(j >> 1) + 1] = 0;
  }
}
/** @param {Shape} k */
function kind(k) {
  const plain = () => materialId({ unlit: true, rim: false, cast: false, shafts: false });
  return {
    shape: k,
    mark: (/** @type {any} */ o) => { const [x, y] = k.mark ?? [W / 2, H / 2]; return [o.x + (o.flip ? W - x : x), y]; },
    lights: () => [],
    paint(/** @type {any} */ ctx, /** @type {any} */ q) {
      const o = defaults(k, q), made = prepare(k, o), s = ctx.L.surface; s.needMat();
      const bay = { o, made, s, mat: plain(), name: s.name ?? 'surface', last: '' };
      BAYS.set(`${q.id}|${q.x}`, bay);
      // the palette of a chapter is read off the bake: the bay holds a mosaic of its moments then. The first draw() writes over it
      const keys = k.keys ?? [0, 1.2, o.at + 0.1, o.at + 0.7, o.at + 3];
      keys.forEach((t, n) => store(s, q.x, picturesque(k, o, made, t), Boolean(o.flip), 255, bay.mat, (x, y) => ((x >> 1) + (y >> 1) * 3) % keys.length === n));
    },
    draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ q, /** @type {any} */ shot) {
      const b = BAYS.get(`${q.id}|${q.x}`); if (!b) throw new Error(`insert ${q.id}: drawn before it was painted`);
      const f = k.fps ?? 12, now = Math.floor((shot?.localT ?? t) * f + 1e-3) / f, key = String(now);
      if (b.last !== key) { b.last = key; store(b.s, q.x, picturesque(k, b.o, b.made, now), Boolean(b.o.flip), Math.round(Z.PROP * 255), b.mat); }
      r.updateLayerRect?.('surface', q.x, 0, W, Math.min(H, b.s.h), false);
    },
  };
}
/** One kind drawn by itself, for a look: 480x270 RGBA @param {string} name @param {any} [q] @param {number} [t] */
export function lookAt(name, q = {}, t = 0) {
  const k = /** @type {any} */ (CLOSEUPS)[name].shape, o = defaults(k, { x: 0, id: name, kind: name, ...q }), id = `${name}${JSON.stringify(q)}`;
  let made = LOOKS.get(id); if (!made) LOOKS.set(id, made = prepare(k, o));
  const f = k.fps ?? 12, c = picturesque(k, o, made, Math.floor(t * f + 1e-3) / f).c, out = new Uint8Array(N * 4);
  for (let i = 0; i < N; i++) { const h = c[o.flip ? i - (i % W) + W - 1 - (i % W) : i]; out[i * 4] = h < 0 ? 24 : (h >> 16) & 255; out[i * 4 + 1] = h < 0 ? 30 : (h >> 8) & 255; out[i * 4 + 2] = h < 0 ? 44 : h & 255; out[i * 4 + 3] = 255; }
  return out;
}
/** @type {Map<string, any>} */ const LOOKS = new Map();

/** what it is now: s the state, d seconds in it, u seconds since the change (-1 before it), was the state before */
const now = (/** @type {any} */ o, /** @type {number} */ t) => (o.to !== undefined && t >= o.at ? { s: o.to, d: t - o.at, u: t - o.at, was: o.state } : { s: o.state, d: t, u: -1, was: o.state });

// ---- parts that several use ---------------------------------------------------------------------------------------------------------
/** a flame on a wick: foot (x, y), height, lean in px at its tip @param {Pad} m @param {number} x @param {number} y @param {number} h @param {number} lean @param {number} t @param {number} [fat] */
function flame(m, x, y, h, lean, t, fat = 0.19) {
  if (h < 2) return;
  const wob = jit(t, 12, 3) * 0.6, at = (/** @type {number} */ u) => x + lean * u * u + Math.sin(u * 5 - Math.floor(t * 12) * 1.9) * u * (0.7 + h * 0.012) + wob * u, wide = (/** @type {number} */ u) => h * fat * Math.pow(Math.max(0, u + 0.06), 0.42) * Math.pow(Math.max(0, 1 - u), 0.75) * 1.25;
  m.form([x - h * 0.5 + Math.min(0, lean), y - h - 1, x + h * 0.5 + Math.max(0, lean), y + 2], (px, py) => { const u = (y - py) / h; return u < -0.03 || u > 1 || Math.abs(px - at(u)) > wide(u) ? -1 : 1; }, { r: FLAME, t: 3, em: 4, rough: 0.35,
    tex: (px, py) => { const u = (y - py) / h, d = Math.abs(px - at(u)) / (wide(u) + 0.01), core = 1 - d, hot = core * 3.6 + (u > 0.16 && u < 0.72 ? 1 : -0.6) - Math.max(0, u - 0.6) * 4; return clamp(hot, -1.6, 3); }, pick: (px, py) => { const u = (y - py) / h; return u < 0.16 && Math.abs(px - at(u)) > wide(u) * (0.35 + u * 2.6) ? SEA : null; } });
}
/** boards of a table or a door @param {number[]} b @param {Stuff & { a?: 'x' | 'y', cell?: number, seed?: number, h?: number }} q */
function boards(/** @type {Pad} */ m, b, q = {}) {
  const sd = q.seed ?? 3, cell = q.cell ?? 62, up = q.a === 'y';
  m.form(b, (x, y) => { const v = up ? x : y, k = Math.floor(v / cell + 40), e = v / cell + 40 - k; return 8 + Math.min(Math.min(e, 1 - e) * cell, 2.4) * 0.8; }, { r: TIMBER, t: 3, g: 0.15, rough: 0.5, ...q,
    tex: (x, y) => {
      const u = up ? y : x, v = up ? x : y, k = Math.floor(v / cell + 40), w = v + noise(u / 70, k * 7.3, sd) * 16 + noise(u / 23, v / 9, sd + 4) * 3, ring1 = Math.abs(((w / 7.5) % 1 + 1) % 1 - 0.5) * 2;
      return (h2(k, 3, sd) - 0.5) * 0.8 + (ring1 > 0.78 ? -0.75 : ring1 < 0.16 ? 0.3 : 0) + (noise(u / 40, v / 14, sd + 8) - 0.5) * 1.1 + (h2(u / 9, v, sd + 2) > 0.94 ? -0.7 : 0);
    } });
  return m;
}
/** a screw with a slot */
function screw(/** @type {Pad} */ m, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ r, /** @type {number} */ a, /** @type {Stuff} */ q = {}) {
  m.cast([x - r, y - r, x + r, y + r], circle(x, y, r), 1, 2, 0.6, 1);
  m.form([x - r - 1, y - r - 1, x + r + 1, y + r + 1], dome(circle(x, y, r), r * 1.6, 0.6), { r: IRON, t: 3.6, metal: 0.5, g: 0.6, rough: 0.1, ...q });
  const c = Math.cos(a) * r * 0.85, s = Math.sin(a) * r * 0.85; m.line([[x - c, y - s], [x + c, y + s]], -2.4); m.line([[x - c, y - s + 1], [x + c, y + s + 1]], 0.7);
}
/** old plaster or paint on a wall: blotches of the trowel, hair cracks, flakes gone */
function plaster(/** @type {Pad} */ m, /** @type {Stuff} */ q, /** @type {number} */ sd, flakes = 0.78) {
  m.form([0, 0, W, H], (x, y) => 4 + noise(x / 34, y / 30, sd) * 5 + noise(x / 9, y / 9, sd + 1) * 1.1 - (noise(x / 26, y / 20, sd + 3) + noise(x / 7, y / 7, sd + 5) * 0.2 > flakes ? 1.4 : 0), { rough: 0.55, ...q,
    tex: (x, y) => (noise(x / 50, y / 44, sd + 2) - 0.5) * 1.2 + (noise(x / 26, y / 20, sd + 3) + noise(x / 7, y / 7, sd + 5) * 0.2 > flakes ? -0.9 : 0) + (h2(x / 2, y / 2, sd + 6) > 0.985 ? -0.9 : 0) });
}
/** a crack that wanders and forks */
function crack(/** @type {Pad} */ m, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ a, /** @type {number} */ n, /** @type {number} */ sd, d = -1.8) {
  const pts = [[x, y]];
  for (let i = 0; i < n; i++) { a += (h2(i, 1, sd) - 0.5) * 1.1; x += Math.cos(a) * (5 + h2(i, 2, sd) * 9); y += Math.sin(a) * (5 + h2(i, 2, sd) * 9); pts.push([x, y]); if (n > 5 && h2(i, 3, sd) > 0.72) crack(m, x, y, a + (h2(i, 4, sd) > 0.5 ? 0.9 : -0.9), Math.floor(n / 2.5), sd + i + 11, d * 0.8); }
  m.line(pts, d); m.line(pts.map(([u, v]) => [u + 1, v + 1]), -d * 0.3);
}

/** @type {Record<string, Shape>} */
const SHAPES = {
  // ---- time ------------------------------------------------------------------------------------------------------------------------
  // a school clock, too big for the picture; the wall keeps the ghost of something that hung beside it, a fly lies inside the glass
  clock: {
    def: { state: 'run', time: '3:07' }, mark: [176, 150], fps: 24, keys: [0, 1.1, 3],
    lit: (t, o) => ({ amb: 0.17, lamps: [{ x: 60, y: -30, z: 150, k: 1.15, r: 330, c: o.key ?? 'lamp' }], rim: [1, 0.4, 0.2] }),
    still(m, o) {
      const cx = 176, cy = 152, R = 140;
      plaster(m, { r: GREEN, t: 3 }, 21);
      m.form([0, 0, W, 300], (x, y) => (y > 232 + noise(x / 20, 2, 8) * 1.5 ? 6 + Math.min(y - 232, 3) : -1), { r: GREEN, t: 1.9, g: 0.25, rough: 0.4, tex: (x, y) => (noise(x / 40, y / 12, 9) - 0.5) * 1.4 });
      m.tone([356, 40, 446, 168], (x, y) => (box(362, 44, 440, 162)(x, y) + noise(x / 4, y / 4, 5) * 3 < 1 ? 0.85 : box(362, 44, 440, 162)(x, y) < 4 ? -0.5 : 0));
      screw(m, 401, 56, 3, 0.4, { r: RUST, metal: 0.1 }); m.line([[401, 60], [402, 92], [400, 121]], -0.8, GREEN);
      crack(m, 479, 196, 3.5, 12, 31); m.stain(330, 12, 60, 34, -0.7, 12);
      // the case and its shade
      const edge = circle(cx, cy, R + 13); m.cast([cx - R - 13, cy - R - 13, cx + R + 13, cy + R + 13], edge, 30, 26, 0.86, 9);
      m.form([cx - R - 14, cy - R - 14, cx + R + 14, cy + R + 14], (x, y) => { const d = Math.hypot(x - cx, y - cy) - R; return d > 13 || d < 0 ? -1 : 24 + Math.sqrt(Math.max(0, 42 - (d - 6.5) ** 2)) * 1.25; }, { r: BAKELITE, t: 3.6, g: 0.85, rough: 0.12, tex: (x, y) => (noise(x / 14, y / 14, 4) > 0.72 ? -0.5 : 0) });
      m.worn([cx + 96, cy - 80, cx + 130, cy + 40], 9, 51, { a: 1.5, len: 10, d: 1.2, on: BAKELITE });
      // the dial
      const a5 = (/** @type {number} */ x, /** @type {number} */ y) => ((Math.atan2(y - cy, x - cx) / TAU) * 60 + 60) % 60;
      m.form([cx - R, cy - R, cx + R, cy + R], dish(circle(cx, cy, R), 4, 1.6), { r: IVORY, t: 3.5, rough: 0.4, tex: (x, y) => {
        const d = Math.hypot(x - cx, y - cy), k = a5(x, y), n = Math.abs(k - Math.round(k)) * (d / 60) * TAU, five = Math.round(k) % 5 === 0;
        if (d > 128 && d < 130) return -3; if (d > (five ? 114 : 121) && d < 129 && n < (five ? 2.1 : 0.9)) return -3.4;
        return (noise(x / 60, y / 50, 6) - 0.5) * 0.8 - (d > 133 ? 0.7 : 0) - (y > cy + 84 ? noise(x / 16, y / 10, 7) * 1.1 : 0);
      } });
      for (let n = 1; n <= 12; n++) { const a = (n / 12) * TAU - TAU / 4, s = String(n), w = s.length > 1 ? 20.5 : 8, x = cx + Math.cos(a) * 95, y = cy + Math.sin(a) * 95; m.text(s, x - w, y - 11, 23, { r: INK, t: 2, w: 3.4, gap: 0.5 }); }
      m.print('NORTHFIELD TIME CO.', cx - 37, cy - 48, { r: INK, t: 4 });
      crack(m, cx + 20, cy + 138, -1.2, 5, 77, -0.9);
      // the fly, on its back
      for (const [ax, ay, bx, by] of [[0, 0, -4, -5], [2, 0, 3, -6], [4, 1, 8, -4], [1, 1, -3, -2], [5, 1, 10, -1]]) m.line([[cx + 22 + ax, cy + 126 + ay], [cx + 22 + bx, cy + 126 + by]], 1, undefined, INK);
      m.form([cx + 18, cy + 122, cx + 32, cy + 132], dome(oval(cx + 24, cy + 127, 6, 3, 0.1), 3), { r: INK, t: 4, g: 0.6 });
    },
    live(m, t, o) {
      const cx = 176, cy = 152, { s, u, was } = now(o, t), [hh, mm] = String(o.time).split(':').map(Number);
      // whole ticks with a bounce; what stops trembles where it stood; `race`: the hands run
      const before = Math.min(t, o.at), way = (/** @type {string} */ k, /** @type {number} */ d) => (k === 'run' ? Math.floor(d) : k === 'back' ? -Math.floor(d) : k === 'race' ? d * d * 14 + d * 3 : 0), secs = 17 + (u < 0 ? way(was, t) : way(was, before) + way(s, u));
      const live = s === 'run' || s === 'back', beat = (u < 0 ? t : u) % 1, kick = live ? ring(beat, 9, 0.07) * 0.045 * (s === 'back' ? 1 : -1) : s === 'stop' ? jit(t, 8, 5) * 0.012 * (h2(Math.floor(t * 1.5), 1, 9) > 0.5 ? 1 : 0) : 0;
      const A = (/** @type {number} */ v) => v * TAU - TAU / 4, am = A((mm + secs / 60) / 60), ah = A((hh + (mm + secs / 60) / 60) / 12), as = A(secs / 60) + kick;
      const B = [cx - 130, cy - 130, cx + 130, cy + 130];
      const parts = /** @type {[Fn, Stuff, number][]} */ ([
        [turned(poly([[-20, -4], [58, -5.5], [74, 0], [58, 5.5], [-20, 4]]), cx, cy, ah), { r: INK, t: 4.2, g: 0.5, rough: 0.1 }, 5],
        [turned(poly([[-26, -3.4], [96, -3], [112, 0], [96, 3], [-26, 3.4]]), cx, cy, am), { r: INK, t: 4.6, g: 0.5, rough: 0.1 }, 7],
        [turned(any(box(-34, -1.2, 118, 1.2), box(-38, -3.5, -18, 3.5, 2)), cx, cy, as), { r: RED, t: 3.1, g: 0.4, rough: 0.1 }, 10],
      ]);
      for (const [f, q, z] of parts) { m.cast(B, f, z * 0.8, z, 0.6, 2); m.form(B, bevel(f, 1.6, 0.8), { ...q, keepShade: true }); }
      m.form([cx - 9, cy - 9, cx + 9, cy + 9], dome(circle(cx, cy, 7.5), 9), { r: BRONZE, t: 3.4, metal: 0.6, g: 0.8, rough: 0.05 });
    },
    over(c, t) {
      // the window of the room in the glass
      for (let y = 20; y < 170; y++) for (let x = 40; x < 190; x++) { const d = Math.hypot(x - 176, y - 152), a = Math.atan2(y - 152, x - 176); if (d > 88 && d < 128 && a > -2.72 && a < -1.92 && Math.abs(a + 2.34) > 0.025 && Math.abs(d - 109) > 1.2) c.veil(x, y, 0xdfe6e0, 0.17); }
    },
  },

  // a watch left open on a table, its lid with the portrait scratched out; the small seconds still run
  pocket_watch: {
    def: { state: 'run', time: '11:52' }, mark: [284, 150], fps: 24, keys: [0, 1, 3],
    lit: (t, o) => ({ amb: 0.13, lamps: [{ x: 420, y: -40, z: 130, k: 1.3, r: 260, c: o.key ?? 'lamp' }], rim: [-1, -0.2, 0.25] }),
    back(m) { boards(m, [0, 0, W, H], { r: TIMBER, t: 2.9, cell: 84, seed: 5 }); m.stain(70, 210, 46, 30, -0.8, 8); },
    focus: (x, y) => clamp((90 - y) / 12 + (200 - x) / 60, 0.9, 8),
    still(m) {
      const cx = 290, cy = 156, R = 92, lid = oval(112, 92, 86, 70, -0.5), body = circle(cx, cy, R + 9), B = [0, 0, W, H];
      // lid, standing half open, its inside to us
      m.cast([20, 10, 210, 190], lid, -16, 26, 0.9, 8);
      m.form([10, 4, 216, 190], dish(lid, 8, 1.5), { r: BRONZE, t: 3.1, metal: 0.55, g: 0.7, rough: 0.2, tex: (x, y) => (noise(x / 18, y / 18, 3) - 0.5) * 0.8, tilt: [0.35, 0.3] });
      const pic = oval(112, 92, 56, 44, -0.5);
      m.form([40, 30, 186, 160], flat(pic), { r: SEPIA, t: 3.6, rough: 0.5, tilt: [0.3, 0.3], tex: (x, y) => { const u = (x - 112) / 56, v = (y - 92) / 44, f = Math.hypot((u - 0.03) / 0.34, (v + 0.2) / 0.46), face = Math.hypot((u - 0.05) / 0.32, (v + 0.06) / 0.42), b = Math.hypot((u - 0.05) / 0.8, (v - 0.98) / 0.62), col = Math.abs(u - 0.05) < 0.2 - (v - 0.3) * 0.5 && v > 0.2 && v < 0.62; return f < 1 ? (face < 1 ? 1.6 - ramp01(0.05, 0.3, u) * 1.1 - (v > 0.1 && v < 0.14 && Math.abs(u - 0.04) < 0.1 ? 1 : 0) : -1.9) : col ? 1.9 : b < 1 ? -1.6 + (Math.abs(u - 0.05 - (v - 0.3) * 0.3) < 0.03 ? 0.7 : 0) : 0.3 - Math.hypot(u, v) * 0.7 + (noise(x / 20, y / 20, 4) - 0.5) * 0.6; } });
      for (let i = 0; i < 13; i++) { const a = -0.7 + (h2(i, 1, 6) - 0.5) * 0.9, x = 92 + h2(i, 2, 6) * 40, y = 62 + h2(i, 3, 6) * 36, l = 8 + h2(i, 4, 6) * 20; m.line([[x - Math.cos(a) * l, y - Math.sin(a) * l], [x + Math.cos(a) * l, y + Math.sin(a) * l]], i % 3 ? 2.2 : -1.2, SEPIA); }
      // the case
      m.cast([cx - R - 10, cy - R - 10, cx + R + 10, cy + R + 10], body, -20, 18, 0.92, 7); m.cast([cx - R, cy - R, cx + R, cy + R + 10], body, -3, 4, 0.8, 4);
      const neck = any(box(cx + 62, cy - 104, cx + 86, cy - 84, 3)); void neck;
      const crown = turned(box(-14, -14, 14, 12, 4), cx + 73, cy - 82, 0.73), loop = (/** @type {number} */ x, /** @type {number} */ y) => Math.abs(Math.hypot(x - cx - 92, y - cy + 102) - 20) - 4;
      m.cast([cx + 50, cy - 130, cx + 130, cy - 60], any(crown, loop), -9, 11, 0.85, 4);
      m.form([cx + 60, cy - 130, cx + 122, cy - 74], dome(loop, 4), { r: BRONZE, t: 3.3, metal: 1, g: 0.9, rough: 0 });
      m.form([cx + 50, cy - 104, cx + 98, cy - 60], dome(crown, 9), { r: BRONZE, t: 3.2, metal: 0.8, g: 0.9, rough: 0, tex: (x, y) => (Math.floor((x - y) / 2.2) & 1 ? -1 : 0.2) });
      m.form([cx - R - 10, cy - R - 10, cx + R + 10, cy + R + 10], (x, y) => { const d = Math.hypot(x - cx, y - cy) - R; return d > 9 || d < -1 ? -1 : 30 + Math.sqrt(Math.max(0, 27 - (d - 4) ** 2)) * 1.6; }, { r: BRONZE, t: 3.3, metal: 1, g: 1, rough: 0 });
      m.worn([cx - 90, cy + 40, cx, cy + 98], 8, 3, { a: 0.6, len: 9, d: 1.2, on: BRONZE });
      const sx = cx - 6, sy = cy + 44;
      m.form([cx - R, cy - R, cx + R, cy + R], dish(circle(cx, cy, R), 5, 1.4), { r: IVORY, t: 3.6, rough: 0.3, tex: (x, y) => {
        const d = Math.hypot(x - cx, y - cy), k = ((Math.atan2(y - cy, x - cx) / TAU) * 60 + 60) % 60, n = Math.abs(k - Math.round(k)) * (d / 60) * TAU, e = Math.hypot(x - sx, y - sy), j = ((Math.atan2(y - sy, x - sx) / TAU) * 12 + 12) % 12, q = Math.abs(j - Math.round(j)) * (e / 12) * TAU;
        if (e < 27) return e > 25.6 ? -2.2 : e > 20 && q < 0.8 ? -2.6 : -0.35; if (d > 84 && d < 85.4) return -2.6; if (d > 80 && d < 85 && n < 0.8) return -2.6;
        return (noise(x / 40, y / 34, 9) - 0.5) * 0.7;
      } });
      const rom = ['XII', 'I', 'II', 'III', 'IIII', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI'];
      rom.forEach((s, n) => { if (n === 6) return; const a = (n / 12) * TAU, c = Math.cos(a), q = Math.sin(a), wide = { I: 4.6, V: 8.5, X: 9 }, all = [...s].reduce((v, l) => v + /** @type {any} */ (wide)[l], 0); let u = -all / 2;
        for (const l of s) { const w = /** @type {any} */ (wide)[l], P2 = (/** @type {number} */ e, /** @type {number} */ r) => [cx + q * r + c * e, cy - c * r + q * e], mid = u + w / 2, thick = (/** @type {number[]} */ p, /** @type {number[]} */ p2, /** @type {number} */ k) => m.form([Math.min(p[0], p2[0]) - 3, Math.min(p[1], p2[1]) - 3, Math.max(p[0], p2[0]) + 3, Math.max(p[1], p2[1]) + 3], flat(stick(p[0], p[1], p2[0], p2[1], k)), { r: INK, t: 2, rough: 0 });
          if (l === 'I') thick(P2(mid, 56), P2(mid, 76), 1.3); else if (l === 'V') { thick(P2(mid, 56), P2(u + 1, 76), 1.4); thick(P2(mid, 56), P2(u + w - 1, 76), 0.6); } else { thick(P2(u + 1, 76), P2(u + w - 1, 56), 1.4); thick(P2(u + w - 1, 76), P2(u + 1, 56), 0.6); } u += w; } });
      m.line(Array.from({ length: 40 }, (_, i) => [cx + 108 + i * 3.1 + Math.sin(i * 0.5) * 7, cy - 118 + i * 0.6 + Math.cos(i * 0.43) * 12]), 0);
      for (let i = 0; i < 17; i++) { const x = cx + 112 + i * 7.2, y = cy - 112 + Math.sin(i * 0.55) * 16 + i * 2.6, a = i % 2 ? 0.5 : -0.9, f = (/** @type {number} */ px, /** @type {number} */ py) => Math.abs(oval(x, y, 6, i % 2 ? 2.4 : 4.4, a)(px, py)) - 1.3; m.cast([x - 9, y - 9, x + 9, y + 9], f, -3, 4, 0.7, 1); m.form([x - 9, y - 9, x + 9, y + 9], dome(f, 1.4), { r: BRONZE, t: 3.4, metal: 1, rough: 0, g: 0.6 }); }
      void B;
    },
    live(m, t, o) {
      const cx = 290, cy = 156, sx = cx - 6, sy = cy + 44, { s, u, was } = now(o, t), [hh, mm] = String(o.time).split(':').map(Number);
      const way = (/** @type {string} */ k, /** @type {number} */ d) => (k === 'run' ? Math.floor(d * 5) / 5 : k === 'back' ? -Math.floor(d * 5) / 5 : k === 'race' ? d * d * 40 + d * 4 : 0), secs = 41 + (u < 0 ? way(was, t) : way(was, o.at) + way(s, u));
      const A = (/** @type {number} */ v) => v * TAU - TAU / 4, am = A((mm + secs / 60) / 60), ah = A((hh + (mm + secs / 60) / 60) / 12), B = [cx - 90, cy - 90, cx + 90, cy + 90];
      const sec = turned(box(-8, -0.8, 20, 0.8), sx, sy, A(secs / 60)); m.cast([sx - 24, sy - 24, sx + 24, sy + 24], sec, -2, 2, 0.5, 1); m.form([sx - 24, sy - 24, sx + 24, sy + 24], flat(sec), { r: INK, t: 2, rough: 0, keepShade: true });
      for (const [f, z] of /** @type {[Fn, number][]} */ ([[turned(any(box(-12, -1.6, 30, 1.6), circle(33, 0, 7), poly([[38, -4], [56, 0], [38, 4]])), cx, cy, ah), 4], [turned(any(box(-16, -1.3, 52, 1.3), circle(50, 0, 5), poly([[54, -2.6], [78, 0], [54, 2.6]])), cx, cy, am), 6]])) { m.cast(B, f, -z * 0.8, z, 0.6, 2); m.form(B, bevel(f, 1.4, 0.9), { r: SEA, t: 2.6, metal: 0.5, g: 0.8, rough: 0, keepShade: true }); }
      m.form([cx - 5, cy - 5, cx + 5, cy + 5], dome(circle(cx, cy, 4), 5), { r: BRONZE, t: 4, rough: 0 });
    },
    over(c) { const q = [[246, 74], [262, 100], [256, 124], [276, 148], [270, 186], [291, 246]]; for (let i = 0; i < 5; i++) for (let k = 0; k <= 40; k++) { const x = mix(q[i][0], q[i + 1][0], k / 40), y = mix(q[i][1], q[i + 1][1], k / 40); c.veil(x, y, 0xfff6e0, 0.7); c.veil(x + 1, y + 1, 0x1a1410, 0.45); } for (let k = 0; k < 34; k++) { c.veil(276 + k, 148 - k * 0.55, 0xfff6e0, 0.5); c.veil(262 - k * 0.7, 100 + k * 0.3, 0xfff6e0, 0.4); } },
  },

  // the dial of an old set; the card in the middle still has a number on it
  rotary_phone: {
    def: { state: 'still', digit: 7 }, mark: [252, 160], fps: 24, key: (t, o) => { const { s, d } = now(o, t); return s === 'dial' ? (d % 3.4 > 2.6 ? 'rest' : undefined) : s === 'ring' && d % 6 < 2 ? Math.floor(d * 24) & 3 : 'rest'; }, keys: [0, 2.6, 3.4],
    lit: (t, o) => ({ amb: 0.15, lamps: [{ x: 70, y: 20, z: 120, k: 1.45, r: 300, c: o.key ?? 'lamp' }], rim: [1, -0.5, 0.34] }),
    bokeh: () => [[446, 108, 17, 0.55, 'lamp', 1], [471, 128, 17, 0.4, 'sodium', 1], [466, 88, 12, 0.3, 'lamp', 1], [474, 190, 9, 0.25, 'cold', 1]],
    back(m) { m.wall({ r: NAVY, t: 1.6, rough: 0.6, tex: (x, y) => (x > 300 && x < 306 ? -1 : 0) + (x > 360 && y < 130 ? 0.8 : 0) }); },
    still() {},
    live(m, t, o) {
      const { s, d } = now(o, t), loud = s === 'ring' && d % 6 < 2, dx = loud ? (Math.floor(d * 24) & 1 ? 1 : -1) : 0, hop = loud ? (Math.floor(d * 12) & 1 ? -2 : -1) : 0;
      const cx = 250 + dx, cy = 166, K = 0.9, R = 104, B = [cx - R - 14, cy - R - 10, cx + R + 14, cy + R + 10], E = (/** @type {number} */ r) => oval(cx, cy, r, r * K);
      // the shell: a slope that runs down to us
      const shell = poly([[96 + dx, 52], [404 + dx, 52], [452 + dx, 290], [44 + dx, 290]]);
      m.form([40, 48, 460, H], (x, y) => { const d = -shell(x, y) + 10; return d < 10 ? (d < 0 ? -1 : Math.sqrt(Math.max(0, 196 - (14 - d) ** 2))) : Math.min(14, Math.sqrt(Math.max(0, 196 - (14 - Math.min(14, d)) ** 2))); }, { r: BAKELITE, t: 3, g: 0.9, rough: 0.14, tilt: [0, -0.28], tex: (x, y) => (noise(x / 26, y / 26, 7) > 0.68 ? 0.45 : 0) + (h2(x / 2, y / 2, 4) > 0.992 ? 1.2 : 0) });
      m.worn([90, 200, 430, 268], 16, 12, { a: 0.3, len: 16, d: 0.7, on: BAKELITE });
      // number plate under the wheel
      m.cast(B, E(R + 9), 9, 9, 0.7, 6);
      m.form(B, dome(E(R + 9), 9, 0.9), { r: STEEL, t: 3.1, metal: 0.7, g: 0.8, rough: 0.05 });
      m.form(B, dish(E(R + 2), 3, 1), { r: IVORY, t: 3, rough: 0.35, tex: (x, y) => (noise(x / 24, y / 20, 3) - 0.5) });
      const at = (/** @type {number} */ a, /** @type {number} */ r) => [cx + Math.cos(a) * r, cy + Math.sin(a) * r * K], hole = (/** @type {number} */ i) => (-60 - 30 * i) * (Math.PI / 180), letters = ['', 'ABC', 'DEF', 'GHI', 'JKL', 'MN', 'PRS', 'TUV', 'WXY', ''];
      for (let i = 0; i < 10; i++) { const [x, y] = at(hole(i), 79), d = String((i + 1) % 10); m.text(d, x - 4, y - 5, 12, { r: i === (o.digit + 9) % 10 && o.worn ? RED : INK, t: 2, w: 2 }); if (letters[i]) m.print(letters[i], Math.round(x - letters[i].length * 2), Math.round(y - 13), { r: RED, t: 2.5 }); }
      // the wheel: out to the stop, then back at ten holes a second
      const far = (120 + 30 * ((o.digit + 9) % 10)) * (Math.PI / 180), d0 = s === 'dial' ? d % 3.4 : -1, out = far / 5.4, turn = d0 < 0 ? 0 : d0 < out ? ease(d0 / out) * far : d0 < out + 0.22 ? far : Math.max(0, far - (d0 - out - 0.22) * (300 * Math.PI / 180));
      const C = Math.cos(-turn), Q = Math.sin(-turn), wheel = (/** @type {number} */ x, /** @type {number} */ y) => {
        const a = x - cx, b = (y - cy) / K; const r0 = Math.hypot(a, b); let d = r0 - R; if (r0 < 60 || r0 > 98) return d; const u2 = a * C - b * Q, v2 = a * Q + b * C;
        const i = Math.round(((((-60 - Math.atan2(v2, u2) * 180 / Math.PI) % 360) + 360) % 360) / 30) % 12; if (i < 10) { const h = hole(i); d = Math.max(d, 16.5 - Math.hypot(u2 - Math.cos(h) * 79, v2 - Math.sin(h) * 79)); } return d;
      };
      m.cast(B, wheel, 4, 5, 0.75, 2);
      m.form(B, (x, y) => { const d = -wheel(x, y); return d < 0 ? -1 : 20 + Math.sqrt(Math.max(0, 16 - (4 - Math.min(4, d)) ** 2)); }, { r: BAKELITE, t: 3.3, g: 0.95, rough: 0.06, keepShade: true, tex: (x, y) => { const a = x - cx, b = (y - cy) / K, r = Math.hypot(a, b); return (Math.abs(r - 58) < 0.7 ? 0.9 : 0) + (r > 62 && r < 96 && noise((a * C - b * Q) / 15, (a * Q + b * C) / 15, 6) > 0.7 ? 0.45 : 0); } });
      // card, ring, stop
      m.form(B, (x, y) => { const d = Math.abs(E(37)(x, y)); return d > 4 ? -1 : 26 + Math.sqrt(16 - d * d); }, { r: STEEL, t: 3.4, metal: 1, g: 0.9, rough: 0 });
      m.form(B, flat(E(33)), { r: PAPER, t: 3.2, rough: 0.4, tex: (x, y) => (noise(x / 12, y / 9, 8) - 0.5) * 1.3 - (y > cy + 16 ? 0.5 : 0) });
      m.print('ROOM', cx - 8, cy - 15, { r: RED, t: 2.6 }); m.text(String(o.number ?? '14'), cx - (String(o.number ?? '14').length * 13.2 - 3.9) / 2, cy - 6, 14, { r: INK, t: 2.6, w: 1.8, gap: 0.42 }); m.line([[cx - 20, cy + 15], [cx + 2, cy + 13], [cx + 21, cy + 15]], -2);
      const [px, py] = at(0.17, 103), [qx, qy] = at(0.2, 72), stop = stick(px, py, qx, qy, 4.6, 3.4); m.cast([qx - 8, qy - 8, px + 10, py + 10], stop, 6, 7, 0.8, 2); m.form([qx - 10, qy - 10, px + 10, py + 10], dome(stop, 4), { r: STEEL, t: 3.7, metal: 1, g: 1, rough: 0 });
      // handset across the top, its fork
      const hy = 26 + hop, grip = melt(26, stick(40 + dx, hy + 12, 452 + dx, hy - 10, 19), oval(62 + dx, hy + 26, 46, 30, -0.1), oval(440 + dx, hy + 2, 48, 32, -0.06));
      m.cast([0, 0, W, 110], grip, 12, 30, 0.9, 8);
      for (const x of [150, 340]) { const f = box(x + dx, 30, x + 20 + dx, 66, 5); m.form([x - 2, 28, x + 24, 70], dome(f, 7), { r: BAKELITE, t: 3.2, g: 0.9, rough: 0.1 }); }
      m.form([0, 0, W, 92], (x, y) => { const d = -grip(x, y); return d < 0 ? -1 : 30 + Math.sqrt(Math.max(0, 484 - (22 - Math.min(22, d)) ** 2)); }, { r: BAKELITE, t: 3.3, g: 1, rough: 0.08, tex: (x, y) => (noise(x / 20, y / 12, 2) > 0.7 ? 0.4 : 0) });
      // cord: a spring out of focus of the lamp
      for (let i = 0; i < 15; i++) { const x = 26 + Math.sin(i * 0.33) * 9 + dx, y = 74 + i * 14, f = (/** @type {number} */ a, /** @type {number} */ b) => Math.abs(oval(x, y, 15, 9, 0.35)(a, b)) - 2.6; m.form([x - 20, y - 14, x + 20, y + 14], dome(f, 3), { r: BAKELITE, t: 3, g: 0.8, rough: 0.05 }); }
    },
  },

  // ---- doors -------------------------------------------------------------------------------------------------------------------------
  // a key that somebody turns, or nobody
  key_lock: {
    def: { state: 'still', tag: '9' }, mark: [236, 132], fps: 24, key: (t, o) => { const q = keyAt(o, t); return [q.a, q.push, q.sway].join(); }, keys: [0, 2.7, 3.2, 5],
    lit: (t, o) => ({ amb: 0.12, lamps: [{ x: 60, y: 30, z: 110, k: 1.35, r: 260, c: o.key ?? 'lamp' }], rim: [1, 0.2, 0.25] }),
    still(m) {
      boards(m, [0, 0, W, H], { r: OXBLOOD, t: 2.7, a: 'y', cell: 104, g: 0.35, seed: 8 }); m.worn([240, 60, 430, 250], 46, 7, { a: 1.3, len: 15, spread: 1.6, d: 1.1, on: OXBLOOD });
      m.form([408, 0, W, H], (x) => (x > 430 ? 1 : x > 412 ? 12 - (x - 412) * 0.3 : -1), { r: OXBLOOD, t: 1.3, rough: 0.4, tex: (x, y) => (x > 430 ? -1 : (noise(x / 5, y / 40, 4) - 0.5)) });
      const SQ = 0.66, sq = (/** @type {Fn} */ g) => (/** @type {number} */ x, /** @type {number} */ y) => g(308 + (x - 308) / SQ, y) * 0.8, pl = sq(melt(10, box(262, 42, 354, 208, 10), circle(308, 40, 30), circle(308, 212, 30))), B = [255, 8, 362, 246];
      m.cast(B, pl, 12, 12, 0.85, 4); m.form(B, (x, y) => (pl(x + 5, y) < 0 ? 10 : -1), { r: BRONZE, t: 4.3, metal: 0.2, g: 0.8, rough: 0.2, tex: (x, y) => (noise(x / 5, y / 9, 4) > 0.66 ? -1.4 : 0) }); m.form(B, bevel(pl, 4, 1), { r: BRONZE, t: 2.8, metal: 0.35, g: 0.6, rough: 0.35, tex: (x, y) => (noise(x / 22, y / 26, 2) - 0.5) * 1.5 + (Math.hypot((x - 308) / 1.0, (y - 124) / 1.25) < 44 ? 0.55 : -0.3) });
      m.worn([284, 84, 332, 190], 30, 9, { a: -0.5, len: 13, spread: 2.2, d: 1.2, on: BRONZE }); screw(m, 308, 26, 6, 0.9, { r: BRONZE }); screw(m, 308, 226, 6, -0.3, { r: BRONZE });
      const kh = sq(any(circle(308, 112, 15), poly([[301, 116], [315, 116], [322, 154], [294, 154]]))); m.form([290, 94, 326, 156], (x, y) => { const d = kh(x, y); return d > 3 ? -1 : d > 0 ? 20 + d * 1.5 : 0; }, { r: BRONZE, t: 3.4, metal: 0.5, rough: 0.1, pick: (x, y) => (kh(x, y) < 0 ? INK : null), tex: (x, y) => (kh(x, y) < 0 ? -3 : 0) });
    },
    live(m, t, o) {
      // turn: it sticks, gives, goes round, and the bolt knocks · rattle: somebody tries from the other side
      const { a, push, sway } = keyAt(o, t);
      const hx = 308 + push, hy = 116, bx = 176 + push * 2, by = 128 + push, shaft = stick(hx - 2, hy, bx + 30, by + 4, 6, 8.5);
      m.cast([150, 90, 330, 190], shaft, 22, 26, 0.85, 6);
      const ca = Math.cos(a), sa = Math.sin(a), T0 = 10.5, beads = Array.from({ length: 84 }, (_, i) => { const e = (i / 84) * TAU, u = -4 + Math.cos(e) * 35, w = Math.sin(e) * 31; return [bx + u * 0.984 - w * ca * 0.179, by + u * 0.179 + w * ca * 0.984, w * sa]; });
      const ringH = (/** @type {number} */ x, /** @type {number} */ y) => { let h = -1; for (const b of beads) { const p = x - b[0], r = y - b[1], e = T0 * T0 - p * p - r * r; if (e > 0) { const v = 60 + b[2] + Math.sqrt(e); if (v > h) h = v; } } return h; }, ringF = (/** @type {number} */ x, /** @type {number} */ y) => { let h = 1e9; for (const b of beads) h = Math.min(h, Math.hypot(x - b[0], y - b[1])); return h - T0; };
      m.cast([bx - 60, by - 60, bx + 60, by + 60], ringF, 34, 38, 0.8, 9);
      m.form([160, 96, 330, 186], dome(shaft, 9), { r: IRON, t: 4, metal: 0.95, g: 1, rough: 0.08, tex: (x, y) => { const v = ((x - hx) * (bx - hx) + (y - hy) * (by - hy)) / Math.hypot(bx - hx, by - hy); return v > 44 && v < 56 ? (Math.floor(v / 3) & 1 ? 0.8 : -1) : (noise(x / 7, y / 7, 5) > 0.72 ? -0.7 : 0); } });
      // string and tag
      const tx = bx - 30 + Math.sin(sway) * 62, ty = by + 22 + Math.cos(sway) * 58;
      const tag = turned(both(box(-21, -4, 21, 56, 3), (x, y) => (Math.abs(x) - 12 - (y + 4) * 0.9) * 0.7), tx, ty, -sway - 0.06);
      m.cast([tx - 40, ty - 10, tx + 50, ty + 70], tag, 40, 30, 0.7, 10);
      m.form([bx - 60, by - 60, bx + 60, by + 60], ringH, { r: IRON, t: 4, metal: 0.95, g: 1, rough: 0.08, tex: (x, y) => (noise(x / 9, y / 9, 6) > 0.7 ? -0.8 : 0) });
      m.line([[bx - 30, by + 4], [tx - 1, ty + 4]], 4, undefined, PAPER); m.line([[bx - 24, by + 6], [tx + 2, ty + 4]], 2.6, undefined, PAPER);
      m.form([tx - 40, ty - 10, tx + 44, ty + 66], bevel(tag, 1.4, 0.5), { r: PAPER, t: 3.4, rough: 0.45, tex: (x, y) => (noise(x / 13, y / 11, 3) - 0.5) * 1.4 - (Math.hypot(x - tx, y - ty - 5) < 4 ? 4 : 0) });
      const many = String(o.tag).length, big = many > 1 ? 15 : 24; m.text(String(o.tag), tx - (big / 1.5 * (1.45 * many - 0.45)) / 2 - sway * 30, ty + (many > 1 ? 24 : 20), big, { r: RED, t: 2.2, w: many > 1 ? 2 : 3, a: -sway - 0.06, mirror: Boolean(o.flip) });
    },
  },

  // somebody behind a door that stands a hand open
  eye_dark: {
    def: { state: 'stare' }, mark: [268, 134], fps: 24, key: (t, o) => { const { s, d } = now(o, t), b = (t + 0.6) % 4.3; return s === 'open' && d < 0.3 ? undefined : [s, b < 0.08 ? 1 : b < 0.17 ? 2 : b < 0.27 ? 3 : 0, s === 'dart' ? Math.floor(t * 1.7) % 6 : Math.round(jit(t, 1.4, 3) * 1.4), Math.round(Math.sin(t * 1.3))].join(); }, keys: [0, 1, 2.6, 2.8, 4],
    lit: (t, o) => ({ amb: 0.055, lamps: [{ x: 196, y: 104, z: 40, k: 1.15, r: 92, c: o.key ?? 'cold' }], rim: [-1, -0.1, 0.1] }),
    still() {},
    live(m, t, o) {
      const { s: k, d } = now(o, t), ex = 272, ey = 136;
      const beat = (t + 0.6) % 4.3, blink = k === 'dark' ? 0 : k === 'open' ? (d < 0.05 ? 0.35 : d < 0.1 ? 0.8 : 1.16) : beat < 0.08 ? 0.45 : beat < 0.17 ? 0.05 : beat < 0.27 ? 0.6 : 1;
      if (k === 'gone') m.clear(); else {
        const look = k === 'dart' ? [[-15, 2], [13, 0], [13, 3], [-4, -3], [-17, 0], [4, 2]][Math.floor(t * 1.7) % 6] : k === 'open' ? [-9, 0] : [-7 + Math.round(jit(t, 1.4, 3) * 1.4), 1], wide = k === 'open' ? 1.18 : 1, hw = 64;
        const curve = (/** @type {number} */ x) => { const v = (x - ex - (x < ex ? 4 : -4)) / hw; return v * v >= 1 ? 0 : Math.pow(1 - v * v, 0.72); }, up = (/** @type {number} */ x) => ey + 8 - (x - ex) * 0.05 - curve(x) * (33 * wide * blink) + (1 - blink) * curve(x) * 12, lo = (/** @type {number} */ x) => ey + 8 - (x - ex) * 0.05 + curve(x) * 19;
        // skin: brow, the fold of the lid, the bag under it, the side of a nose
        m.form([150, 0, 400, H], (x, y) => { const v = (x - ex) / 90, top = up(x), low = lo(x), ball = 26 * Math.exp(-(((x - ex) / 62) ** 2) - ((y - ey) / 44) ** 2), fold = Math.exp(-(((y - top + 15 - v * v * 9) / 3.4) ** 2)) * 4.5 * ramp01(74, 44, Math.abs(x - ex)), bag = Math.exp(-(((y - low - 20) / 6) ** 2)) * 4.2 * Math.exp(-(((x - ex + 14) / 44) ** 4)); return 30 + ball - fold - bag + 18 * Math.exp(-(((y - 62 + (x - ex) * 0.12) / 24) ** 2)) + 34 * ramp01(214, 158, x) + noise(x / 6, y / 5, 3) * 0.35 + noise(x / 34, y / 28, 5) * 3; },
          { r: PALLID, t: 3.5, rough: 0.5, g: 0.12, tex: (x, y) => (noise(x / 5, y / 5, 6) - 0.5) * 0.35 - 0.9 * Math.exp(-(((x - ex) / 74) ** 4) - ((y - ey - 10) / 44) ** 4) });
        // brow: single hairs
        for (let i = 0; i < 90; i++) { const x = 206 + h2(i, 1, 4) * 140, y = 76 - (x - ex) * 0.1 - 14 * Math.exp(-(((x - 250) / 60) ** 2)) + (h2(i, 2, 4) - 0.5) * 15, l = 7 + h2(i, 3, 4) * 8; m.line([[x, y], [x + l, y - 4 - h2(i, 4, 4) * 4 + (x > 290 ? 6 : 0)]], -2.2); }
        if (blink > 0.1) {
          const ix = ex + look[0], iy = ey + 4 + look[1], R = 28, pup = k === 'open' ? 6.5 : 11.5 + Math.round(Math.sin(t * 1.3)) * 0.6;
          m.form([ex - 70, ey - 50, ex + 70, ey + 40], (x, y) => (y < up(x) || y > lo(x) || Math.abs(x - ex) > hw - 5 ? -1 : Math.sqrt(Math.max(0, 5200 - (x - ex) ** 2 - (y - ey - 4) ** 2))), { r: PALLID, t: 4.3, g: 0.5, rough: 0.28,
            pick: (x, y) => { const q = Math.hypot(x - ix, y - iy); return q < pup ? INK : q < R && o.iris !== 'pale' && o.iris !== 'amber' ? SLATE : q < R ? (o.iris === 'pale' ? BRINE : o.iris === 'amber' ? BRONZE : BRINE) : null; },
            tex: (x, y) => { const q = Math.hypot(x - ix, y - iy), a = Math.atan2(y - iy, x - ix), shade = -1.6 * ramp01(13, 2, y - up(x)) - 0.7 * ramp01(44, 62, Math.abs(x - ex)); if (q < pup) return -4; if (q < R) return shade + (q > R - 3 ? -1.9 : q < pup + 4 ? 0.9 : 0) + (h2(Math.floor(a * 15), q / 9, 8) - 0.5) * 1.7 + (y > iy ? 0.4 : -0.7) - 1.1; return shade - 0.5 + (noise(x / 5, y / 2.2, 9) > 0.72 && Math.abs(x - ex) > 30 ? -0.9 : 0); } });
          for (const [dx, dy, w, h] of [[-12, -14, 6, 8], [-5, -15, 2, 8], [13, 12, 3, 2]]) m.form([ix + dx, iy + dy, ix + dx + w, iy + dy + h], () => 1, { r: P.SALT, t: w > 2 ? 5 : 4, em: 4, rough: 0, tex: (x, y) => (y < up(x) + 1 ? NaN : w === 3 ? -1 : 0) });
        }
        // lids: the wet edge below, lashes above
        for (let x = ex - hw; x <= ex + hw; x++) { const y = lo(x); m.line([[x, y], [x, y + 2]], 0.9); m.line([[x, up(x) - 1], [x, up(x) + 1]], -2.6); }
        for (let i = 0; i < 25; i++) { const x = ex - 54 + (i - i % 3 * 0.72) * 4.5 + h2(i, 1, 6) * 2.5, v = (x - ex) / hw, y = up(x), l = (6 + h2(i, 2, 6) * 11) * (0.7 + 0.3 * blink); m.line([[x, y + 1], [x + v * l * 0.6, y - l * 0.35 * blink + (1 - blink) * l * 0.5], [x + v * l * 1.1, y - l * 0.9 * blink + (1 - blink) * l * 0.8]], -3); }
        for (let i = 0; i < 13; i++) { const x = ex - 40 + i * 7 + h2(i, 3, 6) * 3, v = (x - ex) / hw; m.line([[x, lo(x) + 2], [x + v * 7, lo(x) + 7 + h2(i, 4, 6) * 3]], -1.6); }
      }
      // the door and the post: wood that takes the light on its edge alone
      const wave = k === 'open' && d < 0.25 ? Math.round(ring(d, 9, 0.1) * 2) : 0, L = 196 + wave, Rr = 366;
      m.form([0, 0, L, H], (x) => 30 + Math.min(6, L - x) * 1.2, { r: TIMBER, t: 1.9, g: 0.2, rough: 0.4, tex: (x, y) => (noise(x / 5, y / 60, 2) - 0.5) * 1.6 + (x > L - 3 ? 1.8 : 0) + (noise(x / 9, y / 8, 12) > 0.8 && x > L - 24 ? 1.2 : 0) });
      m.form([Rr, 0, W, H], (x) => 30 + Math.min(5, x - Rr) * 1.2 - (x > 412 && x < 418 ? 4 : 0), { r: TIMBER, t: 1.7, g: 0.2, rough: 0.4, tex: (x, y) => (noise(x / 5, y / 60, 3) - 0.5) * 1.6 });
      if (m.rp[135 * W + 280] === 0) for (let i = 0; i < N; i++) if (!m.rp[i]) { m.rp[i] = rampId(INK); m.tn[i] = 0; m.em[i] = 1; m.ro[i] = 0; }
      // the chain, across the gap, between its two plates
      for (const [x, y, w] of [[176, 211, 17], [384, 211, 13]]) { const p = box(x - w, y - 9, x + w, y + 9, 3); m.cast([x - w, y - 9, x + w, y + 9], p, 3, 5, 0.7, 2); m.form([x - w - 1, y - 10, x + w + 1, y + 10], bevel(p, 2), { r: BRONZE, t: 2.9, metal: 0.4, g: 0.8, rough: 0.3, tex: (a, b) => (noise(a / 5, b / 5, 41) > 0.68 ? -1 : 0) }); screw(m, x - w + 6, y, 3, x, { r: BRONZE }); }
      for (let i = 0; i < 13; i++) { const x = 186 + i * 16, y = 210 + Math.sin((i / 12) * Math.PI) * 17 + (wave ? jit(t, 24, i) * 1.5 : 0), f = (/** @type {number} */ a, /** @type {number} */ b) => Math.abs(oval(x, y, 10, i % 2 ? 2.8 : 6, 0.12 * (6 - i) * -0.25)(a, b)) - 1.9; m.cast([x - 13, y - 9, x + 13, y + 9], f, 3, 6, 0.6, 2); m.form([x - 13, y - 9, x + 13, y + 9], dome(f, 2), { r: BRONZE, t: 3.6, metal: 1, g: 1, rough: 0 }); }
    },
  },

  // ---- fire --------------------------------------------------------------------------------------------------------------------------
  candle: {
    def: { state: 'lit' }, mark: [196, 120], keys: [0, 0.5, 2.6, 3, 4, 6],
    lit: (t, o) => { const k = candleAt(o, t); return { amb: 0.07, lamps: [{ x: 196 + k.lean * 0.5, y: 84 - k.h * 0.4, z: 46, k: 1.75 * k.k, r: 150, c: 'fire' }, { x: 470, y: 10, z: 120, k: 0.22, r: 300, c: 'moon' }], rim: [1, -0.2, 0.08], far: 0.3 + 0.7 * k.k }; },
    back(m, o) { plaster(m, { r: SLATE, t: 2.6 }, 14); m.form([330, 0, 440, 190], bevel(box(336, -20, 434, 186), 6, 1.2), { r: TIMBER, t: 2.4 }); m.form([346, 0, 424, 176], () => 1, { r: NAVY, t: 2.3, tex: (x, y) => (Math.abs(x - 385) < 3 || Math.abs(y - 84) < 3 ? -2 : 0) }); },
    focus: () => 7,
    still(m) {
      // table, seen low: it runs back into the dark
      m.form([0, 196, W, H], () => 1, { r: TIMBER, t: 3, g: 0.3, tilt: [0, -0.75], rough: 0.5, tex: (x, y) => { const z = 60 / (y - 188), u = (x - 240) * z, k = Math.floor(z * 1.9 + 9), ring1 = Math.abs(((z * 11 + noise(u / 60, k, 3) * 3) % 1 + 1) % 1 - 0.5); return (ring1 > 0.42 ? -0.8 : 0) + (noise(u / 30, z * 5, 6) - 0.5) + (Math.abs(z * 1.9 + 9 - k) < 0.05 ? -1.6 : 0) - (y < 206 ? 0.8 : 0); } });
      const C = 196, sau = oval(C, 226, 92, 21);
      m.cast([90, 200, 300, 250], sau, 4, 9, 0.85, 4);
      m.form([90, 198, 330, 256], (x, y) => { const d = -sau(x, y); return d < 0 ? -1 : d < 4 ? 30 + d : 34 - Math.min(5, d - 4) * 0.9; }, { r: BRONZE, t: 3.1, metal: 0.55, g: 0.8, tilt: [0, -0.55], rough: 0.15, tex: (x, y) => (noise(x / 14, y / 5, 4) - 0.5) * 1.2 });
      const ear = (/** @type {number} */ x, /** @type {number} */ y) => Math.abs(oval(304, 214, 20, 15)(x, y)) - 4; m.cast([276, 190, 332, 236], ear, 5, 6, 0.7, 3); m.form([276, 190, 332, 236], dome(ear, 4), { r: BRONZE, t: 3.2, metal: 0.9, g: 0.8, rough: 0.05 });
      // the candle with its runs of wax
      const body = melt(7, box(C - 24, 98, C + 24, 222, 5), stick(C - 23, 108, C - 25, 176, 4, 7), stick(C + 15, 104, C + 19, 142, 4.5, 7), stick(C + 25, 110, C + 26, 200, 3, 6), stick(C - 6, 104, C - 8, 124, 3, 5), oval(C, 220, 42, 9), stick(C - 30, 216, C - 52, 222, 5, 7));
      m.cast([C - 70, 90, C + 60, 236], body, 0, 3, 0.6, 3);
      m.form([C - 66, 88, C + 60, 236], (x, y) => { const d = -body(x, y); return d < 0 ? -1 : 40 + Math.sqrt(Math.max(0, 24 * 24 - (24 - Math.min(24, d)) ** 2)); }, { r: IVORY, t: 3.6, g: 0.45, rough: 0.35, tex: (x, y) => 1.5 * ramp01(150, 98, y) - 0.9 * ramp01(160, 220, y) });
      m.form([C - 22, 94, C + 22, 110], (x, y) => (oval(C, 101, 21, 6)(x, y) < 0 ? 1 : -1), { r: IVORY, t: 5.4, rough: 0.1, tilt: [0, -0.5] });
      // spent matches and their box
      for (const [x, y, a, n] of [[66, 240, 0.3, 46], [84, 252, -0.25, 44], [338, 250, 2.8, 42]]) { const ex = x + Math.cos(a) * n, ey = y + Math.sin(a) * n * 0.4, f = stick(x, y, ex, ey, 1.8); m.cast([Math.min(x, ex) - 4, y - 24, Math.max(x, ex) + 4, y + 24], f, 1, 3, 0.7, 1); m.form([Math.min(x, ex) - 4, Math.min(y, ey) - 4, Math.max(x, ex) + 4, Math.max(y, ey) + 4], dome(f, 2), { r: PAPER, t: 2.8, rough: 0.2, tex: (px, py) => -3.4 * ramp01(0.35, 0.5, Math.hypot(px - x, (py - y) * 2) / n * (a > 2 ? 1 : 1)) * ((Math.floor(px) & 1) ? 1 : 0.9) }); }
    },
    live(m, t, o) {
      const q = candleAt(o, t), x = 196, y = 98;
      m.form([x - 4, y - 14, x + 5, y + 4], flat(stick(x, y + 2, x + 1, y - 9, 1.6)), { r: INK, t: 3, rough: 0 });
      if (q.h > 2) flame(m, x + 1, y - 5, q.h, q.lean, t); else m.form([x - 1, y - 12, x + 4, y - 8], () => 1, { r: FLAME, t: 2 + (Math.floor(t * 4) & 1) - Math.min(2, q.out * 0.4), em: 4, rough: 0 });
      // a run of wax that is still moving
      const r = (t * 5) % 74; m.form([x - 30, 108, x - 16, 196], dome(stick(x - 22, 108 + r * 0.6, x - 23, 110 + r, 2.2, 3.6), 4), { r: IVORY, t: 4.6, g: 0.6, rough: 0.1, keepShade: true });
    },
    over(c, t, o) { const q = candleAt(o, t); if (q.out > 0) smoke(c, 197, 86, q.out, t); },
  },
};
/** of a candle: how high, how it leans, how much light, s since it went out */
function candleAt(/** @type {any} */ o, /** @type {number} */ t) {
  const { s: k, d, u } = now(o, t), n = jit(t, 6, 2), sway = Math.sin(t * 1.9) * 1.5 + jit(t, 5, 9) * 1.5;
  if (k === 'out') return { h: d < 0.35 && u >= 0 ? 30 * (1 - d / 0.35) : 0, lean: 22 * Math.min(1, d * 4), k: d < 0.35 && u >= 0 ? 0.6 * (1 - d / 0.35) : 0.02, out: u >= 0 ? d : 9 + t };
  if (k === 'gust') { const g = Math.exp(-((d % 3.2) - 0.7) * ((d % 3.2) - 0.7) * 4); return { h: 54 - 28 * g + n * 3, lean: sway + 34 * g + jit(t, 12, 4) * 6 * g, k: 1 - 0.5 * g + n * 0.05, out: 0 }; }
  if (k === 'low') return { h: 15 + n * 3, lean: sway * 0.5, k: 0.4 + n * 0.05, out: 0 };
  return { h: 52 + n * 3, lean: sway, k: 0.96 + n * 0.045, out: 0 };
}
/** a thread of smoke that curls as it rises @param {Canvas} c @param {number} x @param {number} y @param {number} age @param {number} t */
function smoke(c, x, y, age, t) {
  const top = Math.min(y + 6, age * 46);
  for (let k = 0; k < top; k++) { const u = k / 90, px = x + Math.sin(k * 0.055 - t * 2.1) * (1 + u * 10) + Math.sin(k * 0.13 - t * 3.3) * u * 4, w = 1 + u * 4.5, a = 0.5 * Math.exp(-u * 1.1) * ramp01(0, 10, top - k) * Math.exp(-Math.max(0, age - 4) / 3); for (let i = -w; i <= w; i++) c.veil(px + i, y - k, 0x8a96a4, a * (1 - Math.abs(i) / (w + 1))); }
}
/** of a key in its lock: how far it is turned, pushed from behind, and how its tag swings (a dot at a time) */
function keyAt(/** @type {any} */ o, /** @type {number} */ t) {
  const { s: k, d, u } = now(o, t), a = k === 'turn' ? (d < 0.35 ? ease(d / 0.35) * 0.18 : d < 0.9 ? 0.18 + jit(d, 10, 3) * 0.03 : d < 1.5 ? 0.18 + ease((d - 0.9) / 0.6) * 1.39 : 1.57 + ring(d - 1.5, 7, 0.1) * 0.08) : k === 'rattle' ? (d % 1.9 < 0.75 ? jit(d, 16, 4) * 0.16 : 0) : 0, push = k === 'rattle' && d % 1.9 < 0.75 ? Math.round(jit(d, 16, 5) * 1.5) : 0, sway = Math.sin(d * 5.2) * Math.exp(-d / 1.6) * (u >= 0 && k !== 'still' ? 0.3 : 0.05) + Math.sin(t * 2.1) * 0.02;
  return { a: Math.round(a * 60) / 60, push, sway: Math.round(sway * 62) / 62 };
}

/** a fingertip that comes from a side: to (x, y), pointing along a, wide r, of skin or glove @param {Pad} m */
function finger(m, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ a, /** @type {number} */ r, /** @type {number} */ len, /** @type {ArrayLike<number>} */ skin = FLESH, t = 3.3, nail = true) {
  const c = Math.cos(a), s = Math.sin(a), at = (/** @type {number} */ u, v = 0) => [x - c * u - s * v, y - s * u + c * v], p = [at(r), at(len * 0.34, r * 0.1), at(len * 0.68, -r * 0.25), at(len, 0)];
  const f = limbs([[...p[0], ...p[1], r, r * 1.02], [...p[1], ...p[2], r * 1.1, r * 1.12], [...p[2], ...p[3], r * 1.2, r * 1.3]].map((q) => /** @type {number[]} */ (q)));
  const X = p.map((q) => q[0]), Y = p.map((q) => q[1]), B = [Math.min(...X) - r * 1.5, Math.min(...Y) - r * 1.5, Math.max(...X) + r * 1.5, Math.max(...Y) + r * 1.5];
  m.form(B, f, { r: skin, t, rough: 0.35, g: 0.15, tex: (px, py) => { const u = -((px - x) * c + (py - y) * s), v = -(px - x) * s + (py - y) * c; let d = (noise(px / 9, py / 9, 5) - 0.5) * 0.6; for (const k of [len * 0.34, len * 0.68]) for (const e of [-3, 0.5, 3.5]) if (Math.abs(u - k - e - v * v * 0.012) < 0.6 && Math.abs(v) < r * 0.8) d -= 1; return d; } });
  if (nail) { const n = turned(box(-r * 0.62, -r * 0.55, r * 0.75, r * 0.5, r * 0.45), ...at(r * 1.15, -r * 0.34), a); m.form(B, bevel(n, 1.6, 0.9), { r: skin, t: t + 1, g: 0.7, rough: 0.1 }); }
}
/** a cloth cuff at the end of an arm: a slanted band with folds @param {Pad} m */
function cuff(m, /** @type {number[][]} */ pts, /** @type {ArrayLike<number>} */ r, t = 2.8, sd = 4) {
  const X = pts.map((p) => p[0]), Y = pts.map((p) => p[1]), f = poly(pts);
  m.form([Math.min(...X), Math.min(...Y), Math.max(...X), Math.max(...Y)], (x, y) => { const d = -f(x, y); return d < 0 ? -1 : Math.sqrt(Math.max(0, 900 - (30 - Math.min(30, d)) ** 2)) * 0.8 + noise(x / 19 + y / 60, y / 46, sd) * 11 + (d < 12 && d > 10.4 ? -1.4 : 0); }, { r, t, rough: 0.6, tex: (x, y) => ((Math.floor(x) + Math.floor(y)) % 3 === 0 ? -0.3 : 0) + (-f(x, y) < 1.6 ? 0.9 : 0) });
}
/** of a beacon: the angle its mirror looks to, and how much of it reaches us */
const beacon = (/** @type {any} */ o, /** @type {number} */ t) => { const { s, d } = now(o, t), on = s === 'on' ? Math.min(1, d * 2.2) : s === 'dying' ? (jit(d, 5, 3) > -0.1 ? 0.55 : 0.15) * Math.max(0, 1 - d / 4) : 0, a = (s === 'off' ? 0.4 : t * TAU * 0.62); return { on, a }; };
/** the light behind a door, a lid: how far something is open */
const matchAt = (/** @type {any} */ o, /** @type {number} */ t) => {
  // struck at `at`: a spurt, then a flame that eats the stick; out: a thread of smoke
  const { s, d, u, was } = now(o, t), burn = s === 'burn' ? d : s === 'out' && was === 'burn' ? 9 + 0 * u : -1;
  const eaten = s === 'burn' ? Math.min(46, d * 4.2) : 20, n = jit(t, 12, 5);
  const h = s === 'burn' ? (d < 0.35 ? 26 + 40 * ease(d / 0.35) + n * 9 : 44 + 20 * Math.exp(-(d - 0.35) * 2) + n * 3) : s === 'out' ? Math.max(0, 44 - d * 130) : 0;
  return { s, d, h, eaten: s === 'dark' ? 0 : eaten, k: h > 2 ? (h / 50) * (1 + n * 0.06) : 0.0, spurt: s === 'burn' && d < 0.35, burn, lean: 6 + jit(t, 5, 8) * 4 };
};

Object.assign(SHAPES, /** @type {Record<string, Shape>} */ ({
  // a match struck in the dark: nothing, then a hand
  match: {
    // (held in a clip on a stand; hand: true shows the fingers)
    def: { state: 'dark', to: 'burn', at: 0.8, hand: false }, mark: [206, 120], fps: 24, best: 0.9, keys: [0, 0.9, 1.2, 2, 5],
    lit: (t, o) => { const q = matchAt(o, t); return { amb: 0.045, lamps: [{ x: 178 + q.eaten * 0.9 + q.lean * 0.5, y: 96 - q.h * 0.35, z: 44, k: 1.75 * Math.min(1.35, q.k), r: 125, c: 'fire' }, { x: 470, y: -20, z: 90, k: 0.3, r: 260, c: 'moon' }], far: 0.15 + 0.85 * Math.min(1, q.k) }; },
    back(m) {
      // shelves of a store room, and on the lower one something round with two dark places in it
      m.wall({ r: BRICK, t: 2.6, rough: 0.5, tex: (x, y) => (noise(x / 30, y / 30, 4) - 0.5) * 1.5 });
      for (const y of [78, 196]) { m.cast([0, y, W, y + 10], box(-9, y, 500, y + 10), 0, 14, 0.7, 6); m.form([0, y, W, y + 11], bevel(box(-9, y, 500, y + 10), 4), { r: TIMBER, t: 3.6 }); }
      for (const [x, w, y, h, r] of /** @type {[number, number, number, number, any][]} */ ([[6, 44, 196, 74, GREEN], [56, 30, 196, 52, BRONZE], [128, 34, 78, 60, AQUA], [40, 52, 78, 46, TIMBER], [262, 40, 196, 88, TIMBER], [310, 26, 196, 60, AQUA], [224, 30, 78, 48, OXBLOOD], [290, 60, 78, 64, STEEL]])) { m.cast([x, y - h, x + w, y], box(x, y - h, x + w, y, 5), 14, 4, 0.7, 8); m.form([x, y - h, x + w, y], dome(box(x, y - h, x + w, y, 7), w / 2, 0.8), { r, t: 3.6, g: 0.5 }); }
      m.form([86, 130, 160, 198], dome(melt(10, circle(122, 160, 26), box(108, 170, 138, 196, 6)), 26), { r: IVORY, t: 3.5 }); for (const x of [112, 133]) m.form([x - 8, 150, x + 8, 168], () => 1, { r: INK, t: 1, tex: (a, b) => (oval(x, 159, 6, 7)(a, b) < 0 ? 0 : NaN) });
    }, focus: () => 5,
    still() {},
    live(m, t, o) {
      const q = matchAt(o, t), strike = q.s === 'dark' && o.to === 'burn' ? ease(ramp01(o.at - 0.4, o.at, t)) : 1, ox = Math.round((1 - strike) * 46), oy = Math.round((1 - strike) * 22) + (q.d > 4 && q.s === 'burn' ? Math.round(jit(t, 12, 2)) : 0), A = [352 + ox, 150 + oy], tip = [172 + ox, 104 + oy];
      const along = (/** @type {number} */ u) => [mix(tip[0], A[0], u), mix(tip[1], A[1], u)], f = stick(tip[0], tip[1], A[0], A[1], 4.4, 4.6), len = Math.hypot(A[0] - tip[0], A[1] - tip[1]);
      // the far finger, the stick, the thumb before it
      if (o.hand) m.form([300, 90, W, H], limbs([[402 + ox, 214 + oy, 452 + ox, 208 + oy, 24, 34], [396 + ox, 180 + oy, 450 + ox, 178 + oy, 24, 36], [386 + ox, 236 + oy, 440 + ox, 240 + oy, 20, 30]]), { r: FLESH, t: 2.9, rough: 0.35 });
      if (o.hand) finger(m, 318 + ox, 134 + oy, Math.PI + 0.62, 14, 118, FLESH, 3.2, false); if (o.hand) m.form([380, 50, W, 190], limbs([[405 + ox, 84 + oy, 462 + ox, 132 + oy, 19, 30]]), { r: FLESH, t: 3, rough: 0.35 });
      m.form([tip[0] - 12, tip[1] - 14, A[0], A[1] + 10], (x, y) => { const u = ((x - tip[0]) * (A[0] - tip[0]) + (y - tip[1]) * (A[1] - tip[1])) / (len * len), curl = u * len < q.eaten ? 0.6 + 0.4 * u : 1; return dome(f, 5)(x, y) * curl; }, { r: PAPER, t: 3.4, rough: 0.25, g: 0.1, pick: (x, y) => { const u = ((x - tip[0]) * (A[0] - tip[0]) + (y - tip[1]) * (A[1] - tip[1])) / len; return u < q.eaten ? INK : null; }, tex: (x, y) => { const u = ((x - tip[0]) * (A[0] - tip[0]) + (y - tip[1]) * (A[1] - tip[1])) / len; return u < q.eaten ? 2 + (h2(x / 3, y / 3, 4) > 0.7 ? 1 : 0) : u < q.eaten + 8 ? -2.5 * (1 - (u - q.eaten) / 8) : (h2(x / 11, y / 2, 3) > 0.8 ? -0.7 : 0); } });
      const head = oval(tip[0] + 2, tip[1] + 1, 11, 8.5, 0.25); m.form([tip[0] - 12, tip[1] - 12, tip[0] + 16, tip[1] + 12], dome(head, 9), { r: q.s === 'dark' ? OXBLOOD : INK, t: q.s === 'dark' ? 4.9 : 4, g: 0.3, rough: 0.5 });
      if (!o.hand) { const X = 330 + ox, Y = 138 + oy, arm = stick(X + 26, Y + 12, X + 190, Y + 54, 9, 11), jaw = any(stick(X - 6, Y - 6, X + 40, Y + 2, 6, 8), stick(X - 8, Y + 20, X + 38, Y + 26, 6, 8)); m.form([X - 20, Y - 20, W, H], dome(arm, 9), { r: IRON, t: 3.2, metal: 0.6, g: 0.5, rough: 0 }); m.form([X - 20, Y - 20, X + 60, Y + 44], bevel(jaw, 4), { r: BRONZE, t: 3.6, g: 0.4, rough: 0 }); m.form([X + 26, Y + 2, X + 46, Y + 24], dome(circle(X + 36, Y + 13, 8), 9), { r: BRONZE, t: 4.2, g: 0.6, rough: 0 }); }
      if (o.hand) finger(m, 314 + ox, 156 + oy, Math.PI - 0.22, 17, 128, FLESH, 3.5);
      if (o.hand) cuff(m, [[446 + ox, 70], [500, 60], [500, 290], [424 + ox, 290], [434 + ox, 176]], SLATE, 3.2);
      if (q.h > 2) { const [fx, fy] = along(Math.max(0, q.eaten - 7) / len); flame(m, fx, fy + 7, q.h * 1.25, q.lean, t, q.spurt ? 0.34 : 0.27); }
      if (q.spurt) for (let i = 0; i < 16; i++) { const a = h2(i, 1, 4) * TAU, r = q.d * (60 + h2(i, 2, 4) * 130); m.dot(tip[0] + Math.cos(a) * r, tip[1] + Math.sin(a) * r * 0.8 + r * r * 0.01, { r: FLAME, t: 4 - q.d * 6, em: 4 }); m.dot(tip[0] + Math.cos(a) * r + 1, tip[1] + Math.sin(a) * r * 0.8 + r * r * 0.01, { r: FLAME, t: 3 - q.d * 6, em: 4 }); }
    },
    over(c, t, o) { const q = matchAt(o, t); if (q.s === 'out') smoke(c, 190, 100, q.d, t); if (q.s === 'burn') smoke(c, 180 + q.eaten, 96 - q.h, Math.min(1.2, q.d), t); },
  },

  // a storm lantern on a nail; its own light makes the wall
  lantern: {
    def: { state: 'lit' }, mark: [214, 150], fps: 12, keys: [0, 1, 2.6, 3, 5],
    lit: (t, o) => { const q = lampAt(o, t); return { amb: 0.06, lamps: [{ x: 214 + q.x, y: 146, z: 52, k: 1.8 * q.k, r: 170, c: 'fire' }, { x: 480, y: 0, z: 90, k: 0.3, r: 300, c: 'moon' }], rim: [1, -0.3, 0.14] }; },
    still(m) {
      boards(m, [0, 0, W, H], { r: SOIL, t: 3.7, a: 'x', cell: 58, seed: 11, g: 0.1, rough: 0.6 });
      for (const [x, y] of [[36, 20], [39, 78], [35, 136], [452, 32], [449, 148], [454, 204]]) { m.form([x - 4, y - 4, x + 5, y + 5], dome(circle(x, y, 3), 4), { r: RUST, t: 2.6, g: 0.3 }); m.stain(x + 1, y + 10, 3, 12, -0.8, x); }
      // a coat on the next hook, half out of the light; one sleeve hangs oddly long
      const sleeve = (/** @type {number[][]} */ p) => melt(8, ...p.slice(1).map((q, i) => stick(p[i][0], p[i][1], q[0], q[1], 17 - i * 1.5, 16 - i * 1.5)));
      const torso = melt(10, poly([[356, 84], [378, 62], [408, 62], [430, 84], [446, 190], [452, 300], [338, 300], [346, 190]]), circle(392, 72, 18)), arm = sleeve([[364, 92], [346, 160], [338, 226], [336, 292]]), arm2 = sleeve([[426, 92], [448, 150], [458, 214], [460, 300]]);
      m.cast([300, 50, W, H], any(torso, arm, arm2), 20, 10, 0.85, 8);
      const fold = (/** @type {number} */ x, /** @type {number} */ y) => Math.sin(x * 0.2 + noise(x / 26, y / 60, 2) * 8) * 2.6 * ramp01(96, 170, y);
      m.form([320, 50, W, H], (x, y) => { const d = -torso(x, y); return d < 0 ? -1 : 20 + Math.sqrt(Math.max(0, 784 - (28 - Math.min(28, d)) ** 2)) * 0.8 + fold(x, y) - (Math.abs(x - 397 - (y - 120) * 0.02) < 1.2 && y > 108 ? 3 : 0); }, { r: NAVY, t: 3.9, rough: 0.6 });
      for (const f of [arm, arm2]) m.form([310, 60, W, H], (x, y) => { const h = dome(f, 17)(x, y); return h < 0 ? -1 : 26 + h + noise(x / 9 + y / 26, y / 34, 15) * 7; }, { r: NAVY, t: 4.1, rough: 0.6 });
      for (const s of [-1, 1]) { const l = poly([[392, 62], [392 + s * 20, 60], [392 + s * 27, 92], [392 + s * 12, 124], [394, 104]]); m.cast([350, 50, 440, 130], l, 2, 4, 0.7, 2); m.form([350, 50, 440, 130], bevel(l, 3), { r: NAVY, t: 4.5, rough: 0.5 }); }
      for (const [x, y] of [[404, 140], [405, 176], [406, 248]]) { m.cast([x - 5, y - 5, x + 5, y + 5], circle(x, y, 4), 2, 2, 0.6, 1); m.form([x - 5, y - 5, x + 5, y + 5], dome(circle(x, y, 4.4), 5), { r: BRONZE, t: 4, metal: 0.8, g: 0.9, rough: 0 }); } m.line([[405, 210], [408, 216], [405, 221]], 5, undefined, PAPER);
      m.form([384, 30, 402, 60], dome(stick(392, 34, 394, 54, 4, 3), 4), { r: IRON, t: 3.2, metal: 0.6, g: 0.6 });
      m.form([204, 0, 226, 26], dome(any(stick(214, 2, 214, 18, 3.4), stick(214, 18, 222, 14, 3)), 4), { r: IRON, t: 3.2, metal: 0.6, g: 0.6 });
    },
    live(m, t, o) {
      const q = lampAt(o, t), X = 214, dx = (/** @type {number} */ y) => q.x * (y - 18) / 150, cx = (/** @type {number} */ y) => X + dx(y);
      // what a swinging thing does: rows slide
      const sk = (/** @type {Fn} */ f) => (/** @type {number} */ x, /** @type {number} */ y) => f(x - dx(y), y), sw = Math.abs(q.x) * 1.7 + 2, at2 = (/** @type {number} */ x0, /** @type {number} */ y0, /** @type {number} */ x1, /** @type {number} */ y1) => [x0 - sw, y0, x1 + sw, y1], Bb = at2(144, 12, 284, 106), Bw = at2(142, 66, 286, 224), Bc = at2(172, 26, 256, 96), Bg = at2(162, 82, 266, 212), Bt = at2(134, 200, 294, H);
      const bail = sk((x, y) => (y < 104 ? Math.abs(oval(X, 104, 66, 88)(x, y)) - 2 : 9)); m.cast(Bb, bail, 9 + q.x * 0.4, 7, 0.6, 2); m.form(Bb, dome(bail, 2), { r: IRON, t: 3.8, metal: 0.8, g: 0.7, rough: 0 });
      const tube = (/** @type {number} */ g) => any(stick(X + g * 20, 76, X + g * 48, 78, 6, 6.5), stick(X + g * 48, 78, X + g * 61, 92, 6.5), stick(X + g * 61, 92, X + g * 62, 184, 6.5), stick(X + g * 62, 184, X + g * 54, 214, 6.5, 8)), wire = sk(any(tube(-1), tube(1)));
      const cap = sk(melt(3, poly([[184, 92], [180, 86], [190, 72], [194, 52], [234, 52], [238, 72], [248, 86], [244, 92]]), box(188, 40, 240, 52, 4), box(199, 30, 229, 42, 5))), tank = sk(melt(6, box(140, 222, 288, 296, 20), box(176, 206, 252, 230, 6)));
      m.cast(Bw, wire, 16, 10, 0.6, 7); m.cast(Bc, cap, 16, 10, 0.75, 7); m.cast(Bt, tank, 16, 10, 0.75, 7);
      const globe = sk(oval(X, 149, 48, 63));
      // glass: the flame through it, its edge, a crack
      m.form(Bg, both2(globe, 82, 210), { r: q.k > 0.06 ? FLAME : SLATE, t: q.k > 0.06 ? 1.6 : 3, em: q.k > 0.06 ? 4 : 0, rough: 0.8, tex: (x, y) => { const d = Math.hypot((x - cx(y)) / 45, (y - 146) / 64), g = Math.exp(-(((x - cx(y)) / 24) ** 2) - ((y - 150) / 36) ** 2); return q.k > 0.06 ? g * 3.2 * q.k + (d > 0.93 ? 1.3 : d > 0.86 ? -0.4 : 0) - 1.2 + (y < 110 ? -0.7 * ramp01(112, 90, y) : 0) : (d > 0.93 ? 1 : -1); } });
      if (q.h > 2) flame(m, cx(178) + 0, 182, q.h, q.x * -0.25 + jit(t, 6, 3) * 2, t, 0.26);
      m.form([X - 20 + dx(190), 180, X + 20 + dx(190), 210], bevel(sk(poly([[200, 184], [228, 184], [236, 208], [192, 208]])), 3), { r: BRONZE, t: 3.3, metal: 0.8, g: 0.8, rough: 0.05 });
      for (const f of [-1, 1].map((g) => (/** @type {number} */ x, /** @type {number} */ y) => Math.abs(x - cx(y) - g * 44 * Math.sin((y - 148) / 58 * 1.45)) * 0.72 - 1.2 + (globe(x, y) > 1 || y < 92 || y > 206 ? 9 : 0))) m.form(Bg, flat(f), { r: INK, t: 2.4, rough: 0 });
      m.form(Bw, dome(wire, 6.5), { r: RUST, t: 3.5, metal: 0.45, g: 0.8, rough: 0.3, tex: (x, y) => (noise((x - dx(y)) / 6, y / 9, 8) > 0.68 ? -1 : 0) });
      m.form(Bc, (x, y) => (cap(x, y) > 0 ? -1 : 20 + Math.sqrt(Math.max(0, 1400 - (x - cx(y)) ** 2))), { r: RUST, t: 3.2, metal: 0.35, g: 0.5, rough: 0.45, tex: (x, y) => (noise((x - dx(y)) / 9, y / 9, 3) > 0.62 ? -1.1 : 0) + (y > 84 && y < 86 ? 1 : 0) + (y > 54 && y < 64 && Math.abs(((x - cx(y)) / 9 + 20) % 1 - 0.5) < 0.24 ? -2.6 : 0) + (y > 52 && y < 54 ? 0.9 : 0) });
      m.form(Bt, (x, y) => (tank(x, y) > 0 ? -1 : 20 + Math.sqrt(Math.max(0, 4900 - (x - cx(y)) ** 2)) * 0.9 + Math.min(6, -tank(x, y))), { r: RUST, t: 3.3, metal: 0.35, g: 0.6, rough: 0.45, tex: (x, y) => (noise((x - dx(y)) / 11, y / 8, 5) > 0.6 ? -1.1 : 0.1) + (noise((x - dx(y)) / 4, y / 4, 6) > 0.84 ? 1.1 : 0) });
      const cock = sk(any(stick(282, 236, 300, 236, 3), circle(306, 236, 8))); m.form(at2(276, 226, 318, 248), dome(cock, 5), { r: BRONZE, t: 3.4, metal: 0.7, g: 0.9, rough: 0 });
    },
    over(c, t, o) { const q = lampAt(o, t); for (let y = 100; y < 190; y++) { const x = 214 + q.x * (y - 18) / 150; if (y < 158) { c.veil(x - 30, y, 0xfff0c8, 0.5); c.veil(x - 29, y, 0xfff0c8, 0.34); } } if (q.out > 0) smoke(c, 214 + q.x, 30, q.out, t); },
  },

  // a caged beacon: its light goes round the wall, never off and on
  warning_lamp: {
    def: { state: 'on' }, mark: [180, 128], fps: 12, keys: [0, 0.4, 0.8, 1.2, 2.7, 3.2],
    lit: (t, o) => { const { on, a } = beacon(o, t), c = Math.cos(a), f = Math.sin(a); return { amb: 0.1, lamps: [{ x: 186 + c * 210, y: 118, z: 46, k: 1.5 * on * (0.35 + 0.65 * Math.max(0, 0.55 - f * 0.45)), r: 190, c: 'red' }, { x: 420, y: -30, z: 150, k: 0.42, r: 300, c: 'cold' }], rim: [1, -0.4, 0.12] }; },
    still(m) {
      plaster(m, { r: STONE, t: 2.9 }, 41, 0.86);
      for (const y of [66, 196]) m.form([0, y, W, y + 4], (x, v) => 5 - Math.min(v - y, 3), { r: STONE, t: 2, rough: 0.6 });
      crack(m, 380, 0, 1.9, 13, 52); m.stain(212, 236, 20, 60, -0.6, 17);
      for (let i = 0; i < 5; i++) m.stain(150 + i * 17, 214 + h2(i, 1, 5) * 20, 3, 20 + h2(i, 2, 5) * 22, -0.9, 60 + i, RUST);
      // conduit that comes in from the right and its clips
      const con = any(stick(262, 120, 500, 120, 8), stick(390, 120, 390, 300, 8)); m.cast([250, 100, W, H], con, 4, 12, 0.75, 4); m.form([250, 108, W, H], dome(con, 8), { r: IRON, t: 3.7, metal: 0.4, g: 0.5, rough: 0.35, tex: (x, y) => (noise(x / 10, y / 10, 3) > 0.7 ? -0.9 : 0) });
      m.form([372, 102, 410, 140], dome(circle(390, 120, 15), 14), { r: IRON, t: 3.4, metal: 0.4, g: 0.5 }); screw(m, 390, 120, 4, 0.5);
      for (const x of [320, 450]) { m.form([x - 7, 106, x + 7, 136], bevel(box(x - 6, 108, x + 6, 134, 3), 3), { r: IRON, t: 3.2, g: 0.4, rough: 0.3 }); }
      // the sign, hung crooked, half of its text worn off
      const sg = turned(box(-46, -22, 46, 22, 3), 428, 218, 0.07); m.cast([374, 190, W, 246], sg, 4, 6, 0.7, 3); m.form([374, 190, W, 246], bevel(sg, 2), { r: BRONZE, t: 3.6, rough: 0.5, tex: (x, y) => (noise(x / 8, y / 8, 4) > 0.66 ? -1.6 : 0) });
      m.print('WHEN LIT', 400, 208, { r: INK, t: 2 }); m.print('DO NOT', 402, 217, { r: INK, t: 2 }); m.print('E T R', 404, 226, { r: INK, t: 3 });
      const base = melt(8, circle(186, 122, 84), box(92, 190, 280, 210, 8)); m.cast([80, 20, 300, 230], base, 14, 17, 0.85, 9);
      m.form([80, 20, 300, 230], dome(base, 14, 0.9), { r: IRON, t: 3.5, metal: 0.25, g: 0.5, rough: 0.45, tex: (x, y) => (noise(x / 12, y / 12, 8) > 0.68 ? -0.9 : 0) + (noise(x / 5, y / 5, 9) > 0.86 ? 1 : 0) });
      for (const a of [0.78, 2.36, 3.93, 5.5]) screw(m, 186 + Math.cos(a) * 75, 122 + Math.sin(a) * 75, 5, a * 2);
    },
    live(m, t, o) {
      const { on, a } = beacon(o, t), X = 186, Y = 122, R = 62, c = Math.cos(a), f = -Math.sin(a), B = [X - 80, Y - 80, X + 80, Y + 80];
      // dome of red glass; the mirror behind it as a bright patch that wanders
      m.form(B, dome(circle(X, Y, R), R), { r: RED, t: on > 0.05 ? 1.6 : 1.9, em: on > 0.05 ? 4 : 0, g: 0.9, rough: 0.5, tex: (x, y) => { const u = (x - X) / R, v = (y - Y) / R, rib = (Math.abs(((u / Math.sqrt(Math.max(0.05, 1 - v * v)) * 5.5) % 1 + 1) % 1 - 0.5) > 0.38 ? -0.7 : 0); return rib + (on > 0.05 ? on * (3.9 * Math.exp(-(((u - c * 0.72) / (0.16 + 0.24 * Math.max(0, f))) ** 2) - (v / 0.6) ** 2) * (f > -0.25 ? 0.45 + 0.55 * Math.max(0, f) : 0.12) + 0.7) - Math.hypot(u, v) * 0.9 : 0); } });
      // cage
      for (const g of [-0.62, 0, 0.62]) { const w = (/** @type {number} */ x, /** @type {number} */ y) => { const v = (y - Y) / 72; return v * v > 1 ? 9 : Math.abs(x - X - g * 74 * Math.sqrt(1 - v * v)) - 3; }; m.cast(B, w, 3, 5, 0.5, 2); m.form(B, dome(w, 3.4), { r: IRON, t: 3.8, metal: 0.6, g: 0.9, rough: 0.05 }); }
      for (const g of [-0.45, 0.45]) { const w = (/** @type {number} */ x, /** @type {number} */ y) => { const v = (x - X) / 72; return v * v > 1 ? 9 : Math.abs(y - Y - g * 74 * Math.sqrt(1 - v * v) - (g > 0 && Math.abs(x - X - 20) < 14 ? 4 : 0)) - 3; }; m.form(B, dome(w, 3.4), { r: IRON, t: 3.8, metal: 0.6, g: 0.9, rough: 0.05 }); }
      const ringR = (/** @type {number} */ x, /** @type {number} */ y) => Math.abs(Math.hypot(x - X, y - Y) - 71) - 5; m.form(B, dome(ringR, 5), { r: IRON, t: 3.8, metal: 0.7, g: 0.9, rough: 0.1 });
    },
  },

  // a switch on a wall, a hand that looks for it. off → on lights the wall, off → dead only clicks
  wall_switch: {
    def: { state: 'off', to: 'on', at: 1.8 }, mark: [214, 136], fps: 24, keys: [0, 1.4, 1.9, 2.4, 4],
    lit: (t, o) => { const { s, d, was } = now(o, t), on = s === 'on' || (s === 'fail' && jit(d, 9, 3) > 0.1 && d < 1.3) ? (s === 'fail' ? 0.6 : d < 0.12 ? 0.5 : 1) : 0; void was; return { amb: 0.05 + on * 0.12, lamps: [{ x: 330, y: -60, z: 140, k: 1.3 * on, r: 340, c: o.key ?? 'lamp' }, { x: 20, y: 250, z: 70, k: 0.62, r: 190, c: 'moon' }], rim: [-1, 0.5, 0.12] }; },
    still(m) {
      // striped paper, loose at a seam; the grease of years round the plate
      m.form([0, 0, W, H], (x, y) => 5 + noise(x / 30, y / 40, 3) * 2 + (x > 372 ? 2.4 : 0) - (Math.abs(x - 372) < 2 ? 3 : 0), { r: SEPIA, t: 3.1, rough: 0.5, tex: (x, y) => { const c = ((x + 8) % 46 + 46) % 46, k = Math.floor((x + 8) / 46), v = ((y + k * 23) % 62 + 62) % 62, leaf = Math.hypot((c - 23) / 7, (v - 31) / 15) + Math.abs(Math.sin(v * 0.4)) * 0.3; return (c < 3 ? -0.8 : c > 20 && c < 26 && v > 46 ? -0.5 : 0) + (leaf < 1 ? -0.75 : 0) + (noise(x / 44, y / 40, 5) - 0.5); } });
      m.stain(214, 140, 76, 92, -0.65, 7); m.stain(150, 176, 30, 22, -0.5, 8); m.worn([150, 60, 290, 230], 14, 5, { len: 18, spread: 3, d: 0.8, on: SEPIA });
      const flap = poly([[372, -2], [418, -2], [404, 40], [386, 74], [372, 92]]); m.cast([360, 0, 430, 100], flap, -8, 10, 0.8, 4); m.form([366, 0, 430, 100], (x, y) => (flap(x, y) < 0 ? 10 + (x - 372) * 0.5 : -1), { r: PAPER, t: 2.7, rough: 0.4 });
      const pl = turned(box(-42, -62, 42, 62, 7), 214, 136, 0.025), B = [165, 66, 264, 206]; m.cast(B, pl, 5, 8, 0.8, 4);
      m.form(B, bevel(pl, 4, 1), { r: BRONZE, t: 2.9, metal: 0.3, g: 0.6, rough: 0.35, tex: (x, y) => (noise(x / 20, y / 24, 4) - 0.5) * 1.6 + 0.8 * Math.exp(-(((x - 214) / 22) ** 2) - ((y - 136) / 34) ** 2) });
      m.worn([176, 80, 252, 196], 26, 14, { a: 1.2, len: 10, spread: 2.5, d: 1.1, on: BRONZE }); screw(m, 215, 86, 5, 0.3, { r: BRONZE }); screw(m, 213, 187, 5, 1.3, { r: BRONZE });
      const well = circle(214, 136, 26); m.form(B, (x, y) => { const d = well(x, y); return d > 0 ? -1 : 20 + Math.sqrt(Math.max(0, 64 - (8 + Math.max(-8, d)) ** 2)) * 1; }, { r: BAKELITE, t: 3.2, g: 0.9, rough: 0.1 });
    },
    live(m, t, o) {
      const { s, d, was } = now(o, t), isOn = (/** @type {string} */ k) => (k === 'off' ? -1 : 1), v = s === was ? isOn(s) : mix(isOn(was), isOn(s), ramp01(0, 0.08, d)), ty = 136 + v * 17, tx = 214;
      const lev = stick(tx, 136, tx + 1, ty + v * 3, 8, 7); m.cast([190, 100, 240, 176], lev, 4, 9, 0.75, 3);
      m.form([190, 96, 240, 180], (x, y) => { const h = dome(lev, 9)(x, y); return h < 0 ? -1 : 30 + h * 1.3 + (y - 136) * v * 0.5; }, { r: BAKELITE, t: 4.1, g: 1, rough: 0.05 });
      if (!o.hand) return;
      // a finger comes out of the dark, waits, presses, goes
      const T = o.to !== undefined ? t - o.at : -2, near = ease(ramp01(-1.5, -0.5, T)) * (1 - ease(ramp01(0.8, 2.2, T))), press = ramp01(-0.08, 0, T), px = tx + 6 + (1 - near) * 190 + (T < 0 ? Math.round(jit(t, 6, 3) * 0.8) : 0), py = (T < 0 ? 136 + isOn(o.state) * 17 - 6 : ty - 7) + press * 2 + (1 - near) * 88;
      if (near > 0.01) {
        const A = Math.PI + 0.55, skin = o.glove ? SLATE : FLESH, far = [Math.cos(A), Math.sin(A)], K = [px - far[0] * 150, py - far[1] * 150];
        m.cast([px - 20, py - 30, W, H], stick(px + 14, py + 8, K[0], K[1], 17, 34), 12, 22, 0.7, 9);
        for (const [q, l] of [[46, 1.15], [26, 0.9]]) { const g = limbs([[K[0] - 30, K[1] + q - 20, K[0] + 60, K[1] + q + 20, 20, 24], [K[0] - 30, K[1] + q - 20, K[0] - 8 * l, K[1] + q + 8, 19, 15]]); m.form([K[0] - 60, K[1] - 40, W, H], g, { r: skin, t: 2.9, rough: 0.35, g: 0.1 }); }
        finger(m, px, py, A, 15, 160, skin, 3.4, !o.glove);
        cuff(m, [[K[0] + 44, K[1] - 44], [K[0] + 220, K[1] - 10], [K[0] + 220, K[1] + 220], [K[0] - 6, K[1] + 108]], NAVY, 3.2);
      }
    },
  },
}));
/** of a lantern: how far it swings, flame, light */
function lampAt(/** @type {any} */ o, /** @type {number} */ t) {
  const { s, d, u } = now(o, t), n = jit(t, 6, 4), big = s === 'swing' ? 30 * Math.exp(-d / 9) : 2.5;
  const x = Math.sin(t * 2.5) * big, dead = s === 'out' ? Math.max(0, 1 - d / 0.5) : 1;
  return { x, h: s === 'low' ? 13 + n * 2 : (40 + n * 2) * dead, k: s === 'low' ? 0.42 + n * 0.04 : s === 'out' ? dead * 0.8 : 0.97 + n * 0.04, out: s === 'out' ? (u < 0 ? 9 + d : d) : 0 };
}
/** an outline between two rows */
const both2 = (/** @type {Fn} */ f, /** @type {number} */ y0, /** @type {number} */ y1) => (/** @type {number} */ x, /** @type {number} */ y) => (y < y0 || y > y1 || f(x, y) > 0 ? -1 : 10);

Object.assign(SHAPES, /** @type {Record<string, Shape>} */ ({
  // the handle goes down by itself. press: slowly, then the door gives; rattle: somebody is in a hurry; slam: one blow
  door_handle: {
    def: { state: 'still', to: 'press', at: 2 }, mark: [236, 128], fps: 24, key: (t, o) => { const q = handleAt(o, t); return [q.a, q.gap, q.shake].join(); }, keys: [0, 2.4, 3.5, 4.5, 6.5],
    lit: (t, o) => { const g = handleAt(o, t).gap; return { amb: 0.1, lamps: [{ x: 90, y: -10, z: 110, k: 1.05, r: 250, c: o.key ?? 'cold' }, { x: 470, y: 120, z: 30, k: g > 0 ? 0.9 : 0, r: 60, c: o.behind ?? 'lamp' }], rim: [1, -0.1, 0.16] }; },
    still(m, o) { doorLeaf(m, o, { gap: 0, shake: 0 }); },
    live(m, t, o) {
      const q = handleAt(o, t), sx = q.shake, B = [194, 30, 274, 262]; if (q.gap || sx) doorLeaf(m, o, q);
      // lever: out of its rose, a bend, a worn grip
      const hx = 233 + sx, hy = 112, a = Math.PI - q.a, c = Math.cos(a), s = Math.sin(a), at = (/** @type {number} */ u, v = 0) => [hx + c * u + s * v * 1, hy + s * u - c * v];
      const P1 = at(20, 2), P2 = at(74, 7), P3 = at(128, 3), P4 = at(146, -7), lev = bent([[hx, hy], P1, P2, P3, P4], 10.5, 6.5, 3), LB = [Math.min(hx, P4[0], P3[0]) - 14, Math.min(hy, P4[1], P3[1]) - 14, hx + 14, Math.max(hy, P4[1], P3[1], P2[1]) + 14];
      m.cast(LB, lev, 14, 20, 0.85, 6);
      const rose = circle(hx, hy, 24); m.cast(B, rose, 4, 5, 0.7, 3); m.form([hx - 26, hy - 26, hx + 26, hy + 26], dome(rose, 12, 0.7), { r: BRONZE, t: 3.1, metal: 0.8, g: 0.8, rough: 0.1 });
      m.form(LB, dome(lev, 10), { r: BRONZE, t: 3.4, metal: 1, g: 1, rough: 0.05, tex: (x, y) => { const u = (x - hx) * c + (y - hy) * s; return u > 66 && u < 136 ? 0.35 : (noise(x / 16, y / 16, 4) > 0.74 ? -0.5 : 0); } });
    },
  },

  // through the door: a corridor in a drop of glass. empty → figure → eye
  peephole: {
    def: { state: 'empty' }, mark: [258, 132], fps: 12, keys: [0, 1, 2.6, 3.4, 5],
    lit: () => ({ amb: 0.06, lamps: [{ x: 258, y: 132, z: 30, k: 0.85, r: 150, c: 'lamp' }, { x: -40, y: -60, z: 120, k: 0.55, r: 300, c: 'cold' }] }),
    still(m) {
      boards(m, [0, 0, W, H], { r: TIMBER, t: 2.5, a: 'y', cell: 172, seed: 12, g: 0.3 }); m.worn([150, 20, 400, 250], 30, 31, { a: 1.5, len: 14, spread: 1.2, d: 0.9, on: TIMBER });
      // a strip of tape that used to cover it, hanging by one end
      const tape = turned(box(-17, -60, 17, 46, 1), 372, 190, 0.38); m.cast([310, 110, 440, 270], tape, 8, 12, 0.8, 5); m.form([310, 110, 440, 270], (x, y) => (tape(x, y) < 0 ? 10 + Math.sin((y - x * 0.4) * 0.07) * 6 : -1), { r: PAPER, t: 2.7, rough: 0.5, tex: (x, y) => (h2(x, y / 3, 3) > 0.8 ? -0.6 : 0) + (noise(x / 9, y / 9, 3) - 0.5) });
      const cx = 258, cy = 132, rg = (/** @type {number} */ x, /** @type {number} */ y) => Math.abs(Math.hypot(x - cx, y - cy) - 104) - 13; m.cast([130, 10, 390, 270], circle(cx, cy, 117), 8, 11, 0.85, 7);
      m.form([130, 0, 390, H], dome(rg, 13), { r: BRONZE, t: 3.1, metal: 0.85, g: 0.9, rough: 0.12, tex: (x, y) => (Math.abs(Math.hypot(x - cx, y - cy) - 109) < 0.8 ? -2 : 0) + (noise(x / 9, y / 9, 7) > 0.74 ? -0.8 : 0) });
      for (const a of [0.5, 3.64]) { const x = cx + Math.cos(a) * 104, y = cy + Math.sin(a) * 104; m.form([x - 9, y - 9, x + 9, y + 9], flat(turned(box(-9, -3, 9, 3), x, y, a)), { r: INK, t: 1.5, rough: 0 }); }
    },
    live() {},
    over(c, t, o) {
      const { s, d } = now(o, t), cx = 258, cy = 132, R = 92;
      const step = s === 'figure' ? Math.min(3, 0 + Math.floor(d / 1.4) * (o.comes === false ? 0 : 1)) : 0, fail = s === 'figure' && d % 1.4 < 0.3 && d < 4.6 ? 0.16 : 1;      // the lamp dips, and it is nearer
      for (let y = cy - R; y < cy + R; y++) for (let x = cx - R; x < cx + R; x++) {
        const u = (x + 0.5 - cx) / R, v = (y + 0.5 - cy) / R, r = Math.hypot(u, v); if (r >= 1) continue;
        // a fisheye: the further out, the wider it looks
        const th = r * 1.42, k = r > 0 ? Math.tan(Math.min(1.5, th)) / r : 1.42, X = u * k, Y = v * k; let tone = 0, ramp = CREAM, lit = 0;
        const tw = 1.25 / Math.max(1e-3, Math.abs(X)), tc = 1.15 / Math.max(1e-3, Y > 0 ? 0 : -Y), tf = 1.35 / Math.max(1e-3, Y > 0 ? Y : 0), z = Math.min(tw, tc, tf, 9), px = X * z, py = Y * z;
        const lamp1 = 1.5 / (0.5 + (z - 3.2) ** 2 + (py + 1) ** 2 * 0.5 + px * px * 0.4);
        if (z >= 9) { tone = 1.2; ramp = NAVY; lit = Math.abs(px) < 0.5 && py > -0.6 ? 1.6 : 0; }
        else if (z === tf) { ramp = OXBLOOD; const e = Math.abs(px); tone = e < 0.6 ? 3 + (Math.abs(e - 0.52) < 0.04 ? -1.4 : 0) + (Math.floor(z * 3) & 1 ? 0.25 : 0) : 2; if (e > 0.6) ramp = TIMBER; lit = lamp1; }
        else if (z === tc) { ramp = CREAM; tone = 2.4; lit = lamp1 * 1.5; if (Math.abs(z - 3.2) < 0.34 && Math.abs(px) < 0.24) { tone = 6; lit = 2; } }
        else { ramp = py > 0.25 ? GREEN : CREAM; tone = 3; lit = lamp1; if (Math.abs(py - 0.25) < 0.04) tone = 1.4; const w = ((z + (px > 0 ? 0.9 : 0)) % 2.4) - 0.3; if (w > 0 && w < 0.9 && py > -0.62 && z > 1.2) { ramp = TIMBER; tone = 2.6; if (w < 0.07 || w > 0.83 || py < -0.55) tone = 1.2; if (w > 0.66 && w < 0.74 && Math.abs(py - 0.3) < 0.07) { ramp = BRONZE; tone = 5; } } }
        // somebody: first far off, then not
        if (s === 'figure') { const zf = [5.2, 3.5, 2.1, 1.2][step]; if (z > zf) { const d2 = someone((X * zf + 0.1) * 56, (Y * zf + 0.52) * 56 + (step === 3 ? 4 : 0)); if (d2 < 0) { ramp = INK; tone = d2 > -1.1 && X * zf + 0.1 > 0 ? 3 : 1.5; lit = 0.6; } } }
        let st = tone + 1.5 * Math.log2(Math.max(0.05, (0.13 + lit * 0.62) * fail) / 0.5) - Math.max(0, r - 0.78) * 9 + bayer(x, y) * 0.7 + grain(x, y, 4) * 0.35;
        if (s === 'eye') { // the other side looks in
          const e = Math.hypot(u + 0.1, v), w = Math.round(jit(t, 1.5, 4) * 2) / 40, ir = Math.hypot(u + 0.1 - w, v), lid = Math.abs(v) - (0.62 - 0.35 * u * u) * ((t + 1) % 3.7 < 0.12 ? 0.1 : 1), a = Math.atan2(v, u + 0.1 - w); void e;
          ramp = ir < 0.5 ? BRINE : PALLID; st = ir < 0.22 ? 0 : ir < 0.5 ? 2.6 + (h2(Math.floor(a * 14), ir * 9, 5) - 0.5) * 1.8 - (ir > 0.44 ? 1.6 : 0) : 4 - Math.abs(u) * 1.2 + (Math.abs(Math.sin(v * 21 + noise(x / 8, y / 8, 6) * 5 + Math.abs(u) * 4)) < 0.1 && Math.abs(u) > 0.55 ? -1 : 0);
          if (lid > 0) { ramp = FLESH; st = 2 - lid * 3; } if (Math.hypot(u + 0.22, v + 0.18) < 0.07) { ramp = P.SALT; st = 6; } st += bayer(x, y) * 0.5 - Math.max(0, r - 0.7) * 6;
        }
        c.put(x, y, shown(rampId(ramp), clamp(Math.round(st), 0, 6), tintId('lamp'), lit > 0.8 ? 3 : lit > 0.4 ? 2 : 1));
      }
      for (let a = 2.9; a < 4.3; a += 0.008) for (let k = 0; k < 3; k++) c.veil(cx + Math.cos(a) * (R - 6 - k), cy + Math.sin(a) * (R - 6 - k), 0xe8f0f4, 0.34 * Math.sin((a - 2.9) / 1.4 * Math.PI));
    },
  },

  // a needle that climbs where it should not; burst: it hits the pin and the glass goes
  pressure_gauge: {
    def: { state: 'steady', to: 'rise', at: 1.5 }, mark: [266, 140], fps: 24, keys: [0, 2.5, 4, 7],
    lit: (t, o) => ({ amb: 0.13, lamps: [{ x: 110, y: -10, z: 110, k: 1.3, r: 270, c: o.key ?? 'fluor' }, { x: 470, y: 260, z: 60, k: 0.55, r: 170, c: 'red' }], rim: [1, 0.5, 0.2] }),
    back(m) { m.wall({ r: IRON, t: 2.6, tex: (x, y) => (noise(x / 40, y / 30, 3) - 0.5) * 2 }); for (const [x, w] of [[24, 46], [392, 64], [118, 26]]) { m.cast([x, 0, x + w, H], box(x, -20, x + w, 300), 16, 0, 0.8, 10); m.form([x, 0, x + w, H], dome(box(x, -40, x + w, 320), w / 2), { r: x === 392 ? OXBLOOD : STEEL, t: 3.2, g: 0.6 }); } m.form([0, 196, W, 232], dome(box(-40, 196, 540, 230), 17), { r: GREEN, t: 3.2, g: 0.5 }); },
    focus: () => 6,
    still(m) {
      const cx = 266, cy = 138, R = 104;
      const pipe = box(246, 232, 290, 320); m.form([240, 226, 296, H], dome(pipe, 22), { r: BRONZE, t: 2.8, metal: 0.7, g: 0.7, rough: 0.2 }); const nut = box(234, 244, 302, 264, 3); m.form([232, 242, 304, 266], (x, y) => (nut(x, y) < 0 ? 24 + Math.min(4, -nut(x, y)) + (x < 252 ? (x - 252) * 0.5 : x > 284 ? (284 - x) * 0.5 : 0) : -1), { r: BRONZE, t: 3.2, metal: 0.6, g: 0.8, rough: 0.1 });
      m.form([cx - R - 18, cy - R - 18, cx + R + 18, cy + R + 18], (x, y) => { const d = Math.hypot(x - cx, y - cy) - R; return d > 17 || d < -1 ? -1 : 30 + (d > 8 ? Math.sqrt(Math.max(0, 81 - (d - 8) ** 2)) * 1.2 : 11 - Math.max(0, 3 - d) * 1.5); }, { r: BRONZE, t: 3.2, metal: 0.85, g: 1, rough: 0.12, tex: (x, y) => (noise(x / 13, y / 13, 6) > 0.7 ? -0.9 : 0) + (noise(x / 5, y / 5, 7) > 0.85 ? -0.7 : 0) });
      for (const a of [0.9, 2.4, 3.9, 5.4]) screw(m, cx + Math.cos(a) * (R + 9), cy + Math.sin(a) * (R + 9), 4.5, a * 3, { r: BRONZE });
      m.form([cx - R, cy - R, cx + R, cy + R], dish(circle(cx, cy, R), 5, 1.5), { r: IVORY, t: 3.5, rough: 0.4, pick: (x, y) => { const d = Math.hypot(x - cx, y - cy), v = ((Math.atan2(y - cy, x - cx) * 180 / Math.PI - 135 + 720) % 360) / 27; return d > 76 && d < 86 && v > 7.5 && v < 10 ? RED : null; }, tex: (x, y) => {
        const d = Math.hypot(x - cx, y - cy), v = ((Math.atan2(y - cy, x - cx) * 180 / Math.PI - 135 + 720) % 360) / 27; let q = (noise(x / 30, y / 26, 4) - 0.5) * 0.9 - (y > cy + 50 ? noise(x / 12, y / 7, 8) * 1.3 : 0);
        if (v <= 10.03 || v > 13.3) { const n = Math.abs(v * 5 - Math.round(v * 5)) * d * 0.0942, big = Math.round(v * 5) % 5 === 0; if (d > 86 && d < 88) return -3; if (d > (big ? 72 : 79) && d < 87 && n < (big ? 1.5 : 0.7)) return -3.2; if (d > 76 && d < 86 && v > 7.5 && v < 10) return -0.5; }
        return q;
      } });
      for (let i = 0; i <= 10; i += 2) { const a = (135 + i * 27) * Math.PI / 180, s = String(i * 20), w = s.length * 5.4; m.text(s, cx + Math.cos(a) * 57 - w, cy + Math.sin(a) * 55 - 7, 14, { r: INK, t: 2, w: 2, gap: 0.4 }); }
      m.print('PSI', cx - 6, cy + 34, { r: INK, t: 2.5 }); m.print('BOILER 2', cx - 16, cy + 82, { r: INK, t: 2.5 });
    },
    live(m, t, o) {
      const cx = 266, cy = 138, v = gaugeAt(o, t), a = (135 + v * 27) * Math.PI / 180, f = turned(any(poly([[-26, -3.6], [70, -1.1], [82, 0], [70, 1.1], [-26, 3.6]]), circle(-24, 0, 7)), cx, cy, a), B = [cx - 92, cy - 92, cx + 92, cy + 92];
      m.cast(B, f, 6, 9, 0.6, 2); m.form(B, bevel(f, 1.5), { r: INK, t: 4, g: 0.5, rough: 0, keepShade: true }); m.form([cx - 12, cy - 12, cx + 12, cy + 12], dome(circle(cx, cy, 10), 12), { r: BRONZE, t: 3.4, metal: 0.9, g: 1, rough: 0 });
    },
    over(c, t, o) {
      const { s, d } = now(o, t);
      for (let y = 46; y < 120; y++) for (let x = 176; x < 300; x++) { const r = Math.hypot(x - 266, y - 138), a = Math.atan2(y - 138, x - 266); if (r > 84 && r < 97 && a > -2.7 && a < -1.75) c.veil(x, y, 0xe6f2f4, 0.3); }
      const cr = s === 'burst' && d > 0.5 ? Math.min(1, (d - 0.5) * 12) : 0;
      if (cr > 0) for (let i = 0; i < 11; i++) { let x = 318, y = 104, a = i * 0.571 + h2(i, 1, 3) * 0.5; const n = (20 + h2(i, 2, 3) * 90) * cr; for (let k = 0; k < n; k++) { if (k % 13 === 12) a += (h2(i, k, 4) - 0.5) * 0.9; x += Math.cos(a); y += Math.sin(a); if (Math.hypot(x - 266, y - 138) > 102) break; c.veil(x, y, 0xf0f8f8, 0.85); c.veil(x + 1, y + 1, 0x141a1c, 0.5); } }
      if (s === 'burst' && d > 0.5) { steam(c, 366, 92, -0.5, 130, d - 0.5, 0.75, 2, 16); steam(c, 300, 240, 0.25, 90, d - 0.6, 0.6, 9, 10); }
    },
  },

  // green on black. beat → flat is a death; spike: something large answers
  oscilloscope: {
    def: { state: 'beat' }, mark: [196, 136], fps: 24, keys: [0, 0.7, 1.6, 2.8, 4],
    lit: (t, o) => ({ amb: 0.09, lamps: [{ x: 196, y: 136, z: 44, k: 0.85 + 0.25 * Math.abs(traceAt(o, t, 0.5)), r: 150, c: 'crt' }, { x: 480, y: -60, z: 130, k: 0.75, r: 270, c: o.key ?? 'lamp' }], rim: [1, -0.6, 0.12] }),
    still(m) {
      m.form([0, 0, W, H], (x, y) => 20 + noise(x / 60, y / 60, 3) + (x > 380 ? 3 : 0) - (Math.abs(x - 380) < 1 ? 3 : 0), { r: GREEN, t: 3.1, rough: 0.45, g: 0.2, tex: (x, y) => (noise(x / 9, y / 9, 5) > 0.8 ? -0.9 : 0) + (noise(x / 40, y / 30, 4) - 0.5) * 0.8 });
      m.worn([0, 0, W, H], 30, 15, { len: 18, spread: 3, d: 1, on: GREEN });
      const bz = box(22, 10, 362, 262, 22), hole = box(44, 30, 340, 242, 16); m.cast([10, 0, 380, H], bz, 4, 6, 0.7, 4); m.form([20, 8, 364, 264], (x, y) => { const d = -bz(x, y), e = hole(x, y); return d < 0 ? -1 : 30 + Math.min(5, d) - (e < 8 ? (8 - Math.max(0, e)) * 1.1 : 0); }, { r: IRON, t: 3.5, metal: 0.25, g: 0.6, rough: 0.3, tex: (x, y) => (noise(x / 8, y / 8, 9) > 0.78 ? -0.9 : 0) });
      for (const [x, y] of [[34, 22], [350, 22], [34, 250], [350, 250]]) screw(m, x, y, 4.5, x + y);
      // knobs, each turned another way; tape with a hand's word on it
      for (const [x, y, r, a] of [[428, 62, 25, 2.2], [424, 140, 19, -0.7], [460, 196, 13, 1.1], [414, 200, 13, 3.9]]) {
        for (let i = 0; i < 11; i++) { const b = 2.3 + i * 0.47; m.line([[x + Math.cos(b) * (r + 5), y + Math.sin(b) * (r + 5)], [x + Math.cos(b) * (r + 9), y + Math.sin(b) * (r + 9)]], 4.6, undefined, PAPER); }
        m.cast([x - r, y - r, x + r, y + r], circle(x, y, r), -7, 9, 0.8, 4); m.form([x - r, y - r, x + r, y + r], (px, py) => { const d = r - Math.hypot(px - x, py - y), q = Math.atan2(py - y, px - x); return d < 0 ? -1 : d < 5 ? 20 + d * 1.8 + (Math.sin(q * 15) > 0 ? 1 : 0) : 29 - Math.max(0, 8 - d) * 0.6; }, { r: BAKELITE, t: 3.3, g: 0.9, rough: 0.1 });
        m.form([x - r, y - r, x + r, y + r], flat(stick(x + Math.cos(a) * r * 0.35, y + Math.sin(a) * r * 0.35, x + Math.cos(a) * r * 0.9, y + Math.sin(a) * r * 0.9, 1.2)), { r: PAPER, t: 4, rough: 0 });
      }
      m.print('VOLTS', 412, 100, { r: PAPER, t: 4 }); m.print('TIME', 410, 168, { r: PAPER, t: 4 });
      const tp = turned(box(-36, -9, 36, 9), 434, 240, -0.06); m.form([392, 226, W, 256], flat(tp), { r: PAPER, t: 3.5, rough: 0.4, tex: (x, y) => (noise(x / 9, y / 9, 4) - 0.5) }); m.line([[406, 243], [409, 236], [412, 243], [414, 239], [418, 243], [421, 236], [424, 243], [430, 240], [436, 242], [441, 235], [443, 243], [450, 239], [458, 241]], -2.4);
      m.form([44, 30, 340, 242], (x, y) => (hole(x, y) < 0 ? 1 : -1), { r: CRT, t: 2, em: 1, rough: 0 });
    },
    live() {},
    over(c, t, o) {
      const hole = box(44, 30, 340, 242, 16), T = tintId('crt'), id = rampId(CRT), lvl = new Float32Array(300 * 216);
      // the spot runs left to right in 1.5 s; what it drew fades behind it
      const sweep = 1.5, N2 = 900;
      for (let i = 0; i < N2; i++) { const age = i / N2 * sweep * 1.05, tt = t - age; if (tt < -1.2) break; const u = ((tt / sweep) % 1 + 1) % 1, x = u * 296, y = 106 - traceAt(o, tt, 0) * 62, y2 = 106 - traceAt(o, tt - 0.0017, 0) * 62, k = Math.exp(-age / 0.5) * 5.2; const lo = Math.min(y, y2), hi = Math.max(y, y2); for (let v = Math.floor(lo); v <= hi; v++) for (let w = -4; w <= 4; w++) { const X = Math.floor(x), Y = v + w; if (X >= 0 && X < 296 && Y >= 0 && Y < 212) { const q = k * (Math.abs(w) < 1.5 ? 1 : 0.45 * (1 - Math.abs(w) / 5)) * (hi - lo > 8 ? 0.75 : 1); if (q > lvl[Y * 300 + X]) lvl[Y * 300 + X] = q; } } }
      for (let y = 30; y < 242; y++) for (let x = 44; x < 340; x++) {
        if (hole(x + 0.5, y + 0.5) > 0) continue; const X = x - 44, Y = y - 30, gx = (X + 0.5 - 148) / 29, gy = (Y + 0.5 - 106) / 25.6, line = Math.abs(gx - Math.round(gx)) < 0.02 || Math.abs(gy - Math.round(gy)) < 0.022, tick = (Math.abs(gy) < 0.09 && Math.abs(gx * 5 - Math.round(gx * 5)) < 0.1) || (Math.abs(gx) < 0.08 && Math.abs(gy * 5 - Math.round(gy * 5)) < 0.11);
        const r = Math.hypot(X - 148, (Y - 106) * 1.25) / 148, s = 1.1 - r * 0.9 + (y % 2 ? 0 : 0.16) + lvl[Y * 300 + X] * (1 + (h2(X / 2, Y / 2, 8) - 0.5) * 0.1) - (line || tick ? (lvl[Y * 300 + X] > 1.2 ? 1 : -0.9) : 0) + bayer(x, y) * 0.6;
        c.put(x, y, shown(id, clamp(Math.round(s), 0, 6), T, 2)); if (lvl[Y * 300 + X] > 3.6) c.glow[y * W + x] = 70;
      }
      for (let y = 34; y < 60; y++) for (let x = 208; x < 330; x++) { const b = 40 + ((x - 196) / 132) ** 2 * 9, e = y - b; if (hole(x, y) < -4 && e > 0 && e < 7 - (x - 208) * 0.012 && Math.abs(x - 282) > 2) c.veil(x, y, 0xd0e4dc, e < 1.2 ? 0.24 : 0.13); }
    },
  },

  // a guard's screen. empty, then somebody at the end of the passage; each time the picture rolls it stands nearer
  cctv_screen: {
    def: { state: 'empty', cam: '04', clock: '02:14' }, mark: [226, 128], fps: 12, keys: [0, 1, 2.6, 4, 6, 8],
    lit: (t, o) => ({ amb: 0.08, lamps: [{ x: 226, y: 130, z: 50, k: 0.8 + 0.06 * jit(t, 8, 3), r: 160, c: 'cold' }, { x: 470, y: 250, z: 50, k: 0.5, r: 120, c: o.key ?? 'lamp' }] }),
    still(m) {
      m.form([0, 0, W, H], (x, y) => 20 + (y > 246 ? -12 : 0) + noise(x / 50, y / 40, 4), { r: IRON, t: 3.1, rough: 0.45, tex: (x, y) => (noise(x / 30, y / 26, 3) - 0.5) + (y > 246 ? -0.8 : 0) });
      const bz = box(30, -16, 424, 246, 20), hole = box(60, 8, 392, 222, 24); m.form([26, 0, 428, 250], (x, y) => { const d = -bz(x, y), e = hole(x, y); return d < 0 ? -1 : 30 + Math.min(7, d) - (e < 14 ? (14 - Math.max(0, e)) * 1.1 : 0); }, { r: SEPIA, t: 3.1, g: 0.35, rough: 0.35, tex: (x, y) => (noise(x / 24, y / 20, 6) - 0.5) * 0.9 - (y > 226 ? 0.3 : 0) });
      m.print('CAM ' + '4', 72, 231, { r: SEPIA, t: 1 }); m.form([398, 228, 408, 238], dome(circle(403, 233, 4), 5), { r: RED, t: 4, em: 4, rough: 0 });
      for (let i = 0; i < 9; i++) m.line([[436, 40 + i * 9], [476, 40 + i * 9]], -2); m.form([436, 150, 476, 190], dome(circle(456, 170, 15), 12), { r: BAKELITE, t: 3.4, g: 0.9, rough: 0.1 });
      // a cup's ring, a note: what the watch before wrote
      const nt = turned(box(-30, -32, 30, 32), 446, 232, 0.11); m.cast([400, 190, W, H], nt, -4, 5, 0.7, 3); m.form([400, 190, W, H], (x, y) => (nt(x, y) < 0 ? 40 + (y - 232) * 0.1 : -1), { r: BRONZE, t: 4.6, rough: 0.35, tex: (x, y) => (noise(x / 20, y / 20, 3) - 0.5) * 0.7 });
      m.print('DO NOT', 428, 213, { r: INK, t: 2 }); m.print('ANSWER', 427, 221, { r: INK, t: 2 }); m.print('IT', 434, 229, { r: RED, t: 2 }); m.line([[425, 236], [462, 240]], -2);
    },
    live() {},
    over(c, t, o) {
      const hole = box(60, 8, 392, 222, 24), { s, d } = now(o, t), T = tintId('cold'), id = rampId(TILE), ink = rampId(INK), A = s === 'figure' ? d : -1, near = A < 0 ? -1 : Math.min(3, Math.floor(A / 2)), since = A < 0 ? 9 : A - near * 2, bad = (A >= 0 && since < 0.3 && A < 6.4) || s === 'lost';
      const roll = ((t * 31) % 330) - 40, tear = bad ? Math.floor(t * 12) : -1;
      for (let y = 8; y < 222; y++) { const row = (y - 8) >> 1, off = bad ? Math.round((h2(row >> 2, tear, 5) - 0.5) * 46) : h2(row, Math.floor(t * 12), 9) > 0.988 ? 5 : 0;
        for (let x = 60; x < 392; x++) {
          if (hole(x + 0.5, y + 0.5) > 0) continue;
          // the picture has dots of two: it is a poor camera
          const bx = ((x + off) >> 1) * 2 + 1, by = (y >> 1) * 2 + 1, U = (bx - 246) / 166, V = (by - 78) / 166, tw = 1.2 / Math.abs(U + (U < 0 ? -1e-3 : 1e-3)), tc = V < 0 ? 0.72 / -V : 99, tf = V > 0 ? 1.5 / V : 99, z = Math.min(tw, tc, tf, 12), px = U * z, py = V * z; let q = 2.5;
          if (z >= 12) q = 0.6; else if (z === tf) q = 2.4 + ((Math.floor(px * 1.7 + 20) + Math.floor(z * 1.1)) & 1 ? 0.5 : 0); else if (z === tc) q = Math.abs(px) < 0.3 && z % 3.2 < 1.1 ? 6 : 1.9; else { q = py > 0.5 ? 1.6 : 2.7; const w = (z + (px > 0 ? 1.3 : 0)) % 3.4; if (w < 1 && py > -0.35) q = w < 0.1 || w > 0.9 ? 0.8 : 1.7; }
          if (z < 12) q += 1.1 * Math.cos(z * TAU / 3.2 - 1) * 0.6 - z * 0.16;
          // on the floor: a chair that lies on its side
          if (z === tf) { if (Math.hypot(px - 0.55, (z - 3.1) * 0.8) < 0.4) q -= 1.1; }
          for (const [a0, b0, a1, b1] of [[306, 190, 344, 184], [306, 190, 302, 172], [344, 184, 340, 166], [302, 172, 340, 166], [306, 190, 292, 200], [344, 184, 352, 198]]) { const vx = a1 - a0, vy = b1 - b0, e = clamp(((bx - a0) * vx + (by - b0) * vy) / (vx * vx + vy * vy), 0, 1); if (Math.hypot(bx - a0 - vx * e, by - b0 - vy * e) < 2.2) q = 0.6; }
          if (near >= 0 && !(bad && h2(row >> 1, tear, 3) > 0.6)) { const zf = [8.5, 5.2, 3, 1.55][near], fx = (U * zf - [0, 0.3, 0.15, 0.02][near]) * 50, fy = (V * zf + [0.4, 0.4, 0.4, 0.5][near]) * 50; if (someone(fx, fy) < 0.2) { q = 0.3; if (near === 3 && Math.abs(Math.abs(fx - 1.2) - 1.9) < 0.6 && Math.abs(fy - 7) < 0.5) q = 5.5; } }
          q += (h2(bx, by + Math.floor(t * 12) * 37, 11) - 0.5) * (bad ? 2.6 : 0.1) + (y & 2 ? -0.35 : 0.1) + (by > roll && by < roll + 34 ? 0.55 : 0) - Math.hypot((x - 226) / 210, (y - 115) / 135) ** 4 * 2;
          if (bad && h2(row >> 2, tear, 7) > 0.84) q = h2(bx >> 2, row + tear, 8) * 4.5;
          c.put(x, y, shown(q < 0.8 ? ink : id, clamp(Math.round(q < 0.8 ? q + 1 : q), 0, 6), T, 2)); c.glow[y * W + x] = q > 4.6 ? 50 : 0;
        } }
      const ss = Math.floor(t) % 60, [hh, mm] = String(o.clock).split(':'), put = (/** @type {string} */ w, /** @type {number} */ X, /** @type {number} */ Y) => { for (let i = 0; i < w.length; i++) { const g = /** @type {any} */ (FONT)[w[i]]; if (g !== undefined) for (let k = 0; k < 15; k++) if (g >> (14 - k) & 1) for (let a = 0; a < 4; a++) { const px = X + i * 8 + (k % 3) * 2 + (a & 1), py = Y + Math.floor(k / 3) * 2 + (a >> 1); c.put(px, py, shown(id, 6, T, 1)); c.fi[py * W + px] = 1; } } };
      if (!bad) { put(`CAM ${o.cam}`, 78, 24); put(`${hh}:${mm}:${String((s === 'figure' && o.stopped !== false ? Math.floor(o.at) : ss) % 60).padStart(2, '0')}`, 300, 24); if (Math.floor(t * 1.2) & 1) { for (let y = 200; y < 208; y++) for (let x = 78; x < 86; x++) if (Math.hypot(x - 81.5, y - 203.5) < 4) c.put(x, y, 0xc83a30); } put('REC', 92, 198); }
      for (let y = 150; y < 206; y++) for (let x = 330; x < 392; x++) { const d = Math.hypot(x - 372, (y - 176) * 1.25) + (noise(x / 4, y / 4, 6) - 0.5) * 2; if (hole(x, y) < -4 && d < 13) c.veil(x, y, 0xdce8f0, d < 6 ? 0.42 : 0.16); }
    },
  },
}));
/** of a handle: its angle, how far the door stands open, its shake */
function handleAt(/** @type {any} */ o, /** @type {number} */ t) {
  const q = handleNow(o, t); return { ...q, a: Math.round(q.a * 120) / 120 };
}
function handleNow(/** @type {any} */ o, /** @type {number} */ t) {
  const { s, d } = now(o, t);
  if (s === 'press') { const a = d < 2.2 ? ease(d / 2.2) * 0.62 + jit(d, 7, 3) * 0.012 : 0.62, g = d > 2.9 ? ease((d - 2.9) / 2.6) * (o.opens === false ? 0 : 64) : 0; return { a: o.opens === false && d > 3.4 ? 0.62 * (1 - ease((d - 3.4) / 0.25)) + ring(d - 3.65, 8, 0.1) * 0.08 : a, gap: Math.round(g), shake: 0 }; }
  if (s === 'rattle') { const on = d % 1.5 < 0.95; return { a: on ? Math.abs(Math.sin(d * 21)) * 0.55 : 0, gap: 0, shake: on ? Math.round(jit(d, 24, 4) * 1.6) : 0 }; }
  if (s === 'slam') { const q = d % 2.4; return { a: ring(q, 11, 0.12) * 0.16, gap: 0, shake: Math.round(ring(q, 12, 0.09) * 5) }; }
  if (s === 'open') return { a: 0.1, gap: 64, shake: 0 };
  return { a: 0, gap: 0, shake: 0 };
}
/** of a gauge: what it shows, 0..10.6 */
function gaugeAt(/** @type {any} */ o, /** @type {number} */ t) {
  const { s, d, u, was } = now(o, t), calm = (o.from ?? 3.1) + jit(t, 8, 3) * 0.035 * (h2(t * 1.3, 2, 4) > 0.4 ? 1 : 0), to = o.value ?? 8.6, full = u < 0 ? to : mix(was === 'rise' ? to : calm, to, 1);
  if (s === 'rise') return Math.min(10.3, mix(calm, full, u < 0 ? 1 : 1 - Math.exp(-d / 1.9)) + jit(t, 14, 6) * 0.1 * Math.min(1, d));
  if (s === 'burst') return d < 0.45 ? mix(u < 0 ? to : calm, 10.5, (d / 0.45) ** 2) : 10.5 + ring(d - 0.45, 13, 0.16) * -0.35 + jit(t, 24, 3) * 0.06;
  if (s === 'drop') return calm * Math.exp(-d / 1.1);
  return calm;
}
/** the height of the trace at a time, -1..1.5 */
function traceAt(/** @type {any} */ o, /** @type {number} */ t, hold = 0) {
  const { s, d } = t < 0 ? { s: o.state, d: t } : now(o, t), q = hold ? t % 0.75 : 0, n = (h2(t * 260, 3, 5) - 0.5) * 0.05, beat = (/** @type {number} */ b) => { const p = ((b % 0.75) + 0.75) % 0.75, g = (/** @type {number} */ m, /** @type {number} */ w, /** @type {number} */ h) => h * Math.exp(-(((p - m) / w) ** 2)); return g(0.1, 0.022, 0.14) + g(0.185, 0.008, -0.2) + g(0.205, 0.009, 1.2) + g(0.228, 0.008, -0.42) + g(0.39, 0.035, 0.24); };
  if (s === 'flat') return n + (d < 0.05 && hold ? 0.5 * q : 0);
  if (s === 'sine') return Math.sin(t * TAU * 3.3) * 0.75 + n;
  if (s === 'spike') return d < 0.9 ? n * 2 : clamp((Math.sin(t * 61) * 0.7 + Math.sin(t * 23.7) * 0.6 + (h2(t * 90, 1, 6) - 0.5)) * Math.min(1.25, (d - 0.9) * 3), -1.55, 1.55);
  return beat(t) + n;
}
/** the leaf of the door with its plate, standing open by q.gap, shaken by q.shake */
function doorLeaf(/** @type {Pad} */ m, /** @type {any} */ o, /** @type {{ gap: number, shake: number }} */ q) {
  const E = 434 - q.gap, sx = q.shake;
  // behind the door: light, and somebody's shadow in it
  const room = (/** @type {number} */ x, /** @type {number} */ y) => 0.9 + 1.9 * Math.exp(-(((x - 424) / 34) ** 2) - ((y - 74) / 70) ** 2) + (y > 214 ? -1.4 : 0) + (Math.abs(x - 398) < 2 ? -0.8 : 0) + (noise(x / 9, y / 12, 3) - 0.5) * 0.5;
  m.form([E - 2, 0, W, H], () => 1, { r: SEPIA, t: 3, em: 4, rough: 0.7, tex: (x, y) => room(x, y) });
  if (o.who !== false) { const X = E + 20 + Math.max(0, 64 - q.gap) * 0.9; m.form([E - 2, 0, W, H], (x, y) => (someone((x - X) / 2.9, (y - 26) / 2.9) < 0.4 ? 1 : -1), { r: INK, t: 2, em: 4, rough: 0.8, tex: (x, y) => (someone((x - X) / 2.9, (y - 26) / 2.9) > -0.9 ? 1.2 : -1) }); }
  m.form([436, 0, W, H], (x) => 20 + Math.min(6, x - 436), { r: PLASTER, t: 2, rough: 0.5, tex: (x, y) => (noise(x / 6, y / 30, 4) - 0.5) + (x < 439 ? 1.5 : 0) });
  // painted door with a panel
  m.form([0, 0, E, H], (x, y) => { const d = box(-60 + sx, -40, 176 + sx, 330, 2)(x, y); return 20 + Math.min(4, E - x) * 1.3 - (d < 0 ? Math.min(7, -d) * 1.1 : 0) + noise(x / 50, y / 60, 3) * 2; }, { r: P.SET_RAMPS.PINE, t: 3, g: 0.3, rough: 0.45, tex: (x, y) => (noise((x - sx) / 7, y / 90, 6) - 0.5) * 0.8 + (noise((x - sx) / 16, y / 18, 9) + (Math.abs(x - 232 - sx) < 46 ? 0.06 : -0.1) > 0.82 ? -1.3 : 0) + (x > E - 3 ? (q.gap > 2 ? 2 : -1.4) : 0) });
  m.worn([250 + sx, 150, 410 + sx, 262], 26, 22, { a: 1.5, len: 20, spread: 0.7, d: 1.3, on: P.SET_RAMPS.PINE });
  const pl = box(204 + sx, 42, 262 + sx, 250, 9), B = [194, 30, 274, 262]; m.cast(B, pl, 9, 10, 0.8, 4);
  m.form(B, bevel(pl, 4), { r: BRONZE, t: 2.9, metal: 0.35, g: 0.7, rough: 0.35, tex: (x, y) => (noise(x / 18, y / 30, 5) - 0.5) * 1.6 + 0.6 * Math.exp(-(((y - 110) / 30) ** 2)) });
  screw(m, 233 + sx, 56, 5, 0.9, { r: BRONZE }); screw(m, 233 + sx, 237, 5, 0.2, { r: BRONZE });
  const kh = any(circle(233 + sx, 186, 7), box(230 + sx, 186, 236 + sx, 204, 1)); m.form([222, 176, 246, 208], (x, y) => { const d = kh(x, y); return d > 2 ? -1 : d > 0 ? 12 + d : 1; }, { r: BRONZE, t: 3.6, metal: 0.5, pick: (x, y) => (kh(x, y) < 0 ? INK : null), tex: (x, y) => (kh(x, y) < 0 ? -2 : 0) });
}

/** where the light of a screw thread, a spoke comes from @param {number} v */
const wrap = (/** @type {number} */ v, /** @type {number} */ n) => ((v % n) + n) % n;
/** of a wheel: its angle. It sticks, gives with a jerk, then goes */
function wheelAt(/** @type {any} */ o, /** @type {number} */ t) {
  const { s, d } = now(o, t);
  if (s === 'turn') return d < 0.9 ? 0.03 * jit(d, 9, 3) + 0.05 * ease(d) : 0.05 + (d - 0.9) * 0.9 + 0.16 * Math.sin((d - 0.9) * 2.6) ;
  if (s === 'spin') return d * d * 2.2 + d * 0.8;
  return jit(t, 8, 4) * (s === 'shake' ? 0.03 : 0);
}
/** a drop that hangs, falls, and is there again: how far along, 0..1 hanging, > 1 falling */
const dripAt = (/** @type {number} */ t, /** @type {number} */ every, /** @type {number} */ off = 0) => { const p = wrap(t + off, every); return p < every - 0.45 ? p / (every - 0.45) : 1 + (p - every + 0.45); };

Object.assign(SHAPES, /** @type {Record<string, Shape>} */ ({
  // a red handwheel on a pipe that weeps
  valve_wheel: {
    def: { state: 'still', to: 'turn', at: 1.5 }, mark: [214, 136], fps: 24, keys: [0, 3, 5],
    lit: (t, o) => ({ amb: 0.1, lamps: [{ x: 130, y: -30, z: 90, k: 1.4, r: 260, c: o.key ?? 'fluor' }], rim: [1, 0.3, 0.3] }),
    back(m) { m.wall({ r: SOIL, t: 2.8, tex: (x, y) => (noise(x / 50, y / 40, 3) - 0.5) * 1.6 + (wrap(y, 64) < 4 ? -1 : 0) }); for (const [x, w, r] of /** @type {[number, number, any][]} */ ([[366, 30, IRON], [424, 48, GREEN], [20, 24, IRON]])) { m.cast([x, 0, x + w, H], box(x, -20, x + w, 300), 14, 0, 0.8, 10); m.form([x, 0, x + w, H], dome(box(x, -40, x + w, 320), w / 2), { r, t: 3.4, g: 0.6 }); } m.form([408, 40, W, 76], () => 1, { r: GLOW, t: 2.5, em: 3, tex: (x, y) => (box(430, 46, 462, 70)(x, y) < 0 ? 0 : NaN) }); },
    focus: () => 6,
    still(m) {
      // the pipe behind, its flange and bonnet
      const pipe = box(-20, 168, 520, 232); m.form([0, 166, W, 234], dome(pipe, 32), { r: GREEN, t: 3, g: 0.5, rough: 0.4, tex: (x, y) => (noise(x / 16, y / 12, 4) + (y > 210 ? 0.14 : 0) > 0.72 ? -1.4 : 0), pick: (x, y) => (noise(x / 16, y / 12, 4) + (y > 210 ? 0.14 : 0) > 0.74 ? RUST : null) });
      for (const x of [300, 322]) { const f = box(x, 148, x + 19, 252, 3); m.cast([x, 140, x + 24, 260], f, 5, 4, 0.7, 3); m.form([x, 146, x + 20, 254], (a, b) => (f(a, b) < 0 ? 40 + Math.sqrt(Math.max(0, 2900 - (b - 200) ** 2)) * 0.6 : -1), { r: GREEN, t: 3.1, g: 0.5, rough: 0.4, tex: (a, b) => (noise(a / 9, b / 9, 6) > 0.68 ? -1.3 : 0) }); }
      for (const y of [160, 186, 214, 240]) m.form([292, y - 7, 350, y + 7], dome(box(293, y - 6, 349, y + 6, 2), 6), { r: RUST, t: 3.1, metal: 0.3, g: 0.5 });
    },
    live(m, t, o) {
      const X = 214, Y = 128, K = 0.86, A = wheelAt(o, t), R = 98, B = [X - 114, Y - 100, X + 114, Y + 100], C = Math.cos(-A), S = Math.sin(-A), back = (/** @type {Fn} */ f) => (/** @type {number} */ x, /** @type {number} */ y) => { const a = x - X, b = (y - Y) / K; return f(a * C - b * S, a * S + b * C); };
      const spokes = back((x, y) => { let d = 1e9; const r = Math.hypot(x, y); if (r > R) return 9; for (let i = 0; i < 5; i++) { const a = i * TAU / 5, v = x * Math.cos(a) + y * Math.sin(a), w = -x * Math.sin(a) + y * Math.cos(a) + Math.sin(v * 0.032) * 9; if (v > 0) d = Math.min(d, Math.abs(w) - 8.5 + v * 0.03); } return d; }), rim = (/** @type {number} */ x, /** @type {number} */ y) => Math.abs(Math.hypot(x - X, (y - Y) / K) - R) - 11.5;
      m.cast(B, any(rim, spokes), 20, 34, 0.85, 8);
      const nk = box(X - 15, Y - 10, X + 21, 200, 4); m.form([X - 20, Y - 12, X + 26, 204], dome(nk, 17), { r: IRON, t: 3.3, metal: 0.6, g: 0.8, rough: 0.1, tex: (x, y) => (wrap(y + x * 0.1, 6) < 2 ? -1.1 : 0) });
      const paint2 = (/** @type {number} */ x, /** @type {number} */ y) => { const a = x - X, b = (y - Y) / K, u = a * C - b * S, v = a * S + b * C; return noise(u / 11 + 30, v / 11 + 30, 5) + noise(u / 4 + 30, v / 4 + 30, 6) * 0.25; };
      m.form(B, dome(spokes, 8), { r: OXBLOOD, t: 3.5, g: 0.6, rough: 0.3, pick: (x, y) => (paint2(x, y) > 0.9 ? IRON : null), tex: (x, y) => (paint2(x, y) > 0.86 ? -0.6 : 0) });
      m.form([X - 124, Y - 100, X + 124, Y + 100], dome(rim, 12), { r: OXBLOOD, t: 3.9, g: 0.9, rough: 0.25, pick: (x, y) => (paint2(x, y) > 0.84 ? IRON : null), tex: (x, y) => { const a = x - X, b = (y - Y) / K, q = Math.atan2(a * S + b * C, a * C - b * S); return (paint2(x, y) > 0.8 ? -0.7 : 0) - (Math.abs(wrap(q * 9, 1) - 0.5) < 0.05 ? 0.7 : 0); } });
      const hub = circle(X, Y, 25); m.cast(B, hub, 5, 7, 0.7, 4); m.form(B, dome(hub, 18), { r: OXBLOOD, t: 3.5, g: 0.8, rough: 0.2 });
      const nut = turned((x, y) => Math.max(Math.abs(x), Math.abs(x * 0.5 + y * 0.866), Math.abs(x * 0.5 - y * 0.866)) - 12, X, Y, A); m.form(B, (x, y) => { const h = bevel(nut, 3, 1.2)(x, y); return h < 0 ? -1 : h + 20; }, { r: IRON, t: 3.9, metal: 0.7, g: 1, rough: 0.05 });
      // a tag wired to the rim: it goes round with the wheel and hangs down
      const ta = A + 2.5, tx = X + Math.cos(ta) * R, ty = Y + Math.sin(ta) * R * K, sw = Math.sin(t * 3.4) * 0.06 + (now(o, t).s === 'still' ? 0 : Math.sin(t * 5) * 0.12), tg = turned(box(-18, 8, 18, 46, 4), tx, ty, sw); m.cast([tx - 40, ty, tx + 50, ty + 70], tg, 12, 18, 0.75, 6); m.line([[tx - 2, ty], [tx - 1, ty + 12]], 4, undefined, STEEL); m.form([tx - 30, ty, tx + 30, ty + 54], bevel(tg, 2), { r: STEEL, t: 3.6, metal: 0.3, g: 0.6, rough: 0.2, tex: (x, y) => (Math.hypot(x - tx, y - ty - 14) < 2.5 ? -3 : 0) });
      m.print('NEVER', tx - 10 - sw * 30, ty + 23, { r: RED, t: 2.4 }); m.print('OPEN', tx - 8 - sw * 36, ty + 31, { r: INK, t: 2 });
      // water at the flange
      const q = dripAt(t, now(o, t).s === 'still' ? 1.7 : 0.7), dy = q < 1 ? 252 + q * 3 : 255 + (q - 1) ** 2 * 300; m.form([318, dy - 6, 330, dy + 6], dome(melt(3, circle(324, dy, q < 1 ? 1.6 + q * 2.4 : 3), stick(324, dy - 5, 324, dy, 0.8)), 4), { r: BRINE, t: 4.4, g: 1, rough: 0 });
    },
    over(c, t, o) { const { s, d } = now(o, t); if (s !== 'still' && d > 1.6) steam(c, 322, 150, -1.15, 110 + Math.min(60, d * 9), d - 1.6, Math.min(0.75, 0.25 + d * 0.07), 5, 14); },
  },

  // the lit scale of a set; the needle looks for a station, the green eye closes when there is one
  radio_dial: {
    def: { state: 'sweep' }, mark: [250, 108], fps: 12, keys: [0, 1, 2.7, 4, 6],
    lit: (t, o) => { const q = radioAt(o, t); return { amb: 0.09, lamps: [{ x: 246, y: 108, z: 46, k: 0.95 * q.on, r: 165, c: 'brass' }, { x: 30, y: -30, z: 120, k: 0.6, r: 270, c: o.key ?? 'moon' }], rim: [-1, -0.5, 0.14] }; },
    still(m) {
      boards(m, [0, 0, W, H], { r: OXBLOOD, t: 3, cell: 400, seed: 15, g: 0.9, rough: 0.35 }); m.worn([0, 0, W, 50], 12, 61, { a: 0.1, len: 22, d: 1, on: OXBLOOD });
      const fr = box(28, 46, 464, 168, 14); m.cast([20, 40, 470, 176], fr, 3, 5, 0.6, 3); m.form([24, 42, 468, 172], (x, y) => { const d = -fr(x, y); return d < 0 || d > 11 ? -1 : 20 + Math.sqrt(Math.max(0, 30 - (d - 5.5) ** 2)) * 1.3; }, { r: BRONZE, t: 3.3, metal: 0.9, g: 1, rough: 0.05 });
      // cloth of the speaker under it, worn through at one place
      m.form([0, 208, W, H], (x, y) => 10 + Math.min(4, y - 208) + 0, { r: TIMBER, t: 3.4, rough: 0.3, tex: (_x, y) => (wrap(y, 10) < 2 ? -0.9 : 0) }); m.stain(74, 250, 26, 14, -2.2, 6); m.form([0, 200, W, 209], dome(box(-20, 200, 520, 209), 5), { r: BRONZE, t: 3, metal: 0.8, g: 0.8, rough: 0.1 });
    },
    live(m, t, o) {
      const q = radioAt(o, t);
      for (const [x, a] of [[96, 0.7], [404, q.f * 7]]) { const y = 196, r = 27; m.cast([x - r, y - r, x + r, y + r], circle(x, y, r), 6, 12, 0.85, 5); m.form([x - r, y - r, x + r, y + r], (px, py) => { const d = r - Math.hypot(px - x, py - y), g = Math.atan2(py - y, px - x) - a; return d < 0 ? -1 : d < 7 ? 20 + d * 1.5 + (Math.sin(g * 20) > 0 ? 1.1 : 0) : 30 + Math.min(4, (d - 7)) * 0.5; }, { r: BAKELITE, t: 3.6, g: 1, rough: 0.06 }); m.form([x - r, y - r, x + r, y + r], flat(stick(x + Math.cos(a) * 9, y + Math.sin(a) * 9, x + Math.cos(a) * 18, y + Math.sin(a) * 18, 1.3)), { r: IVORY, t: 4, rough: 0 }); }
    },
    over(c, t, o) {
      const q = radioAt(o, t), fr = box(39, 57, 453, 157, 6), T = tintId('brass'), G = rampId(GLOW), K = rampId(INK), R2 = rampId(RED), S = rampId(SEPIA), nx = 78 + q.f * 250, on = q.on;
      /** @type {Map<number, number>} */ const ink = new Map();
      const pr = (/** @type {string} */ w, /** @type {number} */ X, /** @type {number} */ Y, v = 1) => { for (let i = 0; i < w.length; i++) { const g = /** @type {any} */ (FONT)[w[i]]; if (g !== undefined) for (let k = 0; k < 15; k++) if (g >> (14 - k) & 1) { const j = (Y + Math.floor(k / 3)) * W + X + i * 4 + (k % 3); ink.set(j, v); c.fi[j] = 1; } } };
      [55, 60, 70, 80, 100, 120, 140, 160].forEach((f, i) => pr(String(f), Math.round(76 + i * 35.7 - String(f).length * 2), 74)); pr('KC', 52, 74, 2); pr('MC', 52, 138, 2);
      for (const [w, x, y] of /** @type {[string, number, number][]} */ ([['OSLO', 92, 96], ['LUXEMBOURG', 150, 92], ['PRAGUE', 214, 98], ['HILVERSUM', 98, 108], ['BERN', 196, 110], ['TURIN', 262, 92], ['ATHLONE', 276, 106], ['KYIV', 240, 118], ['WARSAW', 140, 120], ['LYON', 300, 118]])) pr(w, x, y);
      for (let i = 0; i <= 50; i++) for (let k = 0; k < (i % 5 ? 4 : 8); k++) ink.set((88 - k) * W + 78 + i * 5, 1);
      for (let i = 0; i <= 40; i++) for (let k = 0; k < (i % 4 ? 3 : 6); k++) ink.set((130 + k) * W + 78 + Math.round(i * 6.25), 1);
      for (let y = 57; y < 157; y++) for (let x = 39; x < 453; x++) {
        if (fr(x + 0.5, y + 0.5) > 0) continue;
        // two bulbs behind the glass, one of them tired
        const b = on * (1.25 * Math.exp(-(((x - 120) / 88) ** 2) - ((y - 110) / 60) ** 2) + 0.72 * Math.exp(-(((x - 300) / 80) ** 2) - ((y - 104) / 60) ** 2) + 0.24), e = x > 352 ? 0.25 : 1; let r = on > 0.1 ? G : S, s = on > 0.1 ? -0.6 + b * e * 3.9 : 1 + 0.5 * (y < 90 ? 1 : 0); if (on > 0.1 && s < 0.6) { r = S; s = s + 1.4; }
        const w = ink.get(y * W + x); if (w) { r = w === 2 ? R2 : K; s = w === 2 ? 1 : 0; if (x > 352) s = 3; }
        // the eye: a fan of green with a dark wedge
        const ed = Math.hypot(x - 402, y - 107); if (ed < 31) { const a = Math.atan2(y - 107, x - 402) + Math.PI / 2, v = Math.abs(Math.atan2(Math.sin(a + Math.PI), Math.cos(a + Math.PI))); r = ed > 27 ? rampId(BRONZE) : ed < 9 ? K : rampId(CRT); s = ed > 27 ? 2.6 : ed < 9 ? 1 : on < 0.1 ? 0 : v < q.gap ? 1.2 : 4.3 - (ed - 9) * 0.04 - (v < q.gap + 0.12 ? 1 : 0); if (ed > 9 && ed < 27 && on > 0.1 && v > q.gap) c.glow[y * W + x] = 30; }
        const nd = Math.abs(x - nx); if (nd < 1.6 && y > 62 && y < 152) { r = R2; s = nd < 1 ? 3.3 : 2; } else if (x > nx + 1.6 && x < nx + 5 && y > 64 && y < 152) s -= 1.1;
        s += (bayer(x, y) * 0.9 + PATCHY[y * W + x] * 0.5) * (w ? 0 : 1); c.put(x, y, shown(r, clamp(Math.round(s), 0, 6), T, 1));
      }
      for (let y = 57; y < 157; y++) for (let x = 39; x < 453; x++) if (fr(x, y) < -2) { const e = Math.hypot((x - 268) / 15, (y - 128) / 19), q = (e * 7 + noise(x / 6, y / 6, 3) * 0.9) % 1; if (y < 63 + noise(x / 50, 2, 4) * 5) c.veil(x, y, 0xfff4dc, 0.2); else if (e < 1 && q < 0.36) c.veil(x, y, 0xfff4dc, 0.2); }
    },
  },

  // a tape that runs; run out: the end slaps
  tape_reel: {
    def: { state: 'play', left: 0.72 }, mark: [188, 124], fps: 12, key: (t, o) => (now(o, t).s === 'stop' ? 'stop' : undefined), keys: [0, 1.3, 3, 5],
    lit: (t, o) => ({ amb: 0.11, lamps: [{ x: 360, y: -40, z: 110, k: 1.35, r: 290, c: o.key ?? 'lamp' }], rim: [-1, 0.3, 0.2] }),
    still(m) {
      m.form([0, 0, W, H], (x, y) => 20 + (x > 420 ? 2 : 0), { r: STEEL, t: 3, g: 0.3, rough: 0.3, metal: 0.15, tex: (x, y) => (h2(x / 26, y, 4) - 0.5) * 0.55 + (noise(x / 50, y / 40, 6) - 0.5) * 0.8 }); m.worn([0, 180, W, H], 30, 27, { a: 0.1, len: 24, spread: 0.6, d: 1, on: STEEL });
      // heads under their cover, guide posts, meter
      const cov = poly([[300, 196], [436, 184], [452, 238], [440, 276], [292, 276]]); m.cast([280, 180, W, H], cov, -9, 10, 0.8, 6); m.form([286, 180, 460, H], bevel(cov, 6), { r: IRON, t: 3.5, metal: 0.3, g: 0.7, rough: 0.2, tex: (x, y) => (Math.abs(y - 226 + (x - 300) * 0.08) < 2 ? -2 : 0) });
      m.print('REC', 312, 244, { r: PAPER, t: 4 }); m.form([330, 243, 337, 250], dome(circle(333.5, 246.5, 3), 4), { r: RED, t: 2.6, em: 3, rough: 0 });
      const lb = turned(box(-44, -13, 44, 13, 1), 396, 246, -0.06); m.form([340, 224, 450, H], (x, y) => (lb(x, y) < 0 ? 12 : -1), { r: PAPER, t: 3.7, rough: 0.35, tex: (x, y) => (Math.abs(y - 251 + (x - 396) * 0.06) < 0.5 ? -1 : 0) + (noise(x / 9, y / 9, 3) - 0.5) }); m.print('SESSION 31', 372, 239, { r: INK, t: 3 }); m.print('DO NOT PLAY', 372, 246, { r: RED, t: 2.4 });
    },
    live(m, t, o) {
      const { s, d } = now(o, t), run = (/** @type {string} */ k, /** @type {number} */ v) => (k === 'play' ? v * 1.5 : k === 'rewind' ? -v * 9 : k === 'out' ? v * 7 : k === 'slow' ? 1.5 * (v - v * v / 8) : 0), before = o.to !== undefined ? run(o.state, Math.min(t, o.at)) : 0, turn = s === 'slow' ? before + run('slow', Math.min(4, d)) : t < o.at || o.to === undefined ? run(o.state, t) : before + run(s, d);
      /** @type {(X: number, Y: number, R: number, pack: number, A: number) => void} */
      const reel = (X, Y, R, pack, A) => {
        const B = [X - R - 2, Y - R - 2, X + R + 2, Y + R + 2], C = Math.cos(-A), S = Math.sin(-A), full = circle(X, Y, R); m.cast(B, full, -12, 15, 0.8, 7);
        const win = (/** @type {number} */ x, /** @type {number} */ y) => { const a = (x - X) * C - (y - Y) * S, b = (x - X) * S + (y - Y) * C, r = Math.hypot(a, b), q = wrap(Math.atan2(b, a), TAU / 3) - TAU / 6; return Math.max(r - R * 0.86, R * 0.36 - r, Math.abs(q) * r - (r * 0.74 - 8)); };
        const grooves = (/** @type {number} */ x, /** @type {number} */ y) => { const r = Math.hypot(x - X, y - Y); return r < pack ? (h2(r, 3, 5) - 0.5) * 0.9 + (r > pack - 2 ? 0.9 : 0) : -1.6; };
        m.form(B, (x, y) => (win(x, y) < 1 ? (Math.hypot(x - X, y - Y) < pack ? 9 : 2) : -1), { r: COPPER, t: 2.3, g: 0.5, rough: 0.25, tex: grooves, pick: (x, y) => (Math.hypot(x - X, y - Y) < pack ? null : IRON) });
        // a shine that stays while the reel turns
        m.tone(B, (x, y) => { const r = Math.hypot(x - X, y - Y); if (win(x, y) > 0 || r > pack) return 0; const a = Math.atan2(y - Y, x - X); return Math.max(0, 1 - Math.abs(wrap(a + 1.05, Math.PI) - 0.12) * 5) * 1.8; });
        const fl = less(full, win); m.cast(B, fl, -3, 3, 0.6, 2); m.form(B, (x, y) => { const h = -fl(x, y); return h < 0 ? -1 : 14 + Math.min(2.4, h); }, { r: STEEL, t: 3.3, metal: 0.55, g: 0.8, rough: 0.1, keepShade: true, tex: (x, y) => { const a = Math.atan2(y - Y, x - X), r = Math.hypot(x - X, y - Y); return Math.max(0, 1 - Math.abs(wrap(a + 1.1, Math.PI) - 0.15) * 3.4) * 1.5 + (h2(r, 2, 8) - 0.5) * 0.4; } });
        const nub = turned(any(circle(0, 0, R * 0.2), ...[0, 1, 2].map((i) => turned(box(0, -3.5, R * 0.3, 3.5, 2), 0, 0, i * TAU / 3))), X, Y, A); m.cast(B, nub, -3, 4, 0.7, 2); m.form(B, dome(nub, 7), { r: BAKELITE, t: 3.9, g: 1, rough: 0 });
        // a label, half torn off, so that one sees it go round
        const lab = turned(box(R * 0.06 - 13, -R * 0.72, R * 0.06 + 15, -R * 0.56), X, Y, A + TAU / 6); void lab;
        const st = turned(box(-16, -6, 16, 6), X + Math.cos(A + 0.52 + Math.PI) * R * 0.66, Y + Math.sin(A + 0.52 + Math.PI) * R * 0.66, A + 0.52 + Math.PI / 2); m.form(B, (x, y) => (st(x, y) < 0 && win(x, y) > 0 ? 18 : -1), { r: PAPER, t: 3.8, rough: 0.3 });
      };
      const used = clamp(turn * 0.0016, -0.2, 0.3), lf = clamp((s === 'out' ? 0.38 : o.left) - used, 0.37, 0.84);
      const wob = Math.round(Math.sin(turn) * 0.7);
      reel(166, 112 + wob, 126, 126 * lf, turn); reel(454, 86, 92, 92 * clamp(1.14 - lf, 0.4, 0.84), turn * 1.3);
      // the tape: off the reel, round a post, past the heads
      const tens = s === 'out' ? null : [[166 + 126 * lf * 0.55, 112 + 126 * lf * 0.835], [272, 234], [300, 232], [452, 214]];
      if (tens) for (let i = 0; i < 3; i++) { const f = stick(tens[i][0], tens[i][1], tens[i + 1][0], tens[i + 1][1], 2.2); m.cast([tens[i][0] - 4, Math.min(tens[i][1], tens[i + 1][1]) - 4, tens[i + 1][0] + 4, Math.max(tens[i][1], tens[i + 1][1]) + 4], f, -5, 8, 0.6, 3); m.form([tens[i][0] - 4, Math.min(tens[i][1], tens[i + 1][1]) - 4, tens[i + 1][0] + 4, Math.max(tens[i][1], tens[i + 1][1]) + 4], dome(f, 2.4), { r: COPPER, t: 3.4, g: 0.9, rough: 0.1 }); }
      else { const a = turn, x0 = 166 + Math.cos(a) * 50, y0 = 112 + Math.sin(a) * 50; let x = x0, y = y0, b = a + 0.9; for (let i = 0; i < 16; i++) { const nx = x + Math.cos(b) * 7, ny = y + Math.sin(b) * 7; const f = stick(x, y, nx, ny, 2); m.form([Math.min(x, nx) - 3, Math.min(y, ny) - 3, Math.max(x, nx) + 3, Math.max(y, ny) + 3], dome(f, 2.4), { r: COPPER, t: 3.8, g: 0.9, rough: 0.1 }); x = nx; y = ny; b += 0.05 + 0.12 * Math.sin(i * 0.8 + turn * 2); } }
      m.cast([262, 222, 284, 246], circle(273, 234, 9), -4, 6, 0.7, 3); m.form([262, 222, 284, 246], dome(circle(273, 234, 9), 10), { r: STEEL, t: 4, metal: 0.9, g: 1, rough: 0 });
    },
  },

  // tea that shivers before anybody hears a thing
  cup_tremble: {
    def: { state: 'still', to: 'tremble', at: 1.6, every: 1.5 }, mark: [214, 130], fps: 24, keys: [0, 1.9, 2.3, 3.4],
    lit: (t, o) => ({ amb: 0.13, lamps: [{ x: 60, y: -20, z: 110, k: 1.35, r: 280, c: o.key ?? 'lamp' }, { x: 120, y: 330, z: 90, k: 0.34, r: 190, c: 'fire' }], rim: [1, -0.2, 0.34] }),
    back(m) { m.wall({ r: GREEN, t: 2.4, tex: (x, y) => (wrap(x, 56) < 5 ? -0.8 : 0) + (noise(x / 40, y / 40, 4) - 0.5) }); m.form([290, 0, 450, 88], bevel(box(296, -30, 444, 84), 8), { r: TIMBER, t: 3.4 }); m.form([308, 0, 432, 72], () => 1, { r: BRINE, t: 3.6, tex: (x, y) => (Math.abs(x - 370) < 4 ? -2 : 0) + y * 0.006 }); m.form([30, 20, 100, 90], dome(box(34, 24, 96, 86, 8), 20), { r: BRONZE, t: 3 }); }, focus: () => 7,
    still(m) {
      m.form([0, 92, W, H], () => 1, { r: PLASTER, t: 3.5, tilt: [0, -0.7], rough: 0.4, tex: (x, y) => { const z = 90 / (y - 60), u = (x - 240) * z / 1.2, c = (Math.floor(u / 26 + 50) + Math.floor(z * 5.4)) & 1; return (c ? -1.3 : 0) + (noise(u / 20, z * 6, 3) - 0.5) * 0.6 - ramp01(130, 92, y) * 0.6; }, pick: (x, y) => { const z = 90 / (y - 60), u = (x - 240) * z / 1.2; return (Math.floor(u / 26 + 50) + Math.floor(z * 5.4)) & 1 ? OXBLOOD : null; } });
      // a spoon that was put down, a ring where another cup stood
      m.tone([330, 196, 460, 256], (x, y) => (Math.abs(oval(398, 226, 50, 19)(x, y)) < 1.8 && noise(x / 9, y / 9, 4) > 0.3 ? -1.1 : 0));
    },
    live(m, t, o) {
      const q = knock(o, t), dx = q.a > 0.3 ? Math.round(jit(t, 24, 3) * 1.3) : 0, X = 210 + dx, Y = 118 + (q.a > 0.55 ? Math.round(jit(t, 24, 5)) : 0), K = 0.36;
      const sau = oval(210, 212, 142, 44); m.cast([50, 160, 400, H], sau, 12, 13, 0.85, 6);
      m.form([60, 160, 360, 262], (x, y) => { const r = Math.hypot((x - 210) / 142, (y - 212) / 44); return r > 1 ? -1 : 30 + (r > 0.93 ? (1 - r) * 40 : 2.8) + (r > 0.55 ? (r - 0.55) * 22 : 0) - (Math.abs(r - 0.5) < 0.03 ? 1.5 : 0); }, { r: IVORY, t: 4, g: 0.9, rough: 0.12, tilt: [0, -0.35], tex: (x, y) => { const r = Math.hypot((x - 210) / 142, (y - 212) / 44); return r > 0.86 && r < 0.9 ? -2.4 : 0; } });
      const sp = melt(5, oval(330 + dx, 236, 23, 8, -0.25), stick(310 + dx, 241, 226 + dx, 252, 2.6)); m.cast([210, 220, 370, H], sp, 3, 6, 0.7, 2); m.form([210, 220, 370, H], dome(sp, 6), { r: STEEL, t: 4, metal: 1, g: 1, rough: 0 });
      // cup: a bowl of thin china, chipped at the lip
      const prof = (/** @type {number} */ y) => { const u = (y - Y) / 92; return u < 0 || u > 1 ? -1 : 101 * Math.pow(1 - Math.pow(u, 2.5) * 0.9, 0.5); };
      const cupF = (/** @type {number} */ x, /** @type {number} */ y) => { const r = prof(y - 34 * (1 - Math.min(1, ((x - X) / 100) ** 2)) * 0 ), low = Y + 92 + 0; return y > low ? 9 : Math.abs(x - X) - r; };
      const ear = (/** @type {number} */ x, /** @type {number} */ y) => Math.abs(oval(X + 112, Y + 36, 31, 27, -0.2)(x, y)) - 6; m.cast([60, 100, 420, H], any(cupF, ear), 20, 14, 0.75, 7);
      m.form([X + 72, Y, X + 152, Y + 76], dome(ear, 6.5), { r: IVORY, t: 4.1, g: 1, rough: 0.08 });
      const foot = (/** @type {number} */ x, /** @type {number} */ y) => Math.max(Math.abs(x - X) - 46, y - Y - 95 + ((x - X) / 46) ** 2 * 7, Y + 74 - y); m.cast([X - 60, Y + 70, X + 60, Y + 110], foot, 8, 5, 0.7, 4); m.form([X - 48, Y + 72, X + 48, Y + 97], (x, y) => (foot(x, y) < 0 ? Math.sqrt(Math.max(0, 2200 - (x - X) ** 2)) : -1), { r: IVORY, t: 3.6, rough: 0.35, tex: (x, y) => (y - Y - 95 + ((x - X) / 46) ** 2 * 7 > -2 ? 0.7 : 0) });
      m.form([X - 102, Y, X + 102, Y + 94], (x, y) => { const r = prof(y); return r < 0 || Math.abs(x - X) > r ? -1 : Math.sqrt(Math.max(0, r * r - (x - X) ** 2)) * 0.9; }, { r: IVORY, t: 4.1, g: 0.8, rough: 0.45, tilt: [0, 0.22], tex: (x, y) => { const v = (x - X) / Math.max(1, prof(y)), a = Math.asin(clamp(v, -1, 1)) * 5, b = y - Y - 46 - Math.sin(a * 2) * 5; return Math.abs(b) < 1 ? -2 : Math.hypot(wrap(a, 1.9) - 0.95, b / 7) < 0.62 ? -1.6 : y - Y > 78 ? -0.5 : 0; }, pick: (x, y) => { const a = Math.asin(clamp((x - X) / Math.max(1, prof(y)), -1, 1)) * 5; return Math.hypot(wrap(a, 1.9) - 0.95, (y - Y - 46 - Math.sin(a * 2) * 5) / 7) < 0.62 ? RED : null; } });
      const lip = oval(X, Y, 100, 100 * K), inn = oval(X, Y, 94, 94 * K); m.form([X - 102, Y - 40, X + 102, Y + 40], (x, y) => (lip(x, y) < 0 ? 40 + Math.min(3, -lip(x, y)) : -1), { r: IVORY, t: 4.7, g: 1, rough: 0.05 });
      m.form([X - 96, Y - 36, X + 96, Y + 36], (x, y) => (inn(x, y) < 0 ? 1 : -1), { r: IVORY, t: 3, rough: 0.2, tilt: [0.2, 0.5], tex: (x, y) => -1 + (y - Y) * -0.01 });
      for (let i = 0; i < 9; i++) m.dot(X + 62 + i, Y + 27 - Math.floor(i / 3), { r: TIMBER, t: 3 });
      // the tea: rings run in from the rim, held as whole steps of tone
      const tea = oval(X, Y + 7, 88, 88 * K * 0.94); m.form([X - 90, Y - 30, X + 90, Y + 42], (x, y) => (tea(x, y) < 0 && inn(x, y) < 0 ? 1 : -1), { r: RUST, t: 2.3, g: 0, rough: 0.3, tex: (x, y) => { const u = (x - X) / 88, v = (y - Y - 7) / (88 * K * 0.94), r = Math.hypot(u, v), w = Math.sin(r * 27 + q.p * 19) * q.a, face = Math.exp(-(((u + 0.42) / 0.26) ** 2) - ((v + 0.3) / 0.34) ** 2); return w * 1.7 * (0.5 + 0.5 * r) + (face + w * 0.3 > 0.5 ? 2.4 : 0) + (r > 0.95 ? -1 : 0) + (Math.hypot(u - 0.3, (v - 0.2)) < 0.05 ? 2 : 0); } });
    },
    over(c, t) { for (const k of [0, 1]) { for (let i = 0; i < 74; i++) { const u = i / 74, x = 180 + k * 52 + Math.sin(i * 0.07 - t * 1.6 + k * 2) * (3 + u * 9); for (let w = -2 - u * 4; w < 2 + u * 4; w++) c.veil(x + w, 110 - i * 1.25, 0xd8dcd6, 0.2 * (1 - u) * Math.min(1, i / 9)); } } },
  },
}));
/** of a set: needle 0..1, lamp, how wide the eye stands */
function radioAt(/** @type {any} */ o, /** @type {number} */ t) {
  const { s, d, u, was } = now(o, t), sweep = (/** @type {number} */ v) => 0.18 + 0.66 * (0.5 - 0.5 * Math.cos(v * 0.55)) + 0.02 * Math.sin(v * 3.1), from = sweep(u < 0 ? t : o.at), st = o.station ?? 0.47;
  if (s === 'sweep') { const f = sweep(t), n = Math.min(...[0.3, 0.47, 0.71].map((v) => Math.abs(v - f))); return { f, on: 1, gap: 0.25 + Math.min(0.75, n * 14) + jit(t, 12, 3) * 0.06 }; }
  if (s === 'tuned') { const f = u < 0 || was !== 'sweep' ? st : mix(from, st, ease(d / 0.9)) + ring(d - 0.9, 3, 0.2) * 0.006; return { f, on: 1, gap: Math.max(0.05, 0.9 * (1 - d * 1.1)) + Math.abs(jit(t, 12, 5)) * 0.1 }; }
  if (s === 'dead') return { f: u < 0 ? st : from, on: u < 0 ? 0 : d < 0.5 ? 0.5 * (1 - d * 2) : 0, gap: 1 };
  return { f: st, on: 1, gap: 0.4 + Math.abs(jit(t, 12, 5)) * 0.5 };            // (voice: the eye follows what it says)
}
/** steps that come near: a knock every so often, each stronger. a = strength left, p = time since it */
function knock(/** @type {any} */ o, /** @type {number} */ t) {
  const { s, d } = now(o, t); if (s !== 'tremble') return { a: 0, p: 0 };
  const n = Math.floor(d / o.every), p = d - n * o.every; return { a: Math.min(1, 0.45 + n * 0.16) * Math.exp(-p / 0.55), p };
}

// the other letters of the pen
Object.assign(STROKES, /** @type {any} */ ({
  A: [[[0, 1.5], [0.5, 0], [1, 1.5]], [[0.2, 1], [0.8, 1]]], C: [[[1, 0.2], [0.6, 0], [0.15, 0.3], [0, 0.8], [0.2, 1.35], [0.6, 1.5], [1, 1.3]]], D: [[[0, 0], [0, 1.5], [0.6, 1.4], [1, 0.9], [0.9, 0.3], [0.5, 0], [0, 0]]], E: [[[1, 0], [0, 0], [0, 1.5], [1, 1.5]], [[0, 0.72], [0.75, 0.72]]], F: [[[1, 0], [0, 0], [0, 1.5]], [[0, 0.72], [0.75, 0.72]]],
  H: [[[0, 0], [0, 1.5]], [[1, 0], [1, 1.5]], [[0, 0.75], [1, 0.75]]], I: [[[0.5, 0], [0.5, 1.5]]], J: [[[0.8, 0], [0.8, 1.2], [0.5, 1.5], [0.1, 1.2]]], K: [[[0, 0], [0, 1.5]], [[1, 0], [0, 0.8], [1, 1.5]]], M: [[[0, 1.5], [0.08, 0], [0.5, 0.9], [0.92, 0], [1, 1.5]]], N: [[[0, 1.5], [0, 0], [1, 1.5], [1, 0]]], O: [[[0.5, 0], [0.1, 0.3], [0, 0.8], [0.2, 1.4], [0.55, 1.5], [0.9, 1.2], [1, 0.6], [0.8, 0.1], [0.5, 0]]],
  P: [[[0, 1.5], [0, 0], [0.7, 0.05], [1, 0.4], [0.7, 0.8], [0, 0.8]]], Q: [[[0.5, 0], [0.1, 0.3], [0, 0.8], [0.2, 1.4], [0.55, 1.5], [0.9, 1.2], [1, 0.6], [0.8, 0.1], [0.5, 0]], [[0.6, 1.1], [1, 1.6]]], R: [[[0, 1.5], [0, 0], [0.7, 0.05], [1, 0.4], [0.7, 0.75], [0, 0.8]], [[0.5, 0.78], [1, 1.5]]], S: [[[0.95, 0.2], [0.5, 0], [0.08, 0.3], [0.4, 0.7], [0.9, 0.95], [0.85, 1.35], [0.4, 1.5], [0, 1.25]]], T: [[[0, 0], [1, 0]], [[0.5, 0], [0.5, 1.5]]],
  U: [[[0, 0], [0.05, 1.1], [0.45, 1.5], [0.95, 1.1], [1, 0]]], V: [[[0, 0], [0.5, 1.5], [1, 0]]], W: [[[0, 0], [0.22, 1.5], [0.5, 0.6], [0.78, 1.5], [1, 0]]], X: [[[0, 0], [1, 1.5]], [[1, 0], [0, 1.5]]], Y: [[[0, 0], [0.5, 0.7], [1, 0]], [[0.5, 0.7], [0.45, 1.5]]], Z: [[[0, 0], [1, 0], [0, 1.5], [1, 1.5]]],
}));
/** somebody seen out of focus, over what is there: the crown at (x, y), h high, soft over s dots @param {Canvas} c */
function shade2(c, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ h, s = 4, k = 0.95, hex = 0x07090e, lean = 0) {
  const u = h / 100; for (let b = Math.max(0, Math.floor(y - s)); b < Math.min(H, y + h + s); b++) for (let a = Math.max(0, Math.floor(x - 20 * u)); a < Math.min(W, x + 20 * u); a++) { const d = someone((a - x - lean * (1 - (b - y) / h)) / u, (b - y) / u) * u, q = clamp(0.5 - d / (2 * s) + bayer(a, b) * 0.12, 0, 1); if (q > 0.06) c.veil(a, b, hex, k * Math.round(q * 5) / 5); }
}

Object.assign(SHAPES, /** @type {Record<string, Shape>} */ ({
  // four of its keys are worn bright: anybody can see the code. enter → ok | denied follow by themselves (`result`)
  keypad: {
    def: { state: 'idle', to: 'enter', at: 1, code: '4071', result: 'denied' }, mark: [196, 150], fps: 24, keys: [0, 1.3, 2, 3.2, 4.2],
    lit: (t, o) => { const q = padAt(o, t); return { amb: 0.09, lamps: [{ x: 70, y: -30, z: 100, k: 1.15, r: 250, c: o.key ?? 'cold' }, ...[146, 198, 250].map((x) => ({ x, y: 62, z: 16, k: q.lamp ? 0.6 : 0.2, r: 46, c: q.lamp === 2 ? 'crt' : 'red' }))], rim: [1, 0.1, 0.25] }; },
    back(m) { m.wall({ r: SLATE, t: 1.8 }); m.form([330, 0, W, H], () => 1, { r: TILE, t: 2.3, tex: (x, y) => 1.5 * Math.exp(-(((x - 420) / 50) ** 2) - ((y - 60) / 60) ** 2) + (y > 190 ? -1.2 : 0) }); m.form([382, 40, 440, 214], bevel(box(384, 42, 438, 214), 6), { r: GREEN, t: 2.4 }); }, focus: () => 8, bokeh: () => [[414, 28, 11, 0.5, 'lamp', 1], [462, 40, 8, 0.3, 'cold', 1], [352, 34, 7, 0.25, 'red', 1]],
    still(m) {
      m.form([0, 0, 336, H], (x, y) => 20 + Math.min(8, 336 - x) + noise(x / 30, y / 30, 3) * 2, { r: STONE, t: 2.9, rough: 0.6, tex: (x, y) => (noise(x / 40, y / 34, 6) - 0.5) + (noise(x / 5, y / 5, 7) > 0.84 ? -0.8 : 0) }); m.worn([10, 120, 110, 250], 9, 71, { a: 1.2, len: 30, d: -0.9 }); m.stain(196, 262, 60, 26, -0.7, 8);
      const body = box(104, 16, 290, 262, 9); m.cast([96, 10, 300, H], body, 9, 9, 0.85, 6); m.form([100, 12, 294, 266], bevel(body, 7, 1.2), { r: STEEL, t: 3, metal: 0.25, g: 0.6, rough: 0.25, tex: (x, y) => (h2(x / 20, y, 4) - 0.5) * 0.4 + (noise(x / 26, y / 20, 9) - 0.5) * 0.8 }); m.worn([110, 80, 284, 256], 24, 72, { a: 0.9, len: 12, spread: 2.4, on: STEEL });
      for (const [x, y] of [[114, 27], [280, 27], [114, 251]]) screw(m, x, y, 4, x * 0.3 + y); m.form([276, 247, 284, 255], dome(circle(280, 251, 4), 2), { r: INK, t: 1 });
      m.form([124, 32, 270, 72], dish(box(126, 34, 268, 70, 3), 4, 1.5), { r: INK, t: 1.4, g: 0.6, rough: 0.1 });
      m.print('LEVEL 3', 128, 24, { r: INK, t: 2 });
    },
    live(m, t, o) {
      const q = padAt(o, t), names = '123456789*0#', pos = (/** @type {number} */ i) => [148 + (i % 3) * 49, 99 + Math.floor(i / 3) * 42], code = String(o.code);
      for (let i = 0; i < 12; i++) { const [x, y] = pos(i), c = names[i], dn = q.down === c ? 1 : 0, used = code.includes(c), k = box(x - 19, y - 15 + dn * 2, x + 19, y + 15 + dn * 2, 5), B = [x - 21, y - 17, x + 22, y + 20]; m.form(B, (a, b) => (box(x - 21, y - 17, x + 21, y + 18, 6)(a, b) < 0 ? 10 : -1), { r: INK, t: 1.6, rough: 0 });
        m.form(B, (a, b) => { const d = -k(a, b); return d < 0 ? -1 : 20 + Math.min(5, d) * (dn ? 0.7 : 1.15) - Math.exp(-(((a - x) / 12) ** 2) - ((b - y) / 9) ** 2) * 1.5; }, { r: STEEL, t: dn ? 3 : used ? 4.2 : 3.4, metal: 0.2, g: used ? 1 : 0.5, rough: 0.2, tex: (a, b) => (used ? 0.5 * Math.exp(-(((a - x) / 13) ** 2) - ((b - y) / 10) ** 2) : (noise(a / 6, b / 6, 5) > 0.7 ? -0.6 : 0)) });
        m.text(c, x - 5, y - 8 + dn * 2, 15, { r: INK, t: used ? 3.1 : 1.6, w: 2.4 }); if (used) m.worn([x - 13, y - 11, x + 13, y + 11], 9, i + 80, { len: 9, spread: 3, d: 0.9 }); }
      // a strip of plaster stuck over one key that nobody is to press
      const pt = turned(box(-25, -7, 25, 7, 3), 246, 141, -0.3); m.cast([214, 120, 280, 166], pt, 2, 3, 0.7, 2); m.form([214, 120, 280, 166], bevel(pt, 2), { r: PAPER, t: 3.1, rough: 0.5, tex: (x, y) => (noise(x / 6, y / 6, 3) - 0.5) * 1.4 });
      const sh = q.show; for (let i = 0; i < 4; i++) { const g = sh[i] ?? '-'; m.text(g, 142 + i * 31, 40, 23, { r: q.lamp === 2 ? CRT : RED, t: g === '-' ? 2 : 4.4, em: 4, w: 3, rough: 0 }); }
      if (q.finger && o.hand) { const [X, Y] = q.finger, c = names.indexOf(X), d = names.indexOf(Y), A = pos(c < 0 ? 0 : c), B = pos(d < 0 ? 0 : d), x = mix(A[0], B[0], q.move) + 10 + q.off * 190, y = mix(A[1], B[1], q.move) + 4 + q.off * 130 + (q.down ? 2 : -3); m.cast([x - 30, y - 30, W, H], stick(x + 14, y + 12, x + 150, y + 130, 15, 24), 14, 16, 0.7, 7); m.form([x + 60, y + 30, W, H], limbs([[x + 92, y + 118, x + 190, y + 156, 24, 34], [x + 70, y + 146, x + 180, y + 200, 20, 30]]), { r: o.glove ? SLATE : FLESH, t: 2.8, rough: 0.4 }); finger(m, x, y, Math.PI + 0.72, 15, 172, o.glove ? SLATE : FLESH, 3.4, !o.glove); }
    },
  },

  // the arrow over the doors of a lift. It goes on where there is no floor
  elevator_dial: {
    def: { state: 'still', to: 'down', at: 1.2, from: 5, floor: -1.6 }, mark: [262, 150], fps: 24, keys: [0, 2.5, 5],
    lit: (t, o) => ({ amb: 0.1, lamps: [{ x: 120, y: -30, z: 90, k: 1.35, r: 260, c: o.key ?? 'lamp' }, { x: 262, y: 290, z: 40, k: 0.55, r: 120, c: 'sodium' }], rim: [1, -0.3, 0.2] }),
    still(m) {
      // marble, its slabs, a dark run from above
      m.wall({ r: GREEN, t: 2.3, g: 0.3, rough: 0.4, tex: (x, y) => {
        const slab = x < 92 ? (y < 74 ? 3 : 9) : x < 430 ? 0 : y < 158 ? 14 : 20, a = 0.62 + slab * 0.11, X0 = x + slab * 71, u = X0 * Math.cos(a) + y * Math.sin(a), v = -X0 * Math.sin(a) + y * Math.cos(a), w = v + (noise(u / 38, v / 30, 4) - 0.5) * 26 + (noise(u / 9, v / 9, 5) - 0.5) * 5;
        const lump = noise(u / 15, w / 8, 7) + (noise(u / 5, w / 4, 8) - 0.5) * 0.5, run = Math.abs(wrap(w / 61, 1) - 0.5) * 61, hair = Math.abs(wrap((w + u * 0.5) / 97, 1) - 0.5) * 97;
        return (lump > 0.86 ? 1.3 : lump > 0.74 ? 0.55 : lump < 0.2 ? -0.9 : 0) + (run < 0.7 + noise(u / 20, 3, 9) * 1.6 ? 1.5 * (noise(u / 26, 5, slab) > 0.36 ? 1 : 0.2) : run < 4 ? -0.4 : 0) + (hair < 0.55 ? 1 : 0) + (noise(x / 50, y / 40, 9) - 0.5) * 0.9;
      } });
      for (const p of [[[92, 0], [92, H]], [[0, 74], [92, 74]], [[430, 0], [430, H]], [[430, 158], [W, 158]]]) m.line(p, -2.2); m.stain(404, 30, 15, 70, -1, 4);
      const X = 262, Y = 232, R = 168, half = (/** @type {number} */ r) => (/** @type {number} */ x, /** @type {number} */ y) => Math.max(Math.hypot(x - X, y - Y) - r, y - Y - 14); m.cast([X - R - 14, 40, X + R + 14, 260], half(R + 8), 10, 12, 0.85, 7);
      m.form([X - R - 12, 50, X + R + 12, 260], (x, y) => { const d = -half(R + 8)(x, y); return d < 0 ? -1 : 20 + Math.sqrt(Math.max(0, 64 - (d - 8) ** 2)) * (d < 16 ? 1 : 0); }, { r: BRONZE, t: 3.1, metal: 0.8, g: 1, rough: 0.1, tex: (x, y) => (noise(x / 12, y / 12, 4) > 0.68 ? -0.9 : 0) });
      m.form([X - R, 60, X + R, 250], (x, y) => (half(R - 8)(x, y) < 0 ? 12 : -1), { r: IVORY, t: 3.3, rough: 0.45, pick: (x, y) => { const r = Math.hypot(x - X, y - Y); return r < 78 ? BRONZE : null; }, tex: (x, y) => { const r = Math.hypot(x - X, y - Y), a = Math.atan2(Y - y, x - X); if (r < 78) return -1.2 + (Math.abs(wrap(a * 9.55, 1) - 0.5) < 0.2 ? 0.9 : 0) * (r > 26 ? 1 : 0); return (r > 152 ? -1.4 : 0) + (r > 80 && r < 82 ? -2.4 : 0) + (noise(x / 24, y / 20, 5) - 0.5) * 1.1 - (a > 2.72 ? 0.7 : 0); } });
      const at = (/** @type {number} */ f, /** @type {number} */ r) => { const a = Math.PI - (f + 2) / 9 * Math.PI; return [X + Math.cos(a) * r, Y - Math.sin(a) * r]; };
      for (let f = -1; f <= 6; f++) { const [x, y] = at(f, 118), s = f === 0 ? 'L' : f === -1 ? 'B' : String(f); m.text(s, x - 7, y - 12, 22, { r: INK, t: 1.6, w: 3 }); const p = at(f, 141), q = at(f, 149); m.form([Math.min(p[0], q[0]) - 3, Math.min(p[1], q[1]) - 3, Math.max(p[0], q[0]) + 3, Math.max(p[1], q[1]) + 3], flat(stick(p[0], p[1], q[0], q[1], 1.4)), { r: INK, t: 2, rough: 0, keepShade: true }); }
      // somebody has scratched one more stroke below B
      const a = at(-1.62, 100), b = at(-1.56, 146); m.line([a, [mix(a[0], b[0], 0.5) + 1, mix(a[1], b[1], 0.5) - 2], b], -2.6); m.line([[a[0] + 1, a[1]], [b[0] + 1, b[1]]], -1.6); m.worn([b[0] - 6, b[1] - 20, b[0] + 34, b[1] + 26], 12, 91, { a: 2.5, len: 16, d: -1.2, on: IVORY });
      m.form([X - R - 30, 244, X + R + 30, H], (x, y) => 30 + Math.min(4, y - 244) + (y > 256 ? -3 : 0), { r: BRONZE, t: 2.8, metal: 0.6, g: 0.8, rough: 0.15 }); m.form([X - 3, 258, X + 3, H], () => 1, { r: GLOW, t: 2, em: 4 });
    },
    live(m, t, o) {
      const f = liftAt(o, t), X = 262, Y = 232, a = Math.PI - (f + 2) / 9 * Math.PI, g = turned(any(poly([[-30, -4], [92, -3], [92, -9], [118, 0], [92, 9], [92, 3], [-30, 4]]), circle(-30, 0, 9)), X, Y, -a), B = [X - 126, Y - 126, X + 126, 250];
      m.cast(B, g, 7, 9, 0.7, 3); m.form(B, bevel(g, 2.4, 1.2), { r: IRON, t: 3, metal: 0.4, g: 1, rough: 0.05 }); const h = circle(X, Y, 19); m.cast(B, h, 3, 4, 0.7, 2); m.form(B, dome(h, 15), { r: BRONZE, t: 3.3, metal: 1, g: 1, rough: 0.05 });
    },
  },

  // black water at a landing. calm | ripple: one ring after another | rise: something pale comes up, and stops under the skin
  water_surface: {
    dust: false,
    def: { state: 'calm', to: 'ripple', at: 1.5 }, mark: [226, 158], fps: 12, keys: [0, 2, 3.5, 6],
    lit: (t, o) => ({ amb: 0.1, lamps: [{ x: 60, y: 120, z: 60, k: 1, r: 190, c: o.key ?? 'lamp' }], rim: [0, -1, 0.2] }), still() {},
    live(m) {
      // stones and a mooring ring on the near side, wet
      const edge = poly([[-10, 206], [64, 214], [122, 238], [150, 280], [-10, 280]]); m.form([0, 190, 160, H], (x, y) => { const d = -edge(x, y) + (noise(x / 9, y / 9, 3) - 0.5) * 8; return d < 0 ? -1 : 10 + Math.min(12, d) + noise(x / 11, y / 11, 4) * 7; }, { r: STONE, t: 2.5, g: 0.9, rough: 0.4, tex: (x, y) => (noise(x / 8, y / 8, 5) - 0.5) * 1.8 - (noise(x / 20, y / 16, 6) > 0.6 ? 0.9 : 0) });
      const rg = (/** @type {number} */ x, /** @type {number} */ y) => Math.abs(oval(66, 236, 24, 13, -0.2)(x, y)) - 4; m.cast([30, 210, 110, 262], rg, 4, 6, 0.8, 3); m.form([30, 210, 110, 262], dome(rg, 4), { r: RUST, t: 3.5, metal: 0.4, g: 0.9, rough: 0.2 }); m.form([30, 220, 56, 252], dome(circle(44, 238, 8), 8), { r: IRON, t: 3, metal: 0.4, g: 0.8 });
    },
    over(c, t, o) {
      const { s, d } = now(o, t), water = rampId(SEA), dark = rampId(NAVY), pale = rampId(PALLID), ink = rampId(INK), lampT = tintId('lamp'), cold = tintId('moon'), HY = 52, up = s === 'rise' ? ease(d / 4) : 0, sink = s === 'gone' ? 1 : 0;
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
        if (y > 196 && x < 160 && hereIs(c, x, y)) continue;
        if (y < HY) { const tree = 26 + noise(x / 26, 1, 5) * 16 - noise(x / 5, 2, 6) * 9, hs = x > 318 && x < 362 && y > 26 + Math.abs(x - 340) * 0.35, win = x > 334 && x < 341 && y > 38 && y < 46; c.put(x, y, win ? shown(rampId(GLOW), 4, lampT, 2) : shown(y > tree || hs ? ink : dark, y > tree || hs ? 1 : clamp(Math.round(1.1 + y / 40 + bayer(x, y) * 0.8), 0, 3), cold, 1)); continue; }
        // an old landing goes out from the left, its legs in the water and under them their broken likeness
        if (x < 190) { const dk2 = 78 - x * 0.1, legs = [[24, 7, 122], [70, 6, 106], [110, 5, 95], [142, 4, 87], [168, 3, 81]]; let hit = y > dk2 && y < dk2 + 7 - x * 0.02 && x < 178 && h2(x / 13, 1, 9) > 0.06 ? 1 : 0; for (const [lx, lw, by] of legs) { if (Math.abs(x - lx - (y - 90) * 0.03) < lw / 2 && y > dk2 - (lx === 110 ? 17 : lx === 24 ? 12 : 5) && y < by) hit = 2; const k2 = (y - by) / (by - dk2 + 6); if (k2 >= 0 && k2 < 1 && Math.abs(x - lx - Math.sin(y * 0.9 + t * 2.2) * (1 + k2 * 2.6)) < lw / 2 + 0.6 && noise(x / 9, y / 2.4 + Math.floor(t * 4) * 0.5, 17) > 0.22 + k2 * 0.3) hit = 3; } if (hit) { c.put(x, y, shown(ink, hit === 1 ? (y < dk2 + 1.2 ? 3 : 1) : hit === 2 ? (wrap(x - 1, 46) < 2 ? 2 : 1) : 1, cold, 1)); continue; } }
        const q = y - HY + 3, z = 150 / q, u = (x - 240) * z / 150, w = z * 1; let n = Math.sin(w * 9 + u * 2.2 + t * 1.1) * 0.5 + Math.sin(w * 15 - u * 4 + t * 1.5) * 0.3 + Math.sin(u * 11 + w * 6 - t * 0.9) * 0.24 + (noise(u * 7 + t * 0.35, w * 14 - t * 0.2, 4) - 0.5) * 1.1; n *= 0.6;
        // rings round the place
        const dx = u + 0.06, dz = (w - 1.34) * 1.15, r = Math.hypot(dx, dz);
        if (s === 'ripple') { for (let i = 0; i < 3; i++) { const e = d - i * 2.1; if (e < 0) continue; const f = e * 0.55, g = r - f + (noise(Math.atan2(dz, dx) * 4 + 9, i, 19) - 0.5) * 0.035; n += Math.sin(g * 34) * (0.55 + 0.9 * noise(Math.atan2(dz, dx) * 2.6 + 9, i + t * 0.4, 18)) * Math.exp(-((g * 5.5) ** 2)) * 2.1 * Math.exp(-e * 0.45); } }
        if (s === 'rise') n += Math.sin(r * 26 - t * 4) * 0.55 * up * Math.exp(-r * 2.2);
        // the lamp of the house lies on it in pieces
        const bar0 = Math.min(3, 1.2 + (y - HY) * 0.016), row = Math.floor((y - HY) / bar0), beat = Math.floor(t * 4 + h2(row, 3, 27) * 4), half = (2.2 + (y - HY) * 0.062) * (0.25 + h2(row, beat, 28) * 1.1), mid2 = 338 + (h2(row, beat, 29) - 0.5) * (1 + (y - HY) * 0.085) + n * 3, off2 = Math.abs(x - mid2) / half, moon = Math.exp(-(((u + 0.2) / (0.5 * z)) ** 2));
        let st = 1.2 + n * 0.75 + moon * 0.9 - ramp01(160, 270, y) * 0.5 + bayer(x, y) * 0.55, id = water, tt = cold, sh = 1; const glint = h2(row, beat, 30) < 0.16 + (y - HY) * 0.0011 ? 0 : 1.15 - off2 * 0.9 - (h2(x >> 2, row, 31 + (beat & 3)) > 0.8 ? 0.4 : 0); if (glint > 0.26) { st = 0.9 + glint * 3.4 - ramp01(150, 270, y) * 0.9 + n * 0.5 + bayer(x, y) * 1.1; id = rampId(GLOW); tt = lampT; sh = 2; }
        if (up > 0.02) { // a face, perhaps: no edge is ever sharp
          const fx = (x - 232 + n * 7 + (y - 160) * 0.35) / 62, fy = (y - 160 + n * 3.4) / 40, e = Math.hypot(fx, fy * (fy > 0 ? 0.86 : 1.05)) + (noise(x / 15 + t * 0.3, y / 7, 12) - 0.5) * 0.5, sock = (/** @type {number} */ cx, /** @type {number} */ cy, /** @type {number} */ rx, /** @type {number} */ ry) => Math.max(0, 1 - Math.hypot((fx - cx) / rx, (fy - cy) / ry)), dk = sock(-0.33, -0.16, 0.3, 0.3) + sock(0.27, -0.1, 0.27, 0.27) + sock(0.02, 0.62, 0.3, 0.2) * 0.9 + sock(0, 0.24, 0.16, 0.22) * 0.5;
          const v = (1 - e) * 2.2 * up - (1 - up) * 0.5 + bayer(x, y) * 0.5; if (v > 0.25 && id === water) { id = pale; st = 0.4 + Math.min(2.1, v * 1.5) - Math.min(1, dk * 1.7) * 2.3 * up + n * 0.7; if (st < 0.6) { id = dark; st = 1 + n * 0.5; } } else if (e < 1.5 && id === water) st -= (1.5 - e) * 1.4 * up;
        } void sink;
        c.put(x, y, shown(st < 0.7 && id === water ? dark : id, clamp(Math.round(st < 0.7 && id === water ? st + 1 : st), 0, 6), tt, sh)); if (id === rampId(GLOW) && st > 4.4) c.glow[y * W + x] = 30;
      }
    },
  },

  // a pane at night with the rain on it; out there a lamp, and sometimes not only a lamp
  rain_window: {
    def: { state: 'rain' }, mark: [266, 104], fps: 12, keys: [0, 1, 2, 3],
    lit: (t, o) => ({ amb: 0.1, lamps: [{ x: 480, y: 290, z: 60, k: 0.9, r: 220, c: o.key ?? 'lamp' }], rim: [1, 0.2, 0.15] }),
    back(m) {
      const E = { em: 2.4, rough: 0.5 }, ink = (/** @type {number[]} */ b, /** @type {Fn} */ g, t = 2.4) => m.form(b, (x, y) => (g(x, y) < 0 ? 1 : -1), { r: INK, t, ...E }), pane = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, t = 3.2) => { m.form([x, y, x + w, y + h], () => 1, { r: GLOW, t, em: 4 }); m.form([x + w / 2 - 1, y, x + w / 2 + 1, y + h], () => 1, { r: INK, t: 2, em: 2 }); m.form([x, y + h * 0.42, x + w, y + h * 0.42 + 2], () => 1, { r: INK, t: 2, em: 2 }); };
      m.wall({ r: BRINE, t: 2.5, ...E, tex: (x, y) => 2.5 * Math.exp(-(((x - 306) / 104) ** 2) - ((y - 70) / 86) ** 2) + y * 0.003 + (noise(x / 50, y / 40, 3) - 0.5) * 0.9 });
      // trees far off, roofs before them, the row of the other side of the street
      m.form([0, 60, W, 190], (x, y) => (y > 112 + noise(x / 24, 3, 4) * 34 - noise(x / 7, 5, 6) * 13 ? 1 : -1), { r: BRINE, t: 1.5, ...E, tex: (x, y) => 1.9 * Math.exp(-(((x - 300) / 62) ** 2) - ((y - 130) / 70) ** 2) - ramp01(150, 190, y) * 0.3 });
      const house = (/** @type {number} */ x, /** @type {number} */ w, /** @type {number} */ eave, /** @type {number} */ rise, t = 2.2) => ink([x - 12, eave - rise - 30, x + w + 12, 196], any(box(x, eave, x + w, 200), poly([[x - 9, eave + 3], [x + w * 0.56, eave - rise], [x + w + 9, eave + 3]]), box(x + w * 0.72, eave - rise - 8, x + w * 0.72 + 11, eave)), t);
      house(346, 66, 128, 34, 3.1); house(428, 80, 112, 46, 2.6); house(38, 120, 116, 50, 1.8); ink([38, 150, 74, 200], box(38, 150, 72, 200), 1); pane(86, 128, 26, 30); pane(126, 132, 17, 24, 1.6); pane(362, 146, 13, 15, 2); m.form([48, 158, 62, 196], () => 1, { r: GLOW, t: 1, em: 3 });
      // the road, wet: what shines hangs down in it
      m.form([0, 184, W, H], () => 1, { r: SLATE, t: 2.5, ...E, tex: (x, y) => { const s2 = noise(x / 12, y / 2.5, 8) - 0.5; return 3 * Math.exp(-(((x - 310 + s2 * 9) / (13 + (y - 184) * 0.5)) ** 2)) * (s2 > -0.1 ? 1 : 0.4) + 1.4 * Math.exp(-(((x - 99 + s2 * 6) / 13) ** 2)) * (s2 > 0 ? 1 : 0.3) + (y < 190 ? 0.9 : 0) + s2 * 0.8; } });
      for (let x = 166; x < 262; x += 11) ink([x, 158, x + 3, 188], box(x, 160, x + 2.4, 188), 2); ink([162, 164, 262, 168], box(162, 165, 262, 167.4), 2);
      // a car at the kerb with its lights left on
      ink([176, 148, 270, 196], any(box(182, 168, 262, 186, 6), poly([[196, 170], [208, 153], [240, 153], [252, 170]]), circle(200, 187, 8), circle(246, 187, 8)), 1.2); m.form([211, 156, 236, 167], () => 1, { r: BRINE, t: 3, ...E });
      for (const x of [184, 190]) m.form([x, 172, x + 5, 177], () => 1, { r: RED, t: 4, em: 4 }); m.form([178, 188, 200, 226], (x, y) => (noise(x / 4, y / 3, 7) > 0.45 ? 1 : -1), { r: RED, t: 1.6, em: 3 });
      ink([300, 48, 350, 200], any(stick(330, 200, 330, 62, 3, 2.2), bent([[330, 64], [328, 50], [318, 44], [307, 48]], 2, 1.6)), 1.6); m.form([296, 48, 318, 60], dome(poly([[303, 48], [312, 48], [318, 58], [296, 58]]), 8), { r: GLOW, t: 5.4, em: 4 });
    }, focus: (x, y) => 2.6 + Math.max(0, y - 190) * 0.05, bokeh: () => [[307, 56, 15, 0.42, 'sodium', 1], [99, 143, 11, 0.2, 'lamp', 1], [188, 174, 7, 0.34, 'red', 1]],
    still(m) {
      // the sash: old paint, putty; on the sill a fly and a key
      const bar = (/** @type {number[]} */ b, /** @type {Fn} */ h) => m.form(b, h, { r: PLASTER, t: 2.7, g: 0.25, rough: 0.5, tex: (x, y) => (noise(x / 10, y / 14, 4) > 0.7 ? -1.4 : 0) + (noise(x / 3, y / 3, 6) > 0.86 ? -0.7 : 0) });
      bar([0, 0, 46, H], (x) => 20 + Math.min(9, 46 - x) * 1.1 - (x < 26 && x > 22 ? 4 : 0)); bar([0, 0, W, 14], (x, y) => 24 + Math.min(6, 14 - y)); bar([0, 232, W, H], (x, y) => 30 + Math.min(6, y - 232) * 1.2 - (y > 250 ? 6 : 0)); m.line([[46, 14], [46, 232]], -2); m.line([[46, 232], [W, 232]], -1.6);
      bar([394, 14, 408, 232], (x) => 24 + Math.min(4, x - 394, 408 - x) * 1.2); m.line([[408, 14], [408, 232]], -1.6);
      m.cast([400, 190, W, 262], poly([[428, 202], [474, 202], [466, 250], [436, 250]]), -16, 5, 0.7, 5);
      for (const [x, y, k] of [[448, 150, 1], [456, 166, 2], [438, 172, 3], [466, 148, 4]]) { const st2 = curve([[451, 204], [450 + (x - 450) * 0.3, 184], [x, y + 8], [x + (k & 1 ? -9 : 9), y + 6], [x + (k & 1 ? -13 : 13), y + 20]], 4); m.line(st2, 2.6, undefined, TIMBER); m.line(st2.map(([a, b]) => [a + 1, b]), 3.6, undefined, TIMBER); const q = st2[st2.length - 1]; m.form([q[0] - 8, q[1] - 4, q[0] + 8, q[1] + 14], dome(oval(q[0], q[1] + 4, 3.6, 8, (k & 1 ? 0.5 : -0.4)), 3), { r: TIMBER, t: 3.6, rough: 0.6 }); }
      m.form([426, 198, 478, 254], (x, y) => { const d = -poly([[431, 208], [471, 208], [464, 250], [438, 250]])(x, y); return d < 0 ? -1 : 30 + Math.sqrt(Math.max(0, 900 - (x - 451) ** 2)); }, { r: RUST, t: 3.5, rough: 0.5, tex: (x, y) => (noise(x / 7, y / 7, 31) > 0.68 ? 0.9 : 0) + (y < 212 ? -1 : 0) }); m.form([426, 196, 478, 210], (x, y) => (box(427, 198, 475, 208, 2)(x, y) < 0 ? 33 + Math.sqrt(Math.max(0, 1000 - (x - 451) ** 2)) : -1), { r: RUST, t: 3.9, rough: 0.5 });
      const fl = oval(150, 254, 7, 4, 0.3); m.cast([138, 246, 162, 262], fl, 2, 3, 0.7, 2); m.form([138, 246, 162, 262], dome(fl, 4), { r: INK, t: 3.2, g: 0.9 }); for (const a of [0.4, 1, 1.7, 2.4]) m.line([[150, 252], [150 + Math.cos(a) * 9, 252 - Math.sin(a) * 7]], -2);
    },
    live() {},
    over(c, t, o) {
      const { s, d } = now(o, t);
      if (s === 'figure') shade2(c, 282, 92, 116, 2.4, 0.96); if (s === 'close') shade2(c, 262, 30, 330, 5, 0.97);
      const src = scratch; src.set(c.c); const in2 = (/** @type {number} */ x, /** @type {number} */ y) => x > 46 && y > 14 && y < 232 && (x < 394 || x > 408) && !(x > 424 && y > 194 && x < 480);
      const drop = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ r, L = 1) => { for (let b = Math.floor(y - r * L); b <= y + r; b++) for (let a = Math.floor(x - r); a <= x + r; a++) { const v = (b + 0.5 - y) / (b < y ? r * L : r), u = (a + 0.5 - x) / (r * (v < 0 ? 1 + v * 0.35 : 1)), q = u * u + v * v; if (q > 1 || !in2(a, b)) continue; const sx = clamp(Math.round(x - u * 90), 48, W - 1), sy = clamp(Math.round(y - v * 110), 15, 231); c.put(a, b, src[sy * W + sx]); c.veil(a, b, v < -0.2 ? 0x05070c : 0xbfd0dc, v < -0.2 ? 0.45 : v > 0.35 ? 0.34 : 0.05); if (r > 2.2 && u < -0.2 && u > -0.6 && v > -0.65 && v < -0.3) c.veil(a, b, 0xf0f6fa, 0.7); } };
      // beads that hold, more of them low and in clumps
      for (let i = 0; i < 420; i++) { const x = 46 + h2(i, 1, 21) * 434, y = 14 + h2(i, 2, 21) * 218, n = noise(x / 40, y / 40, 22); if (n < 0.4) continue; drop(x, y, 1.1 + h2(i, 3, 21) ** 3 * 5.4 * n); }
      // runs: each waits, gathers, goes in jerks, leaves beads
      for (let i = 0; i < 15; i++) { const sp = 26 + h2(i, 4, 21) * 60, T = 300 / sp + h2(i, 5, 21) * 3, n = Math.floor((t + h2(i, 6, 21) * T) / T), a = wrap(t + h2(i, 6, 21) * T, T), x0 = 52 + h2(i, n, 23) * 420, e = a + 0.35 * Math.sin(a * 3.1 + i), Y = 4 + e * sp, wob = (/** @type {number} */ y) => Math.round((noise(y / 15, i, 24) - 0.5) * 11); for (let y = Math.max(14, Y - 78); y < Y; y += 1) { const x = Math.floor(x0 + wob(y)); if (in2(x, y)) { c.veil(x, y, 0xa8bcc8, 0.3 * (1 - (Y - y) / 78)); c.veil(x + 1, y, 0x05070c, 0.3 * (1 - (Y - y) / 78)); } } for (let k = 1; k < 7; k++) { const y = Y - k * 11 - h2(i, k, 25) * 6; drop(x0 + wob(y), y, 1.4 + h2(i, k, 26) * 1.3); } drop(x0 + wob(Y), Y, 4 + h2(i, 7, 21) * 2, 1.6); }
    },
  },

  // boards by a door that stands open a hand; wet feet come this way, and no one with them
  footprints: {
    def: { state: 'dry', to: 'walk', at: 1, step: 0.75 }, mark: [226, 176], fps: 24, keys: [0, 2, 4, 6],
    lit: (t, o) => ({ amb: 0.07, lamps: [{ x: 330, y: 40, z: 40, k: 1.35, r: 205, c: o.key ?? 'moon' }, { x: 20, y: 300, z: 60, k: 0.4, r: 160, c: 'lamp' }], rim: [0, -1, 0.1] }),
    still(m) {
      m.form([0, 0, W, H], () => 1, { r: TIMBER, t: 3.1, g: 0.25, rough: 0.5, tilt: [0, -0.55], tex: (x, y) => { const Z = 294 / (y + 20), X = (x - 240) * Z / 420, k = Math.floor(X / 0.16 + 50), v = X / 0.16 + 50 - k, j = h2(k, 3, 7) * 2 + Math.floor((Z + h2(k, 4, 7)) / 1.4) * 1.4; void j; const end = wrap(Z + h2(k, 4, 7) * 1.4, 1.4); return (v < 0.06 ? -2.4 : v < 0.13 ? 0.6 : 0) + (h2(k, 1, 7) - 0.5) * 1 + (noise(X * 60, Z * 5, 5 + k) - 0.5) * 1.4 + (end < 0.02 ? -2 : 0) + (Math.hypot(v - 0.5, (end - 0.06) * 8) < 0.1 || Math.hypot(v - 0.5, (end - 1.34) * 8) < 0.1 ? -2 : 0); } });
      // skirting, the door and its dark
      m.form([0, 0, W, 58], (x, y) => 20 + (y > 38 ? 6 : 0) - Math.abs(y - 38) * 0.05, { r: GREEN, t: 2.5, rough: 0.5, tex: (x, y) => (noise(x / 20, y / 12, 3) - 0.5) * 1.3 + (y > 55 ? -1.2 : 0) }); m.cast([0, 0, W, 58], box(-10, -10, 500, 57), 0, 7, 0.7, 4);
      m.form([262, 0, 372, 60], () => 1, { r: INK, t: 0.6, rough: 0 }); m.form([252, 0, 264, 62], dome(box(252, -20, 264, 62, 2), 6), { r: TIMBER, t: 3 }); m.form([372, 0, 385, 62], dome(box(372, -20, 385, 62, 2), 6), { r: TIMBER, t: 3 });
      const dr = poly([[300, -10], [372, -10], [372, 60], [300, 76]]); m.cast([290, 0, 400, 90], dr, -16, 12, 0.75, 6); m.form([296, 0, 374, 80], (x, y) => (dr(x, y) < 0 ? 20 + (x - 300) * 0.3 + (x < 304 ? x - 304 : 0) : -1), { r: OXBLOOD, t: 3.2, g: 0.3, rough: 0.4, tex: (x, y) => (noise(x / 5, y / 40, 4) - 0.5) + (Math.abs(x - 316) < 1 || Math.abs(x - 356) < 1 ? -1.4 : 0) });
      // a child's ball that has stopped against the wall
      const bl = circle(122, 60, 21); m.cast([96, 36, 160, 100], oval(122, 76, 22, 7), -8, 6, 0.8, 5); m.form([100, 38, 144, 82], dome(bl, 21), { r: RED, t: 3, g: 0.8, rough: 0.25, pick: (x, y) => (Math.abs((y - 60) + (x - 122) * 0.4) < 5 ? IVORY : null) });
      m.stain(280, 92, 50, 9, -0.7, 9);
    },
    live(m, t, o) {
      const { s, d } = now(o, t), spots = [[0.44, 3.35, 0.2], [0.16, 2.95, 0.24], [0.2, 2.5, 0.16], [-0.04, 2.14, 0.14], [0.06, 1.76, 0.08], [-0.15, 1.48, 0.06], [-0.01, 1.2, -0.02]], n = s === 'walk' ? Math.min(spots.length, Math.floor(d / o.step) + 1) : s === 'all' ? spots.length : 0;
      for (let i = 0; i < n; i++) { const [X0, Z0, a] = spots[i], L = i % 2 ? 1 : -1, age = s === 'all' ? 9 : d - i * o.step, c = Math.cos(a), q = Math.sin(a), y0 = 294 / (Z0 + 0.23) - 20, y1 = Math.min(H, 294 / (Z0 - 0.23) - 20), k = 420 / Z0;
        for (let y = Math.floor(y0); y < y1; y++) for (let x = Math.max(0, Math.floor(240 + X0 * k * 1.1 - k * 0.3)); x < Math.min(W, 240 + X0 * k + k * 0.3); x++) {
          const Z = 294 / (y + 20.5), X = (x + 0.5 - 240) * Z / 420, gx = (X - X0) / 1.35, gz = (Z0 - Z) / 1.35, u = (gx * c - gz * q) * L * 100, v = (gx * q + gz * c) * 100;   // cm: u out from the middle, v to the toes
          let e = Math.min(Math.hypot(u / 3, (v + 9) / 3.4) - 1, Math.hypot((u + 0) / 4.6, (v - 4) / 4.4) - 1, Math.max(Math.abs(u - 1.1 - v * 0.05) / 2.4 - 1, Math.abs(v + 2) / 7 - 1)); for (const [tu, tv, r] of [[-3, 10.6, 1.75], [-0.4, 11.3, 1.15], [1.7, 10.7, 1.05], [3.4, 9.5, 0.95], [4.8, 7.9, 0.85]]) e = Math.min(e, (Math.hypot(u - tu, v - tv) / r - 1) * 0.6);
          e += (noise(x / 5, y / 4, 31 + i) - 0.5) * 0.14; if (e > 0) continue; const j = y * W + x; m.tn[j] -= 2.1; m.gl[j] = 1; m.ny[j] = 0; m.ro[j] = 0.1; if (e > -0.16 * (Z0 / 1.5)) m.tn[j] += v > 0 === (i % 2 === 0) ? 1.1 : 0.4; if (noise(x / 16, y / 3.4, 41 + i) > 0.66 && e < -0.2) { m.rp[j] = rampId(STEEL); m.tn[j] = 2.5; } void (1 * age);
        } }
    },
  },
}));
/** is this dot of the near things, which were drawn before the water */
const hereIs = (/** @type {Canvas} */ c, /** @type {number} */ x, /** @type {number} */ y) => c.c[y * W + x] >= 0 && NEAR(x, y);
const NEAR = (/** @type {number} */ x, /** @type {number} */ y) => { const e = poly([[-10, 206], [64, 214], [122, 238], [150, 280], [-10, 280]])(x + 0.5, y + 0.5); return -e + (noise((x + 0.5) / 9, (y + 0.5) / 9, 3) - 0.5) * 8 >= 0; };
/** of the keys: what is shown, which is down, where the finger is, the lamp (0, 1 red, 2 green) */
function padAt(/** @type {any} */ o, /** @type {number} */ t) {
  const { s, d } = now(o, t), code = String(o.code).split(''), P2 = 0.55; /** @type {any} */ const q = { show: [], down: '', finger: null, move: 0, off: 0, lamp: 0 };
  const verdict = (/** @type {string} */ k, /** @type {number} */ e) => { q.show = k === 'ok' ? code : wrap(e, 0.9) < 0.55 ? code : []; q.lamp = k === 'ok' ? 2 : wrap(e, 0.9) < 0.55 ? 1 : 0; };
  if (s === 'ok' || s === 'denied') { verdict(s, d); return q; }
  if (s !== 'enter') return q;
  const i = Math.floor(d / P2), f = wrap(d, P2) / P2, end = code.length * P2;
  if (d < end) { q.show = code.slice(0, f > 0.62 ? i + 1 : i); q.finger = [code[Math.max(0, i - 1)], code[i]]; q.move = ease(Math.min(1, f / 0.5)); q.off = i === 0 ? 1 - ease(Math.min(1, f / 0.5)) : 0; q.down = f > 0.6 && f < 0.95 ? code[i] : ''; }
  else { q.finger = [code[code.length - 1], code[code.length - 1]]; q.off = ease(Math.min(1, (d - end) / 0.5)); if (q.off >= 1) q.finger = null; q.show = code; if (d > end + 0.6) verdict(o.result, d - end - 0.6); }
  return q;
}
/** the floor the arrow shows */
function liftAt(/** @type {any} */ o, /** @type {number} */ t) {
  const { s, d, u } = now(o, t), shiver = jit(t, 12, 3) * 0.02;
  if (s === 'down' || s === 'up') { const D = o.floor - o.from, T = Math.abs(D) / (o.speed ?? 1.25); if (u < 0) return o.floor + shiver; const e = Math.min(1, d / T), v = e * Math.abs(D), st = Math.floor(v) + ease(Math.min(1, (v - Math.floor(v)) * 1.25)); return o.from + Math.sign(D) * Math.min(Math.abs(D), st) + shiver + (e >= 1 ? ring(d - T, 6, 0.18) * 0.12 : 0); }
  return (s === 'past' ? -1.6 : o.from) + shiver * (s === 'past' ? 2 : 0.4);
}

Object.assign(SHAPES, /** @type {Record<string, Shape>} */ ({
  // the hole of an old tub. drip | swirl: it empties, hair and all | back: what went down comes up again
  drain: {
    def: { state: 'drip', to: 'swirl', at: 1.2 }, mark: [222, 140], fps: 12, keys: [0, 2, 4, 6],
    lit: (t, o) => ({ amb: 0.12, lamps: [{ x: 370, y: -10, z: 90, k: 1.25, r: 235, c: o.key ?? 'fluor' }], rim: [-1, 0.2, 0.15] }),
    still(m) {
      // old enamel that falls away to the hole: a tide line of soap, a run of rust under the tap, a chip down to the iron
      const X = 222, Y = 140, far = (/** @type {number} */ x, /** @type {number} */ y) => Math.hypot((x - X) / 1.15, (y - Y) / 0.72);
      m.form([0, 0, W, H], (x, y) => { const r = far(x, y); return 60 + r * 0.3 + Math.max(0, 120 - r) ** 2 * -0.0016 + (r > 222 ? (r - 222) * 0.9 : 0); }, { r: IVORY, t: 3.5, g: 0.5, rough: 0.55, tex: (x, y) => {
        const r = far(x, y) + (noise(x / 34, y / 26, 4) - 0.5) * 16 + (noise(x / 7, y / 6, 14) - 0.5) * 5, tide = Math.abs(r - 168), e = Math.atan2(y - Y, x - X);
        return (tide < 2 ? -0.9 : tide < 9 && r < 168 ? -0.5 * (1 - tide / 9) : 0) - 0.9 * ramp01(120, 66, r) + (noise(e * 9, r / 50, 21) > 0.7 && r < 166 && r > 76 ? -0.35 : 0) + (h2(x / 2, y / 2, 15) > 0.988 ? -0.9 : 0);
      } });
      // rust: a run that parts in two, worn through by drops; its edge bleeds
      for (let i = 0; i < 46; i++) { const u = i / 46, y = -6 + u * 104, x = 228 + Math.sin(u * 5) * 4 - (i % 3 === 2 ? 9 * u : 0), w = 3 + 5 * u * (h2(i, 2, 3) * 0.7 + 0.5); m.stain(x, y, w + 4, 7, -0.16, 40 + i); if (i % 2) m.stain(x, y, w * 0.6, 5, -0.2, 90 + i, RUST); }
      m.stain(366, 200, 12, 7, -1.8, 51, INK); m.line([[354, 200], [360, 193], [371, 193], [379, 200]], 1.4); crack(m, 378, 202, 0.5, 5, 12, -1); m.worn([60, 90, 420, 240], 16, 44, { len: 18, spread: 2.5, d: -0.6 });
      // a ring that lay beside it all along
      const rg = (/** @type {number} */ x, /** @type {number} */ y) => Math.abs(oval(354, 128, 15, 9, 0.3)(x, y)) - 2.4; m.cast([330, 110, 380, 148], rg, -5, 5, 0.7, 2); m.form([330, 110, 380, 148], dome(rg, 2.6), { r: BRONZE, t: 4, metal: 1, g: 1, rough: 0 });
      // the waste: a flat brass collar worn white where the plug sits, a plate with holes let into it, a slotted screw
      const rim = oval(X, Y, 82, 52), lip = oval(X, Y + 1, 61, 38), B = [134, 80, 312, 200]; m.cast(B, rim, -3, 4, 0.55, 4);
      m.form(B, (x, y) => { const d = -rim(x, y), e = lip(x, y); return d < 0 ? -1 : 30 + Math.min(3, d) * 1.2 + (e < 5 ? -Math.max(0, 5 - e) * 1.1 : 0); }, { r: BRONZE, t: 3.3, metal: 0.45, g: 1, rough: 0.3, tex: (x, y) => { const e = lip(x, y), a = Math.atan2(y - Y, x - X); return (noise(a * 7, e / 9, 6) > 0.66 ? -1 : 0) + (e > 8 && e < 11 ? 0.9 : 0) + (noise(x / 5, y / 4, 7) > 0.82 ? -1 : 0); }, pick: (x, y) => (noise(x / 9, y / 7, 16) + (rim(x, y) > -4 ? 0.18 : 0) > 0.82 ? GREEN : null) });
      m.form(B, (x, y) => (lip(x, y) < 0 ? 20 + Math.min(5, -lip(x, y)) * 0.4 : -1), { r: BRONZE, t: 1.9, metal: 0.2, g: 0.6, rough: 0.5, tex: (x, y) => (noise(x / 8, y / 6, 18) - 0.5) * 1.6 - ramp01(-7, 0, lip(x, y)) * 2 });
      for (let i = 0; i < 6; i++) { const a = i * TAU / 6 + 0.35, hx = X + Math.cos(a) * 38, hy = Y + 1 + Math.sin(a) * 23.5, ho = oval(hx, hy, 13.5, 8.6), up = oval(hx, hy - 1.6, 13, 8.2); m.form([hx - 16, hy - 11, hx + 16, hy + 12], (x, y) => (ho(x, y) < 0 ? 6 : -1), { r: BRONZE, t: 4.2, rough: 0.2, tex: (x, y) => (up(x, y) < 0 ? -9 : 0), pick: (x, y) => (up(x, y) < 0 ? INK : null) }); }
      screw(m, X, Y + 1, 7, 0.5, { r: BRONZE, t: 3.1 });
    },
    live(m, t, o) {
      const { s, d } = now(o, t), X = 222, Y = 140, sw = s === 'swirl' ? Math.min(1, d) : 0, back = s === 'back' ? Math.min(1, d / 5) : 0, K = 0.63, turn = s === 'swirl' ? t * 3.2 : 0;
      // clear water: seen only by the thin bright threads that it winds into, and by its edge as that draws in
      if (sw > 0) { const R = 196 - Math.min(70, d * 9); m.tone([0, 0, W, H], (x, y) => { const u = (x - X) / 1.05, v = (y - Y) / K, r = Math.hypot(u, v) + (noise(x / 22, y / 18, 5) - 0.5) * 9; if (r > R || r < 30) return 0; if (r > R - 3) return 1; if (r > R - 7) return -0.7; const a = Math.atan2(v, u), w = Math.sin(a * 2 + Math.log(r) * 11 + turn * 1.9 + noise(x / 26, y / 20, 3) * 2.4), w2 = Math.sin(a * 5 + Math.log(r) * 17 + turn * 2.6 + noise(x / 13, y / 11, 4) * 3); return ((w > 0.93 ? 1.5 : w > 0.8 ? 0.4 : w < -0.9 ? -0.7 : -0.25) + (w2 > 0.95 ? 0.9 : 0)) * Math.min(1, (r - 28) / 16); }); }
      // it comes up again: black, slow, with a skin that wrinkles and shows the lamp
      if (back > 0) {
        const R = 26 + back * 138 + Math.sin(t * 1.9) * 1.5, rad = (/** @type {number} */ x, /** @type {number} */ y) => Math.hypot((x - X) / 1.2, (y - Y) / 0.76), f = (/** @type {number} */ x, /** @type {number} */ y) => rad(x, y) - R * (1 + 0.07 * Math.sin(Math.atan2(y - Y, x - X) * 2 + 1.1) + 0.05 * Math.sin(Math.atan2(y - Y, x - X) * 3 + 2.4 + t * 0.15) + 0.025 * Math.sin(Math.atan2(y - Y, x - X) * 7 + 0.6)) - (noise(x / 19, y / 15, 8) - 0.5) * 5;
        m.cast([0, 0, W, H], f, -2, 3, 0.5, 3);
        m.form([0, 0, W, H], (x, y) => { const q = -f(x, y); return q < 0 ? -1 : 130 + Math.min(5, q) * 1.1; }, { r: SEPIA, t: 1.3, g: 1, rough: 0.35, pick: (x, y) => (f(x, y) < -5 ? BAKELITE : null), tex: (x, y) => {
          const r = rad(x, y), e = f(x, y), g = Math.sin(r * 0.3 - t * 3.4) * Math.exp(-r / 46), win = Math.hypot((x - 318) / 30, (y - 92 - (x - 318) * 0.25) / 7) + (noise(x / 14, y / 5 + t * 0.5, 9) - 0.5) * 0.9 + g * 0.5, thread = Math.abs(noise(x / 52 + noise(x / 30, y / 26 + t * 0.06, 12) * 1.6, y / 20 + t * 0.05, 13) - 0.5);
          return (win < 0.75 ? 3.2 : win < 1 ? 1.4 : 0) + (g > 0.42 ? 1.5 : g < -0.45 ? -0.6 : 0) + (thread < 0.014 ? 1.2 : 0) + (e > -2.5 ? 1.4 : e > -6 ? 0.6 : 0) * (x + y > 340 ? 1 : 0.35);
        } });
        for (let i = 0; i < 3; i++) { const n = Math.floor(t * 0.7 + i * 0.37), a = wrap(t * 0.7 + i * 0.37, 1), x = X - 30 + h2(i, n, 5) * 62, y = Y - 12 + h2(i, 9 + n, 5) * 26, r = 1.5 + a * 8; if (a < 0.88) m.form([x - r, y - r, x + r, y + r], dome(oval(x, y, r, r * 0.72), r), { r: BAKELITE, t: 2.6, g: 1, rough: 0 }); else for (let k = 0; k < 14; k++) m.tone([x + Math.cos(k) * r * 1.3, y + Math.sin(k) * r * 0.9, x + Math.cos(k) * r * 1.3 + 1, y + Math.sin(k) * r * 0.9 + 1], () => 1.6); }
      }
      // wet hair: a clot wound into the holes, and one lock that lies out over the enamel. It leans with the water, it floats when it rises
      const flow = sw ? t * 1.5 : 0, lift = back * 26;
      for (let i = 0; i < 46; i++) { const cx = X - 18 + (h2(i, 1, 61) - 0.5) * 46, cy = Y + 9 + (h2(i, 2, 61) - 0.5) * 22 - lift * 0.2, r = 7 + h2(i, 3, 61) * 17, a0 = h2(i, 4, 61) * TAU + flow * 0.15, sp = 1.8 + h2(i, 5, 61) * 2.8; /** @type {number[][]} */ const p = []; for (let k = 0; k <= 12; k++) { const a = a0 + sp * k / 12, q = r * (1 + 0.25 * Math.sin(k * 1.1 + i)); p.push([cx + Math.cos(a) * q * 1.25, cy + Math.sin(a) * q * 0.7]); } m.line(p, i % 5 === 0 ? 3 : i % 3 ? 1.1 : 2, undefined, i % 3 ? INK : SEPIA); }
      const way = [[X - 20, Y + 6], [X - 58, Y - 8], [X - 92, Y + 4 - lift * 0.3], [X - 118, Y + 34 - lift], [X - 152, Y + 40 - lift], [X - 180, Y + 74 - lift * 1.5]];
      const lock = curve(way, 9); for (let i = 0; i < 22; i++) { const off = (h2(i, 1, 63) - 0.5) * 2, len = Math.floor(lock.length * (0.45 + h2(i, 2, 63) * 0.55)), p = lock.slice(0, len).map(([x, y], k) => { const q = k / lock.length, fan = off * (3 + 15 * q ** 1.6) + Math.sin(k * 0.24 + i * 1.7) * 2.2 * q, sway = Math.sin(k * 0.19 + i * 0.3 + (sw ? t * 5 : back ? t * 1.1 : 0)) * (sw ? 3.4 : back ? 3 : 0) * q; return [x + fan * 0.5, y + fan + sway]; }); if (!back && i < 6) m.line(p.map(([x, y]) => [x - 1, y + 2]), -0.8, IVORY); m.line(p, i % 6 === 0 ? 2.8 : i % 2 ? 1 : 1.7, undefined, i % 3 ? INK : SEPIA); }
      if (s === 'drip') { const q = wrap(t, 1.5), y = -10 + q * q * 900, hit = q - 0.408; if (y < Y - 10) m.form([X + 2, y - 8, X + 12, y + 5], dome(melt(3, circle(X + 7, y, 3.4), stick(X + 7, y - 7, X + 7, y, 0.8)), 4), { r: BRINE, t: 5, g: 1, rough: 0 }); else if (hit < 0.3) for (let i = 0; i < 7; i++) { const a = -2.9 + i * 0.44, r = hit * (50 + h2(i, 2, 66) * 50); m.dot(X + 7 + Math.cos(a) * r, Y - 10 + Math.sin(a) * r * 0.9 + hit * hit * 300, { r: BRINE, t: 5.4 }); } }
    },
  },

  // frosted glass in a door. none → slap: a hand, all at once | slide: it goes down and leaves its wet
  hand_glass: {
    def: { state: 'none', to: 'slap', at: 1.4 }, mark: [238, 120], fps: 24, keys: [0, 1.5, 2.5, 4.5],
    lit: (t, o) => { const { s, d } = now(o, t); void d; return { amb: 0.1, lamps: [{ x: s === 'none' ? 300 : 210, y: 40, z: 90, k: 1, r: 240, c: o.key ?? 'moon' }], rim: [-1, -0.4, 0.14] }; },
    back(m) { m.wall({ r: TILE, t: 3, em: 2.6, tex: (x, y) => 1.5 * Math.exp(-(((x - 320) / 90) ** 2) - ((y - 60) / 90) ** 2) - (x < 150 ? 0.8 : 0) + (y > 190 ? -1 : 0) }); m.form([294, 20, 352, 34], () => 1, { r: P.SALT, t: 5, em: 4 }); m.form([150, 60, 196, 220], bevel(box(152, 62, 194, 222), 8), { r: GREEN, t: 2.3, em: 2.4 }); }, focus: () => 13,
    still(m) {
      const E = 78; m.form([0, 0, E, H], (x) => 30 + Math.min(10, E - x) * 1.1 - (x < 40 && x > 36 ? 4 : 0), { r: GREEN, t: 2.7, g: 0.3, rough: 0.45, tex: (x, y) => (noise(x / 9, y / 40, 3) - 0.5) + (noise(x / 9, y / 9, 6) > 0.72 ? -1.3 : 0) }); m.form([0, 236, W, H], (x, y) => 30 + Math.min(9, y - 236) * 1.1, { r: GREEN, t: 2.7, g: 0.3, rough: 0.45, tex: (x, y) => (noise(x / 40, y / 9, 4) - 0.5) + (noise(x / 9, y / 9, 7) > 0.72 ? -1.3 : 0) }); m.cast([0, 0, E, H], box(-9, -9, E, 290), 6, 0, 0.6, 4);
      for (const [x, y] of [[20, 46], [22, 190], [170, 254], [350, 255]]) screw(m, x, y, 4.5, x);
    },
    live() {},
    over(c, t, o) {
      const { s, d } = now(o, t), on = s === 'slap' || s === 'slide' || s === 'held', E = 78, hx = 238 + (on && d < 0.25 ? Math.round(ring(d, 14, 0.07) * 3) : 0), sl = s === 'slide' && d > 0.9 ? Math.round(Math.min(96, (d - 0.9) ** 1.3 * 24 + Math.floor((d - 0.9) * 2.4) * 2)) : 0, hy = 148 + sl, inG = (/** @type {number} */ x, /** @type {number} */ y) => x >= E && y < 236, size = 1.04;
      // wire in the glass, and its grain: each cell bends the light another way
      const pane = (o.pane ??= {})[s === 'none' ? 0 : 1]; if (pane) c.c.set(pane); else { const src = scratch; src.set(c.c); for (let y = 0; y < 236; y++) for (let x = E; x < W; x++) { const q = src[clamp(Math.floor(y / 12) * 12 + 6, 0, 235) * W + clamp(Math.floor(x / 12) * 12 + 6, E, W - 1)]; c.put(x, y, q); } o.pane[s === 'none' ? 0 : 1] = c.c.slice(); }
      // the one behind it
      if (on) shade2(c, hx + 86, 44 + sl * 0.2, 420, 16, 0.72 * Math.min(1, 0.45 + d), 0x10161c, -10); else if (o.to === 'slap' || o.to === 'slide') { const q = ramp01(o.at - 0.35, o.at, t); if (q > 0) shade2(c, hx + 130 - q * 40, 40, 420, 20, 0.5 * q, 0x10161c); }
      if (on) {
        // palm to us: pads press white, the hollow stays dark
        const fing = [[-36, -18, -52, -62, -58, -96, 11.5], [-13, -30, -18, -82, -20, -122, 12.5], [12, -30, 17, -82, 21, -119, 12.5], [34, -20, 46, -62, 54, -92, 11]], thumb = [-40, 26, -74, 2, -98, -20, 13];
        const seg = (/** @type {number[]} */ f) => melt(5, stick(f[0], f[1], f[2], f[3], f[6] * 1.02, f[6] * 0.96), stick(f[2], f[3], f[4], f[5], f[6] * 0.96, f[6] * 0.84)), palm = melt(16, oval(-2, 10, 44, 36), stick(-22, 30, -12, 48, 22, 19), stick(22, 24, 12, 50, 22, 18)), all = [...fing, thumb].map(seg), arm = stick(1, 54, 16, 150, 25, 32), K2 = rampId(o.skin === 'flesh' ? FLESH : PALLID), T = tintId('moon');
        const pads = [...fing, thumb].map((f, i) => melt(6, oval(f[4], f[5] + 1, f[6] * 0.74, f[6] * 0.9), stick(f[2] * 0.8 + f[4] * 0.2, f[3] * 0.8 + f[5] * 0.2, f[4], f[5], f[6] * 0.42, f[6] * 0.6), ...(i % 2 ? [] : [oval((f[0] + f[2]) / 2, (f[1] + f[3]) / 2 - 3, f[6] * 0.5, 13)]))).concat([melt(10, oval(-25, 27, 14, 25, 0.42), oval(25, 24, 11, 27, -0.2), stick(-14, 50, 14, 52, 9, 8), stick(-30, -13, 30, -11, 8, 7))]);
        // the smear, above a hand that has slipped
        if (sl > 0) for (let y = hy - sl - 134; y < hy + 30; y++) for (let x = hx - 116; x < hx + 70; x++) { if (!inG(x, y)) continue; for (const f of [...fing, thumb, [0, 0, 0, 0, -16, 20, 20], [0, 0, 0, 0, 20, 20, 18]]) { const X = hx + f[4] * size, y0 = hy - sl + f[5] * size, y1 = hy + f[5] * size; if (Math.abs(x - X + (noise(y / 20, X, 3) - 0.5) * 3) < f[6] * 0.66 && y > y0 && y < y1 && h2(x, y / 9, 6) > 0.22) { c.veil(x, y, 0xe2eef2, 0.2 + (h2(x, 3, 7) > 0.6 ? 0.14 : 0)); break; } } }
        for (let y = Math.max(0, hy - 140); y < 236; y++) for (let x = Math.max(E, hx - 130); x < hx + 110; x++) {
          const u = (x + 0.5 - hx) / size, v = (y + 0.5 - hy) / size; let e = palm(u, v); for (const f of all) e = Math.min(e, f(u, v)); const ar = arm(u, v), body = Math.min(e, ar + 1); if (body > 3) continue;
          let p = 9; for (const q of pads) p = Math.min(p, q(u, v)); p += (noise(x / 9, y / 9, 13) - 0.5) * 4; const g = (bayer(x, y) * 0.9 ) * (p < -2 ? 0.4 : 1);
          let st = e < 0 ? 2.4 + Math.min(1, -e / 14) * 0.5 : 1.3 - Math.max(0, ar) * 0.1; st += 1.9 * ramp01(5, -4, p); st += (d < 0.1 ? 0.6 : 0) - ramp01(60, 120, v) * 1.2; const edge = body + g * 2.2; if (edge > 0) continue; c.put(x, y, shown(K2, clamp(Math.round(st + g), 0, 6), T, p < 0 ? 2 : 1));
        }
        // breath of the blow on the pane
        for (let i = 0; i < 1400; i++) { const a = h2(i, 1, 31) * TAU, r = 60 + h2(i, 2, 31) * 88, x = hx + Math.cos(a) * r, y = hy - sl + Math.sin(a) * r * 0.9; if (inG(x, y)) c.veil(x, y, 0xe2eef2, 0.16 * (1 - (r - 60) / 88) * Math.max(0, 1 - d / 5)); }
      }
      for (let y = 0; y < 236; y++) for (let x = E; x < W; x++) { const a = wrap(x - 92 + (y & 1 ? 0 : 0), 52), b = wrap(y - 20, 52); if (a < 1 || b < 1) c.veil(x, y, 0x0c1216, 0.5); else if ((a < 2 || b < 2)) c.veil(x, y, 0xdce8ec, 0.16); }
      for (let y = 190; y < 236; y++) for (let x = E; x < W; x++) if (noise(x / 30, y / 12, 14) * (y - 180) / 50 > 0.42) c.veil(x, y, 0x14201c, 0.3);
    },
  },

  // the rail over the drop. empty → grip: four fingers come up over it | slip: they let go, one and then one
  hand_rail: {
    def: { state: 'grip', to: 'slip', at: 2 }, mark: [214, 136], fps: 24, keys: [0, 1, 3, 4.5, 6],
    lit: (t, o) => ({ amb: 0.09, lamps: [{ x: 96, y: 6, z: 74, k: 1.35, r: 200, c: o.key ?? 'cold' }], rim: [1, 0.4, 0.3] }),
    back(m) { m.wall({ r: NAVY, t: 1.9, tex: (x, y) => 1.4 * Math.exp(-(((x - 350) / 130) ** 2) - ((y - 230) / 70) ** 2) }); for (const [x, y, w, h] of [[290, 150, 52, 150], [356, 104, 46, 190], [416, 166, 70, 130], [40, 190, 80, 110]]) m.form([x, y, x + w, y + h], () => 1, { r: SLATE, t: 1.8 }); for (const [x, y] of [[300, 214], [318, 236], [370, 132], [384, 150], [370, 196], [430, 200], [448, 224]]) m.form([x, y, x + 8, y + 10], () => 1, { r: GLOW, t: 3.4, em: 4 }); }, focus: () => 5, bokeh: () => [[338, 214, 11, 0.4, 'sodium', 0.95], [391, 240, 14, 0.36, 'lamp', 1], [402, 229, 9, 0.3, 'lamp', 1], [436, 206, 8, 0.36, 'red', 1], [286, 252, 9, 0.24, 'lamp', 1], [455, 250, 12, 0.22, 'cold', 1]],
    still(m) {
      const rail = stick(-30, 166, 520, 126, 35), post = stick(62, 150, 70, 300, 13); m.form([40, 150, 96, H], dome(post, 13), { r: IRON, t: 3, metal: 0.4, g: 0.6, rough: 0.3, tex: (x, y) => (noise(x / 9, y / 12, 3) > 0.66 ? -1 : 0) }); m.cast([40, 150, 96, H], rail, 3, 12, 0.8, 5);
      const pt = (/** @type {number} */ x, /** @type {number} */ y) => noise(x / 15, y / 9, 5) + noise(x / 4, y / 4, 6) * 0.22; m.form([0, 80, W, 212], dome(rail, 35), { r: OXBLOOD, t: 3.2, g: 0.7, rough: 0.35, pick: (x, y) => (pt(x, y) > 0.78 ? RUST : null), tex: (x, y) => (pt(x, y) > 0.78 ? -0.5 : pt(x, y) > 0.74 ? 0.9 : 0) + (noise(x / 40, y / 20, 8) - 0.5) * 0.7 }); m.worn([120, 112, 330, 170], 22, 33, { a: 1.5, len: 12, d: 1.2, spread: 0.6, on: OXBLOOD });
      // drops that hang under it
      for (const x of [22, 34, 318, 352, 361, 432]) { const y = 200 - (x + 30) * 0.0727; m.form([x - 3, y - 4, x + 4, y + 5], dome(oval(x, y, 2.4, 3.6), 3), { r: BRINE, t: 4, g: 1, rough: 0 }); }
    },
    live(m, t, o) {
      const { s, d, u } = now(o, t), skin = o.glove ?? true ? SLATE : o.skin === 'pale' ? PALLID : FLESH, yr = (/** @type {number} */ x) => 166 - (x + 30) * 0.0727, top = (/** @type {number} */ x) => yr(x) - 35;
      const n = [[146, 20, 56, 7], [185, 21.5, 66, 2], [225, 21, 62, -4], [261, 17.5, 46, -10]];
      // each: 0 gone, 1 over the rail. Slow fingers, no two alike; the little one goes first, the second holds longest
      const at = n.map(([x], i) => { const order = [2, 3, 1, 0][i], come = [0.42, 0.16, 0, 0.27][i], go = 0.5 + order * 0.85; void x; return { k: s === 'grip' ? (u < 0 ? 1 : ease(ramp01(come, come + 0.24, d))) : s === 'slip' ? 1 - ramp01(go, go + 0.24, d) : 0, drag: s === 'slip' ? ease(ramp01(0, go, d)) * 9 : 0, hard: s === 'slip' ? Math.round(jit(t, 12, 20 + i) * 0.7) : 0 }; });
      // the back of the hand, behind the rail and lower than it: only the knuckles look over
      const held = Math.max(...at.map((q) => q.k)), all = at.reduce((v, q) => v + q.k, 0) / 4, sink = (1 - all) * 15 + (1 - held) * 30;
      if (held > 0) { const B = [100, 60, 306, 150], back = melt(9, ...n.map(([x, r], i) => circle(x - 2 + i, top(x) - 1 + sink + at[i].drag * 0.5, r * 0.82)), stick(150, top(150) + 12 + sink, 250, top(250) + 12 + sink, 14)); m.form(B, (x, y) => (y > top(x) + 3 ? -1 : dome(back, 22)(x, y)), { r: skin, t: 2.5, rough: 0.4, g: 0.1, tex: (x, y) => -1.3 * ramp01(top(x) - 9, top(x) + 1, y) }); }
      for (const i of [3, 2, 1, 0]) {
        const [x, r, L, lean] = n[i], { k, drag, hard } = at[i], Y = yr(x), T = top(x);
        if (k <= 0) { if (s === 'slip') m.tone([x - 15, Y - 32, x + 15, Y + 26], (a, b) => (h2(a, b / 9, 3) > 0.5 && Math.abs(a - x) < 13 ? 1.1 * ramp01(-32, 10, b - Y) : 0)); continue; }
        // over the top: a joint on the crest, the pad round the front, the nail to us. What goes over the edge turns away from us there
        const X = x + hard, tip = mix(T - 6, Y + L * 0.62 - 9, k) - drag, j1 = T + 15 - drag * 0.5, j2 = mix(j1, tip - r, 0.5), e = T - 8 + (1 - k) * 4, B = [X - 42, e - 12, X + 42, tip + 6];
        const f = limbs([[X - lean * 0.5, j1 - 30, X, j1, r * 0.98, r * 1.08], [X, j1, X + lean * 0.6, j2, r * 1.08, r * 0.96], [X + lean * 0.6, j2, X + lean, tip - r * 0.86, r * 0.98, r * 0.84]]);
        m.cast(B, (a, b) => stick(X, T, X + lean, tip - r, r)(a, b), 7, 9, 0.8, 5);
        m.form(B, (a, b) => { const q = (a - X + lean * 0.4) / r, lim = e + q * q * 7; if (b < lim) return -1; const h = f(a, b); return h < 0 ? -1 : h - Math.max(0, 15 - (b - lim)) ** 2 * 0.045; }, { r: skin, t: 3.4, rough: 0.35, g: 0.15, tex: (a, b) => {
          const q = (a - X) / r, v = b - j1 + q * q * 5, w = b - j2 - 4 + (a - X - lean * 0.6) ** 2 * 0.012, c = Math.abs(q) < 0.72;
          return (c && (Math.abs(v) < 0.7 || Math.abs(v - 5) < 0.6) ? -0.9 : 0) + (c && Math.abs(v - 10) < 0.6 && h2(a / 3, i, 4) > 0.4 ? -0.7 : 0) + (c && Math.abs(w) < 0.7 ? -0.9 : 0) + (v > -13 && v < -2 && Math.abs(q) < 0.55 ? (s === 'slip' ? 0.7 : 0.35) : 0) + (noise(a / 8, b / 8, i) - 0.5) * 0.5 - (q > 0.82 ? 0.8 : 0) + (b > tip - r * 0.5 ? 0.3 : 0);
        } });
        if (o.glove === false && k > 0.55) {
          const cx = X + lean, cy = tip - r * 0.78, nl = turned(box(-r * 0.56, -r * 0.66, r * 0.56, r * 0.66, r * 0.4), cx, cy, -lean * 0.02);
          m.form([X - 36, tip - 50, X + 40, tip + 6], bevel(nl, 2.4, 0.9), { r: o.skin === 'pale' ? IVORY : FLESH, t: 3.9, g: 0.8, rough: 0.1, tex: (a, b) => (b > cy + r * 0.4 ? 0.9 : 0) + (b < cy - r * 0.42 ? 0.45 : 0) + (nl(a, b) > -1.2 && b < cy + r * 0.3 ? -0.9 : 0) - (i === 1 && Math.abs(a - cx - 5 - (b - cy) * 0.25) < 0.7 ? 2.4 : 0) });
          m.line([[cx - r * 0.4, cy + r * 0.6], [cx + r * 0.4, cy + r * 0.6]], -2.4);
        }
      }
    },
  },

  // a tooth and the tongs over an enamel dish. held → drop
  tooth: {
    def: { state: 'held', to: 'drop', at: 2 }, mark: [226, 142], fps: 24, keys: [0, 1, 2.2, 3],
    lit: (t, o) => { const a = Math.sin(t * 0.9) * 26; return { amb: 0.1, lamps: [{ x: 150 + a, y: 10, z: 84, k: 1.5, r: 200, c: o.key ?? 'lamp' }], rim: [1, 0.2, 0.35] }; },
    still(m) {
      m.form([0, 0, W, H], () => 1, { r: CLOTH, t: 2.3, rough: 0.6, tex: (x, y) => (noise(x / 50, y / 40, 3) - 0.5) * 1.4 - 1.2 * Math.exp(-(((y - x * 0.2 - 20) / 5) ** 2)) });
      // the dish: blue lip, chips, something rust-brown dried in it
      const tr = melt(60, oval(210, 182, 178, 74), oval(330, 214, 120, 56)); m.cast([10, 90, W, H], tr, 10, 12, 0.85, 8); m.form([10, 90, W, H], (x, y) => { const e = -tr(x, y); return e < 0 ? -1 : e < 9 ? 30 + Math.sqrt(Math.max(0, 30 - (e - 5) ** 2)) * 1.2 : 30 - Math.min(16, e - 9) * 0.9; }, { r: IVORY, t: 3.8, g: 0.8, rough: 0.2, tilt: [0, -0.25], pick: (x, y) => { const e = -tr(x, y); return e < 7 ? NAVY : null; }, tex: (x, y) => { const e = -tr(x, y); return e < 7 ? 0.8 - (noise(x / 9, y / 9, 7) > 0.7 ? 2.4 : 0) : (noise(x / 30, y / 20, 4) - 0.5) * 0.6; } });
      m.stain(290, 214, 44, 13, -1.1, 21, RUST); m.stain(160, 220, 20, 6, -0.7, 22, RUST); m.stain(340, 196, 7, 4, -1, 23, RUST);
      const tg = turned(box(-27, -14, 27, 14, 3), 420, 84, 0.22); m.cast([386, 60, 456, 110], tg, 3, 5, 0.7, 2); m.form([386, 60, 456, 110], bevel(tg, 1.5), { r: PAPER, t: 3.5, rough: 0.4 }); m.text('31', 408, 72, 20, { r: INK, t: 2, w: 2, a: 0.22 }); m.line([[394, 78], [372, 66], [340, 74], [318, 60]], 4, undefined, PAPER);
    },
    live(m, t, o) {
      const { s, d } = now(o, t), fall = s === 'drop', g = fall ? (d < 0.2 ? (d / 0.2) ** 2 * 62 : 62 - Math.abs(Math.sin(Math.min(Math.PI * 2, (d - 0.2) * 11))) * 15 * Math.exp(-(d - 0.2) * 4)) : 0, rot = fall ? -0.12 - Math.min(1.3, d * 3.4) * (d < 0.9 ? 1 : 1) + ring(d - 0.45, 3, 0.25) * 0.14 : -0.12, sh = fall ? 0 : Math.round(jit(t, 10, 3) * 0.9), X = 222 + sh + (fall ? Math.min(20, d * 40) : 0), Y = 126 + g + (s === 'lying' ? 62 : 0);
      const T = s === 'lying' ? -1.42 : rot, B = [X - 80, Y - 80, X + 80, Y + 80], crown = melt(8, circle(-12, -24, 14), circle(12, -25, 14), box(-24, -24, 24, 2, 9)), root = melt(5, stick(-13, 0, -19, 48, 11, 3.4), stick(12, 0, 14, 40, 11, 3)), all = turned(melt(7, crown, root), X, Y, T), C = Math.cos(-T), S = Math.sin(-T), ly = (/** @type {number} */ x, /** @type {number} */ y) => (x - X) * S + (y - Y) * C, lx = (/** @type {number} */ x, /** @type {number} */ y) => (x - X) * C - (y - Y) * S;
      const high = Math.max(0, 62 - g) * (s === 'lying' ? 0 : 1); m.cast(B, all, 8 + high * 0.35, 8 + high * 1.05, 0.75, 3 + high * 0.1);
      m.form(B, dome(all, 15, 1.05), { r: IVORY, t: 4, g: 0.9, rough: 0.2, pick: (x, y) => { const v = ly(x, y), u = lx(x, y); return Math.hypot((u - 3) / 8, (v + 31) / 5) < 1 ? IRON : v > 4 + Math.sin(u * 0.4) * 2 ? PAPER : null; }, tex: (x, y) => { const v = ly(x, y), u = lx(x, y); return (v > 4 ? -0.5 - v * 0.02 + (noise(u / 3, v / 9, 4) - 0.5) * 1.3 : 0) + (Math.abs(v - 4 - Math.sin(u * 0.4) * 2) < 1 ? -1.4 : 0) - (Math.abs(u - 1 - v * 0.05) < 1 && v < -28 ? 1.5 : 0) - (v > 34 ? 1.4 : 0); } });
      if (s === 'lying') return;
      // tongs from the upper right; when it drops they spring open
      const op = fall ? 10 * Math.min(1, d * 12) + ring(d, 9, 0.1) * 3 : 0, away = fall ? ease(ramp01(0.5, 1.6, d)) * 140 : 0, px = 222 + sh + away, py = 110 - away * 0.8; for (const q of [-1, 1]) { const ax = px + q * (22 + op), ay = py - q * 3, bx = px + 130 + q * 16, by = py - 132 + q * 15, mx = mix(ax, bx, 0.36) + q * 11, my = mix(ay, by, 0.36) + q * 5, f = melt(4, stick(ax - q * 4, ay + 3, ax + q * 2, ay - 8, 2.4, 3.6), stick(ax + q * 2, ay - 8, mx, my, 3.6, 6), stick(mx, my, bx, by, 6, 10)); m.cast([ax - 30, -10, W, ay + 40], f, 14, 44, 0.5, 9); m.form([Math.min(ax, bx) - 20, 0, W, ay + 12], dome(f, 7), { r: STEEL, t: 3.8, metal: 1, g: 1, rough: 0.05, tex: (x, y) => { const e = Math.hypot(x - ax, y - ay); return e > 60 && e < 104 && wrap(e, 7) < 2.4 ? -1.4 : 0; } }); }
    },
  },

  // the row of bells below stairs. ring: the one of a room that has been shut for years
  bell: {
    def: { state: 'still', to: 'ring', at: 1.4, room: 'NURSERY', every: 2.6 }, mark: [196, 130], fps: 24, keys: [0, 1.6, 2, 2.4],
    lit: (t, o) => ({ amb: 0.09, lamps: [{ x: 90, y: -10, z: 90, k: 1.4, r: 235, c: o.key ?? 'lamp' }], rim: [1, 0.2, 0.35] }),
    still(m) {
      plaster(m, { r: GREEN, t: 2.5 }, 61, 0.9); m.stain(330, 130, 60, 70, -0.6, 62); m.stain(120, 210, 70, 26, -0.5, 63);
      const bd = box(-10, 22, 500, 62, 3); m.cast([0, 20, W, 64], bd, 5, 10, 0.8, 5); m.form([0, 20, W, 64], bevel(bd, 5), { r: TIMBER, t: 3, g: 0.3, rough: 0.4, tex: (x, y) => (noise(x / 50, y / 4, 4) - 0.5) * 1.6 }); const b2 = box(-10, 212, 500, 250, 2); m.cast([0, 210, W, 252], b2, 4, 7, 0.8, 4); m.form([0, 210, W, 252], bevel(b2, 4), { r: TIMBER, t: 2.9, g: 0.3, rough: 0.4, tex: (x, y) => (noise(x / 50, y / 4, 5) - 0.5) * 1.6 });
      oneBell(m, 344, 1.16, 0, 'LIBRARY', true); oneBell(m, 451, 0.7, 0.05, 'EAST RM', true); oneBell(m, 66, 0.8, 0, 'DINING', true);
      // web between two that have not moved; dust that comes off the board at a pull
      for (const pts of [[[392, 62], [410, 84], [440, 62]], [[402, 62], [411, 84]], [[424, 62], [411, 84], [414, 108], [452, 140]], [[398, 74], [428, 72]]]) m.line(pts, 1.1);
    },
    live(m, t, o) {
      const { s, d } = now(o, t), p = s === 'ring' ? wrap(d, o.every) : -1, sw = ring(p, 4.6, 0.5);
      oneBell(m, 196, 1, sw * 0.62 + jit(t, 2, 5) * 0.01, String(o.room), false);
      if (p >= 0 && p < 1.4) for (let i = 0; i < 26; i++) { const q = p - h2(i, 1, 8) * 0.3; if (q > 0) m.tone([150 + h2(i, 2, 8) * 90, 64 + q * (30 + h2(i, 3, 8) * 90), 151 + h2(i, 2, 8) * 90, 65 + q * (30 + h2(i, 3, 8) * 90)], () => 1.8 * (1 - p / 1.4)); }
    },
  },

  // glass, a needle, a drop. hold | push: the plunger goes, a thread jumps from the needle
  syringe: {
    def: { state: 'hold', to: 'push', at: 2, fluid: 'amber' }, mark: [226, 140], fps: 24, keys: [0, 1.6, 2.6, 4],
    lit: (t, o) => ({ amb: 0.13, lamps: [{ x: 210, y: -30, z: 90, k: 1.4, r: 250, c: o.key ?? 'fluor' }], rim: [-1, 0.5, 0.4] }),
    back(m) {
      m.wall({ r: TILE, t: 1.8, tex: (x, y) => (wrap(x, 44) < 3 || wrap(y, 44) < 3 ? -1 : 0) + 1.3 * Math.exp(-(((x - 120) / 110) ** 2) - ((y - 60) / 80) ** 2) });
      m.form([300, 0, W, 186], bevel(box(304, -20, 500, 182, 3), 8), { r: STEEL, t: 2.4 }); m.form([312, 0, W, 174], () => 1, { r: NAVY, t: 1.8, tex: (x, y) => (y > 84 && y < 92 ? 2 : 0) });
      for (const [x, w, h, r, y] of /** @type {[number, number, number, any, number][]} */ ([[322, 22, 48, GREEN, 84], [350, 15, 34, RUST, 84], [371, 28, 26, IVORY, 84], [408, 17, 58, BRINE, 84], [436, 30, 40, RUST, 84], [318, 34, 30, IVORY, 172], [362, 18, 60, BRONZE, 172], [388, 20, 44, GREEN, 172]])) { m.form([x, y - h, x + w, y], dome(melt(6, box(x, y - h * 0.72, x + w, y, 5), box(x + w * 0.32, y - h, x + w * 0.68, y)), w / 2), { r, t: 3.3, g: 0.9 }); m.form([x + 2, y - h * 0.45, x + w - 2, y - h * 0.18], () => 1, { r: PAPER, t: 3 }); }
      m.form([0, 196, 214, H], (x, y) => 20 + Math.min(7, y - 196), { r: CLOTH, t: 3.6, tex: (x, y) => Math.sin(x * 0.16 + noise(x / 30, y / 40, 4) * 5) * 0.6 }); m.form([0, 184, 226, 198], dome(box(-20, 185, 224, 196, 5), 6), { r: STEEL, t: 4, metal: 0.8, g: 1 });
    }, focus: (x) => (x > 300 ? 3.4 : 5), bokeh: () => [[84, 34, 23, 0.5, 'fluor', 0.9], [126, 20, 17, 0.34, 'fluor', 0.9], [50, 16, 15, 0.26, 'fluor', 0.9], [436, 200, 8, 0.4, 'red', 1]],
    still() {},
    live(m, t, o) {
      const { s, d } = now(o, t), pu = s === 'push' ? Math.min(1, d / 3.2) : s === 'empty' ? 1 : 0, A = -2.52, ox = 196, oy = 120 + Math.round(jit(t, 6, 4) * 0.8), C = Math.cos(A), S = Math.sin(A), R = 27, L = 206, at = (/** @type {number} */ u, v = 0) => [ox - C * u - S * v, oy - S * u + C * v], loc = (/** @type {number} */ x, /** @type {number} */ y) => [-((x - ox) * C + (y - oy) * S), (x - ox) * -S + (y - oy) * C], bar = (/** @type {number} */ u0, /** @type {number} */ u1, /** @type {number} */ r, k = 1) => (/** @type {number} */ x, /** @type {number} */ y) => { const [u, v] = loc(x, y); return u < u0 || u > u1 || Math.abs(v) > r ? -1 : Math.sqrt(r * r - v * v) * k; }, all = [0, 0, W, H], liq = o.fluid === 'green' ? CRT : o.fluid === 'clear' ? BRINE : o.fluid === 'red' ? OXBLOOD : RUST, end = mix(150, 26, pu);
      // needle, its hub
      const tip = at(-118), n0 = at(-10); m.form([0, 0, 240, 180], dome(stick(tip[0], tip[1], n0[0], n0[1], 1, 1.9), 2), { r: STEEL, t: 4.6, metal: 0.6, g: 1, rough: 0 });
      m.form(all, bar(-18, 2, 9), { r: STEEL, t: 3.6, metal: 1, g: 1, rough: 0 }); m.form(all, bar(-3, 4, 14), { r: STEEL, t: 3.4, metal: 1, g: 1, rough: 0 });
      // plunger behind the glass
      m.form(all, bar(end, 420, 8), { r: STEEL, t: 3.7, metal: 1, g: 1, rough: 0.05 });
      m.form(all, bar(4, L, R, 0.8), { r: BRINE, t: 2.9, g: 0.7, rough: 0.15, tex: (x, y) => { const [u, v] = loc(x, y); return u > end + 14 && Math.abs(v) < 8 ? NaN : -Math.abs(v) / R * 0.9 + (Math.abs(v) > R - 2 ? 2.2 : 0); } });
      m.form(all, bar(6, end, R - 4, 0.9), { r: liq, t: 3.6, g: 0.4, rough: 0.15, tex: (x, y) => { const [u, v] = loc(x, y); return (v > 8 ? 0.9 : 0) - (v < -16 ? 0.7 : 0) + (u > end - 2 ? -1 : 0) + (noise(u / 30 + t * 0.1, v / 7, 5) > 0.66 ? -0.5 : 0); } });
      m.form(all, bar(end, end + 15, R - 3), { r: INK, t: 3.6, g: 0.6, rough: 0.1, tex: (x, y) => { const [u] = loc(x, y); return Math.abs(u - end - 7.5) < 2 ? -2 : 0; } });
      for (const i of [0, 1, 2]) { const u = 24 + i * 13 + Math.sin(t * 0.7 + i) * 2, p = at(Math.min(u, end - 8), -12 + i * 5); m.form([p[0] - 5, p[1] - 5, p[0] + 5, p[1] + 5], (x, y) => { const e = Math.hypot(x - p[0], y - p[1]), r = 4 - i; return e < r ? 20 - (r - e) : -1; }, { r: liq, t: 4.8, g: 1, rough: 0 }); }
      // marks on the glass, worn where fingers hold it
      for (let i = 0; i <= 18; i++) { const u = 20 + i * 9.6, big = i % 5 === 0; if (h2(i, 3, 5) > 0.86) continue; const a = at(u, 20), b = at(u, big ? 4 : 11); m.line([a, b], 0.8, undefined, INK); if (big) m.line([at(u + 1, 20), at(u + 1, 4)], 0.8, undefined, INK); }
      // one long light along the glass
      for (let u = 8; u < L - 4; u += 0.5) { if (u > 120 && u < 132) continue; for (const [v, k] of [[-15, 2.4], [-14, 2.6], [-13, 1.8], [-8, 0.9]]) { const p = at(u, v); m.tone([p[0], p[1], p[0] + 0.5, p[1] + 0.5], () => k * 0.5); } }
      m.form(all, (x, y) => { const [u, v] = loc(x, y); return u > L - 2 && u < L + 9 && Math.abs(v) < 47 ? 30 + Math.min(4, 47 - Math.abs(v)) : -1; }, { r: STEEL, t: 3.4, metal: 0.9, g: 1, rough: 0.1 });
      // two fingers behind the flange
      const f1 = at(L - 22, 40), f2 = at(L - 24, -36); if (!o.hand) { m.form(all, (x, y) => { const [u, v] = loc(x, y); return u >= L + 9 && u < L + 90 && Math.abs(v) < 9 ? 24 - Math.abs(v) * 0.6 : u >= L + 86 && u < L + 96 && Math.abs(v) < 30 ? 28 : -1; }, { r: STEEL, t: 3.1, metal: 0.6, g: 0.5, rough: 0 }); } else finger(m, f2[0] - 2, f2[1] - 8, Math.PI + 0.3, 19, 200, o.glove === false ? FLESH : AQUA, 3.3, o.glove === false); if (o.hand) finger(m, f1[0], f1[1] + 10, Math.PI + 0.12, 20, 220, o.glove === false ? FLESH : AQUA, 3.1, o.glove === false);
      // the drop at the point: it grows, hangs, goes
      const q = s === 'hold' ? dripAt(t, 2.2) : s === 'push' && d > 0.1 ? -1 : -2; if (q >= 0) { const y = q < 1 ? tip[1] + 2 + q * 5 : tip[1] + 7 + (q - 1) ** 2 * 420, r = q < 1 ? 1 + q * 3.6 : 4.2; m.form([tip[0] - 8, y - 12, tip[0] + 8, y + 8], dome(melt(3, circle(tip[0] + 1, y, r), stick(tip[0] + 1, y - r * 1.8, tip[0] + 1, y, 0.7)), 5), { r: liq, t: 4.8, g: 1, rough: 0 }); }
      if (q === -1) for (let i = 0; i < 150; i++) { const e = i / 150 * 0.42; if (e > d - 0.1 || d > 3.2) break; const x = tip[0] + C * 250 * e, y = tip[1] + S * 250 * e + 560 * e * e, w = h2(i, Math.floor(t * 24), 3); if (w > i / 220) { m.dot(x, y, { r: liq, t: 5, g: 1 }); m.dot(x + (w > 0.5 ? 1 : 0), y + 1, { r: liq, t: 4 }); } }
    },
  },

  // a glass over a basin. clean | figure: the door behind us is not empty | writing: breath, and words in it
  mirror: {
    def: { state: 'clean', to: 'figure', at: 2, text: 'BEHIND' }, mark: [226, 124], fps: 12, keys: [0, 2.5, 4.5, 7],
    lit: (t, o) => ({ amb: 0.11, lamps: [{ x: 226, y: -50, z: 70, k: 1.45, r: 210, c: o.key ?? 'lamp' }], rim: [0, -1, 0.1] }),
    back(m) {
      // the room at our back: a wall, a door that lets a light in, the end of a tub
      m.wall({ r: GREEN, t: 3.7, em: 2.4, tex: (x, y) => (wrap(x, 26) < 2 || wrap(y, 26) < 2 ? -0.7 : 0) + (y < 130 ? 0.3 : 0) + 1 * Math.exp(-(((x - 180) / 90) ** 2) - ((y - 60) / 80) ** 2) }); m.form([266, 34, 350, 230], () => 1, { r: INK, t: 2.4, em: 2 }); m.form([280, 46, 338, 230], () => 1, { r: SEPIA, t: 3.4, em: 3, tex: (x, y) => 1.6 * Math.exp(-(((x - 324) / 22) ** 2)) - (y > 196 ? 1.4 : 0) }); m.form([100, 168, 230, 240], dome(box(90, 172, 226, 270, 20), 30), { r: IVORY, t: 2.8, em: 1.4 });
    }, focus: () => 4,
    still(m) {
      const X = 226, hole = oval(X, 118, 118, 104), B = [60, 0, 400, 240];
      // tiles, two gone; the frame, with its gilt rubbed off where hands take it
      const tile = (/** @type {number} */ x, /** @type {number} */ y) => { const a = wrap(x - 8 + (Math.floor(y / 30) & 1 ? 30 : 0), 60), b = wrap(y, 30), i = Math.floor((x - 8 + (Math.floor(y / 30) & 1 ? 30 : 0)) / 60), j = Math.floor(y / 30), gone = (i === 6 && j === 2) || (i === 0 && j === 5); return gone ? 2 : 10 + Math.min(2.2, a, 60 - a, b, 30 - b) * 1.1 + (h2(i, j, 5) - 0.5) * 0.5; };
      m.form([0, 0, W, H], tile, { r: TILE, t: 2.8, g: 0.7, rough: 0.25, tex: (x, y) => { const i = Math.floor((x - 8 + (Math.floor(y / 30) & 1 ? 30 : 0)) / 60), j = Math.floor(y / 30); return (tile(x, y) < 3 ? -1.2 : 0) + (h2(i, j, 7) - 0.5) * 0.9 + (tile(x, y) < 11 ? -1 : 0); } }); crack(m, 430, 150, 2.1, 17, 46); m.stain(64, 250, 40, 34, -0.8, 73);
      const fr = (/** @type {number} */ x, /** @type {number} */ y) => Math.abs(hole(x, y) - 8) - 9; m.cast(B, oval(X, 118, 135, 121), 8, 13, 0.85, 8); m.form(B, dome(fr, 9), { r: BRONZE, t: 3, metal: 0.85, g: 1, rough: 0.15, tex: (x, y) => { const a = Math.atan2(y - 118, x - X); return (Math.abs(wrap(a * 2.55, 1) - 0.5) < 0.03 ? -1.1 : 0) + (noise(x / 9, y / 9, 6) > 0.66 ? -1 : 0); } });
      for (let i = 0; i < N; i++) { const x = i % W, y = (i / W) | 0; if (hole(x + 0.5, y + 0.5) < 0) m.rp[i] = 0; }
      // shelf: a glass with one brush, a comb
      const sh = box(-10, 240, 500, 256, 2); m.cast([0, 238, W, 260], sh, 0, 9, 0.8, 5); m.form([0, 238, W, 258], bevel(sh, 4), { r: IVORY, t: 3.6, g: 0.8, rough: 0.15 });
      const gl = poly([[350, 184], [392, 184], [387, 242], [355, 242]]); m.form([346, 180, 396, 244], (x, y) => { const e = -gl(x, y); return e < 0 ? -1 : 20 + Math.sqrt(Math.max(0, 441 - (x - 371) ** 2)) * 0.6; }, { r: AQUA, t: 2.9, g: 1, rough: 0.1, tex: (x, y) => { const e = -gl(x, y); return (e < 2 ? 1.5 : 0) + (x < 360 && e > 3 ? 1.1 : 0); } }); const br = stick(376, 236, 394, 150, 2.4, 3); m.form([366, 130, 410, 184], dome(br, 3), { r: RED, t: 3.6, g: 0.8, rough: 0.1 }); m.form([386, 130, 408, 156], bevel(turned(box(-9, -12, 3, 12, 1), 397, 144, 0.2), 2), { r: PAPER, t: 3.6, tex: (x, y) => (Math.floor(y) & 1 ? -0.9 : 0) });
    },
    live() {},
    over(c, t, o) {
      const { s, d } = now(o, t), X = 226, hole = oval(X, 118, 118, 104);
      // one step nearer each time the light dips: never seen on its way
      const k = s === 'figure' ? Math.min(3, Math.floor(d / 1.8)) : -1, dip = k >= 0 && d < 5.6 && wrap(d, 1.8) < 0.25; if (k >= 0) { const [x, y, h, sf] = [[309, 70, 150, 2.5], [300, 58, 200, 2.5], [284, 40, 300, 3], [262, 34, 420, 4]][k]; const keep = scratch; keep.set(c.c); shade2(c, x, y, h, sf, 0.94, 0x06080c, 0); for (let i = 0; i < N; i++) { const a = i % W, b = (i / W) | 0; if (hole(a + 0.5, b + 0.5) >= 0) c.c[i] = keep[i]; } }
      const mist = s === 'writing' ? ease(d / 1.6) * 0.62 : 0, word = String(o.text), sz = Math.min(44, 190 / word.length * 1.2), u = sz / 1.5, adv = u * 1.42, x0 = X - (word.length * adv - u * 0.42) / 2, shownN = mist > 0 ? clamp((d - 1.5) / 0.42, 0, word.length) : 0;
      /** @type {Uint8Array} */ const pen = new Uint8Array(N); if (shownN > 0) for (let i = 0; i < Math.ceil(shownN); i++) { const g = STROKES[word[i]]; if (!g) continue; const part = Math.min(1, shownN - i), total = g.length; g.forEach((l, li) => { const q = clamp(part * total - li, 0, 1), n = (l.length - 1) * 26 * q; for (let j = 0; j < n; j++) { const e = Math.min(l.length - 2, Math.floor(j / 26)), f = j / 26 - e, px = x0 + i * adv + mix(l[e][0], l[e + 1][0], f) * u + (noise(j / 17, i * 3 + li, 51) - 0.5) * 6 + Math.sin(i * 2.3) * 1.5, py = 88 + Math.sin(i * 1.7) * 5 + (noise(j / 15, i * 5 + li, 52) - 0.5) * 6 + mix(l[e][1], l[e + 1][1], f) * u; for (let b = -3; b <= 3; b++) for (let a = -3; a <= 3; a++) if (a * a + b * b < 9) pen[clamp(Math.floor(py + b), 0, H - 1) * W + Math.floor(px + a)] = 1; } }); const run = Math.max(0, shownN - i - 1) * 9 * h2(i, 4, 6); for (let b = 0; b < run; b++) { const px = Math.floor(x0 + i * adv + u * (0.2 + 0.6 * h2(i, 5, 6))), py = Math.floor(88 + sz + b - 3); if (py < H) { pen[py * W + px] = 1; pen[py * W + px + 1] = 1; } } }
      for (let y = 14; y < 222; y++) for (let x = 108; x < 345; x++) {
        const e = hole(x + 0.5, y + 0.5); if (e >= 0) continue; if (dip) c.veil(x, y, 0x05070a, 0.6);
        const age = noise(x / 13, y / 13, 9) * 0.7 + noise(x / 4, y / 4, 10) * 0.4 + Math.max(0, 1 + e / 30) * 0.55 - 0.1; if (age > 1.02) c.veil(x, y, 0x120f0d, 0.82); else if (age > 0.93) c.veil(x, y, 0x3a2c20, 0.5);
        if (mist > 0) { const q = mist * clamp(1.25 + e / -40 * -0.25 - Math.hypot((x - X) / 150, (y - 124) / 120) * 0.7 + (noise(x / 24, y / 20, 12) - 0.5) * 0.5 + bayer(x, y) * 0.16, 0, 1); if (!pen[y * W + x]) c.veil(x, y, 0xa9bab8, Math.round(q * 8) / 8); else if (!pen[Math.max(0, y - 1) * W + x]) c.veil(x, y, 0x0a1010, 0.35); }
        const g = x + y * 0.8; if ((g > 214 && g < 226) || (g > 232 && g < 236)) c.veil(x, y, 0xfff0d8, 0.1); if (e > -2) c.veil(x, y, y > 118 ? 0xe8d8b0 : 0x080808, 0.5);
      }
    },
  },
}));
/** a servants' bell on its curl of steel: middle X, size k, how far it swings a @param {Pad} m */
function oneBell(m, /** @type {number} */ X, /** @type {number} */ k, /** @type {number} */ a, /** @type {string} */ name, /** @type {boolean} */ dust) {
  // spring: a coil at the board, then a long steel curl that carries the bell
  const Y = 128 - (1 - k) * 44, bx = X + a * 30 * k, by = Y + Math.abs(a) * 5, top = 46, B = [X - 90, 30, X + 90, 214]; /** @type {number[][]} */ const c = []; for (let i = 0; i <= 22; i++) { const u = i / 22, b = -2.2 + u * 4.6, r = 9 + u * 22; c.push([X - 40 * k * (1 - u) * 0.4 + Math.cos(b) * r * k - 6 + (bx - X) * u, top + u * (by - 40 * k - top) + Math.sin(b) * r * 0.55 * k]); }
  const sp = (/** @type {number} */ x, /** @type {number} */ y) => { let e = 1e9; for (let i = 0; i < 22; i++) { const vx = c[i + 1][0] - c[i][0], vy = c[i + 1][1] - c[i][1], q = clamp(((x - c[i][0]) * vx + (y - c[i][1]) * vy) / (vx * vx + vy * vy), 0, 1); e = Math.min(e, Math.hypot(x - c[i][0] - vx * q, y - c[i][1] - vy * q)); } return e - 2.8 * k; }; const SB = [X - 44, 34, X + 44, 104]; m.cast(SB, sp, 7, 12, 0.6, 3); m.form(SB, dome(sp, 3.4), { r: STEEL, t: dust ? 2.8 : 3.5, metal: 0.8, g: 0.9, rough: 0.1 });
  // bell: shoulder, waist, lip
  const A = a * 0.85, C = Math.cos(-A), S = Math.sin(-A), wid = (/** @type {number} */ v) => (v < -36 || v > 42 ? -1 : v < -24 ? 30 * Math.sqrt(Math.max(0, 1 - ((v + 24) / 12) ** 2)) * 0.8 + 2 : v < 28 ? 26 + ((v + 24) / 52) ** 2 * 15 : v < 36 ? 41 + (v - 28) * 0.8 : 47.4 - (v - 36) * 0.5), loc = (/** @type {number} */ x, /** @type {number} */ y) => { const p0 = (x - bx) / k, q0 = (y - by) / k; return [p0 * C - q0 * S, p0 * S + q0 * C]; }, bf = (/** @type {number} */ x, /** @type {number} */ y) => { const [u, v] = loc(x, y), w = wid(v); return w < 0 ? 9 : Math.abs(u) - w; };
  const cl = circle(bx - a * 46 * k, by + 44 * k, 7.5 * k); m.cast(B, any(bf, cl), 15, 20, 0.85, 7); m.form(B, dome(cl, 8), { r: IRON, t: 3.2, metal: 0.5, g: 0.9, rough: 0.1 });
  m.form(B, (x, y) => { const [u, v] = loc(x, y), w = wid(v); return w < 0 || Math.abs(u) > w ? -1 : Math.sqrt(w * w - u * u) * k + (v > 28 ? 5 : 0); }, { r: BRONZE, t: dust ? 2.5 : 3.3, metal: dust ? 0.5 : 0.95, g: dust ? 0.5 : 1, rough: dust ? 0.4 : 0.1, tex: (x, y) => { const [u, v] = loc(x, y); return (Math.abs(v - 24) < 1 || Math.abs(v + 20) < 0.8 ? -1.5 : 0) + (noise(u / 9 + 9 + X, v / (7 + X % 5) + 9, 5) > 0.66 + (X % 3) * 0.04 ? -1 : 0) + (dust && v < -8 && noise(u / 6, 3, X) > 0.3 ? 0.9 * ramp01(-4, -22, v) : 0) + (v > 38 ? -0.5 : 0); } });
  m.form([bx - 9, by - 46 * k, bx + 9, by - 30 * k], dome(circle(bx, by - 37 * k, 6 * k), 7), { r: BRONZE, t: 3, metal: 0.8, g: 1, rough: 0 });
  const w = name.length * 4 - 1, pl = box(X - w / 2 - 12, 221, X + w / 2 + 12, 241, 2); m.form([X - 60, 219, X + 60, 243], bevel(pl, 2), { r: IVORY, t: dust ? 2.5 : 3.5, g: 0.5, rough: 0.3, tex: (x, y) => (noise(x / 9, y / 7, 6) - 0.5) * 1.3 }); m.print(name, Math.round(X - w / 2), 229, { r: INK, t: 1.6 });
}

/** The states of each kind, the first is the one it has when the script says nothing. */
export const STATES = /** @type {Record<string, string[]>} */ (Object.fromEntries(Object.entries({
  clock: 'run stop back race', pocket_watch: 'run stop back race', rotary_phone: 'still dial ring', key_lock: 'still turn rattle', eye_dark: 'stare dart dark gone open', candle: 'lit gust low out',
  match: 'dark burn out', lantern: 'lit low swing out', warning_lamp: 'on dying off', wall_switch: 'off on fail', door_handle: 'still press rattle slam open', peephole: 'empty figure eye',
  pressure_gauge: 'steady rise burst drop', oscilloscope: 'beat flat sine spike', cctv_screen: 'empty figure lost', valve_wheel: 'still turn spin shake', radio_dial: 'sweep tuned voice dead', tape_reel: 'play slow rewind out stop',
  cup_tremble: 'still tremble', keypad: 'idle enter ok denied', elevator_dial: 'still down up past', water_surface: 'calm ripple rise', rain_window: 'rain figure close', footprints: 'dry walk all', drain: 'drip swirl back',
  hand_glass: 'none slap slide held', hand_rail: 'grip slip empty', tooth: 'held drop lying', bell: 'still ring', syringe: 'hold push empty', mirror: 'clean figure writing',
}).map(([k, s]) => [k, s.split(' ')])));
/**
 * How to ask: { kind, id?, state?, to?, at?, key?, flip?, seed? }. State `state`, and `to` from `at` seconds into the shot on. Put `at` on the word and let it
 * stand still before that. A script that gives no state and no `to` gets the small story in brackets; one that gives only `state` gets that and nothing else.
 * dim: 1 as it is, 0.3 a small lit island in black (the quiet before a hit). key: colour of its light. flip: mirrored (not where there is writing; the tag of key_lock reads right).
 *
 * before a fright: key_lock rattle · rotary_phone ring · candle out · match out · lantern out · wall_switch fail · door_handle press · peephole figure · cctv_screen figure ·
 *   pressure_gauge rise · radio_dial dead · tape_reel slow · cup_tremble tremble · elevator_dial past · water_surface ripple · footprints walk · rain_window figure · hand_rail slip
 * the fright itself: eye_dark open · peephole eye · door_handle slam · hand_glass slap · hand_rail grip (after empty) · mirror figure · water_surface rise · rain_window close · oscilloscope spike · bell ring · drain back · pressure_gauge burst
 * after it: clock stop · oscilloscope flat · cctv_screen lost · hand_glass slide · tooth lying · lantern swing · mirror writing · footprints all
 *
 * clock time '3:07' · pocket_watch time · rotary_phone digit, number 'ROOM 14' · key_lock tag · eye_dark iris pale|amber · wall_switch [off, on at 1.8] hand: true, glove · match hand: true [burn at 0.8]
 * door_handle [press at 2] who: false = nobody behind it, opens: false = it springs back · peephole comes: false = it stays far · pressure_gauge [rise at 1.5] from, value 0..10
 * cctv_screen cam, clock 'hh:mm' · valve_wheel [turn at 1.5] · radio_dial station 0..1 · tape_reel left 0.37..0.84 · cup_tremble [tremble at 1.6] every: s between two steps
 * keypad [enter at 1] code, result ok|denied, hand: true, glove · elevator_dial [down at 1.2] from, floor (-1.6: below B) · water_surface [ripple at 1.5] · footprints [walk at 1] step · drain [swirl at 1.2]
 * hand_glass [slap at 1.4] skin 'flesh' · hand_rail [slip at 2] glove: false, skin 'pale' · tooth [drop at 2] · bell [ring at 1.4] room, every · syringe [push at 2] fluid amber|green|clear|red, hand: true, glove: false · mirror [figure at 2] text: up to 8 capitals
 */
export const CLOSEUPS = Object.fromEntries(Object.entries(SHAPES).map(([name, k]) => [name, kind(k)]));
