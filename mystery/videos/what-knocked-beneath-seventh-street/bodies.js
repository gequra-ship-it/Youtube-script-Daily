// @ts-check
// People of this film who are part of a thing: who sits in the wall, who climbs, who is seen from far. All of them are bodies of people.js.
import './roles.js';
import { createPerson, drawLadder, roleRamps } from '../../pixelcore/sets/people.js';
import { bar, blow, clamp, keyed, once, lay, pen, R, rnd, secs, thing, wide } from './kit.js';

/** a renderer that draws only inside a box @param {any} r @param {number[]} c */
function within(r, c) {
  const wrap = (/** @type {any} */ b) => { const w = new Proxy({}, { get(_, k) {
    if (k === 'style') return (/** @type {any} */ q) => { b.style(q); return w; };
    if (k === 'rect') return (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ a, /** @type {number} */ h, /** @type {any} */ ...m) => { const x0 = Math.max(x, c[0]), y0 = Math.max(y, c[1]), x1 = Math.min(x + a, c[2]), y1 = Math.min(y + h, c[3]); if (x1 > x0 && y1 > y0) b.rect(x0, y0, x1 - x0, y1 - y0, ...m); return w; };
    const v = b[k]; return typeof v === 'function' ? (/** @type {any[]} */ ...a) => { const q = v.apply(b, a); return q === b ? w : q; } : v;
  } }); return w; };
  const batch = wrap(r.batch);
  return new Proxy({}, { get(_, k) { if (k === 'batch') return batch; const v = r[k]; return typeof v === 'function' ? v.bind(r) : v; } });
}
/** @type {Map<string, { P: any, t: number }>} */ const MADE = new Map();
/** somebody at x, y: the same body again and again under one key; after a jump of the clock it has already stood there a while. Returns the body @param {any} r @param {number} t @param {any} q */
export function figure(r, t, q) {
  const key = `${q.key}|${q.role}|${q.size}`; let m = MADE.get(key);
  if (!m) MADE.set(key, m = { P: createPerson({ role: q.role, size: q.size, seed: q.seed ?? 3, ...(q.silhouette ? { silhouette: q.silhouette } : {}) }), t: -99 });
  const st = { dir: 1, pose: 'stand', walking: false, hands: 'relaxed', hold: null, ...q.st }, feed = (/** @type {number} */ dt, /** @type {number} */ at) => m.P.update(dt, { ...st, x: q.x, groundY: q.y, t: at, z: q.z });
  const d = t - m.t; if (d < 0 || d > 0.3) { m.P.reset(q.x, q.y); for (let i = 20; i >= 0; i--) feed(1 / 24, t - i / 24); } else if (d > 0) feed(d, t);
  m.t = t; if (!q.hidden) m.P.draw(q.clip ? within(r, q.clip) : r, { ox: 0, oy: 0, z: q.z });
  return m.P;
}
/** the last of [[p, f, value], ...] that has begun */
export const last = (/** @type {any} */ keys, /** @type {number} */ t) => { let v = keys[0][2]; for (const q of keys) if (t >= (q[3] === 'hit' ? blow(q[0], q[1]) : secs(q[0], q[1]))) v = q[2]; return v; };
/** is this x near the picture */
const seen = (/** @type {any} */ r, /** @type {number} */ x, w = 70) => { const c = r.camera?.x; return c === undefined || (x > c - w && x < c + 480 + w); };

/** a thing that is somebody. goes, up: keys px · does: [[p, f, state], ...] · there: keys · size: times the height of a man · clip: [left, top, right, bottom] px from x, y */
const bodyOf = (/** @type {string} */ role) => thing([36, 64], (r, t, o, at) => {
  if (!keyed(o.there ?? 1, t)) return; const { k } = at, z = at.z - (o.before ?? 0), g = (/** @type {number} */ s) => keyed(o.goes ?? 0, s) * k, x = at.x + Math.round(g(t)), up = Math.round(keyed(o.up ?? 0, t) * k); if (!seen(r, x, 120)) return;
  const v = g(t) - g(t - 0.08), walking = Math.abs(v) > 0.25, st = { ...(o.does ? last(o.does, t) : {}) }, dir = st.dir ?? (walking ? Math.sign(v) : o.dir ?? 1); if (st.seat) st.seatY = at.y - up - Math.round(st.seat * k);
  const c = o.clip ? [at.x + o.clip[0] * k, at.y + o.clip[1] * k, at.x + o.clip[2] * k, at.y + o.clip[3] * k].map(Math.round) : null;
  const P = figure(r, t, { key: o.id, role, size: Math.round(62 * k * (o.size ?? 1)), seed: o.seed ?? 3, x, y: at.y - up, z, clip: c, silhouette: o.silhouette, st: { ...st, dir, walking, pose: walking && !['climb', 'crouch'].includes(st.pose) ? 'walk' : st.pose ?? 'stand' } });
  if (o.ladder) drawLadder(r, x + (o.off ?? 7) * dir * k, at.y - Math.round(o.ladder * k), at.y + (o.ladder > 200 ? 30 : 0), { size: Math.round(62 * k), z: z + 0.001, ramp: R.IRON });
  if (o.eyes) { const h = P.joint('head'); if (h) for (const e of [-1, 1]) bar(r, h.x + e * 2 * k - 0.5, h.y - k, Math.max(1, k), Math.max(1, k), R.SALT[3], z - 0.01, 120); }
}, { ramps: [...roleRamps(role), 'IRON', 'SALT'], mark: (/** @type {any} */ o, /** @type {any} */ l) => [o.x + (typeof l === 'number' ? keyed(o.goes ?? 0, l) : o.look ?? 0), o.y - (o.mid ?? 44) - (o.look2 ?? 0)] });

const WAX = [0x4a3f38, 0x7a6c5e, 0xa89a86, 0xcdbfa6, 0xe8dec6], STONEC = (/** @type {number} */ i) => [R.PLASTER, i];
const bench = (/** @type {number} */ k, /** @type {boolean} */ wet) => once(`bench${k}${wet}`, () => { const q = pen(40, 30, k); q.box(-15, -17, 30, 17, STONEC(3)).box(-15, -17, 30, 2, STONEC(5)).box(-15, -1, 30, 1, STONEC(1)); if (wet) q.box(-10, -17, 19, 2, [R.AQUA, 5]).box(-7, -16, 2, 15, [R.AQUA, 4]).box(3, -16, 2, 16, [R.AQUA, 4]).box(-2, -16, 1, 9, [R.AQUA, 5]).box(-9, -2, 16, 2, [R.AQUA, 5]).glow(90).box(-4, -17, 7, 1, [R.SALT, 3]); return q.A; });
/** somebody on a seat in the wall, hands on the knees. u: 0 bowed, 1 to us */
function sitting(/** @type {any} */ r, /** @type {number} */ t, /** @type {string} */ id, /** @type {number} */ i, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ k, /** @type {number} */ z, /** @type {boolean} */ up, /** @type {boolean} */ big) {
  const P = figure(r, t, { key: `${id}${i}`, role: 'pale', size: Math.round(56 * k), seed: i * 7 + 2, x, y, z, st: { pose: 'sit', seatY: y - Math.round(17 * k), dir: i % 3 === 1 ? -1 : 1, facing: up ? 'front' : 'quarter', gesture: undefined, idle: 'hang', face: up ? 'blank' : 'shut', lookAt: up ? undefined : [x + (i % 3 === 1 ? -14 : 14) * k, y] } }), h = P.joint('head'); if (!h) return;
  const X = Math.round(h.x), Y = Math.round(h.y), e = Math.max(1, Math.round(k * (big ? 1.5 : 1)));
  if (up) { for (const s of [-1, 1]) { bar(r, X + s * 2.4 * k - e / 2, Y - 1.5 * k, e + 1, e + 1, WAX[0], z - 0.01); bar(r, X + s * 2.4 * k, Y - 1 * k, 1, 1, R.SALT[3], z - 0.011, 150); } bar(r, X - 1, Y + 3.4 * k, Math.max(2, 2 * k), Math.max(1, 1.6 * k), WAX[0], z - 0.01); }
  else if (Math.floor(t * 5 + i * 1.7) % 3 === 0) bar(r, X + (i % 3 === 1 ? -3 : 1) * k, Y + 3.2 * k, Math.max(1, 2 * k), Math.max(1, k), WAX[0], z - 0.01);
}

/** @type {Record<string, any>} */
export const OBJECTS = {
  a_vance: bodyOf('fisherman'), a_foreman: bodyOf('worker'), a_lead: bodyOf('researcher'), a_caver: bodyOf('caver'), a_reyes: bodyOf('soldier'), a_ellis: bodyOf('cable_hand'), a_pale: bodyOf('pale'), a_callum: bodyOf('apprentice'), a_guard: bodyOf('guard'), a_me: bodyOf('archives_shirt'),
  /** those who sit in the wall, every 62 px. wake: [p, f, x of the light, s a seat] before it they are black; up: keys 0 | 1, from: number of the seat that turns first, back: s from one to the next when they turn away again; empty, gone: the wet one */
  seated: thing([60, 64], (r, t, o, at0) => {
    const at = { ...at0, y: at0.y - Math.round(11 * at0.k) }, { k, z } = at, g = 62 * k, up = o.up ? o.up.filter((/** @type {any} */ q) => t >= (q[3] === 'hit' ? blow(q[0], q[1]) : secs(q[0], q[1]))).pop() : null, since = up ? t - (up[3] === 'hit' ? blow(up[0], up[1]) : secs(up[0], up[1])) : 9;
    if (o.wall) { const c = Math.round((r.camera?.x ?? 0) / 40) * 40 - 40, h = Math.round(20 * k); for (let j = -5; j * h < at.y + 60; j++) for (let i = 0; i < 10; i++) { const Y = at.y - j * h; bar(r, c + i * 60 + (j % 2 ? 30 : 0), Y - h + 1, 59, h - 1, R.PLASTER[j < -2 ? 0 : j > 5 ? 1 : 2], z + 0.004); } bar(r, c, at.y - 78 * k, 600, 5 * k, R.PLASTER[4], z + 0.003); bar(r, c, at.y + 1, 600, 3, R.PLASTER[4], z + 0.003); for (let i = -2; i < o.n + 2; i++) bar(r, at.x + i * g - 19 * k, at.y - 68 * k, 38 * k, 69 * k, R.INK[i % 2 ? 1 : 0], z + 0.002); }
    for (let i = 0; i < o.n; i++) {
      const x = Math.round(at.x + i * g); if (!seen(r, x) || i === o.skip) continue; if (o.plate?.[0] === i) { const n = Math.min(5, Math.floor((t - secs(o.plate[2], o.plate[3])) * 3)); bar(r, x - 17 * k, at.y + 4 * k, 34 * k, 10 * k, R.BRONZE[3], z - 0.001, 8); bar(r, x - 17 * k, at.y + 4 * k, 34 * k, 1, R.BRONZE[6], z - 0.0012, 20); if (n > 0) lay(r, once(`pl${k}${n}`, () => { const q = pen(40, 10, k); q.text(o.plate[1].slice(0, n), -wide(o.plate[1], 1) / 2, -5, [R.INK, 0], 1); return q.A; }), x, at.y + 12 * k, { z: z - 0.002 }); } if (o.lamp?.[0] === i) { const u = keyed(o.lamp[1], t); bar(r, x - 4 * k, at.y - 74 * k, 8 * k, 4 * k, R.BRONZE[5], z - 0.002); if (u > 0) { bar(r, x - 3 * k, at.y - 70 * k, 6 * k, 2 * k, R.GLOW[6], z - 0.002, Math.round(230 * u)); r.addLight({ name: `seat_${o.id}`, x, y: at.y - 72 * k, color: 0xffd28a, intensity: 2.6 * u, radius: 130 * k, kind: 'spot', dir: Math.PI / 2, angle: 30, edge: 14, scatter: 0.4, important: true }); } } const wet = i === o.empty && keyed(o.gone ?? 1, t), lit = !o.wake || t > secs(o.wake[0], o.wake[1]) + Math.abs(i - (o.wake[2] ?? 0)) * (o.wake[3] ?? 0.35);
      if (!lit) { const d = i % 3 === 1 ? -1 : 1; bar(r, x - 19 * k, at.y - 66 * k, 38 * k, 68 * k, R.INK[0], z + 0.001); lay(r, once(`dark_one${k}`, () => { const q = pen(40, 60, k), D = [R.INK, 2]; q.oval(1, -49, 5, 6, D).limb(0, -44, -2, -20, 7, 8, D).limb(-2, -20, 11, -19, 4, 4, D).limb(11, -19, 11, -2, 3, 3, D).limb(0, -38, 9, -22, 2.4, 2, D).box(9, -2, 7, 2, D); return q.A; }), x, at.y, { z, dir: d }); continue; }      // (before the light is on him: somebody dark in the dark)
      lay(r, bench(k, Boolean(wet)), x, at.y, { z: z + 0.001 }); if (wet) { const a = (t * 0.8 + i) % 1; bar(r, x - 6 * k, at.y - (2 + 13 * (1 - a * a)) * k, 2, 2, R.SALT[3], z - 0.002, 120); continue; }
      const on = up && up[2] ? since > (o.all ? 0 : Math.abs(i - (o.from ?? 0)) * (o.turn ?? 2 / 24)) : Boolean(up && o.back && o.up.some((/** @type {any} */ q) => q[2] && t >= blow(q[0], q[1])) && since < Math.abs(i - (o.from ?? 0)) * o.back + 0.1); sitting(r, t, o.id, i, x, at.y - Math.round(2 * k), k, z, on, o.n < 3);
    }
  }, { ramps: [WAX, ...roleRamps('pale'), 'PLASTER', 'AQUA', 'SALT', 'INK', 'BRONZE', 'GLOW'], mark: (/** @type {any} */ o) => [o.x + (o.look ?? 0) * 46, o.y - 34], lights: (/** @type {any} */ o) => (o.warm ? [{ kind: 'fill', x: o.x + (o.warm[0] ?? 0), y: o.y - 40, radius: o.warm[1] ?? 60, k: 0.9, color: 'lamp' }] : []) }),
};

// ---- what somebody carries who walks by himself: it goes where he goes ------------------------------------------------------------------------
const reelArt = (/** @type {number} */ k, /** @type {number} */ f) => once(`drum${k}${f}`, () => { const q = pen(20, 20, k, 10), a = f * Math.PI / 8, S = (/** @type {number} */ i) => [R.SLATE, i]; q.oval(0, 0, 6.4, 6.4, S(1)).oval(0, 0, 5.6, 5.6, S(6)).oval(0, 0, 4.2, 4.2, S(4)).oval(0, 0, 3.2, 3.2, S(6)).oval(0, 0, 1.8, 1.8, [R.INK, 0]); q.box(-5 * Math.cos(a), -5 * Math.sin(a), 1, 1, S(2)); return q.A; });
/** who: id · what: reel | tablet | radar | bar · dir: keys · off: keys (1: not there) · low: keys, px lower when he kneels */
export const EFFECTS = {
  carry: { high: 20, wide: 20, make: (/** @type {any} */ c, /** @type {any} */ o) => ({ reset() {}, update() {}, draw(/** @type {any} */ r, /** @type {number} */ t) {
    const m = c.marks[o.who]; if (keyed(o.off ?? 0, t) || !m || (m.window && (t < m.window[0] || t >= m.window[1]))) return; const x = Math.round(m.at(t).x), v = m.at(t + 0.05).x - m.at(t - 0.05).x, d = Math.abs(v) > 0.3 ? Math.sign(v) : last(o.dir ?? [[0, 0, 1]], t), y = c.ground + Math.round(keyed(o.low ?? 0, t)), z = 0.48, k = o.k ?? 1;
    if (o.what === 'reel') { const bob = Math.abs(v) > 0.3 ? Math.floor(t * 6) % 2 : 0; for (let i = 0; i < 12; i++) bar(r, x + d * (4 - i * 0.55) * k, y - (47 - i * 1.3) * k, 1, 2, R.INK[1], o.z ?? 0.4); lay(r, reelArt(k, 0), x - d * 2 * k, y - 27 * k + bob, { z: o.z ?? 0.39, lift: 16 }); bar(r, x - d * 7 * k, y - 23 * k + bob, 1, 5 * k, R.SLATE[6], o.z ?? 0.39, 20); }
    else if (o.what === 'tablet') { const X = x + d * 11 * k, Y = y - 41 * k; bar(r, X - 5 * k, Y, 10 * k, 2 * k, R.INK[1], 0.39); bar(r, X - 4 * k, Y - 1, 8 * k, 1, R.CRT[R.CRT.length - 1], 0.388, 220); r.addLight({ name: `tab_${o.who}`, x: X, y: Y - 8 * k, color: 0x9fc8e8, intensity: 1.5, radius: 46 * k, kind: 'point', scatter: 0.25, important: true }); }
    else if (o.what === 'bar') { for (let i = -13; i < 18; i++) bar(r, x + d * (9 + i * 0.75) * k, y - (29 + i * 0.5) * k, 2, 2, i > 9 ? R.NAVY[6] : R.IRON[i % 7 ? 4 : 6], 0.37, 10); }
    else if (o.what === 'radar') { const X = x + d * 21 * k, s = Math.round(Math.sin(t * 9) * 0.6); for (let i = 0; i < 14; i++) bar(r, x + d * (8 + i * 0.9) * k, y - (34 - i * 1.9) * k, 2, 2, R.IRON[4], 0.39); bar(r, X - 6 * k, y - (15) * k + s, 13 * k, 11 * k, 0xbe9236, 0.388); bar(r, X - 6 * k, y - 15 * k + s, 13 * k, 2, 0xdeb858, 0.387); bar(r, X - 3 * k, y - 11 * k + s, 7 * k, 4 * k, R.INK[0], 0.387); bar(r, X - 2 * k + Math.floor(t * 8) % 5, y - 10 * k + s, 2, 2, R.CRT[3], 0.386, 230); for (const e of [-4, 4]) bar(r, X + e * k - 1, y - 4 * k, 4, 4, R.INK[1], 0.387); r.addLight({ name: `radar_${o.who}`, x: X + d * 5, y: y - 14 * k, color: 0x5fe08a, intensity: 1.2, radius: 50 * k, kind: 'point', scatter: 0.3, important: true }); }
  }, ramps: [] }), ramps: ['SLATE', 'INK', 'IRON', 'CRT', 'NAVY'].map((n) => R[n]).concat([[0xbe9236, 0xdeb858]]) },
};
void rnd; void clamp;
