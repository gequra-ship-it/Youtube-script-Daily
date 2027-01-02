// @ts-check
// weather — THE AIR AND WHAT IT CARRIES: falling, drifting, burning, rising, shining. All of it hangs in the world and in depth; nothing is glued to the lens.
//
//   WEATHER_EFFECTS[kind].make(ctx, opts) → { reset(), update(dt, t, shot, wind), draw(r, t, shot) }
//     over the whole view   rain drizzle snow blizzard fog dust ash leaves stars aurora lightning    (opts.x, opts.w: only there: a hole in a roof, a doorway)
//     at a place x, y       fire embers smoke steam bubbles sparks puddle · breath (who: id)
//   opts  k 0..2 how much · depth, scale, z, seed, silhouette, haze (physics.js laneOf) · t0 t1
//
// DEPTH   every drop, flake and leaf has a distance of its own: size, pace, parallax and the row of the floor it ends on come from it; houses and people hide
//         what falls behind them. Near ones are few, large and out of focus; far ones a fine dust.
// WIND    one air for all: what has flown longer was pushed longer. The wind of the last seconds is kept tick by tick, so a seek that replays gives the same px.

import { Z, hash1, hash2 } from '../engine/pixelcore.js';
import { PAPER, RED, GLOW, MIST, RAIN, FOLIAGE, SLATE, SET_RAMPS, lightColor } from './palette.js';
import { bayer, clamp, gate, hop, laneOf, plainly, roomOf, smooth, volume, windOf } from './physics.js';

const TAU = Math.PI * 2, mod = (/** @type {number} */ a, /** @type {number} */ n) => ((a % n) + n) % n;
/** ramps of this file, dark to light */
export const AIR = Object.freeze({
  snow: [0x2b3644, 0x48586a, 0x70818f, 0x9fadb6, 0xcfd8da, 0xeff2ee], ash: [0x1e2126, 0x35393f, 0x54585c, 0x7c7e7d, 0xa6a49d], smoke: [0x101318, 0x1b2026, 0x2a3037, 0x3e454c, 0x586067],
  steam: [0x38434c, 0x5a6871, 0x84929a, 0xb3bdc1], dead: [0x23150d, 0x452817, 0x6e4324, 0x976234, 0xbf8a4c], aurora: [0x0b2a2c, 0x10443f, 0x1b6655, 0x35906f, 0x68b98d], wet: [0x141d2a, 0x22303f, 0x34475c, 0x4a6078], star: [0x40506a, 0x7488a4, 0xb4c2cf, 0xf0eee0],
});

/** the wind, and how far it has carried since any tick of the last 10 s @param {any} ctx @param {any} o */
function airOf(ctx, o) {
  const w = windOf(ctx, o), N = 600, D = new Float64Array(N + 1); let sum = 0, n = 0;
  return { w,
    reset() { w.reset(); D.fill(0); sum = 0; n = 0; },
    tick(/** @type {number} */ dt, /** @type {any} */ wind, /** @type {any} */ shot, y = 110) { w.tick(dt, wind); if (!(dt > 0)) return; sum += w.x((o.x ?? shot?.camX ?? 0) + (o.x === undefined ? 240 : 0), y) * dt; D[++n % N] = sum; },
    /** px it went since the beginning */ get sum() { return sum; },
    /** px it carried what left `age` s ago */ since(/** @type {number} */ age) { const k = clamp(Math.round(age * 60), 0, Math.min(n, N - 2)); return sum - D[(n - k + N * 4) % N]; },
  };
}
/**
 * A fall with real depth: n bits, each with a distance of its own from the lens, so each has its own size, pace and row of the floor where it ends.
 * near, far: in lengths of the hero's distance. k: how large a metre is there against the hero's lane (near 2.4, far .25).
 * @param {any} ctx @param {any} o @param {number} n @param {number} seed @param {{ near?: number, far?: number }} [q]
 */
function bitsOf(ctx, o, n, seed, q = {}) {
  const S = roomOf(ctx, { z: o.z }), a = (q.near ?? 0.42) ** 2, b = (q.far ?? 4) ** 2;
  const list = Array.from({ length: n }, (_, i) => { const k = 1 / Math.sqrt(a + hash1(i, seed) * (b - a)), dz = S.lane * (1 / k - 1); return { i, k, dz, z: S.zAt(dz), h: hash1(i, seed + 1), h2: hash1(i, seed + 2), h3: hash1(i, seed + 3) }; }).sort((p, q2) => p.k - q2.k);
  const g = ctx.ground ?? 216, W = ctx.W ?? 480, H = ctx.H ?? 270;
  return { S, list, W, H, /** row of the floor there @param {any} c @param {number} cy */ row: (c, cy) => (S.sp ? S.sp.laneAt(S.lane + c.dz, cy).y : S.hz + (g - S.hz) * c.k) };
}
/** lamps of the place near the view, for what shines only where light falls: how much at a px of the picture that is k large @param {any} S @param {any} shot @param {any} r @param {number} W */
function lampsNear(S, shot, r, W) {
  const cx = shot?.camX ?? r.camera?.x ?? 0, cy = shot?.camY ?? r.camera?.y ?? 0, L = /** @type {any[]} */ ([]);
  for (const l of S.sp?.lampsList ?? []) { if (l.kind === 'sun') continue; const p = S.sp.project(l.x, l.y, l.z, cx, cy); if (p.x < cx - 120 || p.x > cx + W + 120) continue; L.push({ x: p.x, y: p.y, z: l.z, k: S.lane / l.z, r: Math.min(l.r, 7) * 0.62, p: l.k, down: l.kind === 'down', warm: l.rgb[0] > l.rgb[2] * 1.25 }); }
  L.sort((a, b) => b.k * b.p - a.k * a.p); L.length = Math.min(L.length, 14);
  /** share of light there, below 0 when it is warm */
  return (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ dz, /** @type {number} */ k) => { let best = 0, warm = false; for (const l of L) { const u = S.M * (k + l.k) * 0.5, ax = (x - l.x) / u, ay = (y - l.y) / u, az = S.lane + dz - l.z, D = Math.hypot(ax, ay, az * 0.8); if (D >= l.r || (l.down && ay < Math.abs(ax) * 0.55)) continue; const v = (1 - D / l.r) * l.p; if (v > best) { best = v; warm = l.warm; } } return warm ? -best : best; };
}
/** @param {(ctx: any, o: any, A: any) => any} f the air A is stepped for it @param {any} [more] */
const kind = (f, more) => ({ ...more, make(/** @type {any} */ ctx, /** @type {any} */ o = {}) {
  const A = airOf(ctx, o), q = f(ctx, o, A); return plainly({ reset() { A.reset(); q.reset?.(); }, update(/** @type {number} */ dt, /** @type {number} */ t, /** @type {any} */ shot, /** @type {any} */ wind) { A.tick(dt, wind, shot, o.y); q.update?.(dt, t, shot); }, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { if (gate(o, t) > 0) q.draw(r, t, shot); } });
} });

// ---------------------------------------------------------------------------------------------------------------- what falls
/** a slanted streak of whole px, from its foot up @param {any} b @param {number} x @param {number} y @param {number} n @param {number} lean px aside a px of height @param {number} c */
function streak(b, x, y, n, lean, c) { const m = Math.round(lean * n); if (!m) { b.rect(x, y - n, 1, n, c); return; } const s = Math.sign(m), q = Math.abs(m) + 1; for (let i = 0; i < q; i++) { const a = Math.round((i * n) / q), e = Math.round(((i + 1) * n) / q); if (e > a) b.rect(x - s * i, y - e, 1, e - a, c); } }
/** a drop that ends: dot, crown, then a ring that opens and breaks; g: seconds since, m: how large a metre is there */
function splash(/** @type {any} */ b, /** @type {number} */ xl, /** @type {number} */ y, /** @type {number} */ m, /** @type {number} */ g, /** @type {any} */ C, /** @type {number} */ i) {
  if (m < 0.45) { if (g < 0.07) b.rect(xl, y - 1, 1, 1, C[1]); return; }
  if (g < 0.045) b.rect(xl, y - Math.round(2 * m), 1, Math.round(2 * m), C[1]); else if (g < 0.105) { const w = Math.max(1, Math.round(2 * m)); b.rect(xl - w, y - Math.round(2.4 * m), 1, 1, C[2]).rect(xl + w, y - Math.round(1.8 * m), 1, 1, C[1]).rect(xl - w + 1, y - 1, w * 2 - 1, 1, C[1]); if (m > 1.3) b.rect(xl + (i % 2 ? 1 : -1), y - Math.round(4 * m), 1, 1, C[1]); }
  else if (g < 0.26) { const w = Math.round((1.5 + 20 * (g - 0.1)) * m), d = w > 3 ? 1 : 0; b.rect(xl - w, y, Math.max(1, w >> 1), 1, C[0]).rect(xl + w - Math.max(1, w >> 1) + 1, y, Math.max(1, w >> 1), 1, C[0]); if (d) b.rect(xl - (w >> 1), y + 1, w, 1, C[g < 0.18 ? 1 : 0]).rect(xl - (w >> 1), y - 1, w, 1, AIR.wet[1]); }
}
/** Rain: 8.5 m a second, drawn as long as a film frame sees it. It shows where a lamp stands behind it, and every drop ends on the row of its own distance: dot, crown, ring. */
const rain = (/** @type {number} */ k0) => kind((ctx, o, A) => {
  const k = (o.k ?? 1) * k0, s = o.seed ?? 1, B = bitsOf(ctx, o, Math.round(980 * k), s, { far: 3.2 }), V = 8.5 * B.S.M, F = bitsOf(ctx, o, Math.round(190 * k), s + 70, { near: 0.5, far: 1.9 }), WARM = [0x57442c, 0x8a6a40, 0xb8925a], roof = o.x !== undefined, W2 = B.W + 120;
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const cx = Math.round(shot?.camX ?? r.camera?.x ?? 0), cy = Math.round(shot?.camY ?? r.camera?.y ?? 0), lean = clamp(A.w.x(cx + 200, 100) / 130, -0.55, 0.55), light = lampsNear(B.S, shot, r, B.W);
    for (const c of B.list) {
      const row = o.y1 ?? B.row(c, cy), v = V * c.k * (0.92 + 0.16 * c.h), len = clamp(Math.round(v / 36), 2, 24), drop = Math.max(40, row - cy + 24), rest = 0.26 + 0.25 * c.h2, T = drop / v + rest, u = t / T + c.h * 7, n = Math.floor(u), a = (u - n) * T, xl = Math.round(mod(hash2(c.i, n, s + 5) * W2 - cx * c.k, W2)) - 60 + cx; if (roof && (xl < o.x || xl >= o.x + (o.w ?? 60))) continue;
      if (a < drop / v) { const y = Math.round(cy - 24 + v * a), e = Math.min(y, Math.round(row)), x = Math.round(xl - lean * (row - y)); if (e < cy) continue;
        const q = light(x, e - len / 2, c.dz, c.k), f = Math.abs(q), b = r.batch.style({ z: c.z, occ: 0, emis: f > 0.25 ? 36 : 16 }), lit = f > 0.42 ? 2 : f > 0.1 ? 1 : 0; if (lit) { streak(b, x, e, len, lean, q < 0 ? WARM[lit] : RAIN[lit]); continue; }
        // (near ones are out of focus: long and thin air, every other dot; far ones are dim)
        if (c.k > 1.55) { const m = Math.round(lean * len); for (let i = 0; i < len; i += 1) if (i % 4 !== 3) b.rect(x - Math.round((m * i) / len), e - i, 1, 1, i < 3 || i > len - 4 ? AIR.wet[1] : AIR.wet[2]); } else streak(b, x, e, len, lean, c.k < 0.42 ? AIR.wet[1 + (c.i & 1)] : c.k < 0.8 ? AIR.wet[2 + (c.i % 3 === 0 ? 1 : 0)] : AIR.wet[3]);
        continue; }
      if (o.splash === false) continue; const g = a - drop / v, y = Math.round(row), f = Math.abs(light(xl, y - 3, c.dz, c.k)), C = f > 0.2 ? RAIN : [AIR.wet[3], RAIN[0], RAIN[1]], b = r.batch.style({ z: c.z - 0.003, occ: 0, emis: f > 0.3 ? 30 : 16 }), m = c.k;
      splash(b, xl, y, m, g, C, c.i);
    }
    // the floor is hit far more often than single drops are seen: spots of its own, each on its row
    if (o.splash !== false) for (const c of F.list) { const T = 0.5 + 0.7 * c.h, u = t / T + c.h2 * 9, n = Math.floor(u), g = (u - n) * T; if (g > 0.26) continue; const row = Math.round(o.y1 ?? F.row(c, cy)), x = Math.round(mod(hash2(c.i, n, s + 9) * W2 - cx * c.k, W2)) - 60 + cx; if (roof && (x < o.x || x >= o.x + (o.w ?? 60))) continue; const f = Math.abs(light(x, row - 3, c.dz, c.k)); splash(r.batch.style({ z: c.z - 0.003, occ: 0, emis: f > 0.2 ? 30 : 16 }), x, row, c.k, g, f > 0.2 ? RAIN : [AIR.wet[3], RAIN[0], RAIN[1]], c.i); }
    if (k > 0.8 && o.mist !== false && !roof && r.fx) { const g = B.S.ground; for (let i = 0; i < 3; i++) { const dz = B.S.lane * [0.5, 1.4, 2.6][i], p = B.S.at(cx + 240 + Math.round(mod(i * 190 + A.sum * 0.8, 480)) - 240, g - 6, dz, shot, r); r.fx.style({ blend: 'alpha', lit: true, gain: 1, z: p.z, on: null, air: true }); r.fx.veil(Math.round(p.x), Math.round(p.y), 220, Math.round(16 * p.k + 5), AIR.steam[0], 0.4 * Math.min(1, k), Math.round(t * 16) + i * 70, i * 30); } }
  } };
}, { ramps: [RAIN, [0x57442c, 0x8a6a40, 0xb8925a], [0x22303f, 0x34475c, 0x4a6078]] });
/** Snow: near flakes large, soft and quick across the lens, far ones a dust of dots; each ends on the ground of its own distance. */
const snow = kind((ctx, o, A) => {
  const k = o.k ?? 1, s = o.seed ?? 1, R = o.ramp ?? AIR.snow, B = bitsOf(ctx, o, Math.round(900 * k), s, { near: 0.36, far: 3.6 }), M = B.S.M, W2 = B.W + 160, roof = o.x !== undefined;
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const cx = Math.round(shot?.camX ?? r.camera?.x ?? 0), cy = Math.round(shot?.camY ?? r.camera?.y ?? 0);
    for (const c of B.list) {
      const row = o.y1 ?? B.row(c, cy), v = (0.75 + 0.6 * c.h) * M * c.k, drop = Math.max(40, row - cy + 14), T = drop / v, u = t / T + c.h2 * 9, n = Math.floor(u), a = (u - n) * T, y = Math.round(cy - 14 + v * a), q = 0.7 + 0.9 * c.h3, sw = (Math.sin(t * q + c.i) * 0.11 + Math.sin(t * q * 2.3 + c.i * 2) * 0.04) * M * c.k, X = Math.round(mod(hash2(c.i, n, s + 5) * W2 - cx * c.k + A.since(Math.min(a, 9.5)) * 1.5 * c.k, W2) + sw) - 80 + cx;
      if (roof && (X < o.x || X >= o.x + (o.w ?? 60))) continue; const b = r.batch.style({ z: c.z, occ: 0, emis: c.k > 0.8 ? 10 : 24 });
      if (c.k < 0.5) b.rect(X, y, 1, 1, R[c.h > 0.5 ? 2 : 1]); else if (c.k < 0.8) b.rect(X, y, 1, 1, R[3 + (c.i & 1)]); else if (c.k < 1.5) { b.rect(X, y, 2, 1, R[c.i % 4 ? 3 : 4]); if (c.i % 3) b.rect(X + (c.i & 1), y + 1, 1, 1, R[2]); }
      else { const m = c.k > 2.1 ? 2 : 1; b.rect(X, y - m, 1 + m, 1 + m * 2, R[2]).rect(X - m, y, 1 + m * 3, 1 + (m > 1 ? 1 : 0), R[2]).rect(X, y, 1 + m, 1, R[3]); }
    }
  } };
}, { ramps: [] });
/** A blizzard: twelve metres a second sideways in gusts, so flakes are strokes; white squalls shut the distance and open it again; snow snakes over the ground. blow < 0: to the left */
const blizzard = kind((ctx, o, A) => {
  const k = o.k ?? 1, s = o.seed ?? 1, R = o.ramp ?? AIR.snow, B = bitsOf(ctx, o, Math.round(1500 * k), s, { near: 0.36, far: 3.4 }), M = B.S.M, W2 = B.W + 200, way = (o.blow ?? -1) < 0 ? -1 : 1, V = 9.5 * M;
  const gust = (/** @type {number} */ t) => 0.5 + 0.3 * Math.sin(t * 0.83 + s) + 0.2 * Math.sin(t * 1.9 + s * 2), gone = (/** @type {number} */ t) => t * 0.95 - (0.3 * 0.55 / 0.83) * Math.cos(t * 0.83 + s) - (0.2 * 0.55 / 1.9) * Math.cos(t * 1.9 + s * 2);   // (…its integral: what a flake has gone by)
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const cx = Math.round(shot?.camX ?? r.camera?.x ?? 0), cy = Math.round(shot?.camY ?? r.camera?.y ?? 0), g = gust(t), now = 0.68 + 0.55 * g, went = gone(t);
    for (const c of B.list) {
      const row = B.row(c, cy), fall = Math.max(40, row - cy + 14), pace = 0.75 + 0.5 * c.h, v = V * c.k * pace, y0 = mod(c.h2 * fall + (1.7 + 1.1 * c.h3) * M * c.k * t, fall), y = Math.round(cy - 14 + y0 + Math.sin(t * 2.6 + c.i) * 3 * c.k), x = Math.round(mod(hash1(c.i, s + 5) * W2 + way * v * went + A.sum * c.k - cx * c.k, W2)) - 100 + cx, n = clamp(Math.round((v * now) / 62), 1, 18), sl = Math.max(0, Math.round(n * 0.16)); if (y > row) continue;
      const b = r.batch.style({ z: c.z, occ: 0, emis: c.k > 1.6 ? 10 : 24 }), q = c.k < 0.45 ? R[1 + (c.i & 1)] : c.k < 0.9 ? R[2 + (c.i & 1)] : c.k < 1.5 ? R[3] : R[2], h = c.k > 1.9 ? 2 : 1; if (sl) b.rect(x, y, n >> 1, h, q).rect(x + (n >> 1), y - way * -1 * 1, n - (n >> 1), h, q); else b.rect(x, y, n, h, q);
    }
    if (!r.fx) return; const white = R[3];
    for (let i = 0; i < 21; i++) { const d = i % 3, dz = B.S.lane * [-0.25, 0.9, 2.3][d], e = hash1(i, s + 30), p = B.S.at(cx + 240, B.S.ground - (d ? 20 + 210 * hash1(i, s + 33) : 15 + 40 * e), dz, shot, r), W3 = B.W + 560, x = cx - 280 + Math.round(mod(e * W3 + way * went * V * p.k * 0.55 - cx * p.k, W3)), sq = clamp((gust(t - e * 2 - d * 0.7) - 0.16) * 1.6, 0, 1); r.fx.style({ blend: 'alpha', lit: true, gain: 1, z: p.z, on: null, air: true }); r.fx.veil(x, Math.round(p.y), 200 + Math.round(90 * e), Math.round(34 + 52 * hash1(i, s + 31)), white, clamp((d ? 0.8 : 0.26) * k * sq, 0, 0.95), Math.round(-way * went * V * p.k * 0.55) + i * 90, i * 37); }
    // snakes of snow: long low strokes that follow the swell of the ground, each on its row
    for (let i = 0; i < 90 * k; i++) { const u = hash1(i, s + 50), far = 0.55 + 3 * u * u, K = 1 / far, dz = B.S.lane * (far - 1), row = Math.round(B.row({ k: K, dz }, cy)), x = Math.round(mod(hash1(i, s + 51) * W2 + way * V * 0.72 * K * went * (0.8 + 0.4 * hash1(i, s + 53)) - cx * K, W2)) - 100 + cx, on = Math.sin(t * 1.1 + i * 0.7) + g * 1.2, n = Math.round((7 + 15 * hash1(i, s + 52)) * K * now); if (on < 0.35) continue; const b = r.batch.style({ z: B.S.zAt(dz) - 0.003, occ: 0, emis: 16 }), y = row - 1 - Math.round(1.5 * K * (1 + Math.sin(x * 0.045 + i))); b.rect(x, y, n, 1, R[3]).rect(x + (way < 0 ? n >> 1 : -(n >> 1)), y + 1, n, 1, R[2]); }
  } };
}, { ramps: [] });
/** Leaves that tumble and glide; the ones on the ground lie until a gust takes them a few steps further. */
const leaves = kind((ctx, o, A) => {
  const k = o.k ?? 1, s = o.seed ?? 1, R = o.ramp ?? AIR.dead, B = bitsOf(ctx, o, Math.round(110 * k), s, { near: 0.4, far: 2.6 }), M = B.S.M, W2 = B.W + 160, G = bitsOf(ctx, o, Math.round(150 * k), s + 60, { near: 0.45, far: 2.6 });
  // a leaf seen flat is a pointed blade with a stalk, on edge a stroke; it is never the same twice in a row
  const leaf = (/** @type {any} */ b, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ m, /** @type {number} */ turn, /** @type {number} */ c, /** @type {boolean} */ flip) => { const n = Math.max(1, Math.round(m)), f = Math.abs(turn), q = flip ? -1 : 1, up = R[Math.min(R.length - 1, c + 1)], low = R[Math.max(0, c - 1)]; if (n === 1) { b.rect(x, y, 1, 1, R[c]); return; } if (n < 4) { if (f < 0.35) b.rect(x, y - n + 1, 1, n, R[c]); else b.rect(x, y, 2, 1, up).rect(x + q, y + 1, 1, 1, R[c]); return; } const w = Math.max(1, Math.round(n * f * 0.5)); for (let i = 0; i < n; i++) { const h = Math.max(1, Math.round(w * Math.sin(((i + 0.7) / (n + 0.4)) * Math.PI))); b.rect(x + q * i, y - Math.round(i * (1 - f) * 0.9) - (h >> 1), 1, h, i % 3 === 1 ? up : R[c]); } b.rect(x - q, y + 1, 1, 1, low); };
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const cx = Math.round(shot?.camX ?? r.camera?.x ?? 0), cy = Math.round(shot?.camY ?? r.camera?.y ?? 0);
    for (const c of B.list) { const row = B.row(c, cy), v = (0.7 + 0.5 * c.h) * M * c.k, drop = Math.max(40, row - cy + 14), T = drop / v, u = t / T + c.h2 * 9, n = Math.floor(u), a = (u - n) * T, q = 1.9 + 1.4 * c.h3, ph = t * q + c.i * 2.1, X = Math.round(mod(hash2(c.i, n, s + 5) * W2 - cx * c.k + A.since(Math.min(a, 9.5)) * 2 * c.k + 0.34 * M * c.k * Math.sin(ph), W2)) - 80 + cx, Y = Math.round(cy - 14 + v * a + 0.12 * M * c.k * Math.cos(2 * ph)); leaf(r.batch.style({ z: c.z, occ: 0, emis: B.S.gleam(0, 0, c.dz) }), X, Math.min(Y, Math.round(row) - 1), 4.2 * c.k, Math.sin(ph * 1.7 + c.i), 1 + (c.i % 3), c.h > 0.5); }
    // (what lies goes only while the wind is over a step: the same wind, cut off below)
    const now = Math.abs(A.w.x(cx + 240, 200)), up = smooth((now - 14) / 16);
    for (const c of G.list) { const row = Math.round(G.row(c, cy)), lag = A.since(9.5 * c.h), go = Math.round(A.sum * 0.7 + lag * 0.2), x = Math.round(mod(c.h2 * W2 * 1 + go * c.k * (c.h3 > 0.45 ? 1 : 0) - cx * c.k, W2)) - 80 + cx, j = c.h3 > 0.45 ? up * Math.abs(Math.sin(t * (5 + 4 * c.h) + c.i)) : 0; leaf(r.batch.style({ z: c.z - 0.002, occ: 0, emis: 0 }), x, row - 1 - Math.round(j * 5 * c.k), 3.6 * c.k, j > 0.2 ? Math.sin(t * 9 + c.i) : 0.8, c.i % 3, c.h > 0.5); }
  } };
}, { ramps: [] });
/** What hangs in the air of a place. It is seen where light falls through it, and hardly anywhere else. */
const floating = (/** @type {any} */ q) => kind((ctx, o, A) => {
  const k = o.k ?? 1, s = o.seed ?? 1, R = o.ramp ?? q.ramp, B = bitsOf(ctx, o, Math.round(q.n * k), s, { near: 0.38, far: q.far }), M = B.S.M, W2 = B.W + 120, H2 = B.H + 20;
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const cx = Math.round(shot?.camX ?? r.camera?.x ?? 0), cy = Math.round(shot?.camY ?? r.camera?.y ?? 0), light = q.lit ? lampsNear(B.S, shot, r, B.W) : null;
    for (const c of B.list) { const x = Math.round(mod(c.h * W2 - cx * c.k + A.sum * q.push * c.k + 0.16 * M * c.k * Math.sin(t * (0.2 + 0.3 * c.h3) + c.i * 1.9), W2)) - 60 + cx, y = Math.round(mod(c.h2 * H2 - cy * c.k + t * q.v * M * c.k + 0.1 * M * c.k * Math.sin(t * (0.17 + 0.25 * c.h) + c.i), H2)) - 10 + cy, row = B.row(c, cy); if (y > row || (o.x !== undefined && (x < o.x || x >= o.x + (o.w ?? 60)))) continue;
      const f = light ? Math.abs(light(x, y, c.dz, c.k)) : 0.5, tw = Math.sin(t * (0.5 + 0.5 * c.h3) + c.i * 2.7), b0 = f * 1.5 + tw * 0.35; if (light && b0 < 0.34) continue; const m = c.k > 1.9 && q.big ? 2 : 1, j = clamp((light ? Math.round(b0 * 1.7) : 1 + (c.i & 1)) + (c.k > 1.7 ? -1 : 0), 0, R.length - 1); r.batch.style({ z: c.z, occ: 0, emis: light ? 14 + Math.round(18 * Math.min(1, f)) : q.emis }).rect(x, y, m, c.k > 1.3 && q.big && c.i % 2 ? 2 : m, R[j]); }
  } };
}, { ramps: [q.ramp] });

// ---------------------------------------------------------------------------------------------------------------- water on the floor, breath in the cold
/** an open ring on the floor, in the perspective of its place: dots on a circle, broken where the water is uneven @param {any} r @param {any} S @param {any} shot @param {number} x @param {number} dz @param {number} R px on the hero's lane @param {number} mx middle of the water @param {number} mw half its width @param {number} c @param {number} seed @param {number} gap */
function ringOn(r, S, shot, x, dz, R, mx, mw, c, seed, gap) {
  const n = Math.max(8, Math.ceil(R * 5)); let px = 1e9, py = 1e9; for (let i = 0; i < n; i++) { const a = (i / n) * TAU; if (((x + Math.cos(a) * R - mx) / mw) ** 2 + ((dz + (Math.sin(a) * R) / S.M) / (mw / S.M)) ** 2 > 1) continue; const e = S.at(x + Math.cos(a) * R, S.ground, dz + (Math.sin(a) * R) / S.M, shot, r), X = Math.round(e.x), Y = Math.round(e.y); if ((X === px && Y === py) || (gap > 0.12 && Math.sin((i / n) * TAU * 2 + seed * 1.7) + 0.5 * Math.sin((i / n) * TAU * 5 + seed) < gap * 3.2 - 1.3)) continue; px = X; py = Y; r.batch.style({ z: e.z - 0.003, occ: 0, emis: 12 }).rect(X, Y, 1, 1, c); }
}
/**
 * A puddle that is dripped into. x: middle, w: metres across, y0: the row the drops come from (default the ceiling), every: seconds between drops,
 * steps: [s, …] chapter seconds at which a foot comes down in it. water: false draws the rings alone (the floor there is wet already)
 */
const puddle = kind((ctx, o) => {
  const S = roomOf(ctx, o), s = o.seed ?? 3, x = o.x ?? 240, w = (o.w ?? 1.5) * S.M, every = o.every ?? 2.3, y0 = o.y0 ?? S.ground - 3.1 * S.M, R = o.ramp ?? RAIN, W = [0x070b10, 0x0f1b27, 0x2a3f52], h = S.ground - y0, tf = Math.sqrt((2 * h) / S.g), edge = (/** @type {number} */ v, /** @type {number} */ q) => 0.8 + 0.12 * Math.sin(v * 2.1 + s + q * 2) + 0.1 * Math.sin(v * 4.7 + s * 2 + q) + 0.05 * Math.sin(v * 9 + q * 3);
  const spots = [[0.05, 0], [-0.28, 0.12], [0.3, -0.1]];
  return { cues: [], draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    if (o.water !== false) { const top = S.at(x, S.ground, w / S.M / 2.2, shot, r), low = S.at(x, S.ground, -w / S.M / 2.2, shot, r), a = Math.round(top.y), b = Math.round(low.y), mid = S.at(x, S.ground, 0, shot, r);
      for (let Y = a; Y <= b; Y++) { const v = b === a ? 0 : ((Y - a) / (b - a)) * 2 - 1, half = Math.sqrt(Math.max(0, 1 - v * v)), L = Math.round(mid.x - (w / 2) * mid.k * half * edge(v, 1)), R1 = Math.round(mid.x + (w / 2) * mid.k * half * edge(v, 2)); if (R1 - L < 2) continue; const zr = S.zAt((-v * w) / S.M / 2.2) - 0.002, q = r.batch; if (!r.fx) continue; // (a film over the floor: its tiles and lamps still show through)
        r.fx.style({ blend: 'alpha', lit: false, gain: 1, z: zr, on: null, air: false }); r.fx.rect(L, Y, R1 - L, 1, W[v < -0.45 ? 2 : 1], v < -0.45 ? 0.55 : 0.66); r.fx.rect(L, Y, 2, 1, AIR.wet[3], 0.5); r.fx.rect(R1 - 2, Y, 2, 1, W[0], 0.6);
        const g = Math.round(hash2(Y, s, 3) * (R1 - L) * 0.7); if (hash2(Y, s, 4) > 0.66) q.style({ z: S.zAt((-v * w) / S.M / 2.2) - 0.0015, occ: 0, emis: 22 }).rect(L + 2 + g + Math.round(Math.sin(t * 1.1 + Y)), Y, Math.max(2, Math.round((R1 - L) * 0.16 * hash2(Y, s, 5))), 1, AIR.wet[3]); } }
    const hit = (/** @type {number} */ age, /** @type {number} */ X, /** @type {number} */ dz, /** @type {number} */ big, /** @type {number} */ n) => { if (age < 0 || age > 2.2) return; const p = S.at(X, S.ground, dz, shot, r), px = Math.round(p.x), py = Math.round(p.y), b = r.batch.style({ z: p.z - 0.005, occ: 0, emis: 30 });
      // crown, then the stalk with its bead that stands up out of the hole and sinks
      if (age < 0.05) b.rect(px - 1, py - 2, 3, 2, R[2]); else if (age < 0.13) { const q = Math.round((1 + 26 * (age - 0.05)) * big * p.k); b.rect(px - q, py - Math.round(3 * big * p.k), 1, 2, R[2]).rect(px + q, py - Math.round(3 * big * p.k), 1, 2, R[1]).rect(px - q + 1, py - 1, q * 2 - 1, 1, R[1]); } else if (age < 0.34) { const q = Math.round(6 * big * p.k * Math.sin(((age - 0.13) / 0.21) * Math.PI)); b.rect(px, py - q, 1, Math.max(1, q - 2), R[1]).rect(px, py - q - 2, 1, 1, R[3]); }
      for (let i = 0; i < 3; i++) { const a = age - 0.07 - i * 0.19; if (a < 0) continue; const R2 = (2 + 0.36 * S.M * a) * big; if (R2 > w * 0.46 || a > 1.5) continue; ringOn(r, S, shot, X, dz, R2, x, w * 0.4, [AIR.wet[3], RAIN[0], RAIN[1]][clamp(Math.round(2.3 - a * 2.2 - i * 0.6), 0, 2)], n * 7 + i, 0.06 + a * 0.5); } };
    spots.forEach(([u, v], i) => { const E = every * (1 + i * 0.63), c = t / E + hash1(i, s), m = Math.floor(c), a = (c - m) * E, wait = E - tf - 0.01; if (i >= (o.drips ?? 2)) return; const X = x + u * w, dz = v * w / S.M * 0.8, grow = clamp((a - wait + 1.1) / 1.1, 0, 1), e = S.at(X, y0, dz, shot, r), b = r.batch.style({ z: e.z, occ: 0, emis: 24 });
      if (a < wait) { if (grow > 0.2) b.rect(Math.round(e.x), Math.round(e.y), 1, grow > 0.75 ? 3 : grow > 0.5 ? 2 : 1, R[1]); } else { const f = a - wait, p = S.at(X, y0 + 0.5 * S.g * f * f, dz, shot, r), l = Math.max(2, Math.round((S.g * f) / 50)); b.rect(Math.round(p.x), Math.round(p.y) - l, 1, l, R[2]); }
      hit(a, X, dz, 1, m + i * 50); if (a < 2.2 - E) hit(a + E, X, dz, 1, m - 1 + i * 50); });
    for (const q of o.steps ?? []) { hit(t - q, x + (hash1(Math.round(q * 9), s) - 0.5) * w * 0.4, 0, 2, Math.round(q * 9)); }
  } };
}, { high: 10, ramps: [RAIN, AIR.wet, [0x070b10, 0x0f1b27, 0x2a3f52]] });
/**
 * Breath in the cold. who: id of a person (it follows the mouth), or x, y · dir: the side they look to · every: seconds a breath, hard: 1 quiet .. 2 after a fright.
 * Out for a second: a jet that slows, curls upward and thins out.
 */
const breath = kind((ctx, o, A) => {
  const S = roomOf(ctx, o), s = o.seed ?? 3, every = o.every ?? 3.7, hard = o.hard ?? 1, c = o.color ?? AIR.steam[3], who = () => (o.who ? ctx.marks?.[o.who] : null);
  const mouth = (/** @type {number} */ t) => { const m = who(); if (!m) return { x: o.x ?? 240, y: o.y ?? S.ground - 1.58 * S.M, dir: o.dir ?? 1 }; const x = m.at ? m.at(t).x : m.x, b = m.at ? m.at(t + 0.1).x - m.at(t - 0.1).x : 0; return { x, y: m.y + 0.02 * S.M, dir: Math.abs(b) > 0.3 ? Math.sign(b) : o.dir ?? 1 }; };
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    if (!r.fx) return; const n = 9, out = 1.05, life = 1.9;
    for (let g = Math.floor(t / every) - 1; g <= Math.floor(t / every); g++) for (let i = 0; i < n; i++) {
      const born = g * every + 0.3 * hash1(g, s) + (i / n) * out, a = t - born; if (a < 0 || a > life || g < 0) continue; const m = mouth(born), j = Math.sin(((i + 0.5) / n) * Math.PI), q = hash2(i, g, s), go = (1 - Math.exp(-a * 2.5)) * (0.3 + 0.14 * q) * S.M * (0.75 + 0.35 * hard), x = m.x + m.dir * (0.1 * S.M + go) + A.since(a) * 0.35 * a, y = m.y + 0.03 * S.M * (1 - Math.exp(-a * 5)) - (0.05 * a + 0.075 * a * a) * S.M + Math.sin(a * 3 + q * 6) * 1.2, p = S.at(x, y, 0, shot, r), R = (1.3 + 6.4 * (1 - Math.exp(-a * 1.5)) * (0.7 + 0.6 * q)) * p.k * (S.M / 38), al = clamp(0.62 * hard * j * smooth(a * 12) * (1 - a / life) ** 1.4, 0, 0.85); if (al < 0.03) continue;
      r.fx.style({ blend: 'alpha', lit: false, gain: 1, z: S.zAt(0) - 0.006, on: null, air: false }); r.fx.veil(Math.round(p.x), Math.round(p.y), Math.max(2, Math.round(R * 1.15)), Math.max(1, Math.round(R * 0.85)), c, al, i * 13 + Math.round(a * 9), i * 7 + g * 11); }
  } };
}, { high: 70, ramps: [] });

// ---------------------------------------------------------------------------------------------------------------- what hangs
/** five flat courses on each other, each begins and ends somewhere else; x, y: the middle */
function bank(/** @type {any} */ r, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ W, /** @type {number} */ H, /** @type {any} */ c, /** @type {number} */ a, /** @type {number} */ s) {
  let yy = y + (H >> 1); if (a <= 0) return;
  for (let m = 0; m < 5; m++) { const h = Math.max(1, Math.round(H * [0.14, 0.22, 0.28, 0.2, 0.16][m])), e0 = Math.round(W * [0.16, 0.04, 0, 0.1, 0.3][m] * (0.5 + hash1(m, s + 7))), e1 = Math.round(W * [0.12, 0.02, 0, 0.14, 0.34][m] * (0.5 + hash1(m, s + 17))); yy -= h; if (W - e0 - e1 > 6) r.fx.rect(Math.round(x - W / 2) + e0, yy, W - e0 - e1, h, c, a); }
}
/** Banks of mist, each at its depth: the far ones close the view, the near one passes before the feet. Flat bars with stepped ends and one even tone a bank, as in
 * places/nature.js mist(): no dots, no soft rim, so that a close picture shows shapes as well. */
const fog = kind((ctx, o, A) => {
  const k = o.k ?? 1, s = o.seed ?? 1, c = o.color ?? AIR.steam[1], B = [{ par: 0.4, z: Z.WALL - 0.02, y: -46, h: 44, n: 5, v: 0.5, a: 0.85 }, { par: 0.8, z: Z.ACTOR + 0.03, y: -18, h: 26, n: 5, v: 0.8, a: 0.8 }, { par: 1.3, z: 0.26, y: 30, h: 22, n: 4, v: 1.3, a: 0.75 }];
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const g = (o.y ?? ctx.ground ?? 216), cx = Math.round(shot?.camX ?? r.camera?.x ?? 0), W = (ctx.W ?? 480) + 480, soft = gate(o, t, 3);
    B.forEach((L, j) => { r.fx.style({ blend: 'alpha', lit: true, gain: 1, z: L.z, on: null, air: true }); for (let i = 0; i < L.n; i++) { const x = cx - 240 + Math.round(mod((i + 0.6 * hash1(i, s + j)) * (W / L.n) + (A.sum * 0.55 + (o.drift ?? 5) * t) * L.v - cx * L.par, W)), y = g + L.y + Math.round((hash1(i, s + j + 9) - 0.5) * L.h); bank(r, x, y, 260 + Math.round(120 * hash1(i, s + 20)), L.h + Math.round(12 * hash1(i, s + 21)), c, Math.round(clamp(L.a * k * soft * 0.55, 0, 0.6) * 20) / 20, i * 7 + j * 31 + s); } });
  } };
});
const plume = (/** @type {any} */ q) => kind((ctx, o, A) => {
  const L = laneOf(ctx, o), k = L.scale * (o.size ?? 1), s = o.seed ?? 1, x = o.x ?? 240, y = o.y ?? L.ground, n = Math.round(q.n * Math.min(1.6, o.k ?? 1)), c = o.color ?? q.ramp[q.c], rise = o.rise ?? q.rise, every = o.every ?? q.every;
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    r.fx.style({ blend: 'alpha', lit: true, gain: q.gain ?? 1, z: L.z - 0.006, on: null, air: true }); const s0 = t - (o.t0 ?? -60);
    for (let i = 0; i < n; i++) { const a = mod(t + (i / n) * q.life, q.life), born = s0 - a, u = a / q.life; if (born < 0) continue; if (every && (born % every) > every * 0.45) continue; const g = Math.floor(born / q.life * n), h = rise * (1 - Math.exp(-a * q.ease)) / (1 - Math.exp(-q.life * q.ease)), p = L.at(x + (q.side ?? 0) * (o.dir ?? 1) * (1 - Math.exp(-a * 3)) * 26 + A.since(a) * q.push * u + (hash2(i, g, s) - 0.5) * (4 + 16 * u), y - h, shot, r), R = Math.round((q.r0 + (q.r1 - q.r0) * Math.sqrt(u)) * k); r.fx.veil(p.x, p.y, R, Math.round(R * 0.8), c, clamp(q.a * (o.k ?? 1) * smooth(u * 7) * (1 - u) ** 0.8, 0, 1), i * 53 + Math.round(t * 5), i * 31 - Math.round(t * 9)); if (q.top) r.fx.veil(p.x - Math.round(R * 0.3), p.y - Math.round(R * 0.32), Math.round(R * 0.62), Math.round(R * 0.46), q.ramp[q.top], clamp(q.a * 0.8 * (o.k ?? 1) * smooth(u * 7) * (1 - u) ** 1.3, 0, 1), i * 29 - Math.round(t * 6), i * 37 + Math.round(t * 8)); }
  } };
});

// ---------------------------------------------------------------------------------------------------------------- what burns
/** value noise that climbs */
const grain = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ s) => { const i = Math.floor(x), j = Math.floor(y), f = smooth(x - i), g = smooth(y - j); const a = hash2(i, j, s), b = hash2(i + 1, j, s), c = hash2(i, j + 1, s), d = hash2(i + 1, j + 1, s); return (a + (b - a) * f) * (1 - g) + (c + (d - c) * f) * g; };
/** A fire. w, h: its width and height in px · coals: false · light: false */
const fire = kind((ctx, o, A) => {
  const L = laneOf(ctx, o), k = L.scale * (o.size ?? 1), s = o.seed ?? 1, x = o.x ?? 240, y = o.y ?? L.ground, W = Math.max(5, Math.round((o.w ?? 26) * k)), H = Math.max(6, Math.round((o.h ?? 34) * k)), R = o.ramp ?? SET_RAMPS.FLAME, n = R.length - 1, px = W > 40 ? 2 : 1, E = embers.make(ctx, { ...o, n: o.embers ?? 12, w: (o.w ?? 26) * 0.7, t0: undefined, t1: undefined });
  return { reset: () => E.reset(), update: (/** @type {number} */ dt, /** @type {number} */ t, /** @type {any} */ shot) => E.update(dt, t, shot, A.w.now), draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const p = L.at(x, y, shot, r), T = Math.floor(t * 15) / 15, d = L.dye ?? ((/** @type {number} */ c) => c), lean = clamp(A.w.x(x, y) / 50, -1, 1), on = o.t0 === undefined ? 1 : smooth((t - o.t0) / 2.5), low = Math.min(on, o.t1 === undefined ? 1 : smooth((o.t1 - t) / 2)), hh = H * (0.25 + 0.75 * low), v = T * 3.4;
    for (let j = 0; j < hh; j += px) {
      const q = j / hh, half = (W / 2) * (1 - q * q * 0.8), off = Math.round(lean * q * q * H * 0.35 + 1.5 * k * Math.sin(T * 5 + q * 4) * q); let run = -1, from = 0;
      for (let i = -Math.ceil(half); i <= Math.ceil(half) + px; i += px) {
        const e = 1 - (i / (half + 0.01)) ** 2, g1 = grain(i / (W * 0.17) + 9, j / (H * 0.24) + v, s), g2 = grain(i / (W * 0.09) + 3, j / (H * 0.13) + v * 1.7, s + 1), heat = i > half ? 0 : e * 0.86 * (1.02 - q * 0.8) + (g1 * 0.65 + g2 * 0.35 - 0.56) * (0.7 + q * 1.5) - q * 0.1, f = heat * n * 1.02, c = heat <= 0.12 ? -1 : clamp(Math.floor(f) + (f - Math.floor(f) > bayer(i, j) ? 1 : 0), 1, n);
        if (c !== run) { if (run >= 0) r.batch.style({ z: L.z - 0.002, occ: 0, emis: Math.round(34 + (run / n) * 50) }).rect(p.x + from + off, p.y - j - px, i - from, px, d(R[run])); run = c; from = i; }
      }
    }
    if (o.coals !== false) for (let i = -(W >> 1); i < W >> 1; i += 3) { const g = 0.5 + 0.5 * Math.sin(t * (1 + hash1(i, s)) + i); r.batch.style({ z: L.z - 0.003, occ: 0, emis: Math.round(36 + 50 * g) }).rect(p.x + i, p.y - 1 - (hash1(i, s + 1) > 0.5 ? 1 : 0), 3, 2, d(R[1 + (g > 0.5 ? 1 : 0)])); }
    E.draw(r, t, shot);
    if (o.light !== false && !L.dye) { const fl = 0.86 + 0.08 * Math.sin(t * 7.3 + s) + 0.06 * Math.sin(t * 12.7 + s * 2); r.addLight({ name: o.name ?? `${o.id ?? 'fire'}_${s}`, x: p.x + Math.round(Math.sin(t * 5.1)), y: p.y - Math.round(H * 0.45), color: lightColor(o.color ?? 'fire'), intensity: (o.intensity ?? 1.9) * fl * low, radius: (o.radius ?? 190) * k, kind: 'point', scatter: 0.5, important: o.important }); }
  } };
}, { high: 34 });
const embers = kind((ctx, o, A) => {
  const L = laneOf(ctx, o), k = L.scale * (o.size ?? 1), s = o.seed ?? 1, n = o.n ?? 20, x = o.x ?? 240, y = o.y ?? L.ground, w = o.w ?? 30, R = o.ramp ?? SET_RAMPS.FLAME, m = R.length - 1;
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { for (let i = 0; i < n; i++) { const T = 2 + 2.4 * hash1(i, s), c = t / T + hash1(i, s + 1), g = Math.floor(c), a = (c - g) * T, u = a / T, h = (o.rise ?? 90) * (0.5 + 0.7 * hash2(i, g, s + 2)) * (1 - (1 - u) ** 1.7), X = x + (hash2(i, g, s + 3) - 0.5) * w + A.since(a) * 0.9 * u + 7 * u * Math.sin(a * 3.1 + i) + 3 * u * Math.sin(a * 7.3 + i), p = L.at(X, y - 4 - h * k / L.scale, shot, r), f = (1 - u) * (0.75 + 0.25 * Math.sin(t * 13 + i * 3)); if (f < 0.08) continue; r.batch.style({ z: L.z - 0.004, occ: 0, emis: Math.round(30 + 80 * f) }).rect(p.x, p.y, 1, u < 0.25 && i % 4 === 0 ? 2 : 1, L.dye ? L.dye(R[m]) : R[clamp(Math.round(1 + f * (m - 1)), 1, m)]); } } };
});
/** Sparks: bursts that jump, bounce and go out. every: seconds between the bursts, or t0 alone */
const sparks = kind((ctx, o) => {
  const L = laneOf(ctx, o), s = o.seed ?? 1, x = o.x ?? 240, y = o.y ?? 120, n = o.n ?? 18, R = SET_RAMPS.FLAME, m = R.length - 1, every = o.every ?? 2.7;
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { const c = (t - (o.t0 ?? 0)) / every, g = Math.floor(c), a = (c - g) * every - 0.4 * hash1(g, s); if (a < 0 || (o.once && g > 0)) return; if (a < 1.5) for (let i = 0; i < n; i++) { const T = 0.5 + hash2(i, g, s + 1); if (a > T) continue; const q = { x, y, vx: (hash2(i, g, s + 2) - 0.5) * 130, vy: -30 - 90 * hash2(i, g, s + 3), floor: L.ground - 1, e: 0.4 }, p0 = hop(a, q), p1 = hop(Math.max(0, a - 0.03), q), A0 = L.at(p0.x, p0.y, shot, r), B = L.at(p1.x, p1.y, shot, r), f = 1 - a / T; r.batch.style({ z: L.z - 0.004, occ: 0, emis: Math.round(40 + 90 * f) }).line(B.x, B.y, A0.x, A0.y, 1, R[clamp(Math.round(1 + f * (m - 1)), 1, m)]); } if (a < 0.22 && !L.dye) { const p = L.at(x, y, shot, r); r.addLight({ name: `${o.id ?? 'sparks'}_${s}`, x: p.x, y: p.y, color: lightColor('cold'), intensity: 1.1 * (1 - a / 0.22), radius: 120 * L.scale, kind: 'point', scatter: 0.4 }); } } };
});

// ---------------------------------------------------------------------------------------------------------------- under water, in the sky
/** Strings of bubbles from places on the bottom. x, w: where · y the bottom, y1 the surface */
const bubbles = kind((ctx, o) => {
  const L = laneOf(ctx, o), s = o.seed ?? 1, whole = o.x === undefined, n = o.n ?? 4, top = o.y1 ?? 10, y = o.y ?? L.ground, R = RAIN;
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { const cx = shot?.camX ?? r.camera?.x ?? 0, W = ctx.W ?? 480, span = y - top; for (let j = 0; j < (whole ? n * 2 : n); j++) { const X0 = whole ? hash1(j, s) * (ctx.worldW ?? 960) : o.x + (hash1(j, s) - 0.5) * (o.w ?? 40), par = whole && j % 2 ? 0.02 : 0; if (X0 < cx - 60 || X0 > cx + W + 60) continue; const pause = Math.sin(t * 0.5 + j * 2) > -0.35;
    for (let i = 0; i < 14; i++) { const big = hash2(i, j, s + 1), v = 24 + 26 * big, T = span / v, a = mod(t + (i / 14) * T * 1.0 + hash2(i, j, s + 2) * 0.5, T), u = a / T; if ((!pause && u < 0.2) || u > 0.975) continue; const p = L.at(X0 + 3.5 * Math.sin(a * 4 + i) * Math.min(1, u * 5) + 9 * Math.sin(a * 0.7 + j), y - a * v, shot, r), m = Math.max(1, Math.round((1 + 4.6 * big ** 3 * (0.6 + 0.6 * u)) * L.scale)), b = r.batch.style({ z: L.z + par, occ: 0, emis: 20 }); if (m < 3) b.rect(p.x, p.y, m, m, R[i % 3 === 0 ? 1 : 0]); else b.rect(p.x + 1, p.y, m - 2, 1, R[Math.min(2, R.length - 1)]).rect(p.x + 1, p.y + m - 1, m - 2, 1, R[0]).rect(p.x, p.y + 1, 1, m - 2, R[1]).rect(p.x + m - 1, p.y + 1, 1, m - 2, R[0]).rect(p.x + 1, p.y + 1, 1, 1, R[R.length - 1]); } } } };
});
const SKY = 1;
const stars = kind((ctx, o) => {
  const s = o.seed ?? 1, n = Math.round(130 * (o.k ?? 1)), low = o.y1 ?? 130, R = AIR.star;
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { const cx = Math.round(shot?.camX ?? r.camera?.x ?? 0), cy = Math.round(shot?.camY ?? r.camera?.y ?? 0), W = ctx.W ?? 480; for (let i = 0; i < n; i++) { const q = hash1(i, s), x = cx + Math.round(mod(hash1(i, s + 1) * W - cx * 0.02, W)), y = cy + Math.round(hash1(i, s + 2) ** 1.25 * low), tw = i % 5 === 0 && Math.sin(t * (1 + q) + i) > 0.72 ? 1 : 0, c = clamp((q > 0.93 ? 3 : q > 0.7 ? 2 : q > 0.35 ? 1 : 0) - tw, 0, 3), b = r.batch.style({ z: o.z ?? SKY, occ: 0, emis: 40 + c * 50 }); b.rect(x, y, 1, 1, R[c]); if (q > 0.985) b.rect(x - 1, y, 3, 1, R[1]).rect(x, y - 1, 1, 3, R[1]).rect(x, y, 1, 1, R[3]); } } };
});
/** Curtains of light far up: rays that wander along a folded band, dithered out upward. */
const aurora = kind((ctx, o) => {
  const s = o.seed ?? 1, R = o.ramp ?? AIR.aurora, y0 = o.y ?? 92, k = o.k ?? 1;
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { const cx = Math.round(shot?.camX ?? r.camera?.x ?? 0), W = ctx.W ?? 480, soft = gate(o, t, 4) * k; for (let j = 0; j < 2; j++) for (let sx = 0; sx < W; sx += 2) {
    const X = sx + cx * 0.03 + j * 300, base = y0 - j * 26 + 15 * Math.sin(X * 0.011 + t * 0.05 + s + j) + 7 * Math.sin(X * 0.031 - t * 0.08), ray = 0.12 + 0.95 * grain(X * 0.11 + t * 0.4, t * 0.16 + j * 9, s + 3) ** 1.6 + 0.12 * (hash1(Math.floor(X * 0.5), s + 7) - 0.5), glow = soft * (0.45 + 0.8 * grain(X * 0.013 - t * 0.05, t * 0.07, s + j)) * ray, H = Math.round((22 + 74 * ray) * (j ? 0.75 : 1)); if (glow < 0.16) continue;
    for (let v = 0; v < H; v += 3) { const u = v / H, f = glow * (u < 0.08 ? 0.7 : 1 - u) * (R.length + 0.6) - 0.6, c = Math.floor(f + 0.25 + 0.5 * bayer(sx >> 1, v / 3)) ; if (c < 0) continue; const cc = Math.min(c, R.length - 1 - j); r.batch.style({ z: SKY, occ: 0, emis: 34 + cc * 26 }).rect(cx + sx, Math.round(base) - v, 2, 3, R[cc]); } } } };
});
/** A storm far off: a bolt behind the horizon and the light of it on the clouds and the ground, soft, never a white frame. times: [s, …] or every ~9 s */
const lightning = kind((ctx, o) => {
  const s = o.seed ?? 1, every = o.every ?? 9, g = ctx.ground ?? 216, hz = ctx.space?.horizon ?? g - 62;
  const now = (/** @type {number} */ t) => { if (o.times) { let b = null; o.times.forEach((/** @type {number} */ q, /** @type {number} */ i) => { if (t >= q && t < q + 1.1) b = { a: t - q, i }; }); return b; } const c = Math.floor(t / every), at = (c + 0.2 + 0.6 * hash1(c, s)) * every; return t >= at && t < at + 1.1 ? { a: t - at, i: c } : null; };
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { const e = now(t); if (!e) return; const { a, i } = /** @type {any} */ (e), cx = Math.round(shot?.camX ?? r.camera?.x ?? 0), W = ctx.W ?? 480, x0 = cx + Math.round((0.12 + 0.76 * hash1(i, s + 2)) * W), f = (o.k ?? 1) * (Math.exp(-a * 4.5) + (a > 0.16 ? 0.6 * Math.exp(-(a - 0.16) * 5) : 0)) * smooth(a / 0.05);
    if (a < 0.42) { const C = [0x3a4c6c, 0x6f88ae, 0xb9cbe0], go = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ to, /** @type {number} */ q, /** @type {number} */ w) => { let px = x, py = y; for (let j = 0; py < to; j++) { const nx = px + Math.round((hash2(j, q, s + i * 7) - 0.5) * 17), ny = Math.min(to, py + 5 + Math.round(6 * hash2(j, q + 1, s + i * 7))); r.batch.style({ z: SKY, occ: 0, emis: Math.round(120 * Math.min(1, f)) + 30 }).line(px, py, nx, ny, w, C[w > 1 ? 2 : 1]); if (w > 1 && hash2(j, q + 2, s + i) > 0.7) go(nx, ny, Math.min(to, ny + 26), q + 10 + j, 1); px = nx; py = ny; } }; go(x0, o.y ?? 0, hz, 1, 2); }
    r.addLight({ name: `${o.id ?? 'storm'}_${s}`, x: x0, y: 10, color: lightColor('cold'), intensity: 0.55 * Math.min(1, f), radius: 560, kind: 'point', scatter: 0, important: true }); r.flash(0x8fa6c8, 0.1 * Math.min(1, f), 'light'); } };
});

const KINDS = {
  rain: rain(1), drizzle: rain(0.45), snow, blizzard, fog, leaves, dust: floating({ ramp: [0x38362f, 0x57513f, 0x7a725c, 0x9a917a], n: 150, far: 2.2, push: 0.3, v: 0.03, lit: true }), ash: floating({ ramp: AIR.ash, n: 190, far: 3, push: 1.1, v: 0.35, emis: 8, big: true }),
  fire, embers, sparks, smoke: plume({ n: 13, life: 5, rise: 130, ease: 0.3, r0: 5, r1: 30, a: 0.8, push: 0.8, ramp: AIR.smoke, c: 3, top: 4, gain: 1.5 }), steam: plume({ n: 9, life: 2.6, rise: 46, ease: 0.9, r0: 4, r1: 21, a: 0.95, push: 0.5, side: 1, ramp: AIR.steam, c: 3, every: 5, gain: 1.7 }), bubbles, stars, aurora, lightning, puddle, breath,
};
const RAMPS_OF = /** @type {Record<string, any[]>} */ ({ snow: [AIR.snow], blizzard: [AIR.snow], fog: [AIR.steam], leaves: [AIR.dead], smoke: [AIR.smoke], steam: [AIR.steam], fire: [SET_RAMPS.FLAME], embers: [SET_RAMPS.FLAME], sparks: [SET_RAMPS.FLAME], bubbles: [RAIN], stars: [AIR.star], aurora: [AIR.aurora], lightning: [[0x3a4c6c, 0x6f88ae, 0xb9cbe0]], breath: [AIR.steam] });
/** every kind, with the ramps it draws live: the palette of the chapter takes them in */
export const WEATHER_EFFECTS = /** @type {Record<string, any>} */ (Object.fromEntries(Object.entries(KINDS).map(([k, q]) => [k, { ...q, ramps: RAMPS_OF[k] ?? /** @type {any} */ (q).ramps ?? [] }])));
export const WEATHER_RAMPS = Object.freeze([...Object.values(AIR), SET_RAMPS.FLAME, [0x3a4c6c, 0x6f88ae, 0xb9cbe0]]);
void RED; void GLOW; void FOLIAGE; void SLATE; void TAU;
