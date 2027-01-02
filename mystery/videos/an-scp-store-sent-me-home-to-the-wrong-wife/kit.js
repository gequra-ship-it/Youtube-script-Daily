// @ts-check
// What the places and things of this film are drawn with: flat dots on a picture, the clock of the story, a small type.
import { createArt } from '../../pixelcore/sets/physics.js';
import { Z, hash2, materialId } from '../../pixelcore/engine/pixelcore.js';
import { RAMPS } from '../../pixelcore/sets/palette.js';

export const R = /** @type {any} */ (RAMPS);
export const TAU = Math.PI * 2;
export const clamp = (/** @type {number} */ v, a = 0, b = 1) => (v < a ? a : v > b ? b : v);
export const ease = (/** @type {number} */ u) => { const c = clamp(u); return c * c * (3 - 2 * c); };
export const rnd = (/** @type {number} */ a, b = 1, s = 7) => hash2(a | 0, b | 0, s);

// ---- the clock of the story: seconds of the chapter at paragraph p, share f; the blow of a paragraph is where the voice left the hole for it
/** @type {{ key: string, pt: number[], p0: number, d: number, hits: number[][] }} */ let clock = { key: '-', pt: [], p0: 1, d: 60, hits: [] };
function now() {
  const s = globalThis.location?.search ?? '';
  if (s !== clock.key) {
    const q = new URLSearchParams(s), n = (/** @type {string} */ k) => (q.get(k) ?? '').split(',').filter(Boolean).map(Number);
    clock = { key: s, pt: n('pt'), p0: Number(q.get('p0') ?? 1), d: Number(q.get('duration') ?? 60), hits: (q.get('hits') ?? '').split(',').filter(Boolean).map((v) => v.split(':').map(Number)) };
  }
  return clock;
}
export function secs(/** @type {any} */ p, f = 0) {
  if (typeof p === 'string') return blow(+p.slice(1)) + f;      // 'h8': seconds after the blow of p8
  const c = now(), i = p - c.p0, a = c.pt[i] ?? (i < 0 ? -1e4 : 1e6), b = c.pt[i + 1] ?? c.d;
  return a + (b - a) * f;
}
/** the blow of paragraph p, or its share f when the voice has none there */
export const blow = (/** @type {number} */ p, f = 0) => now().hits.find((h) => h[0] === p)?.[1] ?? secs(p, f);
/** keys: [[p, f, value, 'hit'?], ...] → the value at t, straight from one to the next. over: seconds it takes instead of the whole way @param {any[][]} keys @param {number} t @param {number} [over] */
export function keyed(keys, t, over = 0) {
  if (!Array.isArray(keys)) return keys;
  let v = keys[0][2];
  for (let i = 0; i < keys.length; i++) {
    const at = keys[i][3] === 'hit' ? blow(keys[i][0], keys[i][1]) : secs(keys[i][0], keys[i][1]);
    if (t < at) break;
    const was = i ? keys[i - 1][2] : keys[i][2], d = typeof keys[i][3] === 'number' ? keys[i][3] : keys[i][4] ?? over;
    v = d ? was + (keys[i][2] - was) * ease((t - at) / d) : keys[i][2];
  }
  return v;
}

// ---- a picture in design px: 35.4 to the metre, 0 0 is the floor under its middle, up is minus
export function pen(/** @type {number} */ w, /** @type {number} */ up, k = 1, down = 2) {
  const A = createArt(Math.ceil(w * k) + 2, Math.ceil((up + down) * k) + 2, Math.ceil(w * k / 2) + 1, Math.ceil(up * k) + 1);
  const X = (/** @type {number} */ x) => Math.round(A.ox + x * k), Y = (/** @type {number} */ y) => Math.round(A.oy + y * k);
  const col = (/** @type {any} */ c) => (Array.isArray(c) ? c[0][clamp(c[1], 0, c[0].length - 1)] : c);
  const q = {
    A, k, X, Y,
    glow(/** @type {number} */ e) { A.glow(e); return q; },
    box(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ ww, /** @type {number} */ h, /** @type {any} */ c) { const a = X(x), b = Y(y); A.rect(a, b, Math.max(1, X(x + ww) - a), Math.max(1, Y(y + h) - b), col(c)); return q; },
    poly(/** @type {number[][]} */ P, /** @type {any} */ c) {
      const Q = P.map(([x, y]) => [A.ox + x * k, A.oy + y * k]), y0 = Math.floor(Math.min(...Q.map((p) => p[1]))), y1 = Math.ceil(Math.max(...Q.map((p) => p[1]))), x0 = Math.floor(Math.min(...Q.map((p) => p[0]))), x1 = Math.ceil(Math.max(...Q.map((p) => p[0]))), cc = col(c);
      for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) if (A.within(Q, x + 0.5, y + 0.5)) A.px(x, y, cc);
      return q;
    },
    oval(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ rx, /** @type {number} */ ry, /** @type {any} */ c, only = (/** @type {number} */ _u, /** @type {number} */ _v) => true) {
      const cc = col(c), cx = A.ox + x * k, cy = A.oy + y * k, a = Math.max(0.6, rx * k), b = Math.max(0.6, ry * k);
      for (let j = Math.floor(cy - b); j <= cy + b; j++) for (let i = Math.floor(cx - a); i <= cx + a; i++) { const u = (i + 0.5 - cx) / a, v = (j + 0.5 - cy) / b; if (u * u + v * v <= 1 && only(u, v)) A.px(i, j, cc); }
      return q;
    },
    /** a limb: round at both ends, from one thickness to another */
    limb(/** @type {number} */ x0, /** @type {number} */ y0, /** @type {number} */ x1, /** @type {number} */ y1, /** @type {number} */ w0, /** @type {number} */ w1, /** @type {any} */ c) {
      const ax = A.ox + x0 * k, ay = A.oy + y0 * k, dx = (x1 - x0) * k, dy = (y1 - y0) * k, n = dx * dx + dy * dy || 1, m = Math.max(w0, w1) * k / 2 + 1, cc = col(c);
      for (let j = Math.floor(Math.min(ay, ay + dy) - m); j <= Math.max(ay, ay + dy) + m; j++) for (let i = Math.floor(Math.min(ax, ax + dx) - m); i <= Math.max(ax, ax + dx) + m; i++) {
        const u = clamp(((i + 0.5 - ax) * dx + (j + 0.5 - ay) * dy) / n); if (Math.hypot(i + 0.5 - ax - dx * u, j + 0.5 - ay - dy * u) <= Math.max(0.55, (w0 + (w1 - w0) * u) * k / 2)) A.px(i, j, cc);
      }
      return q;
    },
    text(/** @type {string} */ s, /** @type {number} */ x, /** @type {number} */ y, /** @type {any} */ c, size = 1) { write(A, s, X(x), Y(y), col(c), Math.max(1, Math.round(size * k))); return q; },
  };
  return q;
}
const TYPE = /** @type {Record<string, string>} */ ({ A: '757 55', B: '656 56', C: '744 47', D: '655 56', E: '746 47', F: '746 44', G: '745 57', H: '557 55', I: '722 27', J: '111 57', K: '556 55', L: '444 47', M: '577 55', N: '655 55', O: '755 57', P: '757 44', Q: '755 71', R: '756 55', S: '342 16', T: '722 22', U: '555 57', V: '555 52', W: '557 75', X: '552 55', Y: '552 22', Z: '712 47',
  0: '755 57', 1: '262 27', 2: '717 47', 3: '717 17', 4: '557 11', 5: '746 16', 6: '747 57', 7: '711 11', 8: '757 57', 9: '757 17', ',': '000 24', '.': '000 02', '-': '007 00', ' ': '000 00', ':': '020 20', '?': '717 02' });
/** letters of 3 x 5 dots, s times as large */
export function write(/** @type {any} */ A, /** @type {string} */ text, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ c, s = 1) {
  for (const ch of text) { const g = (TYPE[ch] ?? TYPE['?']).replace(' ', ''); for (let j = 0; j < 5; j++) for (let i = 0; i < 3; i++) if ((+g[j] >> (2 - i)) & 1) A.rect(x + i * s, y + j * s, s, s, c); x += 4 * s; }
  return x;
}
export const wide = (/** @type {string} */ text, s = 1) => text.length * 4 * s - s;

const PLAIN = { mat: -1 };
/** a colour in the dark: n 0 as it is, 1 night */
export const dusk = (/** @type {number} */ c, /** @type {number} */ n) => { const f = (/** @type {number} */ s, /** @type {number} */ to) => Math.round(((c >> s) & 255) * (1 - n) + to * n) << s; return f(16, 10) | f(8, 16) | f(0, 40); };
/** lay a picture down. q: shade, z, clip [x0, y0, x1, y1] world px, lift, dim, dir */
export function lay(/** @type {any} */ r, /** @type {any} */ A, /** @type {number} */ x, /** @type {number} */ y, /** @type {any} */ q = {}) {
  if (PLAIN.mat < 0) PLAIN.mat = materialId({ rim: false, receive: 0.6 });
  const z = q.z ?? Z.ACTOR, X = Math.round(x), Y = Math.round(y), c = q.clip, d = (q.dir ?? 1) < 0;
  r.batch.style({ mat: PLAIN.mat });
  for (const [e, L] of A.runs(null)) {
    const b = r.batch.style({ z: e ? z - 0.0015 : z, occ: 0, emis: Math.round(e * (q.dim ?? 1)) + (e ? 0 : q.lift ?? 0) });
    for (let i = 0; i < L.length; i += 5) {
      let x0 = X + (d ? -L[i] - L[i + 2] : L[i]), y0 = Y + L[i + 1], x1 = x0 + L[i + 2], y1 = y0 + L[i + 3];
      if (c) { x0 = Math.max(x0, c[0]); y0 = Math.max(y0, c[1]); x1 = Math.min(x1, c[2]); y1 = Math.min(y1, c[3]); if (x1 <= x0 || y1 <= y0) continue; }
      b.rect(x0, y0, x1 - x0, y1 - y0, q.shade ? dusk(L[i + 4], q.shade) : L[i + 4]);
    }
  }
  r.batch.style({ mat: 0, emis: 0 });
}
/** a rectangle straight on the picture */
export function bar(/** @type {any} */ r, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {number} */ c, /** @type {number} */ z, emis = 0) {
  if (PLAIN.mat < 0) PLAIN.mat = materialId({ rim: false, receive: 0.6 });
  if (w >= 1 && h >= 1) { r.batch.style({ mat: PLAIN.mat, z, occ: 0, emis }).rect(Math.round(x), Math.round(y), Math.round(w), Math.round(h), c); r.batch.style({ mat: 0, emis: 0 }); }
}
/** @type {Map<string, any>} */ const KEPT = new Map();
/** painted once for each key */
export const once = (/** @type {string} */ key, /** @type {() => any} */ make) => { let a = KEPT.get(key); if (!a) KEPT.set(key, a = make()); return a; };
/** a thing of this film: drawn live in its lane. look(k, state) → picture; or draw it itself. at: where it stands on the picture */
export function thing(/** @type {number[]} */ size, /** @type {(r: any, t: number, o: any, at: { x: number, y: number, k: number, z: number }) => void} */ draw, /** @type {any} */ more = {}) {
  return { size, ramps: (more.ramps ?? ['BRONZE', 'IRON', 'INK', 'GLOW', 'PLASTER', 'CLOTH']).map((/** @type {any} */ n) => (typeof n === 'string' ? R[n] : n)), paint() {}, ...more, ramps2: 0,
    draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ o) { if (o.only) { let on = false; for (let i = 0; i < o.only.length; i += 2) if (t >= secs(o.only[i][0], o.only[i][1]) && t < secs(o.only[i + 1][0], o.only[i + 1][1])) on = true; if (!on) return; } draw(r, t, o, { x: Math.round(o.x * o.lane.p), y: o.y, k: (o.lane.size / 62) * (o.scale ?? 1), z: o.lane.z }); } };
}
