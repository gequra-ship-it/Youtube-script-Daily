// @ts-check
// Pictures composed by hand: who and what the sentence names, large, in the same dots as the film (every dot two by two on the screen, as in a close shot).
// One insert shows what the clock of the story says: show: [[p, f, scene, [accent shares], more]] (join.mjs writes the list from rows with @scene).
import { createPerson, ROLES } from '../../pixelcore/sets/people.js';
import { INSERTS } from '../../pixelcore/sets/inserts.js';
import { addSetLight } from '../../pixelcore/sets/palette.js';
import { CLAW, drawBeast, GULLET, GUM, HIDE, mix, speak, TOOTH, WET, YOUNG } from './beast.js';
import { bar, blow, clamp, ease, once, pen, R, rnd, secs, write } from './kit.js';
import { ARC, CHALK, EVERY, GLARE, INKY, ORANGE, PAIL, SKIN, YEL } from './things.js';

export { TAU } from './kit.js';
export { ARC, bar, blow, CHALK, clamp, CLAW, drawBeast, ease, GLARE, GULLET, GUM, HIDE, INKY, mix, once, ORANGE, PAIL, pen, R, rnd, secs, SKIN, speak, TOOTH, WET, write, YEL, YOUNG };
/** scenes by name: (v) => void. v: see view() @type {Record<string, (v: any) => void>} */
export const SCENES = {};
/** the roles a scene shows, for the palette @type {Record<string, string[]>} */
export const FOLK = {};
export const scene = (/** @type {string} */ name, /** @type {string[]} */ folk, /** @type {(v: any) => void} */ draw) => { if (SCENES[name]) throw new Error(`near: scene "${name}" twice`); SCENES[name] = draw; FOLK[name] = folk; };

/** a batch whose dots are k by k on the screen, from (ox, oy) on; whatever is round becomes dots too */
function coarse(/** @type {any} */ b, /** @type {number} */ k, /** @type {number} */ ox, /** @type {number} */ oy, /** @type {any} */ q = {}) {
  const dye = q.dye, fx = q.flip, top = q.cut ?? 1e9, left = q.left ?? -1e9, right = q.right ?? 1e9, high = q.high ?? -1e9;
  const put = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {number} */ c) => {
    let x0 = Math.round(x), y0 = Math.round(y), x1 = Math.max(x0 + 1, Math.round(x + w)), y1 = Math.max(y0 + 1, Math.round(y + h)); y1 = Math.min(y1, top); y0 = Math.max(y0, high); if (fx !== undefined) { const a = 2 * fx - x1; x1 = 2 * fx - x0; x0 = a; } x0 = Math.max(x0, left); x1 = Math.min(x1, right);
    if (x1 > x0 && y1 > y0) { if (q.turn) { const [cx, cy, s] = q.turn, X0 = s > 0 ? cx - (y1 - cy) : cx + (y0 - cy), Y0 = s > 0 ? cy + (x0 - cx) : cy - (x1 - cx); b.rect(ox + X0 * k, oy + Y0 * k, (y1 - y0) * k, (x1 - x0) * k, dye ? dye(c) : c); } else b.rect(ox + x0 * k, oy + y0 * k, (x1 - x0) * k, (y1 - y0) * k, dye ? dye(c) : c); } };
  const t = /** @type {any} */ ({
    style(/** @type {any} */ s) { b.style(q.emis !== undefined && !s.emis ? { ...s, emis: q.emis } : s); return t; }, rect(x, y, w, h, c) { put(x, y, w, h, c); return t; }, pixel(x, y, c) { put(x, y, 1, 1, c); return t; }, px(x, y, c) { put(x, y, 1, 1, c); return t; },
    rectAt(x, y, w, h, c) { put(x, y, w, h, c); return t; }, facet(x, y, w, h, c) { put(x, y, w, h, c); return t; },
    line(x0, y0, x1, y1, w, c) { const n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0), 1), W = Math.max(1, Math.round(w)); for (let i = 0; i <= n; i++) put(Math.round(x0 + (x1 - x0) * i / n - W / 2 + 0.5), Math.round(y0 + (y1 - y0) * i / n - W / 2 + 0.5), W, W, c); return t; },
    capsule(x0, y0, x1, y1, r0, r1, c) { const n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0), 1); for (let i = 0; i <= n; i++) t.circle(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, r0 + (r1 - r0) * i / n, c); return t; },
    circle(x, y, r, c) { return t.ellipse(x, y, r, r, 0, c); },
    ellipse(x, y, rx, ry, _rot, c) { for (let j = -Math.ceil(ry); j <= ry; j++) { const e = rx * Math.sqrt(Math.max(0, 1 - (j / Math.max(0.5, ry)) ** 2)); put(Math.round(x - e), Math.round(y + j), Math.max(1, Math.round(2 * e)), 1, c); } return t; },
    get count() { return b.count; }, hash: () => 0,
  });
  return t;
}

/** @type {Map<string, any>} */ const FIGS = new Map();
/** @param {any} r @param {number} t @param {any} o @param {any[]} row */
function view(r, t, o, row) {
  const k = 2, W = 480 / k, H = 270 / k, T0 = secs(row[0], row[1]) < -999 ? 0 : row[1] === 'hit' ? blow(row[0]) : secs(row[0], row[1]), v = /** @type {any} */ ({ r, t, o, k, W, H, T0, u: t - T0, q: row[4] ?? {}, row: row[2], sx: 0, sy: 0, w: (row[3] ?? []).map((/** @type {any} */ f) => (typeof f === 'number' ? secs(row[0], f) : f)) });
  /** seconds since the nth word of the row (below 0: not yet) */ v.on = (/** @type {number} */ i = 0) => t - (v.w[i] ?? 1e9);
  /** 0..1 over d seconds from the nth word (or from the start with i < 0) */ v.go = (/** @type {number} */ i, d = 0.5, late = 0) => ease(((i < 0 ? v.u : v.on(i)) - late) / d);
  const X = (/** @type {number} */ x) => o.x + (Math.round(x) + v.sx) * k, Y = (/** @type {number} */ y) => (Math.round(y) + v.sy) * k;
  /** a picture painted once for its key: paint(q) with a pen of w x h dots, 0 0 at its left top, laid with that corner at x y */
  v.art = (/** @type {string} */ key, /** @type {(q: any) => void} */ paint, x = 0, y = 0, z = 0.34, w = W, h = H) => { const A = once(`near:${key}`, () => { const q = pen(w, 0, 1, h); q.A.ox = 0; q.A.oy = 0; q.glow(30); paint(q); return q.A; }), ax = Math.ceil(w / 2) + 1, b = r.batch;
    for (const [e, L] of A.runs(null)) { b.style({ z: e > 120 ? z - 0.001 : z, occ: 0, emis: Math.round(e), mat: 0 }); for (let i = 0; i < L.length; i += 5) b.rect(X(x) + (L[i] + ax) * k, Y(y) + (L[i + 1] + 1) * k, L[i + 2] * k, L[i + 3] * k, L[i + 4]); } b.style({ emis: 0 }); return v; };
  /** dots straight on the picture */
  v.bar = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {any} */ c, z = 0.2, emis = 40) => { if (w > 0 && h > 0) r.batch.style({ z, occ: 0, emis, mat: 0 }).rect(X(x), Y(y), Math.max(1, Math.round(w)) * k, Math.max(1, Math.round(h)) * k, Array.isArray(c) ? c[0][c[1]] : c); return v; };
  v.line = (/** @type {number} */ x0, /** @type {number} */ y0, /** @type {number} */ x1, /** @type {number} */ y1, /** @type {number} */ w, /** @type {any} */ c, z = 0.2, emis = 40) => { const n = Math.ceil(Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0), 1)); for (let i = 0; i <= n; i++) v.bar(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, w, w, c, z, emis); return v; };
  v.light = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ radius, /** @type {number} */ kk, /** @type {any} */ color, more = {}) => { addSetLight(r, { kind: 'fill', x: X(x), y: Y(y), radius: radius * k, k: kk, color, aspect: 1, gi: 0, ...more }, t); return v; };
  /** a person of the film, size dots high, feet at x y: st as in people (pose, gesture, dir, expr, facing, hold). more: big (2: dots twice as large, for a face), z, dye (c) => c, flip, cut (nothing below this row), turn: [cx, cy, 1 | -1] laid on its side */
  v.who = (/** @type {string} */ id, /** @type {string} */ role, /** @type {any} */ st, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ size, /** @type {any} */ more = {}) => {
    size = Math.round(size / (more.big ?? 1)); const key = `${o.id}|${id}|${role}|${size}`; let f = FIGS.get(key); if (!f) FIGS.set(key, f = { P: createPerson({ role, size, seed: more.seed ?? 4, hold: null }), t: -99 });
    const feed = (/** @type {number} */ dt, /** @type {number} */ tt) => { const way = more.way ? more.way(tt) : null; f.P.update(dt, { x: way ?? 0, groundY: 0, dir: 1, walking: false, pose: 'stand', hold: null, t: tt, z: more.z ?? 0.3, ...st }); };
    if (Math.abs(t - f.t) > 0.25 || t < f.t) { f.P.reset(0, 0); for (let i = 14; i > 0; i--) feed(1 / 24, t - i / 24); feed(1 / 24, t); } else if (t > f.t) { const n = Math.max(1, Math.round((t - f.t) * 24)); for (let i = 1; i <= n; i++) feed((t - f.t) / n, f.t + (t - f.t) * i / n); } f.t = t;
    const g = more.big ?? 1, b = coarse(r.batch, k * g, X(0), Y(0), { emis: 26, ...more }), r2 = { batch: b, time: t, camera: { x: 0, y: 0 }, lights: [], fx: null, addLight() {} }; f.P.draw(r2, { ox: Math.round(x / g) - (more.way ? Math.round(more.way(t)) : 0), oy: Math.round(y / g), z: more.z ?? 0.3 }); r.batch.style({ emis: 0, mat: 0 }); return f.P; };
  /** the voice, H dots high at the shoulder; q as drawBeast */
  v.beast = (/** @type {any} */ q, /** @type {any} */ more = {}) => { const b = coarse(r.batch, k, X(0), Y(0), { emis: 30, ...more }); drawBeast({ batch: b, time: t, camera: { x: 0, y: 0 }, fx: null, addLight() {} }, { t, z: 0.3, glow: 0.5, shadow: false, id: `near${o.id}`, ...q }); r.batch.style({ emis: 0, mat: 0 }); return v; };
  v.shake = (/** @type {number} */ a, hz = 23) => { const n = Math.floor(t * hz); v.sx = Math.round((rnd(n, 3) - 0.5) * 2 * a); v.sy = Math.round((rnd(n, 5) - 0.5) * 2 * a); return v; };
  v.frame = Math.floor(t * 12);
  return v;
}
Object.assign(INSERTS, { near: {
  ramps: (/** @type {any} */ o) => [...EVERY.map((n) => (typeof n === 'string' ? R[n] : n)), ...[...new Set((o.show ?? []).flatMap((/** @type {any[]} */ s) => FOLK[s[2]] ?? []))].flatMap((n) => Object.values(/** @type {any} */ (ROLES)[n]?.row?.colors ?? {})).filter((c) => Array.isArray(c))],
  lights: () => [], mark: (/** @type {any} */ o) => [o.x + 240, 135], paint() {},
  draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ o, /** @type {any} */ shot) {
    const T = (/** @type {any[]} */ s) => (s[1] === 'hit' ? blow(s[0]) : secs(s[0], s[1])), from = (shot?.shot?.t0 ?? shot?.t0 ?? t) + 0.12; let row = o.show[0]; for (const s of o.show) if (T(s) <= from + 0.3) row = s;
    const draw = SCENES[row[2]]; if (!draw) throw new Error(`near: no scene "${row[2]}"`); draw(view(r, t, o, row)); r.batch.style({ z: 0.15, occ: 0, emis: 0, mat: 0 }).rect(o.x + 479, 0, 6, 272, 0x0c080c);
  } } });

// ---------------------------------------------------------------------------------------------------------------- grounds, all in dots
/** rock salt: slabs in the steps of a ramp, light from one side. C: a ramp, a..b its steps */
export const rock = (/** @type {any} */ q, /** @type {any} */ C, seed = 1, a = 1, b = 3, lit = 0.5, W = 240, H = 135) => { q.box(0, 0, W, H, C[a]); for (let i = 0; i < 120; i++) { const x = rnd(i, seed) * (W + 20) - 20, y = rnd(i, seed + 1) * (H + 10) - 5, w = 8 + rnd(i, seed + 2) * 34, h = 3 + rnd(i, seed + 3) * 12, near = 1 - Math.min(1, Math.abs(x / W - lit) * 1.9), n = clamp(a + (near * 1.3 + rnd(i, seed + 4) * 0.9) * (b - a) * 0.62, a, b), s = Math.round(n); q.poly([[x, y + 1], [x + w * 0.9, y - h * 0.2], [x + w, y + h * 0.7], [x + w * 0.15, y + h]], C[s]).limb(x + 1, y + 1, x + w * 0.9, y - h * 0.2, 1, 1, C[Math.min(C.length - 1, s + 1)]).limb(x + w * 0.15, y + h, x + w, y + h * 0.7, 1, 1, C[Math.max(0, s - 1)]); } };
export const boards = (/** @type {any} */ q, /** @type {any} */ C, /** @type {number} */ y0, /** @type {number} */ y1, step = 9, a = 2, W = 240) => { q.box(0, y0, W, y1 - y0, C[a]); for (let y = y0, i = 0; y < y1; y += step, i++) { q.box(0, y, W, 1, C[a - 1]).box(0, y + 1, W, 1, C[a + 1]); for (let j = 0; j < 6; j++) q.box(rnd(i, j) * W, y + 3 + rnd(i, j, 3) * (step - 4), 6 + rnd(i, j, 5) * 24, 1, C[rnd(i, j, 9) > 0.5 ? a - 1 : a + 1]); } };
/** dusk at the edges: bands of dots that close in */
export const edges = (/** @type {any} */ q, c = INKY, n = 3, s = 9, W = 240, H = 135) => { for (let i = 0; i < n; i++) for (let y = 0; y < H; y++) { const e = Math.round((i + 1) * s + Math.abs(y - H / 2) * 0.22 + 2 * rnd(y >> 1, i)); if ((y + i) % (i + 1) === 0) q.box(0, y, e, 1, c).box(W - e, y, e, 1, c); } };
/** a mouth from the front, teeth all round: cx cy the middle, s half its width, open 0..1, j shakes the drool */
export function maw(/** @type {any} */ q, /** @type {number} */ cx, /** @type {number} */ cy, /** @type {number} */ s, /** @type {number} */ open, j = 0, hide = true) {
  const ry = s * (0.05 + 0.6 * open), lip = s * 0.12;
  if (hide) { for (const [k, c] of /** @type {number[][]} */ ([[1.5, 0], [1.38, 1], [1.24, 2], [1.13, 3]])) q.oval(cx, cy - s * 0.04, s * k, ry + s * (k - 0.86) * 1.0, HIDE[c]); for (let i = 0; i < 90; i++) { const a = rnd(i, 1) * 6.283, d = 1.08 + rnd(i, 2) * 0.36, x = cx + Math.cos(a) * s * d, y = cy + Math.sin(a) * (ry + s * (d - 0.9)), up = Math.sin(a) < -0.1; q.limb(x, y, x + 3 + rnd(i, 3) * 5, y + (rnd(i, 4) - 0.5) * 3, 2, 1, HIDE[up ? 4 : rnd(i, 5) > 0.5 ? 1 : 2]); if (up && i % 5 === 0) q.box(x + 1, y - 1, 2, 1, WET[0]); } }
  q.oval(cx, cy, s + lip * 0.5, ry + lip, GUM[1]).oval(cx, cy - lip * 0.25, s + lip * 0.3, ry + lip * 0.6, GUM[3]).oval(cx, cy, s, ry + lip * 0.2, GUM[2]).oval(cx, cy, s * 0.93, ry * 0.94, GUM[0]).oval(cx, cy, s * 0.84, ry * 0.84, GULLET[1]).oval(cx, cy + ry * 0.06, s * 0.66, ry * 0.62, GULLET[0]);
  if (open > 0.25) { q.oval(cx, cy + ry * 0.66, s * 0.46, ry * 0.3, GUM[0], (_u, w) => w < 0.7).oval(cx - s * 0.02, cy + ry * 0.62, s * 0.4, ry * 0.22, GUM[1]).oval(cx - s * 0.12, cy + ry * 0.56, s * 0.2, ry * 0.08, GUM[2]); for (let i = 0; i < 5; i++) q.limb(cx - s * 0.5 + i * s * 0.25, cy - ry * 0.3 + Math.abs(i - 2) * ry * 0.12, cx - s * 0.42 + i * s * 0.21, cy + ry * 0.1, 1, 1, GUM[0]); }
  const n = Math.round(s / 4.2) | 1; for (const up of [-1, 1]) for (let i = 0; i < n; i++) { const e = ((i + 0.5 + (up > 0 ? 0.5 : 0)) / n) * 2 - 1; if (Math.abs(e) > 0.97) continue; const x = cx + e * s * 0.95, y = cy + up * ry * Math.sqrt(1 - e * e) * 0.98, L = s * (i % 3 === 1 ? 0.3 : 0.18) * (0.35 + 0.65 * Math.min(1, open * 2)) * (1 - 0.35 * Math.abs(e)) * (up > 0 ? 0.86 : 1), w = s * 0.055 + 0.6, tx = x - e * s * 0.07; q.poly([[x - w, y], [x + w, y], [tx + 0.5, y - up * L]], TOOTH[1]).limb(x - w * 0.4, y, tx, y - up * L * 0.9, 1, 1, TOOTH[2]).limb(x + w * 0.9, y, tx + 0.7, y - up * L * 0.8, 1, 0.6, TOOTH[0]); }
  if (open > 0.3) for (let i = 0; i < 5; i++) { const e = -0.7 + i * 0.34, x = cx + e * s, y0 = cy - ry * Math.sqrt(1 - e * e) * 0.8, L = ry * (0.5 + 0.9 * rnd(i, 8)); q.limb(x, y0, x + (j % 2 ? 1 : 0), y0 + L, 1, 1, i % 2 ? WET[0] : GUM[4]); }
}
/** a wall telephone of the army: box, two bells, crank, handset on its hook or off it. s: dots per cm/2, x y its left top. */
export function armyBox(/** @type {any} */ q, /** @type {number} */ x, /** @type {number} */ y, s = 1, off = false, n = '') { const D = R.TIMBER, B = R.BRONZE, I = R.IRON, bx = (/** @type {number} */ a, /** @type {number} */ b, /** @type {number} */ w, /** @type {number} */ h, /** @type {any} */ c) => q.box(x + a * s, y + b * s, w * s, h * s, c);
  bx(2, 2, 30, 36, D[0]); bx(0, 0, 30, 36, D[2]); bx(1, 1, 28, 34, D[3]); bx(0, 0, 30, 2, D[5]); bx(0, 0, 2, 36, D[4]); bx(28, 2, 2, 34, D[1]); for (let i = 0; i < 9; i++) bx(3 + rnd(i, 1) * 16, 4 + i * 3.4, 4 + rnd(i, 3) * 8, 0.6, D[rnd(i, 4) > 0.5 ? 2 : 4]); for (const [a, b] of [[3, 3], [25, 3], [3, 31], [25, 31]]) { bx(a, b, 2.6, 2.6, B[4]); bx(a + 1, b, 0.8, 2.6, I[0]); }
  q.oval(x + 10 * s, y + 7 * s, 4 * s, 4 * s, B[2]).oval(x + 9.6 * s, y + 6.6 * s, 3.4 * s, 3.4 * s, B[4]).oval(x + 20 * s, y + 7 * s, 4 * s, 4 * s, B[2]).oval(x + 19.6 * s, y + 6.6 * s, 3.4 * s, 3.4 * s, B[4]).oval(x + 8.8 * s, y + 5.6 * s, 1.1 * s, 1.1 * s, B[6] ?? B[5]).oval(x + 18.8 * s, y + 5.6 * s, 1.1 * s, 1.1 * s, B[6] ?? B[5]);
  bx(8, 15, 14, 9, I[1]); for (let i = 0; i < 4; i++) bx(9, 16 + i * 2, 12, 0.9, I[3]); bx(30, 17, 4, 2, I[3]); bx(33, 17, 2, 8, I[4]); bx(33, 24, 5, 3, D[4]); if (n) write(q.A, n, x + 11 * s, y + 27 * s, CHALK[1], Math.max(1, Math.round(s)));
  if (!off) { bx(-7, 4, 7, 3, I[2]); bx(-6, 6, 4, 22, I[1]); bx(-6, 6, 1.4, 22, I[4]); bx(-8, 3, 7, 6, I[2]); bx(-8, 25, 7, 6, I[2]); bx(-8, 3, 7, 1, I[4]); } else bx(-5, 8, 5, 2, I[3]); }
/** a handset between two places (ear and mouth) */
export const handset = (/** @type {any} */ v, /** @type {number} */ x0, /** @type {number} */ y0, /** @type {number} */ x1, /** @type {number} */ y1, z = 0.2, s = 1) => { const I = R.IRON; v.line(x0, y0, x1, y1, 3 * s, I[2], z).line(x0 - 1, y0, x1 - 1, y1, 1, I[5] ?? I[4], z - 0.001).bar(x0 - 2 * s, y0 - 3 * s, 6 * s, 6 * s, I[1], z - 0.001).bar(x0 - 2 * s, y0 - 3 * s, 6 * s, 1, I[4], z - 0.002).bar(x1 - 2 * s, y1 - 2 * s, 6 * s, 6 * s, I[1], z - 0.001).bar(x1 - 2 * s, y1 - 2 * s, 6 * s, 1, I[4], z - 0.002); };
/** a hanging cord that swings */
export const cord = (/** @type {any} */ v, /** @type {number} */ x0, /** @type {number} */ y0, /** @type {number} */ x1, /** @type {number} */ y1, sag = 14, c = R.IRON[1], z = 0.21, w = 1) => { const n = 30; for (let i = 0; i <= n; i++) { const u = i / n; v.bar(x0 + (x1 - x0) * u + Math.sin(u * 20) * 0.8, y0 + (y1 - y0) * u + Math.sin(u * Math.PI) * (sag + Math.sin(v.t * 1.7)), w, w + 1, c, z); } };
