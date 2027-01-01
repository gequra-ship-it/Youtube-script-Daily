// @ts-check
// physics — WHAT HANGS, FALLS AND FLOATS, and the few tools that everything alive in this folder shares (no import from another set but the palette).
//
//   PHYSICS_EFFECTS[kind].make(ctx, opts) → { reset(), update(dt, t, shot, wind), draw(r, t, shot) }
//     rope cable curtain flag pendulum · canister crates glass papers books rubble dustfall · swell
//   ctx   { ground, W, H, worldW, seed, space? }   opts { x, y, depth?, scale?, z?, t0?, t1?, seed?, silhouette?, haze? } and what the kind names
//
// SHARED  createArt(w, h, ox, oy, paint)   a picture of dots painted once: textured masses, drawn flipped, sheared (pitch) or turned
//         laneOf(ctx, o)                   where a thing stands that has a depth: place, scale, z, and the dye of who is near the lens
//         windOf(ctx)                      the one wind: the runtime's when it gives one, else one of the same seed
//
// PHYSICS  38 px are a metre beside a body of 67 px, so g is 373 px/s2 and a cord of 40 px swings in 2.06 s. Ropes and cloth are the engine's Verlet solver,
// pushed by the wind against their own speed; a jump of 24 px or more of what they hang on carries them along instead of whipping them. Falling bodies are
// worked out once, when they are made (boxes with corners, friction, stacking), and read back by time: any second in any order.

import { Z, hash1, hash2, createWind, makeRope, makeCloth } from '../engine/pixelcore.js';
import { SLATE, TIMBER, BRONZE, PAPER, RED, GLOW, BRINE, SET_RAMPS, LIGHT_COLORS, lightColor } from './palette.js';

const TAU = Math.PI * 2;
export const clamp = (/** @type {number} */ v, /** @type {number} */ a, /** @type {number} */ b) => (v < a ? a : v > b ? b : v);
export const smooth = (/** @type {number} */ u) => { const c = clamp(u, 0, 1); return c * c * (3 - 2 * c); };
/** px/s2 and px a metre, at the size of the protagonist */
export const G = 373, PPM = 38;

// ================================================================================================================ dye
/** the tones of a shape against the light */
export const DARK = Object.freeze([0x05070b, 0x0b0f17, 0x121824, 0x1c2534]);
/** What a silhouette or the distance makes of a colour; null: nothing. @param {{ silhouette?: any, haze?: { color: number, k: number } }} o @returns {null | ((c: number) => number)} */
export function dyer(o) {
  const S = o.silhouette ? (o.silhouette === true ? DARK : o.silhouette) : null, k = o.haze?.k ?? 0, h = o.haze?.color ?? 0;
  if (!S && !(k > 0)) return null;
  /** @type {Map<number, number>} */ const memo = new Map();
  return (c) => {
    let v = memo.get(c); if (v !== undefined) return v; v = c;
    if (S) v = S[Math.min(S.length - 1, Math.floor(((0.3 * (c >> 16) + 0.59 * ((c >> 8) & 255) + 0.11 * (c & 255)) / 256) * S.length * 1.15))];
    if (k > 0) { let m = 0; for (const s of [16, 8, 0]) m |= Math.round(((v >> s) & 255) * (1 - k) + ((h >> s) & 255) * k) << s; v = m; }
    memo.set(c, v); return v;
  };
}

// ================================================================================================================ dots
const BAYER = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5];
/** the threshold 0..1 of a px in the ordered 4 x 4 pattern @param {number} x @param {number} y */
export const bayer = (x, y) => (BAYER[((y & 3) << 2) | (x & 3)] + 0.5) / 16;

/**
 * A picture of dots, painted once and drawn as runs. Painters take ramps (dark to light) and a TONE in steps, which may be broken: it is dithered, and the
 * clusters of the texture move it, so a mass is never one flat colour.
 * @param {number} w @param {number} h @param {number} ox px of its origin in the picture @param {number} oy @param {((a: any) => void) | null} [paint] @param {number} [seed]
 */
export function createArt(w, h, ox, oy, paint = null, seed = 1) {
  w = Math.max(1, Math.round(w)); h = Math.max(1, Math.round(h)); ox = Math.round(ox); oy = Math.round(oy);
  const C = new Int32Array(w * h).fill(-1), E = new Uint8Array(w * h);
  /** @type {Map<string, any[]>} */ const kept = new Map(); /** @type {Map<number, any>} */ const turned = new Map();
  let em = 0;
  const A = {
    w, h, ox, oy, C, E,
    /** how much what follows glows, 0..255 @param {number} e */ glow(e) { em = e; return A; },
    /** one px @param {number} x @param {number} y @param {number} c */
    px(x, y, c) { x = Math.round(x); y = Math.round(y); if (x >= 0 && y >= 0 && x < w && y < h) { C[y * w + x] = c; E[y * w + x] = em; } return A; },
    /** @param {number} x @param {number} y @param {number} ww @param {number} hh @param {number} c */
    rect(x, y, ww, hh, c) { x = Math.round(x); y = Math.round(y); ww = Math.max(1, Math.round(ww)); hh = Math.max(1, Math.round(hh)); for (let j = 0; j < hh; j++) for (let i = 0; i < ww; i++) A.px(x + i, y + j, c); return A; },
    /** a mass: tone(u, v) in steps of the ramp, u v 0..1 over the box; grain: how far clusters push it; cell: their size; only where `inside` says so
     * @param {number} x @param {number} y @param {number} ww @param {number} hh @param {ArrayLike<number>} ramp @param {number | ((u: number, v: number, x: number, y: number) => number)} tone
     * @param {{ grain?: number, cell?: [number, number], inside?: (x: number, y: number) => boolean }} [q] */
    mass(x, y, ww, hh, ramp, tone, q = {}) {
      x = Math.round(x); y = Math.round(y); ww = Math.max(1, Math.round(ww)); hh = Math.max(1, Math.round(hh));
      const g = q.grain ?? 0.5, [cw, ch] = q.cell ?? [3, 2], n = ramp.length - 1;
      for (let j = 0; j < hh; j++) for (let i = 0; i < ww; i++) {
        if (q.inside && !q.inside(x + i, y + j)) continue;
        const row = Math.floor(j / ch), col = Math.floor((i + (hash2(row, x, seed) * cw * 2 | 0)) / cw);
        const k = (typeof tone === 'number' ? tone : tone((i + 0.5) / ww, (j + 0.5) / hh, x + i, y + j)) + (hash2(col, row, seed + 7) - 0.5) * 2 * g;
        const f = Math.floor(k), step = f + (k - f > bayer(x + i, y + j) ? 1 : 0);
        A.px(x + i, y + j, ramp[clamp(step, 0, n)]);
      }
      return A;
    },
    /** @param {number} x0 @param {number} y0 @param {number} x1 @param {number} y1 @param {number} t @param {number} c */
    line(x0, y0, x1, y1, t, c) { const n = Math.max(1, Math.ceil(Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0)))), r = (Math.max(1, Math.round(t)) - 1) / 2; for (let i = 0; i <= n; i++) { const X = Math.round(x0 + ((x1 - x0) * i) / n - r), Y = Math.round(y0 + ((y1 - y0) * i) / n - r); for (let b = 0; b <= r * 2; b++) for (let a = 0; a <= r * 2; a++) A.px(X + a, Y + b, c); } return A; },
    /** inside a closed outline @param {number[][]} P @param {number} x @param {number} y */
    within(P, x, y) { let on = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) { const [ax, ay] = P[i], [bx, by] = P[j]; if (ay > y !== by > y && x < ((bx - ax) * (y - ay)) / (by - ay) + ax) on = !on; } return on; },
    /** a mass in an outline @param {number[][]} P @param {ArrayLike<number>} ramp @param {any} tone @param {any} [q] */
    poly(P, ramp, tone, q = {}) { const X = P.map((p) => p[0]), Y = P.map((p) => p[1]), x0 = Math.floor(Math.min(...X)), y0 = Math.floor(Math.min(...Y)); return A.mass(x0, y0, Math.ceil(Math.max(...X)) - x0, Math.ceil(Math.max(...Y)) - y0, ramp, tone, { ...q, inside: (/** @type {number} */ x, /** @type {number} */ y) => A.within(P, x + 0.5, y + 0.5) && (!q.inside || q.inside(x, y)) }); },
    /** @param {number} cx @param {number} cy @param {number} rx @param {number} ry @param {ArrayLike<number>} ramp @param {any} tone @param {any} [q] */
    disc(cx, cy, rx, ry, ramp, tone, q = {}) { return A.mass(Math.round(cx - rx), Math.round(cy - ry), Math.round(rx * 2), Math.round(ry * 2), ramp, tone, { ...q, inside: (/** @type {number} */ x, /** @type {number} */ y) => ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - cy) / ry) ** 2 <= 1.02 && (!q.inside || q.inside(x, y)) }); },
    /** take px away @param {(x: number, y: number) => boolean} f */ cut(f) { for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (f(x, y)) C[y * w + x] = -1; return A; },
    /** the runs of the picture, glow by glow @param {((c: number) => number) | null} [dye] */
    runs(dye) {
      const key = dye ? 'd' : 'n'; let R = kept.get(key); if (R && /** @type {any} */ (R).dye === dye) return R;
      /** @type {Map<number, number[]>} */ const by = new Map(), seen = new Uint8Array(w * h);
      for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
        const i = y * w + x, c = C[i], e = E[i]; if (c < 0 || seen[i]) continue;
        let n = 1; while (x + n < w && C[i + n] === c && E[i + n] === e && !seen[i + n]) n++;
        let m = 1; grow: while (y + m < h) { for (let k = 0; k < n; k++) { const j = i + m * w + k; if (C[j] !== c || E[j] !== e || seen[j]) break grow; } m++; }
        for (let b = 0; b < m; b++) for (let a = 0; a < n; a++) seen[i + b * w + a] = 1;
        let L = by.get(e); if (!L) by.set(e, (L = [])); L.push(x - ox, y - oy, n, m, dye ? dye(c) : c);
      }
      R = [...by].sort((a, b) => a[0] - b[0]).map(([e, L]) => [dye ? Math.round(e * 0.45) : e, Int32Array.from(L)]); /** @type {any} */ (R).dye = dye; kept.set(key, R); return R;
    },
    /** the same picture turned by k / n of a round, whole px @param {number} k @param {number} [n] */
    turn(k, n = 96) {
      k = ((Math.round(k) % n) + n) % n; if (k === 0) return A; const key = Math.round((k / n) * 5760), had = turned.get(key); if (had) return had;
      const a = (k / n) * TAU, c = Math.cos(a), s = Math.sin(a), R = Math.ceil(Math.hypot(Math.max(ox, w - ox), Math.max(oy, h - oy))) + 1, B = createArt(R * 2, R * 2, R, R);
      for (let y = 0; y < R * 2; y++) for (let x = 0; x < R * 2; x++) { const dx = x + 0.5 - R, dy = y + 0.5 - R, sx = Math.floor(c * dx + s * dy + ox), sy = Math.floor(-s * dx + c * dy + oy); if (sx >= 0 && sy >= 0 && sx < w && sy < h && C[sy * w + sx] >= 0) { B.C[y * R * 2 + x] = C[sy * w + sx]; B.E[y * R * 2 + x] = E[sy * w + sx]; } }
      turned.set(key, B); return B;
    },
    /** @param {any} r @param {number} x @param {number} y @param {{ dir?: number, tilt?: number, a?: number, steps?: number, z?: number, dye?: any, dim?: number, occ?: number }} [q] dir -1: mirrored · tilt: pitch in radians, as whole rows a column · a: turned, in `steps` of a round (96) · dim: share of its glow */
    draw(r, x, y, q = {}) {
      if (q.a) return A.turn((q.a / TAU) * (q.steps ?? 96), q.steps ?? 96).draw(r, x, y, { ...q, a: 0 });
      const d = (q.dir ?? 1) < 0 ? -1 : 1, z = q.z ?? Z.ACTOR, X = Math.round(x), Y = Math.round(y), tl = q.tilt ? Math.tan(q.tilt) : 0, dim = q.dim ?? 1;
      for (const [e, L] of A.runs(q.dye ?? null)) {
        const b = r.batch.style({ z: e ? z - 0.002 : z, occ: q.occ ?? 0, emis: Math.round(e * dim) });
        for (let i = 0; i < L.length; i += 5) {
          const n = L[i + 2], u0 = d > 0 ? L[i] : -L[i] - n;
          if (!tl) { b.rect(X + u0, Y + L[i + 1], n, L[i + 3], L[i + 4]); continue; }
          let u = u0; const end = u0 + n;
          while (u < end) { const s = Math.round((u + 0.5) * tl); let v = u + 1; while (v < end && Math.round((v + 0.5) * tl) === s) v++; b.rect(X + u, Y + L[i + 1] + s, v - u, L[i + 3], L[i + 4]); u = v; }
        }
      }
      return A;
    },
  };
  if (paint) paint(A);
  return A;
}

// ================================================================================================================ lanes, time, wind
/**
 * Where a thing stands. depth in metres from the hero's lane: with ctx.space (scene3d.js) it is projected by the camera of the picture; without one by a plain
 * perspective, so a test page shows the same order. Nearer than 1 m in front of the hero it is a dark shape unless told otherwise.
 * @param {any} ctx @param {any} o
 */
export function laneOf(ctx, o = {}) {
  const ground = ctx.ground ?? 216, W = ctx.W ?? 480, sp = o.depth !== undefined && ctx.space ? ctx.space : null, d = o.depth ?? 0;
  const L = sp ? sp.laneAt(sp.lane + d) : null, f = sp ? L.scale : d ? 8 / Math.max(1.5, 8 + d) : 1, hz = ground - 58, k = (o.scale ?? 1) * f;
  const z = o.z ?? (sp ? L.z : d < 0 ? Math.max(0.24, Z.ACTOR + d * 0.03) : d > 0 ? Math.min(Z.WALL - 0.015, Z.ACTOR + 0.02 + d * 0.006) : Z.ACTOR);
  const dye = dyer({ silhouette: o.silhouette ?? (d <= -1), haze: o.haze });
  return {
    scale: k, lane: f, z, dye, ground, depth: d, par: L?.parallax ?? f,
    /** a place of the hero's lane, as px of the picture @param {number} x @param {number} y @param {any} shot @param {any} [r] */
    at(x, y, shot, r) {
      const cx = shot?.camX ?? r?.camera?.x ?? 0, cy = shot?.camY ?? r?.camera?.y ?? 0;
      if (sp) { const q = sp.project(sp.X(x), (ground - y) / sp.ppm, sp.lane + d, cx, cy); return { x: Math.round(q.x), y: Math.round(q.y) }; }
      return d ? { x: Math.round(cx + W / 2 + (x - cx - W / 2) * f), y: Math.round(hz + (y - hz) * f) } : { x: Math.round(x), y: Math.round(y) };
    },
    /** does px X ± half stand in the picture? */ sees: (/** @type {number} */ X, /** @type {number} */ half, /** @type {any} */ shot, /** @type {any} */ r) => { const cx = shot?.camX ?? r?.camera?.x ?? 0; return X + half > cx - 8 && X - half < cx + W + 8; },
  };
}
/** 0 before t0 and after t1, 1 between, with soft ends of `fade` s @param {any} o @param {number} t @param {number} [fade] */
export function gate(o, t, fade = 0) {
  const a = o.t0 ?? -1e9, b = o.t1 ?? 1e9; if (t < a || t > b) return 0; if (!fade) return 1;
  return Math.min(1, o.t0 === undefined ? 1 : (t - a) / fade, o.t1 === undefined ? 1 : (b - t) / fade);
}
/** seconds since it began @param {any} o @param {number} t */
export const since = (o, t) => t - (o.t0 ?? 0);

/** The wind of who got none: same seed, same air. tick(dt, wind) gives back the one to use. @param {any} ctx @param {any} [o] */
export function windOf(ctx, o = {}) {
  /** @type {any} */ let own = null; const out = new Float32Array(2);
  const W = {
    now: /** @type {any} */ (ctx.wind ?? null),
    /** @param {number} dt @param {any} wind */
    tick(dt, wind) { if (wind ?? ctx.wind) W.now = wind ?? ctx.wind; else { own ??= createWind({ x: o.wind ?? -14, gust: o.gust ?? 16, seed: ctx.seed ?? 5 }); if (dt > 0) own.update(dt); W.now = own; } return W.now; },
    /** px/s along x there @param {number} x @param {number} y */
    x(x, y) { if (!W.now) return o.wind ?? -14; W.now.sample(x, y, out); return out[0]; },
    /** how hard it blows now, -1.5 .. 1.5 */ at: (/** @type {number} */ x, /** @type {number} */ y) => (W.now ? W.now.at(x, y) : 0),
    reset() { if (own) own.time = 0; },
  };
  return W;
}

// ================================================================================================================ ropes and cloth
/**
 * A rope or a cord. x2, y2: its other end is fast there too; without them it hangs `len` px. slack: how much longer than straight. end: 'hook' | 'weight' | 'bulb' | null.
 * on: (t) => [x, y] what its upper end is tied to.
 */
function rope(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), w = windOf(ctx, o), k = L.scale, x = o.x ?? 240, y = o.y ?? 40, fast = o.x2 !== undefined, x2 = o.x2 ?? x, y2 = o.y2 ?? (fast ? y : y + (o.len ?? 70));
  const len = Math.hypot(x2 - x, y2 - y), total = o.sag ? len * (1 + (8 / 3) * (o.sag / len) ** 2) : len * (1 + (o.slack ?? (fast ? 0.06 : 0))), n = clamp(Math.round(total / 9), 4, 40), ramp = o.ramp ?? TIMBER, thick = Math.max(1, Math.round((o.width ?? 1) * k));
  const R = makeRope({ x, y }, { x: x2, y: y2 }, n, { length: total, pinB: fast, collide: false, gravity: G, damping: 0.99, windResponse: o.light ? 3.2 : 1.1, iterations: 14, tipMass: o.end ? 4 : 1 });
  let ax = x, ay = y;
  const settle = () => { ax = x; ay = y; R.reset(x, y, x2, y2); for (let i = 0; i <= n; i++) { const u = i / n, s = fast ? Math.sqrt(Math.max(0, (total - len) * len * 0.375)) * 4 * u * (1 - u) : 0; R.sim.y[R.first + i] += s; R.sim.py[R.first + i] += s; } for (let i = 0; i < 40; i++) R.step(1 / 60, {}); };
  settle();
  const E = { sim: R.sim, rope: R,
    /** place of point i of n, or its end */ point: (/** @type {number} */ i = n) => [R.sim.x[R.first + i], R.sim.y[R.first + i]],
    reset() { w.reset(); settle(); },
    update(/** @type {number} */ dt, /** @type {number} */ t, /** @type {any} */ shot, /** @type {any} */ wind) {
      w.tick(dt, wind); const to = o.on ? o.on(t) : null;
      if (to) { const dx = to[0] - ax, dy = to[1] - ay; if (Math.hypot(dx, dy) > 24) for (let i = R.first; i <= R.last; i++) { R.sim.x[i] += dx; R.sim.px[i] += dx; R.sim.y[i] += dy; R.sim.py[i] += dy; } ax = to[0]; ay = to[1]; R.pinStart(ax, ay); }
      if (dt > 0) R.step(dt, { wind: w.now.sample });
    },
    draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
      const d = L.dye ?? ((/** @type {number} */ c) => c), b = r.batch.style({ z: L.z + 0.004, occ: 0, emis: 0 }); let p = L.at(R.sim.x[R.first], R.sim.y[R.first], shot, r);
      for (let i = 1; i <= n; i++) { const q = L.at(R.sim.x[R.first + i], R.sim.y[R.first + i], shot, r); b.line(p.x, p.y, q.x, q.y, thick, d(ramp[i % 3 === 1 ? 3 : 2])); if (thick > 1) b.line(p.x, p.y, q.x, q.y, 1, d(ramp[i % 2 ? 4 : 3])); p = q; }
      if (o.end === 'hook') b.line(p.x, p.y, p.x, p.y + 4, 2, d(SLATE[4])).line(p.x, p.y + 4, p.x + 3, p.y + 4, 1, d(SLATE[4])).rect(p.x + 3, p.y + 2, 1, 2, d(SLATE[4]));
      if (o.end === 'weight') b.rect(p.x - 3, p.y, 7, 8, d(SLATE[3])).rect(p.x - 3, p.y, 7, 1, d(SLATE[5])).rect(p.x - 3, p.y + 7, 7, 1, d(SLATE[1]));
      if (o.end === 'bulb') bulb(r, p.x, p.y, L, o, t);
      for (let i = 1; o.bulbs && i < n; i += o.bulbs) { const q = L.at(R.sim.x[R.first + i], R.sim.y[R.first + i], shot, r); r.batch.style({ z: L.z, occ: 0, emis: 0 }).rect(q.x, q.y + 1, 1, 2, d(SLATE[2])); r.batch.style({ z: L.z - 0.002, occ: 0, emis: 170 }).rect(q.x - 1, q.y + 3, 2, 3, d(GLOW[3])); }
    } };
  return E;
}
function bulb(/** @type {any} */ r, /** @type {number} */ x, /** @type {number} */ y, /** @type {any} */ L, /** @type {any} */ o, /** @type {number} */ t) {
  const d = L.dye ?? ((/** @type {number} */ c) => c), on = gate(o, t) && !(o.flicker && hash1(Math.floor(t * 11), 3) > 0.9);
  r.batch.style({ z: L.z, occ: 0, emis: 0 }).rect(x - 1, y, 3, 3, d(SLATE[2])); r.batch.style({ z: L.z - 0.003, occ: 0, emis: on ? 210 : 0 }).rect(x - 1, y + 3, 3, 4, d(on ? GLOW[3] : SLATE[3]));
  if (on && !L.dye) r.addLight({ name: o.name ?? `bulb_${Math.round(o.x ?? 0)}`, x: x + 0.5, y: y + 6, color: lightColor(o.color), intensity: o.intensity ?? 1.2, radius: (o.radius ?? 150) * L.scale, kind: 'point', scatter: 0.5 });
}
const cable = (/** @type {any} */ ctx, /** @type {any} */ o) => rope(ctx, { ramp: SET_RAMPS.IRON, x2: (o.x ?? 200) + (o.w ?? 120), sag: 14, ...o });

/** A curtain, a sheet, a strip door. open 0..1: how far it is drawn together (a number or (t) => number). */
function curtain(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), wd = windOf(ctx, o), x = o.x ?? 200, y = o.y ?? 90, w = o.w ?? 60, h = o.h ?? 90, sp = o.cell ?? 6, cols = Math.max(3, Math.round(w / sp) + 1), rows = Math.max(3, Math.round(h / sp) + 1), ramp = o.ramp ?? SET_RAMPS.OXBLOOD;
  const S = makeCloth(cols, rows, { x, y, spacing: sp, pinTop: true, windResponse: o.light ? 3 : 1.1, gravity: G, damping: 0.975, iterations: 5 }), sim = S.sim, fold = o.fold ?? 0.72;
  const S0 = (/** @type {number} */ c, /** @type {number} */ q) => sim.x[S.index(c + 1, q)] - sim.x[S.index(c, q)];
  const open = (/** @type {number} */ t) => clamp(typeof o.open === 'function' ? o.open(t) : o.open ?? 0, 0, 0.8);
  const hang = (/** @type {number} */ t) => { const q = open(t); for (let c = 0; c < cols; c++) sim.pin(S.index(c, 0), x + c * sp * (1 - q) * 1, y); };
  const settle = () => { const q = open(0); for (let c = 0; c < cols; c++) for (let r = 0; r < rows; r++) { const i = S.index(c, r), X = x + c * sp * (1 - q), Y = y + r * sp; sim.x[i] = sim.px[i] = X; sim.y[i] = sim.py[i] = Y; } hang(0); };
  settle();
  return { cloth: S, reset() { wd.reset(); settle(); }, update(/** @type {number} */ dt, /** @type {number} */ t, /** @type {any} */ shot, /** @type {any} */ wind) { wd.tick(dt, wind); hang(t); if (dt > 0) sim.step(dt, { wind: wd.now.sample, bodies: undefined }); },
    draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
      const d = L.dye ?? ((/** @type {number} */ c) => c), b = r.batch.style({ z: L.z + 0.012, occ: o.occ ?? 0, emis: 0 }), P = (/** @type {number} */ c, /** @type {number} */ q) => { const i = S.index(c, q); return L.at(sim.x[i], sim.y[i], shot, r); };
      for (let c = 0; c + 1 < cols; c++) for (let q = 0; q + 1 < rows; q++) {
        const p0 = P(c, q), p1 = P(c + 1, q), p2 = P(c + 1, q + 1), p3 = P(c, q + 1), wide = (S0(c, q + 1) - sp * (1 - open(t))) / sp, dark = (q === rows - 2 ? 0.8 : 0) - (q === 0 ? 0.4 : 0) - clamp(wide, -0.6, 0.6);
        // row by row between the two threads: no seam and no hole; the folds run along the threads, three tones a cell
        const y0 = p0.y, hh = Math.max(p3.y, p2.y) - y0, tones = [0, 1, 2].map((i) => { const u = c + i / 3, ph = Math.sin(u * fold * 2.1 + Math.sin(u * 1.7) * 0.8); return d(ramp[clamp(Math.round(2.7 + ph * 1.5 - dark), 0, ramp.length - 1)]); });
        for (let v = 0, n = 1; v < hh; v += n) {
          const X = (/** @type {number} */ vv) => { const u = vv / hh; return [Math.round(p0.x + (p3.x - p0.x) * u), Math.round(p1.x + (p2.x - p1.x) * u)]; }, [xa, xb] = X(v); n = 1; while (v + n < hh && X(v + n)[0] === xa && X(v + n)[1] === xb) n++;
          for (let i = 0; i < 3; i++) { const u0 = Math.round(xa + ((xb - xa) * i) / 3), u1 = Math.round(xa + ((xb - xa) * (i + 1)) / 3); if (u1 > u0) b.rect(u0, y0 + v, u1 - u0, n, tones[i]); }
        }
      }
      const a = P(0, 0), z = P(cols - 1, 0); if (o.rail !== false) { const e = L.at(x + w, y, shot, r); b.rect(a.x - 3, a.y - 2, e.x - a.x + 6, 2, d(SLATE[4])); for (let c = 0; c < cols; c += 2) b.rect(P(c, 0).x, z.y - 1, 1, 2, d(BRONZE[4])); }
    } };
}
/** A flag or a strip of cloth on a pole: it flies with the wind and sinks when it drops. */
function flag(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), wd = windOf(ctx, { wind: -40, ...o }), x = o.x ?? 240, y = o.y ?? 80, w = o.w ?? 34, h = o.h ?? 20, sp = 4, cols = Math.round(w / sp) + 1, rows = Math.round(h / sp) + 1, ramp = o.ramp ?? SET_RAMPS.OXBLOOD, side = o.dir ?? -1;
  const S = makeCloth(cols, rows, { x, y, spacing: sp, pinTop: false, windResponse: 9, gravity: 190, damping: 0.965, iterations: 8 }), sim = S.sim, gain = o.gain ?? 3.2, out = new Float32Array(2); let T = 0;
  const settle = () => { T = 0; for (let c = 0; c < cols; c++) for (let q = 0; q < rows; q++) { const i = S.index(c, q); sim.x[i] = sim.px[i] = x + side * c * sp; sim.y[i] = sim.py[i] = y + q * sp + c * 1.5; } for (let q = 0; q < rows; q++) sim.pin(S.index(0, q), x, y + q * sp); };
  settle();
  // cloth in a stream flaps: eddies run along it, harder the faster the air goes
  const air = (/** @type {number} */ X, /** @type {number} */ Y, /** @type {Float32Array} */ v) => { wd.now.sample(X, Y, out); const s = out[0] * gain; v[0] = s; v[1] = out[1] + Math.sin(T * 9 - Math.abs(X - x) * 0.2 + Y * 0.05) * Math.abs(s) * 0.55; };
  return { cloth: S, reset() { wd.reset(); settle(); }, update(/** @type {number} */ dt, /** @type {number} */ t, /** @type {any} */ shot, /** @type {any} */ wind) { wd.tick(dt, wind); T += dt; if (dt > 0) sim.step(dt, { wind: air }); },
    draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
      const d = L.dye ?? ((/** @type {number} */ c) => c), b = r.batch.style({ z: L.z + 0.004, occ: 0, emis: 0 });
      if (o.pole !== 0) { const p = L.at(x, y - 4, shot, r), q = L.at(x, y + (o.pole ?? 70), shot, r); b.rect(p.x, p.y, Math.max(1, Math.round(2 * L.scale)), q.y - p.y, d(SLATE[3])).rect(p.x, p.y, 1, q.y - p.y, d(SLATE[5])); }
      for (let c = 0; c + 1 < cols; c++) for (let q = 0; q + 1 < rows; q++) {
        const at = (/** @type {number} */ cc, /** @type {number} */ qq) => { const i = S.index(cc, qq); return L.at(sim.x[i], sim.y[i], shot, r); }, a = at(c, q), e = at(c + 1, q), f = at(c + 1, q + 1), g = at(c, q + 1), lean = (e.y - a.y) / sp, k = clamp(Math.round(2.6 - lean * 1.1 + (o.band && q === (rows >> 1) - 1 ? 2 : 0)), 0, ramp.length - 1);
        b.quad(a.x, a.y, e.x, e.y, f.x, f.y, g.x, g.y, d(ramp[k]));
      }
    } };
}

// ================================================================================================================ the pendulum
/**
 * A damped swing as a function of time. The period comes from the length of the cord; after a blow at t0 it dies down to the breath of the air.
 * @param {number} t @param {{ len?: number, amp?: number, t0?: number, phase?: number, zeta?: number, idle?: number, g?: number }} [q] amp: radians of the blow
 */
export function evalPendulum(t, q = {}) {
  const len = q.len ?? 40, w = Math.sqrt((q.g ?? G) / len), zeta = q.zeta ?? 0.02, ph = q.phase ?? 0, s = t - (q.t0 ?? 0), idle = (q.idle ?? 0.022) * Math.sin(w * t + ph) * (0.75 + 0.25 * Math.sin(t * 0.31 + ph));
  // (a blow: it starts from rest, so the swing is a sine; a lamp that swung before the film has no t0 and begins at its full width)
  const hit = q.t0 === undefined ? (q.amp ?? 0.12) * Math.exp(-zeta * w * Math.max(0, t)) * Math.cos(w * t + ph) : s < 0 ? 0 : (q.amp ?? 0.24) * Math.exp(-zeta * w * s) * Math.sin(w * s);
  return { swing: hit + idle, w, period: TAU / w };
}
const SHADE_ART = /** @type {Map<string, any>} */ (new Map());
function shade(/** @type {number} */ k, /** @type {string} */ kind, /** @type {any} */ ramp) {
  const key = `${k.toFixed(2)}${kind}${ramp[2]}`; let A = SHADE_ART.get(key); if (A) return A;
  const w = Math.round(18 * k), h = Math.round(9 * k);
  A = kind === 'weight' ? createArt(w, h * 2, w / 2, 1, (/** @type {any} */ a) => a.disc(w / 2, h, w * 0.42, h * 0.8, ramp, (/** @type {number} */ u, /** @type {number} */ v) => 4.4 - v * 3 - u))
    : kind === 'bell' ? createArt(w, h * 2, w / 2, 1, (/** @type {any} */ a) => { a.poly([[w * 0.36, 0], [w * 0.64, 0], [w * 0.74, h * 1.1], [w, h * 1.7], [0, h * 1.7], [w * 0.26, h * 1.1]], ramp, (/** @type {number} */ u) => 4.6 - Math.abs(u - 0.36) * 6); a.rect(w * 0.44, h * 1.7, w * 0.14, 2, ramp[1]); })
      : createArt(w + 2, h, (w + 2) / 2, 1, (/** @type {any} */ a) => { a.rect(w * 0.42, 0, w * 0.18, 2, ramp[4]); a.poly([[w * 0.38, 1], [w * 0.64, 1], [w + 1, h - 2], [0, h - 2]], ramp, (/** @type {number} */ u, /** @type {number} */ v) => 3.8 - u * 2.4 - v * 0.6, { grain: 0.3 }); a.rect(0, h - 2, w + 1, 1, ramp[1]); });
  SHADE_ART.set(key, A); return A;
}
/** A lamp (or kind 'weight' | 'bell') on a cord. The beam is fast to the shade. t0: when something makes it swing. dark: [from, to] seconds without light. */
function pendulum(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), w = windOf(ctx, o), x = o.x ?? 240, y = o.y ?? 34, kind = o.thing ?? 'lamp', art = shade(L.scale, kind, o.ramp ?? SLATE), lit = kind === 'lamp';
  let gust = 0, v = 0;
  return { reset() { w.reset(); gust = v = 0; }, update(/** @type {number} */ dt, /** @type {number} */ t, /** @type {any} */ shot, /** @type {any} */ wind) { w.tick(dt, wind); if (dt > 0 && o.outdoor) { const ww = G / (o.len ?? 40), a = w.x(x, y) * (o.sail ?? 1.6); v += (a / 20 - ww * gust - 0.5 * v) * dt; gust += v * dt; } },
    swing: (/** @type {number} */ t) => evalPendulum(t, o).swing + gust,
    draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
      const s = evalPendulum(t, o).swing + gust, len = o.len ?? 40, p = L.at(x, y, shot, r), q = L.at(x + Math.sin(s) * len, y + Math.cos(s) * len, shot, r), d = L.dye ?? ((/** @type {number} */ c) => c), cold = o.dark && t >= o.dark[0] && t < o.dark[1];
      const fl = cold ? 0 : o.flicker && hash1(Math.floor(t * 13), 11) > 0.88 ? 0.3 : 1;
      r.batch.style({ z: L.z + 0.002, occ: 0, emis: 0 }).line(p.x, p.y, q.x, q.y, 1, d(SLATE[3])); art.draw(r, q.x, q.y, { a: -s, steps: 180, z: L.z, dye: L.dye });
      if (!lit) return;
      const bx = Math.round(q.x + Math.sin(s) * 8 * L.scale), by = Math.round(q.y + Math.cos(s) * 8 * L.scale);
      r.batch.style({ z: L.z - 0.003, occ: 0, emis: Math.round(215 * fl) }).rect(bx - 2, by - 1, 4, 3, d(fl ? GLOW[3] : SLATE[3]));
      if (fl > 0) r.addLight({ name: o.name ?? `pendulum_${Math.round(x)}`, x: bx, y: by + 2, color: lightColor(o.color), intensity: (o.intensity ?? 1.7) * fl, radius: (o.radius ?? 250) * L.scale, kind: 'spot', dir: Math.PI / 2 - s, angle: o.angle ?? 46, edge: 18, width: 10 * L.scale, scatter: o.scatter ?? 0.5, gi: o.gi, front: 10 });
    } };
}

// ================================================================================================================ bodies that fall
/**
 * Boxes that fall, hit, tumble, stack and come to rest: worked out once (240 steps a second), kept at 60 a second, read at any time.
 * @param {{ x: number, y: number, w: number, h: number, a?: number, vx?: number, vy?: number, va?: number, t0?: number, fixed?: boolean }[]} defs middle of each box
 * @param {{ floorY?: number, g?: number, secs?: number, e?: number, mu?: number, walls?: [number, number] | null, iters?: number }} [q]
 */
export function bakeBodies2D(defs, { floorY = 212, g = 460, secs = 6, e = 0.22, mu = 0.55, walls = null, iters = 12 } = {}) {
  const B = defs.map((d) => { const im = d.fixed ? 0 : 1 / (d.w * d.h), ii = d.fixed ? 0 : (12 * im) / (d.w * d.w + d.h * d.h); return { x: d.x, y: d.y, a: d.a ?? 0, vx: d.vx ?? 0, vy: d.vy ?? 0, w: d.va ?? 0, hx: d.w / 2, hy: d.h / 2, im, ii, t0: d.t0 ?? 0, rest: 0 }; });
  const sub = 4, dt = 1 / 240, n = Math.ceil(secs * 60) + 2, out = new Float32Array(n * B.length * 3); /** @type {{ t: number, x: number, y: number, v: number, i: number }[]} */ const hits = [];
  const corners = (/** @type {any} */ b) => { const c = Math.cos(b.a), s = Math.sin(b.a); return [[1, 1], [1, -1], [-1, -1], [-1, 1]].map(([i, j]) => [b.x + c * b.hx * i - s * b.hy * j, b.y + s * b.hx * i + c * b.hy * j]); };
  const put = (/** @type {number} */ f) => B.forEach((b, i) => { const k = (f * B.length + i) * 3; out[k] = b.x; out[k + 1] = b.y; out[k + 2] = b.a; });
  const rel = (/** @type {any} */ k) => { const { a, b, ra, rb } = k; return [a.vx - a.w * ra[1] - (b ? b.vx - b.w * rb[1] : 0), a.vy + a.w * ra[0] - (b ? b.vy + b.w * rb[0] : 0)]; };
  const imp = (/** @type {any} */ k, /** @type {number} */ nx, /** @type {number} */ ny, /** @type {number} */ j) => { const { a, b, ra, rb } = k; a.vx += nx * j * a.im; a.vy += ny * j * a.im; a.w += (ra[0] * ny - ra[1] * nx) * j * a.ii; if (b) { b.vx -= nx * j * b.im; b.vy -= ny * j * b.im; b.w -= (rb[0] * ny - rb[1] * nx) * j * b.ii; } };
  put(0);
  for (let f = 1; f < n; f++) {
    for (let q = 0; q < sub; q++) {
      const T = ((f - 1) * sub + q) * dt; /** @type {any[]} */ const C = [];
      for (const b of B) if (b.im && T >= b.t0) b.vy += g * dt;
      for (let i = 0; i < B.length; i++) {
        const a = B[i]; if (!a.im || T < a.t0) continue; const ca = corners(a);
        for (const p of ca) { if (p[1] > floorY) C.push({ i, a, b: null, p, nx: 0, ny: -1, d: p[1] - floorY }); if (walls) { if (p[0] < walls[0]) C.push({ i, a, b: null, p, nx: 1, ny: 0, d: walls[0] - p[0] }); if (p[0] > walls[1]) C.push({ i, a, b: null, p, nx: -1, ny: 0, d: p[0] - walls[1] }); } }
        for (let j = 0; j < B.length; j++) {
          if (j === i) continue; const b = B[j]; if (b.im && T < b.t0) continue; if (Math.hypot(a.x - b.x, a.y - b.y) > Math.hypot(a.hx, a.hy) + Math.hypot(b.hx, b.hy)) continue;
          const c = Math.cos(b.a), s = Math.sin(b.a);
          for (const p of ca) { const dx = p[0] - b.x, dy = p[1] - b.y, lx = c * dx + s * dy, ly = -s * dx + c * dy, px = b.hx - Math.abs(lx), py = b.hy - Math.abs(ly); if (px <= 0 || py <= 0) continue; const sx = lx < 0 ? -1 : 1, sy = ly < 0 ? -1 : 1, [nx, ny, d] = px < py ? [c * sx, s * sx, px] : [-s * sy, c * sy, py]; C.push({ i, a, b, p, nx, ny, d }); }
        }
      }
      for (const k of C) {
        const { a, b, p, nx, ny } = k; k.ra = [p[0] - a.x, p[1] - a.y]; k.rb = b ? [p[0] - b.x, p[1] - b.y] : [0, 0];
        const m = (/** @type {number} */ x, /** @type {number} */ y) => { const ra = k.ra[0] * y - k.ra[1] * x, rb = k.rb[0] * y - k.rb[1] * x; return a.im + a.ii * ra * ra + (b ? b.im + b.ii * rb * rb : 0); };
        k.mn = m(nx, ny); k.mt = m(-ny, nx); k.pn = k.pt = 0; const v = rel(k), vn = v[0] * nx + v[1] * ny; k.bias = Math.max(36 * Math.max(0, k.d - 0.15), vn < -25 ? -e * vn : 0); if (vn < -40) hits.push({ t: T, x: p[0], y: p[1], v: -vn, i: k.i });
      }
      for (let it = 0; it < iters; it++) for (const k of C) { const { nx, ny } = k; let v = rel(k), j = (k.bias - (v[0] * nx + v[1] * ny)) / k.mn, o = k.pn; k.pn = Math.max(0, o + j); imp(k, nx, ny, k.pn - o); v = rel(k); j = -(v[0] * -ny + v[1] * nx) / k.mt; o = k.pt; k.pt = Math.max(-mu * k.pn, Math.min(mu * k.pn, o + j)); imp(k, -ny, nx, k.pt - o); }
      for (const b of B) if (b.im && T >= b.t0) { b.w *= 1 - 0.6 * dt; b.x += b.vx * dt; b.y += b.vy * dt; b.a += b.w * dt; }
    }
    put(f);
  }
  // (one blow of a body is many steps and two corners: keep the hardest of each tenth of a second)
  /** @type {typeof hits} */ const blows = []; for (const h of hits) { const was = blows.find((b) => b.i === h.i && h.t - b.t < 0.1); if (!was) blows.push({ ...h }); else if (h.v > was.v) { was.v = h.v; was.x = h.x; was.y = h.y; } }
  return { hits: blows, n: B.length, secs, /** @param {number} i @param {number} t @param {any} [o] */ at(i, t, o = {}) { const u = clamp(t * 60, 0, n - 1), f = Math.min(n - 2, u | 0), k = (f * B.length + i) * 3, m = k + B.length * 3, z = u - f; o.x = out[k] + (out[m] - out[k]) * z; o.y = out[k + 1] + (out[m + 1] - out[k + 1]) * z; o.a = out[k + 2] + (out[m + 2] - out[k + 2]) * z; return o; } };
}

/** dust that a blow raises: dots that spread low and sink; closed form @param {any} r @param {any} L @param {any} shot @param {{ x: number, y: number, v: number }} h @param {number} age @param {number} seed @param {ArrayLike<number>} [ramp] @param {number} [many] */
export function puff(r, L, shot, h, age, seed, ramp = SET_RAMPS.STEEL, many = 1) {
  const life = 1.1; if (age < 0 || age > life) return; const n = Math.round(clamp(h.v / 14, 4, 22) * many), d = L.dye ?? ((/** @type {number} */ c) => c), b = r.batch.style({ z: L.z - 0.004, occ: 0, emis: 0 }), ease = 1 - Math.exp(-age * 4.5);
  for (let i = 0; i < n; i++) { const a = hash1(i, seed), c = hash1(i, seed + 1), q = hash1(i, seed + 2); if (age > life * (0.45 + 0.55 * q)) continue; const X = h.x + (a - 0.5) * 2 * (8 + h.v * 0.16) * ease, Y = h.y - c * (3 + h.v * 0.06) * ease + Math.max(0, age - 0.5) * 3, p = L.at(X, Math.min(Y, h.y), shot, r), s = Math.max(1, Math.round((age < 0.35 ? 2 : 1) * L.scale)); b.rect(p.x, p.y - s, s, s, d(ramp[2 + ((i + (age * 6 | 0)) % 3)])); }
}
/** a small thing that hops and lies: where it is `s` seconds after it left (x, y); closed form, cheap by the hundred */
export function hop(/** @type {number} */ s, /** @type {{ x: number, y: number, vx: number, vy: number, floor: number, g?: number, e?: number }} */ q) {
  const g = q.g ?? 460, e = q.e ?? 0.36, h = q.floor - q.y; if (s <= 0) return { x: q.x, y: q.y, rest: false, n: 0 };
  let T = (-q.vy + Math.sqrt(Math.max(0, q.vy * q.vy + 2 * g * Math.max(0, h)))) / g; if (s < T) return { x: q.x + q.vx * s, y: q.y + q.vy * s + 0.5 * g * s * s, rest: false, n: 0 };
  let x = q.x + q.vx * T, v = (q.vy + g * T) * e, vx = q.vx * 0.66, left = s - T, n = 1;
  while (v > 12) { T = (2 * v) / g; if (left < T) return { x: x + vx * left, y: q.floor - v * left + 0.5 * g * left * left, rest: false, n }; x += vx * T; left -= T; v *= e; vx *= 0.66; n++; }
  return { x: x + vx * 0.12 * (1 - Math.exp(-left / 0.12)), y: q.floor, rest: true, n };
}

const wood = (/** @type {any} */ a, /** @type {number} */ w, /** @type {number} */ h, /** @type {any} */ R) => { a.mass(0, 0, w, h, R, (/** @type {number} */ u, /** @type {number} */ v) => 3.1 - v * 0.8, { cell: [6, 1], grain: 0.5 }); const p = Math.max(3, Math.round(h / 4)); for (let y = p; y < h - 1; y += p) a.rect(0, y, w, 1, R[1]); a.rect(0, 0, w, 1, R[5]).rect(0, h - 1, w, 1, R[0]).rect(0, 0, 2, h, R[4]).rect(w - 2, 0, 2, h, R[1]); a.px(1, 1, R[6]).px(w - 2, 1, R[3]).px(1, h - 2, R[3]).px(w - 2, h - 2, R[2]); };
const can = (/** @type {any} */ a, /** @type {number} */ w, /** @type {number} */ h, /** @type {any} */ R) => { a.mass(1, 0, w - 2, h, R, (/** @type {number} */ u, /** @type {number} */ v) => 4.9 - Math.abs(v - 0.28) * 6.2, { cell: [5, 1], grain: 0.25 }); a.rect(0, 1, 2, h - 2, R[2]).rect(w - 2, 1, 2, h - 2, R[2]); for (const u of [0.24, 0.76]) { a.rect(w * u, 0, 1, h, R[1]); a.rect(w * u + 1, 1, 1, h - 2, R[5]); } a.rect(w * 0.42, h * 0.34, w * 0.18, h * 0.36, R[1]); };
const book = (/** @type {any} */ a, /** @type {number} */ w, /** @type {number} */ h, /** @type {any} */ R) => { a.rect(0, 0, w, h, R[2]).rect(0, 0, w, 1, R[4]).rect(0, h - 1, w, 1, R[1]).rect(2, 1, w - 2, h - 2, PAPER[3]).rect(0, 0, 2, h, R[3]); };
/** @param {any} ctx @param {any} o @param {any[]} defs boxes, x y from the place of the effect, y up from the floor @param {(a: any, w: number, h: number, i: number) => void} paint @param {any} [q] */
function bodies(ctx, o, defs, paint, q = {}) {
  const L = laneOf(ctx, o), x = o.x ?? 240, floor = o.floor ?? L.ground, seed = o.seed ?? 3, run = bakeBodies2D(defs.map((d) => ({ ...d, x: x + d.x, y: d.y === undefined ? (o.y ?? 100) : floor - d.y })), { floorY: floor, secs: o.secs ?? 6, walls: o.walls ?? null, e: q.e, mu: q.mu });
  const arts = defs.map((d, i) => { const w = Math.max(2, Math.round(d.w * L.scale)), h = Math.max(2, Math.round(d.h * L.scale)); return createArt(w, h, w / 2, h / 2, (/** @type {any} */ a) => paint(a, w, h, i), seed + i); }), P = { x: 0, y: 0, a: 0 };
  return { run, reset() {}, update() {}, at: (/** @type {number} */ t) => run.at(0, since(o, t), { ...P }),
    draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
      const s = since(o, t); for (let i = 0; i < run.n; i++) { run.at(i, s, P); if (defs[i].hidden && s < (defs[i].t0 ?? 0)) continue; const p = L.at(P.x, P.y, shot, r); arts[i].draw(r, p.x, p.y, { a: P.a, z: L.z + i * 0.0006, dye: L.dye }); }
      for (let i = 0; i < run.hits.length; i++) { const h = run.hits[i]; if (s > h.t && s < h.t + 1.2) puff(r, L, shot, h, s - h.t, seed * 31 + i, q.dust ?? SET_RAMPS.STEEL, q.many ?? 1); }
    } };
}
/** a brass cylinder that slips off a shelf and rolls to rest. y: the row it starts from */
const canister = (/** @type {any} */ ctx, /** @type {any} */ o) => bodies(ctx, o, [{ x: 0, w: 20, h: 10, vx: o.vx ?? 26, va: o.va ?? 3.4 }], (a, w, h) => can(a, w, h, o.ramp ?? BRONZE), { e: 0.34, mu: 0.3, many: 0.6 });
/** a stack of crates. fall: false: it stands; else the top ones are pushed over at t0 */
function crates(/** @type {any} */ ctx, /** @type {any} */ o) {
  const n = o.n ?? 4, seed = o.seed ?? 3, fall = o.fall !== false; let h = 0;
  const defs = Array.from({ length: n }, (_, i) => { const s = Math.round(24 - i * 1.5 + hash1(i, seed) * 4), q = Math.round(s * 0.8), y = h + q / 2; h += q + 0.05; const top = fall && i >= (o.keep ?? 1); return { x: (hash1(i, seed + 2) - 0.5) * 5, y, w: s, h: q, vx: top ? (o.dir ?? 1) * (26 + 26 * i) : 0, va: top ? (o.dir ?? 1) * (0.3 + 0.5 * i) : 0 }; });
  return bodies(ctx, o, defs, (a, w, hh) => wood(a, w, hh, o.ramp ?? TIMBER), { mu: fall ? 0.34 : 0.6, dust: SET_RAMPS.SAND });
}
const books = (/** @type {any} */ ctx, /** @type {any} */ o) => bodies(ctx, o, Array.from({ length: o.n ?? 7 }, (_, i) => ({ x: (i - 3) * 5, y: (ctx.ground ?? 216) - (o.y ?? 120) + (i % 2) * 2, w: 11 + (i % 3) * 2, h: 4, a: 1.57, t0: 0.1 + i * 0.16 + hash1(i, o.seed ?? 3) * 0.2, vx: (o.dir ?? 1) * (18 + 30 * hash1(i, 5)), va: (hash1(i, 9) - 0.5) * 9 })), (a, w, h, i) => book(a, w, h, [SET_RAMPS.OXBLOOD, SET_RAMPS.NAVY, SET_RAMPS.GREEN, BRONZE][i % 4]), { e: 0.12, mu: 0.7 });

/** A pane that breaks at t0: shards in the frame, then on the floor, and a glint here and there. x, y: its upper left, w, h. */
function glass(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), x = o.x ?? 200, y = o.y ?? 100, w = o.w ?? 40, h = o.h ?? 50, seed = o.seed ?? 3, n = o.n ?? 46, floor = o.floor ?? L.ground, hx = o.hit?.[0] ?? x + w * 0.45, hy = o.hit?.[1] ?? y + h * 0.4, R = o.ramp ?? BRINE;
  const S = Array.from({ length: n }, (_, i) => { const px = x + hash1(i, seed) * w, py = y + hash1(i, seed + 1) * h, dx = px - hx, dy = py - hy, q = Math.hypot(dx, dy) || 1, wait = q / 260 + hash1(i, seed + 2) * (hash1(i, seed + 8) > 0.75 ? 0.9 : 0.06); return { px, py, wait, s: 1 + Math.floor(hash1(i, seed + 3) * 4), vx: (dx / q) * 46 + (hash1(i, seed + 4) - 0.5) * 30, vy: -20 + (dy / q) * 30, sp: 5 + 9 * hash1(i, seed + 5), f: floor - Math.round(hash1(i, seed + 6) * 5) }; });
  const rays = Array.from({ length: 9 }, (_, i) => (i / 9) * TAU + hash1(i, seed + 20) * 0.5);
  return { reset() {}, update() {}, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const s = since(o, t), d = L.dye ?? ((/** @type {number} */ c) => c), a = L.at(x, y, shot, r), e = L.at(x + w, y + h, shot, r), crack = o.crack ?? 1.2;
    if (s < 0) {                                                                // whole, then a crack that waits
      const b = r.batch.style({ z: L.z + 0.01, occ: 0, emis: 0 }); for (let i = 0; i < 3; i++) { const u = a.x + 3 + i * 9; b.line(u + 9, a.y + 3, u, a.y + 14, 1, d(R[4])); }
      if (s > -crack) { const c = L.at(hx, hy, shot, r), k = Math.floor(smooth((s + crack) / crack) * 4) / 4; for (const q of rays) { const l = k * (o.reach ?? 26) * L.scale; let px = c.x, py = c.y; for (let j = 1; j <= 3; j++) { const aa = q + (hash2(j, Math.round(q * 50), seed) - 0.5) * 0.6, nx = clamp(Math.round(px + (Math.cos(aa) * l) / 3), a.x, e.x - 1), ny = clamp(Math.round(py + (Math.sin(aa) * l) / 3), a.y, e.y - 1); b.line(px, py, nx, ny, 1, d(R[j === 1 ? 6 : 5])); px = nx; py = ny; } } }
      return;
    }
    const b = r.batch.style({ z: L.z - 0.002, occ: 0, emis: 0 });
    // what the frame keeps: teeth along its edges
    for (let i = 0; i < 14; i++) { const q = hash1(i, seed + 30), v = hash1(i, seed + 31), l = 2 + Math.floor(5 * v * L.scale); if (i % 2) { const X = Math.round(a.x + q * (e.x - a.x)); b.rect(X, i % 4 === 1 ? a.y : e.y - l, 1, l, d(R[5])).rect(X + 1, i % 4 === 1 ? a.y : e.y - (l >> 1), 1, l >> 1 || 1, d(R[4])); } else { const Y = Math.round(a.y + q * (e.y - a.y)); b.rect(i % 4 ? a.x : e.x - l, Y, l, 1, d(R[5])); } }
    for (const q of S) { const u = s - q.wait; if (u < 0) { const p = L.at(q.px, q.py, shot, r); b.rect(p.x, p.y, q.s + 1, q.s + 1, d(R[3])); continue; } const k = hop(u, { x: q.px, y: q.py, vx: q.vx, vy: q.vy, floor: q.f, e: 0.24 }), p = L.at(k.x, k.y, shot, r), face = Math.abs(Math.sin(u * q.sp)), m = Math.max(1, Math.round(q.s * L.scale)); if (k.rest) { b.rect(p.x, p.y - 1, m, 1, d(R[(Math.floor(t * 1.3 + q.sp * 9) % 7) === 0 ? 6 : 4])); } else b.rect(p.x, p.y - m, face > 0.5 ? m : 1, m, d(R[face > 0.85 ? 6 : 4])); }
  } };
}
/** Sheets that flutter down, slide on the air from side to side and lie flat. w: how wide they are strewn. blow: they come out of a place at once. */
function papers(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), wd = windOf(ctx, o), x = o.x ?? 240, y = o.y ?? 60, n = o.n ?? 16, w = o.w ?? 90, seed = o.seed ?? 3, floor = o.floor ?? L.ground; let drift = 0;
  const S = Array.from({ length: n }, (_, i) => ({ x: x + (hash1(i, seed) - 0.5) * (o.blow ? 10 : w), y: y + hash1(i, seed + 1) * 16, t: hash1(i, seed + 2) * (o.blow ? 0.5 : o.over ?? 3), v: 22 + 14 * hash1(i, seed + 3), a: 11 + 12 * hash1(i, seed + 4), q: 2.1 + 1.3 * hash1(i, seed + 5), ph: hash1(i, seed + 6) * TAU, go: (hash1(i, seed + 7) - 0.5) * (o.blow ? w * 1.4 : 24), f: floor - Math.round(hash1(i, seed + 8) * 6), s: hash1(i, seed + 9) }));
  return { reset() { drift = 0; wd.reset(); }, update(/** @type {number} */ dt, /** @type {number} */ t, /** @type {any} */ shot, /** @type {any} */ wind) { wd.tick(dt, wind); if (dt > 0 && t > (o.t0 ?? 0)) drift += wd.x(x, y) * 0.18 * dt * (o.indoor === false ? 1 : 0.25); },
    draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
      const d = L.dye ?? ((/** @type {number} */ c) => c), b = r.batch.style({ z: L.z - 0.004, occ: 0, emis: 0 }), C = o.ramp ?? PAPER;
      for (const q of S) {
        const s = since(o, t) - q.t; if (s < 0) { if (o.blow) continue; } const lift = o.blow ? Math.max(0, 46 * Math.sin(Math.min(1, s / 0.7) * Math.PI * 0.5)) : 0, T = (q.f - q.y + lift) / q.v, u = clamp(s, 0, T), fin = s >= T, e = smooth((T - u) / 0.5);
        const sw = Math.sin(u * q.q + q.ph), X = q.x + q.a * (sw - Math.sin(q.ph)) + q.go * smooth(u / T) + (fin ? 0 : 0) + Math.min(1, u / T) * drift, Y = Math.min(q.f, q.y - lift + u * q.v + 3 * Math.cos(2 * (u * q.q + q.ph)) * e), p = L.at(X, Y, shot, r), tilt = Math.cos(u * q.q + q.ph) * e, W = Math.max(3, Math.round(8 * L.scale)), dy = Math.round(tilt * 3 * L.scale), c = d(C[tilt > 0.2 ? 4 : tilt < -0.3 ? 2 : 3]);
        if (fin) { b.rect(p.x - (W >> 1), p.y - 1, W, 1, d(C[3])).rect(p.x - (W >> 1) + 1, p.y - 2, W - 2, 1, d(C[4])); continue; }
        for (let i = 0; i < W; i++) b.rect(p.x - (W >> 1) + i, p.y + Math.round((i / (W - 1) - 0.5) * 2 * dy), 1, Math.max(1, Math.round((1 + 2 * Math.abs(Math.sin(u * q.q * 0.5 + q.ph))) * L.scale)), c);
      }
    } };
}
/** Rubble that comes down from a place: lumps, chips, and the cloud where they land. w: how wide. */
function rubble(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), x = o.x ?? 240, y = o.y ?? 50, n = o.n ?? 34, w = o.w ?? 50, seed = o.seed ?? 3, R = o.ramp ?? SET_RAMPS.STEEL, floor = o.floor ?? L.ground;
  const S = Array.from({ length: n }, (_, i) => { const big = i % 6 === 0; return { x: x + (hash1(i, seed) - 0.5) * w, t: hash1(i, seed + 1) ** 1.6 * (o.over ?? 1.6), s: big ? 5 + Math.floor(4 * hash1(i, seed + 2)) : 1 + Math.floor(3 * hash1(i, seed + 2)), vx: (hash1(i, seed + 3) - 0.5) * 50, sp: (hash1(i, seed + 4) - 0.5) * 12, f: floor - Math.round(hash1(i, seed + 5) * 6) }; });
  const arts = S.map((q, i) => { const s = Math.max(1, Math.round(q.s * L.scale)); return s < 3 ? null : createArt(s + 1, s, (s + 1) / 2, s / 2, (/** @type {any} */ a) => { a.mass(0, 0, s + 1, s, R, (/** @type {number} */ u, /** @type {number} */ v) => 4.6 - v * 3 - u, { grain: 0.5, cell: [2, 1] }); a.cut((/** @type {number} */ X, /** @type {number} */ Y) => (X === 0 || X === s) && (Y === 0 || Y === s - 1) && hash2(X, Y, i) > 0.25); }, i); });
  return { reset() {}, update() {}, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const s = since(o, t); if (s < 0) return; const d = L.dye ?? ((/** @type {number} */ c) => c);
    S.forEach((q, i) => { const u = s - q.t; if (u < 0) return; const k = hop(u, { x: q.x, y, vx: q.vx, vy: 10, floor: q.f, e: 0.22 }), p = L.at(k.x, k.y, shot, r), T = Math.sqrt((2 * (q.f - y)) / 460); if (arts[i]) arts[i].draw(r, p.x, p.y - q.s * L.scale * 0.5, { a: k.rest ? 0 : q.sp * Math.min(u, T + 0.4), z: L.z - 0.001, dye: L.dye }); else r.batch.style({ z: L.z - 0.001, occ: 0, emis: 0 }).rect(p.x, p.y - 1, Math.max(1, Math.round(q.s * L.scale)), 1, d(R[3])); if (q.s > 4) puff(r, L, shot, { x: k.x, y: q.f, v: 190 }, u - T, seed + i, R); });
  } };
}
/** Dust that trickles from a ceiling in threads, when something heavy passes above. */
function dustfall(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), x = o.x ?? 240, y = o.y ?? 30, w = o.w ?? 120, n = o.n ?? 5, seed = o.seed ?? 3, every = o.every ?? 7, R = o.ramp ?? SET_RAMPS.SAND;
  return { reset() {}, update() {}, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const g = gate(o, t); if (!g) return; const d = L.dye ?? ((/** @type {number} */ c) => c), b = r.batch.style({ z: L.z + 0.01, occ: 0, emis: 0 });
    for (let j = 0; j < n; j++) { const c = (t + hash1(j, seed) * every) / every, m = Math.floor(c), s = (c - m) * every, X0 = x + (hash2(j, m, seed) - 0.5) * w, run = 0.9 + hash2(j, m, seed + 1) * 1.1;
      for (let i = 0; i < 26; i++) { const u = s - (i / 26) * run; if (u < 0) continue; const fall = Math.min(u * 62, 26 * u + 60 * u * u), Y = y + fall; if (Y > L.ground) continue; const p = L.at(X0 + (hash2(i, j + m * 9, seed + 2) - 0.5) * (2 + fall * 0.06), Y, shot, r); if (hash2(i, m, seed + 3) > 0.35 + fall / 300) b.rect(p.x, p.y, 1, hash2(i, 3, seed) > 0.6 ? 2 : 1, d(R[4 - (i % 3)])); } }
  } };
}

// ================================================================================================================ water
/** The swell: three long waves in deep water (speed from their length), so that no two boats nod as one. The row of the surface over y, and its slope.
 * @param {number} x @param {number} t @param {{ amp?: number, len?: number, seed?: number, way?: number }} [q] amp px, len px of the longest wave, way the side it runs to */
export function evalSwell(x, t, q = {}) {
  const A = q.amp ?? 3, L0 = q.len ?? 150, s = q.seed ?? 1, way = q.way ?? -1; let y = 0, dy = 0;
  for (let i = 0; i < 3; i++) { const k = (TAU / L0) * [1, 1.73, 2.9][i], w = Math.sqrt(G * 0.35 * k), a = A * [0.6, 0.28, 0.12][i], p = k * x - way * w * t + s * (1.7 + i * 2.1); y -= a * Math.sin(p); dy -= a * k * Math.cos(p); }
  return { y, slope: dy };
}
/** how a hull of `len` px rides it @param {number} x @param {number} t @param {number} len @param {any} [q] */
export function rideSwell(x, t, len, q = {}) { const f = evalSwell(x + len / 2, t, q).y, b = evalSwell(x - len / 2, t, q).y, m = evalSwell(x, t, q).y; return { y: (f + b + m * 2) / 4, pitch: Math.atan2(f - b, len) * (q.stiff ?? 1) }; }
const FLOATS = {
  barrel: (/** @type {any} */ a, /** @type {number} */ k) => { const w = a.w, h = a.h; a.disc(w / 2, h / 2, w * 0.5, h * 0.5, TIMBER, (/** @type {number} */ u, /** @type {number} */ v) => 4.6 - v * 3.4, { cell: [7, 1] }); for (const u of [0.22, 0.72]) a.rect(w * u, 1, Math.max(1, k), h - 2, SLATE[4]); },
  crate: (/** @type {any} */ a) => wood(a, a.w, a.h, TIMBER),
  buoy: (/** @type {any} */ a) => { const w = a.w, h = a.h; a.poly([[w * 0.3, h * 0.35], [w * 0.7, h * 0.35], [w, h * 0.9], [0, h * 0.9]], RED, (/** @type {number} */ u) => 3.4 - u * 2); a.rect(w * 0.44, 0, w * 0.14, h * 0.4, SLATE[4]); a.glow(190).rect(w * 0.38, 0, w * 0.26, 2, RED[4] ?? RED[3]).glow(0); },
  bottle: (/** @type {any} */ a) => { const w = a.w, h = a.h; a.mass(0, h * 0.2, w * 0.66, h * 0.7, SET_RAMPS.GREEN, (/** @type {number} */ u, /** @type {number} */ v) => 5 - v * 3); a.rect(w * 0.6, h * 0.4, w * 0.35, 2, SET_RAMPS.GREEN[4]); a.rect(w * 0.2, h * 0.5, w * 0.3, 1, PAPER[4]); },
  plank: (/** @type {any} */ a) => wood(a, a.w, a.h, TIMBER),
  coat: (/** @type {any} */ a) => { const w = a.w, h = a.h; a.disc(w / 2, h * 0.7, w * 0.5, h * 0.34, SET_RAMPS.NAVY, (/** @type {number} */ u, /** @type {number} */ v) => 3.6 - v * 2.5); a.disc(w * 0.4, h * 0.5, w * 0.2, h * 0.3, SET_RAMPS.NAVY, 3.4); },
};
const FLOAT_SIZE = { barrel: [18, 12, 0.45], crate: [18, 15, 0.4], buoy: [14, 20, 0.2], bottle: [9, 5, 0.3], plank: [30, 4, 0.4], coat: [26, 9, 0.5] };
/** a thing adrift on the swell: it rises, pitches with the slope and is carried along. */
function afloat(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), kind = o.thing ?? 'barrel', [w, h, sink] = /** @type {any} */ (FLOAT_SIZE)[kind] ?? FLOAT_SIZE.barrel, W = Math.max(3, Math.round(w * L.scale)), H = Math.max(2, Math.round(h * L.scale)), art = createArt(W, H, W / 2, H * (1 - sink), (/** @type {any} */ a) => (/** @type {any} */ (FLOATS)[kind] ?? FLOATS.barrel)(a, L.scale), o.seed ?? 3), x = o.x ?? 240, y = o.y ?? L.ground;
  const place = (/** @type {number} */ t) => { const X = x + (o.drift ?? -3) * t, q = rideSwell(X, t, w, o.swell); return { x: X, y: y + q.y, pitch: q.pitch + 0.05 * Math.sin(t * 1.1 + x) }; };
  return { reset() {}, update() {}, at: place, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { const q = place(t), p = L.at(q.x, q.y, shot, r); art.draw(r, p.x, p.y, { tilt: q.pitch, z: L.z, dye: L.dye }); waterline(r, p.x, p.y, W, t, L, x); } };
}
/** the broken light line where a hull meets the water @param {any} r @param {number} x @param {number} y @param {number} w @param {number} t @param {any} L @param {number} seed @param {number} [pitch] */
export function waterline(r, x, y, w, t, L, seed, pitch = 0) {
  const d = L.dye ?? ((/** @type {number} */ c) => c), b = r.batch.style({ z: L.z - 0.003, occ: 0, emis: 0 }), q = Math.floor(t * 5), n = Math.round(w / 2) + 3;
  for (let i = -n; i < n; i += 3) { const k = hash2(i, q + seed, 5), y1 = y + Math.round(Math.tan(pitch) * i); if (k > 0.35) b.rect(x + i, y1 + (k > 0.8 ? 1 : 0), 2 + Math.round(k * 2), 1, d(BRINE[k > 0.75 ? 6 : 5])); if (k < 0.3) b.rect(x + i, y1 + 1, 3, 1, d(BRINE[1])); }
}
/**
 * The water itself, cut along its surface: a body of dark water with a lit crest, bands that go down into the dark and glints that stand under the lamps. x, w the stretch,
 * y its resting row, h how deep the picture shows it (to the foot of the frame). floats: [{ thing, x, drift }]
 */
function swell(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), y = o.y ?? L.ground, x0 = o.x ?? 0, w = o.w ?? ctx.worldW ?? 960, h = o.h ?? (ctx.H ?? 270) - y + 8, R = o.ramp ?? BRINE, W = ctx.W ?? 480, q = o.swell ?? { amp: o.amp ?? 3, len: o.len ?? 150 };
  const F = (o.floats ?? []).map((/** @type {any} */ f) => afloat(ctx, { y, swell: q, z: L.z - 0.002, ...f }));
  return { reset() {}, update() {}, level: (/** @type {number} */ x, /** @type {number} */ t) => y + evalSwell(x, t, q).y,
    draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
      const cam = Math.round(shot?.camX ?? r.camera?.x ?? 0), a = Math.max(x0, cam - 2), e = Math.min(x0 + w, cam + W + 2), b = r.batch.style({ z: L.z + 0.01, occ: 0, emis: 0 }), d = L.dye ?? ((/** @type {number} */ c) => c);
      for (let X = a - (a % 2); X < e; X += 2) {
        const s = evalSwell(X, t, q), Y = Math.round(y + s.y), up = -s.slope * 8, f = hash2(X >> 1, Math.floor(t * 4), 9);
        b.rect(X, Y, 2, 1, d(R[clamp(Math.round(4.6 + up + (f > 0.8 ? 1 : 0)), 3, 6)])).rect(X, Y + 1, 2, 1, d(R[3])).rect(X, Y + 2, 2, 5, d(R[2])).rect(X, Y + 7, 2, Math.max(1, h - 7), d(R[1]));
      }
      // rows of short crests, each slower and narrower the farther down it lies in the picture's water
      for (let j = 0; j < 7; j++) { const Y0 = y + 5 + j * j * 1.1 + j * 3; if (Y0 > y + h) break; const gap = 17 + j * 7, sh = t * (5 + j * 2.2), n0 = Math.floor((a + sh) / gap) - 1; for (let n = n0; n * gap - sh < e; n++) { const k = hash2(n, j, 77), X = Math.round(n * gap - sh + k * gap), l = Math.round((4 + j * 2.4) * (0.5 + hash2(n, j, 78))), Y = Math.round(Y0 + evalSwell(X, t, q).y * (0.8 - j * 0.07)); if (k > 0.3) b.rect(X, Y, l, 1, d(R[3])).rect(X + 2, Y + 1, Math.max(1, l - 3), 1, d(R[0])); if (k > 0.88) b.rect(X + 1, Y, Math.max(1, l >> 1), 1, d(R[5])); } }
      for (const f of F) f.draw(r, t, shot);
    } };
}

/** everything here, by name */
export const PHYSICS_EFFECTS = Object.fromEntries(Object.entries({ rope, cable, curtain, flag, pendulum, canister, crates, glass, papers, books, rubble, dustfall, swell, afloat }).map(([k, make]) => [k, { make }]));
/** the ramps of this file (palette.js holds them all) */
export const PHYSICS_RAMPS = [SLATE, TIMBER, BRONZE, PAPER, RED, GLOW, BRINE, DARK, SET_RAMPS.OXBLOOD, SET_RAMPS.IRON, SET_RAMPS.STEEL, SET_RAMPS.SAND, SET_RAMPS.NAVY, SET_RAMPS.GREEN];
void LIGHT_COLORS;
