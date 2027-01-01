// @ts-check
// weather — THE AIR AND WHAT IT CARRIES: falling, drifting, burning, rising, shining. All of it hangs in the world and in depth; nothing is glued to the lens.
//
//   WEATHER_EFFECTS[kind].make(ctx, opts) → { reset(), update(dt, t, shot, wind), draw(r, t, shot) }
//     over the whole view   rain drizzle snow blizzard fog dust ash leaves stars aurora lightning     (opts.x, opts.w: only there: a hole in a roof, a doorway)
//     at a place x, y       fire embers smoke steam bubbles sparks
//   opts  k 0..2 how much · depth, scale, z, seed, silhouette, haze (physics.js laneOf) · t0 t1
//
// DEPTH   each kind falls in three layers: far ones small, slow, dim and sluggish when the camera moves; near ones few, long and fast, in front of everybody.
// WIND    one air for all: what has flown longer was pushed longer. The wind of the last seconds is kept tick by tick, so a seek that replays gives the same px.

import { Z, hash1, hash2 } from '../engine/pixelcore.js';
import { PAPER, RED, GLOW, MIST, RAIN, FOLIAGE, SLATE, SET_RAMPS, lightColor } from './palette.js';
import { bayer, clamp, gate, hop, laneOf, smooth, windOf } from './physics.js';

const TAU = Math.PI * 2, mod = (/** @type {number} */ a, /** @type {number} */ n) => ((a % n) + n) % n;
/** ramps of this file, dark to light */
export const AIR = Object.freeze({
  snow: [0x2b3644, 0x48586a, 0x70818f, 0x9fadb6, 0xcfd8da, 0xeff2ee], ash: [0x1e2126, 0x35393f, 0x54585c, 0x7c7e7d, 0xa6a49d], smoke: [0x101318, 0x1b2026, 0x2a3037, 0x3e454c, 0x586067],
  steam: [0x38434c, 0x5a6871, 0x84929a, 0xb3bdc1], dead: [0x23150d, 0x452817, 0x6e4324, 0x976234, 0xbf8a4c], aurora: [0x0b2a2c, 0x10443f, 0x1b6655, 0x35906f, 0x68b98d], star: [0x40506a, 0x7488a4, 0xb4c2cf, 0xf0eee0],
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
/** three depths of a fall @param {any} ctx @param {any} shot @param {any} r @param {any} o */
const LAYERS = [{ par: 0.45, z: Z.WALL - 0.03, k: 0.6, s: 0 }, { par: 0.85, z: Z.ACTOR + 0.012, k: 1, s: 1 }, { par: 1.4, z: 0.27, k: 1.7, s: 2 }];
/** every flake or drop of a layer as px of the view: each(i, x, y, seed values) @param {any} ctx @param {any} o @param {any} shot @param {any} r @param {any} L @param {number} n @param {number} dx carried @param {number} dy fallen @param {number} seed @param {(i: number, x: number, y: number) => void} each */
function fall(ctx, o, shot, r, L, n, dx, dy, seed, each) {
  const W = (ctx.W ?? 480) + 60, H = (ctx.H ?? 270) + 40, cx = Math.round(shot?.camX ?? r.camera?.x ?? 0), cy = Math.round(shot?.camY ?? r.camera?.y ?? 0), x0 = o.x, x1 = o.x === undefined ? 0 : o.x + (o.w ?? 60);
  for (let i = 0; i < n; i++) {
    const v = 0.8 + 0.4 * hash1(i, seed), x = cx - 30 + Math.round(mod(hash1(i, seed + 1) * W + dx * v - cx * L.par, W)), y = cy - 20 + Math.round(mod(hash1(i, seed + 2) * H + dy * v - cy * L.par, H));
    if (x0 !== undefined && (x < x0 || x >= x1)) continue; if (o.y1 !== undefined && y > o.y1) continue; each(i, x, y);
  }
}
/** rows of the floor, near to far, where things land @param {any} ctx @param {number} u 0 near .. 1 far @param {any} shot */
function floorRow(ctx, u, shot) {
  const sp = ctx.space; if (sp) { const q = sp.laneAt(sp.lane * (0.62 + 2.1 * u * u), shot?.camY ?? 0); return { y: q.y, k: q.scale, par: q.parallax, z: q.z }; }
  const g = ctx.ground ?? 216; return { y: g + 2 + Math.round((1 - u) * 40), k: 1.3 - u * 0.5, par: 1, z: Z.SURFACE - 0.01 };
}
/** @param {(ctx: any, o: any, A: any) => any} f the air A is stepped for it @param {any} [more] */
const kind = (f, more) => ({ ...more, make(/** @type {any} */ ctx, /** @type {any} */ o = {}) {
  const A = airOf(ctx, o), q = f(ctx, o, A); return { reset() { A.reset(); q.reset?.(); }, update(/** @type {number} */ dt, /** @type {number} */ t, /** @type {any} */ shot, /** @type {any} */ wind) { A.tick(dt, wind, shot, o.y); q.update?.(dt, t, shot); }, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { if (gate(o, t) > 0) q.draw(r, t, shot); } };
} });

// ---------------------------------------------------------------------------------------------------------------- what falls
const rain = (/** @type {number} */ k0) => kind((ctx, o, A) => {
  const k = (o.k ?? 1) * k0, s = o.seed ?? 1, V = [250, 350, 540], N = [120, 60, 10], len = [5, 9, 20];
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const lean = clamp(A.w.x(shot?.camX ?? 0, 100) / 300, -0.7, 0.7);
    LAYERS.forEach((L, j) => { const b = r.batch.style({ z: L.z, occ: 0, emis: [16, 26, 20][j] }), c = RAIN[clamp([1, 2, 2][j], 0, RAIN.length - 1)], l = len[j];
      fall(ctx, o, shot, r, L, Math.round(N[j] * k), A.sum * L.k * 1.1, t * V[j], s + j * 9, (i, x, y) => { const n = l - (i % 3), m = Math.round(lean * n); if (!m) b.rect(x, y, 1, n, c); else { const h = Math.max(1, Math.round(n / (Math.abs(m) + 1))); for (let q = 0; q <= Math.abs(m); q++) b.rect(x + Math.sign(m) * q, y + q * h, 1, h, c); } }); });
    if (o.splash === false || o.y1 !== undefined) return;
    // each drop that lands: a dot, a crown of two, a ring that opens; it stands on its px of the floor
    const cx = Math.round(shot?.camX ?? r.camera?.x ?? 0), W = ctx.W ?? 480;
    for (let i = 0; i < 46 * k; i++) { const T = 0.5 + 0.3 * hash1(i, s + 40), c = t / T + hash1(i, s + 41), m = Math.floor(c), f = (c - m) * T, u = hash2(i, m, s + 42); if (f > 0.3) continue; const q = floorRow(ctx, u, shot), x = cx + Math.round(mod(hash2(i, m, s + 43) * (W + 20) - cx * q.par, W + 20)) - 10; if (o.x !== undefined && (x < o.x || x >= o.x + (o.w ?? 60))) continue;
      const b = r.batch.style({ z: q.z - 0.004, occ: 0, emis: 24 }), a = Math.floor(f / 0.075); if (a === 0) b.rect(x, q.y - 2, 1, 2, RAIN[2]); else if (a === 1) b.rect(x - 2, q.y - 2, 1, 1, RAIN[2]).rect(x + 2, q.y - 3, 1, 1, RAIN[2]).rect(x - 1, q.y, 3, 1, RAIN[1]); else { const w = Math.max(2, Math.round((a === 2 ? 3 : 5) * q.k)); b.rect(x - w, q.y, 2, 1, RAIN[1]).rect(x + w - 1, q.y, 2, 1, RAIN[1]); } }
  } };
});
const snow = (/** @type {boolean} */ storm) => kind((ctx, o, A) => {
  const k = o.k ?? 1, s = o.seed ?? 1, V = storm ? [46, 76, 130] : [14, 24, 40], N = storm ? [170, 120, 34] : [90, 52, 12], push = storm ? [5, 9, 15] : [0.5, 1, 1.8], R = o.ramp ?? AIR.snow, extra = storm ? (o.blow ?? -150) : 0;
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    LAYERS.forEach((L, j) => { const b = r.batch.style({ z: L.z, occ: 0, emis: [14, 24, 18][j] }), dx = A.sum * push[j] + extra * t * [0.5, 1, 1.9][j], v = A.w.x(shot?.camX ?? 0, 100) * push[j] + extra * [0.5, 1, 1.9][j], l = storm ? clamp(Math.round(Math.abs(v) / 42), 1, 9) : 1;
      fall(ctx, o, shot, r, L, Math.round(N[j] * k), dx, t * V[j], s + j * 9, (i, x, y) => { const sw = storm ? 0 : Math.round((1.5 + 3 * hash1(i, s + 5)) * Math.sin(t * (0.7 + 0.8 * hash1(i, s + 6)) + i)), c = R[[2, 3 + (i & 1), 3][j]]; if (l > 1) { b.rect(x, y, l, j === 2 ? 2 : 1, c); return; } if (j === 2) b.rect(x + sw, y, 3, 2, c).rect(x + sw + 1, y - 1, 1, 4, c); else b.rect(x + sw, y, j === 1 && i % 4 === 0 ? 2 : 1, j === 1 && i % 4 === 0 ? 2 : 1, c); }); });
    if (storm) { // drift snow that runs low over the floor
      const cx = Math.round(shot?.camX ?? r.camera?.x ?? 0), W = (ctx.W ?? 480) + 60; for (let i = 0; i < 34 * k; i++) { const q = floorRow(ctx, hash1(i, s + 50), shot), x = cx - 30 + Math.round(mod(hash1(i, s + 51) * W + (A.sum * 7 + extra * t * 1.2) * q.k - cx * q.par, W)), on = Math.sin(t * 1.3 + i * 0.7) > -0.3; if (on) r.batch.style({ z: q.z - 0.004, occ: 0, emis: 16 }).rect(x, q.y - (i % 4), Math.round((5 + 9 * hash1(i, s + 52)) * q.k), 1, R[2 + (i & 1)]); }
    }
  } };
});
const leaves = kind((ctx, o, A) => {
  const k = o.k ?? 1, s = o.seed ?? 1, R = o.ramp ?? AIR.dead;
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { LAYERS.forEach((L, j) => { const b = r.batch.style({ z: L.z, occ: 0, emis: 0 }); fall(ctx, o, shot, r, L, Math.round([16, 13, 4][j] * k), A.sum * L.k * 2.2, t * [15, 23, 38][j], s + j * 9, (i, x, y) => {
    const q = 1.5 + hash1(i, s + 5), ph = t * q + i * 2.1, X = x + Math.round(9 * L.k * Math.sin(ph)), Y = y + Math.round(3 * Math.cos(2 * ph)), turn = Math.sin(t * q * 1.7 + i), m = [1, 2, 4][j], c = R[clamp(1 + (i % 3) + (turn > 0.4 ? 1 : 0), 0, R.length - 1)];
    if (Math.abs(turn) < 0.35) b.rect(X, Y - (m >> 1), 1, m + 1, c); else b.rect(X - (m >> 1), Y, m + 1, Math.max(1, m >> 1), c).rect(X - (m >> 1) + (turn > 0 ? 1 : 0), Y - 1, m, 1, c); }); }); } };
});
const floating = (/** @type {any} */ q) => kind((ctx, o, A) => {
  const k = o.k ?? 1, s = o.seed ?? 1, R = o.ramp ?? q.ramp;
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { LAYERS.forEach((L, j) => { const b = r.batch.style({ z: L.z, occ: 0, emis: q.emis }); fall(ctx, o, shot, r, L, Math.round(q.n[j] * k), A.sum * L.k * q.push, t * q.v * L.k, s + j * 9, (i, x, y) => { const X = x + Math.round(5 * Math.sin(t * (0.2 + 0.3 * hash1(i, s + 5)) + i * 1.9)), Y = y + Math.round(4 * Math.sin(t * (0.17 + 0.25 * hash1(i, s + 6)) + i)); if (Math.sin(t * 0.6 + i * 2.7) < -0.55) return; const m = j === 2 && q.big ? 2 : 1; b.rect(X, Y, m, m, R[clamp([1, 2, 2][j] + (i & 1), 0, R.length - 1)]); }); }); } };
});

// ---------------------------------------------------------------------------------------------------------------- what hangs
/** Banks of mist, each at its depth: the far ones close the view, the near one passes before the feet. */
const fog = kind((ctx, o, A) => {
  const k = o.k ?? 1, s = o.seed ?? 1, c = o.color ?? AIR.steam[1], B = [{ par: 0.4, z: Z.WALL - 0.02, y: -46, h: 44, n: 5, v: 0.5, a: 0.85 }, { par: 0.8, z: Z.ACTOR + 0.03, y: -18, h: 26, n: 5, v: 0.8, a: 0.8 }, { par: 1.3, z: 0.26, y: 30, h: 22, n: 4, v: 1.3, a: 0.75 }];
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const g = (o.y ?? ctx.ground ?? 216), cx = Math.round(shot?.camX ?? r.camera?.x ?? 0), W = (ctx.W ?? 480) + 480, soft = gate(o, t, 3);
    B.forEach((L, j) => { r.fx.style({ blend: 'alpha', lit: true, gain: 1, z: L.z, on: null, air: true }); for (let i = 0; i < L.n; i++) { const x = cx - 240 + Math.round(mod((i + 0.6 * hash1(i, s + j)) * (W / L.n) + (A.sum * 0.55 + (o.drift ?? 5) * t) * L.v - cx * L.par, W)), y = g + L.y + Math.round((hash1(i, s + j + 9) - 0.5) * L.h); r.fx.veil(x, y, 130 + Math.round(60 * hash1(i, s + 20)), L.h + Math.round(12 * hash1(i, s + 21)), c, clamp(L.a * k * soft * (0.8 + 0.2 * Math.sin(t * 0.3 + i * 2)), 0, 1), Math.round(t * 3 * L.v) + i * 77, j * 31); } });
  } };
});
const plume = (/** @type {any} */ q) => kind((ctx, o, A) => {
  const L = laneOf(ctx, o), k = L.scale * (o.size ?? 1), s = o.seed ?? 1, x = o.x ?? 240, y = o.y ?? L.ground, n = Math.round(q.n * Math.min(1.6, o.k ?? 1)), c = o.color ?? q.ramp[q.c], rise = o.rise ?? q.rise, every = o.every ?? q.every;
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    r.fx.style({ blend: 'alpha', lit: true, gain: 1, z: L.z - 0.006, on: null, air: true }); const s0 = t - (o.t0 ?? -60);
    for (let i = 0; i < n; i++) { const a = mod(t + (i / n) * q.life, q.life), born = s0 - a, u = a / q.life; if (born < 0) continue; if (every && (born % every) > every * 0.45) continue; const g = Math.floor(born / q.life * n), h = rise * (1 - Math.exp(-a * q.ease)) / (1 - Math.exp(-q.life * q.ease)), p = L.at(x + (q.side ?? 0) * (o.dir ?? 1) * (1 - Math.exp(-a * 3)) * 26 + A.since(a) * q.push * u + (hash2(i, g, s) - 0.5) * (4 + 16 * u), y - h, shot, r), R = Math.round((q.r0 + (q.r1 - q.r0) * Math.sqrt(u)) * k); r.fx.veil(p.x, p.y, R, Math.round(R * 0.8), c, clamp(q.a * (o.k ?? 1) * smooth(u * 7) * (1 - u) ** 0.8, 0, 1), i * 53 + Math.round(t * 5), i * 31 - Math.round(t * 9)); }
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
        if (c !== run) { if (run >= 0) r.batch.style({ z: L.z - 0.002, occ: 0, emis: Math.round(44 + (run / n) * 92) }).rect(p.x + from + off, p.y - j - px, i - from, px, d(R[run])); run = c; from = i; }
      }
    }
    if (o.coals !== false) for (let i = -(W >> 1); i < W >> 1; i += 3) { const g = 0.5 + 0.5 * Math.sin(t * (1 + hash1(i, s)) + i); r.batch.style({ z: L.z - 0.003, occ: 0, emis: Math.round(60 + 90 * g) }).rect(p.x + i, p.y - 1 - (hash1(i, s + 1) > 0.5 ? 1 : 0), 3, 2, d(R[1 + (g > 0.5 ? 1 : 0)])); }
    E.draw(r, t, shot);
    if (o.light !== false && !L.dye) { const fl = 0.86 + 0.08 * Math.sin(t * 7.3 + s) + 0.06 * Math.sin(t * 12.7 + s * 2); r.addLight({ name: o.name ?? `${o.id ?? 'fire'}_${s}`, x: p.x + Math.round(Math.sin(t * 5.1)), y: p.y - Math.round(H * 0.45), color: lightColor(o.color ?? 'fire'), intensity: (o.intensity ?? 1.9) * fl * low, radius: (o.radius ?? 190) * k, kind: 'point', scatter: 0.5, important: o.important }); }
  } };
}, { high: 34 });
const embers = kind((ctx, o, A) => {
  const L = laneOf(ctx, o), k = L.scale * (o.size ?? 1), s = o.seed ?? 1, n = o.n ?? 20, x = o.x ?? 240, y = o.y ?? L.ground, w = o.w ?? 30, R = o.ramp ?? SET_RAMPS.FLAME, m = R.length - 1;
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { for (let i = 0; i < n; i++) { const T = 2 + 2.4 * hash1(i, s), c = t / T + hash1(i, s + 1), g = Math.floor(c), a = (c - g) * T, u = a / T, h = (o.rise ?? 90) * (0.5 + 0.7 * hash2(i, g, s + 2)) * (1 - (1 - u) ** 1.7), X = x + (hash2(i, g, s + 3) - 0.5) * w + A.since(a) * 0.9 * u + 7 * u * Math.sin(a * 3.1 + i) + 3 * u * Math.sin(a * 7.3 + i), p = L.at(X, y - 4 - h * k / L.scale, shot, r), f = (1 - u) * (0.75 + 0.25 * Math.sin(t * 13 + i * 3)); if (f < 0.08) continue; r.batch.style({ z: L.z - 0.004, occ: 0, emis: Math.round(40 + 170 * f) }).rect(p.x, p.y, 1, u < 0.25 && i % 4 === 0 ? 2 : 1, L.dye ? L.dye(R[m]) : R[clamp(Math.round(1 + f * (m - 1)), 1, m)]); } } };
});
/** Sparks: bursts that jump, bounce and go out. every: seconds between the bursts, or t0 alone */
const sparks = kind((ctx, o) => {
  const L = laneOf(ctx, o), s = o.seed ?? 1, x = o.x ?? 240, y = o.y ?? 120, n = o.n ?? 18, R = SET_RAMPS.FLAME, m = R.length - 1, every = o.every ?? 2.7;
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { const c = (t - (o.t0 ?? 0)) / every, g = Math.floor(c), a = (c - g) * every - 0.4 * hash1(g, s); if (a < 0 || (o.once && g > 0)) return; if (a < 1.5) for (let i = 0; i < n; i++) { const T = 0.5 + hash2(i, g, s + 1); if (a > T) continue; const q = { x, y, vx: (hash2(i, g, s + 2) - 0.5) * 130, vy: -30 - 90 * hash2(i, g, s + 3), floor: L.ground - 1, e: 0.4 }, p0 = hop(a, q), p1 = hop(Math.max(0, a - 0.03), q), A0 = L.at(p0.x, p0.y, shot, r), B = L.at(p1.x, p1.y, shot, r), f = 1 - a / T; r.batch.style({ z: L.z - 0.004, occ: 0, emis: Math.round(60 + 160 * f) }).line(B.x, B.y, A0.x, A0.y, 1, R[clamp(Math.round(1 + f * (m - 1)), 1, m)]); } if (a < 0.22 && !L.dye) { const p = L.at(x, y, shot, r); r.addLight({ name: `${o.id ?? 'sparks'}_${s}`, x: p.x, y: p.y, color: lightColor('cold'), intensity: 1.1 * (1 - a / 0.22), radius: 120 * L.scale, kind: 'point', scatter: 0.4 }); } } };
});

// ---------------------------------------------------------------------------------------------------------------- under water, in the sky
/** Strings of bubbles from places on the bottom. x, w: where · y the bottom, y1 the surface */
const bubbles = kind((ctx, o) => {
  const L = laneOf(ctx, o), s = o.seed ?? 1, whole = o.x === undefined, n = o.n ?? 4, top = o.y1 ?? 10, y = o.y ?? L.ground, R = RAIN;
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { const cx = shot?.camX ?? r.camera?.x ?? 0, W = ctx.W ?? 480, span = y - top; for (let j = 0; j < (whole ? n * 2 : n); j++) { const X0 = whole ? hash1(j, s) * (ctx.worldW ?? 960) : o.x + (hash1(j, s) - 0.5) * (o.w ?? 40), par = whole && j % 2 ? 0.02 : 0; if (X0 < cx - 60 || X0 > cx + W + 60) continue; const pause = Math.sin(t * 0.5 + j * 2) > -0.35;
    for (let i = 0; i < 14; i++) { const big = hash2(i, j, s + 1), v = 24 + 26 * big, T = span / v, a = mod(t + (i / 14) * T * 1.0 + hash2(i, j, s + 2) * 0.5, T), u = a / T; if (!pause && u < 0.2) continue; const p = L.at(X0 + 3.5 * Math.sin(a * 4 + i) * Math.min(1, u * 5) + 9 * Math.sin(a * 0.7 + j), y - a * v, shot, r), m = Math.max(1, Math.round((1 + 4.6 * big ** 3 * (0.6 + 0.6 * u)) * L.scale)), b = r.batch.style({ z: L.z + par, occ: 0, emis: 20 }); if (m < 3) b.rect(p.x, p.y, m, m, R[i % 3 === 0 ? 1 : 0]); else b.rect(p.x + 1, p.y, m - 2, 1, R[Math.min(2, R.length - 1)]).rect(p.x + 1, p.y + m - 1, m - 2, 1, R[0]).rect(p.x, p.y + 1, 1, m - 2, R[1]).rect(p.x + m - 1, p.y + 1, 1, m - 2, R[0]).rect(p.x + 1, p.y + 1, 1, 1, R[R.length - 1]); } } } };
});
const SKY = 0.975;
const stars = kind((ctx, o) => {
  const s = o.seed ?? 1, n = Math.round(130 * (o.k ?? 1)), low = o.y1 ?? 130, R = AIR.star;
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { const cx = Math.round(shot?.camX ?? r.camera?.x ?? 0), cy = Math.round(shot?.camY ?? r.camera?.y ?? 0), W = ctx.W ?? 480; for (let i = 0; i < n; i++) { const q = hash1(i, s), x = cx + Math.round(mod(hash1(i, s + 1) * W - cx * 0.02, W)), y = cy + Math.round(hash1(i, s + 2) ** 1.25 * low), tw = i % 5 === 0 && Math.sin(t * (1 + q) + i) > 0.72 ? 1 : 0, c = clamp((q > 0.93 ? 3 : q > 0.7 ? 2 : q > 0.35 ? 1 : 0) - tw, 0, 3), b = r.batch.style({ z: o.z ?? SKY, occ: 0, emis: 40 + c * 50 }); b.rect(x, y, 1, 1, R[c]); if (q > 0.985) b.rect(x - 1, y, 3, 1, R[1]).rect(x, y - 1, 1, 3, R[1]).rect(x, y, 1, 1, R[3]); } } };
});
/** Curtains of light far up: rays that wander along a folded band, dithered out upward. */
const aurora = kind((ctx, o) => {
  const s = o.seed ?? 1, R = o.ramp ?? AIR.aurora, y0 = o.y ?? 92, k = o.k ?? 1;
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { const cx = Math.round(shot?.camX ?? r.camera?.x ?? 0), W = ctx.W ?? 480, soft = gate(o, t, 4) * k; for (let j = 0; j < 2; j++) for (let sx = 0; sx < W; sx += 2) {
    const X = sx + cx * 0.03 + j * 300, base = y0 - j * 26 + 15 * Math.sin(X * 0.011 + t * 0.05 + s + j) + 7 * Math.sin(X * 0.031 - t * 0.08), ray = 0.35 + 0.65 * grain(X * 0.07 + t * 0.35, t * 0.16 + j * 9, s + 3), glow = soft * (0.3 + 0.7 * grain(X * 0.013 - t * 0.05, t * 0.07, s + j)) * ray, H = Math.round((24 + 50 * ray) * (j ? 0.7 : 1)); if (glow < 0.16) continue;
    for (let v = 0; v < H; v += 3) { const u = v / H, f = glow * (u < 0.08 ? 0.7 : 1 - u) * (R.length + 0.6) - 0.6, c = Math.floor(f + bayer(sx >> 1, v)) ; if (c < 0) continue; const cc = Math.min(c, R.length - 1 - j); r.batch.style({ z: SKY + 0.002 * (j + 1), occ: 0, emis: 34 + cc * 26 }).rect(cx + sx, Math.round(base) - v, 2, 3, R[cc]); } } } };
});
/** A storm far off: a bolt behind the horizon and the light of it on the clouds and the ground, soft, never a white frame. times: [s, …] or every ~9 s */
const lightning = kind((ctx, o) => {
  const s = o.seed ?? 1, every = o.every ?? 9, g = ctx.ground ?? 216, hz = ctx.space?.horizon ?? g - 62;
  const now = (/** @type {number} */ t) => { if (o.times) { let b = null; o.times.forEach((/** @type {number} */ q, /** @type {number} */ i) => { if (t >= q && t < q + 1.1) b = { a: t - q, i }; }); return b; } const c = Math.floor(t / every), at = (c + 0.2 + 0.6 * hash1(c, s)) * every; return t >= at && t < at + 1.1 ? { a: t - at, i: c } : null; };
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { const e = now(t); if (!e) return; const { a, i } = /** @type {any} */ (e), cx = Math.round(shot?.camX ?? r.camera?.x ?? 0), W = ctx.W ?? 480, x0 = cx + Math.round((0.12 + 0.76 * hash1(i, s + 2)) * W), f = (o.k ?? 1) * (Math.exp(-a * 4.5) + (a > 0.16 ? 0.6 * Math.exp(-(a - 0.16) * 5) : 0)) * smooth(a / 0.05);
    if (a < 0.42) { const C = [0x3a4c6c, 0x6f88ae, 0xb9cbe0], go = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ to, /** @type {number} */ q, /** @type {number} */ w) => { let px = x, py = y; for (let j = 0; py < to; j++) { const nx = px + Math.round((hash2(j, q, s + i * 7) - 0.5) * 17), ny = Math.min(to, py + 5 + Math.round(6 * hash2(j, q + 1, s + i * 7))); r.batch.style({ z: SKY, occ: 0, emis: Math.round(120 * Math.min(1, f)) + 30 }).line(px, py, nx, ny, w, C[w > 1 ? 2 : 1]); if (w > 1 && hash2(j, q + 2, s + i) > 0.7) go(nx, ny, Math.min(to, ny + 26), q + 10 + j, 1); px = nx; py = ny; } }; go(x0, o.y ?? 0, hz, 1, 2); }
    r.addLight({ name: `${o.id ?? 'storm'}_${s}`, x: x0, y: 10, color: lightColor('cold'), intensity: 0.55 * Math.min(1, f), radius: 560, kind: 'point', scatter: 0, important: true }); r.flash(0x8fa6c8, 0.1 * Math.min(1, f), 'light'); } };
});

export const WEATHER_EFFECTS = {
  rain: rain(1), drizzle: rain(0.45), snow: snow(false), blizzard: snow(true), fog, leaves, dust: floating({ ramp: [PAPER[1], PAPER[2], PAPER[3], PAPER[3]], n: [30, 34, 5], push: 0.25, v: 2.2, emis: 8 }), ash: floating({ ramp: AIR.ash, n: [46, 34, 9], push: 0.6, v: 11, emis: 6, big: true }),
  fire, embers, sparks, smoke: plume({ n: 13, life: 6, rise: 120, ease: 0.28, r0: 7, r1: 34, a: 0.62, push: 0.8, ramp: AIR.smoke, c: 3 }), steam: plume({ n: 9, life: 2.6, rise: 46, ease: 0.9, r0: 4, r1: 21, a: 0.95, push: 0.5, side: 1, ramp: AIR.steam, c: 2, every: 5 }), bubbles, stars, aurora, lightning,
};
export const WEATHER_RAMPS = Object.freeze([...Object.values(AIR), SET_RAMPS.FLAME, [0x3a4c6c, 0x6f88ae, 0xb9cbe0]]);
void RED; void GLOW; void FOLIAGE; void SLATE; void TAU;
