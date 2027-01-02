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
//   floors    fewer odd tiles, thinner joints. Dry: water lies only where the place or the story has it (look({ water: true }), flood, wet, leak, rain under the
//             open sky); everything else that says `wet` is a clean floor.
//   mood      moods.js: hue, accent, colour of the lights and the KIND of main light: lamp (as above), blinds, window, street (sun, moon or street lamps through the
//             windows), door (an open door), low (fire, television, table lamps), skylight, torch. Lamps burn only where the main light does not reach.
//   few       two cones are 6 m apart or more, three never within 12 m, none over a fire: a room, not a stage. The same lamps in every picture of a chapter.
//   named     what the story names is never left in the dark: space.wants = [{ x, y, z, live?, kind?, fire? }] (metres; episode.js makes them of its shots and of what is said). Where no
//             light falls on it: the moon through the next window or the glass of the door, a lantern on the table, the light of the room behind us (given). Never a lamp more.
//   front     what stands tall before the lane would hide doors and people: only low things stay there, and tall ones at the two ends of the world.
// Pure: the same place gives the same dots; everything happens before or in space.bake().

import { hexToOklab, oklabToHex } from '../../engine/gfx/palette.js';
import { lightColor } from '../palette.js';
import { MOODS, moodOf } from './moods.js';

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

/** places whose ceiling may have a window in it */
const ROOFS = new Set(['ward', 'operating_room', 'lab', 'archive', 'corridor', 'cafeteria', 'morgue', 'cell_block', 'department_store', 'museum_gallery', 'school_classroom', 'bakery_kitchen']);
/**
 * The mood of a place as options of look(); own: what the layout says for the navy mood (and its lenses, gaps, strengths for all).
 * @param {any} o options of the place @param {string} grade @param {any} own @param {number} seed
 */
export function moodLook(o, grade, own, seed) {
  const M = moodOf(o, grade), water = Boolean(o.flood || o.wet || o.leak || own?.water) || (Boolean(own?.open) && ['rain', 'storm'].includes(o.weather));
  if (M.name === 'navy') { const main = o.light ?? (own?.star ? undefined : [undefined, ['window', 'door'], ['low', 'door']][((seed % 3) + 3) % 3]); return { ...own, water, mood: M, ...(main ? { main, turn: seed, moonK: 2.4 } : {}) }; }
  const roof = own?.roof ?? ROOFS.has(o.kind); const { k: _k, room: _r, lamp: _l, accent: _a, hue: _h, pull: _p, fill: _f, sky: _s, ...rest } = own ?? {};
  return { ...rest, roof, water, mood: M, hue: M.hue, pull: M.pull, accent: M.accent, fill: M.fill, k: M.k, main: o.light ?? (own?.star ? ['lamp'] : M.main), turn: seed, lamp: M.light, room: M.low, lowLight: M.low, skyLight: M.sky, doorLight: M.door ?? M.sky, roofLight: M.roof ?? M.sky, sky: M.skyK };
}

/** sun and moon through a window of the back wall: colour, strength, where the light goes */
const SKY = { night: ['moon', 1.7, [0.5, -0.56, -0.68]], dusk: ['sodium', 2, [0.66, -0.42, -0.66]], dawn: ['head', 2, [-0.66, -0.42, -0.66]], day: ['day', 3.2, [0.5, -0.56, -0.68]] };

/**
 * @param {any} sp @param {() => any} build
 * tile: floor units so many times larger · soft: 0 to 1, how far pictures behind the lane lose their contrast (full shelves)
 * @param {{ hue?: string | [number, number], pull?: number, accent?: number[], keep?: number, gap?: number, angle?: number, k?: number, lamp?: string, fill?: number, tile?: number, soft?: number, time?: string, sky?: number, dir?: number[], low?: number, calm?: number, dark?: number, air?: number, rooms?: number }} q
 */
export function lightPlace(sp, build, q = {}) {
  PLANS.delete(sp); build(); const c = { ...q, ...planOf(sp).look };
  clearFront(sp, c); if (!c.water) for (const s of sp.surfs) if (s.wet > 0 && s.m.k !== 'water') s.wet = 0;
  colours(sp, c); mainLight(sp, c); given(sp, c, chooseLamps(sp, c));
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
    if (floor) { const k = c.calm ?? 0.5; if (m.k === 'check' && !c.check) { n.k = 'grid'; n.calm = true; } n.tone = Math.round(m.tone); n.vary = Math.min(0.5, m.vary * k * 0.8); n.joint = m.joint > 0 ? 0.7 : 0; n.marks = m.marks * k; if (c.tile && m.cw) { n.cw = m.cw * c.tile; n.ch = m.ch * c.tile; } } else { n.vary = m.vary * (key ? 0.15 : 0.5); if (m.joint > 0) n.joint = m.joint * (c.wallJoint ?? 0.55); n.marks = Math.min(m.marks, 0.05); }
    return (e[key] = n);
  };
  const seen = new Set(), night = !isDay(c, planOf(sp)) && !c.open;
  for (const s of sp.surfs) {
    if (s.lamp) continue;
    if (s.spr) {
      const P = s.spr.pb; if (seen.has(P)) continue; seen.add(P);
      const A = P.albedo, U = P.aux, soft = s.p0[2] > sp.lane + 1 && s.V > 0.7 ? c.soft ?? 0 : 0; let mid = 0, n = 0; if (soft) { for (let i = 0; i < A.length; i += 4) if (U[i] && U[i + 1] <= 30) { mid += 0.3 * A[i] + 0.59 * A[i + 1] + 0.11 * A[i + 2]; n++; } mid /= n || 1; }
      for (let i = 0; i < A.length; i += 4) { if (U[i] === 0 || U[i + 1] > 30) continue; if (soft) { const l = 0.3 * A[i] + 0.59 * A[i + 1] + 0.11 * A[i + 2], k = (l + (mid - l) * soft) / Math.max(1, l); for (let j = 0; j < 3; j++) A[i + j] = Math.min(255, Math.round(A[i + j] * k)); } const v = pull((A[i] << 16) | (A[i + 1] << 8) | A[i + 2], 0.8); A[i] = v >> 16; A[i + 1] = (v >> 8) & 255; A[i + 2] = v & 255; }
      continue;
    }
    if (s.paint && !s.m.R) continue;
    s.m = mat(s.m, s.flat && s.p0[1] < 0.03, s.n[1] < -0.7);
    if (s.deep && s.n[1] < 0) s.tone -= c.dark ?? 0.7;
    // (at night a bright wall is not a light: one that no lamp reaches goes back behind who stands before it)
    if (night) back(s);
  }
}

/** a bright wall goes back by as much as it is bright */
function back(/** @type {any} */ s, from = 0.42) { if (s.lamp || s.spr || s.glow || Math.abs(s.n[1]) >= 0.7 || s.U * s.V <= 0.02 || !s.m?.R?.length) return; const at = clamp(s.m.tone + s.tone, 0, s.m.R.length - 1), i = Math.floor(at), a = hexToOklab(s.m.R[i])[0], l = a + (hexToOklab(s.m.R[Math.min(i + 1, s.m.R.length - 1)])[0] - a) * (at - i); if (!(l > from)) return; const by = Math.min(1.5, (l - from) * 9); s.tone -= by; if (s.decals) s.decals = s.decals.map((/** @type {any} */ d) => (d.kind === 'rect' || d.kind === 'patch' ? { ...d, tone: (d.tone ?? 0) - by } : d)); }
const isDay = (/** @type {any} */ c, /** @type {any} */ P) => c.time !== undefined && c.time !== 'night' && (c.open || P.windows.length > 0);

// ---- which lamps burn ----------------------------------------------------------------------------------------------------------------------------------
const LOW = 1.75;
function chooseLamps(/** @type {any} */ sp, /** @type {any} */ c) {
  const deg = (Array.isArray(c.hue) ? c.hue : /** @type {any} */ (HUES)[c.hue ?? 'slate'])[0], all = sp.lampsList, L = sp.lane, gap = c.gap ?? 6.6, high = [];
  for (const l of all) {
    if (l.mine) { l.own = 'none'; l.beam = false; continue; }
    l.own = l.kind === 'sun' ? 'none' : l.kind === 'pane' ? (l.y <= LOW && l.r <= 8 && l.people !== false ? 'low' : 'none') : l.y <= LOW || l.glow ? 'low' : l.room || (!l.key && l.people === false && l.z > L + 3.2) ? 'room' : 'high';
    // (light that was only there to make a picture shine: pictures do that by themselves now)
    if (l.own !== 'none' && l.fixture === false && l.shadow === false && l.people === false && !l.glow) l.own = 'none';
    if (l.own === 'high') high.push(l); else if (l.own === 'none') l.people = false;
  }
  const worth = (/** @type {any} */ l) => (l.key ? 100 : 0) + l.k * (l.kind === 'down' ? 1.3 : 1) * (l.z < L * 0.9 ? 0.2 : l.z < L + 4 ? 1 : 0.6) * (l.fixture === false && l.kind === 'bulb' ? 0.3 : 1);
  high.sort((a, b) => worth(b) - worth(a) || a.i - b.i);
  const on = /** @type {any[]} */ ([]);
  // by day the windows are the light: a lamp burns only where there is none
  const P = planOf(sp), bright = isDay(c, P), byWindow = (/** @type {any} */ l) => c.open || P.windows.some((/** @type {any} */ w) => !w.side && w.k !== 0 && Math.abs(w.x - l.x) < 4.6);
  const mains = /** @type {any[]} */ (c.mains ?? []), near = (/** @type {any} */ l) => mains.some((m) => Math.abs(m.x - l.x) < m.reach && l.z > L * 0.9 && l.z < L + 6);
  for (const l of high) {
    if ((bright && !l.key && byWindow(l)) || near(l)) l.key = false; const take = l.key || (l.key !== false && l.k > 0.05 && on.every((o) => Math.abs(o.x - l.x) > gap || Math.abs(o.z - l.z) > (c.zgap ?? 2.9)));
    if (take) { on.push(l); continue; }
    // two lamps in one shade count as one
    l.own = 'none'; l.people = false; l.beam = false;
    if (!on.some((o) => Math.hypot(o.x - l.x, o.z - l.z) < 0.5)) { l.group = '~off'; sp.level('~off', 0); } else l.k = 0;
  }
  few(sp, c, on);
  for (const l of all) if (l.own === 'room' && !l.tint && c.room !== false) c.lowLight ? plain(l, c.room) : recolour(l, c.room ?? 'lamp', deg);
  for (const l of all) if (l.own === 'low' && !l.tint) { if (c.lowLight) { if (l.rgb[0] >= l.rgb[2] && l.rgb[0] < 2.6 * l.rgb[1]) plain(l, c.lowLight); continue; } warmth(l, deg); const [r, g] = l.rgb; if (deg < 100 && deg > 30 && g > 0.28 && g < 0.66 * r) l.rgb = [r, 0.66 * r, Math.max(l.rgb[2], 0.3 * r)]; }
  // (a lamp that is out does not shine as a picture either)
  for (const l of all) if (l.group === '~off' && l.rgb[0] < 2.2 * l.rgb[1]) for (const s of sp.surfs) if (s.spr && !s.lamp && s.U < 0.9 && Math.abs(s.p0[0] + s.U / 2 - l.x) < 0.3 && Math.abs(s.p0[2] - l.z) < 0.5 && Math.abs(s.p0[1] + s.V / 2 - l.y) < 1) s.spr = dark(s.spr);
  for (const l of all) if (l.wall) { const [r, g, b] = l.rgb; if (r > b * 1.08) l.rgb = [r, g * 0.8, b * 0.9]; }
  for (const l of on) burn(l, c, deg);
  return on;
}
const fires = (/** @type {any} */ sp) => [...sp.lampsList.filter(isFire), ...(sp.wants ?? []).filter((/** @type {any} */ w) => w.fire)];
const isFire = (/** @type {any} */ l) => l.k > 0.5 && l.y < 1.3 && l.kind !== 'pane' && (l.fire || (l.flicker === 'flame' && l.r > 2.5));
/** Of the lamps that burn few show their cone, and none hangs over a fire: the fire is the light there. Far down a hall they only lie on the floor; the rest is out */
function few(/** @type {any} */ sp, /** @type {any} */ c, /** @type {any[]} */ on) {
  // (metres between two cones, and the width in which no third one may stand: a medium picture has one, a wide one two)
  const ONE = Math.max(6.2, 400 / sp.ppm), TWO = ONE * 1.95, L = sp.lane, hot = fires(sp), cone = /** @type {any[]} */ ([]), all = on.slice(); on.length = 0;
  for (const l of all) {
    if (!l.key && l.kind === 'bulb' && l.y < 2.15 && !l.cord) { l.own = 'low'; l.wall = true; continue; }   // (on a wall, at the height of a head: a small light, no cone)
    const byFire = hot.some((h) => Math.abs(h.x - l.x) < 3.6 && Math.abs(h.z - l.z) < 4.5), deep = l.z > L + 4.6;
    const near = cone.filter((o) => Math.abs(o.x - l.x) < ONE), wide = cone.filter((o) => Math.abs(o.x - l.x) < TWO);
    if (!byFire && !deep && !near.length && !(wide.length > 1 && wide.some((a) => wide.some((b) => Math.abs(a.x - b.x) < TWO && Math.max(a.x, b.x, l.x) - Math.min(a.x, b.x, l.x) < TWO)))) { cone.push(l); on.push(l); continue; }
    if (deep && !byFire) { l.calm = true; on.push(l); continue; }
    l.own = 'none'; l.people = false; l.beam = false; l.key = false; l.group = '~off'; sp.level('~off', 0);
  }
}
/** one lamp that burns: a cone with a hard edge */
function burn(/** @type {any} */ l, /** @type {any} */ c, /** @type {number} */ deg) {
    l.own = 'key'; l.half = l.half ?? (l.kind === 'down' ? Math.min(l.angle, c.angle ?? 46) : c.angle ?? 46); if (c.lowLight) plain(l, c.lamp); else if (c.lamp && !l.tint) recolour(l, c.lamp, deg); else warmth(l, deg);
    if (l.kind === 'bulb') l.kind = 'down';
    l.angle = l.half / 0.62 * 0.94; l.air = l.air ? Math.max(l.air, 0.16) : c.air ?? 0.3; l.beam = !l.calm; l.group ??= 'house';
}

// ---- light that is there without a lamp over it ----------------------------------------------------------------------------------------------------------
const isWarm = (/** @type {number[]} */ v) => v[0] > v[2] * 1.08;
/**
 * What the story names is not left in the dark (space.wants = [{ x, y, z, live?, kind?, fire? }], metres), and two lights stand against each other (warm, cool). No lamp hangs for it: it is
 * the moon through the next window or the glass of a door, a storm lantern on the table, or the light of a room behind us that falls in through its door or window and lies over floor and wall.
 * Set once for the whole chapter: every picture of it has the same lights. @param {any} sp @param {any} c @param {any[]} on
 */
function given(sp, c, on) {
  if (c.open) return; const L = sp.lane, P = planOf(sp), day = isDay(c, P), W = sp.worldW / sp.ppm, hot = fires(sp), wants = [...(sp.wants ?? [])].filter((w) => !w.fire).sort((a, b) => Number(Boolean(a.live)) - Number(Boolean(b.live)) || a.x - b.x || a.z - b.z);
  const sky = lightColor(c.skyLight ?? (day ? 'day' : 'moon')), main = on.length ? isWarm(on[0].rgb) : hot.length ? true : !isWarm(sky), deg = (Array.isArray(c.hue) ? c.hue : /** @type {any} */ (HUES)[c.hue ?? 'slate'])[0], cold = deg < 130 || deg > 335 ? 0x78aaff : AGAINST.warm, glow = deg > 200 ? 0xffa23e : c.lowLight ?? AGAINST.cool;
  // (brown boards take the blue out of a light, violet ones the yellow: there it is stronger)
  const walls = sp.surfs.filter((/** @type {any} */ s) => !s.spr && !s.lamp && s.U > 0.9 && s.V > 0.9 && Math.abs(s.n[1]) < 0.7), lows = sp.lampsList.filter((/** @type {any} */ l) => l.own === 'low' && l.k > 0.3);
  const shut = (/** @type {number[]} */ a, /** @type {number[]} */ b) => walls.some((/** @type {any} */ s) => {
    const d = [0, 1, 2].map((k) => b[k] - a[k]), den = d[0] * s.n[0] + d[1] * s.n[1] + d[2] * s.n[2]; if (Math.abs(den) < 1e-6) return false; const t = ((s.p0[0] - a[0]) * s.n[0] + (s.p0[1] - a[1]) * s.n[1] + (s.p0[2] - a[2]) * s.n[2]) / den; if (t < 0.02 || t > 0.93) return false;
    const q = [0, 1, 2].map((k) => a[k] + d[k] * t - s.p0[k]), u = q[0] * s.eu[0] + q[1] * s.eu[1] + q[2] * s.eu[2], v = q[0] * s.ev[0] + q[1] * s.ev[1] + q[2] * s.ev[2]; return s.poly.some((/** @type {number[]} */ p) => p[0] > u) && s.poly.some((/** @type {number[]} */ p) => p[0] < u) && s.poly.some((/** @type {number[]} */ p) => p[1] > v) && s.poly.some((/** @type {number[]} */ p) => p[1] < v) && !(s.cut && s.cut(u, v));
  });
  /** does a burning lamp show the front of it? */
  const shows = (/** @type {any} */ l, /** @type {any} */ w) => { const dz = w.z - l.z, dy = l.y - w.y; return (w.live ? Math.abs(dz) < 2.4 : dz > 0.05 && dz < 3.4) && dy > 0.15 && Math.hypot(l.x - w.x, dz * 0.3) / dy < Math.tan((l.half ?? 46) * Math.PI / 180) * 0.92 && !shut([l.x, l.y, l.z], [w.x, w.y, w.z - 0.06]); };
  const near = (/** @type {any} */ l, /** @type {any} */ w) => l.z < w.z + (w.live ? 0.8 : -0.05) && Math.hypot(l.x - w.x, (l.y - w.y) * 0.5, l.z - w.z) < Math.min(1.9, l.r * 0.34);
  const wins = P.windows.filter((/** @type {any} */ w) => !w.side && w.k !== 0 && w.z < L + 7), falls = /** @type {{ x: number, warm: boolean }[]} */ ([]);
  if (!day) { if (c.skyLight && cold !== AGAINST.warm) c.skyLight = cold; for (const w of wins) w.main ??= 'moon'; }
  const hue = day ? (Math.max(...sky) - Math.min(...sky)) / Math.max(...sky) > 0.3 : true;      // (a grey day is neither warm nor cool)
  for (const w of wins) if (hue && (day || c.skyLight || w.main)) falls.push({ x: w.x + (day ? -0.8 : 0.9), warm: isWarm(sky) });
  const people = (/** @type {number} */ x, /** @type {any} */ color, k = 0.8, y = 1.5) => { sp.lamp({ x, y, z: L - 0.5, kind: 'bulb', fixture: false, color, k, r: 4, shadow: false }); const l = sp.lampsList[sp.lampsList.length - 1]; l.mine = true; l.own = 'none'; plain(l, color); };
  for (const h of hot) { falls.push({ x: h.x, warm: true }); if (h.fire === true && h.k === undefined) { people(h.x, 0xff8a3a, 2.4, 0.5); c.fill = (c.fill ?? 0.6) * 0.84; } } for (const l of lows) if (l.k > 0.5 && l.r > 2 && l.z < L + 5) falls.push({ x: l.x, warm: isWarm(l.rgb) }); for (const l of on) falls.push({ x: l.x, warm: isWarm(l.rgb) });
  const spills = /** @type {number[]} */ ([]);
  /** the light of the room behind us: a door of warm light, a window of cool one */
  const spill = (/** @type {number} */ x, /** @type {number} */ z, /** @type {any} */ color, k = 1) => {
    const rgb = lightColor(color), warm = isWarm(rgb), s = h1(x * 5 + 2) > 0.5 ? 0.3 : -0.3, from = L - 2.3, way = Math.max(1.4, z - from), d = unit([s, warm ? -0.17 : -0.26, 1]);
    c.casts.push({ t: 'pane', soft: true, x: x - s * way, z: from, y: 1.3, ...(warm ? { w: 1.05, h: 2, y0: 0.35, cols: 1, rows: 1 } : { w: 1.3, h: 1.35, y0: 0.95, cols: 2, rows: 2, bar: 0.05 }), dir: d, rgb: warm ? rgb : pale(color), k: (warm ? 4 : 7) * k, r: way + 4.5 });
    people(x - s * 0.8, color, 0.8 * k); spills.push(x); falls.push({ x, warm });
  };
  const room = (/** @type {number} */ x) => spills.length < 1 + W / 7 && !hot.some((h) => Math.abs(h.x - x) < 3.4) && spills.every((v) => Math.abs(v - x) > 3.4);
  let lanterns = 0;
  // (a door: the night comes through its glass and lies on the floor, and the window behind us throws its panes on it)
  if (!day) for (const w of wants) if (/^(front_|back_)?door|gate/.test(w.kind ?? '') && w.z > L - 0.2) { glass(sp, c, w, people, falls, cold); if (room(w.x) && !on.some((l) => shows(l, w))) spill(w.x + 0.2, w.z, main ? cold : glow, 0.5); }
  for (const w of wants) {
    // (people carry the light of any lamp near them; a thing needs one that falls on it. Dark between two lights is wanted)
    if (on.some((l) => shows(l, w) || (w.live && Math.abs(l.x - w.x) < 3)) || lows.some((/** @type {any} */ l) => near(l, w)) || hot.some((h) => Math.abs(h.x - w.x) < 2.4 && Math.abs(h.z - w.z) < 2.4) || spills.some((x) => Math.abs(x - w.x) < 0.9)) continue;
    const win = wins.find((/** @type {any} */ q) => Math.abs(q.x + (day ? -0.8 : 0.9) - w.x) < 2.2 && q.z > w.z - 0.1); if (win) { if (!day) { people(win.x + 1.2, c.skyLight ?? cold, 0.7); } continue; }
    const beside = falls.filter((q) => Math.abs(q.x - w.x) < 5), cool = beside.length ? beside.filter((q) => q.warm).length * 2 >= beside.length : main;
    if (/table|desk|bench|counter|altar/.test(w.kind ?? '') && lanterns < 2) { lantern(sp, w.x + 0.32, 0.8, w.z - 0.02, c.lowLight ?? 0xffb060, 1.2, 4); falls.push({ x: w.x, warm: true }); lanterns++; continue; }
    if (room(w.x)) spill(w.x, w.z, cool ? cold : glow);
  }
  // both lights near every lamp and fire
  for (const q of falls.slice()) {
    if (falls.some((v) => v.warm !== q.warm && Math.abs(v.x - q.x) < 5.2)) continue;
    const x = [3.6, -3.6, 4.4, -4.4].map((d) => q.x + d).find((v) => v > 2 && v < W - 2 && room(v) && !on.some((l) => Math.abs(l.x - v) < 2.6)); if (x !== undefined) spill(x, L + 1.6, q.warm ? cold : glow);
  }
}
/** the colour of a light that falls in from outside, a little paler than the lamp of that name */
const pale = (/** @type {any} */ color) => { const r = lightColor(color), t = Math.max(...r); return r.map((/** @type {number} */ v) => 0.06 + 0.94 * v / t); };
/** the night through the glass of a door: it lies before it on the floor */
function glass(/** @type {any} */ sp, /** @type {any} */ c, /** @type {any} */ w, /** @type {any} */ people, /** @type {any[]} */ falls, /** @type {any} */ color) {
  c.casts.push({ t: 'pane', soft: true, x: w.x, y: 1.5, z: w.z - 0.08, w: 1, h: 1.25, y0: 0.95, cols: 2, rows: 2, bar: 0.05, dir: unit([h1(w.x) > 0.5 ? 0.3 : -0.3, -1, -0.6]), rgb: pale(color), k: 14, r: 5 }); people(w.x, color, 2.6); falls.push({ x: w.x, warm: false }); void sp;
}
/** a storm lantern that stands or hangs: y its foot */
function lantern(/** @type {any} */ sp, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ z, /** @type {any} */ color, k = 2, r = 6) {
  sp.sprite({ x, y, z, w: 0.3, h: 0.42, keep: true, paint(/** @type {any} */ pb, /** @type {number} */ W, /** @type {number} */ H) {
    const c = W >> 1, q = Math.max(1, Math.round(W * 0.26)), t = Math.round(H * 0.34), b = H - 3; pb.line(c - q, t, c, 0, 0x4a5058); pb.line(c, 0, c + q, t, 0x4a5058); pb.rect(c - q - 1, t, q * 2 + 3, 1, 0x4a5058); pb.rect(c - q - 1, b, q * 2 + 3, 3, 0x343a42);
    pb.brush({ emis: 140 }); pb.rect(c - q, t + 1, q * 2 + 1, b - t - 1, 0xffc870); pb.rect(c, t + 2, 1, Math.max(1, b - t - 3), 0xfff0c0); pb.brush({ emis: 0 });
  } });
  sp.lamp({ x, y: y + 0.2, z: z - 0.3, kind: 'bulb', fixture: false, color: 'lamp', k, r }); const l = sp.lampsList[sp.lampsList.length - 1]; l.own = 'low'; l.fire = l.stand = true; plain(l, color); return l;
}
/** how high the ceiling is there (1e9: none) */
const roofOver = (/** @type {any} */ sp, /** @type {number} */ x, /** @type {number} */ z) => { let H = 1e9; for (const s of sp.surfs) if (!s.lamp && s.n[1] < -0.7 && s.V * s.U > 2) { const a = [0, 1, 2].map((k) => Math.min(s.p0[k], s.p0[k] + s.eu[k] * s.U + s.ev[k] * s.V)), b = [0, 1, 2].map((k) => Math.max(s.p0[k], s.p0[k] + s.eu[k] * s.U + s.ev[k] * s.V)); if (x > a[0] && x < b[0] && z > a[2] && z < b[2] && a[1] > 2) H = Math.min(H, a[1]); } return H; };
/** the other of the two lights: what stands against a warm lamp, against a cool one */
const AGAINST = { warm: 0x93b8f0, cool: 0xffb054 };
/** the same for a place that sets its lamps by itself (cabins, caves): every second lamp of the row takes the other colour; in a low dark one (cabin, cave)
 * who stands far from any lamp gets one on the beam @param {any} sp @param {string} [kind] @param {string} [mood] */
export function takeTurns(sp, kind = '', mood = '') {
  if (!sp?.lampsList || PLANS.has(sp)) return; if (MOODS[mood]?.time === 'night' || /cave|mine|tunnel|sewer/.test(kind)) for (const s of sp.surfs) if (!s.far) back(s, 0.26);
  const L = sp.lane; let more = 0;
  if (kind === 'ship_cabin' || kind === 'mine_cave') for (const w of sp.wants ?? []) {
    if (!w.live || more > 2 || sp.lampsList.some((/** @type {any} */ l) => l.kind !== 'sun' && l.k > 0.3 && l.z < L + 4 && Math.abs(l.x - w.x) < 2.8)) continue;
    lantern(sp, w.x + (h1(w.x) > 0.5 ? 1.1 : -1.1), 0, L + 0.7, 0xffb060, 1.6, 5.5); more++;
  }
  const warm = (/** @type {number[]} */ v) => v[0] > v[2] * 1.08, red = (/** @type {number[]} */ v) => v[0] > 2.6 * v[1];
  const row = sp.lampsList.filter((/** @type {any} */ l) => l.kind !== 'sun' && l.k > 0.3 && l.r > 2 && l.people !== false && !red(l.rgb) && l.z > L * 0.8 && l.z < L + 6).sort((/** @type {any} */ a, /** @type {any} */ b) => a.x - b.x || a.z - b.z); if (row.length < 2) return;
  const n = row.filter((/** @type {any} */ l) => warm(l.rgb)).length; if (n && n < row.length) return; let last = row[0].x;
  for (const l of row.slice(1)) { if (l.stand) { last = l.x; continue; } const d = l.x - last; if (d > 1.5) { if (d < 9 && !l.counter) { plain(l, n ? AGAINST.warm : AGAINST.cool); l.k *= 1.2; l.counter = true; last = l.x + 2; } else last = l.x; } }
}
/** ground on which a lantern can stand */
const DRY = new Set(['forest', 'farm', 'field', 'snow', 'mountain_pass', 'desert', 'jungle_island', 'graveyard', 'camp']);
/**
 * Out of doors: the night above is the cool one of the two lights (the sky goes over to it, moon or street are stronger), and where the story has somebody and nothing warm burns,
 * a storm lantern hangs on a stake behind him. @param {any} sp @param {string} kind @param {string | undefined} name of the mood @param {() => void} paint
 */
export function openAir(sp, kind, name, paint) {
  const M = name ? MOODS[name] : undefined; if (!sp?.sky || !M?.open) { paint(); return; }
  const had = sp.sky, cool = hexToOklab(M.sky ?? 0x9cc8f4), h = Math.atan2(cool[2], cool[1]), night = M.time === 'night';
  const blue = hexToOklab(0x5f83b4), bh = Math.atan2(blue[2], blue[1]);
  // (at dusk it is blue above and has the colour of the hour along the land)
  if (!night && M.time === 'day' && name === 'sepia') sp.sky = (/** @type {any} */ q) => had.call(sp, q?.ramp ? { ...q, ramp: q.ramp.map((/** @type {number} */ v, /** @type {number} */ i) => { if (i > 2) return v; const l = hexToOklab(v)[0]; return oklabToHex(l * 1.1 + 0.02, Math.cos(bh) * 0.05, Math.sin(bh) * 0.05); }) } : q);
  if (night) sp.sky = (/** @type {any} */ q) => had.call(sp, q?.ramp ? { ...q, ramp: q.ramp.map((/** @type {number} */ v, /** @type {number} */ i) => { const [l, a, b] = hexToOklab(v), c = Math.max(Math.hypot(a, b), 0.03); return oklabToHex(l * (1.12 + i * 0.05), Math.cos(h) * c, Math.sin(h) * c); }) } : q);
  try { paint(); } finally { sp.sky = had; }
  for (const l of sp.lampsList) if (l.kind === 'sun' && night) l.k *= 2;
  if (!DRY.has(kind)) return;
  const L = sp.lane, warm = sp.lampsList.filter((/** @type {any} */ l) => l.kind !== 'sun' && l.kind !== 'pane' && l.k > 0.5 && l.rgb[0] > l.rgb[2] * 1.15 && l.z > L - 2 && l.z < L + 7).map((/** @type {any} */ l) => l.x), W = sp.worldW / sp.ppm; let n = 0;
  for (const w of (sp.wants ?? []).filter((/** @type {any} */ q) => q.live)) {
    if (n > 1 + Math.floor(W / 24) || warm.some((/** @type {number} */ x) => Math.abs(x - w.x) < 7)) continue;
    const taken = (/** @type {number} */ x) => sp.surfs.some((/** @type {any} */ s) => s.spr && Math.abs(s.p0[2] - L) < 1.6 && Math.abs(s.p0[0] + s.U / 2 - x) < s.U / 2 + 0.3) || sp.wants.some((/** @type {any} */ q) => Math.abs(q.x - x) < 0.6), x = [1.5, -1.5, 2.1, -2.1, 2.8, -2.8].map((d) => w.x + d).find((v) => v > 1 && v < W - 1 && !taken(v)); if (x === undefined) continue;
    const z = L + 0.9, y = 1.35; warm.push(x); n++;
    sp.sprite({ x, y: 0, z, w: 0.62, h: y + 0.42, keep: true, paint(/** @type {any} */ pb, /** @type {number} */ Wp, /** @type {number} */ Hp, /** @type {number} */ s) {
      const c = Math.round(Wp * 0.3), g = Math.round(Wp * 0.66), t = Math.max(1, Math.round(0.1 * s)), bot = Math.round(0.42 * s); pb.rect(c, t, Math.max(2, Math.round(0.05 * s)), Hp - t, 0x3a2d26); pb.rect(c, t, 1, Hp - t, 0x5a473a); pb.rect(c, t, g - c + 1, 1, 0x5a473a);
      const r = Math.max(1, Math.round(0.07 * s)); pb.rect(g - r - 1, t + 2, r * 2 + 3, 1, 0x4a5058); pb.rect(g - r - 1, bot, r * 2 + 3, 2, 0x343a42); pb.brush({ emis: 200 }); pb.rect(g - r, t + 3, r * 2 + 1, bot - t - 3, 0xffc870); pb.rect(g, t + 4, 1, Math.max(1, bot - t - 5), 0xfff0c0); pb.brush({ emis: 0 });
    } });
    sp.lamp({ x: x + 0.1, y: y + 0.1, z: z - 0.25, kind: 'bulb', fixture: false, color: 'lamp', k: 2.4, r: 8 }); plain(sp.lampsList[sp.lampsList.length - 1], M.low ?? 0xffb060);
  }
}
/** a light of just this colour */
function plain(/** @type {any} */ l, /** @type {any} */ hex) { const r = lightColor(hex), t = Math.max(...r); l.rgb = r.map((/** @type {number} */ v) => v / t); }

// ---- the main light that is not a lamp -------------------------------------------------------------------------------------------------------------------
/** chooses the kind of main light the place can have, notes where it falls (c.mains) and what casts it (c.casts) */
function mainLight(/** @type {any} */ sp, /** @type {any} */ c) {
  const P = planOf(sp), L = sp.lane, mains = c.mains = /** @type {any[]} */ ([]), casts = c.casts = /** @type {any[]} */ ([]); if (!c.main) return;
  const wins = P.windows.filter((/** @type {any} */ w) => !w.side && w.k !== 0 && w.z < L + 9), doors = P.doors.filter((/** @type {any} */ d) => d.open && d.z < L + 9), lows = sp.lampsList.filter((/** @type {any} */ l) => l.y <= LOW && l.k > 0.4 && l.z > L * 0.9 && l.z < L + 6 && (l.fire || l.kind === 'pane' || l.fixture !== false || l.glow));
  const has = /** @type {Record<string, number>} */ ({ lamp: 1, window: wins.length, blinds: wins.length, street: wins.length, door: doors.length, low: lows.length, skylight: c.roof && !c.open ? 1 : 0, torch: 1 });
  const wish = (Array.isArray(c.main) ? c.main : [c.main]).filter((/** @type {string} */ m) => { if (!(m in has)) throw new Error(`no main light "${m}" (have: ${Object.keys(has).join(' ')})`); return has[m]; });
  const kind = c.kind = wish.length ? wish[((c.turn ?? 0) % Math.min(2, wish.length) + Math.min(2, wish.length)) % Math.min(2, wish.length)] : 'lamp', rgb = lightColor((kind === 'door' ? c.doorLight : kind === 'skylight' ? c.roofLight : null) ?? c.lamp ?? 'lamp'), W = sp.worldW / sp.ppm, gone = /** @type {number[]} */ ([]);
  const people = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ z, /** @type {any} */ color, k = 0.7) => { sp.lamp({ x, y, z, kind: 'bulb', fixture: false, color, k, r: 5, shadow: false }); const l = sp.lampsList[sp.lampsList.length - 1]; l.mine = true; plain(l, color); };
  if (kind === 'window' || kind === 'blinds' || kind === 'street') for (const w of wins) { w.main = kind; /* a small window leaves the lamp on */ const size = (w.w ?? 1) * (w.h ?? 1) * (kind === 'blinds' ? 1 : 1 - (w.blind ?? 0)) * (w.y0 > 2 ? 0.5 : 1); if (size > 1) mains.push({ x: w.x + 0.8, reach: c.time === 'day' ? 3.4 : size > 2.6 ? 2.4 : 1.2 }); people(w.x + 1.2, 1.6, L + 0.9, c.skyLight ?? 'moon'); }
  if (c.skyLight) for (const w of c.time === 'night' ? P.windows : [...P.windows, ...P.doors.filter((/** @type {any} */ d) => d.open)]) pane(sp, w, c);
  if (kind === 'door') for (const d of doors) { const s = h1(d.x * 7) > 0.5 ? 0.3 : -0.3; casts.push({ t: 'pane', x: d.x, z: d.z + 0.1, w: d.w ?? 1, h: (d.h ?? 2.1) - 0.05, y0: 0.02, cols: 1, rows: 1, dir: unit([s, -0.27, -0.9]), rgb, k: 3.4, r: 9, y: (d.h ?? 2.1) / 2, soft: true }); mains.push({ x: d.x + s * 2, reach: 3.6 }); people(d.x + s * 2, 1.4, L + 0.9, c.doorLight ?? c.lamp ?? 'lamp'); }
  if (kind === 'low') for (const l of lows) { l.main = true; mains.push({ x: l.x, reach: 3.2 }); }
  if (kind === 'skylight') for (let x = -1 + 4 * h1((c.turn ?? 0) + 5); x < W + 3; x += 9.5) {
    let H = 1e9; for (const s of sp.surfs) if (!s.lamp && s.n[1] < -0.7 && s.V * s.U > 4) { const a = [0, 1, 2].map((k) => Math.min(s.p0[k], s.p0[k] + s.eu[k] * s.U + s.ev[k] * s.V)), b = [0, 1, 2].map((k) => Math.max(s.p0[k], s.p0[k] + s.eu[k] * s.U + s.ev[k] * s.V)); if (x > a[0] && x < b[0] && L + 1.4 > a[2] && L + 1.4 < b[2]) H = Math.min(H, a[1]); }
    if (H > 7 || H < 2.3) continue; gone.push(x);
    casts.push({ t: 'roof', x, y: H, z: L + 0.9, w: 3.2, d: 1.9, cols: 3, rows: 2, dir: unit([0.3, -1, 0.22]), rgb, k: 3.9, r: 14 }); mains.push({ x: x + 0.9, reach: 4.6 }); people(x + 0.8, 2.6, L + 0.9, c.roofLight ?? c.lamp, 0.9);
    for (let i = 0; i < 3; i++) for (let j = 0; j < 2; j++) { sp.face([x - 1.6 + i * 1.08, H - 0.015, L - 0.05 + j * 0.97], [1, 0, 0], [0, 0, 1], 1, 0.89, { mat: { k: 'plain', ramp: 'CLOTH', tone: 3 }, glow: 1, n: [0, -1, 0], shadow: false }); const q = sp.surfs[sp.surfs.length - 1]; q.m = { ...q.m, R: [0.35, 0.5, 0.65, 0.8, 0.92].map((v) => rgb.reduce((h, w) => (h << 8) | Math.round(255 * v * Math.pow(w / Math.max(...rgb), 0.45)), 0)) }; }
  }
  if (kind === 'torch') { let last = -1e9; const spots = [...P.focus, ...P.doors].filter((q) => q.z > L + 0.7 && q.z < L + 7 && q.x > 0 && q.x < W); for (const q of (spots.length ? spots : P.windows).sort((a, b) => a.x - b.x)) { if (q.x - last < 9) continue; last = q.x; const s = h1(q.x * 3) > 0.5 ? 1 : -1, ty = clamp((q.y0 ?? 0) + (q.h ?? 1.6) * 0.5, 1, 1.9), from = [q.x - s * 1.8, 1.65, L + 0.1], ax = unit([q.x - from[0], ty - from[1], q.z - from[2]]); casts.push({ t: 'spot', x: from[0], y: from[1], z: from[2], ax, tan: 0.27, rgb, k: 2.2, r: 13 }); mains.push({ x: q.x, reach: 3.8 }); people(q.x - s, 1.5, L + 1, c.lamp, 0.5); } }
}
const h1 = (/** @type {number} */ v) => { const q = Math.sin(v * 127.1 + 11.7) * 43758.5453; return q - Math.floor(q); };
/** the glass of a window the main light comes through shines in its colour */
function pane(/** @type {any} */ sp, /** @type {any} */ w, /** @type {any} */ c) {
  const t = lightColor(c.skyLight), on = w.main || c.time === 'day', top = Math.max(...t), [deg, grey] = Array.isArray(c.hue) ? c.hue : [258, 0.03], own = oklabToHex(0.62, Math.cos(deg * Math.PI / 180) * grey * 1.2, Math.sin(deg * Math.PI / 180) * grey * 1.2), C = on ? t.map((/** @type {number} */ v) => Math.round(255 * Math.pow(v / top, 0.45))) : [own >> 16, (own >> 8) & 255, own & 255];
  for (const s of sp.surfs) {
    if (!s.spr || s.lamp) continue; const x = s.p0[0] + s.eu[0] * s.U / 2; if (Math.abs(x - w.x) > (w.w ?? 1) * 0.6 + 0.2 || s.p0[2] < w.z - 0.1 || s.p0[2] > w.z + 2.8 || s.p0[1] + s.V < (w.y0 ?? 1) || s.V < (w.h ?? 1) * 0.5) continue;
    const Q = s.spr.pb, A = Q.albedo.slice(), U = Q.aux.slice(); let any = false;
    for (let i = 0; i < A.length; i += 4) if (U[i] && U[i + 1] > 8) { any = true; const l = 0.3 + 0.7 * Math.max(A[i], A[i + 1], A[i + 2]) / 255; for (let k = 0; k < 3; k++) A[i + k] = Math.round(C[k] * l * (on ? 0.84 : 0.66)); if (on) U[i + 1] = Math.min(255, Math.max(U[i + 1], 96)); }
    if (any) s.spr = { ...s.spr, pb: Object.create(Q, { albedo: { value: A }, aux: { value: U } }) };
  }
}

/** @type {WeakMap<any, any>} */ const OUT = new WeakMap();
function dark(/** @type {any} */ spr) { let n = OUT.get(spr.pb); if (!n) { const A = spr.pb.albedo.slice(), U = spr.pb.aux.slice(); for (let i = 0; i < A.length; i += 4) if (U[i + 1] > 30) { U[i + 1] = 0; A[i] = A[i] * 0.34; A[i + 1] = A[i + 1] * 0.38; A[i + 2] = A[i + 2] * 0.46; } n = Object.create(spr.pb, { albedo: { value: A }, aux: { value: U } }); OUT.set(spr.pb, n); } return { ...spr, pb: n }; }
/** the colour of a lamp for the stuffs of this place: warm light on blue walls turns olive, on brown ones red, so it gives a little of its green or takes some */
function warmth(/** @type {any} */ l, /** @type {number} */ deg) { const [r, g, b] = l.rgb; if (!(r > g && g > b)) return; l.rgb = deg > 130 && deg < 310 ? [r, g * 0.78, b * 0.8] : [r, Math.min(1, g * 1.16), Math.min(1, b * 1.3)]; }
function recolour(/** @type {any} */ l, /** @type {any} */ name, /** @type {number} */ deg) { const r = lightColor(name), t = Math.max(...r); l.rgb = r.map((/** @type {number} */ v) => v / t); warmth(l, deg); }

// ---- light ----------------------------------------------------------------------------------------------------------------------------------------------
function cast(/** @type {any} */ sp, /** @type {any} */ c) {
  const lamps = sp.lampsList, L = sp.lane, f = sp.f, groups = [...new Set(lamps.map((/** @type {any} */ l) => l.group).filter(Boolean))], P0 = planOf(sp), time = c.time ?? 'night', bright = isDay(c, P0), fill = (c.fill ?? 0.6) * (bright ? (time === 'day' ? 1.7 : 1.25) : 0.64), SK = /** @type {any} */ (SKY)[time] ?? SKY.night;
  // (red stuffs give back the least light: their lamps burn a little stronger)
  const deg = (Array.isArray(c.hue) ? c.hue : /** @type {any} */ (HUES)[c.hue ?? 'slate'])[0], red = time === 'night' && (deg < 50 || deg > 335) ? 1.22 : 1;
  /** @type {any[]} */ const src = [];
  for (const l of lamps) {
    if (l.own === 'none' || !(l.k > 0.02)) continue;
    const at = { g: groups.indexOf(l.group), rgb: l.rgb, x: l.x, y: l.y, z: l.z, wall: l.wall, len: l.kind === 'tube' ? l.len / 2 : 0, along: l.along };
    if (l.own === 'key') src.push({ ...at, t: 'cone', deep: l.calm ? 0.4 : c.deep ?? 3.4, tan: Math.tan(l.half * Math.PI / 180), r: Math.max(l.r, l.y * 2.6), k: clamp(l.k, 1.1, 1.5) * 1.2 * (c.k ?? 1.2) * (l.rgb[2] < 0.5 ? 1.35 : 1) * (l.calm ? 0.6 : 1) * (1 - 0.25 * (sp.worn ?? 0)) * red });
    else if (isFire(l)) src.push({ ...at, rgb: l.stand ? l.rgb : [1, 0.4, 0.13], t: 'fire', r: l.stand ? 3 : l.own ? 3.4 : clamp(l.r * 1.4, 4.4, 6), k: l.stand ? 4.6 : l.own ? 3.4 : clamp(l.k * 7, 4, 7) });
    else if (l.own === 'room') src.push({ ...at, t: 'room', r: Math.min(l.r, 7), k: clamp(l.k * 0.55, 0.3, 0.9) * (c.rooms ?? 1) });
    else src.push({ ...at, t: 'low', r: l.r * (c.low ?? 0.6) * (l.main ? 1.3 : 1), k: clamp(l.k * 1.25, 0.5, 1.6) * (l.main ? 1.5 : 1) * 1.25 * red, up: l.kind === 'pane' || l.fire || l.y < 0.72 || (l.fixture === false && l.glow) });
  }
  const skyK = time === 'night' ? c.sky ?? 1 : 1;
  if (skyK > 0) for (const w of P0.windows) { const d = unit(c.dir ?? (w.main === 'street' ? [h1(w.x) > 0.5 ? 0.62 : -0.62, -0.36, -0.7] : w.main ? [0.5, -0.46, -0.72] : SK[2])); if (w.side || w.k === 0) continue; const rgb = lightColor(c.skyLight ?? SK[0]), t = Math.max(...rgb); src.push({ t: 'pane', g: groups.indexOf('sky'), rgb: rgb.map((/** @type {number} */ v) => (!c.skyLight && (time === 'night' || time === 'day') ? v / t * 0.5 + 0.5 : v / t)), k: (c.skyLight ? (w.main ? c.sky : 0.9) : SK[1] * skyK * (w.main ? c.moonK ?? 1 : 1)) * (w.k ?? 1), dir: d, x: w.x, y: (w.y0 ?? 1) + (w.h ?? 1) / 2, z: w.z, w: w.w ?? 1, h: (w.h ?? 1) * (1 - (w.main === 'blinds' ? 0 : w.blind ?? 0)), y0: w.y0 ?? 1, cols: w.main === 'blinds' ? 1 : w.cols ?? 2, rows: w.main === 'blinds' ? Math.max(4, Math.round((w.h ?? 1) / 0.27)) : w.rows ?? 2, bar: w.main === 'blinds' ? 0.062 : 0.05, r: 11 }); }
  for (const q of c.casts ?? []) { const t = Math.max(...q.rgb); src.push({ g: -1, len: 0, ...q, rgb: q.rgb.map((/** @type {number} */ v) => v / t) }); }
  // (open to the sky: an arcade, a hall of glass: what stands in the way makes the shape)
  const sun = c.sun ?? (c.open && bright ? 0.5 : 0);
  if (sun) { const d = unit(c.dir ?? SK[2]), rgb = lightColor(SK[0]), t = Math.max(...rgb); src.push({ t: 'sun', g: groups.indexOf('sky'), rgb: rgb.map((/** @type {number} */ v) => v / t * 0.5 + 0.5), k: SK[1] * sun, dir: d, x: 0, y: 0, z: 0, r: 1e9 }); }
  // who throws a shadow
  const occ = sp.surfs.filter((/** @type {any} */ s) => (s.shadow || (sun && s.spr && s.V > 3 && s.U > 1.5)) && !s.lamp && !s.far).map((/** @type {any} */ s) => { const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9]; for (let i = 0; i < s.P3.length; i++) { const k = i % 3, v = s.P3[i]; if (v < lo[k]) lo[k] = v; if (v > hi[k]) hi[k] = v; } return { s, p: s.p0, n: s.n, e: s.eu, v: s.ev, U: s.U, V: s.V, d: s.n[0] * s.p0[0] + s.n[1] * s.p0[1] + s.n[2] * s.p0[2], lo, hi, poly: s.poly.length === 4 && s.poly[1][0] === s.U && s.poly[2][0] === s.U && s.poly[2][1] === s.V ? null : s.poly }; });
  const inside = (/** @type {number[][]} */ P, /** @type {number} */ u, /** @type {number} */ v) => { let a = false, b = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) { const k = (P[i][0] - P[j][0]) * (v - P[j][1]) - (P[i][1] - P[j][1]) * (u - P[j][0]); if (k > 1e-6) a = true; else if (k < -1e-6) b = true; if (a && b) return false; } return true; };
  const shut = (/** @type {any[]} */ list, /** @type {any} */ self, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ z, /** @type {number} */ dx, /** @type {number} */ dy, /** @type {number} */ dz) => {
    for (let i = 0; i < list.length; i++) {
      const q = list[i]; if (q.s === self) continue; const den = q.n[0] * dx + q.n[1] * dy + q.n[2] * dz; if (den > -1e-6 && den < 1e-6) continue;
      const t = (q.d - q.n[0] * x - q.n[1] * y - q.n[2] * z) / den; if (t < 0.004 || t > 0.97) continue;
      const a = x + dx * t - q.p[0], b = y + dy * t - q.p[1], e = z + dz * t - q.p[2], u = a * q.e[0] + b * q.e[1] + e * q.e[2]; if (u < 0 || u > q.U) continue;
      const v = a * q.v[0] + b * q.v[1] + e * q.v[2]; if (v < 0 || v > q.V || (q.poly && !inside(q.poly, u, v))) continue;
      if (q.s.spr && !q.s.shadow) { const pc = q.s.spr, tx = Math.floor(u * pc.s), ty = pc.h - 1 - Math.floor(v * pc.s); if (tx < 0 || ty < 0 || tx >= pc.w || ty >= pc.h || pc.pb.aux[(ty * pc.w + tx) * 4] === 0) continue; }   // (an arcade is a picture with holes)
      if (i) { list[i] = list[0]; list[0] = q; } return true;
    }
    return false;
  };
  const D = [0, 0, 0];
  /** how much of a lamp comes to a point (without shadow), and the way to it in D */
  const reach = (/** @type {any} */ l, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ z, /** @type {number[]} */ n, /** @type {boolean} */ pic) => {
    if (l.t === 'sun') { const d = l.dir; if (-(n[0] * d[0] + n[1] * d[1] + n[2] * d[2]) < 0.05) return 0; for (let k = 0; k < 3; k++) D[k] = -d[k] * 30; return l.k; }
    if (l.t === 'pane') {
      const d = l.dir, t = (l.z - z) / -d[2]; if (t < 0.05 || t > l.r) return 0;
      if (!pic && -(n[0] * d[0] + n[1] * d[1] + n[2] * d[2]) < 0.05) return 0;
      const u = (x - d[0] * t - l.x) / l.w + 0.5, v = (y - d[1] * t - l.y0) / l.h; if (u < 0 || u > 1 || v < 0 || v > 1) return 0;
      const a = u * l.cols, b = v * l.rows, m = l.bar ?? 0.05; if (!pic) { const du = Math.abs(a - Math.round(a)) * l.w / l.cols, dv = Math.abs(b - Math.round(b)) * l.h / l.rows; if ((du < m && Math.round(a) > 0 && Math.round(a) < l.cols) || (dv < m && Math.round(b) > 0 && Math.round(b) < l.rows)) return 0; }
      D[0] = -d[0] * (t - 0.06); D[1] = -d[1] * (t - 0.06); D[2] = -d[2] * (t - 0.06); if (l.soft) { const e = Math.min(Math.min(u, 1 - u) * l.w, Math.min(v, 1 - v) * l.h); return e < 0.08 ? l.k * 0.4 : t > l.r * 0.72 ? l.k * 0.6 : l.k; } return l.k;
    }
    if (l.t === 'roof') {
      const d = l.dir, t = (l.y - y) / -d[1]; if (t < 0.05 || t > l.r) return 0; if (!pic && -(n[0] * d[0] + n[1] * d[1] + n[2] * d[2]) < 0.05) return 0;
      const a = ((x - d[0] * t - l.x) / l.w + 0.5) * l.cols, b = ((z - d[2] * t - l.z) / l.d + 0.5) * l.rows; if (a < 0 || a > l.cols || b < 0 || b > l.rows) return 0;
      if (!pic) { const i = Math.round(a), j = Math.round(b); if ((i > 0 && i < l.cols && Math.abs(a - i) * l.w / l.cols < 0.05) || (j > 0 && j < l.rows && Math.abs(b - j) * l.d / l.rows < 0.05)) return 0; }
      D[0] = -d[0] * (t - 0.1); D[1] = -d[1] * (t - 0.1); D[2] = -d[2] * (t - 0.1); return l.k;
    }
    if (l.t === 'spot') {
      const ex = x - l.x, ey = y - l.y, ez = z - l.z, t = ex * l.ax[0] + ey * l.ax[1] + ez * l.ax[2]; if (t < 0.3 || t > l.r) return 0; if (!pic && n[0] * ex + n[1] * ey + n[2] * ez > -0.01) return 0;
      const a = Math.sqrt(Math.max(0, ex * ex + ey * ey + ez * ez - t * t)) / t / l.tan; D[0] = -ex; D[1] = -ey; D[2] = -ez; return a < 0.8 ? l.k * 1.5 : a < 1 ? l.k * 0.55 : 0;
    }
    let dx = l.x - x, dy = l.y - y, dz = l.z - z; if (l.len) { if (l.along === 'z') dz += clamp(-dz, -l.len, l.len); else dx += clamp(-dx, -l.len, l.len); }
    D[0] = dx; D[1] = dy; D[2] = dz; const r2 = dx * dx + dy * dy + dz * dz; if (r2 > l.r * l.r) return 0;
    if (!pic && n[0] * dx + n[1] * dy + n[2] * dz <= 0.01) return 0;
    if (l.t === 'fire') { const up = Math.abs(n[2]) > 0.7 && !pic, e = Math.hypot(dx, dy, up ? dz * 0.35 : dz) / l.r * (up ? 1.8 : 1), w = Math.abs(n[0]) > 0.7 && !pic ? 0.16 : Math.abs(n[1]) < 0.7 && !pic ? 0.34 : n[1] < -0.7 ? 0.3 : 1; return l.k * w * (e < 0.34 ? 1 : e < 0.62 ? 0.45 : 0.14); }
    if (l.t === 'cone') {
      // (on a wall that runs away from us it is a weak round shape in two steps, not a slab)
      if (!pic && Math.abs(n[0]) > 0.7) { if (dy <= 0.02) return 0; const a = Math.hypot(dx, dz) / dy / l.tan; return a < 0.55 ? l.k * 0.42 : a < 0.95 ? l.k * 0.2 : 0; }
      // (a wall behind the lamp shows the cone as if it stood nearer to it: the triangle of light the eye knows)
      if (dy <= 0.02 || (!pic && Math.abs(n[1]) < 0.7 && Math.abs(n[2]) > 0.7 && Math.abs(dz) > l.deep)) return 0; const a = Math.hypot(dx, dz * (Math.abs(n[1]) > 0.7 ? 0.8 : 0.14)) / dy / l.tan; return a < 0.5 && !(l.len && n[1] > 0.7 && !pic) ? l.k * 1.95 : a < 1 ? l.k * (Math.abs(n[1]) > 0.7 ? 1 : 0.9) : 0;
    }
    const e = r2 / (l.r * l.r); if (l.t === 'room') return l.k * (n[1] < -0.7 ? 0.4 : 1); if (n[1] < -0.7 && !pic) return l.up || e > 0.1 ? 0 : l.k * 0.5; if (Math.abs(n[1]) < 0.7 && !pic) { if (Math.abs(n[0]) > 0.7) return l.wall ? 0 : e < 0.12 ? l.k * 0.35 : e < 0.3 ? l.k * 0.16 : 0; if (l.up || Math.abs(dz) > 1.6) return 0; if (l.wall) return e < 0.05 ? l.k * 0.6 : e < 0.15 ? l.k * 0.3 : 0; const h = Math.abs(dy); return e < 0.5 && h > 0.1 && Math.abs(dx) < h * 0.62 + 0.16 ? l.k * (e < 0.16 ? 0.95 : 0.6) : 0; } return e < 0.22 ? l.k : e < 0.55 ? l.k * 0.4 : 0;
  };
  for (const s of sp.surfs) {
    const M0 = s.lm, n0 = M0.length; for (let i = 0; i < n0; i++) M0[i] *= fill;
    s.mix = null; s.mixAt = -1; s.had = null; if (s.front) { for (let i = 0; i < n0; i++) M0[i] *= 0.3; s.lg = null; continue; } if (s.far) continue;
    const cx = s.cx, cy = s.cy, cz = s.cz, R = s.cr, mine = src.filter((l) => { if (l.t === 'sun') return true; if (l.t === 'roof' || l.t === 'spot') return Math.hypot(cx - l.x, cz - l.z) < 9 + R; if (l.t === 'pane') return Math.hypot(cx - l.x, cy - l.y, cz - l.z) < l.r + R && (l.dir[2] > 0 ? cz + R > l.z : cz - R < l.z); return Math.hypot(cx - l.x, cy - l.y, cz - l.z) < l.r + R + l.len && (l.t !== 'cone' || cy - R < l.y); });
    s.lg = null; if (!mine.length) continue;
    const one = !!s.spr; let lw = s.lw, lh = s.lh;
    if (!one || (s.U > 0.8 && s.V > 0.8 && mine.some((l) => l.soft))) { let t = one ? 0.12 : clamp(4.2 / (f / Math.max(L * 0.5, Math.min(cz, Math.max(L, cz - R)))), 0.08, 0.3); while ((s.U / t + 2) * (s.V / t + 2) > 52000) t *= 1.2; const w2 = Math.max(lw, Math.min(700, Math.ceil(s.U / t) + 1)), h2 = Math.max(lh, Math.min(500, Math.ceil(s.V / t) + 1)); if (w2 !== lw || h2 !== lh) { const N = new Float32Array(w2 * h2 * 3); for (let j = 0; j < h2; j++) { const y = j / (h2 - 1) * (lh - 1) * 0.9999, b = Math.floor(y), v = y - b, b1 = Math.min(lh - 1, b + 1); for (let i = 0; i < w2; i++) { const x = i / (w2 - 1) * (lw - 1) * 0.9999, a = Math.floor(x), u = x - a, a1 = Math.min(lw - 1, a + 1); for (let k = 0; k < 3; k++) N[(j * w2 + i) * 3 + k] = (M0[(b * lw + a) * 3 + k] * (1 - u) + M0[(b * lw + a1) * 3 + k] * u) * (1 - v) + (M0[(b1 * lw + a) * 3 + k] * (1 - u) + M0[(b1 * lw + a1) * 3 + k] * u) * v; } } s.lm = N; s.lw = lw = w2; s.lh = lh = h2; } }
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
          if (!one && l.t !== 'low' && l.t !== 'fire') {
            if (!list) {
              // the box round this piece and its lamp
              const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9]; for (const [a, b] of [[i0, j0], [i1 - 1, j0], [i0, j1 - 1], [i1 - 1, j1 - 1]]) for (let k = 0; k < 3; k++) { const p = s.p0[k] + s.eu[k] * (a / (lw - 1) * s.U) + s.ev[k] * (b / (lh - 1) * s.V), far = l.t === 'pane' || l.t === 'sun' || l.t === 'roof', e = far ? p + D[k] : [l.x, l.y, l.z][k], m = far ? 0.9 : l.len; lo[k] = Math.min(lo[k], p, e - m); hi[k] = Math.max(hi[k], p, e + m); }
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
