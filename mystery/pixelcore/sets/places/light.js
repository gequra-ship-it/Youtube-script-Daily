// @ts-check
// Light and colour of a place, set after it is built: one clear main light with a hard edge and a dark, quiet rest (the look of episodes 1 and 2; rules
// D1 to D6 of qa/study/VISUAL.md). Used by institution.js and settlement.js; any place whose paint() goes through lightPlace() may use it.
//
//   paint(ctx, o) { lightPlace(ctx.space, () => build(ctx, o), { hue: 'slate', lamp: 'cold', gap: 8 }); }
//
// WHAT IT DOES
//   lamps     the lamps of the house that hang high compete: about one in every `gap` metres burns (strongest first; lamp({ key: true }) is always taken,
//             key: false never), the others are out. A lamp that burns is a cone with a hard edge: one flat step of light inside, nothing outside, and the
//             real shadow of what stands in it. Table lamps, fires and screens are small discs in two steps. No lamp washes over a wall.
//   windows   told by opening({ kind: 'window' }): sun or moon falls in and lies on the floor as the shape of the panes.
//   dark      the light from everywhere times `fill`; ceilings and the corners above a step lower.
//   colour    every stuff and picture goes over to the one hue of the place (`pull`), strong accents (`accent`) and what shines by itself stay.
//   floors    fewer odd tiles, thinner joints.
//   front     what stands tall before the lane would hide doors and people: only low things stay there, and tall ones at the two ends of the world.
// Pure: the same place gives the same dots; everything happens before or in space.bake().

import { hexToOklab, oklabToHex } from '../../engine/gfx/palette.js';
import { lightColor } from '../palette.js';

const clamp = (/** @type {number} */ v, /** @type {number} */ a, /** @type {number} */ b) => (v < a ? a : v > b ? b : v);
const unit = (/** @type {number[]} */ v) => { const l = Math.hypot(v[0], v[1], v[2]) || 1; return [v[0] / l, v[1] / l, v[2] / l]; };

/** hues of a place, as degrees round the OKLab circle, and how much colour the greys of it get */
export const HUES = Object.freeze({ slate: [258, 0.03], steel: [240, 0.026], teal: [205, 0.034], green: [165, 0.03], olive: [110, 0.034], amber: [74, 0.045], brown: [66, 0.04], sepia: [75, 0.036], red: [28, 0.05], violet: [300, 0.03] });

/** @type {WeakMap<any, any>} */ const PLANS = new WeakMap();
const planOf = (/** @type {any} */ sp) => { let p = PLANS.get(sp); if (!p) PLANS.set(sp, p = { windows: [], doors: [], focus: [], look: {} }); return p; };
/**
 * Tell where a window or door is, and what the eye should go to. x, z: middle in metres, y0: its foot, w, h · cols, rows: panes · name: of a focus
 * @param {any} sp @param {{ kind: 'window' | 'door' | 'focus', x: number, z: number, y0?: number, w?: number, h?: number, cols?: number, rows?: number, name?: string, k?: number, blind?: number, side?: number }} q
 */
export function opening(sp, q) { const p = planOf(sp); (q.kind === 'window' ? p.windows : q.kind === 'door' ? p.doors : p.focus).push(q); }

/** the look of the layout that is being built (the options of lightPlace); later calls add to earlier ones */
export function look(/** @type {any} */ sp, /** @type {any} */ q) { Object.assign(planOf(sp).look, q); }

/** sun and moon through a window of the back wall: colour, strength, where the light goes */
const SKY = { night: ['moon', 1.7, [0.5, -0.56, -0.68]], dusk: ['sodium', 2, [0.66, -0.42, -0.66]], dawn: ['head', 2, [-0.66, -0.42, -0.66]], day: ['day', 3.2, [0.5, -0.56, -0.68]] };

/**
 * @param {any} sp @param {() => any} build
 * @param {{ hue?: string | [number, number], pull?: number, accent?: number[], keep?: number, gap?: number, angle?: number, k?: number, lamp?: string, fill?: number, time?: string, sky?: number, dir?: number[], low?: number, calm?: number, dark?: number, air?: number, rooms?: number }} q
 */
export function lightPlace(sp, build, q = {}) {
  PLANS.delete(sp); build(); const c = { ...q, ...planOf(sp).look };
  clearFront(sp, c); colours(sp, c); chooseLamps(sp, c);
  const bake = sp.bake, lamps = sp.lampsList;
  sp.bake = (/** @type {any} */ buf) => {
    // (the projector bakes what comes from everywhere; the lamps are ours)
    const was = lamps.map((/** @type {any} */ l) => [l.r, l.k]); for (const l of lamps) { l.r = -1e9; l.k = 0; }
    bake(buf);
    lamps.forEach((/** @type {any} */ l, /** @type {number} */ i) => { l.r = was[i][0]; l.k = was[i][1]; });
    if (sp.surfs.length && sp.surfs[0].lm) cast(sp, c);
    return sp;
  };
}

// ---- the front -------------------------------------------------------------------------------------------------------------------------------------------
function clearFront(/** @type {any} */ sp, /** @type {any} */ c) {
  if (c.front === false) return; const L = sp.lane, top = c.front ?? 1.08, near = /** @type {any[]} */ ([]);
  sp.surfs.forEach((/** @type {any} */ s, /** @type {number} */ i) => {
    if (s.lamp) return; let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9, z0 = 1e9, z1 = -1e9; for (const [u, v] of s.poly) { const [x, y, z] = [0, 1, 2].map((k) => s.p0[k] + s.eu[k] * u + s.ev[k] * v); if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; if (z < z0) z0 = z; if (z > z1) z1 = z; }
    if (z1 < L * 0.8 && y1 > 0.03 && x1 - x0 < 9 && (y0 < 2.7 || x1 - x0 < 1.5)) near.push({ i, x0, x1, y1 });
  });
  near.sort((a, b) => a.x0 - b.x0); const gone = new Set(), W = sp.worldW;
  for (let a = 0; a < near.length;) {
    let b = a, hi = -1e9, y = 0; const lo = near[a].x0; while (b < near.length && (b === a || near[b].x0 < hi + 0.04)) { hi = Math.max(hi, near[b].x1); y = Math.max(y, near[b].y1); b++; }
    const end = sp.project(hi, 0, L * 0.58, 0, 0).x < 84 || sp.project(lo, 0, L * 0.58, W - 480, 0).x > W - 84;
    for (let k = a; k < b; k++) if (y > top && !end) gone.add(near[k].i); else if (y > 0.3) { const s = sp.surfs[near[k].i]; s.front = true; } a = b;
  }
  if (gone.size) { const keep = sp.surfs.filter((/** @type {any} */ _s, /** @type {number} */ i) => !gone.has(i)); sp.surfs.length = 0; for (const s of keep) sp.surfs.push(s); }
}

// ---- colour ------------------------------------------------------------------------------------------------------------------------------------------
/** @type {Map<string, number>} */ const PULLED = new Map();
function colours(/** @type {any} */ sp, /** @type {any} */ c) {
  const [deg, grey] = Array.isArray(c.hue) ? c.hue : /** @type {any} */ (HUES)[c.hue ?? 'slate'], p = c.pull ?? 0.72, ca = Math.cos(deg * Math.PI / 180), sa = Math.sin(deg * Math.PI / 180), acc = c.accent ?? [], keep = c.keep ?? 0.085, id = `${deg},${grey},${p},${acc},${keep}|`;
  const pull = (/** @type {number} */ hex, k = 1) => {
    const key = id + k + ',' + hex, had = PULLED.get(key); if (had !== undefined) return had;
    const [L, a, b] = hexToOklab(hex), C = Math.hypot(a, b), h = (Math.atan2(b, a) * 180 / Math.PI + 360) % 360, away = (/** @type {number} */ d) => Math.abs(((h - d + 540) % 360) - 180);
    const q = C > keep && acc.some((/** @type {number} */ d) => away(d) < 26) ? p * 0.12 : p * k, want = Math.min(Math.max(C * 0.8, grey * clamp(L * 2, 0.35, 1)), 0.075), r = oklabToHex(L, a * (1 - q) + ca * want * q, b * (1 - q) + sa * want * q);
    PULLED.set(key, r); return r;
  };
  /** @type {Map<any, any>} */ const ramps = new Map(), mats = new Map();
  const ramp = (/** @type {any} */ R) => { let n = ramps.get(R); if (!n) { n = Array.from(R, (v) => pull(v)); ramps.set(R, n); ramps.set(n, n); } return n; };
  const mat = (/** @type {any} */ m, /** @type {boolean} */ floor, over = false) => {
    const key = floor ? 1 : over ? 2 : 0; let e = mats.get(m); if (!e) mats.set(m, e = []); if (e[key]) return e[key];
    const n = { ...m, R: ramp(m.R) }; if (m.O) n.O = mat(m.O, floor, over); if (m.D) n.D = mat(m.D, floor, over);
    if (floor) { const k = c.calm ?? 0.5; if (m.k === 'check' && !c.check) { n.k = 'grid'; n.calm = true; } n.tone = Math.round(m.tone); n.vary = Math.min(0.5, m.vary * k * 0.8); n.joint = m.joint > 0 ? 0.7 : 0; n.marks = m.marks * k; } else { n.vary = m.vary * (key ? 0.15 : 0.5); if (m.joint > 0) n.joint = m.joint * (c.wallJoint ?? 0.55); n.marks = Math.min(m.marks, 0.05); }
    return (e[key] = n);
  };
  const seen = new Set();
  for (const s of sp.surfs) {
    if (s.lamp) continue;
    if (s.spr) {
      const P = s.spr.pb; if (seen.has(P)) continue; seen.add(P);
      const A = P.albedo, U = P.aux; for (let i = 0; i < A.length; i += 4) { if (U[i] === 0 || U[i + 1] > 30) continue; const v = pull((A[i] << 16) | (A[i + 1] << 8) | A[i + 2], 0.8); A[i] = v >> 16; A[i + 1] = (v >> 8) & 255; A[i + 2] = v & 255; }
      continue;
    }
    if (s.paint && !s.m.R) continue;
    s.m = mat(s.m, s.flat && s.p0[1] < 0.03, s.n[1] < -0.7);
    if (s.deep && s.n[1] < 0) s.tone -= c.dark ?? 0.7;
  }
}

const isDay = (/** @type {any} */ c, /** @type {any} */ P) => c.time !== undefined && c.time !== 'night' && P.windows.length > 0;

// ---- which lamps burn ----------------------------------------------------------------------------------------------------------------------------------
const LOW = 1.75;
function chooseLamps(/** @type {any} */ sp, /** @type {any} */ c) {
  const deg = (Array.isArray(c.hue) ? c.hue : /** @type {any} */ (HUES)[c.hue ?? 'slate'])[0], all = sp.lampsList, L = sp.lane, gap = c.gap ?? 6.6, high = [];
  for (const l of all) {
    l.own = l.kind === 'sun' ? 'none' : l.kind === 'pane' ? (l.y <= LOW && l.r <= 8 && l.people !== false ? 'low' : 'none') : l.y <= LOW || l.glow ? 'low' : l.room || (!l.key && l.people === false && l.z > L + 3.2) ? 'room' : 'high';
    // (light that was only there to make a picture shine: pictures do that by themselves now)
    if (l.own !== 'none' && l.fixture === false && l.shadow === false && l.people === false && !l.glow) l.own = 'none';
    if (l.own === 'high') high.push(l); else if (l.own === 'none') l.people = false;
  }
  const worth = (/** @type {any} */ l) => (l.key ? 100 : 0) + l.k * (l.kind === 'down' ? 1.3 : 1) * (l.z < L * 0.9 ? 0.2 : l.z < L + 4 ? 1 : 0.6) * (l.fixture === false && l.kind === 'bulb' ? 0.3 : 1);
  high.sort((a, b) => worth(b) - worth(a) || a.i - b.i);
  const on = /** @type {any[]} */ ([]);
  // by day the windows are the light: a lamp burns only where there is none
  const P = planOf(sp), bright = isDay(c, P), byWindow = (/** @type {any} */ l) => P.windows.some((/** @type {any} */ w) => !w.side && w.k !== 0 && Math.abs(w.x - l.x) < 4.6);
  for (const l of high) {
    if (bright && !l.key && byWindow(l)) l.key = false; const take = l.key || (l.key !== false && l.k > 0.05 && on.every((o) => Math.abs(o.x - l.x) > gap || Math.abs(o.z - l.z) > (c.zgap ?? 2.9)));
    if (take) { on.push(l); continue; }
    // two lamps in one shade count as one
    l.own = 'none'; l.people = false; l.beam = false;
    if (!on.some((o) => Math.hypot(o.x - l.x, o.z - l.z) < 0.5)) { l.group = '~off'; sp.level('~off', 0); } else l.k = 0;
  }
  for (const l of all) if (l.own === 'room' && !l.tint && c.room !== false) recolour(l, c.room ?? 'lamp', deg);
  for (const l of all) if (l.own === 'low' && !l.tint) { warmth(l, deg); const [r, g] = l.rgb; if (deg < 100 && deg > 30 && g > 0.28 && g < 0.66 * r) l.rgb = [r, 0.66 * r, Math.max(l.rgb[2], 0.3 * r)]; }
  // (a lamp that is out does not shine as a picture either)
  for (const l of all) if (l.group === '~off' && l.rgb[0] < 2.2 * l.rgb[1]) for (const s of sp.surfs) if (s.spr && !s.lamp && s.U < 0.9 && Math.abs(s.p0[0] + s.U / 2 - l.x) < 0.3 && Math.abs(s.p0[2] - l.z) < 0.5 && Math.abs(s.p0[1] + s.V / 2 - l.y) < 1) s.spr = dark(s.spr);
  for (const l of on) {
    l.own = 'key'; l.half = l.half ?? (l.kind === 'down' ? Math.min(l.angle, c.angle ?? 46) : c.angle ?? 46); if (c.lamp && !l.tint) recolour(l, c.lamp, deg); else warmth(l, deg);
    if (l.kind === 'bulb') l.kind = 'down';
    l.angle = l.half / 0.62 * 0.94; l.air = l.air ? Math.max(l.air, 0.16) : c.air ?? 0.3; l.beam = l.z < L + 6;
  }
}
/** @type {WeakMap<any, any>} */ const OUT = new WeakMap();
function dark(/** @type {any} */ spr) { let n = OUT.get(spr.pb); if (!n) { const A = spr.pb.albedo.slice(), U = spr.pb.aux.slice(); for (let i = 0; i < A.length; i += 4) if (U[i + 1] > 30) { U[i + 1] = 0; A[i] = A[i] * 0.34; A[i + 1] = A[i + 1] * 0.38; A[i + 2] = A[i + 2] * 0.46; } n = Object.create(spr.pb, { albedo: { value: A }, aux: { value: U } }); OUT.set(spr.pb, n); } return { ...spr, pb: n }; }
/** the colour of a lamp for the stuffs of this place: warm light on blue walls turns olive, on brown ones red, so it gives a little of its green or takes some */
function warmth(/** @type {any} */ l, /** @type {number} */ deg) { const [r, g, b] = l.rgb; if (!(r > g && g > b)) return; l.rgb = deg > 130 && deg < 310 ? [r, g * 0.78, b * 0.8] : [r, Math.min(1, g * 1.16), Math.min(1, b * 1.3)]; }
function recolour(/** @type {any} */ l, /** @type {any} */ name, /** @type {number} */ deg) { const r = lightColor(name), t = Math.max(...r); l.rgb = r.map((/** @type {number} */ v) => v / t); warmth(l, deg); }

// ---- light ----------------------------------------------------------------------------------------------------------------------------------------------
function cast(/** @type {any} */ sp, /** @type {any} */ c) {
  const lamps = sp.lampsList, L = sp.lane, f = sp.f, groups = [...new Set(lamps.map((/** @type {any} */ l) => l.group).filter(Boolean))], P0 = planOf(sp), time = c.time ?? 'night', bright = isDay(c, P0), fill = (c.fill ?? 0.6) * (bright ? (time === 'day' ? 1.7 : 1.25) : 1), SK = /** @type {any} */ (SKY)[time] ?? SKY.night;
  /** @type {any[]} */ const src = [];
  for (const l of lamps) {
    if (l.own === 'none' || !(l.k > 0.02)) continue;
    const at = { g: groups.indexOf(l.group), rgb: l.rgb, x: l.x, y: l.y, z: l.z, len: l.kind === 'tube' ? l.len / 2 : 0, along: l.along };
    if (l.own === 'key') src.push({ ...at, t: 'cone', deep: c.deep ?? 3.4, tan: Math.tan(l.half * Math.PI / 180), r: Math.max(l.r, l.y * 2.6), k: clamp(l.k, 1.1, 1.5) * (c.k ?? 1.2) * (l.rgb[2] < 0.5 ? 1.35 : 1) });
    else if (l.own === 'room') src.push({ ...at, t: 'room', r: Math.min(l.r, 7), k: clamp(l.k * 0.55, 0.3, 0.9) * (c.rooms ?? 1) });
    else src.push({ ...at, t: 'low', r: l.r * (c.low ?? 0.6), k: clamp(l.k * 1.25, 0.5, 1.6), up: l.kind === 'pane' || l.fire || l.y < 0.72 || (l.fixture === false && l.glow) });
  }
  const skyK = time === 'night' ? c.sky ?? 1 : 1;
  if (skyK > 0) for (const w of P0.windows) { const d = unit(c.dir ?? SK[2]); if (w.side || w.k === 0) continue; const rgb = lightColor(SK[0]), t = Math.max(...rgb); src.push({ t: 'pane', g: groups.indexOf('sky'), rgb: rgb.map((/** @type {number} */ v) => (time === 'night' || time === 'day' ? v / t * 0.5 + 0.5 : v / t)), k: SK[1] * skyK * (w.k ?? 1), dir: d, x: w.x, y: (w.y0 ?? 1) + (w.h ?? 1) / 2, z: w.z, w: w.w ?? 1, h: (w.h ?? 1) * (1 - (w.blind ?? 0)), y0: w.y0 ?? 1, cols: w.cols ?? 2, rows: w.rows ?? 2, r: 11 }); }
  // (open to the sky: an arcade, a hall of glass: what stands in the way makes the shape)
  if (c.sun) { const d = unit(c.dir ?? SK[2]), rgb = lightColor(SK[0]), t = Math.max(...rgb); src.push({ t: 'sun', g: groups.indexOf('sky'), rgb: rgb.map((/** @type {number} */ v) => v / t * 0.5 + 0.5), k: SK[1] * c.sun, dir: d, x: 0, y: 0, z: 0, r: 1e9 }); }
  // who throws a shadow
  const occ = sp.surfs.filter((/** @type {any} */ s) => s.shadow && !s.lamp && !s.far).map((/** @type {any} */ s) => { const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9]; for (let i = 0; i < s.P3.length; i++) { const k = i % 3, v = s.P3[i]; if (v < lo[k]) lo[k] = v; if (v > hi[k]) hi[k] = v; } return { s, p: s.p0, n: s.n, e: s.eu, v: s.ev, U: s.U, V: s.V, d: s.n[0] * s.p0[0] + s.n[1] * s.p0[1] + s.n[2] * s.p0[2], lo, hi, poly: s.poly.length === 4 && s.poly[1][0] === s.U && s.poly[2][0] === s.U && s.poly[2][1] === s.V ? null : s.poly }; });
  const inside = (/** @type {number[][]} */ P, /** @type {number} */ u, /** @type {number} */ v) => { let a = false, b = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) { const k = (P[i][0] - P[j][0]) * (v - P[j][1]) - (P[i][1] - P[j][1]) * (u - P[j][0]); if (k > 1e-6) a = true; else if (k < -1e-6) b = true; if (a && b) return false; } return true; };
  const shut = (/** @type {any[]} */ list, /** @type {any} */ self, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ z, /** @type {number} */ dx, /** @type {number} */ dy, /** @type {number} */ dz) => {
    for (let i = 0; i < list.length; i++) {
      const q = list[i]; if (q.s === self) continue; const den = q.n[0] * dx + q.n[1] * dy + q.n[2] * dz; if (den > -1e-6 && den < 1e-6) continue;
      const t = (q.d - q.n[0] * x - q.n[1] * y - q.n[2] * z) / den; if (t < 0.004 || t > 0.97) continue;
      const a = x + dx * t - q.p[0], b = y + dy * t - q.p[1], e = z + dz * t - q.p[2], u = a * q.e[0] + b * q.e[1] + e * q.e[2]; if (u < 0 || u > q.U) continue;
      const v = a * q.v[0] + b * q.v[1] + e * q.v[2]; if (v < 0 || v > q.V || (q.poly && !inside(q.poly, u, v))) continue;
      if (i) { list[i] = list[0]; list[0] = q; } return true;
    }
    return false;
  };
  const D = [0, 0, 0];
  /** how much of a lamp comes to a point (without shadow), and the way to it in D */
  const reach = (/** @type {any} */ l, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ z, /** @type {number[]} */ n, /** @type {boolean} */ pic) => {
    if (l.t === 'sun') { const d = l.dir; if (!pic && -(n[0] * d[0] + n[1] * d[1] + n[2] * d[2]) < 0.05) return 0; for (let k = 0; k < 3; k++) D[k] = -d[k] * 30; return l.k; }
    if (l.t === 'pane') {
      const d = l.dir, t = (l.z - z) / -d[2]; if (t < 0.05 || t > l.r) return 0;
      if (!pic && -(n[0] * d[0] + n[1] * d[1] + n[2] * d[2]) < 0.05) return 0;
      const u = (x - d[0] * t - l.x) / l.w + 0.5, v = (y - d[1] * t - l.y0) / l.h; if (u < 0 || u > 1 || v < 0 || v > 1) return 0;
      const a = u * l.cols, b = v * l.rows, m = 0.05; if (!pic) { const du = Math.abs(a - Math.round(a)) * l.w / l.cols, dv = Math.abs(b - Math.round(b)) * l.h / l.rows; if ((du < m && Math.round(a) > 0 && Math.round(a) < l.cols) || (dv < m && Math.round(b) > 0 && Math.round(b) < l.rows)) return 0; }
      D[0] = -d[0] * (t - 0.06); D[1] = -d[1] * (t - 0.06); D[2] = -d[2] * (t - 0.06); return l.k;
    }
    let dx = l.x - x, dy = l.y - y, dz = l.z - z; if (l.len) { if (l.along === 'z') dz += clamp(-dz, -l.len, l.len); else dx += clamp(-dx, -l.len, l.len); }
    D[0] = dx; D[1] = dy; D[2] = dz; const r2 = dx * dx + dy * dy + dz * dz; if (r2 > l.r * l.r) return 0;
    if (!pic && n[0] * dx + n[1] * dy + n[2] * dz <= 0.01) return 0;
    if (l.t === 'cone') {
      // (a wall behind the lamp shows the cone as if it stood nearer to it: the triangle of light the eye knows)
      if (dy <= 0.02 || (!pic && Math.abs(n[1]) < 0.7 && Math.abs(n[2]) > 0.7 && Math.abs(dz) > l.deep)) return 0; const a = Math.hypot(dx, dz * (Math.abs(n[1]) > 0.7 ? 0.8 : 0.14)) / dy / l.tan; return a < 0.5 && !(l.len && n[1] > 0.7 && !pic) ? l.k * 1.95 : a < 1 ? l.k * (Math.abs(n[1]) > 0.7 ? 1 : 0.9) : 0;
    }
    const e = r2 / (l.r * l.r); if (l.t === 'room') return l.k * (n[1] < -0.7 ? 0.4 : 1); if (n[1] < -0.7 && !pic) return l.up || e > 0.1 ? 0 : l.k * 0.5; if (Math.abs(n[1]) < 0.7 && !pic) { if (l.up || Math.abs(dz) > 1.6) return 0; const h = Math.abs(dy); return e < 0.5 && h > 0.1 && Math.abs(dx) < h * 0.62 + 0.16 ? l.k * (e < 0.16 ? 0.95 : 0.6) : 0; } return e < 0.22 ? l.k : e < 0.55 ? l.k * 0.4 : 0;
  };
  for (const s of sp.surfs) {
    const M0 = s.lm, n0 = M0.length; for (let i = 0; i < n0; i++) M0[i] *= fill;
    s.mix = null; s.mixAt = -1; s.had = null; if (s.front) { for (let i = 0; i < n0; i++) M0[i] *= 0.3; s.lg = null; continue; } if (s.far) continue;
    const cx = s.cx, cy = s.cy, cz = s.cz, R = s.cr, mine = src.filter((l) => { if (l.t === 'sun') return true; if (l.t === 'pane') return Math.hypot(cx - l.x, cy - l.y, cz - l.z) < l.r + R && cz - R < l.z; return Math.hypot(cx - l.x, cy - l.y, cz - l.z) < l.r + R + l.len && (l.t !== 'cone' || cy - R < l.y); });
    s.lg = null; if (!mine.length) continue;
    const one = !!s.spr; let lw = s.lw, lh = s.lh;
    if (!one) { let t = clamp(4.2 / (f / Math.max(L * 0.5, Math.min(cz, Math.max(L, cz - R)))), 0.08, 0.3); while ((s.U / t + 2) * (s.V / t + 2) > 52000) t *= 1.2; const w2 = Math.max(lw, Math.min(700, Math.ceil(s.U / t) + 1)), h2 = Math.max(lh, Math.min(500, Math.ceil(s.V / t) + 1)); if (w2 !== lw || h2 !== lh) { const N = new Float32Array(w2 * h2 * 3); for (let j = 0; j < h2; j++) { const y = j / (h2 - 1) * (lh - 1) * 0.9999, b = Math.floor(y), v = y - b, b1 = Math.min(lh - 1, b + 1); for (let i = 0; i < w2; i++) { const x = i / (w2 - 1) * (lw - 1) * 0.9999, a = Math.floor(x), u = x - a, a1 = Math.min(lw - 1, a + 1); for (let k = 0; k < 3; k++) N[(j * w2 + i) * 3 + k] = (M0[(b * lw + a) * 3 + k] * (1 - u) + M0[(b * lw + a1) * 3 + k] * u) * (1 - v) + (M0[(b1 * lw + a) * 3 + k] * (1 - u) + M0[(b1 * lw + a1) * 3 + k] * u) * v; } } s.lm = N; s.lw = lw = w2; s.lh = lh = h2; } }
    // (two pools that meet are one shape: where they lie over each other the brighter one counts, no lens of light between)
    const best = !one && mine.filter((l) => l.t === 'cone').length > 1 ? new Float32Array(lw * lh) : null;
    for (const l of mine) {
      /** @type {any} */ let T = null; const into = () => { if (l.g < 0) return s.lm; s.lg ??= []; let e = s.lg.find((/** @type {any} */ q) => q.g === l.g); if (!e) s.lg.push(e = { g: l.g, M: new Float32Array(lw * lh * 3) }); return e.M; };
      const TILE = 12;
      for (let j0 = 0; j0 < lh; j0 += TILE) for (let i0 = 0; i0 < lw; i0 += TILE) {
        /** @type {any[] | null} */ let list = null; const j1 = Math.min(lh, j0 + TILE), i1 = Math.min(lw, i0 + TILE);
        for (let j = j0; j < j1; j++) for (let i = i0; i < i1; i++) {
          const u = clamp(i / (lw - 1) * s.U, 0.01, s.U - 0.01), v = clamp(j / (lh - 1) * s.V, 0.01, s.V - 0.01), x = s.p0[0] + s.eu[0] * u + s.ev[0] * v + s.n[0] * 0.015, y = s.p0[1] + s.eu[1] * u + s.ev[1] * v + s.n[1] * 0.015, z = s.p0[2] + s.eu[2] * u + s.ev[2] * v + s.n[2] * 0.015;
          let A = reach(l, x, y, z, s.n, one || !!s.cut); if (A <= 0) continue;
          const dx = D[0], dy = D[1], dz = D[2];
          if (!one && l.t !== 'low') {
            if (!list) {
              // the box round this piece and its lamp
              const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9]; for (const [a, b] of [[i0, j0], [i1 - 1, j0], [i0, j1 - 1], [i1 - 1, j1 - 1]]) for (let k = 0; k < 3; k++) { const p = s.p0[k] + s.eu[k] * (a / (lw - 1) * s.U) + s.ev[k] * (b / (lh - 1) * s.V), far = l.t === 'pane' || l.t === 'sun', e = far ? p + D[k] : [l.x, l.y, l.z][k], m = far ? 0.9 : l.len; lo[k] = Math.min(lo[k], p, e - m); hi[k] = Math.max(hi[k], p, e + m); }
              list = occ.filter((/** @type {any} */ q) => q.s !== s && q.hi[0] >= lo[0] && q.lo[0] <= hi[0] && q.hi[1] >= lo[1] && q.lo[1] <= hi[1] && q.hi[2] >= lo[2] && q.lo[2] <= hi[2]);
            }
            if (list && list.length && shut(list, s, x, y, z, dx, dy, dz)) continue;
          }
          if (best && l.t === 'cone') { const b = best[j * lw + i]; if (A <= b) continue; best[j * lw + i] = A; A -= b; }
          T ??= into(); const o = (j * lw + i) * 3; T[o] += l.rgb[0] * A; T[o + 1] += l.rgb[1] * A; T[o + 2] += l.rgb[2] * A;
        }
      }
    }
  }
}

// ---- marks -----------------------------------------------------------------------------------------------------------------------------------------------
/** What a place tells the director: { door, door2 …, window …, and every focus by its name }: px of the chapter and metres behind the lane. */
export function marksOf(/** @type {(ctx: any, o: any) => any} */ build) {
  return (/** @type {any} */ o) => {
    const sp = o.space; if (!sp?.face) return {};
    // (the place is built once on a space that keeps nothing: only what opening() tells is wanted)
    const ghost = Object.create(sp), none = () => ghost; for (const k of Object.keys(sp)) if (typeof sp[k] === 'function' && !['project', 'laneAt', 'X', 'px', 'span'].includes(k)) ghost[k] = none; ghost.surfs = []; ghost.lampsList = []; PLANS.delete(ghost);
    const { space: _s, ground, worldW, laneOf: _l, ...opts } = o; build({ space: ghost, seed: sp.seed, ground, worldW, grade: sp.grade, x0: o.x0, x1: o.x1 }, opts);
    const P = planOf(ghost), out = /** @type {Record<string, number[]>} */ ({}), W = sp.worldW, put = (/** @type {string} */ name, /** @type {any} */ q, /** @type {number} */ y) => { const X = sp.px(q.x); if (X < 30 || X > W - 30) return; let id = name; for (let i = 2; out[id]; i++) id = `${name}${i}`; out[id] = [Math.round(X), Math.round(sp.project(q.x, y, Math.max(q.z, sp.lane), 0, 0).y), +(q.z - sp.lane).toFixed(2)]; };
    for (const q of P.focus) if (q.z > sp.lane * 0.85 && q.z < sp.lane + 24) put(q.name ?? 'focus', q, (q.y0 ?? 0) + (q.h ?? 1) / 2);
    for (const q of P.doors) put('door', q, (q.h ?? 2.1) * 0.55); for (const q of P.windows) put('window', q, (q.y0 ?? 1) + (q.h ?? 1) / 2);
    return out;
  };
}
