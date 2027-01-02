// @ts-check
// physics — WHAT HANGS, FALLS AND FLOATS, and the few tools that everything alive in this folder shares (no import from another set but the palette).
//
//   PHYSICS_EFFECTS[kind].make(ctx, opts) → { reset(), update(dt, t, shot, wind), draw(r, t, shot) }
//     rope cable curtain flag pendulum · canister crates glass papers books rubble dustfall · swell afloat
//     by themselves: shelf_fall chair_tip lamp_drop door_slam door_creak drawers window_break curtain_blown ceiling_dust lights_fail  (when: 2.4 | { p, f } | { s })
//   ctx   { ground, W, H, worldW, seed, space? }   opts { x, y, depth?, scale?, z?, t0?, t1?, seed?, silhouette?, haze? } and what the kind names
//
// SHARED  createArt(w, h, ox, oy, paint)   a picture of dots painted once: textured masses, drawn flipped, sheared (pitch) or turned
//         laneOf(ctx, o)                   where a thing stands that has a depth: place, scale, z, and the dye of who is near the lens
//         windOf(ctx)                      the one wind: the runtime's when it gives one, else one of the same seed
//
// PHYSICS  38 px are a metre beside a body of 67 px, so g is 373 px/s2 and a cord of 40 px swings in 2.06 s. Ropes and cloth are the engine's Verlet solver,
// pushed by the wind against their own speed; a jump of 24 px or more of what they hang on carries them along instead of whipping them. Falling bodies are
// worked out once, when they are made (boxes with corners, friction, stacking), and read back by time: any second in any order.

import { Z, hash1, hash2, createWind, makeRope, makeCloth, materialId } from '../engine/pixelcore.js';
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
    /** @param {any} r @param {number} x @param {number} y @param {{ dir?: number, tilt?: number, a?: number, steps?: number, z?: number, dye?: any, dim?: number, occ?: number, lift?: number }} [q] lift: glow of what has none of its own (light baked into a place) · dir -1: mirrored · tilt: pitch in radians, as whole rows a column · a: turned, in `steps` of a round (96) · dim: share of its glow */
    draw(r, x, y, q = {}) {
      if (q.a) return A.turn((q.a / TAU) * (q.steps ?? 96), q.steps ?? 96).draw(r, x, y, { ...q, a: 0 });
      const d = (q.dir ?? 1) < 0 ? -1 : 1, z = q.z ?? Z.ACTOR, lift = q.lift ?? 0, X = Math.round(x), Y = Math.round(y), tl = q.tilt ? Math.tan(q.tilt) : 0, dim = q.dim ?? 1;
      for (const [e, L] of A.runs(q.dye ?? null)) {
        const b = r.batch.style({ z: e ? z - 0.002 : z, occ: q.occ ?? 0, emis: Math.round(e * dim) + (e ? 0 : lift) });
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

/** The edge light of a stage draws one bright px round whatever stands in the hero's lane. That is for people: a splinter, a cord, a flake is nothing but edge and would turn
 * white. All kinds of this file and of weather.js are drawn without it; their own lit edges are painted. @param {any} kit */
export function plainly(kit) { const draw = kit.draw; kit.draw = (/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) => { r.batch.style({ mat: materialId({ rim: false, receive: 0.6 }) }); draw.call(kit, r, t, shot); r.batch.style({ mat: 0 }); }; return kit; }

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
export const since = (o, t) => t - (o.at0 ?? o.t0 ?? 0);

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
  const S = makeCloth(cols, rows, { x, y, spacing: sp, pinTop: true, windResponse: o.light ? 3 : 1.1, gravity: G, damping: 0.975, iterations: 5 }), sim = S.sim, fold = o.fold ?? 0.72; void fold;
  const S0 = (/** @type {number} */ c, /** @type {number} */ q) => sim.x[S.index(c + 1, q)] - sim.x[S.index(c, q)];
  /** how far the cloth comes forward there, -1 .. 1: pleats of their own width, sharp valleys */ const pleat = (/** @type {number} */ u) => { const v = u * 0.62 + 0.75 * Math.sin(u * 0.83 + (o.seed ?? 3)) + 0.3 * Math.sin(u * 2.3), q = v - Math.floor(v); return q < 0.2 ? 1 - q * 10 : -1 + 2 * ((q - 0.2) / 0.8) ** 0.7; };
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
        const last = q === rows - 2, y0 = p0.y, tones = [0, 1, 2].map((i) => { const u = c + i / 3, ph = pleat(u); return d(ramp[clamp(Math.floor(1.75 + ph * 1.55 - dark), 0, 3)]); }), hh = Math.max(p3.y, p2.y) - y0 + (last ? Math.round(1.5 + 1.8 * pleat(c + 0.3)) : 0);
        for (let v = 0, n = 1; v < hh; v += n) {
          const X = (/** @type {number} */ vv) => { const u = vv / hh; return [Math.round(p0.x + (p3.x - p0.x) * u), Math.round(p1.x + (p2.x - p1.x) * u)]; }, [xa, xb] = X(v); n = 1; while (v + n < hh && X(v + n)[0] === xa && X(v + n)[1] === xb) n++;
          for (let i = 0; i < 3; i++) { const u0 = Math.round(xa + ((xb - xa) * i) / 3), u1 = Math.round(xa + ((xb - xa) * (i + 1)) / 3); if (u1 > u0) b.rect(u0, y0 + v, u1 - u0, n, tones[i]); }
        }
      }
      const a = P(0, 0), z = P(cols - 1, 0); if (o.rail !== false) { const e = L.at(x + w, y, shot, r); b.rect(a.x - 3, a.y - 2, e.x - a.x + 6, 2, d(SLATE[4])); for (let c = 0; c < cols; c += 2) b.rect(P(c, 0).x, z.y - 1, 1, 2, d(BRONZE[4])); }
    } };
}
/** A flag on a pole. It hangs in heavy folds along the pole when the air is still; wind lifts the free end, and waves run out along it, faster and deeper the harder it blows. */
function flag(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), wd = windOf(ctx, { wind: -40, ...o }), x = o.x ?? 240, y = o.y ?? 80, w = o.w ?? 34, h = o.h ?? 20, ramp = o.ramp ?? SET_RAMPS.OXBLOOD, side0 = o.dir ?? -1, seed = o.seed ?? 3, N = Math.round(w); let lift = 0, run = 0, way = side0, started = false;
  const pull = () => { const v = wd.x(x, y) * (o.gain ?? 1); return { k: 1 - Math.exp(-Math.abs(v) / 22), s: Math.abs(v) < 2 ? way : Math.sign(v) }; };
  return { reset() { wd.reset(); lift = run = 0; way = side0; started = false; },
    update(/** @type {number} */ dt, /** @type {number} */ t, /** @type {any} */ shot, /** @type {any} */ wind) { wd.tick(dt, wind); const q = pull(); if (!started) { lift = q.k; way = q.s; started = true; } if (dt > 0) { lift += (q.k - lift) * Math.min(1, dt * 1.7); if (q.s !== way && lift < 0.2) way = q.s; run += dt * (2.5 + 9 * lift); } },
    draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
      const d = L.dye ?? ((/** @type {number} */ c) => c), b = r.batch.style({ z: L.z + 0.004, occ: 0, emis: 0 }), p = L.at(x, y, shot, r), k = L.scale, n = Math.max(6, Math.round(N * k)), H = Math.max(4, Math.round(h * k));
      if (o.pole !== 0) { const q = L.at(x, y + (o.pole ?? 70), shot, r), g = Math.max(1, Math.round(2 * k)); b.rect(p.x, p.y - 4, g, q.y - p.y + 4, d(SLATE[3])).rect(p.x, p.y - 4, 1, q.y - p.y + 4, d(SLATE[5])).rect(p.x - 1, p.y - 6, g + 2, 2, d(BRONZE[4])); }
      // along the cloth, px by px: its slope is the weight of what hangs further out against the wind, and the wave that runs by
      let X = 0, Y = 0, lastX = -1; const droop = 1.38 * (1 - lift) ** 0.8;
      for (let i = 0; i < n; i++) {
        const u = i / n, wave = (0.22 + 0.5 * lift) * Math.min(1, u * 2.6) * (Math.sin(u * 7.2 - run) + 0.35 * Math.sin(u * 13 - run * 1.7 + seed)), a = droop * (0.55 + 0.45 * u) + wave * (0.35 + 0.65 * lift), fold = Math.sin(u * 7.2 - run + 1.2); X += Math.cos(a) * (0.9 + 0.1 * lift); Y += Math.sin(a) * 0.92;
        const cx = Math.round(X), y0 = p.y + Math.round(Y), len = H - (i > n - 4 && hash2(i, 1, seed) > 0.4 ? 1 + Math.round(3 * hash2(i, 2, seed)) : 0), crease = lift < 0.45 ? Math.round(1.6 * Math.sin(i * 1.9 + seed)) : 0, tone = clamp(Math.round(2.1 + fold * 1.15 + crease * 0.5), 0, 4); if (cx === lastX && i % 2) continue; lastX = cx;
        const sx = p.x + way * (cx + 1); b.rect(sx, y0, 1, len, d(ramp[tone])).rect(sx, y0, 1, 1, d(ramp[Math.min(5, tone + 1)])).rect(sx, y0 + len - 1, 1, 1, d(ramp[Math.max(0, tone - 1)])); if (o.band) b.rect(sx, y0 + (len >> 1) - 1, 1, Math.max(1, Math.round(3 * k)), d(SHEET[clamp(tone, 1, 4)]));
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
const book = (/** @type {any} */ a, /** @type {number} */ w, /** @type {number} */ h, /** @type {any} */ R) => { a.rect(0, 0, w, h, R[2]).rect(0, 0, w, 1, R[4]).rect(0, h - 1, w, 1, R[1]).rect(2, 1, w - 2, h - 2, SHEET[2]).rect(0, 0, 2, h, R[3]); };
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
  const R = o.ramp ?? TIMBER;
  return bodies(ctx, o, defs, (a, w, hh, i) => { wood(a, w, hh, R); const q = hash1(i, seed + 8), y = Math.round(hh * (0.3 + 0.35 * q));
    if (q > 0.55) { a.rect(3, y, w * 0.55, 3, R[0]).rect(3 + w * 0.55, y, 2, 1, R[4]); } else a.rect(w * 0.25, hh * 0.32, w * 0.3, 1, R[0]).rect(w * 0.25, hh * 0.32 + 2, w * 0.42, 1, R[0]).rect(w * 0.25, hh * 0.32 + 4, w * 0.16, 2, SET_RAMPS.RUST[2]);      // (a slat is gone, or a stencil nobody can read any more)
    for (let n = 0; n < 5; n++) a.rect(2 + hash2(n, i, seed) * (w - 6), 2 + hash2(n, i, seed + 1) * (hh - 5), 2 + 4 * hash2(n, i, seed + 2), 1, R[n % 2 ? 1 : 4]); a.rect(2, hh - 3, w - 4, 2, R[1]); }, { mu: fall ? 0.34 : 0.6, dust: SET_RAMPS.SAND });
}
const books = (/** @type {any} */ ctx, /** @type {any} */ o) => bodies(ctx, o, Array.from({ length: o.n ?? 7 }, (_, i) => ({ x: (i - 3) * 4.4 + 5 * hash1(i, (o.seed ?? 3) + 1), y: (ctx.ground ?? 216) - (o.y ?? 120) + Math.round(3 * hash1(i, 31)), w: 9 + Math.round(5 * hash1(i, 32)), h: i % 3 ? 4 : 3, a: 1.57 + 0.3 * (hash1(i, 33) - 0.5), t0: 0.1 + i * 0.13 + hash1(i, o.seed ?? 3) * 0.2, vx: (o.dir ?? 1) * (18 + 30 * hash1(i, 5)), va: (hash1(i, 9) - 0.5) * 9 })), (a, w, h, i) => book(a, w, h, [SET_RAMPS.OXBLOOD, SET_RAMPS.NAVY, SET_RAMPS.GREEN, BRONZE][i % 4]), { e: 0.12, mu: 0.7 });

/** Sheets that flutter down, slide on the air from side to side and lie flat. w: how wide they are strewn. blow: they come out of a place at once. */
function papers(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), wd = windOf(ctx, o), x = o.x ?? 240, y = o.y ?? 60, n = o.n ?? 16, w = o.w ?? 90, seed = o.seed ?? 3, floor = o.floor ?? L.ground; let drift = 0;
  const S = Array.from({ length: n }, (_, i) => ({ x: x + (hash1(i, seed) - 0.5) * (o.blow ? 10 : w), y: y + hash1(i, seed + 1) * 16, t: hash1(i, seed + 2) * (o.blow ? 0.5 : o.over ?? 3), v: 22 + 14 * hash1(i, seed + 3), a: 11 + 12 * hash1(i, seed + 4), q: 2.1 + 1.3 * hash1(i, seed + 5), ph: hash1(i, seed + 6) * TAU, go: (hash1(i, seed + 7) - 0.5) * (o.blow ? w * 1.4 : 24), f: floor - Math.round(hash1(i, seed + 8) * 6), s: hash1(i, seed + 9) }));
  return { reset() { drift = 0; wd.reset(); }, update(/** @type {number} */ dt, /** @type {number} */ t, /** @type {any} */ shot, /** @type {any} */ wind) { wd.tick(dt, wind); if (dt > 0 && t > (o.t0 ?? 0)) drift += wd.x(x, y) * 0.18 * dt * (o.indoor === false ? 1 : 0.25); },
    draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
      const d = L.dye ?? ((/** @type {number} */ c) => c), b = r.batch.style({ z: L.z - 0.004, occ: 0, emis: 0 }), C = o.ramp ?? SHEET;
      for (const q of S) {
        const s = since(o, t) - q.t; if (s < 0) continue; const lift = o.blow ? Math.max(0, 46 * Math.sin(Math.min(1, s / 0.7) * Math.PI * 0.5)) : 0, T = (q.f - q.y + lift) / q.v, u = clamp(s, 0, T), fin = s >= T, e = smooth((T - u) / 0.5);
        const sw = Math.sin(u * q.q + q.ph), X = q.x + q.a * (sw - Math.sin(q.ph)) + q.go * smooth(u / T) + (fin ? 0 : 0) + Math.min(1, u / T) * drift, Y = Math.min(q.f, q.y - lift + u * q.v + 3 * Math.cos(2 * (u * q.q + q.ph)) * e), p = L.at(X, Y, shot, r), tilt = Math.cos(u * q.q + q.ph) * e, W = Math.max(3, Math.round(8 * L.scale)), dy = Math.round(tilt * 3 * L.scale), c = d(C[tilt > 0.2 ? 4 : tilt < -0.3 ? 2 : 3]);
        if (fin) { const sk = q.s > 0.5 ? 1 : -1, w2 = Math.max(3, Math.round(W * (0.8 + 0.5 * q.s))); b.rect(p.x - (w2 >> 1), p.y - 1, w2, 1, d(C[2])).rect(p.x - (w2 >> 1) + sk, p.y - 2, w2, 1, d(C[3])).rect(p.x - (w2 >> 1) + sk * 2, p.y - 3, w2 - 1, 1, d(C[q.s > 0.3 ? 3 : 2])); if (q.s > 0.35) b.rect(p.x - (w2 >> 1) + sk + 2, p.y - 2, w2 - 5 > 0 ? w2 - 5 : 1, 1, d(C[2])); b.rect(p.x - (w2 >> 1) + 1, p.y, w2, 1, d(SET_RAMPS.INK[0])); continue; }
        // a sheet in the air is never stiff: it cups, so its two ends rise at a different pace, and it turns its face, its edge and its back to the lens
        const face = Math.sin(u * q.q * 0.5 + q.ph * 1.7), deep = Math.max(1, Math.round(5 * Math.abs(face) * L.scale)), bow = (1.2 + q.s) * e, lean = Math.round(face * 2 * (q.s > 0.5 ? 1 : -1)), wide = Math.max(3, Math.round(W * (0.65 + 0.35 * Math.abs(Math.cos(u * 1.3 + q.ph))))), base = face > 0 ? 3 : 2;
        for (let i = 0; i < wide; i++) { const v = (i / Math.max(1, wide - 1) - 0.5) * 2, Y0 = p.y + Math.round(v * dy - (v * v - 0.5) * bow * L.scale), low = v * tilt > 0.25 ? 1 : 0; b.rect(p.x - (wide >> 1) + i, Y0, 1, deep, d(C[base - low])); b.rect(p.x - (wide >> 1) + i, Y0, 1, 1, d(C[Math.min(4, base + 1 - low)])); if (deep > 3 && face > 0 && i > 0 && i < wide - 1 && i % 5 !== 3) b.rect(p.x - (wide >> 1) + i, Y0 + 2, 1, 1, d(C[1])); } void lean; void c;
      }
    } };
}
/** broken concrete and plaster, grey with the brown of old dust in it */
const RUBBLE = Object.freeze([0x171615, 0x292724, 0x403c37, 0x5b564e, 0x7c766b, 0x9d9687]);
/** Rubble that comes down from a place: lumps, chips, and the cloud where they land. w: how wide. */
function rubble(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), x = o.x ?? 240, y = o.y ?? 50, n = o.n ?? 34, w = o.w ?? 50, seed = o.seed ?? 3, R = o.ramp ?? RUBBLE, floor = o.floor ?? L.ground;
  const S = Array.from({ length: n }, (_, i) => { const big = i % 6 === 0; return { x: x + (hash1(i, seed) - 0.5) * w, t: hash1(i, seed + 1) ** 1.6 * (o.over ?? 1.6), s: big ? 6 + Math.floor(7 * hash1(i, seed + 2) ** 2) : 1 + Math.floor(3.6 * hash1(i, seed + 2)), vx: (hash1(i, seed + 3) - 0.5) * 50, sp: (hash1(i, seed + 4) - 0.5) * 12, f: floor - Math.round(hash1(i, seed + 5) * 6) }; });
  const arts = S.map((q, i) => { const s = Math.max(1, Math.round(q.s * L.scale)); if (s < 3) return null; const w = Math.round(s * (1.1 + 0.6 * hash1(i, seed + 12))), h = Math.round(s * (0.62 + 0.25 * hash1(i, seed + 13))), m = 5 + (i % 3), E = Array.from({ length: m }, (_, n) => { const a = ((n + 0.6 * hash2(n, i, seed)) / m) * TAU, q = 0.78 + 0.22 * hash2(n, i, seed + 1); return [w / 2 + Math.cos(a) * w * 0.5 * q, h / 2 + Math.sin(a) * h * 0.5 * q]; });
    // (a lump has a broken top that catches the light and a side in shadow, with the edge between them)
    return createArt(w, h, w / 2, h / 2, (/** @type {any} */ a) => { const edge = 0.36 + 0.2 * hash1(i, seed + 14), tilt = (hash1(i, seed + 15) - 0.5) * 0.5; a.poly(E, R, (/** @type {number} */ u, /** @type {number} */ v) => (v < edge + (u - 0.5) * tilt ? 3.6 - u : 1.6 - u * 0.8), { cell: [2, 1], grain: 0.35 }); if (i % 4 === 0 && w > 7) a.line(w * 0.7, h * 0.5, w + 2, h * 0.2, 1, SET_RAMPS.RUST[3]); }, i); });
  return { reset() {}, update() {}, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const s = since(o, t); if (s < 0) return; const d = L.dye ?? ((/** @type {number} */ c) => c);
    S.forEach((q, i) => { const u = s - q.t; if (u < 0) return; const k = hop(u, { x: q.x, y, vx: q.vx, vy: 10, floor: q.f, e: 0.22 }), p = L.at(k.x, k.y, shot, r), T = Math.sqrt((2 * (q.f - y)) / 460); if (arts[i]) arts[i].draw(r, p.x, p.y - q.s * L.scale * 0.5, { a: k.rest ? 0 : q.sp * Math.min(u, T + 0.4), z: L.z - 0.001, dye: L.dye }); else r.batch.style({ z: L.z - 0.001, occ: 0, emis: 0 }).rect(p.x, p.y - 1, Math.max(1, Math.round(q.s * L.scale)), Math.max(1, Math.round(q.s * L.scale * 0.6)), d(R[2 + (i % 2)])); if (q.s > 4) puff(r, L, shot, { x: k.x, y: q.f, v: 190 }, u - T, seed + i, R); });
    cloud(r, roomOf(ctx, o), shot, x, floor - 2, -0.2, w, s - 0.55, seed, 0.9, SHEET[2]);
  } };
}
/** Dust that trickles from a ceiling in threads, when something heavy passes above. */
function dustfall(/** @type {any} */ ctx, /** @type {any} */ o) {
  const L = laneOf(ctx, o), x = o.x ?? 240, y = o.y ?? 30, w = o.w ?? 120, n = o.n ?? 5, seed = o.seed ?? 3, every = o.every ?? 7, R = o.ramp ?? SET_RAMPS.SAND;
  const S = roomOf(ctx, o); void L; void R;
  return { reset() {}, update() {}, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    if (!gate(o, t)) return;
    for (let j = 0; j < n; j++) { const c = t / every + hash1(j, seed), m = Math.floor(c), s = (c - m) * every; sift(r, S, shot, { x: x + (hash2(j, m, seed) - 0.5) * w, y, w: 4, n: 1, seed: seed + j * 7 + m * 53, over: 1.2 + hash2(j, m, seed + 1), dz: [0, 0] }, s, o.ramp ?? SHEET); }
  } };
}

// ================================================================================================================ a place in the room
/** The moment of an event. when: 2.4 = two fifths into paragraph 2, or { p, f }, or { s: seconds of the chapter }; else the start of its `p`. @param {any} ctx @param {any} o */
export function momentOf(ctx, o) {
  const w = o.when; if (w === undefined || w === null) return o.t0 ?? 0;
  if (typeof w === 'object') return w.s !== undefined ? w.s : ctx.clock ? ctx.clock.at(w.p, w.f ?? 0) : 0;
  return ctx.clock ? ctx.clock.at(w) : w;
}
/** what lamps of the place have gone out, by group: lights_fail tells, whoever stands far from the hero's lane asks @type {WeakMap<object, Map<string, number>>} */
const DIMMED = new WeakMap();
/**
 * Space round a thing: any point as px of the picture. x: px of the hero's lane, y: row there, dz: metres behind (+) or before (-) the lane of the thing.
 * M: px a metre has on the hero's lane. gleam(x, y, dz): what the baked lamps give a thing that far back, as `emis` (the live lamps reach only the hero's lane).
 * @param {any} ctx @param {any} o
 */
export function roomOf(ctx, o = {}) {
  const sp = ctx.space ?? null, g = ctx.ground ?? 216, W = ctx.W ?? 480, d0 = o.depth ?? 0, lane = sp ? sp.lane : 8, M = sp ? sp.ppm : PPM, hz = sp ? sp.horizon : g - 58; /** @type {Map<number, any>} */ const lanes = new Map();
  const laneZ = (/** @type {number} */ dz) => { const k = Math.round(dz * 20); let q = lanes.get(k); if (!q) { const d = d0 + k / 20, far = Math.max(0.6, lane + d); q = { far, k: lane / far, z: (o.zo ?? 0) + (o.z ?? (sp ? sp.laneAt(far).z : d < 0 ? Math.max(0.24, Z.ACTOR + d * 0.03) : Math.min(Z.WALL - 0.015, Z.ACTOR + d * 0.006))) }; lanes.set(k, q); } return q; };
  const dye = dyer({ silhouette: o.silhouette ?? false, haze: o.haze });
  return { M, g: 9.81 * M, lane, hz, d0, ground: g, dye, sp, zAt: (/** @type {number} */ dz) => laneZ(dz).z, kAt: (/** @type {number} */ dz) => laneZ(dz).k,
    /** @param {number} x @param {number} y @param {number} dz @param {any} shot @param {any} r */
    at(x, y, dz, shot, r) {
      const cx = shot?.camX ?? r?.camera?.x ?? 0, cy = shot?.camY ?? r?.camera?.y ?? 0, q = laneZ(dz), far = Math.max(0.6, lane + d0 + dz), k = lane / far;
      if (sp) { const p = sp.project(x / M, (g - y) / M, far, cx, cy); return { x: p.x, y: p.y, k, z: q.z }; }
      return { x: cx + W / 2 + (x - cx - W / 2) * k, y: hz + (y - hz) * k, k, z: q.z };
    },
    gleam(/** @type {number} */ x, /** @type {number} */ y, dz = 0) {
      if (!sp || d0 + dz < 0.25) return 0; let sum = 0; const X = x / M, Y = (g - y) / M, F = lane + d0 + dz, dim = DIMMED.get(sp);
      for (const l of sp.lampsList) { if (l.kind === 'sun') { sum += l.k * 0.4; continue; } const D = Math.hypot(l.x - X, l.y - Y, l.z - F); if (D >= l.r) continue; const q = 1 - (D / l.r) ** 2; sum += l.k * ((2.6 * 0.55 * q * q) / (1 + (D * D) / (l.r * l.r * 0.07)) + 0.16 * q * q) * (l.kind === 'down' && l.y - Y < D * 0.5 ? 0.1 : 1) * (dim?.get(l.group) ?? 1); }
      return Math.min(56, Math.round(Math.min(0.9, sum) * 8) * 8);
    } };
}
/** the dark a thing lays on the floor right under it @param {any} r @param {number} x @param {number} y @param {number} w @param {number} z @param {number} [a] */
export function contact(r, x, y, w, z, a = 0.5) {
  if (!r.fx || w < 2) return; r.fx.style({ blend: 'alpha', lit: false, gain: 1, z: z + 0.001, on: null, air: false });
  const X = Math.round(x), Y = Math.round(y), H = Math.round(w / 2); r.fx.rect(X - H, Y - 1, H * 2, 2, 0x04060a, a); r.fx.rect(X - Math.round(H * 0.8), Y + 1, Math.round(H * 1.6), 1, 0x04060a, a * 0.6);
}
/** the picture jumps when something heavy lands: whole px, gone in a third of a second @param {any} r @param {any} o @param {number} age @param {number} k px */
function jolt(r, o, age, k) { if (o.shake === false || age < 0 || age > 0.36 || !r.setScreenShake) return; const f = Math.floor(age * 30), a = k * (1 - age / 0.36); r.setScreenShake(Math.round(a * 0.5 * (f % 2 ? -1 : 1)), Math.round(a * (f % 3 === 0 ? 1 : f % 3 === 1 ? -0.7 : 0.3))); }
/** the knobs of a volume of dots, and the ones every other kit expects to find again */
const PLAIN = { levels: 3, cell: 24, grain: 0.6, streaks: 0, edge: 0.5, dither: 0.25, shade: 0, core: 0, turn: 0 };
/** draw soft volumes with knobs of their own, and put the common ones back @param {any} r @param {any} style @param {any} knobs @param {() => void} f */
export function volume(r, style, knobs, f) { if (!r.fx?.plume) return; r.fx.style({ blend: 'alpha', lit: false, gain: 1, on: null, air: true, ...style }); r.fx.veilStyle?.({ ...PLAIN, ...knobs }); f(); r.fx.veilStyle?.(PLAIN); }
const SIFT = { levels: 3, cell: [3, 15], grain: 0.95, edge: 1, dither: 0.45 };
/** Dust that pours out of a crack overhead: a thin thread of powder, dense where it leaves, wider and thinner the longer it falls, that tears off at the top when
 * the crack has run dry; a few crumbs fall ahead of it, each at its own depth and on its own row of the floor.
 * @param {any} r @param {any} S roomOf() @param {any} shot @param {{ x: number, y: number, w: number, n: number, seed: number, over?: number, dz?: [number, number] }} q @param {number} age @param {ArrayLike<number>} R */
function sift(r, S, shot, q, age, R) {
  if (age < 0) return; const over = q.over ?? 2.2, [z0, z1] = q.dz ?? [-1.2, 1.8], d = S.dye ?? ((/** @type {number} */ c) => c), H = S.ground - q.y;
  for (let j = 0; j < q.n; j++) {
    const wait = hash1(j, q.seed) ** 2 * 0.9, run = over * (0.25 + 0.75 * hash1(j, q.seed + 1)), X0 = q.x + (hash1(j, q.seed + 2) - 0.5) * q.w, dz = z0 + (z1 - z0) * hash1(j, q.seed + 3), m = 5 + Math.floor(9 * hash1(j, q.seed + 4)), fat = 0.5 + hash1(j, q.seed + 9) ** 2, s = age - wait; if (s < 0) continue;
    // (powder is held by the air: it leaves fast and then sinks at a walk; the crumbs are heavy and fall freely)
    const fell = (/** @type {number} */ u) => (u <= 0 ? 0 : S.M * (2.1 * u - 0.9 * (1 - Math.exp(-u * 2.3)))), low = fell(s), high = fell(s - run), gl = S.gleam(X0, q.y + 40, dz), tone = R[clamp(1 + Math.round(gl / 20), 1, 3)], old = clamp((s - run) / 1.9, 0, 1);
    if (high < H && old < 1) { const sway = 3 * Math.sin(j * 2.3 + s * 0.6), a = S.at(X0 + sway * old, q.y + high, dz, shot, r), b = S.at(X0 + sway, Math.min(S.ground, q.y + low), dz, shot, r), k = a.k * (S.M / 38) * fat;
      volume(r, { z: a.z }, { ...SIFT, cell: [Math.max(3, Math.round(3 * k)), 22] }, () => r.fx.plume(Math.round(a.x), Math.round(a.y), Math.round(b.x), Math.round(b.y), (1.8 + 5 * old) * k, (3 + 13 * Math.min(1, low / H)) * k, d(tone), clamp(0.8 * fat ** 0.5 * (1 - old) ** 1.5, 0, 0.8), sway * 0.6, 0.9, j * 31, -Math.round(low * 0.8) + j * 57)); }
    for (let i = 0; i < m; i++) {
      const u = s - run * (i / m) ** 1.5 * 0.8; if (u < 0) continue; const f = 0.5 * S.g * u * u * (0.5 + 0.3 * hash2(i, j, q.seed + 5)), Y = q.y + f; if (Y > S.ground + 1) continue;
      const p = S.at(X0 + (hash2(i, j, q.seed + 6) - 0.5) * (2 + f * 0.05), Y, dz, shot, r), big = hash2(i, j, q.seed + 7) > 0.72; r.batch.style({ z: p.z, occ: 0, emis: 0 }).rect(Math.round(p.x), Math.round(p.y), big && p.k > 0.8 ? 2 : 1, u > 0.25 ? 2 : 1, d(R[big ? 2 : 1]));
    }
  }
}
/** a cloud of dust that a blow throws out along the floor and that hangs for seconds @param {any} r @param {any} S @param {any} shot @param {number} x @param {number} y @param {number} dz @param {number} w px it is wide where it is born @param {number} age @param {number} seed @param {number} k @param {number} c */
function cloud(r, S, shot, x, y, dz, w, age, seed, k, c) {
  if (age < 0 || age > 5 || !r.fx) return; const out = 1 - Math.exp(-age * 2.6), n = 6, c2 = shadeOf(c, 3 - Math.round(Math.min(40, S.gleam(x, y - 20, dz + 0.3)) / 14)); r.fx.style({ blend: 'alpha', lit: false, gain: 1, z: S.zAt(dz - 0.1), on: null, air: true }); r.fx.veilStyle?.({ ...PLAIN, cell: [17, 9], grain: 0.85, edge: 0.8, shade: 0.3 });
  for (let i = 0; i < n; i++) { const u = (i + 0.5) / n - 0.5, q = hash1(i, seed), p = S.at(x + u * (w + 60 * out * k) + (q - 0.5) * 10, y - (3 + 20 * q * k) * out - age * 3, dz, shot, r), R = (7 + 17 * out * (0.6 + 0.6 * q)) * k * p.k; r.fx.veil(Math.round(p.x), Math.round(p.y), Math.round(R * (1.5 + q)), Math.round(R * (0.55 + 0.35 * q)), c2, clamp(0.85 * k * smooth(age * 9) * (1 - age / 5) ** 1.6, 0, 0.9), i * 41 + Math.round(age * 7), i * 23 - Math.round(age * 4)); }
  r.fx.veilStyle?.(PLAIN);
}
/** a table of something worked out tick by tick, read at any time @param {number} secs @param {(dt: number, t: number) => number} step @param {number} first */
function tableOf(secs, step, first) { const n = Math.ceil(secs * 60) + 1, T = new Float32Array(n); T[0] = first; for (let i = 1; i < n; i++) for (let q = 0; q < 4; q++) T[i] = step(1 / 240, (i - 1 + q / 4) / 60); return (/** @type {number} */ t) => { const u = clamp(t * 60, 0, n - 1), i = Math.min(n - 2, u | 0); return T[i] + (T[i + 1] - T[i]) * (u - i); }; }
/**
 * A box that is tipped over its lower edge: it rocks, hangs on its balance, goes, lands on its side and jumps once more. h, w in metres, M the mass does not matter.
 * @returns {{ at: (s: number) => number, hit: number, secs: number }} angle from upright, seconds of the landing
 */
function topple(/** @type {number} */ h, /** @type {number} */ w, /** @type {number} */ lead) {
  const r = Math.hypot(h, w) / 2, al = Math.atan(w / h), W2 = (0.75 * 9.81) / r; let a = 0, v = 0, hit = 0;
  const push = (/** @type {number} */ t) => { const u = t / lead; return al * (u < 0.3 ? 0.16 * smooth(u / 0.15) * (1 - smooth((u - 0.15) / 0.15)) : u < 0.62 ? 0.34 * smooth((u - 0.3) / 0.16) * (1 - smooth((u - 0.47) / 0.15)) : 1.03 * smooth((u - 0.62) / 0.38)); };
  const at = tableOf(lead + 5, (dt, t) => { if (t < lead) { const b = push(t + dt); v = Math.max(0.12, (b - a) / dt); a = b; return a; } v += W2 * Math.sin(Math.max(0.02, a - al)) * dt * (a < al && v < 0 ? 0 : 1); a += v * dt; if (a > Math.PI / 2) { a = Math.PI / 2; if (!hit) hit = t; v = v > 0.5 ? -v * 0.2 : 0; } return a; }, 0);
  return { at, hit, secs: lead + 5 };
}

// ================================================================================================================ things that act by themselves
const SPINES = [SET_RAMPS.OXBLOOD, SET_RAMPS.NAVY, SET_RAMPS.GREEN, SET_RAMPS.SOIL, SET_RAMPS.STEEL, BRONZE, SET_RAMPS.SEPIA, SLATE];
/** paper that lies in lamp light without burning a hole into the picture */
/** old window glass: grey green, never the blue of water */
const PANE = Object.freeze([0x0d1315, 0x182226, 0x27353a, 0x3c4f54, 0x5b7176, 0x869b9d, 0xc0cecb]);
const SHEET = Object.freeze([0x35322b, 0x57513f, 0x7a725c, 0x90876f, 0xa59c84]);
/** planks without a dither: one plain tone, long streaks along the grain, darker ones more often near the edges where hands and boots go */
function planks(/** @type {any} */ a, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {any} */ R, /** @type {number} */ c, /** @type {number} */ seed, k = 1) {
  a.rect(x, y, w, h, R[c]); for (let i = 0; i < w; i++) for (let j = 0, v = Math.floor(9 * hash2(i, 0, seed)); v < h; j++) { const l = 4 + Math.floor(22 * hash2(i, j, seed + 1)), q = hash2(i, j, seed + 2); if (q < 0.26 * k) a.rect(x + i, y + v, 1, Math.min(l, h - v), R[q < 0.17 * k ? Math.max(0, c - 1) : c + 1]); v += l + 3 + Math.floor(9 * hash2(i, j, seed + 3)); }
}
/**
 * A bookcase that goes over by itself and throws out what stands in it. x: its middle, dir: the side it falls to (1: right), h w: metres, when: the first tremble
 * (it lies about 2.6 s later; cues tell when). books: how many fly.
 */
function shelf_fall(/** @type {any} */ ctx, /** @type {any} */ o) {
  const S = roomOf(ctx, o), M = S.M, h = o.h ?? 2, w = o.w ?? 0.92, T0 = momentOf(ctx, o), seed = o.seed ?? 3, dir = o.dir ?? 1, lead = o.lead ?? 1.9, F = topple(h, w, lead), k0 = S.kAt(0), W = Math.round(w * M * k0), H = Math.round(h * M * k0), x = o.x ?? 240, R = o.ramp ?? TIMBER, px = M * k0, side = Math.max(3, Math.round(0.11 * px)), rows = o.rows ?? 5, t = Math.max(2, Math.round(0.03 * px));
  /** @type {{ x: number, y: number, w: number, h: number, c: any, tone: number, j: number, rel: number, fly: boolean }[]} */ const B = [];
  const level = (/** @type {number} */ j) => Math.round(H - t * 2 - j * ((H - t * 3) / rows));                // the board a row stands on, from the top of the picture
  for (let j = 0; j < rows; j++) { let u = t + 1, i = 0; const room = Math.round((H - t * 3) / rows) - t - 1; while (u < W - t - 2) { const q = hash2(i, j, seed), q2 = hash2(i, j, seed + 1), bw = Math.max(2, Math.round((0.045 + 0.04 * q) * px)), bh = Math.round(room * (0.62 + 0.34 * q2)); if (q > 0.86) { u += bw * 2; i++; continue; } if (u + bw > W - t - 1) break; B.push({ x: u, y: level(j) - bh, w: bw, h: bh, c: SPINES[Math.floor(hash2(i, j, seed + 2) ** 1.4 * SPINES.length)], tone: hash2(i, j, seed + 3) > 0.55 ? 2 : 1, j, rel: 0, fly: false }); u += bw + (q2 > 0.8 ? 1 : 0); i++; } }
  const many = Math.min(o.books ?? 34, B.length), order = B.map((_, i) => i).sort((a, b) => hash1(a, seed + 9) - 0.16 * B[a].j - hash1(b, seed + 9) + 0.16 * B[b].j).slice(0, many); order.forEach((i, n) => { B[i].fly = true; B[i].rel = F.hit - 0.62 + 0.66 * (n / many) ** 0.8; });
  const spine = (/** @type {any} */ a, /** @type {any} */ b, x = b.x) => { const k = b.tone; a.rect(x, b.y, b.w, b.h, b.c[k]).rect(x, b.y, 1, b.h, b.c[k + 1]).rect(x + b.w - 1, b.y + 1, 1, b.h - 1, b.c[k - 1]); if (b.h > 7 && b.w > 2) a.rect(x, b.y + 2, b.w, 1, b.c[b.tone === 2 ? 4 : 0]); };
  // the case: a dark back, boards that are lit on their edge, the far cheek, and one thing that is no book
  // (slid 0..1: on their side the books that stay have gone down to the lower cheek)
  const low = B.map((b) => { let u = 0; for (const q of B) if (q.j === b.j && !q.fly && (dir > 0 ? q.x > b.x : q.x < b.x)) u += q.w; return dir > 0 ? W - t - u - b.w : t + u; });
  const face = (/** @type {boolean} */ full, slid = 0) => createArt(W + side, H, dir > 0 ? W : 0, H, (/** @type {any} */ a) => {
    planks(a, 0, 0, W, H, R, 1, seed, 0.3); planks(a, W, 2, side, H - 2, R, 2, seed + 1);
    B.forEach((b, i) => { if (full || !b.fly) spine(a, b, Math.round(b.x + (low[i] - b.x) * slid)); });
    for (let j = 0; j <= rows; j++) { const y = j === rows ? 0 : level(j); a.mass(0, y, W, t, R, 3.8, { cell: [7, 1], grain: 0.5 }).rect(t, y + t, W - t * 2, 1, R[0]); }
    a.mass(0, 0, t, H, R, 3.9, { cell: [1, 6], grain: 0.5 }).mass(W - t, 0, t, H, R, 2.6, { cell: [1, 6], grain: 0.4 }).rect(0, 0, W, 1, R[5]).rect(0, H - t, W, t, R[2]);
    const y = level(2); a.rect(W * 0.62, y - 7, 6, 7, TIMBER[0]).rect(W * 0.62 + 1, y - 6, 4, 5, SHEET[1]).rect(W * 0.62 + 2, y - 5, 2, 2, SHEET[3]);       // (a photograph in a frame, turned to the room)
  }, seed);
  const before = face(true), after = [0, 0.15, 0.45, 0.8, 1].map((q) => face(false, q)), flat = order.map((i, n) => createArt(Math.max(4, Math.round(0.2 * px)), Math.max(2, Math.round(0.05 * px)), Math.round(0.1 * px), Math.round(0.025 * px), (/** @type {any} */ a) => book(a, a.w, a.h, B[i].c), n));
  // where a book is when it leaves the case: the case turns round its lower corner on the side it falls to
  const px0 = x + (dir * w * M) / 2, spot = (/** @type {any} */ b, /** @type {number} */ s) => { const a = F.at(s) * dir, lx = (b.x + b.w / 2 - (dir > 0 ? W : 0)) / k0, ly = (b.y + b.h / 2 - H) / k0; return [px0 + lx * Math.cos(a) - ly * Math.sin(a), S.ground + lx * Math.sin(a) + ly * Math.cos(a)]; };
  const fly = order.map((i, n) => { const b = B[i], p = spot(b, b.rel), q = spot(b, b.rel + 1 / 60); return { b, p, n, vx: (q[0] - p[0]) * 60 * 0.55 + (hash1(i, 21) - 0.5) * 50, vy: (q[1] - p[1]) * 60 * 0.4 - 30 * hash1(i, 22), dz: -0.2 - 1.15 * hash1(i, 23) ** 1.5, sp: (hash1(i, 24) - 0.5) * 16, lie: (hash1(i, 25) - 0.5) * 0.5, open: hash1(i, 26) > 0.62, up: hash1(i, 27) > 0.7 ? 2 : 0, skew: hash1(i, 28) > 0.5 ? 1 : -1, bw: 0.19 + 0.1 * hash1(i, 29) }; });
  const gl = S.gleam(x, S.ground - h * M * 0.5), L = { at: (/** @type {number} */ X, /** @type {number} */ Y, /** @type {any} */ shot, /** @type {any} */ r) => { const p = S.at(X, Y, -0.1, shot, r); return { x: Math.round(p.x), y: Math.round(p.y) }; }, dye: S.dye, z: S.zAt(-0.1), scale: k0 };
  return { cues: [{ t: T0 + lead * 0.12, sound: 'wood_creak' }, { t: T0 + lead * 0.45, sound: 'wood_creak' }, { t: T0 + F.hit, sound: 'shelf_crash' }], reset() {}, update() {},
    draw(/** @type {any} */ r, /** @type {number} */ T, /** @type {any} */ shot) {
      const s = T - T0, a = s <= 0 ? 0 : F.at(s), p = S.at(px0, S.ground, 0, shot, r), z = S.zAt(0), tremble = s > lead * 0.5 && s < lead * 0.66 ? Math.round(Math.sin(s * 70)) : 0;
      const len = a < 0.1 ? W : Math.round(W * Math.cos(a) + H * Math.sin(a)); contact(r, p.x + (dir > 0 ? -W * Math.cos(a) + H * Math.sin(a) : W * Math.cos(a) - H * Math.sin(a)) / 2, p.y, len + 4, z, 0.55);
      const art = s < F.hit - 0.62 ? before : after[clamp(Math.floor((s - F.hit + 0.5) / 0.1), 0, 4)];
      art.draw(r, p.x + tremble, p.y, { a: a * dir, steps: 360, z, dye: S.dye, lift: gl });
      fly.forEach((f, i) => {
        const u = s - f.b.rel; if (s < F.hit - 0.62) return;
        if (u < 0) { const q = spot(f.b, s), e = S.at(q[0], q[1], 0, shot, r); flat[i].draw(r, e.x, e.y, { a: a * dir + Math.PI / 2, steps: 96, z: z - 0.002, dye: S.dye, lift: gl }); return; }
        const q = hop(u, { x: f.p[0], y: f.p[1], vx: f.vx, vy: f.vy, floor: S.ground - 1, e: 0.18, g: S.g }), e = S.at(q.x, q.y, f.dz * smooth(u * 3), shot, r), fall = (-f.vy + Math.sqrt(f.vy * f.vy + 2 * S.g * Math.max(0, S.ground - f.p[1]))) / S.g, turn = u < fall ? a * dir + Math.PI / 2 + f.sp * u : f.lie * (1 - smooth((u - fall) * 5)) + Math.PI * Math.round((a * dir + Math.PI / 2 + f.sp * fall) / Math.PI);
        if (q.rest) { // (from above: a cover with its light edge, the pages, the shadow; or wide open, face up or face down)
          const c = S.dye ?? ((/** @type {number} */ v) => v), m = e.k * M, X = Math.round(e.x), Y = Math.round(e.y) - Math.round(f.up * e.k), C = f.b.c, W2 = Math.max(4, Math.round(f.bw * m)), D2 = Math.max(2, Math.round(0.065 * m)), b = r.batch.style({ z: e.z, occ: 0, emis: gl }), x1 = X - (W2 >> 1);
          b.rect(x1 - 1, Y, W2 + 2, 1, c(SET_RAMPS.INK[0]));
          if (f.open) { const h2 = Math.max(3, W2 >> 1) + 1, P = i % 3 ? SHEET : null; for (let y = 0; y <= D2; y++) { const o2 = Math.round(y * 0.6) * f.skew; b.rect(X - h2 + o2, Y - y, h2, 1, c(P ? P[y ? 3 : 1] : C[y ? 3 : 1])).rect(X + 1 + o2, Y - y, h2, 1, c(P ? P[y ? 2 : 1] : C[y ? 2 : 1])); } b.rect(X - h2 + 2, Y - D2, h2 - 2, 1, c(P ? SHEET[4] : C[4])).rect(X, Y - D2 + 1, 1, D2, c(P ? SHEET[0] : C[0])); return; }
          for (let y = 0; y < D2; y++) b.rect(x1 + Math.round(y * 0.7) * f.skew, Y - 1 - 2 - y, W2, 1, c(C[y === D2 - 1 ? f.b.tone + 2 : f.b.tone + 1])); b.rect(x1, Y - 2, W2, 1, c(SHEET[2])).rect(x1, Y - 1, W2, 1, c(C[Math.max(0, f.b.tone - 1)])).rect(f.skew > 0 ? x1 : x1 + W2 - 1, Y - 2, 1, 1, c(C[1])); return; }
        flat[i].draw(r, e.x, e.y - 1, { a: turn, steps: 48, z: e.z, dye: S.dye, lift: gl });
      });
      const age = s - F.hit; if (age > 0) { const X = px0 + (dir * h * M) / 2; for (let i = 0; i < 4; i++) puff(r, L, shot, { x: px0 + dir * h * M * (0.15 + 0.28 * i), y: S.ground, v: 170 + 60 * i }, age - 0.02 * i, seed + i * 7, SET_RAMPS.SAND); cloud(r, S, shot, X, S.ground - 2, -0.3, h * M, age, seed, 1, SHEET[3]); jolt(r, o, age, 4); }
    } };
}

/** A chair that leans, thinks better of it, and goes over backwards. dir: the side its back is at · pull: px it is dragged first */
function chair_tip(/** @type {any} */ ctx, /** @type {any} */ o) {
  const S = roomOf(ctx, o), M = S.M, k = S.kAt(0), px = M * k, T0 = momentOf(ctx, o), dir = o.dir ?? 1, x = o.x ?? 240, R = o.ramp ?? TIMBER, seed = o.seed ?? 3, lead = o.lead ?? 1.5, pull = o.pull ?? 10, F = topple(0.95, 0.42, lead), W = Math.round(0.44 * px), H = Math.round(0.95 * px), e = Math.max(1, Math.round(0.035 * px)), deep = Math.max(2, Math.round(0.1 * px)), sit = Math.round(H * 0.5);
  // seen from the side, a little from the front: two cheeks, the far one darker and higher; the back leans, the seat is worn
  const art = createArt(W + deep + 4, H + 2, W + 1, H + 2, (/** @type {any} */ a) => {
    const leg = (/** @type {number} */ ox, /** @type {number} */ oy, /** @type {number} */ c) => { a.line(W - 1 + ox, sit - oy, W + ox, H + 1 - oy, e, R[c]); a.line(2 + ox, sit - oy, 1 + ox, H + 1 - oy, e, R[c]); a.line(2 + ox, H * 0.78 - oy, W - 1 + ox, H * 0.78 - oy, 1, R[c]); a.line(W - 1 + ox, sit - oy, W + 1 + ox - 1, 1 + deep - oy, e + 1, R[c]); };
    leg(deep, deep, 2); for (const v of [0.08, 0.2, 0.33]) a.line(W, H * v + deep, W + deep, H * v, v < 0.1 ? 3 : 1, R[v < 0.1 ? 4 : 3]);
    a.poly([[0, sit], [deep, sit - deep], [W + deep, sit - deep], [W, sit]], R, 4.4, { cell: [4, 1], grain: 0.6 }); a.rect(0, sit, W, Math.max(1, e), R[2]); leg(0, 0, 4); a.px(W * 0.4, sit - 1, R[2]).px(W * 0.5, sit - 2, R[2]);
  }, seed), gl = S.gleam(x, S.ground - 20), drag = (/** @type {number} */ s) => pull * (smooth(s / 0.5) * 0.45 + smooth((s - lead * 0.55) / 0.3) * 0.55), L = { at: (/** @type {number} */ X, /** @type {number} */ Y, /** @type {any} */ shot, /** @type {any} */ r) => { const p = S.at(X, Y, 0, shot, r); return { x: Math.round(p.x), y: Math.round(p.y) }; }, dye: S.dye, z: S.zAt(0), scale: k };
  return { cues: [{ t: T0, sound: 'chair_scrape' }, { t: T0 + F.hit, sound: 'chair_fall' }], reset() {}, update() {}, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const s = t - T0, a = s <= 0 ? 0 : F.at(s), X = x + dir * (0.22 * M + (s > 0 ? drag(s) : 0)), p = S.at(X, S.ground, 0, shot, r); contact(r, p.x - dir * (W / 2) * Math.cos(a) + dir * (H / 2) * Math.sin(a), p.y, W + Math.sin(a) * (H - W) + 4, p.z, 0.45);
    art.draw(r, p.x, p.y, { dir, a: a * dir, steps: 360, z: p.z, dye: S.dye, lift: gl }); const g = s - F.hit; if (g > 0) { puff(r, L, shot, { x: X + dir * 0.8 * M, y: S.ground, v: 110 }, g, seed, SET_RAMPS.SAND); jolt(r, o, g, 1.6); }
  } };
}

/**
 * A chandelier (or thing: 'shade', a lamp of a works) whose chain gives way. y: the row of the ceiling, len: px of chain. when: the first link breaks; it falls
 * `lead` (1.5) s later. Its light goes with it; the chain whips about over an empty place.
 */
function lamp_drop(/** @type {any} */ ctx, /** @type {any} */ o) {
  const S = roomOf(ctx, o), M = S.M, k = S.kAt(0), px = M * k, T0 = momentOf(ctx, o), lead = o.lead ?? 1.5, seed = o.seed ?? 3, x = o.x ?? 240, y = o.y ?? 40, len = o.len ?? 34, big = (o.thing ?? 'chandelier') === 'chandelier', w = (big ? 1.25 : 0.7) * (o.scale ?? 1), hh = (big ? 0.72 : 0.34) * (o.scale ?? 1), W = Math.round(w * px), H = Math.round(hh * px), R = o.ramp ?? (big ? BRONZE : SET_RAMPS.GREEN), G2 = GLOW;
  const arms = [-1, -0.62, -0.2, 0.28, 0.66, 1];
  const art = createArt(W + 4, H + 4, W / 2 + 2, 0, (/** @type {any} */ a) => {
    const c = W / 2 + 2; if (!big) { a.rect(c - 1, 0, 3, 3, R[3]); a.poly([[c - W * 0.14, 2], [c + W * 0.14, 2], [c + W / 2, H], [c - W / 2, H]], R, (/** @type {number} */ u, /** @type {number} */ v) => 4.2 - u * 2.8 - v * 0.4, { grain: 0.5 }); a.rect(c - W / 2, H, W, 1, R[1]); a.glow(150).rect(c - 2, H, 5, 3, G2[2]).glow(0); return; }
    const ring = H * 0.62; a.rect(c - 1, 0, 2, ring, R[3]).disc(c, H * 0.2, 2.5, 3, R, 4).disc(c, ring + 1, 4, 5, R, (/** @type {number} */ u, /** @type {number} */ v) => 4.5 - v * 3);
    for (const q of [-1, 1]) for (let i = 0; i < 5; i++) { const u = i / 5; a.line(c + q * u * W * 0.44, H * 0.16 + u * (ring - H * 0.16) * (0.4 + 0.6 * u), c + q * (u + 0.2) * W * 0.44, H * 0.16 + (u + 0.2) * (ring - H * 0.16) * (0.4 + 0.6 * (u + 0.2)), 1, R[3]); }
    // the ring is an ellipse seen from below: the far half darker; arms of different reach, a candle on each, one of them out
    for (let i = 0; i < 64; i++) { const v = (i / 64) * TAU; a.px(c + Math.cos(v) * W * 0.47, ring + Math.sin(v) * H * 0.1, R[Math.sin(v) > 0 ? 5 : 2]); }
    arms.forEach((q, i) => { const X = c + q * W * 0.46, Y = ring + (i % 2 ? -H * 0.08 : H * 0.08); a.rect(X - 1, Y - 1, 3, 1, R[5]).rect(X, Y - 5, 1, 4, SHEET[3]); if (i !== 4) a.glow(175).rect(X, Y - 7, 1, 2, G2[3]).glow(0); a.rect(X, Y + 1, 1, 2 + (i % 3), PANE[6]); });
    for (let i = 0; i < 9; i++) { const q = (i / 8 - 0.5) * 2, l = 2 + Math.round((1 - q * q) * H * 0.2); a.rect(c + q * W * 0.3, ring + 3, 1, l, PANE[i % 2 ? 6 : 5]); } a.rect(c, ring + 6, 1, H * 0.24, PANE[6]);
  }, seed);
  const wreck = createArt(W + 10, Math.round(H * 0.5) + 2, W / 2 + 5, Math.round(H * 0.5) + 1, (/** @type {any} */ a) => { const c = a.w / 2, b = a.h; if (!big) { a.poly([[2, b], [W * 0.18, b * 0.3], [W * 0.62, b * 0.1], [W * 0.9, b * 0.45], [W, b]], R, (/** @type {number} */ u, /** @type {number} */ v) => 3.6 - u * 2, { grain: 0.7 }); return; } for (let i = 0; i < 60; i++) { const v = (i / 60) * TAU; a.px(c + Math.cos(v) * W * 0.48, b - 4 + Math.sin(v) * 3 - (Math.cos(v) > 0.3 ? 2 : 0), R[Math.sin(v) > 0 ? 5 : 2]); } a.line(c - 2, b - 4, c + W * 0.16, 1, 2, R[3]); [-0.9, -0.5, -0.1, 0.35, 0.8].forEach((q, i) => a.line(c + q * W * 0.3, b - 4, c + q * W * 0.5, b - 5 - (i * 7) % 6, 1, R[i % 2 ? 4 : 3])); }, seed + 1);
  const chain = (/** @type {any} */ r, /** @type {any} */ a, /** @type {any} */ b, /** @type {number} */ z) => { const n = Math.max(1, Math.round(Math.hypot(b.x - a.x, b.y - a.y))), d = S.dye ?? ((/** @type {number} */ c) => c), q = r.batch.style({ z: z + 0.002, occ: 0, emis: 0 }); for (let i = 0; i < n; i += 1) q.rect(Math.round(a.x + ((b.x - a.x) * i) / n) - (i % 4 < 2 ? 0 : 0), Math.round(a.y + ((b.y - a.y) * i) / n), i % 4 === 1 ? 2 : 1, 1, d(R[i % 4 < 2 ? 4 : 2])); };
  const bottom = y + len + hh * M, tf = Math.sqrt((2 * (S.ground - bottom)) / S.g), bits = Array.from({ length: big ? 34 : 16 }, (_, i) => ({ x: x + (hash1(i, seed) - 0.5) * w * M, vx: (hash1(i, seed + 1) - 0.5) * 190, vy: -30 - 110 * hash1(i, seed + 2), dz: -0.9 + 1.5 * hash1(i, seed + 3), c: hash1(i, seed + 4), s: hash1(i, seed + 5) > 0.7 ? 2 : 1 })), gl = S.gleam(x, y + len);
  const sway = (/** @type {number} */ s) => 0.02 * Math.sin(s * 2.4) + (s > 0 ? 0.11 * Math.exp(-s * 0.5) * Math.sin(s * 7) : 0);
  return { cues: [{ t: T0, sound: 'chain_snap' }, { t: T0 + lead, sound: 'chain_snap' }, { t: T0 + lead + tf, sound: 'chandelier_crash' }], reset() {}, update() {}, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const s = t - T0, u = s - lead, hit = u - tf, top = S.at(x, y, 0, shot, r), z = top.z, drop = s > 0 && u < 0 ? 5 * smooth(s / 0.06) + 2 * smooth((s - lead * 0.6) / 0.05) : 0, lean = (s > 0 ? 0.17 * smooth(s / 0.12) + 0.05 * smooth((s - lead * 0.6) / 0.06) : 0), a = sway(s);
    r.batch.style({ z: z + 0.003, occ: 0, emis: 0 }).rect(Math.round(top.x) - 4, Math.round(top.y) - 1, 9, 2, (S.dye ?? ((/** @type {number} */ c) => c))(R[2]));
    if (u < 0) { const e = S.at(x + Math.sin(a) * len, y + Math.cos(a) * len + drop, 0, shot, r); chain(r, top, e, z); art.draw(r, e.x, e.y, { a: -a + lean, steps: 360, z, dye: S.dye, lift: gl, dim: s > 0 && hash1(Math.floor(s * 14), 5) > 0.62 ? 0.35 : 1 }); }
    else { const e = S.at(x + Math.sin(0.9 * Math.exp(-u * 0.55) * Math.cos(u * 8)) * len * 0.45, y + Math.cos(0.9 * Math.exp(-u * 0.55)) * len * 0.45, 0, shot, r); chain(r, top, e, z);
      if (hit < 0) { const q = S.at(x + Math.sin(a) * len, y + len + drop + 0.5 * S.g * u * u, 0, shot, r); art.draw(r, q.x, q.y, { a: lean + u * 0.35, steps: 360, z, dye: S.dye, dim: u > 0.1 ? 0.2 : 0.7, lift: gl }); }
      else { const q = S.at(x, S.ground, 0, shot, r), jump = Math.round(Math.max(0, 7 * (hit / 0.12) * (1 - hit / 0.24))); contact(r, q.x, q.y, W + 8, z, 0.5); wreck.draw(r, q.x, q.y - (hit < 0.24 ? jump : 0), { z: z - 0.001, dye: S.dye, lift: gl }); } }
    const d = S.dye ?? ((/** @type {number} */ c) => c); if (hit > 0) for (const b of bits) { const q = hop(hit, { x: b.x, y: S.ground - 4, vx: b.vx, vy: b.vy, floor: S.ground - 1, e: 0.34, g: S.g }), p = S.at(q.x, q.y, b.dz * smooth(hit * 2.4), shot, r), on = q.rest && Math.sin(t * 1.7 + b.c * 40) > 0.94; r.batch.style({ z: p.z, occ: 0, emis: on ? 40 : gl }).rect(Math.round(p.x), Math.round(p.y) - 1, b.s, q.rest ? 1 : b.s, d(PANE[on ? 6 : b.c > 0.5 ? 5 : 4])); }
    if (hit > 0) { const L = { at: (/** @type {number} */ X, /** @type {number} */ Y) => { const p = S.at(X, Y, -0.1, shot, r); return { x: Math.round(p.x), y: Math.round(p.y) }; }, dye: S.dye, z: S.zAt(-0.1), scale: k }; puff(r, L, shot, { x, y: S.ground, v: 260 }, hit, seed, SHEET); cloud(r, S, shot, x, S.ground - 2, -0.2, w * M * 0.7, hit, seed, 0.75, SHEET[3]); jolt(r, o, hit, big ? 4 : 2); }
    sift(r, S, shot, { x, y: y + 1, w: 26, n: 3, seed, over: 1.4, dz: [-0.1, 0.1] }, s, SHEET); sift(r, S, shot, { x, y: y + 1, w: 40, n: 6, seed: seed + 50, over: 2.4, dz: [-0.2, 0.2] }, u, SHEET);
    const on = o.light === false || S.dye ? 0 : s < 0 ? 1 : u < 0 ? (hash1(Math.floor(s * 14), 5) > 0.62 ? 0.35 : 0.9) : hit < 0 ? 0.3 : hit < 0.16 ? 0.9 * (1 - hit / 0.16) : 0;
    if (on > 0) { const q = S.at(x + Math.sin(a) * len, Math.min(S.ground - 6, y + len + hh * M * 0.6 + (u > 0 ? 0.5 * S.g * u * u : 0)), 0, shot, r); r.addLight({ name: `${o.id ?? 'lamp_drop'}_${seed}`, x: Math.round(q.x), y: Math.round(q.y), color: lightColor(o.color ?? 'brass'), intensity: (o.intensity ?? 1.15) * on, radius: (o.radius ?? 190) * k, kind: 'point', scatter: 0.25 }); }
  } };
}

/**
 * The room behind an open door, seen in the true perspective of the camera: back wall with a dado, side walls, boards, a lamp one does not see, and a chair that
 * stands with its back to the door. A picture for the place of the camera, kept as long as the camera holds.
 */
function beyond(/** @type {any} */ S, /** @type {number} */ seed) {
  let key = '', art = /** @type {any} */ (null);
  return (/** @type {number} */ W, /** @type {number} */ H, /** @type {number} */ left, /** @type {number} */ up) => { // W, H: the opening in px; left, up: its corner, px from the middle and the horizon of the picture
    const k = `${W},${H},${left},${up}`; if (k === key) return art; key = k; const F = S.M * S.lane, z0 = S.lane + S.d0 + 0.12, eye = (S.ground - S.hz) / S.M, D = 2.9, mid = ((left + W / 2) / F) * z0, x0 = mid - 1.15, x1 = mid + 1.5, top = 2.55, lx = mid - 0.35, ly = 1.95, lz = z0 + 1.7, w0 = SET_RAMPS.CREAM, fl = SET_RAMPS.SEPIA, T = TIMBER;
    art = createArt(W, H, 0, 0, (/** @type {any} */ a) => { for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) {
      const dx = (left + i + 0.5) / F, dy = (up + j + 0.5) / F; let z = z0 + D, s = 0; if (dy > 0 && eye / dy < z) { z = eye / dy; s = 1; } if (dy < 0 && (eye - top) / dy < z) { z = (eye - top) / dy; s = 2; } if (dx * z < x0) { z = x0 / dx; s = 3; } else if (dx * z > x1) { z = x1 / dx; s = 4; } z = Math.max(z, z0);
      const X = dx * z, Y = eye - dy * z, q = Math.hypot(X - lx, (Y - ly) * 0.8, z - lz), u = s > 2 ? z * 3 : X * 3, n = (hash2(Math.floor(u * 5), Math.floor(Y * 16), seed) - 0.5) * 0.5; let v = 4.9 - q * 1.35 + n - (s === 2 ? 0.8 : 0), R = w0;
      if (s === 1) { R = fl; v -= 0.3 + (Math.floor(X * 7 + 99) % 2 ? 0.45 : 0) + ((X * 7 + 99) % 1 < 0.12 ? 1.2 : 0); } else if (s !== 2) { if (Y < 0.95) { R = T; v -= Y > 0.9 ? -0.9 : 0.9; if (Y < 0.12) v -= 0.8; } else if (Math.floor(u * 2 + 40) % 2) v -= 0.55; }
      if (s === 0) { const px = X - mid - 0.55; if (Math.abs(px) < 0.2 && Y > 1.35 && Y < 1.85) { R = T; v = Math.abs(px) > 0.15 || Y < 1.4 || Y > 1.8 ? 2 : 0.6; } }
      // the chair, a metre and a half in: two posts, slats, a seat; something hangs over its back
      const cz = z0 + 1.5, cx = dx * cz - mid + 0.05, cy = eye - dy * cz; if (z > cz && s !== 9) { const post = (Math.abs(Math.abs(cx) - 0.2) < 0.03 && cy < 0.98 && cy > 0), slat = Math.abs(cx) < 0.2 && ((cy > 0.86 && cy < 0.96) || (cy > 0.68 && cy < 0.74)), seat = Math.abs(cx) < 0.23 && cy > 0.42 && cy < 0.48, rag = cx > -0.02 && cx < 0.19 && cy < 1 && cy > 0.5 + 0.08 * Math.sin(cx * 40); if (post || slat || seat || rag) { R = rag ? SET_RAMPS.NAVY : T; v = rag ? 0.8 + (cy > 0.9 ? 0.8 : 0) : 0.4 + (cy > 0.92 ? 1.6 : 0); } }
      const t = clamp(Math.floor(v + (bayer(i, j) - 0.5) * 0.35), 0, 5); a.glow(R === w0 || R === fl ? 24 + t * 15 : 16 + t * 9).px(i, j, R[t]); } });
    return art;
  };
}
/**
 * A door that moves by itself. mode 'slam' (when: the moment it hits the frame) or 'creak' (when: it begins to open). It opens toward the camera, in true
 * perspective. hinge -1 left, 1 right · wide: radians it stands open · frame: false where the place has one · behind: 'dark' | 'lit'
 */
const door_of = (/** @type {'slam' | 'creak'} */ mode) => (/** @type {any} */ ctx, /** @type {any} */ o) => {
  const S = roomOf(ctx, { ...o, zo: -0.007 }), M = S.M, T0 = momentOf(ctx, o), seed = o.seed ?? 3, w = o.w ?? 0.94, h = o.h ?? 2.06, hinge = o.hinge ?? -1, x = o.x ?? 240, R = o.ramp ?? TIMBER, k = S.kAt(0), W = Math.round(w * M * k * 1.5), H = Math.round(h * M * k * 1.5), px = M * k * 1.5, wide = o.wide ?? 1.12, xh = x + (hinge * w * M) / 2, top = S.ground - h * M, lit = o.behind === 'lit', gl = S.gleam(x, S.ground - h * M * 0.5);
  const leaf = createArt(W, H, 0, 0, (/** @type {any} */ a) => {
    planks(a, 0, 0, W, H, R, 3, seed); const b = Math.max(3, Math.round(0.1 * px));
    for (const [y0, y1] of [[0.06, 0.4], [0.5, 0.94]]) { const Y = Math.round(H * y0), YY = Math.round(H * y1); planks(a, b, Y, W - b * 2, YY - Y, R, 2, seed + Y); a.rect(b, Y, W - b * 2, 1, R[0]).rect(b, Y, 1, YY - Y, R[1]).rect(b, YY - 1, W - b * 2, 1, R[5]).rect(W - b - 1, Y, 1, YY - Y, R[4]); }
    a.rect(W - b, H * 0.455, Math.max(2, b * 0.55), Math.max(2, b * 0.55), BRONZE[5]).rect(W - b, H * 0.455 + b * 0.55, b * 0.55, 1, BRONZE[2]).rect(W - b + 1, H * 0.5, 1, 2, R[0]);
    for (let i = 0; i < 7; i++) a.rect(W - b * 1.6 - i * 2 * hash1(i, seed), H * (0.44 + 0.12 * hash1(i, seed + 1)), 1, 3 + 5 * hash1(i, seed + 2), R[1]);                       // (nails have been here)
    a.mass(0, H * 0.95, W, H * 0.05, R, 1.3, { cell: [4, 1], grain: 0.8 });
  }, seed);
  const angle = (/** @type {number} */ t) => { const s = t - T0; if (mode === 'creak') { const q = smooth(s / 1.5) * 0.3 + smooth((s - 1.9) / 2.2) * 0.7; return s < 0 ? 0 : wide * q; }
    if (s < -3) return wide * 0.86; if (s < -0.62) return wide * (0.86 - 0.16 * smooth((s + 3) / 0.9)); if (s < -0.2) return wide * (0.7 + 0.24 * smooth((s + 0.62) / 0.36)); if (s < 0) return wide * 0.94 * (1 - ((s + 0.2) / 0.2) ** 2.2); return 0.07 * Math.exp(-s * 9) * Math.abs(Math.sin(s * 22)); };
  const inside = lit ? beyond(S, seed) : null;
  // the light that falls out of it: a long carpet on the floor, cut off by the leaf on the side of the hinge, weaker and wider the farther it comes
  const spill = (/** @type {any} */ r, /** @type {any} */ shot, /** @type {number} */ a, /** @type {number} */ x0, /** @type {number} */ x1) => { if (!r.fx || S.dye) return; void x0; void x1; let last = -1e9; const c = Math.cos(a), lx = -0.35; for (let i = 0; i <= 44; i++) { const dz = -i * 0.055, q = 1 + -dz / 1.7, L1 = hinge < 0 ? -w / 2 + w * c : -w / 2, R1 = hinge < 0 ? w / 2 : w / 2 - w * c, A = S.at(x + (lx + (L1 - lx) * q) * M, S.ground, dz, shot, r), B = S.at(x + (lx + (R1 - lx) * q) * M, S.ground, dz, shot, r), y = Math.round(A.y); if (y === last) continue; last = y; const X = Math.round(A.x), W2 = Math.round(B.x) - X; if (W2 < 1) continue; const k = (1 - i / 46) ** 1.3; r.fx.style({ blend: 'add', lit: false, gain: 1, z: A.z - 0.002, on: null, air: false }); r.fx.rect(X, y, W2, 1, 0x9a6a30, 0.34 * k); r.fx.rect(X + 2, y, Math.max(1, W2 - 4), 1, 0x9a6a30, 0.22 * k); } };
  return { cues: mode === 'slam' ? [{ t: T0 - 3, sound: 'door_creak' }, { t: T0, sound: 'door_slam' }] : [{ t: T0, sound: 'door_creak' }], angle, reset() {}, update() {}, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const a = angle(t), c = Math.cos(a), sn = Math.sin(a), cx = (shot?.camX ?? r.camera?.x ?? 0) + (ctx.W ?? 480) / 2, far = S.lane + S.d0, d = S.dye ?? ((/** @type {number} */ q) => q), A = S.at(x - (w * M) / 2, top, 0, shot, r), B = S.at(x + (w * M) / 2, S.ground, 0, shot, r), z = S.zAt(0), x0 = Math.round(A.x), x1 = Math.round(B.x), y0 = Math.round(A.y), y1 = Math.round(B.y), age = mode === 'slam' ? t - T0 : -1, f = Math.max(2, Math.round(0.1 * M * k)), b = r.batch.style({ z: z + 0.004, occ: 0, emis: 0 });
    if (o.hole !== false) { b.rect(x0, y0, x1 - x0, y1 - y0, d(SET_RAMPS.INK[0])); if (inside && a > 0.02) { inside(x1 - x0, y1 - y0, x0 - Math.round(cx), y0 - Math.round(S.at(x, S.hz, 0, shot, r).y)).draw(r, x0, y0, { z: z + 0.0035, dye: S.dye }); spill(r, shot, a, x0, x1); } else if (a > 0.02) b.rect(x0 + 2, y1 - 4, x1 - x0 - 4, 2, d(SET_RAMPS.INK[1])).rect(x0 + 3, y1 - 2, x1 - x0 - 6, 2, d(SET_RAMPS.INK[2])); }
    if (o.frame !== false) { b.style({ z: z + 0.002, occ: 0, emis: gl }); b.rect(x0 - f, y0 - f, x1 - x0 + f * 2, f, d(R[4])).rect(x0 - f, y0, f, y1 - y0, d(R[4])).rect(x1, y0, f, y1 - y0, d(R[3])).rect(x0 - f, y0 - f, x1 - x0 + f * 2, 1, d(R[6])).rect(x0 - 1, y0, 1, y1 - y0, d(R[1])).rect(x1, y0, 1, y1 - y0, d(R[1])).rect(x0, y0 - 1, x1 - x0, 1, d(R[1])).rect(x0 - f, y1 - 5, f, 5, d(R[2])); }
    // the leaf, column by column: each column of the picture looks for its place on the door
    const at = (/** @type {number} */ u) => { const e = far / (far - (u * w * sn)); return [cx + (S.at(xh - hinge * u * w * M * c, top, 0, shot, r).x - cx) * e, e]; }, E = [at(0)[0], at(1)[0]], from = Math.round(Math.min(E[0], E[1])), to = Math.max(from + 1, Math.round(Math.max(E[0], E[1]))), xa = S.at(xh, top, 0, shot, r).x - cx, dx = -hinge * w * M * k * c, hr = S.sp ? S.sp.horizon - (shot?.camY ?? 0) * 0 : S.hz, hy = S.at(x, S.ground - (S.ground - S.hz), 0, shot, r).y; void hr;
    const rattle = age > 0 && age < 0.3 ? Math.round(Math.sin(age * 90) * (1 - age / 0.3)) : 0, dull = a < 0.3 ? 0 : a < 0.8 ? 1 : 2, C = leaf.C;
    for (let X = from; X < to; X++) {
      const s = X + 0.5 - cx, u = clamp(((s - xa) * far) / (s * w * sn + far * dx || 1e-6), 0, 0.999), e = far / (far - u * w * sn), Y0 = Math.round(hy + (y0 - hy) * e), Y1 = Math.round(hy + (y1 - hy) * e), col = Math.floor((hinge < 0 ? u : u) * W), q = r.batch.style({ z: z - 0.002 - 0.02 * u * sn, occ: 0, emis: Math.max(0, gl - dull * 8) });
      let run = -1, st = Y0; for (let Y = Y0; Y <= Y1; Y++) { const v = Y < Y1 ? C[Math.min(H - 1, Math.floor(((Y - Y0) / (Y1 - Y0)) * H)) * W + col] : -2; if (v !== run) { if (run >= 0) q.rect(X + rattle, st, 1, Y - st, d(dull ? shadeOf(run, dull) : run)); run = v; st = Y; } }
    }
    if (sn > 0.08) { const [X, e] = at(1), t2 = Math.max(1, Math.round(0.04 * M * k * e * sn)); r.batch.style({ z: z - 0.024 * sn - 0.002, occ: 0, emis: gl }).rect(Math.round(X) - (hinge < 0 ? 0 : t2), Math.round(hy + (y0 - hy) * e), t2, Math.round(hy + (y1 - hy) * e) - Math.round(hy + (y0 - hy) * e), d(R[5])); }
    if (lit && a > 0.05 && !S.dye && o.light) r.addLight({ name: `${o.id ?? 'door'}_${seed}`, x: (x0 + x1) >> 1, y: (y0 + y1) >> 1, color: lightColor(o.color ?? 'lamp'), intensity: 1.1 * smooth(a), radius: 150 * k, kind: 'point', scatter: 0.3 });
    if (age > 0) { // dust out of the cracks of the frame, and what the lintel lets go
      for (let i = 0; i < 26; i++) { const q = hash1(i, seed + 3), l = 0.5 + 0.7 * hash1(i, seed + 4), g = 1 - Math.exp(-age * 5); if (age > l) continue; const e = i % 3, X = e === 0 ? x0 + q * (x1 - x0) : e === 1 ? x0 - f : x1 + f, Y = e === 0 ? y0 - f : y0 + q * (y1 - y0); r.batch.style({ z: z - 0.01, occ: 0, emis: gl }).rect(Math.round(X + (e === 1 ? -1 : e === 2 ? 1 : (q - 0.5)) * 11 * g), Math.round(Y + (e === 0 ? -4 * g : 0) + 9 * age * age), age < 0.2 ? 2 : 1, 1, d(SET_RAMPS.PLASTER[3 + (i % 3)])); }
      sift(r, S, shot, { x, y: top - 3, w: w * M, n: 5, seed, over: 1.3, dz: [-0.3, -0.1] }, age, SHEET); jolt(r, o, age, 3); }
  } };
};
/** the same colour k steps into the dark */
const shadeOf = (() => { /** @type {Map<number, number>} */ const memo = new Map(); return (/** @type {number} */ c, /** @type {number} */ k) => { const key = c * 4 + k; let v = memo.get(key); if (v === undefined) { const m = [1, 0.78, 0.6, 0.45][k]; v = (Math.round((c >> 16) * m) << 16) | (Math.round(((c >> 8) & 255) * m) << 8) | Math.round((c & 255) * m * 1.04 > 255 ? 255 : (c & 255) * m * 1.04); memo.set(key, v); } return v; }; })();
/**
 * Drawers that slide out by themselves, one after the other, and slam shut all at once. x: middle, n drawers, when: the first moves. each: seconds between them,
 * shut: seconds after the first when they all go back (false: they stay open). thing: 'cabinet' (steel files) | 'chest' (wood)
 */
function drawers(/** @type {any} */ ctx, /** @type {any} */ o) {
  const S = roomOf(ctx, o), M = S.M, T0 = momentOf(ctx, o), seed = o.seed ?? 3, steel = (o.thing ?? 'cabinet') === 'cabinet', n = o.n ?? (steel ? 4 : 3), w = o.w ?? (steel ? 0.52 : 0.95), h = o.h ?? (steel ? 1.36 : 0.92), R = o.ramp ?? (steel ? [0, 0, 1, 2, 3, 4, 5].map((i) => SET_RAMPS.STEEL[i]) : TIMBER), k = S.kAt(0), px = M * k, x = o.x ?? 240, far = S.lane + S.d0, reach = o.reach ?? 0.6, each = o.each ?? 0.62, shut = o.shut ?? 4.4, gl = S.gleam(x, S.ground - h * M * 0.5), W = Math.round(w * px), H = Math.round(h * px), cell = (H - 5) / n, dw = W - 4, dh = Math.round(cell) - 2;
  // the order is not from top to bottom: the lowest first, then the others as they please
  const order = Array.from({ length: n }, (_, i) => i).sort((a, b) => (a === n - 1 ? -1 : b === n - 1 ? 1 : hash1(a, seed) - hash1(b, seed))), start = order.map((_, i) => order.indexOf(i) * each * (0.75 + 0.5 * hash1(i, seed + 1))), deep = order.map((_, i) => reach * (0.55 + 0.45 * hash1(i, seed + 2)));
  const front = order.map((_, i) => createArt(dw * 2, dh * 2, 0, 0, (/** @type {any} */ a) => { const W2 = dw * 2, H2 = dh * 2; a.mass(0, 0, W2, H2, R, (/** @type {number} */ u, /** @type {number} */ v) => (steel ? 3.5 : 3.3) - v * 0.7, { cell: steel ? [9, 3] : [9, 2], grain: 0.4 }); a.rect(0, 0, W2, 2, R[5]).rect(0, H2 - 2, W2, 2, R[1]).rect(0, 0, 2, H2, R[4]); if (steel) { a.rect(W2 * 0.32, H2 * 0.24, W2 * 0.36, H2 * 0.2, R[1]).rect(W2 * 0.35, H2 * 0.27, W2 * 0.3, H2 * 0.13, SHEET[3 - (i % 2)]).rect(W2 * 0.3, H2 * 0.58, W2 * 0.4, 4, R[6]).rect(W2 * 0.3, H2 * 0.58 + 4, W2 * 0.4, 2, R[1]); if (i === 1) a.rect(W2 * 0.78, H2 * 0.7, 8, 4, R[2]).rect(W2 * 0.08, H2 * 0.8, 5, 3, SET_RAMPS.RUST[3]); } else for (const u of [0.24, 0.72]) a.rect(W2 * u, H2 * 0.45, 6, 5, BRONZE[4]).rect(W2 * u, H2 * 0.45 + 5, 6, 1, R[0]); }, seed + i));
  const open = (/** @type {number} */ i, /** @type {number} */ s) => { const a = s - start[i]; if (a <= 0) return 0; const e = a < 0.34 ? 1 - (1 - a / 0.34) ** 2 : 1 - 0.07 * Math.exp(-(a - 0.34) * 9) * Math.abs(Math.sin((a - 0.34) * 19)); if (shut === false || s < shut) return deep[i] * e; const q = (s - shut) / 0.15; return q >= 1 ? deep[i] * 0.08 * Math.exp(-(s - shut - 0.15) * 12) * Math.abs(Math.sin((s - shut - 0.15) * 26)) : deep[i] * (1 - q * q); };
  return { cues: [...start.map((s) => ({ t: T0 + s, sound: steel ? 'drawer_open_steel' : 'drawer_open' })), ...(shut === false ? [] : [{ t: T0 + shut + 0.15, sound: 'drawers_slam' }])], reset() {}, update() {}, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const s = t - T0, d = S.dye ?? ((/** @type {number} */ c) => c), c = S.at(x, S.ground, 0, shot, r), z = c.z, hit = shut === false ? -1 : s - shut - 0.15, rock = hit > 0 && hit < 0.3 ? Math.round(1.6 * (1 - hit / 0.3) * Math.sin(hit * 60)) : 0, x0 = Math.round(c.x - W / 2) + rock, y1 = Math.round(c.y), y0 = y1 - H, cx = (shot?.camX ?? r.camera?.x ?? 0) + (ctx.W ?? 480) / 2, hy = S.at(x, S.hz, 0, shot, r).y, b = r.batch.style({ z, occ: 0, emis: gl }), side = Math.round(clamp((cx - c.x) / 480, -0.5, 0.5) * 0.5 * px * 0.5), top = Math.max(2, Math.round(0.07 * px));
    contact(r, c.x + side / 2, y1, W + Math.abs(side) + 4, z, 0.55);
    // the body: a cheek toward the middle of the picture, a lid seen from above with a cup that somebody forgot
    if (side) b.quad(side > 0 ? x0 + W : x0 + side, y0 - (side > 0 ? 0 : top), side > 0 ? x0 + W + side : x0, y0 - (side > 0 ? top : 0), side > 0 ? x0 + W + side : x0, y1 - (side > 0 ? Math.round(top * 0.7) : 0), side > 0 ? x0 + W : x0 + side, y1 - (side > 0 ? 0 : Math.round(top * 0.7)), d(R[side > 0 ? 1 : 2])); b.quad(x0, y0, x0 + W, y0, x0 + W + side, y0 - top, x0 + side, y0 - top, d(R[5]));
    b.rect(x0, y0, W, H, d(R[3])).rect(x0, y0, W, 1, d(R[6])).rect(x0, y0, 1, H, d(R[4])).rect(x0 + W - 1, y0, 1, H, d(R[1])).rect(x0, y1 - 3, W, 3, d(R[1])); b.rect(x0 + Math.round(W * 0.66), y0 - top - 3, 4, 5, d(SHEET[3])).rect(x0 + Math.round(W * 0.66) + 3, y0 - top - 3, 1, 5, d(SHEET[1])).rect(x0 + Math.round(W * 0.16), y0 - top, 9, 2, d(SHEET[2]));
    const list = order.map((_, i) => i).sort((p, q) => open(p, s) - open(q, s));
    for (const i of list) {
      const e = open(i, s), X0 = x0 + 2, Y0 = Math.round(y0 + 2 + i * cell), K = far / (far - e), fx = (/** @type {number} */ X) => Math.round(cx + (X - cx) * K), fy = (/** @type {number} */ Y) => Math.round(hy + (Y - hy) * K), a = fx(X0), a1 = fx(X0 + dw), e0 = fy(Y0), e1 = fy(Y0 + dh), zf = z - 0.001 - 0.03 * e;
      b.style({ z: z - 0.0005, occ: 0, emis: 0 }); b.rect(X0, Y0, dw, dh, d(R[0])); if (e > 0.01) {
        b.style({ z: zf + 0.0005, occ: 0, emis: gl });
        if (e0 > Y0) { b.quad(X0, Y0 + 2, X0 + dw, Y0 + 2, a1, e0, a, e0, d(R[1])); for (let j = 0; j < 7; j++) { const v = (j + 0.6) / 7.4, K2 = far / (far - e * v), X2 = cx + (X0 + 3 - cx) * K2, X3 = cx + (X0 + dw - 3 - cx) * K2, Y2 = Math.round(hy + (Y0 + 2 - hy) * K2); if (hash2(i, j, seed) > 0.25) b.rect(Math.round(X2), Y2 - (hash2(i, j, seed + 1) > 0.7 ? 2 : 1), Math.round((X3 - X2) * (0.6 + 0.4 * hash2(i, j, seed + 2))), 1, d(SHEET[1 + (j & 1) + (hash2(i, j, seed + 3) > 0.8 ? 1 : 0)])); } }   // (one looks into it: folders, edge behind edge)
        if (a1 < X0 + dw || a > X0) { const l = a > X0; b.quad(l ? X0 : X0 + dw, Y0 + 1, l ? a : a1, e0, l ? a : a1, e1, l ? X0 : X0 + dw, Y0 + dh, d(R[2])); } else { const l = cx < c.x; b.quad(l ? X0 : X0 + dw, Y0 + 1, l ? a : a1, e0, l ? a : a1, e1, l ? X0 : X0 + dw, Y0 + dh, d(R[1])); }
        if (e1 < y1) { r.fx?.style({ blend: 'alpha', lit: false, gain: 1, z: z - 0.0008, on: null, air: false }); r.fx?.rect(x0 + 1, e1, W - 2, Math.max(1, Math.round(e * 14)), 0x04060a, 0.45); } }
      const A = front[i], fw = Math.max(1, a1 - a), fh = Math.max(1, e1 - e0), q = b.style({ z: zf, occ: 0, emis: gl }); for (let Y = 0; Y < fh; Y++) { const v = Math.floor(((Y + 0.5) / fh) * A.h); let run = -1, st = 0; for (let X = 0; X <= fw; X++) { const g = X < fw ? A.C[v * A.w + Math.floor(((X + 0.5) / fw) * A.w)] : -2; if (g !== run) { if (run >= 0) q.rect(a + st, e0 + Y, X - st, 1, d(run)); run = g; st = X; } } }
    }
    if (hit > 0) { jolt(r, o, hit, 2); cloud(r, S, shot, x, S.ground - h * M, -0.05, w * M * 0.5, hit, seed, 0.3, SHEET[3]); }
  } };
}

/**
 * Glass that breaks. The cracks are the edges of the very pieces that fall later: rays from the blow and rings round it. Pieces near the blow are thrown
 * into the room at once, others hang a moment and slide down, the corners stay in the frame.
 * @param {any} ctx @param {any} o @param {any} S @param {{ x: number, y: number, w: number, h: number }} P pane, px of the hero's lane, upper left
 */
function paneOf(ctx, o, S, P, /** @type {number} */ seed, /** @type {number[]} */ hit) {
  const k = S.kAt(0), R = o.ramp ?? PANE, rays = 9 + Math.floor(hash1(1, seed) * 4), ang = Array.from({ length: rays }, (_, i) => ((i + 0.7 * (hash1(i, seed + 2) - 0.5)) / rays) * TAU), D = Math.hypot(P.w, P.h), rings = [0, 0.1, 0.24, 0.46, 0.8, 1.5].map((q) => q * D * 0.62);
  const put = (/** @type {number} */ i, /** @type {number} */ j) => { const a = ang[((i % rays) + rays) % rays] + 0.16 * (hash2(i % rays, j, seed + 3) - 0.5) * (j > 1 ? 1 : 0), q = rings[j] * (0.8 + 0.4 * hash2(i % rays, j, seed + 4)); return [clamp(hit[0] + Math.cos(a) * q, P.x, P.x + P.w), clamp(hit[1] + Math.sin(a) * q, P.y, P.y + P.h)]; };
  /** @type {any[]} */ const S1 = [];
  for (let j = 0; j + 1 < rings.length; j++) for (let i = 0; i < rays; i++) {
    const Q = j === 0 ? [[hit[0], hit[1]], put(i, 1), put(i + 1, 1)] : [put(i, j), put(i + 1, j), put(i + 1, j + 1), put(i, j + 1)], X = Q.map((p) => p[0]), Y = Q.map((p) => p[1]), x0 = Math.min(...X), x1 = Math.max(...X), y0 = Math.min(...Y), y1 = Math.max(...Y); let area = 0; Q.forEach((p, n) => { const q = Q[(n + 1) % Q.length]; area += p[0] * q[1] - q[0] * p[1]; }); if (Math.abs(area) < 3) continue;
    const mx = (x0 + x1) / 2, my = (y0 + y1) / 2, near = Math.hypot(mx - hit[0], my - hit[1]) / D, rim = x0 <= P.x + 1 || x1 >= P.x + P.w - 1 || y1 >= P.y + P.h - 1 || y0 <= P.y + 1, q = hash2(i, j, seed + 5), w = Math.max(1, Math.round((x1 - x0) * k)), h = Math.max(1, Math.round((y1 - y0) * k)), tone = 2.2 + 2.4 * hash2(i, j, seed + 6);
    S1.push({ Q, mx, my, stays: rim && q > 0.52 && j > 2, wait: j < 2 ? near * 0.04 : near * 0.16 + (q > 0.45 ? 0.15 + 0.9 * (q - 0.45) ** 1.3 * 3 : 0.02 + q * 0.1), thrown: j < 3 ? 1 : 0.25, a: Math.atan2(my - hit[1], mx - hit[0]), q, q2: hash2(i, j, seed + 7), q3: hash2(i, j, seed + 8), w, h,
      art: createArt(w, h, w / 2, h / 2, (/** @type {any} */ a) => { const E = Q.map((p) => [(p[0] - x0) * k, (p[1] - y0) * k]); for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const g = (((Math.round(x0 * k) + x + Math.round(y0 * k) + y) % 19) + 19) % 19; if (g < 5 && a.within(E, x + 0.5, y + 0.5)) a.px(x, y, R[g === 0 || g === 4 ? 2 : tone > 3.6 ? 4 : 3]); } for (let n = 0; n < E.length; n++) { const e = E[(n + 1) % E.length], up = (e[0] - E[n][0]) + (e[1] - E[n][1]); a.line(E[n][0], E[n][1], e[0], e[1], 1, R[n === 0 ? 5 : Math.abs(up) > 6 ? 4 : 3]); } a.cut((/** @type {number} */ X2, /** @type {number} */ Y2) => !a.within(E, X2 + 0.5, Y2 + 0.5) && w > 3 && h > 3); if (a.C.every((/** @type {number} */ c) => c < 0)) a.px(w / 2, h / 2, R[5]); }, i + j * 17) });
  }
  const gl = S.gleam(P.x + P.w / 2, P.y + P.h / 2) >> 1;
  return { pieces: S1,
    /** whole, or cracked: c 0..1 @param {any} r @param {any} shot @param {number} c */
    whole(r, shot, c) {
      const d = S.dye ?? ((/** @type {number} */ q) => q), a = S.at(P.x, P.y, 0, shot, r), e = S.at(P.x + P.w, P.y + P.h, 0, shot, r), X = Math.round(a.x), Y = Math.round(a.y), W = Math.round(e.x) - X, H = Math.round(e.y) - Y, b = r.batch.style({ z: a.z + 0.001, occ: 0, emis: gl >> 1 });
      for (let i = 0; i < 2; i++) for (let j = 0; j < H * 0.5; j += 1) { const q = X + Math.round(W * (0.3 + i * 0.16) + H * 0.25 - j); if (q > X && q < X + W - 1 && (j + i * 3) % 11 > 1) b.rect(q, Y + 2 + j, i ? 1 : 2, 1, d(R[3])); }     // (the sky, aslant in the pane)
      if (c > 0) { const reach = smooth(c) * D * 1.1; b.style({ z: a.z, occ: 0, emis: gl }); for (const s of S1) { if (Math.hypot(s.Q[0][0] - hit[0], s.Q[0][1] - hit[1]) > reach) continue; const p = s.Q.map((/** @type {number[]} */ q) => S.at(q[0], q[1], 0, shot, r)), m = p.length; b.line(Math.round(p[0].x), Math.round(p[0].y), Math.round(p[m - 1].x), Math.round(p[m - 1].y), 1, d(R[s.q > 0.5 ? 6 : 5])); if (c > 0.55 && s.q2 > 0.4) b.line(Math.round(p[0].x), Math.round(p[0].y), Math.round(p[1].x), Math.round(p[1].y), 1, d(R[5])); } }
    },
    /** what is left, and what is on its way @param {any} r @param {any} shot @param {number} s seconds since @param {number} t */
    broken(r, shot, s, t) {
      const d = S.dye ?? ((/** @type {number} */ q) => q);
      for (const q of S1) {
        const u = s - q.wait; if (q.stays || u < 0) { const p = S.at(q.mx, q.my, 0, shot, r); q.art.draw(r, p.x, p.y, { z: p.z + 0.0005, dye: S.dye, lift: gl }); continue; }
        const vx = Math.cos(q.a) * 60 * q.thrown * (S.M / 38) + (q.q - 0.5) * 24, vy = Math.sin(q.a) * 46 * q.thrown - 26 * q.thrown, dz = (q.thrown > 0.5 ? -1.9 * q.q2 - 0.3 : -0.1 - 0.5 * q.q2) * (o.out ? -0.6 : 1), T = (-vy + Math.sqrt(vy * vy + 2 * S.g * Math.max(0, S.ground - q.my))) / S.g, h = hop(u, { x: q.mx, y: q.my, vx, vy, floor: S.ground - 0.5, e: 0.16, g: S.g }), p = S.at(h.x, h.y, dz * Math.min(1, (u / T) * 0.9 + (u > T ? 0.1 : 0)), shot, r);
        if (u < T) { const face = Math.abs(Math.cos(u * (4 + 9 * q.q3) * (q.thrown > 0.5 ? 1 : 0.35))); q.art.draw(r, p.x, p.y, { a: (q.q - 0.5) * 9 * u * (0.3 + q.thrown), steps: 24, z: p.z, dye: S.dye, lift: face > 0.95 ? 26 : gl >> 1 }); if (face < 0.25) r.batch.style({ z: p.z - 0.001, occ: 0, emis: 34 }).rect(Math.round(p.x), Math.round(p.y) - (q.h >> 2), 1, Math.max(1, q.h >> 1), d(R[6])); continue; }
        // on the floor it is in three: splinters that slide on, each a low glint on its own row
        const go = 1 - Math.exp(-(u - T) * 7), bits = Math.max(1, Math.min(4, Math.round((q.w + q.h) / 7))); for (let i = 0; i < bits; i++) { const e = (hash2(i, Math.round(q.q * 999), seed + 9) - 0.5), y = S.at(h.x + e * 26 * go + vx * 0.06 * go, S.ground, dz + e * 0.5 * go, shot, r), up = u - T < 0.25 ? Math.round(6 * Math.sin(((u - T) / 0.25) * Math.PI) * Math.abs(e) * 2) : 0, on = Math.sin(t * 1.3 + q.q * 50 + i) > 0.95; r.batch.style({ z: y.z, occ: 0, emis: on ? 20 : 0 }).rect(Math.round(y.x), Math.round(y.y) - 1 - up, 1 + Math.round((1 + 2 * q.q3) * y.k * 0.8), 1, d(R[on ? 6 : 3 + (i & 1)])); }
      }
    } };
}
/** One pane. x, y: its upper left, w, h in px; the crack waits `crack` s before `when`. */
function glass(/** @type {any} */ ctx, /** @type {any} */ o) {
  const S = roomOf(ctx, o), P = { x: o.x ?? 200, y: o.y ?? 100, w: o.w ?? 40, h: o.h ?? 50 }, T0 = momentOf(ctx, o), c = o.crack ?? 1.2, G1 = paneOf(ctx, o, S, P, o.seed ?? 3, o.hit ?? [P.x + P.w * 0.45, P.y + P.h * 0.4]);
  // (a pane stands in a sash of iron, screwed on, rusted where water stood; without it broken glass would hang in the air)
  const sash = (/** @type {any} */ r, /** @type {any} */ shot) => { const I = SET_RAMPS.IRON, d = S.dye ?? ((/** @type {number} */ q) => q), a = S.at(P.x, P.y, 0, shot, r), e = S.at(P.x + P.w, P.y + P.h, 0, shot, r), X = Math.round(a.x), Y = Math.round(a.y), W = Math.round(e.x) - X, H = Math.round(e.y) - Y, b = r.batch.style({ z: a.z - 0.0006, occ: 0, emis: 0 });
    b.rect(X - 2, Y - 2, W + 4, 2, d(I[3])).rect(X - 2, Y - 2, W + 4, 1, d(I[5])).rect(X - 2, Y, 2, H, d(I[3])).rect(X - 2, Y, 1, H, d(I[4])).rect(X + W, Y, 2, H, d(I[2])).rect(X - 2, Y + H, W + 4, 3, d(I[2])).rect(X - 2, Y + H, W + 4, 1, d(I[5])).rect(X + 3, Y + H + 1, 4, 1, d(SET_RAMPS.RUST[3])).rect(X + W, Y + 4, 1, 1, d(I[5])).rect(X + W, Y + H - 6, 1, 1, d(I[5]));
    if (o.stand !== false && P.y + P.h < S.ground - 4) { const g = S.at(P.x, S.ground, 0, shot, r), l = Math.round(g.y) - Y - H - 3; for (const q of [X - 1, X + W - 1]) b.rect(q, Y + H + 3, 2, l, d(I[2])).rect(q, Y + H + 3, 1, l, d(I[3])).rect(q - 2, Y + H + 2 + l, 6, 1, d(I[3])); contact(r, X + W / 2, g.y, W + 8, a.z, 0.35); } };
  return { cues: [{ t: T0 - c, sound: 'glass_crack' }, { t: T0, sound: 'glass_break' }], reset() {}, update() {}, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { const s = t - T0; if (o.frame !== false) sash(r, shot); if (s < 0) G1.whole(r, shot, s > -c ? Math.floor(((s + c) / c) * 3 + 1) / 3 : 0); else { G1.broken(r, shot, s, t); jolt(r, o, s, 1.5); } } };
}
/** the window itself: frame, cross, sill, and the night behind it */
function windowOf3(/** @type {any} */ S, /** @type {any} */ o, /** @type {any} */ Q) {
  const R = o.frame ?? TIMBER, sky = o.sky ?? [0x0b1120, 0x111a2c, 0x1a2639, 0x26354a], seed = o.seed ?? 3, gl = S.gleam(Q.x + Q.w / 2, Q.y + Q.h / 2);
  return { /** @param {any} r @param {any} shot @param {any} [q] */ draw(r, shot, q = {}) {
    const d = S.dye ?? ((/** @type {number} */ c) => c), a = S.at(Q.x, Q.y, 0, shot, r), e = S.at(Q.x + Q.w, Q.y + Q.h, 0, shot, r), z = a.z, X = Math.round(a.x), Y = Math.round(a.y), W = Math.round(e.x) - X, H = Math.round(e.y) - Y, f = Math.max(2, Math.round(0.07 * S.M * a.k)), cx = shot?.camX ?? 0, b = r.batch.style({ z: z + 0.006, occ: 0, emis: 26 });
    if (q.sky !== false) { const n = sky.length; for (let i = 0; i < n; i++) b.rect(X, Y + Math.round((H * i) / n), W, Math.ceil(H / n) + (i < n - 1 ? 0 : 0), d(sky[i])); b.style({ z: z + 0.005, occ: 0, emis: 10 }); for (let i = -1; i < W; i += 2) { const u = Math.floor((X + i) * 0.5 + cx * 0.3), t = Math.round(H * (0.2 + 0.16 * hash1(u >> 2, seed + 40) + 0.1 * hash1(u, seed + 41))); b.rect(X + Math.max(0, i), Y + H - t, 2, t, d(SET_RAMPS.INK[1])); } }
    b.style({ z: z - 0.001, occ: 0, emis: gl }); const P = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {number} */ c) => b.rect(x, y, w, h, d(R[c]));
    P(X - f, Y - f, W + f * 2, f, 3); P(X - f, Y - f, W + f * 2, 1, 5); P(X - f, Y, f, H, 4); P(X + W, Y, f, H, 2); P(X - 1, Y, 1, H, 1); P(X + W, Y, 1, H, 1); P(X, Y - 1, W, 1, 1); P(X - f * 2, Y + H, W + f * 4, f, 5); P(X - f * 2, Y + H + f, W + f * 4, 1, 1); P(X - f, Y + H + f + 1, W + f * 2, Math.max(1, f >> 1), 2);
    if (q.cross !== false) { const m = Math.max(1, f >> 1); P(X + (W >> 1) - (m >> 1), Y, m, H, 3); P(X, Y + Math.round(H * 0.42), W, m, 3); P(X, Y + Math.round(H * 0.42), W, 1, 5); }
    for (let i = 0; i < 9; i++) { const q1 = hash1(i, seed + 50); P(X - f + Math.round(q1 * (W + f)), Y + H + (i % 2), 2 + Math.round(3 * hash1(i, seed + 51)), 1, 2 + (i % 3)); }                       // (paint that came off where water stands)
  } };
}
/** A whole window that breaks. x: middle, sill: m over the floor, w h in metres; the blow comes through one pane, two others go with it. when: the blow */
function window_break(/** @type {any} */ ctx, /** @type {any} */ o) {
  const S = roomOf(ctx, { ...o, zo: -0.009 }), M = S.M, w = (o.w ?? 1.25) * M, h = (o.h ?? 1.45) * M, Q = { x: (o.x ?? 240) - w / 2, y: S.ground - ((o.sill ?? 0.95) * M + h), w, h }, seed = o.seed ?? 3, T0 = momentOf(ctx, o), F = windowOf3(S, o, Q), m = 0.42, c = o.crack ?? 0.9, side = o.pane ?? 1, gap = 1;
  const P = [[0, 0], [1, 0], [0, 1], [1, 1]].map(([i, j]) => ({ x: Q.x + (i * w) / 2 + gap, y: Q.y + (j ? h * m : 0) + gap, w: w / 2 - gap * 2, h: h * (j ? 1 - m : m) - gap * 2 })), at = [0, 0.05, 0.11, 0.42], main = side > 0 ? 3 : 2, list = [main, main - 2, main === 3 ? 2 : 3, main === 3 ? 0 : 1], G4 = list.map((i, n) => paneOf(ctx, o, S, P[i], seed + n * 13, n === 0 ? [P[i].x + P[i].w * 0.42, P[i].y + P[i].h * 0.36] : [P[i].x + (n === 2 ? (main === 3 ? 0.95 : 0.05) : 0.45) * P[i].w, P[i].y + (n === 1 ? 0.97 : 0.3) * P[i].h])), A = windOf(ctx, o);
  return { cues: [{ t: T0 - c, sound: 'glass_crack' }, { t: T0, sound: 'window_break' }, { t: T0 + 0.9, sound: 'glass_fall' }], reset() { A.reset(); }, update(/** @type {number} */ dt, /** @type {number} */ _t, /** @type {any} */ _s, /** @type {any} */ wind) { A.tick(dt, wind); }, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const s = t - T0; F.draw(r, shot); G4.forEach((g, n) => { const u = s - at[n]; if (n === 3 && o.all !== true) { g.whole(r, shot, u > 0 ? 1 : 0); return; } if (u < 0) g.whole(r, shot, n === 0 && s > -c ? Math.floor(((s + c) / c) * 3 + 1) / 3 : 0); else g.broken(r, shot, u, t); });
    jolt(r, o, s, 2);
  } };
}

/**
 * Curtains blown into the room. Two lengths of cloth before an open window: folds hang still, a gust gets under them, the hems rise toward the camera, and they
 * sink back against the frame. when: the first gust, every: seconds between gusts (0: one), k: how hard. window: false when the place has one.
 */
function curtain_blown(/** @type {any} */ ctx, /** @type {any} */ o) {
  const S = roomOf(ctx, { ...o, zo: -0.009 }), M = S.M, seed = o.seed ?? 3, x = o.x ?? 240, w = (o.w ?? 1.3) * M, sill = o.sill ?? 0.9, h = (o.h ?? 1.45) * M, Q = { x: x - w / 2, y: S.ground - sill * M - h, w, h }, F = o.window === false ? null : windowOf3(S, o, Q), T0 = momentOf(ctx, o), every = o.every ?? 7.5, k0 = o.k ?? 1, R = o.ramp ?? SET_RAMPS.CREAM, rail = Q.y - 0.14 * M, long = (o.long ?? 1.95) * M, N = 15, V = 11, A = windOf(ctx, o), gl = S.gleam(x, Q.y + h / 2), part = o.open ?? 0.5;
  const gust = (/** @type {number} */ t) => { let s = t - T0; if (s < 0) return 0; const g = every > 0 ? Math.floor(s / every) : 0; if (every > 0) s -= g * every; const q = g === 0 ? 1 : 0.5 + 0.5 * hash1(g, seed + 3), d = g === 0 ? 0 : 1.4 * hash1(g, seed + 4); s -= d; return s < 0 ? 0 : q * smooth(s / 0.55) * (s < 1.5 ? 1 : Math.exp(-(s - 1.5) * 1.5)) * (0.9 + 0.1 * Math.sin(s * 8)); };
  return { cues: [{ t: T0, sound: 'wind_gust' }], gust, reset() { A.reset(); }, update(/** @type {number} */ dt, /** @type {number} */ _t, /** @type {any} */ _s, /** @type {any} */ wind) { A.tick(dt, wind); }, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    F?.draw(r, shot, { cross: false }); const d = S.dye ?? ((/** @type {number} */ c) => c), breeze = 0.05 + 0.05 * A.at(x, Q.y), a = S.at(Q.x - 0.22 * M, rail, -0.06, shot, r), e = S.at(Q.x + w + 0.22 * M, rail, -0.06, shot, r);
    r.batch.style({ z: a.z - 0.001, occ: 0, emis: gl }).rect(Math.round(a.x), Math.round(a.y) - 2, Math.round(e.x - a.x), 2, d(BRONZE[3])).rect(Math.round(a.x), Math.round(a.y) - 2, Math.round(e.x - a.x), 1, d(BRONZE[5])).rect(Math.round(a.x) - 2, Math.round(a.y) - 3, 3, 4, d(BRONZE[4])).rect(Math.round(e.x) - 1, Math.round(a.y) - 3, 3, 4, d(BRONZE[4]));
    for (const c of [-1, 1]) {
      const g = (gust(t - (c > 0 ? 0.13 : 0)) * (c > 0 ? 1 : 0.82) + breeze) * k0, wide = w * (0.5 * part + 0.1), from = c < 0 ? Q.x - 0.16 * M : Q.x + w + 0.16 * M - wide, lag = c > 0 ? 0 : 1.9; /** @type {any[][]} */ const G = [];
      for (let j = 0; j <= V; j++) { const v = j / V, row = []; for (let i = 0; i <= N; i++) {
        const u = i / N, late = gust(t - v * 0.28 - (c > 0 ? 0.13 : 0)) * k0 + breeze, fold = Math.sin(u * 17 + lag + seed) * 0.05 + Math.sin(u * 9.3 + lag * 2) * 0.03, run = Math.sin(v * 4.2 - t * (5.5 + 1.5 * g) + u * 2.2 + lag) * 0.15 * late * v, out = late * (1.15 * v ** 1.25) * (0.72 + 0.28 * Math.sin(u * Math.PI)) + run + fold * (0.5 + 0.5 * v), up = late * late * 0.42 * v ** 2.2 + Math.abs(run) * 0.5;
        const p = S.at(from + u * wide + (u - 0.5) * wide * 0.5 * late * v - c * 0.3 * M * late * v ** 1.5, rail + v * long - up * M, -0.06 - out, shot, r); row.push({ x: Math.round(p.x), y: Math.round(p.y), z: p.z, o: out }); } G.push(row); }
      for (let j = 0; j < V; j++) for (let i = 0; i < N; i++) { const p = G[j][i], q = G[j][i + 1], f = G[j + 1][i + 1], m = G[j + 1][i], slope = (q.o - p.o + f.o - m.o) * 0.5 * N, belly = m.o - p.o, tone = 4.5 - clamp(slope * 1.15, -2, 2) * -c * (c > 0 ? 1 : -1) - clamp(belly * 5, -1, 1.2) + (j === 0 ? -0.8 : 0) + (hash2(i, j, seed) - 0.5) * 0.5; r.batch.style({ z: Math.min(p.z, f.z) - 0.002, occ: 0, emis: gl }).quad(p.x, p.y, q.x, q.y, f.x, f.y, m.x, m.y, d(R[clamp(Math.round(tone), 1, R.length - 1)])); }
      for (let i = 0; i < N; i++) { const p = G[V][i], q = G[V][i + 1]; r.batch.style({ z: p.z - 0.003, occ: 0, emis: gl }).line(p.x, p.y - 1, q.x, q.y - 1, 1, d(R[i % 4 === 1 ? 1 : 2])); } for (let i = 0; i <= N; i += 3) r.batch.style({ z: a.z - 0.002, occ: 0, emis: gl }).rect(G[0][i].x, G[0][i].y - 3, 1, 3, d(BRONZE[5]));
    }
  } };
}

/**
 * What a blow overhead shakes out of a ceiling: threads of grit, flakes, a haze that hangs in the lamp light. hits: [{ at: seconds after `when`, k }], w: px wide.
 */
function ceiling_dust(/** @type {any} */ ctx, /** @type {any} */ o) {
  const S = roomOf(ctx, o), T0 = momentOf(ctx, o), x = o.x ?? 240, y = o.y ?? (S.sp ? Math.max(6, S.ground - 3.2 * S.M) : 34), w = o.w ?? 260, seed = o.seed ?? 3, hits = o.hits ?? [{ at: 0, k: 1 }], R = o.ramp ?? SHEET, k0 = o.k ?? 1;
  return { cues: hits.map((/** @type {any} */ q) => ({ t: T0 + q.at, sound: 'thud_above' })), reset() {}, update() {}, draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const d = S.dye ?? ((/** @type {number} */ c) => c);
    hits.forEach((/** @type {any} */ q, /** @type {number} */ m) => {
      const s = t - T0 - q.at, K = (q.k ?? 1) * k0; if (s < 0 || s > 9) return; jolt(r, o, s, 2.4 * K);
      sift(r, S, shot, { x, y, w, n: Math.round(17 * K), seed: seed + m * 31, over: 2.6, dz: [-1.6, 2.4] }, s, R);
      for (let i = 0; i < 13 * K; i++) { const e = hash2(i, m, seed + 1), z = -1.5 + 3.6 * hash2(i, m, seed + 2), u = s - 0.03 - 0.5 * e * e, big = hash2(i, m, seed + 3) > 0.7; if (u < 0) continue; const X = x + (hash2(i, m, seed + 4) - 0.5) * w, h = hop(u, { x: X, y, vx: (e - 0.5) * 18, vy: 0, floor: S.ground - 0.5, e: 0.2, g: S.g * (big ? 0.9 : 0.6) }), p = S.at(h.x, h.y, z, shot, r), n = Math.max(1, Math.round((big ? 3 : 2) * p.k * 0.8)), flat = h.rest || Math.sin(u * 17 + i) > 0.2; r.batch.style({ z: p.z, occ: 0, emis: S.gleam(h.x, h.y, z) }).rect(Math.round(p.x), Math.round(p.y) - (flat ? 1 : n), flat ? n : 1, flat ? 1 : n, d(R[2 + (i % 3)])); }
      if (r.fx) { r.fx.veilStyle?.({ ...PLAIN, cell: [34, 9], grain: 0.9, edge: 0.95, dither: 0.3 });
        for (let i = 0; i < 6; i++) { const e = hash2(i, m, seed + 8), e2 = hash2(i, m, seed + 10), z = -0.6 + 2.6 * hash2(i, m, seed + 9), a = s / (5 + 3.5 * e); if (a > 1) continue; const p = S.at(x + (e2 - 0.5) * w * 1.15, y + 3 + (26 + 52 * e) * (1 - Math.exp(-s * (0.35 + 0.35 * e))), z, shot, r), R1 = (20 + 34 * Math.sqrt(a)) * p.k * (0.7 + 0.7 * e2); r.fx.style({ blend: 'alpha', lit: false, gain: 1, z: p.z, on: null, air: true }); r.fx.veil(Math.round(p.x), Math.round(p.y), Math.round(R1 * 2.2), Math.round(R1 * (0.34 + 0.2 * e)), R[clamp(Math.round(Math.min(40, S.gleam(p.x, y + 30, Math.max(0.3, z))) / 16), 0, 2)], clamp(0.5 * K * smooth(s * 1.6) * (1 - a) ** 1.3, 0, 0.7), i * 60 + Math.round(s * 5), i * 17 - Math.round(s * 7)); }
        r.fx.veilStyle?.(PLAIN); }
    });
  } };
}

/**
 * The lamps of the place give up one after the other, the farthest first, faster and faster, until the one over `x` is left (keep: how many stay) and then goes too.
 * It takes the baked lamps of the set itself. restore: seconds after the last when they are back. order: 'far' | 'left' | 'right'
 */
function lights_fail(/** @type {any} */ ctx, /** @type {any} */ o) {
  const sp = ctx.space, T0 = momentOf(ctx, o), seed = o.seed ?? 3, every = o.every ?? 1.05, ease = o.faster ?? 0.84, keep = o.keep ?? 0, x = o.x ?? null; /** @type {{ group: string, t: number }[] | null} */ let plan = null; const was = new Map(), mine = new Map(), cues = /** @type {any[]} */ ([]);
  if (sp) { // (every lamp gets a switch of its own before the set is baked)
    DIMMED.set(sp, mine); if (!sp.switched) { const was = sp.lamp; let n = 0; sp.switched = true; sp.lamp = (/** @type {any} */ q) => was.call(sp, q.group || q.kind === 'sun' || (q.kind === 'pane' && !o.panes) ? q : { ...q, group: `own${n++}` }); } }
  const make = () => {
    plan = []; if (!sp) return; const X = (x ?? (ctx.worldW ?? 960) / 2) / sp.ppm, G1 = new Map(); for (const l of sp.lampsList) { if (!l.group || l.kind === 'sun' || (o.group && !String(l.group).startsWith(o.group))) continue; const far = o.order === 'left' ? -l.x : o.order === 'right' ? l.x : Math.hypot((l.x - X) * 0.8, (l.z - sp.lane) * 1.1), q = G1.get(l.group); if (q === undefined || far < q) G1.set(l.group, far); }
    const L = [...G1].filter((q) => q[1] < (o.reach ?? 26)).sort((a, b) => (o.order === 'left' || o.order === 'right' ? b[1] - a[1] : b[1] - a[1])); const many = o.count ?? 6, rest = Math.max(0, L.length - many); let t = T0, step = every; L.forEach(([group], i) => { if (i < L.length - keep) { /** @type {any} */ (plan).push({ group, t }); if (cues.length < 24) cues.push({ t, sound: 'lamp_clunk' }); } if (i < rest) { t += i === rest - 1 ? step : 0.9 / rest; return; } t += i === L.length - 2 - keep ? 1.5 : Math.max(0.12, step); step *= ease; }); for (const q of G1) if (q[1] >= (o.reach ?? 26)) plan.push({ group: q[0], t: T0 });
  };
  const level = (/** @type {{ group: string, t: number }} */ q, /** @type {number} */ t) => { const s = t - q.t, end = /** @type {any} */ (plan).reduce((/** @type {number} */ a, /** @type {any} */ p) => Math.max(a, p.t), 0); if (o.restore !== undefined && t > end + o.restore) { const u = t - end - o.restore - 0.3 * hash1(q.t, seed); return u < 0 ? 0 : u < 0.1 ? 0.5 : u < 0.22 ? 0.125 : 1; } return s < -0.34 ? 1 : s < -0.24 ? 0.5 : s < -0.1 ? 1 : s < 0 ? 0.625 : s < 0.07 ? 0.25 : 0; };
  return { cues, reset() {}, update(/** @type {number} */ _dt, /** @type {number} */ t) { if (!sp) return; if (!plan && sp.lampsList.length) make(); for (const q of plan ?? []) { const k = level(q, t); mine.set(q.group, k); sp.level(q.group, k); } for (const l of sp.lampsList) { const k = mine.get(l.group); if (k === undefined) continue; if (!was.has(l)) was.set(l, l.flicker); l.flicker = k < 1 ? 'none' : was.get(l); } },
    // (glass and bulb of a lamp that is out are grey: the baked set keeps them white)
    draw(/** @type {any} */ r, /** @type {number} */ _t, /** @type {any} */ shot) {
      if (!sp) { // (a flat place has no baked lamps: the whole picture goes down a step with each that fails)
        const n = o.count ?? 6; let t = T0, step = every, k = 0; for (let i = 0; i < n; i++) { const s = _t - t; if (s > -0.34) k += s > 0 || (s < -0.24) ? 1 : 0; t += i === n - 2 ? 1.5 : Math.max(0.12, step); step *= ease; } if (!k || (o.restore !== undefined && _t > t + o.restore)) return; r.fx?.style({ blend: 'alpha', lit: false, gain: 1, z: 0.2, on: null, air: false }); r.fx?.rect(Math.round(shot?.camX ?? r.camera?.x ?? 0), 0, ctx.W ?? 480, ctx.H ?? 270, 0x020306, 0.86 * (k / n) ** 1.3); return; }
      const cx = shot?.camX ?? r.camera?.x ?? 0, cy = shot?.camY ?? r.camera?.y ?? 0, W = ctx.W ?? 480;
      for (const l of sp.lampsList) { const k = mine.get(l.group); if (k === undefined || k > 0.3 || l.kind === 'pane' || l.kind === 'sun' || l.fixture === false || l.z < 1) continue; const P = (/** @type {number} */ X, /** @type {number} */ Y, /** @type {number} */ Z0) => { const q = sp.project(X, Y, Math.max(0.6, Z0), cx, cy); return [Math.round(q.x), Math.round(q.y)]; }, m = P(l.x, l.y, l.z); if (m[0] < cx - 120 || m[0] > cx + W + 120) continue; const z = Math.max(0.2, sp.laneAt(l.z).z - 0.012), b = r.batch.style({ z, occ: 0, emis: 6 }), C = k > 0 ? 0x5c646a : 0x23292e;
        if (l.kind !== 'tube') { const u = (sp.f ?? sp.ppm * sp.lane) / l.z, h = Math.max(1, Math.round(0.07 * u)), w = Math.max(1, Math.round(0.14 * u)); b.rect(m[0] - w, m[1] + Math.round(0.06 * u) - h, w * 2 + 1, h + 1, C); continue; }
        const along = l.along === 'z', hx = along ? 0.07 : l.len / 2, hz = along ? l.len / 2 : 0.07, a = P(l.x - hx, l.y, l.z - hz), c = P(l.x + hx, l.y, l.z - hz), d = P(l.x + hx, l.y, l.z + hz), e = P(l.x - hx, l.y, l.z + hz), up = P(l.x, l.y + 0.07, l.z - hz)[1]; b.style({ z: Math.max(0.2, sp.laneAt(Math.max(1, l.z - hz)).z - 0.012), occ: 0, emis: 6 }); b.quad(a[0], a[1], c[0] + 1, c[1], d[0] + 1, d[1], e[0], e[1], C); b.rect(a[0], Math.min(up, a[1]), c[0] - a[0] + 1, Math.abs(a[1] - up) + 1, C); if (!along) b.rect(a[0] + 1, Math.min(up, a[1]), c[0] - a[0] - 2, 1, 0x343c42); }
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

const RAMPS_OF = /** @type {Record<string, any[]>} */ ({
  rope: [TIMBER, SLATE], cable: [SET_RAMPS.IRON, SLATE], curtain: [SET_RAMPS.OXBLOOD, BRONZE], flag: [SET_RAMPS.OXBLOOD, SLATE], pendulum: [SLATE, GLOW], canister: [BRONZE, SET_RAMPS.STEEL], crates: [TIMBER, SET_RAMPS.SAND], glass: [PANE, SET_RAMPS.IRON],
  papers: [SHEET], books: [...SPINES, SHEET], rubble: [RUBBLE, SET_RAMPS.RUST], dustfall: [SET_RAMPS.SAND], swell: [BRINE, TIMBER, RED], afloat: [BRINE, TIMBER], shelf_fall: [TIMBER, ...SPINES, SHEET, SET_RAMPS.SAND, SET_RAMPS.PLASTER], chair_tip: [TIMBER, SET_RAMPS.SAND],
  lamp_drop: [BRONZE, PANE, GLOW, SHEET, SET_RAMPS.PLASTER], door_slam: [TIMBER, BRONZE, SET_RAMPS.PLASTER, SET_RAMPS.INK], door_creak: [TIMBER, BRONZE, SET_RAMPS.INK, SET_RAMPS.CREAM, SET_RAMPS.SEPIA], drawers: [SET_RAMPS.STEEL, TIMBER, SHEET, SET_RAMPS.PLASTER], window_break: [TIMBER, PANE, SET_RAMPS.INK], curtain_blown: [SET_RAMPS.CREAM, TIMBER, BRONZE, SET_RAMPS.INK], ceiling_dust: [SET_RAMPS.PLASTER],
});
/** everything here, by name. `when` (momentOf) moves the event of any kind away from the start of its `p`; `cues`: [{ t, sound }] when something is heard */
const KINDS = { rope, cable, curtain, flag, pendulum, canister, crates, glass, papers, books, rubble, dustfall, swell, afloat, shelf_fall, chair_tip, lamp_drop, door_slam: door_of('slam'), door_creak: door_of('creak'), drawers, window_break, curtain_blown, ceiling_dust, lights_fail };
const HIGH = /** @type {Record<string, number>} */ ({ shelf_fall: 76, chair_tip: 36, lamp_drop: 30, door_slam: 78, door_creak: 78, drawers: 52, window_break: 110, curtain_blown: 110, curtain: 90 });
export const PHYSICS_EFFECTS = Object.fromEntries(Object.entries(KINDS).map(([k, make]) => [k, { high: HIGH[k], ramps: RAMPS_OF[k] ?? [SLATE, TIMBER], make: (/** @type {any} */ ctx, /** @type {any} */ o = {}) => plainly(/** @type {any} */ (make)(ctx, o.when === undefined ? o : { ...o, at0: momentOf(ctx, o) })) }]));
/** the ramps of this file (palette.js holds them all) */
export const PHYSICS_RAMPS = [SLATE, TIMBER, BRONZE, PAPER, RED, GLOW, BRINE, DARK, SHEET, SET_RAMPS.OXBLOOD, SET_RAMPS.IRON, SET_RAMPS.STEEL, SET_RAMPS.SAND, SET_RAMPS.NAVY, SET_RAMPS.GREEN];
void LIGHT_COLORS;
