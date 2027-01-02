// @ts-check
// Reusable SCP horror entities, anomalies, and 1st-person flashlight POV helpers
// for Miya's Exit Interview (Pixelcore).
// Keeps the channel's dark atmospheric pixel-art aesthetic while delivering genuine
// unsettling mystery/SCP tension (no cheap bright jump-scare flashes, no cartoon gore).

import { Z, hash1, hash2 } from '../engine/pixelcore.js';
import { createBody } from '../engine/body.js';
import { onTwo } from '../engine/body/onTwo.js';
import { VIEWS } from '../engine/anim/sheet.js';
import { SLATE, TIMBER, BRONZE, PAPER, RAIN, SET_RAMPS, lightColor } from './palette.js';
import { bayer, clamp, createArt, dyer, laneOf, smooth } from './physics.js';
import { createPerson, lookOf, roleOf, WARDROBE } from './people.js';
import { bonesOf, createFigure } from './portraits/figure.js';

const TAU = Math.PI * 2;

const PALE_SKIN = [0x1a1e26, 0x353c48, 0x5c6676, 0x8d97a6, 0xbec7d4];
const EYE_PALE  = [0x6e8896, 0xb8d4e0, 0xedf7ff];
const EYE_RED   = [0x6a1414, 0xb82420, 0xff5a4a];
const VOID_DARK = [0x040508, 0x090c12, 0x111722, 0x1b2332];
const BRASS_HI  = [0x4a341e, 0x8a6a3b, 0xc9a46a, 0xe8d0a0, 0xfff0c8];
const CERAMIC   = [0x3c424c, 0x6a7380, 0x9aa4b2, 0xcfd6e0, 0xf0f4f8];

/**
 * Draw unsettling glowing eyes watching from deep darkness.
 * Eyes blink asynchronously and subtly track a target X position.
 */
export function drawWatcherEyes(r, x, y, t, opts = {}) {
  const {
    pairs = 1,
    spread = 22,
    red = false,
    seed = 1,
    alpha = 1,
    z = Z.ACTOR - 0.02,
    lookDx = 0,
  } = opts;
  if (alpha <= 0.05) return;
  const pal = red ? EYE_RED : EYE_PALE;
  const emis = Math.round((red ? 190 : 165) * Math.min(1, alpha));
  const b = r.batch.style({ z, occ: 0, emis });

  for (let i = 0; i < pairs; i++) {
    const phase = (t * (0.35 + (i % 3) * 0.11) + seed * 1.7 + i * 2.3) % 4.5;
    if (phase > 4.28) continue; // eerie slow blink
    const ox = x + (i - (pairs - 1) / 2) * spread + Math.round(Math.sin(seed + i * 3.1) * 5);
    const oy = y + Math.round(Math.cos(seed * 1.3 + i * 2.7) * 6);
    const sep = 5 + (i % 2);
    const shift = Math.max(-1, Math.min(1, Math.round(lookDx)));
    // Soft outer halo + crisp bright pupil dot
    b.rect(ox - sep, oy, 3, 2, pal[0])
     .rect(ox + sep - 2, oy, 3, 2, pal[0])
     .rect(ox - sep + 1 + shift, oy, 1, 1, pal[2])
     .rect(ox + sep - 1 + shift, oy, 1, 1, pal[2]);
  }
}

/**
 * Draw a tall, impossibly proportioned dark humanoid anomaly lurking in shadows.
 * Subtle head tilt, elongated hanging arms, and optional glowing eyes.
 * Can step closer between light flickers via `proximity` (0..1).
 */
export function drawShadowStalker(r, x, groundY, t, opts = {}) {
  const {
    scale = 1.0,
    proximity = 0.5,
    redEyes = false,
    tilt = 0.22,
    z = Z.ACTOR - 0.01,
    visible = true,
  } = opts;
  if (!visible) return;
  const s = scale * (0.85 + proximity * 0.45);
  const h = Math.round(78 * s);
  const w = Math.round(16 * s);
  const sway = Math.round(Math.sin(t * 0.9) * 1.5);
  const headTilt = Math.round(Math.sin(t * 0.55) * 2.5 + tilt * 6);
  const topY = groundY - h;

  const b = r.batch.style({ z, occ: 180, emis: 0 });
  // Elongated legs
  if (opts.travel === undefined) {
    b.rect(x - Math.round(5 * s), groundY - Math.round(36 * s), Math.max(2, Math.round(3 * s)), Math.round(36 * s), VOID_DARK[0]);
    b.rect(x + Math.round(2 * s), groundY - Math.round(36 * s), Math.max(2, Math.round(3 * s)), Math.round(36 * s), VOID_DARK[1]);
  } else {
    // travel: px it has come so far, along dir (1 | -1). A foot stays where it was set down until the next step; the step itself is quick, the wait long
    const stride = 15 * s, d = opts.dir ?? 1, u = Math.max(0, opts.travel) / stride, n = Math.floor(u), go = smooth((u - n - 0.55) / 0.45), lw = Math.max(2, Math.round(3 * s));
    for (const side of [0, 1]) { const moves = (n & 1) === side, set = moves ? n - 1 + 2 * go : n, fx = x + d * (set - u + 0.5) * stride + (side ? 2 : -3) * s, lift = moves ? Math.sin(go * Math.PI) * 4 * s : 0, kx = (x + fx) / 2 + d * (2 + lift) * s, c = VOID_DARK[side]; b.line(x + (side ? 2 : -2) * s, groundY - 36 * s, kx, groundY - 18 * s - lift, lw, c).line(kx, groundY - 18 * s - lift, fx, groundY - 1 - lift, lw, c).rect(Math.round(fx - 1), Math.round(groundY - 2 - lift), Math.round(4 * s), 2, c); }
  }
  // Hunched gaunt torso
  b.rect(x - Math.round(w / 2) + sway, topY + Math.round(14 * s), w, Math.round(30 * s), VOID_DARK[0]);
  b.rect(x - Math.round(w / 2) + 2 + sway, topY + Math.round(16 * s), Math.max(2, w - 4), Math.round(24 * s), VOID_DARK[1]);
  // Unnaturally long arms reaching nearly to the floor
  const armLen = Math.round(48 * s);
  b.line(x - Math.round(w / 2) + sway, topY + Math.round(17 * s), x - Math.round(w * 0.9) - 2 + sway, topY + Math.round(17 * s) + armLen, Math.max(2, Math.round(2.4 * s)), VOID_DARK[0]);
  b.line(x + Math.round(w / 2) + sway, topY + Math.round(17 * s), x + Math.round(w * 0.9) + 3 + sway, topY + Math.round(17 * s) + armLen, Math.max(2, Math.round(2.4 * s)), VOID_DARK[0]);
  // Pale spindly fingers at the ends
  b.rect(x - Math.round(w * 0.9) - 3 + sway, topY + Math.round(17 * s) + armLen, 3, 4, PALE_SKIN[1]);
  b.rect(x + Math.round(w * 0.9) + 2 + sway, topY + Math.round(17 * s) + armLen, 3, 4, PALE_SKIN[1]);
  // Tilted head
  const hx = x - Math.round(5 * s) + sway + headTilt;
  const hy = topY;
  b.rect(hx, hy, Math.round(11 * s), Math.round(14 * s), VOID_DARK[0]);
  b.rect(hx + 2, hy + 2, Math.round(7 * s), Math.round(10 * s), VOID_DARK[2]);

  // Hollow staring eyes
  drawWatcherEyes(r, hx + Math.round(5 * s), hy + Math.round(6 * s), t, {
    pairs: 1,
    red: redEyes,
    alpha: 0.95,
    z: z - 0.005,
  });
}

/**
 * Draw pale, grasping hands emerging from a wall crack, vent, or behind glass.
 * `reach` (0..1) controls how far the fingers extend; `dir` = 1 (right) or -1 (left).
 */
export function drawReachingHands(r, x, y, t, opts = {}) {
  const {
    count = 2,
    reach = 1.0,
    dir = -1,
    z = Z.PROP - 0.03,
  } = opts;
  if (reach <= 0.05) return;
  const b = r.batch.style({ z, occ: 90, emis: 0 });
  for (let i = 0; i < count; i++) {
    const oy = y + i * 16;
    const ext = Math.round((8 + 14 * reach + Math.sin(t * 2.4 + i * 1.9) * 2.2) * dir);
    // Forearm emerging from crack
    b.line(x, oy, x + ext, oy + Math.round(Math.sin(t * 1.3 + i) * 2), 4, PALE_SKIN[1]);
    b.line(x, oy - 1, x + ext, oy - 1 + Math.round(Math.sin(t * 1.3 + i) * 2), 2, PALE_SKIN[3]);
    // 4 splayed pale fingers gripping the air / edge
    const tipX = x + ext;
    const tipY = oy + Math.round(Math.sin(t * 1.3 + i) * 2);
    for (let f = -1; f <= 2; f++) {
      const fx = tipX + dir * (5 + (f === 0 || f === 1 ? 2 : 0));
      const fy = tipY + f * 2 + Math.round(Math.sin(t * 4 + f + i) * 0.8);
      b.line(tipX, tipY + f, fx, fy, 1, PALE_SKIN[4]);
    }
  }
}

/**
 * Draw a suspended anomaly inside a glowing amber containment vat.
 * Slowly floats, then turns its head toward the viewer and presses a hand to the glass.
 */
export function drawVatSpecimen(r, cx, cy, t, opts = {}) {
  const {
    awake = 0, // 0 = dormant floating, 1 = awake staring & pressing glass
    z = Z.PROP - 0.015,
  } = opts;
  const bob = Math.round(Math.sin(t * 1.1) * 3.5);
  const y = cy + bob;
  const b = r.batch.style({ z, occ: 120, emis: 0 });

  // Pale curled torso & drifting limbs
  b.rect(cx - 7, y - 10, 14, 24, PALE_SKIN[0]);
  b.rect(cx - 5, y - 8, 10, 18, PALE_SKIN[2]);
  // Hanging legs
  b.line(cx - 4, y + 14, cx - 7, y + 32 + Math.round(Math.sin(t * 1.4) * 2), 3, PALE_SKIN[1]);
  b.line(cx + 4, y + 14, cx + 6, y + 30 + Math.round(Math.cos(t * 1.2) * 2), 3, PALE_SKIN[1]);
  // Head (lifts up when awake)
  const headY = y - 22 - Math.round(awake * 3);
  b.rect(cx - 6, headY, 12, 13, PALE_SKIN[1]);
  b.rect(cx - 4, headY + 2, 8, 9, PALE_SKIN[3]);

  if (awake > 0.35) {
    // Hand pressed directly against the glass
    const hx = cx + 10;
    const hy = y - 6 + Math.round(Math.sin(t * 6) * (awake > 0.8 ? 1 : 0));
    b.line(cx + 6, y - 2, hx, hy, 2, PALE_SKIN[2]);
    b.rect(hx - 2, hy - 3, 5, 6, PALE_SKIN[4]);
    // Sudden pale eyes snapping open
    drawWatcherEyes(r, cx, headY + 5, t, { pairs: 1, red: false, alpha: awake, z: z - 0.005 });
  }
}

/**
 * Draw an imposing close-range Ceramic Warden (white glazed hood + brass horn face
 * glowing from within + pulsing red/amber telemetry seams).
 */
export function drawWardenClose(r, x, groundY, t, opts = {}) {
  const {
    scale = 1.25,
    alarm = 1.0,
    z = Z.ACTOR - 0.015,
  } = opts;
  const s = scale;
  const h = Math.round(92 * s);
  const w = Math.round(30 * s);
  const topY = groundY - h;
  const breath = Math.round(Math.sin(t * 1.8) * 1.5);
  const b = r.batch.style({ z, occ: 160, emis: 0 });

  // Heavy ceramic robe & bolted bronze boots
  b.rect(x - Math.round(w * 0.55), topY + Math.round(24 * s) + breath, Math.round(w * 1.1), Math.round(62 * s), CERAMIC[0]);
  b.rect(x - Math.round(w * 0.45), topY + Math.round(26 * s) + breath, Math.round(w * 0.9), Math.round(56 * s), CERAMIC[2]);
  b.rect(x - Math.round(w * 0.3), topY + Math.round(28 * s) + breath, Math.round(w * 0.6), Math.round(50 * s), CERAMIC[3]);
  // Heavy shoulders
  b.rect(x - Math.round(w * 0.72), topY + Math.round(22 * s) + breath, Math.round(w * 1.44), Math.round(14 * s), CERAMIC[1]);
  b.rect(x - Math.round(w * 0.65), topY + Math.round(23 * s) + breath, Math.round(w * 1.3), Math.round(8 * s), CERAMIC[4]);
  // Hooded ceramic cowl
  b.rect(x - Math.round(12 * s), topY + breath, Math.round(24 * s), Math.round(25 * s), CERAMIC[1]);
  b.rect(x - Math.round(10 * s), topY + 2 + breath, Math.round(20 * s), Math.round(21 * s), CERAMIC[4]);
  // Hollow dark recess inside hood
  b.rect(x - Math.round(7 * s), topY + Math.round(6 * s) + breath, Math.round(14 * s), Math.round(14 * s), VOID_DARK[0]);
  // Protruding brass acoustic horn face
  b.rect(x - Math.round(5 * s), topY + Math.round(9 * s) + breath, Math.round(10 * s), Math.round(8 * s), BRASS_HI[2]);
  b.rect(x - Math.round(3 * s), topY + Math.round(11 * s) + breath, Math.round(6 * s), Math.round(4 * s), VOID_DARK[0]);

  // Glowing inner core inside the horn + red alarm slit
  const pulse = 0.55 + 0.45 * Math.sin(t * 7.5);
  r.batch.style({ z: z - 0.01, occ: 0, emis: Math.round(210 * alarm * pulse) })
    .rect(x - Math.round(2 * s), topY + Math.round(12 * s) + breath, Math.round(4 * s), Math.round(2 * s), EYE_RED[2])
    .rect(x - 1, topY + Math.round(34 * s) + breath, 2, Math.round(18 * s), EYE_RED[1]);
}

/**
 * First-person POV flashlight vignette + dynamic spotlight cone that sweeps organically
 * across the frame (simulating the protagonist's handheld beam searching the dark).
 * Returns the world-space { lx, ly, targetX, targetY } so the caller can also check what is illuminated.
 */
export function addPovFlashlight(r, camX, camY, W, H, t, opts = {}) {
  const {
    sweepX = 0.5, // normalized 0..1 inside viewport
    sweepY = 0.46,
    strength = 4.2,
    angle = 26,
    flicker = 1.0,
    color = [1.0, 0.93, 0.78],
  } = opts;
  const handX = camX + Math.round(W * 0.54 + Math.sin(t * 1.7) * 5);
  const handY = camY + Math.round(H * 0.94 + Math.cos(t * 2.3) * 3);
  const aimX = camX + Math.round(W * sweepX + Math.sin(t * 1.1) * 14);
  const aimY = camY + Math.round(H * sweepY + Math.cos(t * 0.85) * 9);
  const dir = Math.atan2(aimY - handY, aimX - handX);

  r.addLight({
    name: 'pov_flashlight',
    kind: 'spot',
    x: handX,
    y: handY,
    color,
    intensity: strength * flicker,
    radius: 360,
    dir,
    angle,
    edge: 12,
    width: 8,
    scatter: 0.72,
    front: 10,
  });
  // Subtle bounce light right where the beam hits
  r.addLight({
    name: 'pov_bounce',
    kind: 'point',
    x: aimX,
    y: aimY,
    color,
    intensity: 0.95 * flicker,
    radius: 110,
    scatter: 0.45,
  });
  return { handX, handY, aimX, aimY };
}

/**
 * Draw a brief crisp dark cinematic cut veil (0.18s fade at shot cuts so hard cuts feel filmic, never jarring).
 */
export function drawShotCutFade(r, camX, camY, W, H, cutAlpha) {
  if (cutAlpha <= 0.04) return;
  const bands = Math.min(4, Math.ceil(cutAlpha * 4));
  const b = r.batch.style({ z: 0.02, occ: 0, emis: 0 });
  if (bands >= 3) {
    b.rect(camX, camY, W, H, VOID_DARK[0]);
  } else {
    const h = Math.round(H * 0.25 * bands);
    b.rect(camX, camY, W, h, VOID_DARK[0]);
    b.rect(camX, camY + H - h, W, h, VOID_DARK[0]);
  }
}

// =====================================================================================================================================
// HORROR v2: the kit of the eerie figures, and HORROR_EFFECTS (anomalies.js puts them into ANOMALY_EFFECTS with its own).
//
//   HORROR_EFFECTS[kind].make(ctx, opts) → { reset(), update(dt, t, shot, wind), draw(r, t, shot) }          the contract of every *_EFFECTS table
//
// HOW FAR IT HAS COME is `k`, 0..1, and belongs to the director:
//   k: 0.4                        as far as that, reached in `rise` seconds from the moment it begins (t0), gone in `fall` seconds before t1
//   k: [[0, 0], [8, 0.3], [20, 1]]   seconds since it began, and how far it is then: holds, creeps, comes
//   k: (s) => 0..1                seconds since it began
// What moves only when nobody looks goes one step at each CUT (nearing, mannequins, deadChannel); steps: [s, …] are more such moments (it is not there for
// half a second, then it is elsewhere). `k` is then the furthest it may come.
//
// WHAT MAKES THEM WORK (sources in D qa/living_anomalies/STATUS.md): two tones, dark grey for what is not there, and one pale accent at most · it is never announced: no
// light, no sound, no camera on it · it stands still while everything else breathes · a wrong size, place or timing, not a monster's face · eyes late or never ·
// something of it runs out of the picture. Nothing here flashes, nothing bleeds.

/** seconds since an entry began → how far it has come, 0..1 @param {any} o @param {{ k?: any, rise?: number, fall?: number }} [d] */
export function force(o, d = {}) {
  const K = o.k ?? d.k ?? 1, rise = o.rise ?? d.rise ?? 6, fall = o.fall ?? d.fall ?? 1.5, a = o.t0 ?? 0, b = o.t1 ?? Infinity;
  return (/** @type {number} */ t) => {
    if (t < a - 1e-4 || t > b + 1e-4) return 0;
    const s = t - a, out = b < Infinity && fall > 0 ? smooth((b - t) / fall) : 1;
    if (typeof K === 'function') return clamp(K(s), 0, 1) * out;
    if (typeof K === 'number') return clamp(K, 0, 1) * (rise > 0 ? smooth(s / rise) : 1) * out;
    let i = 0; while (i < K.length - 1 && K[i + 1][0] <= s) i++;
    const p = K[i], q = K[i + 1]; return clamp(q && s > p[0] ? p[1] + (q[1] - p[1]) * smooth((s - p[0]) / Math.max(1e-3, q[0] - p[0])) : p[1], 0, 1) * out;
  };
}
/** Cuts since it began, counted as they come: what moves only unseen. steps: seconds since t0 that count as one. @param {any} o */
export function cuts(o) {
  let n = 0, last = -1; const more = o.steps ?? [], a = o.t0 ?? 0;
  return {
    reset() { n = 0; last = -1; },
    tick(/** @type {any} */ shot) { const i = shot?.index ?? 0; if (last >= 0 && i !== last) n++; last = i; },
    at: (/** @type {number} */ t) => n + more.filter((/** @type {number} */ s) => t - a >= s).length,
    /** is it away just now? */ gone: (/** @type {number} */ t) => more.some((/** @type {number} */ s) => t - a >= s - 0.3 && t - a < s + 0.2),
  };
}

// ---- pictures of bodies ----------------------------------------------------------------------------------------------------------------
/** dark grey: what is not there. The last one is the edge that the light finds. */
export const GHOST = Object.freeze([0x06080c, 0x0a0e15, 0x111722, 0x1b2431, 0x324052]);
/** the one pale accent */
export const PALLID = Object.freeze([0x2b3038, 0x4d545e, 0x78808a, 0xa3aab0, 0xcdd1d0]);
/** wet skin that no light likes */
const WET = Object.freeze([0x0c1216, 0x182226, 0x2b393b, 0x46565a, 0x6d8084]);
/** tones of fog one step darker than itself, by night and by day */
const FOGS = Object.freeze([0x0d131b, 0x141c27, 0x1c2634, 0x28333f, 0x35404a, 0x424d57, 0x505c66, 0x5e6a75]);
/** the style of a shade laid over the picture */
const BONE = Object.freeze([0x1c1812, 0x4e4636, 0x8f8366, 0xc6b992]);
const SHADE = Object.freeze({ blend: 'alpha', lit: false, on: null, ramp: null, thin: 0, gain: 1, absorb: 1, onMat: false, air: false, parallax: null });
/**
 * What somebody draws, as dots: x, y = where its left top lies from the place it was drawn at.
 * @typedef {{ x: number, y: number, w: number, h: number, C: Int32Array, head?: number[], mat?: number }} Dots      mat: the material most of it has, if asked for (deep)
 * @param {(r: any) => void} draw it must draw round 0, 0 @param {boolean} [deep] what is farther away is drawn first, as in the film @returns {Dots}
 */
export function dotsOf(draw, deep = false, camera = { x: 0, y: 0 }) {
  let L = /** @type {number[]} */ ([]), z = 0, mat = 0; const Mats = new Map(), Zs = /** @type {number[]} */ ([]);
  /** @type {any} */ const b = { style: (/** @type {any} */ q) => { z = q?.z ?? z; mat = q?.mat ?? mat; return b; }, rect(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {number} */ c) { L.push(Math.round(x), Math.round(y), Math.max(1, Math.round(w)), Math.max(1, Math.round(h)), c); Zs.push(z); Mats.set(mat, (Mats.get(mat) ?? 0) + w * h); return b; },
    line(/** @type {number} */ x0, /** @type {number} */ y0, /** @type {number} */ x1, /** @type {number} */ y1, /** @type {number} */ w, /** @type {number} */ c) { const n = Math.max(1, Math.ceil(Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0)))), q = Math.max(1, Math.round(w)); for (let i = 0; i <= n; i++) b.rect(x0 + ((x1 - x0) * i) / n - (q - 1) / 2, y0 + ((y1 - y0) * i) / n - (q - 1) / 2, q, q, c); return b; },
    circle(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ q, /** @type {number} */ c) { for (let j = -Math.ceil(q); j <= q; j++) { const e = Math.sqrt(Math.max(0, q * q - j * j)); if (e > 0.3) b.rect(x - e, y + j, e * 2, 1, c); } return b; } };
  draw({ batch: b, addLight() {}, camera, time: 0, lens() {}, fx: null });
  if (deep) { const A = L; L = Zs.map((_, i) => i).sort((p, q) => Zs[q] - Zs[p] || p - q).flatMap((i) => A.slice(i * 5, i * 5 + 5)); }
  let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
  for (let i = 0; i < L.length; i += 5) { x0 = Math.min(x0, L[i]); y0 = Math.min(y0, L[i + 1]); x1 = Math.max(x1, L[i] + L[i + 2]); y1 = Math.max(y1, L[i + 1] + L[i + 3]); }
  if (x1 < x0) return { x: 0, y: 0, w: 1, h: 1, C: new Int32Array(1).fill(-1) };
  const w = x1 - x0, h = y1 - y0, C = new Int32Array(w * h).fill(-1);
  for (let i = 0; i < L.length; i += 5) for (let j = 0; j < L[i + 3]; j++) { const a = (L[i + 1] - y0 + j) * w + L[i] - x0; C.fill(L[i + 4], a, a + L[i + 2]); }
  return { x: x0, y: y0, w, h, C, ...(deep ? { mat: [...Mats].sort((a, b) => b[1] - a[1])[0][0] } : {}) };
}
/** Draw dots at a place. f(u, v, c) → a colour or -1: u, v from the left top. dir -1: mirrored. @param {any} r @param {Dots} B @param {number} x @param {number} y
 * @param {{ z?: number, emis?: number, occ?: number, dir?: number, f?: (u: number, v: number, c: number) => number }} [q] */
export function layDots(r, B, x, y, q = {}) {
  const b = r.batch.style({ z: q.z ?? Z.ACTOR, occ: q.occ ?? 0, emis: q.emis ?? 0 }), X = Math.round(x), Y = Math.round(y) + B.y, { w, h, C } = B, f = q.f, d = (q.dir ?? 1) < 0;
  for (let v = 0; v < h; v++) { let run = -1, from = 0; for (let u = 0; u <= w; u++) { let c = u < w ? C[v * w + u] : -1; if (c >= 0 && f) c = f(u, v, c); if (c === run) continue; if (run >= 0) b.rect(d ? X - B.x - u : X + B.x + from, Y + v, u - from, 1, run); run = c; from = u; } }
}
/** The same dots as a shadow on what lies at z or behind it: soft by one px, `a` dark, thinned toward `fade` (v → 0..1). @param {any} r @param {Dots} B @param {number} x @param {number} y
 * @param {{ z: number, a?: number, dir?: number, color?: number, keep?: (u: number, v: number) => boolean }} q */
export function castDots(r, B, x, y, q) {
  const X = Math.round(x), Y = Math.round(y) + B.y, { w, h, C } = B, d = (q.dir ?? 1) < 0, a = q.a ?? 0.6, col = q.color ?? 0x04060a, fx = r.fx;
  fx.style({ blend: 'alpha', z: q.z, lit: false, gain: 1, on: null, ramp: null, thin: 0, absorb: 1, onMat: false, air: false, parallax: null });
  for (let v = 0; v < h; v++) { let from = -1; for (let u = 0; u <= w; u++) { const on = u < w && C[v * w + u] >= 0 && (!q.keep || q.keep(u, v)); if (on && from < 0) from = u; if (!on && from >= 0) { const L = u - from, x0 = d ? X - B.x - u : X + B.x + from; fx.rect(x0 - 1, Y + v, L + 2, 1, col, a * 0.45); fx.rect(x0, Y + v, L, 1, col, a * 0.75); from = -1; } } }
}
/** rows said again: the part between shares a and b of the height (0 = the top) becomes k times as long. Dots stay dots. @param {Dots} B @param {number[][]} parts @returns {Dots} */
export function stretch(B, parts) {
  const rows = []; let acc = 0, head = B.head ? B.head[1] : 0, feet = -B.y;
  for (let v = 0; v < B.h; v++) { let k = 1; for (const [a, b, q] of parts) if (v >= a * B.h && v < b * B.h) k = q; acc += k; while (acc >= 1) { rows.push(v); acc -= 1; } }
  const C = new Int32Array(B.w * rows.length); rows.forEach((v, i) => C.set(B.C.subarray(v * B.w, (v + 1) * B.w), i * B.w));
  const at = (/** @type {number} */ v) => { const i = rows.findIndex((q) => q >= v); return i < 0 ? rows.length : i; }, y = -at(feet);
  return { x: B.x, y, w: B.w, h: rows.length, C, head: B.head && [B.head[0], y + at(head - B.y), B.head[2]] };
}

// ---- shapes of our own: limbs as tapered rods, lit by their roundness ------------------------------------------------------------------
/** a rod [x0, y0, r0, x1, y1, r1, tone?]: thick r0 at one end, r1 at the other; later ones lie over earlier ones @typedef {number[]} Rod */
/**
 * Rods → dots at their true size: a lit and a shaded side, a dark seam where one lies over another. lx, ly: where the light comes from · mid: step of the ramp · span: how far light and shade go from it
 * @param {Rod[]} P @param {{ ramp: ArrayLike<number>, lx?: number, ly?: number, mid?: number, span?: number, seam?: number, grain?: number, seed?: number, head?: number[] }} q @returns {Dots}
 */
export function modelled(P, q) {
  const R = q.ramp, lx = q.lx ?? -0.66, ly = q.ly ?? -0.75, mid = q.mid ?? 2, span = q.span ?? 1.6, seam = q.seam ?? 1, top = R.length - 1;
  let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9; for (const p of P) { x0 = Math.min(x0, p[0] - p[2], p[3] - p[5]); x1 = Math.max(x1, p[0] + p[2], p[3] + p[5]); y0 = Math.min(y0, p[1] - p[2], p[4] - p[5]); y1 = Math.max(y1, p[1] + p[2], p[4] + p[5]); }
  x0 = Math.floor(x0) - 1; y0 = Math.floor(y0) - 1; const w = Math.ceil(x1) - x0 + 1, h = Math.ceil(y1) - y0 + 1, C = new Int32Array(w * h).fill(-1), I = new Int16Array(w * h).fill(-1), T = new Float32Array(w * h);
  P.forEach((p, i) => {
    const [ax, ay, ra, bx, by, rb] = p, dx = bx - ax, dy = by - ay, L = dx * dx + dy * dy, m = Math.max(ra, rb) + 1;
    for (let y = Math.max(0, Math.floor(Math.min(ay, by) - m - y0)); y < Math.min(h, Math.max(ay, by) + m - y0 + 1); y++) for (let x = Math.max(0, Math.floor(Math.min(ax, bx) - m - x0)); x < Math.min(w, Math.max(ax, bx) + m - x0 + 1); x++) {
      const X = x + x0 + 0.5 - ax, Y = y + y0 + 0.5 - ay, t = L ? clamp((X * dx + Y * dy) / L, 0, 1) : 0, r = Math.max(0.62, ra + (rb - ra) * t), ex = X - dx * t, ey = Y - dy * t, d = Math.hypot(ex, ey); if (d > r) continue;
      const a = y * w + x; I[a] = i; T[a] = mid + (p[6] ?? 0) + (r < 0.9 ? 0.25 * span : ((ex * lx + ey * ly) / r) * span);
    }
  });
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const a = y * w + x, i = I[a]; if (i < 0) continue; let t = T[a]; const o = (/** @type {number} */ b, /** @type {boolean} */ ok) => ok && I[b] > i + 1; if (seam && (o(a - 1, x > 0) || o(a - w, y > 0))) t -= seam; if (q.grain) t += (hash2(x >> 1, y >> 1, q.seed ?? 3) - 0.5) * q.grain; const f = Math.floor(t); C[a] = R[clamp(f + (t - f > bayer(x, y) * 0.22 + 0.39 ? 1 : 0), 0, top)]; }
  return { x: x0, y: y0, w, h, C, head: q.head };
}
/** Fingers and a hand at the end of an arm: px of the hand's length `l`, direction `a` (radians, 0 down, + to the right), spread, curl (+ toward `side`) @param {number} x @param {number} y @param {number} l @param {number} a @param {{ spread?: number, curl?: number, side?: number, long?: number, thick?: number, seed?: number, tone?: number }} [q] @returns {Rod[]} */
export function handRods(x, y, l, a, q = {}) {
  const sp = q.spread ?? 0.2, cu = q.curl ?? 0.3, s = q.side ?? 1, lg = q.long ?? 1, th = q.thick ?? 1, sd = q.seed ?? 1, tn = q.tone ?? 0, go = (/** @type {number} */ X, /** @type {number} */ Y, /** @type {number} */ A, /** @type {number} */ n) => [X + Math.sin(A) * n, Y + Math.cos(A) * n], P = /** @type {Rod[]} */ ([]), px = Math.cos(a), py = -Math.sin(a), pl = l * 0.46;
  // the palm: two rods side by side, broader at the knuckles
  for (const k of [-1, 1]) { const [X, Y] = go(x, y, a, pl); P.push([x + px * k * l * 0.09, y + py * k * l * 0.09, l * 0.14, X + px * k * l * 0.13, Y + py * k * l * 0.13, l * 0.135, tn]); }
  for (let i = 0; i < 4; i++) {
    const u = (i - 1.5) / 1.5, len = l * 0.56 * lg * [0.86, 1, 0.94, 0.72][s > 0 ? i : 3 - i] * (0.94 + 0.12 * hash1(i, sd)), A0 = a + u * sp + (hash1(i, sd + 1) - 0.5) * 0.14, c = cu * (0.8 + 0.5 * hash1(i, sd + 2)) * s, r = l * 0.062 * th; let [X, Y] = go(x, y, a, pl * 0.98); X += px * u * l * 0.19; Y += py * u * l * 0.19; let A = A0;
    for (const [n, e, r0] of [[0.44, 0.35, 1.08], [0.32, 1, 0.95], [0.26, 1.1, 0.8]]) { A += c * e; const [X1, Y1] = go(X, Y, A, len * n); P.push([X, Y, r * r0, X1, Y1, r * r0 * 0.92, tn + (i & 1 ? 0.25 : 0)]); X = X1; Y = Y1; }
  }
  { const A = a - s * (0.85 - cu * 0.3), [X0, Y0] = go(x, y, a, l * 0.12), bx = X0 - px * s * l * 0.15, by = Y0 - py * s * l * 0.15, [X1, Y1] = go(bx, by, A, l * 0.24), [X2, Y2] = go(X1, Y1, A + s * 0.5, l * 0.2 * lg); P.push([bx, by, l * 0.085, X1, Y1, l * 0.07, tn], [X1, Y1, l * 0.068, X2, Y2, l * 0.05, tn]); }
  return P;
}
/**
 * Somebody made of rods, feet at 0, 0. All lengths are shares of his height H. arms, legs: [upper, lower] angles for the left and the right side (0 hangs down, + outward).
 * @param {number} H @param {{ head?: number, hip?: number, sh?: number, wide?: number, girth?: number, bow?: number, side?: number, neck?: number, tilt?: number, arm?: number, hand?: number, arms?: number[][], legs?: number[][], long?: number, spread?: number, curl?: number, limb?: number, hips?: number }} [q] @returns {{ rods: Rod[], head: number[], hands: number[][] }}
 */
export function puppet(H, q = {}) {
  const hr = H * (q.head ?? 0.07), hip = -H * (q.hip ?? 0.49), sh = -H * (q.sh ?? 0.81), W = H * (q.wide ?? 0.1), g = q.girth ?? 1, lb = H * 0.024 * (q.limb ?? 1), bow = (q.bow ?? 0) * H, side = q.side ?? 1, al = H * (q.arm ?? 0.2), hl = H * (q.hand ?? 0.1), P = /** @type {Rod[]} */ ([]), hands = /** @type {number[][]} */ ([]), hp = H * (q.hips ?? 0.05);
  const leg = (/** @type {number} */ s, /** @type {number[]} */ a) => { const ll = -hip, x0 = s * hp, k = ll * 0.5, x1 = x0 + s * Math.sin(a[0]) * k, y1 = hip + Math.cos(a[0]) * k, x2 = x1 + s * Math.sin(a[1]) * k, y2 = Math.min(-H * 0.012, y1 + Math.cos(a[1]) * k); P.push([x0, hip, lb * 1.75 * g, x1, y1, lb * 1.15, -0.1], [x1, y1, lb * 1.15, x2, y2, lb * 0.8, -0.1], [x2, y2, lb * 0.85, x2 + side * H * 0.045, -H * 0.012, lb * 0.7, -0.2]); };
  const arm = (/** @type {number} */ s, /** @type {number[]} */ a) => { const x0 = bow + s * W, y0 = sh + lb, x1 = x0 + s * Math.sin(a[0]) * al, y1 = y0 + Math.cos(a[0]) * al, x2 = x1 + s * Math.sin(a[1]) * al, y2 = y1 + Math.cos(a[1]) * al; P.push([x0, y0, lb * 1.3, x1, y1, lb * 0.95], [x1, y1, lb * 0.95, x2, y2, lb * 0.66]); hands.push([x2, y2]); if (hl > 0) P.push(...handRods(x2, y2, hl, s * (a[2] ?? a[1]), { spread: q.spread ?? 0.16, curl: q.curl ?? 0.2, side: -s, long: q.long ?? 1, seed: s + 4, thick: 0.9 })); };
  const A = q.arms ?? [[0.1, 0.04], [0.12, 0.02]], L = q.legs ?? [[0.05, 0.02], [0.05, 0.02]];
  leg(-side, L[0]); arm(-side, A[0]); leg(side, L[1]);
  // the trunk: hips, waist, ribs, the yoke of the shoulders
  P.push([-hp * 0.5, hip - lb, lb * 2 * g, hp * 0.5, hip - lb, lb * 2 * g, 0], [0, hip - lb, W * 0.72 * g, bow * 0.5, (hip + sh) / 2, W * 0.66 * g, 0], [bow * 0.5, (hip + sh) / 2, W * 0.68 * g, bow, sh + W * 0.75, W * 0.95 * g, 0], [bow - W * 0.9, sh + lb * 0.9, lb * 1.35, bow + W * 0.9, sh + lb * 0.9, lb * 1.35, 0.1]);
  const ta = q.tilt ?? 0, nk = H * (q.neck ?? 0.045), nx = bow + Math.sin(ta * 0.5) * (nk + hr * 0.6), ny = sh - Math.cos(ta * 0.5) * (nk + hr * 0.6), hx = nx + Math.sin(ta) * hr, hy = ny - Math.cos(ta) * hr; P.push([bow, sh, lb * 1.15, nx, ny, lb * 0.95, -0.4]);
  P.push([hx - Math.sin(ta) * hr * 0.22, hy + Math.cos(ta) * hr * 0.3, hr * 0.74, hx + Math.sin(ta) * hr * 0.26, hy - Math.cos(ta) * hr * 0.3, hr * 0.9, 0.1]); arm(side, A[1]);
  return { rods: P, head: [hx, hy, hr], hands };
}

/**
 * Somebody who stands still, from any side: role, size, and pictures of him by heading (radians; FRONT looks at us), turn of the head, pose and gesture. Each picture is made
 * once. head: [x, y, radius] of it, from the place between the feet.
 * @param {{ role?: string, size?: number, row?: any, seed?: number }} o
 */
export function createStill(o = {}) {
  const name = o.role ?? 'figure', role = roleOf(name), H = clamp(Math.round((o.size ?? 62) * (role.k ?? 1)), 14, 160), row = o.row ? { ...role.row, ...o.row, colors: { ...role.row.colors, ...(o.row.colors ?? {}) } } : role.row;
  // the bones of the body, the drawing of portraits/figure.js: flat, as everybody in the film
  /** @type {any} */ let body = null; const figure = createFigure(name, role, H, { look: lookOf(name), row, W: WARDROBE }); /** @type {Map<string, Dots>} */ const kept = new Map();
  return {
    size: H, row,
    /** @param {{ heading?: number, head?: number, nod?: number, tilt?: number, pose?: string, phase?: number, gesture?: string | object, side?: any, bow?: number }} [q] @returns {Dots} */
    dots(q = {}) {
      const key = JSON.stringify(q); let D = kept.get(key); if (D) return D;
      body ??= createBody({ built: onTwo({}), row, size: H, z: Z.ACTOR }); body.set(q.pose ?? 'stand', q.phase); if (q.gesture) body.set(q.gesture === 'reach' ? { near: [0.94, 0, 0.14], bow: 0.14 } : q.gesture, 1, {});
      const at = q.heading ?? FRONT, to = at + (q.head ?? 0), way = Math.cos(at) < -1e-6 ? -1 : 1, turn = Math.round((way < 0 ? Math.PI - at : at) / (Math.PI / 4)) * (Math.PI / 4), c = Math.cos(to) * way, s = Math.sin(to);
      body.heading = 0; body.pose.headYaw = 0; body.pose.nod = (body.pose.nod || 0) + (q.nod ?? 0); body.pose.tilt = 0; if (q.bow) body.pose.bow = q.bow; body.build();
      const K = bonesOf(body, turn), hands = q.gesture === 'pockets' ? ['', ''] : q.gesture === 'fold' ? ['', ''] : ['relaxed', 'relaxed']; if (q.tilt) { K.head[0] += Math.sin(q.tilt) * 0.11 * H * way; K.head[1] += (1 - Math.cos(q.tilt)) * 0.11 * H; }
      figure.paint(K, { hands, head: Math.abs(c) < 0.45 ? (s < 0 ? 'b' : 'f') : Math.abs(c) < 0.92 ? (s < 0 ? 'b' : 'q') : 's', way: c < 0 ? -1 : 1 });
      D = dotsOf((r) => figure.draw(r.batch, 0, 0, Z.ACTOR, way)); D.head = [Math.round(K.head[0]) * way, Math.round(K.head[1]), Math.max(1.5, 0.095 * H)]; kept.set(key, D); return D;
    },
  };
}
export const FRONT = VIEWS.front, BACK = VIEWS.back, SIDE = 0;
/** dots as a shape against the light: three darks by their own tone, and the edge toward the light (light -1: from the left) in the fifth, broken. @param {Dots} B @param {{ light?: number, rim?: number, ramp?: ArrayLike<number> }} [q] */
export function ghostly(B, q = {}) {
  const R = q.ramp ?? GHOST, s = q.light ?? -1, rim = q.rim ?? 0.7, { w, h, C } = B, E = new Int16Array(h).fill(-9), edge = (/** @type {number} */ v) => { if (E[v] === -9) { let u = s < 0 ? 0 : w - 1; while (u >= 0 && u < w && C[v * w + u] < 0) u -= s; E[v] = u; } return E[v]; };
  return (/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ c) => {
    const l = (0.3 * (c >> 16) + 0.59 * ((c >> 8) & 255) + 0.11 * (c & 255)) / 255;
    if (rim > 0 && u === edge(v) && hash2(0, v >> 2, 31) < rim) return R[v < h * 0.4 ? 4 : 3];
    return R[l < 0.06 ? 0 : l < 0.16 ? 1 : 2];
  };
}
/** A face that is too plain: a pale oval, two hollows, now and then a mouth. It is the only pale thing of a figure. mode: 'hollow' | 'blank' | 'mouth' @param {any} r @param {number} x @param {number} y @param {number} R @param {{ z: number, k?: number, mode?: string, emis?: number, tilt?: number, dx?: number }} q */
export function paleFace(r, x, y, R, q) {
  const k = q.k ?? 1; if (k <= 0.02) return;
  const P = PALLID, top = Math.round(1 + 2 * k), rx = Math.max(1, R * 0.62), ry = Math.max(1.5, R * 0.84), b = r.batch.style({ z: q.z, occ: 0, emis: Math.round((q.emis ?? 16) * k) }), X = Math.round(x), Y = Math.round(y + R * 0.16), sh = q.tilt ?? 0;
  for (let j = -Math.ceil(ry); j <= ry; j++) { const e = Math.round(rx * Math.sqrt(Math.max(0, 1 - ((j + 0.3) / ry) ** 2)) * (j > 0 ? 1 - 0.18 * (j / ry) : 1)); if (e < 1) continue; const s = Math.round(sh * j); b.rect(X - e + s, Y + j, e * 2, 1, P[Math.max(1, top - (j < -ry * 0.45 ? 1 : 0))]); b.rect(X + s + Math.max(1, e - Math.max(1, Math.round(R * 0.3))), Y + j, Math.max(1, Math.round(R * 0.3)), 1, P[Math.max(1, top - 1)]); }
  if (R < 2.6 || q.mode === 'blank') return;
  const ew = Math.max(1, Math.round(R * 0.24)), eh = Math.max(1, Math.round(R * 0.34)), ex = Math.max(1, Math.round(R * 0.3)), ey = Y - Math.round(R * 0.2), d = Math.round(q.dx ?? 0), o = Math.round(-sh);
  b.rect(X - ex - (ew >> 1) + d + o, ey, ew, eh, GHOST[0]).rect(X + ex - (ew >> 1) + d + o, ey, ew, eh, GHOST[0]);
  if (R >= 6) { b.rect(X - ex - (ew >> 1) + d + o, ey + eh, ew, 1, P[1]).rect(X + ex - (ew >> 1) + d + o, ey + eh, ew, 1, P[1]); }
  if (q.mode === 'mouth' && R >= 4) b.rect(X - Math.max(1, Math.round(R * 0.16)) + d, Y + Math.round(R * 0.4), Math.max(1, Math.round(R * 0.32)), Math.max(1, Math.round(R * 0.5)), GHOST[0]);
}

// =====================================================================================================================================
// A SHEET FOR SCARES: what arrives at a startle (blows.js) is drawn on it, by hand-given corners. A colour is a letter; the room says what the letters are
// (roomTones), so that the same drawing is navy in a navy ward and brown in a rusty one. No blur, no gradient, no dither; an edge goes in steps of 2 to 4 dots.

/** 0..1, always the same for the same numbers */
export const hand = (/** @type {number} */ a, b = 0, c = 0) => { let h = Math.imul(a | 0, 374761393) ^ Math.imul(b | 0, 668265263) ^ Math.imul(c | 0, 1073207521); h = Math.imul(h ^ (h >>> 13), 1274126177); h ^= h >>> 16; return (h >>> 0) / 4294967296; };
/** @param {number} w @param {number} h */
export function createPaper(w, h) {
  const C = new Int32Array(w * h).fill(-1); let seed = 1, dx = 0, dy = 0;
  const code = (/** @type {any} */ c) => (typeof c === 'string' ? c.charCodeAt(0) : c), codes = (/** @type {any} */ on) => (on ? (typeof on === 'string' ? [...on].map(code) : on) : null);
  const put = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ c, /** @type {any} */ on = null) => { x += dx; y += dy; if (x < 0 || y < 0 || x >= w || y >= h) return; const i = y * w + x; if (on && !on.includes(C[i])) return; C[i] = c; };
  /** corners → the same outline with the unevenness of a hand: a corner every `step` dots, off by up to `amp` @param {number[]} p */
  const rag = (p, amp = 1, step = 6) => {
    const out = [], n = p.length / 2;
    for (let i = 0; i < n; i++) { const x0 = p[2 * i], y0 = p[2 * i + 1], j = (i + 1) % n, x1 = p[2 * j], y1 = p[2 * j + 1], L = Math.hypot(x1 - x0, y1 - y0), m = Math.max(1, Math.round(L / step)), nx = -(y1 - y0) / (L || 1), ny = (x1 - x0) / (L || 1);
      for (let k = 0; k < m; k++) { const u = k / m, q = k ? (hand(i * 31 + k, seed, 7) - 0.5) * 2 * amp : 0; out.push(x0 + (x1 - x0) * u + nx * q, y0 + (y1 - y0) * u + ny * q); } }
    seed++; return out;
  };
  /** @type {any} */ const S = {
    w, h, C,
    /** the unevenness that follows is that of this number */ from(/** @type {number} */ n) { seed = n; return S; },
    /** everything from here on stands x, y dots off */ at(x = 0, y = 0) { dx = Math.round(x); dy = Math.round(y); return S; },
    get: (/** @type {number} */ x, /** @type {number} */ y) => (x < 0 || y < 0 || x >= w || y >= h ? -1 : C[y * w + x]),
    put: (/** @type {number} */ x, /** @type {number} */ y, /** @type {any} */ c, /** @type {any} */ on) => { put(Math.round(x), Math.round(y), code(c), codes(on)); return S; },
    /** a flat shape; on: only over these colours; amp 0: straight edges @param {any} c @param {number[]} p @param {any} [on] */
    poly(c, p, on = null, amp = 0.9, step = 6) {
      const k = code(c), o = codes(on), q = amp ? rag(p, amp, step) : p, n = q.length / 2; let lo = 1e9, hi = -1e9; for (let i = 0; i < n; i++) { lo = Math.min(lo, q[2 * i + 1]); hi = Math.max(hi, q[2 * i + 1]); }
      for (let y = Math.floor(lo); y <= Math.ceil(hi); y++) { const xs = [], Y = y + 0.5; for (let i = 0, j = n - 1; i < n; j = i++) { const a = q[2 * i + 1], b = q[2 * j + 1]; if (a > Y !== b > Y) xs.push(q[2 * i] + ((Y - a) / (b - a)) * (q[2 * j] - q[2 * i])); } xs.sort((a, b) => a - b); for (let m = 0; m + 1 < xs.length; m += 2) for (let x = Math.round(xs[m]); x < Math.round(xs[m + 1]); x++) put(x, y, k, o); }
      return S;
    },
    box(/** @type {any} */ c, /** @type {number} */ x, /** @type {number} */ y, a = 1, b = 1, /** @type {any} */ on = null) { const k = code(c), o = codes(on), X = Math.round(x), Y = Math.round(y); a = Math.round(a); b = Math.round(b); for (let j = 0; j < b; j++) for (let i = 0; i < a; i++) put(X + i, Y + j, k, o); return S; },
    /** a stroke whose width goes through these numbers: [x, y, width, x, y, width …] @param {any} c @param {number[]} p @param {any} [on] */
    stroke(c, p, on = null) {
      const k = code(c), o = codes(on);
      for (let i = 0; i + 5 < p.length; i += 3) { const [x0, y0, a, x1, y1, b] = p.slice(i, i + 6), n = Math.max(1, Math.ceil(Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0)))), flat = Math.abs(x1 - x0) > Math.abs(y1 - y0);
        for (let m = 0; m <= n; m++) { const u = m / n, t = Math.max(1, Math.round(a + (b - a) * u)), x = Math.round(x0 + (x1 - x0) * u), y = Math.round(y0 + (y1 - y0) * u); for (let q = 0; q < t; q++) put(flat ? x : x - (t >> 1) + q, flat ? y - (t >> 1) + q : y, k, o); } }
      return S;
    },
    /** a lock of hair, a seam, a fold: a wedge through points [x, y, x, y …] from one width to another @param {any} c @param {number[]} p */
    lock(c, p, w0 = 4, w1 = 0, on = null, amp = 0) {
      const n = p.length / 2, L = /** @type {number[]} */ ([]), R = /** @type {number[]} */ ([]);
      for (let i = 0; i < n; i++) { const a = Math.max(0, i - 1), b = Math.min(n - 1, i + 1), ex = p[2 * b] - p[2 * a], ey = p[2 * b + 1] - p[2 * a + 1], l = Math.hypot(ex, ey) || 1, e = (w0 + ((w1 - w0) * i) / (n - 1)) / 2; L.push(p[2 * i] - (ey / l) * e, p[2 * i + 1] + (ex / l) * e); R.unshift(p[2 * i] + (ey / l) * e, p[2 * i + 1] - (ex / l) * e); }
      return S.poly(c, [...L, ...R], on, amp);
    },
    /** A limb or a trunk: a way [x, y, r …] in flat tones from the dark to the lit side; light: where it comes from; at: where the borders between the tones lie, -1 dark .. 1 lit. Each border is one hard line that moves a little every few dots
     * @param {any[]} tones @param {number[]} p @param {{ light?: number[], at?: number[], wob?: number, every?: number, on?: any, edge?: number }} [q] */
    limb(tones, p, q = {}) {
      const T = tones.map(code), o = codes(q.on), [lx, ly] = q.light ?? [0.8, -0.6], at = q.at ?? [-0.25, 0.35, 0.8], wob = q.wob ?? 0.2, every = q.every ?? 5, s = seed++, pts = []; let run = 0;
      for (let i = 0; i + 5 < p.length; i += 3) { const [x0, y0, a, x1, y1, b] = p.slice(i, i + 6), L = Math.hypot(x1 - x0, y1 - y0); pts.push([x0, y0, a, x1, y1, b, L, run]); run += L; }
      const X = p.filter((_, i) => i % 3 === 0), Y = p.filter((_, i) => i % 3 === 1), m = Math.max(...p.filter((_, i) => i % 3 === 2)) + 2;
      for (let y = Math.floor(Math.min(...Y) - m); y < Math.max(...Y) + m; y++) for (let x = Math.floor(Math.min(...X) - m); x < Math.max(...X) + m; x++) {
        let best = 9, tone = 0; for (const [x0, y0, a, x1, y1, b, L, r0] of pts) { const u = clamp(((x + 0.5 - x0) * (x1 - x0) + (y + 0.5 - y0) * (y1 - y0)) / (L * L || 1), 0, 1), ex = x + 0.5 - x0 - (x1 - x0) * u, ey = y + 0.5 - y0 - (y1 - y0) * u, along = r0 + u * L, R = Math.max(0.6, (a + (b - a) * u) + (hand(Math.floor(along / 6), ex * (y1 - y0) - ey * (x1 - x0) > 0 ? 1 : 2, s) - 0.5) * (q.edge ?? 1.4)), d = Math.hypot(ex, ey) / R; if (d <= 1 && d < best) { best = d; const k = (ex * lx + ey * ly) / R; tone = 0; for (let i = 0; i < at.length; i++) if (k > at[i] + (hand(Math.floor(along / every), i, s + 5) - 0.5) * 2 * wob) tone = i + 1; } }
        if (best <= 1) put(x, y, T[Math.min(T.length - 1, tone)], o);
      }
      return S;
    },
    /** rows of letters with their corner at x, y; '.' leaves what is there. m: mirrored @param {number} x @param {number} y @param {string} rows split by / */
    stamp(x, y, rows, m = false, on = null) { const L = rows.split('/'), o = codes(on); for (let j = 0; j < L.length; j++) for (let i = 0; i < L[j].length; i++) { const c = L[j][m ? L[j].length - 1 - i : i]; if (c !== ' ' && c !== '.') put(Math.round(x) + i, Math.round(y) + j, c.charCodeAt(0), o); } return S; },
    /** every edge in steps of n dots, as the sprites have it */
    chunk(n = 2) { for (let y = 0; y < h; y += n) for (let x = 0; x < w; x += n) { const c = new Map(); let best = -1, k = 0; for (let j = 0; j < n && y + j < h; j++) for (let i = 0; i < n && x + i < w; i++) { const v = C[(y + j) * w + x + i], q = (c.get(v) ?? 0) + 1; c.set(v, q); if (q > k) { k = q; best = v; } } for (let j = 0; j < n && y + j < h; j++) for (let i = 0; i < n && x + i < w; i++) C[(y + j) * w + x + i] = best; } return S; },
    flip() { for (let y = 0; y < h; y++) C.subarray(y * w, (y + 1) * w).reverse(); return S; },
    /** dots of somebody (dotsOf, createStill): f(u, v, colour) → colour, letter or -1; clip [x0, y0, x1, y1] @param {any} B @param {(u: number, v: number, c: number) => any} [f] @param {number[]} [clip] */
    lay(B, x = 0, y = 0, f, clip, m = 1) { for (let v = 0; v < B.h; v++) for (let u = 0; u < B.w; u++) { let c = B.C[v * B.w + u]; if (c < 0) continue; if (f) c = code(f(u, v, c)); const X = Math.round(x) + (m < 0 ? -B.x - u - 1 : B.x + u), Y = Math.round(y) + B.y + v; if (c >= 0 && (!clip || (X >= clip[0] && Y >= clip[1] && X < clip[2] && Y < clip[3]))) put(X, Y, c); } return S; },
    /** [x, y, w, h, colour]: runs of one colour; the next row with the same ends joins. pal: letters → colours; a number above 255 is a colour already @param {Record<string, number>} pal */
    rects(pal) {
      const open = new Map(), out = /** @type {number[][]} */ ([]);
      for (let y = 0; y < h; y++) for (let x = 0; x < w;) {
        const c = C[y * w + x]; if (c < 0) { x++; continue; } let n = 1; while (x + n < w && C[y * w + x + n] === c) n++;
        const key = (x * 4096 + n) * 16777216 + c, q = open.get(key); if (q && q[1] + q[3] === y) q[3]++; else { const col = c < 256 ? pal[String.fromCharCode(c)] : c; if (col === undefined) throw new Error(`paper: no colour for "${String.fromCharCode(c)}"`); const a = [x, y, n, 1, col]; open.set(key, a); out.push(a); } x += n;
      }
      return out;
    },
  };
  return S;
}
const lumaOf = (/** @type {number[]} */ q) => 0.2126 * q[0] + 0.7152 * q[1] + 0.0722 * q[2];
/** a hue at a brightness 0..255; what would be over the top goes to the other channels @param {number[]} q @param {number} l */
const atLuma = (q, l) => { const k = l / (lumaOf(q) || 1); let c = q.map((v) => v * k); const over = Math.max(...c) - 250; if (over > 0) c = c.map((v) => Math.min(250, v) + over * 0.3); const [r, g, b] = c.map((v) => clamp(Math.round(v), 2, 255)); return (r << 16) | (g << 8) | b; };
/** brightness of the seven tones of a thing: black, two darks, the middle, the light, the edge, one small spot */
const LADDER = [5, 14, 30, 56, 96, 150, 214];
/**
 * What a room makes of a stuff: seven tones from black to the one bright spot. The darks have the hue of the room, the lights that of its lamp.
 * @param {{ shade: number[], lamp: number[], k?: number }} o @returns {(tint?: number, v?: number) => number[]} the tones of a stuff of this colour, v times as bright
 */
export const roomTones = (o = {}) => (tint = 0xffffff, v = 1) => LADDER.map((l, i) => { const t = [(tint >> 16) / 255, ((tint >> 8) & 255) / 255, (tint & 255) / 255].map((q) => 0.25 + 0.75 * q), m = [0, 0, 0.08, 0.3, 0.62, 0.88, 1][i], q = o.shade.map((s, j) => (s * (1 - m) + o.lamp[j] * m) * (i < 1 ? 1 : t[j])); return atLuma(q, l * (i < 2 ? 1 : v) * (i > 1 ? o.k ?? 1 : 1)); });

// ---- where things are ------------------------------------------------------------------------------------------------------------------
/** px a grown-up is tall in the hero's lane */
export const heroSize = (/** @type {any} */ ctx) => ctx.laneOf?.(0).size ?? 62;
/** who a shadow, a reflection or a copy belongs to: x in the chapter at a time. of: a person or a mark @param {any} ctx @param {any} o */
export const ownerOf = (ctx, o) => { const m = o.of ? ctx.marks?.[o.of] : null; if (o.of && ctx.marks && Object.keys(ctx.marks).length && !m) throw new Error(`of "${o.of}": no such mark (have: ${Object.keys(ctx.marks).join(' ')})`); return (/** @type {number} */ t) => (o.track ? o.track(Math.max(0, t)).x : m ? (m.at ? m.at(Math.max(0, t)).x : m.x) : o.x ?? 240); };
/** something on a wall: in front of its dots by a hair. Without a depth: the back wall of a room @param {any} ctx @param {any} o @param {number} [d] */
export const onWall = (ctx, o, d = 3.4) => { const L = laneOf(ctx, { silhouette: false, ...o, depth: o.depth ?? d }); return Object.assign(L, { z: o.z ?? L.z - 0.006 }); };
/** @param {(ctx: any, o: any) => any} make @param {{ high?: number, ramps?: any[] }} [q] */
export const entry = (make, q = {}) => ({ ...q, ramps: [GHOST, PALLID, ...(q.ramps ?? [])], make(/** @type {any} */ ctx, /** @type {any} */ o) { const E = make(ctx, { ...o, seed: o.seed ?? 1 }); return { reset() {}, update() {}, ...E }; } });
/** a closed or an open door, painted once: boards or panels, a worn foot, a handle. lit: the colour of what is behind it @param {number} k px against life size 62 @param {any} [o] */
function doorArt(k, o = {}) {
  const w = Math.round(34 * k), h = Math.round(80 * k), f = Math.max(2, Math.round(3 * k)), R = o.ramp ?? TIMBER;
  return createArt(w + f * 2, h + f, f + (w >> 1), h + f, (A) => {
    A.mass(0, 0, w + f * 2, h + f, R, (/** @type {number} */ u, /** @type {number} */ v) => 2.9 - v * 0.9, { grain: 0.5, cell: [2, 7] });
    A.rect(f - 1, f - 1, w + 2, h + 1, R[0]);
    if (o.open) { A.rect(f, f, w, h, GHOST[0]); return; }
    A.mass(f, f, w, h, R, (/** @type {number} */ u, /** @type {number} */ v) => 2.1 - 0.7 * v + (u < 0.06 ? 0.8 : 0), { grain: 0.7, cell: [2, 9] });
    for (const [a, b] of [[0.07, 0.42], [0.5, 0.9]]) { const x = f + Math.round(w * 0.16), y = f + Math.round(h * a), W = Math.round(w * 0.68), H = Math.round(h * (b - a)); A.rect(x, y, W, 1, R[0]).rect(x, y, 1, H, R[0]).rect(x, y + H, W, 1, R[4]).rect(x + W, y, 1, H + 1, R[3]); }
    // the foot is kicked pale, one panel is scratched
    for (let i = 0; i < w; i++) if (hash1(i, 5) > 0.45) A.rect(f + i, f + h - 2 - Math.round(4 * k * hash1(i >> 1, 6)), 1, 2, R[3]);
    for (let i = 0; i < 4; i++) A.line(f + w * (0.3 + 0.1 * i), f + h * 0.56, f + w * (0.26 + 0.11 * i), f + h * (0.66 + 0.03 * (i % 2)), 1, R[4]);
  }, 9);
}

// ================================================================================================================ figures
/**
 * NEARING. Far off somebody stands and looks at us. Nobody sees him move: after every cut he is nearer.
 * from, to: metres behind the lane of the hero at first and at last · stages: how many places · toX: where he ends · role · face: none of itself: a shape is enough; 'hollow' | 'blank' (only in the last two places)
 */
const nearing = entry((ctx, o) => {
  const n = Math.max(2, o.stages ?? 5), from = Math.max(4, o.from ?? o.depth ?? 15), to = Math.max(0.9, Math.min(from - 1, o.to ?? 1.6)), x = o.x ?? 240, K = force(o, { rise: 0 }), C = cuts(o), size = heroSize(ctx) * (o.scale ?? 1);
  const place = Array.from({ length: n }, (_, i) => { const u = i / (n - 1), d = (from + 6) * ((to + 6) / (from + 6)) ** u - 6, L = laneOf(ctx, { depth: d, silhouette: false }), S = createStill({ role: o.role, size: size * L.lane }); return { u, L, S, x: x + ((o.toX ?? x) - x) * u + (i ? (hash1(i, o.seed) - 0.5) * 14 : 0) }; });
  return { reset: C.reset, update(/** @type {number} */ _, /** @type {number} */ __, /** @type {any} */ shot) { C.tick(shot); },
    draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
      const f = K(t); if (f <= 0 || C.gone(t)) return;
      const i = Math.min(C.at(t), Math.round(f * (n - 1))), P = place[i], p = P.L.at(P.x, ctx.ground ?? 216, shot, r), B = P.S.dots({ heading: FRONT, nod: 0.1 }), h = /** @type {number[]} */ (B.head);
      layDots(r, B, p.x, p.y, { z: P.L.z, f: ghostly(B, { light: o.light, rim: 0.35 + 0.4 * P.u }), occ: 120 });
      if (o.face && o.face !== 'none' && i >= n - 2) paleFace(r, p.x + h[0], p.y + h[1], h[2] * 0.92, { z: P.L.z - 0.003, k: i === n - 1 ? 0.85 : 0.35, mode: o.face, emis: 14 });
    } };
}, { high: 64 });

/**
 * TOO TALL. Long legs, arms to the knees, hair over where a face would be; the head is under the ceiling and has to bend. It does nothing but lay its head slowly to the side.
 * h: how many times a grown-up (1.5) · dir: the side it bends to
 */
const tooTall = entry((ctx, o) => {
  const L = laneOf(ctx, { silhouette: false, ...o, scale: 1, depth: o.depth ?? 2.5 }), K = force(o, { rise: 9 }), H = clamp(heroSize(ctx) * L.lane * (o.scale ?? 1) * (o.h ?? 1.5), 24, 260), s = o.seed, N = 7, kept = /** @type {any[]} */ ([]);
  const pic = (/** @type {number} */ i) => (kept[i] ??= (() => {
    const q = puppet(H, { head: 0.05, hip: 0.55, sh: 0.85, wide: 0.074, hips: 0.03, girth: 0.62, arm: 0.275, hand: 0.115, long: 1.35, limb: 0.72, spread: 0.1, curl: 0.16, bow: 0.014, tilt: 0.25 + 0.75 * (i / (N - 1)), arms: [[0.1, 0.03], [0.14, -0.02]], legs: [[0.03, 0.01], [0.07, 0]] }), [hx, hy, hr] = q.head, P = q.rods;
    // the hair hangs straight down, whichever way the head goes
    for (let j = 0; j < 9; j++) { const u = j / 8 * 2 - 1, x = hx + u * hr * 0.95, y = hy - hr * (0.55 - 0.5 * u * u), n = H * (0.075 + 0.09 * hash1(j, s)) * (1 - 0.35 * Math.abs(u)); P.push([x, y, hr * 0.24, x + u * 1.2, y + hr + n, 0.5, -0.6]); }
    const B = modelled(P, { ramp: GHOST, mid: 0.9, span: 1.1 }); return { B, f: ghostly(B, { light: o.light, rim: 0.8 }) };
  })());
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const k = K(t); if (k <= 0) return; const p = L.at(o.x ?? 240, o.y ?? L.ground, shot, r), { B, f } = pic(Math.round(k * (N - 1))), d = o.dir ?? 1, fx = r.fx;
    fx.style({ ...SHADE, z: L.z + 0.002 }); for (const [e, a] of [[0.2, 0.3], [0.12, 0.45]]) fx.rect(Math.round(p.x - H * e), p.y - 1, Math.round(H * e * 2), 2, 0x04060a, a);
    layDots(r, B, p.x, p.y, { z: L.z, occ: 120, f, dir: d });
  } };
}, { high: 92 });

/**
 * PEEKER. Round the edge of a door or a corner comes half a face, and four fingers lie on the wall on this side. x: the edge · dir 1: it comes out to the right · shy: [s, …] moments at which
 * it is gone at once and takes its time to come back · door: true draws the dark opening too
 */
const peeker = entry((ctx, o) => {
  const L = laneOf(ctx, { silhouette: false, ...o, scale: 1, depth: o.depth ?? 3.3 }), K = force(o, { rise: 7 }), size = heroSize(ctx) * L.lane * (o.scale ?? 1) * 1.04, d = (o.dir ?? 1) < 0 ? -1 : 1, D = o.door ? doorArt(size / 62, { open: true }) : null, a = o.t0 ?? 0, s = o.seed, R = Math.max(3.4, size * 0.088), P = PALLID, hr = Math.ceil(R);
  const out = (/** @type {number} */ t) => { let k = K(t); for (const q0 of o.shy ?? []) { const q = t - a - q0; if (q >= 0) k *= q < 0.15 ? 1 - q / 0.15 : smooth((q - 2.5) / 5); } return k; };
  // the head bends out of the dark from the side: hair, a long pale face, one eye; the body stays a shade
  const body = modelled([[0, size * 0.05, size * 0.05, -size * 0.06, size * 0.3, size * 0.12], [-size * 0.06, size * 0.3, size * 0.12, -size * 0.06, size * 0.86, size * 0.1]], { ramp: GHOST, mid: 1, span: 1 });
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const p = L.at(o.x ?? 240, o.y ?? L.ground, shot, r), k = out(t); if (D && K(t) > 0) D.draw(r, p.x + d * Math.round(17 * size / 62), p.y, { z: L.z + 0.002 });
    if (k <= 0.02) return;
    const cx = p.x + d * Math.round(-R * 1.1 + R * 1.6 * k), cy = p.y - Math.round(size * (0.84 - 0.04 * k)), side = (/** @type {number} */ X) => (X - p.x) * d >= 0, b = r.batch.style({ z: L.z - 0.002, occ: 0, emis: 0 }), lean = 0.16 * d * k;
    layDots(r, body, cx - d * Math.round(R * 0.6), cy + Math.round(R * 0.6), { z: L.z - 0.001, dir: d, f: (u, v, c) => (side(cx - d * Math.round(R * 0.6) + d * (body.x + u)) ? c : -1) });
    b.style({ z: L.z - 0.002, occ: 0, emis: Math.round(8 + 16 * k) });
    for (let j = -Math.ceil(R * 1.35); j <= R * 1.3; j++) for (let i = -hr - 1; i <= hr + 1; i++) {
      const X = cx + Math.round(i - j * lean); if (!side(X)) continue; const v = j / (R * 1.28), e = R * 0.8 * Math.sqrt(Math.max(0, 1 - v * v)) * (j > 0 ? 1 - 0.3 * v : 1), u = i * d; if (Math.abs(i) > e + 1.2) continue;
      // u: toward the open side. The hair parts over the forehead and falls down the cheek at the back
      const hair = v < -0.55 - 0.12 * u / R || u < -e * 0.45 || Math.abs(i) > e, c = hair ? GHOST[hash1(i + 9, s) > 0.7 ? 2 : 1] : P[clamp(Math.round(2.6 - (u > e * 0.55 ? 1 : 0) - (v > 0.55 ? 1 : 0) + (v < -0.2 ? 0.3 : 0)), 1, 3)]; b.rect(X, cy + j, 1, 1, c);
    }
    const ew = Math.max(2, Math.round(R * 0.5)), eh = Math.max(2, Math.round(R * 0.5)), ex = cx + d * Math.round(R * 0.28), ey = cy - Math.round(R * 0.22); if (side(ex)) { b.style({ z: L.z - 0.003, occ: 0, emis: 0 }); b.rect(ex - (ew >> 1), ey, ew, eh, GHOST[0]); if (R > 4) b.style({ z: L.z - 0.0035, occ: 0, emis: 60 }).rect(ex + (d > 0 ? 0 : -1), ey + (eh >> 1), 1, 1, P[4]); if (R > 5) b.rect(ex - (ew >> 1), cy + Math.round(R * 0.62), ew, 1, P[0]); }
    // four fingers on this side of the edge, each of its own length, knuckles lighter
    const fy = cy + Math.round(R * 1.75), th = Math.max(1, Math.round(size / 42)); b.style({ z: L.z - 0.004, occ: 0, emis: 10 }); for (let i = 0; i < 4; i++) { const g = clamp(k * 1.7 - i * 0.18, 0, 1), n = Math.round((5.2 + 2.6 * hash1(i, 9) - (i === 3 ? 2 : 0)) * g * size / 62); if (n < 1) continue; const y = fy + i * (th + 1) + (i === 3 ? 1 : 0); b.rect(d > 0 ? p.x - n : p.x, y, n + (d > 0 ? 1 : 0), th, P[2]).rect(d > 0 ? p.x - n : p.x + n - 1, y, 1, th, P[1]); if (n > 3) b.rect(d > 0 ? p.x - (n >> 1) : p.x + (n >> 1), y, 1, 1, P[3]); b.rect(d > 0 ? p.x - n : p.x, y + th, n, 1, GHOST[0]); }
  } };
}, { high: 60, ramps: [TIMBER] });

/**
 * A COPY of somebody: the same coat, the same stance. It does not breathe, it throws no shadow, it comes after him by `lag` seconds and, from k 0.5 on, turns its head to him.
 * of: whom · role: his · pose · pale: how far its colours have gone (0.45) · dx: how far off it stands
 */
const copy = entry((ctx, o) => {
  const L = laneOf(ctx, { silhouette: false, ...o, scale: 1, depth: o.depth ?? 2.2 }), K = force(o, { rise: 8 }), own = ownerOf(ctx, o), size = heroSize(ctx) * L.lane * (o.scale ?? 1), lag = o.lag ?? 2.4, P = createPerson({ role: o.role ?? 'researcher', size, seed: 11, hold: null, haze: { color: 0x2a323e, k: o.pale ?? 0.45 } }), x0 = (/** @type {number} */ t) => own(t - lag) + (o.dx ?? (o.of ? -46 : 0)), a = o.t0 ?? 0;
  const st = (/** @type {number} */ t) => { const x = x0(t), was = x0(t - 1 / 60), go = Math.abs(x - was) > 1e-4, k = K(t); return { x: x * L.lane, groundY: 0, dir: go ? Math.sign(x - was) : o.dir ?? (x < own(t) || !o.of ? 1 : -1), pose: o.pose ?? 'stand', walking: go, t: 0, lookAt: k > 0.5 && o.of ? [own(t) * L.lane, -size * 0.9] : undefined }; };
  return { reset() { const s = st(a); P.reset(s.x, 0); P.update(0, s); }, update(/** @type {number} */ dt, /** @type {number} */ t) { P.update(dt, st(t)); },
    draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { const k = K(t); if (k <= 0) return; const x = x0(t), p = L.at(x, o.y ?? L.ground, shot, r), B = dotsOf((q) => P.draw(q, { ox: -Math.round(x * L.lane), oy: 0 })), full = smooth(k * 4); layDots(r, B, p.x, p.y, { z: L.z, occ: 0, f: full < 1 ? (u, v, c) => (bayer(u, v) < full ? c : -1) : undefined }); } };
}, { high: 62 });

/**
 * CLOTHES WITH NOBODY IN THEM stand or walk; a cap or a hat hangs over the collar. role: whose, one with a hat (guard farmer captain) · path (actor) or pose · k: how much of them is there, from the hat down
 */
const emptyClothes = entry((ctx, o) => {
  const L = laneOf(ctx, { silhouette: false, ...o, scale: 1, depth: o.depth ?? 0 }), K = force(o, { rise: 5 }), name = o.role ?? 'guard', R = roleOf(name), size = heroSize(ctx) * L.lane * (o.scale ?? 1), SK = [0x010203, 0x010204, 0x010205, 0x010206, 0x010207], own = ownerOf(ctx, o);
  const P = createPerson({ role: name, size, seed: o.seed, hold: null, row: { colors: { skin: SK, hair: SK } } }), lining = /** @type {any} */ (R.row.colors).top?.[0] ?? GHOST[1];
  const st = (/** @type {number} */ t) => { const x = own(t), was = own(t - 1 / 60), go = Math.abs(x - was) > 1e-4; return { x: x * L.lane, groundY: 0, dir: go ? Math.sign(x - was) : o.dir ?? 1, pose: o.pose ?? 'stand', walking: go, t, gesture: o.gesture }; };
  return { reset() { const s = st(0); P.reset(s.x, 0); P.update(0, s); }, update(/** @type {number} */ dt, /** @type {number} */ t) { P.update(dt, st(t)); },
    draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
      const k = K(t); if (k <= 0) return; const x = own(t), p = L.at(x, o.y ?? L.ground, shot, r), B = dotsOf((q) => P.draw(q, { ox: -Math.round(x * L.lane), oy: 0 })), { w, C } = B, skin = (/** @type {number} */ c) => c >= 0x010200 && c < 0x010300;
      // where a neck or a wrist came out one looks into the cloth
      layDots(r, B, p.x, p.y, { z: L.z, occ: 0, f: (u, v, c) => { if (v / B.h > k * 1.25 - 0.25 * bayer(u, v)) return -1; if (!skin(c)) return c === 0 ? -1 : L.dye ? L.dye(c) : c; const below = v + 1 < B.h ? C[(v + 1) * w + u] : -1, over = v > 0 ? C[(v - 1) * w + u] : -1; return (below >= 0 && !skin(below) && v > B.h * 0.1) || (over >= 0 && !skin(over) && v > B.h * 0.3) ? lining : -1; } });
    } };
}, { high: 62 });

/** colours of somebody's skin → their step */
const skinOf = (/** @type {any} */ S) => new Map(Array.from(/** @type {ArrayLike<number>} */ (S.row.colors.skin ?? []), (c, i) => [c, i]));
/** Somebody who looks at us: his clothes as dark as everybody's, in his own face a little less blood than there should be, and the eyes two dark dots that do not move. @param {any} r @param {Dots} B @param {number} x @param {number} y @param {any} q */
function stare(r, B, x, y, q) {
  const h = /** @type {number[]} */ (B.head), face = (/** @type {number} */ v) => B.y + v < h[1] + h[2] * 1.3; layDots(r, B, x, y, { z: q.z, occ: q.occ, f: (_u, v, c) => (q.skin.has(c) && face(v) ? -1 : q.dye(c)) });
  layDots(r, B, x, y, { z: q.z - 0.002, emis: Math.round(6 + 16 * q.k), f: (_u, v, c) => { const s = q.skin.get(c); return s === undefined || !face(v) ? -1 : PALLID[clamp(s - (v + B.y > h[1] + h[2] * 0.5 ? 1 : 0), 1, 2 + Math.round(q.k * 0.7))]; } });
  const ex = Math.max(1, Math.round(h[2] * 0.34)), ew = h[2] > 7 ? 2 : 1, ey = y + Math.round(h[1] + h[2] * 0.1); r.batch.style({ z: q.z - 0.004, occ: 0, emis: 0 }).rect(x + h[0] - ex - ew + 1, ey, ew, ew, GHOST[0]).rect(x + h[0] + ex, ey, ew, ew, GHOST[0]);
}
/** the people of a crowd: roles without a hood over the face, unlike in size, in clumps */
const CROWD = ['man', 'woman', 'oldMan', 'worker', 'businessman', 'nurse', 'farmer', 'oldWoman', 'sailor', 'girl', 'driver', 'baker'];
/**
 * HEADS TURN. A crowd stands about with its own affairs; one head after another turns to us (or to the mark `of`), the bodies do not. n · w: px it is spread over · near, far: metres
 */
const turningHeads = entry((ctx, o) => {
  const n = o.n ?? 11, K = force(o, { rise: 14 }), w = o.w ?? 300, x = o.x ?? 240, g = ctx.ground ?? 216, own = ownerOf(ctx, { ...o, x: undefined }), s = o.seed, d0 = o.near ?? o.depth ?? 0.9, d1 = o.far ?? d0 + 5.5, hz = { color: o.haze?.color ?? 0x131b27, k: 0 };
  const who = Array.from({ length: n }, (_, i) => {
    // (three clumps and a few who stand alone)
    const c = i % 4 === 3 ? hash1(i, s + 2) - 0.5 : ((i % 3) - 1) * 0.33 + (hash1(i, s + 3) - 0.5) * 0.2, d = d0 + (d1 - d0) * hash1(i, s + 1) ** 1.2, L = laneOf(ctx, { depth: d, silhouette: false }), role = o.roles?.[i % o.roles.length] ?? CROWD[(i * 7 + s) % CROWD.length], S = createStill({ role, size: heroSize(ctx) * L.lane });
    return { L, S, d, x: x + c * w, at: 0.08 + 0.8 * hash1(i, s + 5), h: [0.5, 2.6, BACK, 0.9, 2.2][Math.floor(hash1(i, s + 6) * 5)], dye: /** @type {any} */ (dyer({ haze: { color: hz.color, k: 0.24 + 0.4 * clamp((d - 0.5) / 7, 0, 1) } })), skin: skinOf(S), pose: hash1(i, s + 7) > 0.5 ? 'fold' : hash1(i, s + 8) > 0.5 ? 'pockets' : undefined };
  }).sort((a, b) => b.d - a.d);
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const k = K(t); for (const q of who) {
      const p = q.L.at(q.x, g, shot, r); if (!q.L.sees(p.x, 30, shot, r)) continue;
      const u = Math.round(clamp((k - q.at) * 9, 0, 1) * 4) / 4, m = o.of ? q.L.at(own(t), g, shot, r).x : null, want = m === null ? FRONT : m > p.x ? 0.5 : Math.PI - 0.5; const all = ((want - q.h + Math.PI * 3) % TAU) - Math.PI, turn = clamp(all, -1.35, 1.35) * u;
      const B = q.S.dots({ heading: q.h + (all * u - turn), head: turn, gesture: q.pose }); if (u > 0.7) stare(r, B, p.x, p.y, { z: q.L.z, occ: 60, dye: q.dye, skin: q.skin, k: clamp((k - q.at) * 2, 0, 1), turn: all * u - turn + q.h }); else layDots(r, B, p.x, p.y, { z: q.L.z, occ: 60, f: (_u, _v, c) => q.dye(c) });
    }
  } };
}, { high: 62, ramps: [] });

/**
 * ONE FACE. People pass, in two or three lanes; among them somebody stands and looks at us, and is there again in the next shot. n: who pass · x: where the one stands · role: an ordinary one is best
 */
const oneFace = entry((ctx, o) => {
  const n = o.n ?? 8, K = force(o, { rise: 4 }), x = o.x ?? 240, g = ctx.ground ?? 216, s = o.seed, d = o.depth ?? 3.2, L = laneOf(ctx, { silhouette: false, depth: d }), S = createStill({ role: o.role ?? 'woman', size: heroSize(ctx) * L.lane }), skin = skinOf(S), dye = /** @type {any} */ (dyer({ haze: { color: 0x131b27, k: 0.5 } })), W = ctx.worldW ?? 1440, span = Math.min(W, o.w ?? 620);
  const who = Array.from({ length: n }, (_, i) => { const dd = Math.max(0.9, d - 1.9 + 4.2 * hash1(i, s + 1)), l = laneOf(ctx, { depth: dd, silhouette: false }), dir = hash1(i, s + 2) > 0.4 ? 1 : -1; return { L: l, d: dd, dir, v: 17 + 13 * hash1(i, s + 3), p: hash1(i, s + 4) * span, P: createPerson({ role: CROWD[(i * 5 + s) % CROWD.length], size: heroSize(ctx) * l.lane, seed: i + 3, haze: { color: 0x131b27, k: 0.4 + 0.3 * clamp(dd / 7, 0, 1) } }) }; });
  const at = (/** @type {any} */ q, /** @type {number} */ t) => { const c = q.p + q.v * t, m = ((c % span) + span) % span; return x - span / 2 + (q.dir > 0 ? m : span - m); };
  const st = (/** @type {any} */ q, /** @type {number} */ t) => ({ x: at(q, t) * q.L.lane, groundY: 0, dir: q.dir, pose: 'stand', walking: true, t });
  return { reset() { for (const q of who) { const c = st(q, 0); q.P.reset(c.x, 0); q.P.update(0, c); } }, update(/** @type {number} */ dt, /** @type {number} */ t) { for (const q of who) q.P.update(dt, st(q, t)); },
    draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
      for (const q of who) { const X = at(q, t), p = q.L.at(X, g, shot, r); if (q.L.sees(p.x, 30, shot, r)) q.P.draw(r, { ox: p.x - Math.round(X * q.L.lane), oy: p.y, z: q.L.z, name: `passer${q.p | 0}` }); }
      const k = K(t); if (k <= 0) return; const p = L.at(x, g, shot, r), B = S.dots({ heading: FRONT, nod: 0.08 }); stare(r, B, p.x, p.y, { z: L.z, occ: 90, dye, skin, k });
    } };
}, { high: 52 });

/**
 * LONG NECK. A lit window with the blind down, a head in it as anybody's. The neck grows. w, h: px of the window · color: of the light behind the blind
 */
const longNeck = entry((ctx, o) => {
  const L = onWall(ctx, o), K = force(o, { rise: 14 }), k0 = L.scale * heroSize(ctx) / 62, w = Math.round((o.w ?? 46) * k0), h = Math.round((o.h ?? 62) * k0), s = o.dir ?? 1, R = o.ramp ?? [0x2a2118, 0x4e3a24, 0x7a5a34, 0xa67f4a, 0xcaa468];
  const pane = createArt(w, h, w >> 1, h, (A) => {
    A.mass(0, 0, w, h, SLATE, 2.4, { grain: 0.5, cell: [5, 2] }); A.glow(66).mass(3, 3, w - 6, h - 6, R, (/** @type {number} */ u, /** @type {number} */ v) => 3.1 - 1.5 * Math.hypot((u - 0.44) * 1.1, v - 0.7) - 0.3 * v, { grain: 0.3, cell: [w, 2] });
    // slats, one of them bent, and the cord
    for (let y = 6; y < h - 3; y += 4) A.rect(3, y, w - 6, 1, R[1]); A.glow(0); A.line(w * 0.62, 15, w * 0.8, 18, 1, R[0]); A.rect(w - 7, 3, 1, Math.round(h * 0.4), R[0]); A.glow(0).rect((w >> 1) - 1, 3, 2, h - 6, SLATE[1]).rect(0, h - 3, w, 3, SLATE[3]).rect(0, h - 3, w, 1, SLATE[5]);
  }, 5);
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const p = L.at(o.x ?? 240, o.y ?? L.ground - 46, shot, r), k = K(t), x0 = p.x - (w >> 1) + 3, x1 = x0 + w - 6, y0 = p.y - h + 3, y1 = p.y - 3; pane.draw(r, p.x, p.y, { z: L.z });
    r.addLight({ name: `${o.id ?? 'longneck'}_pane`, x: p.x, y: p.y - h * 0.5, color: lightColor('lamp'), intensity: 0.34, radius: 74 * k0, kind: 'point', soft: true, scatter: 0.2, gi: 0.2 });
    if (k <= 0) return;
    // from the shoulders up in one bow, then along under the top of the frame
    const hr = h * 0.1, rise = h * (0.24 + 0.58 * Math.min(1, k * 1.25)), over = smooth((k - 0.45) / 0.55), bx = p.x - s * w * 0.14, m = 40, nw = Math.max(2, w * 0.1), b = r.batch.style({ z: L.z - 0.003, occ: 0, emis: 0 });
    const put = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ ww) => { const a = Math.max(x0, Math.round(x)), e = Math.min(x1, Math.round(x + ww)), Y = Math.round(y); if (e > a && Y >= y0 && Y < y1) b.rect(a, Y, e - a, 1, GHOST[1]); }, blob = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ a, /** @type {number} */ c) => { for (let j = -Math.ceil(c); j <= c; j++) { const e = a * Math.sqrt(Math.max(0, 1 - (j / (c + 0.4)) ** 2)); put(x - e, y + j, e * 2); } };
    for (let j = 0; j < h * 0.17; j++) { const u = j / (h * 0.17), e = w * (0.08 + 0.2 * smooth(u * 1.25)); put(bx - e, y1 - h * 0.17 + j, e * 2); }
    // it goes up in a slack S; where the frame ends it goes along, and the head hangs down off the end of it
    let x = bx, y = y1 - h * 0.12, a = Math.PI / 2; const stepL = (rise + over * w * 1.15) / m; for (let i = 0; i <= m; i++) { const u = (i * stepL) / rise; const way = u > 0.8 && over > 0 ? Math.PI / 2 - s * smooth((u - 0.8) / 0.45) * (Math.PI * 1.02) * over : Math.PI / 2 - s * 0.55 * Math.sin(u * 5.2) * Math.min(1, k * 1.4); a += (way - a) * 0.45; x += Math.cos(a) * stepL; y = Math.max(y0 + nw * 0.7, y - Math.sin(a) * stepL); blob(x, y, nw * 0.55 * (1.25 - 0.4 * Math.min(1, u)), nw * 0.5); }
    blob(x + Math.cos(a) * hr * 0.8, y - Math.sin(a) * hr * 0.9, hr * 0.82, hr * 1.12); blob(x + Math.cos(a) * hr * 0.5, y - Math.sin(a) * hr * 0.3, hr * 0.9, hr * 0.7);
  } };
}, { high: 62, ramps: [[0x2a2118, 0x4e3a24, 0x7a5a34, 0xa67f4a, 0xcaa468], SLATE] });

/** A SMILE in the dark: a black shape one takes for the dark itself, then teeth on a line that grows too wide, then, late, two small lights over it. w: px at last · y: its row */
const darkSmile = entry((ctx, o) => {
  const L = laneOf(ctx, { silhouette: false, ...o, depth: o.depth ?? 2.5 }), K = force(o, { rise: 12 }), S = (o.w ?? 26) * L.scale * heroSize(ctx) / 62, s = o.seed;
  const edge = (/** @type {number} */ j) => { const v = j / S; return v < -0.95 ? 0 : v < 0.42 ? 0.62 * Math.sqrt(Math.max(0, 1 - ((v + 0.22) / 0.74) ** 2)) : v < 0.66 ? 0.3 : 0.3 + 0.85 * smooth((v - 0.6) / 0.5); };
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const k = K(t); if (k <= 0.02) return; const p = L.at(o.x ?? 240, o.y ?? L.ground - 52, shot, r), half = Math.max(2, Math.round(S * (0.36 + 0.64 * k) / 2)), bow = S * (0.1 + 0.2 * k), thick = Math.max(1, S * 0.17 * (0.4 + 0.6 * k));
    // head and shoulders: no edge, only less and less light
    const fx = r.fx; fx.style({ ...SHADE, z: L.z + 0.002 }); for (let q = 0; q < 3; q++) for (let j = -Math.round(S * 0.95) - 3 + q * 2; j < S * 2.3; j++) { const e = Math.round(edge(j) * S + 4 - q * 3 + (hash1(j >> 1, s + q) - 0.5) * 3), low = 1 - smooth((j / S - 1) / 1.2); if (e > 0 && low > 0.04) fx.rect(p.x - e, p.y + j, e * 2, 1, 0x04060a, [0.3, 0.45, 0.8][q] * Math.min(1, k * 5) * low); }
    const b = r.batch, tw = Math.max(2, S / 9); for (let i = -half; i <= half; i++) {
      const u = i / (half + 0.5), n = Math.floor((i + half) / tw + 0.35 * hash1(Math.floor((i + half) / tw), s)), th = Math.max(1, Math.round(thick * Math.sqrt(1 - u * u) + (hash1(n, s + 2) - 0.5) * 0.9)), y = Math.round(p.y - bow * u * u * (u < 0 ? 1.12 : 0.9)), gap = Math.floor((i + 1 + half) / tw + 0.35 * hash1(Math.floor((i + 1 + half) / tw), s)) !== n, l = 1.3 + 1.9 * k - 1.5 * u * u - (hash1(n, 7) > 0.72 ? 0.9 : 0);
      b.style({ z: L.z, occ: 0, emis: Math.round((4 + 26 * k) * (1 - 0.7 * u * u)) }); if (gap && th > 1) { b.rect(p.x + i, y - (th >> 1), 1, th, GHOST[1]); continue; } for (let j = 0; j < th; j++) b.rect(p.x + i, y - (th >> 1) + j, 1, 1, th >= 4 && j === th >> 1 ? GHOST[1] : BONE[clamp(Math.round(l - (j > th * 0.6 ? 0.8 : 0)), 0, 3)]);
    }
    const e = clamp((k - 0.72) / 0.28, 0, 1); if (e > 0) { const q = Math.max(1, Math.round(S / 20)), ex = Math.round(S * 0.27); b.style({ z: L.z, occ: 0, emis: Math.round(70 * e) }).rect(p.x - ex, p.y - Math.round(S * 0.46), q, q, PALLID[3]).rect(p.x + ex - 1, p.y - Math.round(S * 0.43), q, q, PALLID[3]); }
  } };
}, { high: 20, ramps: [BONE] });

/**
 * EYES OPEN in a dark place, a pair and one more pair, at every height and distance: small lights in something darker than the dark. They look about, each for itself; at the end
 * they all shut and open together. n: pairs · w, h: px · of or look: [x, y] what they turn to at last
 */
const eyesOpen = entry((ctx, o) => {
  const L = laneOf(ctx, { silhouette: false, ...o, depth: o.depth ?? 3 }), K = force(o, { rise: 16 }), n = o.n ?? 11, w = o.w ?? 150, h = o.h ?? 74, s = o.seed, kk = L.scale * heroSize(ctx) / 62, own = ownerOf(ctx, { ...o, x: undefined }), IR = o.ramp ?? [0x3a2a18, 0x7a5a28, 0xb8903e, 0xe8cf8a];
  /** @type {any[]} */ const E = []; for (let i = 0, tries = 0; i < n && tries < 600; tries++) { const a = hash1(tries, s) - 0.5, v = hash1(tries, s + 1), q = [1, 1, 2, 2, 3, 5][Math.floor(hash1(tries, s + 2) * 6)], x = a * w, y = (v - 0.5) * h * (1 - 0.9 * a * a), m = 5 + q * 4; if (E.some((e) => Math.abs(e.x - x) < (e.m + m) * 0.9 && Math.abs(e.y - y) < (e.m + m) * 0.5) || (q === 5 && E.some((e) => e.q === 5))) continue; E.push({ x, y, q, m, at: 0.05 + 0.8 * (i / n) ** 0.85, slope: 0.25 + 0.4 * hash1(tries, s + 3), s: tries }); i++; }
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const k = K(t); if (k <= 0) return; const p = L.at(o.x ?? 240, o.y ?? L.ground - 66, shot, r), goal = o.look ?? (o.of ? [own(t), L.ground - 50] : null), all = smooth((k - 0.82) / 0.14), fx = r.fx, b = r.batch, T0 = t / 4.3, beat = T0 - Math.floor(T0);
    for (const e of E) {
      const u = clamp((k - e.at) * 9, 0, 1); if (u <= 0) continue; const X = p.x + Math.round(e.x * kk), Y = p.y + Math.round(e.y * kk), q = Math.max(1, Math.round(e.q * kk)), gap = q + 1 + Math.round(q * 0.7), T = t * 0.19 + hash1(e.s, 5) * 9, c = Math.floor(T);
      // what they belong to
      fx.style({ ...SHADE, z: L.z + 0.001 }); for (const [g, al] of [[1, 0.3], [0.66, 0.42]]) { const rx = e.m * kk * g, ry = rx * 0.9; for (let j = -Math.round(ry); j <= ry * 1.5; j++) { const q2 = j > 0 ? j / (ry * 1.5) : j / ry, half = Math.round(rx * Math.sqrt(Math.max(0, 1 - q2 * q2))); if (half > 0) fx.rect(X - half, Y + j, half * 2 + 1, 1, 0x04060a, al * smooth(u * 2)); } }
      const shut = all > 0.5 ? beat < 0.045 : (T - c) * 5.2 < 0.16 && hash2(c, e.s, 6) > 0.35, op = shut ? 0 : smooth(u), H = q * 0.62 * op, gx = goal ? Math.sign(goal[0] - (o.x ?? 240) - e.x) : 0, look = Math.round(((hash2(c, e.s, 8) - 0.5) * 1.5 * (1 - all) + gx * 0.7 * all) * Math.max(0.5, q * 0.35));
      for (const d of [-1, 1]) {
        if (op < 0.1) continue; const cx = X + d * gap + (q < 3 ? look : 0);
        if (q < 3) { b.style({ z: L.z, occ: 0, emis: Math.round(20 + 70 * op) }); b.rect(cx - (q >> 1), Y, q, 1, IR[q === 1 ? 1 + Math.round(op) : 2]); if (q > 1 && op > 0.8) b.rect(cx - (q >> 1) + (d > 0 ? 1 : 0), Y - 1, 1, 1, IR[1]); continue; }
        // a slit that widens: the outer corner higher, a dark slit in the light
        const g = q * 0.8; for (let i = -Math.round(g); i <= g; i++) { const u2 = i / (g + 0.4), v = H * (1 - u2 * u2), mid = -i * d * e.slope * 0.35, y0 = Math.round(mid - v * 0.7), y1 = Math.round(mid + v * 0.75); for (let j = y0; j <= y1; j++) { const pu = Math.abs(i - look * 0.6) < 0.6 && y1 - y0 > 1 && j > y0; b.style({ z: L.z, occ: 0, emis: pu ? 0 : Math.round(20 + 40 * op) }).rect(cx + i, Y + j, 1, 1, pu ? GHOST[0] : IR[clamp(2 - Math.round(Math.abs(u2) * 1.3) - (j === y0 ? 1 : 0) + (i === Math.round(-g * 0.4) && j === y0 + 1 ? 1 : 0), 0, 3)]); } }
      }
    }
  } };
}, { high: 62, ramps: [[0x3a2a18, 0x7a5a28, 0xb8903e, 0xe8cf8a]] });

/**
 * HANDS come out of the water (from: 'floor': through the boards), still, and close on nothing. n · w: px they are spread over · y: the row of the water · size: 1 = a little over life size;
 * one of them at size 4 is a thing of its own
 */
const handsFromWater = entry((ctx, o) => {
  const K = force(o, { rise: 12 }), n = o.n ?? 5, w = o.w ?? 150, s = o.seed, S = o.ramp ?? WET, d0 = o.depth ?? 2, M = 6, dry = o.from === 'floor';
  const A = Array.from({ length: n }, (_, i) => {
    const L = laneOf(ctx, { silhouette: false, ...o, scale: 1, depth: d0 + (hash1(i, s + 1) - 0.3) * (n > 1 ? 2.6 : 0) }), l = clamp(13 * (o.scale ?? 1) * (o.size ?? 1) * L.lane * heroSize(ctx) / 62 * (0.86 + 0.3 * hash1(i, s + 3)), 6, 120), side = hash1(i, s + 4) > 0.5 ? 1 : -1, lean = (hash1(i, s + 5) - 0.5) * 0.7, up = l * (0.7 + 0.9 * hash1(i, s + 6)), kept = /** @type {any[]} */ ([]);
    return { L, l, up, x: n > 1 ? ((i + 0.5) / n - 0.5) * w + (hash1(i, s) - 0.5) * (w / n) * 1.1 : 0, at: n > 1 ? 0.5 * hash1(i, s + 2) : 0, pic: (/** @type {number} */ c) => (kept[c] ??= modelled([[0, l * 0.9, l * 0.17, Math.sin(lean * 0.5) * up * 0.5, -up * 0.5, l * 0.135], [Math.sin(lean * 0.5) * up * 0.5, -up * 0.5, l * 0.135, Math.sin(lean) * up, -up, l * 0.1], ...handRods(Math.sin(lean) * up, -up + l * 0.06, l, Math.PI - lean * 1.3, { spread: 0.34 - 0.2 * (c / M), curl: 0.12 + 0.62 * (c / M), side, long: 1.12, seed: i + s })], { ramp: S, mid: l > 30 ? 1.5 : 1.3, span: 1.9 })) };
  });
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const k = K(t); if (k <= 0) return; const fx = r.fx;
    A.forEach((q, i) => {
      const u = smooth((k - q.at) / 0.4), p = q.L.at((o.x ?? 240) + q.x, o.y ?? q.L.ground, shot, r), a0 = smooth((k - q.at + 0.12) / 0.12), l = q.l, B = q.pic(Math.round(smooth((k - q.at - 0.38) / 0.3) * M)), full = q.up + l * 1.1, down = Math.round(full * (1 - u)), sway = Math.round(Math.sin(t * 0.7 + i * 2.1) * 0.8);
      fx.style({ ...SHADE, z: q.L.z + 0.004 });
      if (dry) { for (const [e, a] of [[1, 0.35], [0.66, 0.5]]) for (let j = -2; j <= 2; j++) { const x = Math.round(l * 0.62 * e * Math.sqrt(1 - (j / 2.6) ** 2)); fx.rect(p.x - x, p.y + j, x * 2, 1, 0x04060a, a * a0); } }
      else {
        // the water knows first: rings, flat and broken, and under the arm its picture, upside down, in torn rows
        for (let j = 0; j < 3; j++) { const c = (t * 0.17 + j / 3 + hash1(i, 3)) % 1, rx = l * (0.3 + 1.5 * c), ry = Math.max(1, rx * 0.17), al = a0 * (1 - c) * 0.6; if (al > 0.05) for (let g = 0; g < 22; g++) { if (hash2(g, j, i + s) < 0.32 + 0.3 * c) continue; const g1 = (g / 22) * TAU, x = Math.round(p.x + Math.cos(g1) * rx), y = Math.round(p.y + Math.sin(g1) * ry); fx.rect(x, y, Math.max(2, Math.round(rx * 0.16)), 1, Math.sin(g1) < 0 ? 0x6f8ea0 : 0x0a141c, al); } }
        for (let j = 1; j < full * 0.7 * u; j++) { const v = -j - B.y + down - 1 + Math.round(l * 0.9) * 0, row = v; if (row < 0 || row >= B.h || hash2(j >> 1, i, 5) < 0.22 + 0.4 * (j / full)) continue; const jit = Math.round(Math.sin(j * 0.9 + t * 1.1) * (0.6 + j * 0.05)); let from = -1; for (let x = 0; x <= B.w; x++) { const on = x < B.w && B.C[row * B.w + x] >= 0; if (on && from < 0) from = x; if (!on && from >= 0) { fx.rect(p.x + B.x + from + jit, p.y + j, x - from, 1, 0x060b10, 0.5 * (1 - j / full)); from = -1; } } }
      }
      if (u < 0.03) return;
      layDots(r, B, p.x + sway, p.y + down, { z: q.L.z, emis: 0, f: (x, v, c) => (B.y + v + down >= 0 ? -1 : c) });
      if (!dry) { const b = r.batch.style({ z: q.L.z - 0.001, occ: 0, emis: 20 }), ww = Math.round(l * 0.17); b.rect(p.x - ww - 1 + sway, p.y - 1, ww * 2 + 2, 1, S[3]); const c = (t * 0.42 + hash1(i, 4)) % 1; if (u > 0.6 && c < 0.5) b.rect(p.x + sway + (i & 1 ? 1 : -1), Math.round(p.y - full * 0.55 * (1 - (c * 2) ** 2)), 1, 2, RAIN[2]); }
    });
  } };
}, { high: 34, ramps: [WET, RAIN] });

/**
 * A GIANT stands behind the fog: one tone darker than the air, its head over the picture or near it, its feet nowhere. Every ten seconds the weight goes to the other leg.
 * h: px it is tall (150: the head under the top of the frame; 220: no head) · color: of the air there · depth: metres (30)
 */
const fogGiant = entry((ctx, o) => {
  const K = force(o, { rise: 16 }), L = laneOf(ctx, { silhouette: false, ...o, scale: 1, depth: o.depth ?? 30 }), h = o.h ?? 158, s = o.seed, base = o.color ?? 0x1c2836, cool = (/** @type {number} */ c) => (Math.round(((c >> 16) & 255) * 0.44) << 16) | (Math.round(((c >> 8) & 255) * 0.52) << 8) | Math.round((c & 255) * 0.6), TONE = o.tone ?? cool(base);
  const B = modelled(puppet(h, { head: 0.046, hip: 0.56, sh: 0.86, wide: 0.085, hips: 0.045, girth: 0.9, arm: 0.285, hand: 0.1, limb: 0.9, neck: 0.03, tilt: 0.22, bow: 0.012, arms: [[0.09, 0.03], [0.13, 0.0]] }).rods, { ramp: GHOST, mid: 1 });
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const k = K(t); if (k <= 0) return; const p = L.at(o.x ?? 240, o.y ?? L.ground, shot, r), c = t / 11 + hash1(s, 1), sway = Math.round(3 * (smooth(((c % 1) - 0.1) / 0.5) * ((Math.floor(c) & 1) * 2 - 1))), { w } = B, fx = r.fx, lift = Math.min(1, k * 1.15);
    fx.style({ ...SHADE, z: o.z ?? Math.max(L.z, 0.6) });
    for (let v = 0; v < B.h; v++) {
      // thick below, thinner above; banks of fog go past it
      const q = v >> 1, low = 1 - smooth((v / B.h - 0.42) / 0.4), bank = smooth((Math.sin(q * 0.11 + t * 0.06 + Math.sin(q * 0.27 - t * 0.04) * 1.1) - 0.35) / 0.6), A = Math.round(lift * low * (0.74 - 0.34 * bank) * 20) / 20, dx = Math.round(sway * (1 - v / B.h)); if (A <= 0.03) continue;
      // (toward the foot it goes in tatters, not at a line)
      let from = -1; for (let u = 0; u <= w; u++) { const on = u < w && B.C[v * w + u] >= 0 && (low > 0.9 || hash2(u >> 3, v >> 2, s) * 0.5 + hash2(u >> 2, v >> 1, s + 1) * 0.5 < low * 1.3); if (on && from < 0) from = u; if (!on && from >= 0) { const x = p.x + B.x + from + dx, n = u - from; fx.rect(x - 1, p.y + B.y + v, n + 2, 1, TONE, A * 0.4); if (n > 2) fx.rect(x, p.y + B.y + v, n, 1, TONE, A); from = -1; } }
    }
  } };
}, { high: 200, ramps: [FOGS] });

/** IN THE CORNER under the ceiling it holds on, back down, and has been there all along; its hair hangs. y: the ceiling · k: how much of it the eye makes out; at the end two lights */
const ceilingFigure = entry((ctx, o) => {
  const L = laneOf(ctx, { silhouette: false, ...o, scale: 1, depth: o.depth ?? 3 }), K = force(o, { rise: 14 }), H = heroSize(ctx) * L.lane * (o.scale ?? 1) * 1.15, d = o.dir ?? 1, s = o.seed, P = /** @type {Rod[]} */ ([]), m = (/** @type {number} */ v) => v * H, hx = m(0.27), hy = m(0.27), R = m(0.066);
  // elbows and knees stick out below its back; hands and feet lie flat on the ceiling
  const limb = (/** @type {number[]} */ a, /** @type {number[]} */ b, /** @type {number[]} */ c, /** @type {number} */ r0) => P.push([m(a[0]), m(a[1]), m(r0), m(b[0]), m(b[1]), m(r0 * 0.72), -0.2], [m(b[0]), m(b[1]), m(r0 * 0.72), m(c[0]), m(c[1]), m(r0 * 0.5), 0]);
  limb([-0.14, 0.17], [-0.36, 0.3], [-0.42, 0.02], 0.036); limb([0.15, 0.17], [0.4, 0.33], [0.47, 0.01], 0.027); P.push([m(-0.15), m(0.17), m(0.06), m(0), m(0.145), m(0.05)], [m(0), m(0.145), m(0.05), m(0.15), m(0.17), m(0.072)], [m(0.16), m(0.18), m(0.03), hx, hy, m(0.026)]);
  limb([-0.16, 0.18], [-0.19, 0.4], [-0.27, 0.02], 0.038); limb([0.14, 0.19], [0.05, 0.39], [0.09, 0.01], 0.028);
  for (const [x, a] of [[0.47, 1.1], [0.09, -1.1]]) P.push(...handRods(m(x), m(0.022), m(0.1), a + Math.PI * (a > 0 ? 0.13 : -0.13), { spread: 0.34, curl: 0.05, long: 1.3, thick: 0.9 }));
  P.push([m(-0.42), m(0.02), m(0.018), m(-0.53), m(0.012), m(0.012)], [m(-0.27), m(0.02), m(0.018), m(-0.37), m(0.012), m(0.012)], [hx - R * 0.15, hy, R * 0.9, hx + R * 0.2, hy + R * 0.6, R * 0.78]);
  const B = modelled(P, { ramp: GHOST, mid: 1, span: 1.2, lx: 0.3, ly: 0.9 });
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const k = K(t); if (k <= 0) return; const p = L.at(o.x ?? 240, o.y ?? L.ground - 118, shot, r), seen = 0.22 + 0.78 * smooth(k * 1.3), near = smooth((k - 0.4) / 0.4), { w, h, C } = B, fx = r.fx, X0 = (/** @type {number} */ u, /** @type {number} */ n) => (d > 0 ? p.x + B.x + u : p.x - B.x - u - n);
    fx.style({ ...SHADE, z: L.z });
    // the dark of the corner, then the thing in it, lit by a hair from below
    for (const [e, a] of [[0.62, 0.16], [0.42, 0.2]]) for (let j = 0; j < H * 0.5; j += 2) { const x = Math.round(H * e * (1 - (j / (H * 0.5)) ** 2) / 2) * 2; if (x > 0) fx.rect(p.x - x, p.y + j, x * 2, 2, 0x04060a, a * seen); }
    for (let v = 0; v < h; v++) { let run = -1, from = 0; for (let u = 0; u <= w; u++) { let c = -1; if (u < w && C[v * w + u] >= 0 && B.y + v >= 0) { const low = v === h - 1 || C[(v + 1) * w + u] < 0; c = low && hash1(u >> 1, s) < near * 0.85 ? 0x324052 : C[v * w + u] === GHOST[2] || C[v * w + u] === GHOST[3] ? GHOST[1] : 0x04060a; } if (c === run) continue; if (run >= 0) fx.rect(X0(from, u - from), p.y + B.y + v, u - from, 1, run, 0.16 + 0.8 * seen); run = c; from = u; } }
    const X = p.x + Math.round(d * hx), Y = p.y + Math.round(hy), rr = Math.ceil(R); for (let i = -rr; i <= rr; i++) { const n = Math.round((R * 1.6 + H * (0.1 + 0.16 * hash1(i, s + 5)) * (1 - 0.5 * Math.abs(i) / rr)) * (0.5 + 0.5 * seen)), sw = Math.round(Math.sin(t * 0.7 + i * 0.5) * 0.9); fx.rect(X + i, Y - Math.round(R * 0.3), 1, Math.round(n * 0.6), 0x04060a, 0.15 + 0.8 * seen).rect(X + i + sw, Y - Math.round(R * 0.3) + Math.round(n * 0.6), 1, Math.round(n * 0.45), 0x04060a, 0.1 + 0.7 * seen); }
    const e = clamp((k - 0.78) / 0.22, 0, 1); if (e > 0 && (t * 0.21) % 1 > 0.035) r.batch.style({ z: L.z - 0.003, occ: 0, emis: Math.round(80 * e) }).rect(X - Math.round(R * 0.5), Y + Math.round(R * 0.35), 1, 1, PALLID[4]).rect(X + Math.round(R * 0.45), Y + Math.round(R * 0.2), 1, 1, PALLID[4]);
  } };
}, { high: 50 });

/**
 * UNDER THE DOOR there is light, and in the light two feet. They come, they stand; at last the handle goes down. k 0..0.5: they come · 0.5..0.8: they stand · from 0.8: the handle
 */
const feetUnderDoor = entry((ctx, o) => {
  const L = onWall(ctx, o), K = force(o, { rise: 14 }), m = L.scale * heroSize(ctx) / 62, D = doorArt(m, o), w = Math.round(34 * m), h = Math.round(80 * m), gap = Math.max(2, Math.round(3 * m)), d = o.dir ?? 1, G = o.glow ?? [0x8a5c28, 0xc9964c, 0xe8be70, 0xf6e2b4];
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const k = K(t), p = L.at(o.x ?? 240, o.y ?? L.ground, shot, r); D.draw(r, p.x, p.y, { z: L.z });
    const come = smooth(k / 0.5), cx = d * (w * 0.75) * (1 - come), step = k < 0.5 ? Math.sin(k * 26) * 1.6 * (1 - come) : 0, fw = Math.max(3, Math.round(6 * m)), feet = [cx - fw * 0.95 + step, cx + fw * 0.95 - step], x0 = p.x - (w >> 1), b = r.batch.style({ z: L.z - 0.002, occ: 0, emis: 150 });
    const dark = (/** @type {number} */ i) => k > 0.01 && feet.some((f) => Math.abs(i - w / 2 - f) < fw / 2), fx = r.fx; for (let i = 0, from = 0, on = !dark(0); i <= w; i++) { const q = i < w ? !dark(i) : !on; if (q === on) continue; if (on) b.rect(x0 + from, p.y - gap, i - from, gap, G[2]).rect(x0 + from, p.y - 1, i - from, 1, G[3]); from = i; on = q; }
    b.rect(x0 + w, p.y - Math.round(h * 0.93), 1, Math.round(h * 0.22), G[0]).rect(x0 + w, p.y - Math.round(h * 0.6), 1, Math.round(h * 0.09), G[0]);
    // the same light on the boards before it, cut by the same feet
    fx.style({ blend: 'add', z: L.z + 0.01, lit: false, on: null, ramp: null, thin: 0, gain: 1, absorb: 1, onMat: false, air: false, parallax: null }); const deep = Math.round(15 * m); for (let j = 0; j < deep; j++) { const u = j / deep, sp = j * 0.55, a = 0.34 * (1 - u) ** 1.4; for (let i = 0; i < w; i += 2) if (!dark(i) && bayer(i >> 1, j) < 1.15 - u) fx.rect(Math.round(x0 + i + (i / w - 0.5) * 2 * sp), p.y + j, 3, 1, G[1], a); }
    r.addLight({ name: `${o.id ?? 'door'}_gap`, x: p.x, y: p.y + 2, color: lightColor('lamp'), intensity: 0.42, radius: 46 * m, kind: 'point', aspect: 2, scatter: 0.1, gi: 0.2 });
    const down = smooth((k - 0.8) / 0.14), hx = p.x + Math.round(w * 0.34), hy = p.y - Math.round(h * 0.46), n = Math.max(3, Math.round(6 * m)), c = r.batch.style({ z: L.z - 0.002, occ: 0, emis: 0 }); c.rect(hx, hy - 2, 2, Math.max(4, Math.round(7 * m)), BRONZE[2]); c.line(hx, hy, hx - n * Math.cos(down * 0.8), hy + n * Math.sin(down * 0.8), 1, BRONZE[5]);
  } };
}, { high: 80, ramps: [TIMBER, BRONZE] });

/**
 * A SHADOW GROWS on the wall, of somebody who is not in the picture: first a head and shoulders low down, then the length of an arm, then the hand, and the hand is too long.
 * x: where it is thrown · dir: the way it reaches · a: how dark · h0, h1: its height at first and at last, in grown-ups
 */
const growingShadow = entry((ctx, o) => {
  const L = onWall(ctx, o), K = force(o, { rise: 14 }), H = heroSize(ctx) * L.scale, d = o.dir ?? 1, N = 14, kept = /** @type {any[]} */ ([]), h0 = o.h0 ?? 0.95, h1 = o.h1 ?? 1.75;
  const at = (/** @type {number} */ i) => (kept[i] ??= (() => { const u = i / (N - 1), up = smooth((u - 0.3) / 0.7); return modelled(puppet(H * (h0 + (h1 - h0) * u), { head: 0.062, sh: 0.82, wide: 0.1, girth: 1.05, limb: 1.05, arm: 0.2 + 0.05 * u, hand: 0.1 + 0.07 * up, long: 1 + 0.5 * up, spread: 0.16 + 0.2 * up, curl: 0.22, tilt: 0.1 + 0.3 * u, bow: 0.03 * u, arms: [[0.12, 0.05], [0.14 + 1.25 * up, 0.1 + 1.75 * up]] }).rods, { ramp: GHOST }); })());
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const k = K(t); if (k <= 0) return; const p = L.at((o.x ?? 240) + d * 20 * k, o.y ?? L.ground, shot, r), B = at(Math.round(k * (N - 1))), a = (o.a ?? 0.7) * Math.min(1, k * 2.4), sink = Math.round(B.h * 0.2 * k);
    castDots(r, B, p.x, p.y + sink, { z: L.z + 0.004, a, dir: d, keep: (u, v) => B.y + v + sink < 0 });
    // over the floor to us: two legs, wider and thinner
    const Q = laneOf(ctx, { depth: Math.max(0.2, (o.depth ?? 3.4) - 2.4) }), q = Q.at((o.x ?? 240) - d * 16, o.y ?? L.ground, shot, r), fx = r.fx, n = Math.max(1, q.y - p.y); for (let j = 0; j < n; j++) { const u = j / n, x = p.x + (q.x - p.x) * u, w = H * (0.07 + 0.06 * u) * (1 + k * 0.7); fx.style({ z: L.z + (Q.z - L.z) * u - 0.004 }); for (const s of [-1, 1]) fx.rect(Math.round(x + s * w * 0.95 - w * 0.5), p.y + j, Math.round(w), 1, 0x04060a, a * 0.55 * (1 - u * 0.8)); }
  } };
}, { high: 110 });

/**
 * THE WRONG SHADOW: of somebody in the picture, on the wall behind him. First it does as he does; from k 0.3 it comes after him late; from 0.65 it has its arm out to him.
 * of: whose · role · dx: how far beside him it falls · a: how dark
 */
const wrongShadow = entry((ctx, o) => {
  const L = onWall(ctx, o), K = force(o, { rise: 14 }), own = ownerOf(ctx, o), H = heroSize(ctx) * L.scale * (o.h ?? 1.22), P = createPerson({ role: o.role ?? 'researcher', size: H, seed: 4, hold: null }), dx = o.dx ?? 30, late = (/** @type {number} */ k) => smooth((k - 0.3) / 0.25) * (o.lag ?? 1.6), X = (/** @type {number} */ t) => own(t - late(K(t))) + dx;
  const st = (/** @type {number} */ t) => { const x = X(t), was = X(Math.max(0, t - 1 / 60)), go = Math.abs(x - was) > 0.02, k = K(t), face = Math.sign(own(t) - x) || -1; return { x: x * L.lane, groundY: 0, dir: k > 0.65 ? face : go ? Math.sign(x - was) : o.dir ?? 1, pose: 'stand', walking: go, t, gesture: k > 0.65 ? { name: 'reach' } : undefined }; };
  return { reset() { const s = st(o.t0 ?? 0); P.reset(s.x, 0); P.update(0, s); }, update(/** @type {number} */ dt, /** @type {number} */ t) { P.update(dt, st(t)); },
    draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { const k = K(t); if (k <= 0) return; const x = X(t), p = L.at(x, o.y ?? L.ground, shot, r), B = dotsOf((q) => P.draw(q, { ox: -Math.round(x * L.lane), oy: 0 })); castDots(r, B, p.x, p.y, { z: L.z + 0.004, a: (o.a ?? 0.62) * Math.min(1, k * 5), keep: (u, v) => B.y + v < 0 });
      const far = smooth((k - 0.68) / 0.3); if (far > 0) { const d = Math.sign(own(t) - x) || -1, a = (o.a ?? 0.62) * 0.8, lim = Math.round(B.h * 0.45); let tip = 0, ty = 0; for (let v = 0; v < lim; v++) for (let u = 0; u < B.w; u++) if (B.C[v * B.w + u] >= 0 && (B.x + u) * d > tip) { tip = (B.x + u) * d; ty = B.y + v; }
        const fx = r.fx, n = Math.round(H * 0.3 * far), y0 = p.y + ty + 1, x0 = p.x + d * (tip - 1); for (let i = 0; i < n; i++) fx.rect(x0 + d * i, y0 - Math.round(i * 0.12), 1, i < n * 0.3 ? 3 : 2, 0x04060a, a); const hx = x0 + d * n, hy = y0 - Math.round(n * 0.12); fx.rect(Math.min(hx, hx + d * 3), hy - 1, 4, 4, 0x04060a, a); for (let f = 0; f < 4; f++) { const fl = (4 + 5 * hash1(f, 6)) * (0.4 + 0.6 * far); for (let i = 0; i < fl; i++) fx.rect(hx + d * (4 + i), hy - 1 + f + Math.round((f - 1.5) * i * 0.22), 1, 1, 0x04060a, a * (1 - 0.4 * i / fl)); } }
    } };
}, { high: 76 });

/** old mirror glass */
const SILVER = Object.freeze([0x0e1315, 0x1c2426, 0x2e3938, 0x47534f, 0x74817a]);
/**
 * A REFLECTION THAT LAGS. A mirror on the wall, old silver with blind spots; who is in it comes `lag` seconds after, and from k 0.7 on stays and looks at us.
 * w, h: px of the glass · of: whose · role
 */
const lateReflection = entry((ctx, o) => {
  const L = onWall(ctx, o), K = force(o, { rise: 12 }), own = ownerOf(ctx, o), m = L.scale * heroSize(ctx) / 62, w = Math.round((o.w ?? 54) * m), h = Math.round((o.h ?? 84) * m), role = o.role ?? 'researcher', size = heroSize(ctx) * L.scale * 0.97, hz = { color: 0x46524f, k: 0.3 }, P = createPerson({ role, size, seed: 3, hold: null, haze: hz }), S = createStill({ role, size }), dye = /** @type {any} */ (dyer({ haze: hz })), x0 = o.x ?? 240;
  const lag = (/** @type {number} */ t) => K(t) * (o.lag ?? 2.2), X = (/** @type {number} */ t) => x0 + (own(Math.max(0, t - lag(t))) - x0) * 0.62, st = (/** @type {number} */ t) => { const x = X(t), was = X(Math.max(0, t - 1 / 60)), go = Math.abs(x - was) > 0.02; return { x: x * L.lane, groundY: 0, dir: go ? Math.sign(x - was) : o.dir ?? 1, pose: 'stand', walking: go, t }; };
  const frame = createArt(w + 8, h + 8, (w >> 1) + 4, h + 4, (A) => { A.mass(0, 0, w + 8, h + 8, BRONZE, (/** @type {number} */ u, /** @type {number} */ v) => 2.2 - v + (u < 0.07 ? 1 : 0), { grain: 0.8, cell: [2, 3] }); A.rect(3, 3, w + 2, h + 2, BRONZE[0]); A.rect(1, 1, w + 6, 1, BRONZE[4]); // the room once more in it: a wall, where it ends, boards that run away from us
    const fl = Math.round(h * 0.8); A.glow(20).mass(4, 4, w, fl, SILVER, (/** @type {number} */ u, /** @type {number} */ v) => 2.7 - v * 0.5 - 0.9 * Math.abs(u - 0.4), { grain: 0.55, cell: [7, 3] }).rect(4, 4 + fl - 2, w, 1, SILVER[3]).rect(4, 4 + fl - 1, w, 1, SILVER[0]); A.glow(12).mass(4, 4 + fl, w, h - fl, TIMBER, (/** @type {number} */ u, /** @type {number} */ v) => 1.9 - 0.5 * v - (Math.abs(((u - 0.5) * (6 - 2.6 * v) + 20) % 1) < 0.1 ? 1.2 : 0), { grain: 0.3, cell: [5, 1] }).glow(0); }, 4);
  return { reset() { const s = st(0); P.reset(s.x, 0); P.update(0, s); }, update(/** @type {number} */ dt, /** @type {number} */ t) { P.update(dt, st(t)); },
    draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
      const p = L.at(x0, o.y ?? L.ground - 12, shot, r), k = K(t), x = X(t), stays = k > 0.7, B = stays ? S.dots({ heading: FRONT }) : dotsOf((q) => P.draw(q, { ox: -Math.round(x * L.lane), oy: 0 })), rx = stays ? p.x : p.x + Math.round((x - x0) * L.lane), y = p.y + Math.round(9 * m); frame.draw(r, p.x, p.y, { z: L.z });
      const a = p.x - (w >> 1), e = a + w, top = p.y - h; layDots(r, B, rx, y, { z: L.z - 0.002, emis: 34, f: (u, v, c) => { const X2 = rx + B.x + u, Y = y + B.y + v; return X2 < a || X2 >= e || Y < top || Y >= p.y ? -1 : stays ? dye(c) : c; } });
      // blind spots from the rim inward, and one streak of light
      const b = r.batch.style({ z: L.z - 0.004, occ: 0, emis: 0 }); for (let i = 0; i < 46; i++) { const u = hash1(i, o.seed), v = hash1(i, o.seed + 1), q = Math.min(u, 1 - u) * w, n = 1 + Math.floor(hash1(i, 3) * 3); if (q < 2 + 7 * hash1(i, 2) ** 2) b.rect(a + Math.round(u * (w - n)), top + Math.round(v * (h - 2)), n, 1 + (i & 1), SILVER[i % 3 ? 1 : 0]); } for (let j = 0; j < h * 0.5; j++) if (bayer(j, j >> 1) > 0.35) b.rect(a + Math.round(w * 0.72 - j * 0.45), top + 4 + j, 2, 1, SILVER[4]);
    } };
}, { high: 84, ramps: [BRONZE, SILVER, TIMBER] });

/**
 * SAND STANDS UP as somebody, grain by grain, and does not hold for long: k up, and down again. ramp: of the stuff (SET_RAMPS.SNOW, ash, salt) · dir: the way the wind takes it
 */
const sandShape = entry((ctx, o) => {
  const L = laneOf(ctx, { silhouette: false, ...o, scale: 1, depth: o.depth ?? 1.5 }), K = force(o, { rise: 14 }), size = heroSize(ctx) * L.lane * (o.scale ?? 1) * 1.06, R = o.ramp ?? SET_RAMPS.SAND, s = o.seed, top = R.length - 1, d = o.dir ?? 1, mid = o.mid ?? top * 0.52;
  const q = puppet(size, { head: 0.072, sh: 0.8, wide: 0.105, girth: 1.18, limb: 1.25, arm: 0.2, hand: 0.085, neck: 0.03, tilt: 0.3, bow: 0.02, arms: [[0.16, 0.05], [0.22, 0.02]], legs: [[0.07, 0.03], [0.07, 0.03]] }), B = modelled([...q.rods, [-size * 0.06, 0, size * 0.1, -size * 0.02, -size * 0.34, size * 0.07], [size * 0.06, 0, size * 0.1, size * 0.03, -size * 0.3, size * 0.07]], { ramp: R, mid, span: 1.7, grain: 1.3, seed: s, seam: 0.8 }), { w, h, C } = B, yb = -B.y;
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const k = K(t); if (k <= 0) return; const p = L.at(o.x ?? 240, o.y ?? L.ground, shot, r), b = r.batch.style({ z: L.z, occ: 90, emis: 0 }), up = yb * smooth(k * 1.08), line = yb - up;
    // it stands from the ground up; the topmost part is not firm yet and breaks away with the wind, in clumps
    for (let v = Math.max(0, Math.floor(line)); v < yb; v++) { const soft = size * 0.22 * smooth((1.06 - k) * 2.5) + 3, loose = clamp(1 - (v - line) / soft, 0, 1) * 0.85; let run = -1, from = 0; for (let u = 0; u <= w; u++) { let c = -1; if (u < w && C[v * w + u] >= 0 && hash2(u >> 1, (v >> 1) + Math.floor(t * 1.5 + hash1(u >> 1, 4)), s + 2) >= loose) c = C[v * w + u]; if (c === run) continue; if (run >= 0) b.rect(p.x + B.x + from, p.y + B.y + v, u - from, 1, run); run = c; from = u; } }
    for (let i = 0; i < 26; i++) { const u = Math.floor(hash1(i, s + 3) * w), T = 0.8 + 0.9 * hash1(i, s + 4), c = ((t + hash1(i, s + 5) * 3) / T) % 1; let v0 = Math.max(0, Math.floor(line)); while (v0 < yb && C[v0 * w + u] < 0) v0++; if (v0 >= yb) continue; const blown = i % 3 === 0 && k > 0.2, x = p.x + B.x + u + d * Math.round(blown ? 30 * c : 3 * c), y = p.y + B.y + v0 + Math.round((blown ? 0.25 : 1) * (yb - v0) * c * c); b.rect(x, Math.min(p.y, y), blown ? 2 : 1, 1, R[clamp(Math.round(mid) + (i % 3) - 1, 0, top)]); }
    // the heap it is drawn from: a lit side, a side in shade, ribs
    const mw = size * (0.2 + 0.3 * Math.sin(Math.min(1, k * 1.15) * 2)), mh = Math.max(2, size * 0.13 * Math.min(1, k * 4)); for (let j = 0; j <= mh; j++) { const e = Math.round(mw * (1 - (j / (mh + 1)) ** 0.7) + (hash1(j, s) - 0.5) * 4), off = Math.round(d * mw * 0.12); if (e < 1) continue; for (let i = -e; i < e; i += 2) { const q2 = i / e, rib = Math.sin((i + j * 2.4) * 0.5) > 0.55 ? 0.8 : 0; b.rect(p.x + off + i, p.y - j + 1, Math.min(2, e - i), 1, R[clamp(Math.round(mid + 0.7 - q2 * 1.5 + rib + (hash2(i, j, s) - 0.5)), 0, top)]); } }
  } };
}, { high: 64, ramps: [SET_RAMPS.SAND] });

/** A SWARM hangs in the air and becomes somebody. n: insects · k: how far they have come together; at 1 it stands, black, and its edge never rests */
const swarmBody = entry((ctx, o) => {
  const L = laneOf(ctx, { silhouette: false, ...o, scale: 1, depth: o.depth ?? 1.2 }), K = force(o, { rise: 16 }), size = heroSize(ctx) * L.lane * (o.scale ?? 1) * 1.1, B = modelled(puppet(size, { head: 0.07, tilt: 0.16, arms: [[0.16, 0.06], [0.2, 0.02]], limb: 1.1, hand: 0.09, spread: 0.24 }).rods, { ramp: GHOST, mid: 0.9, span: 1.2 }), n = o.n ?? 620, s = o.seed, R = o.ramp ?? GHOST, spots = /** @type {number[][]} */ ([]);
  for (let v = 0; v < B.h; v++) for (let u = 0; u < B.w; u++) { const on = (/** @type {number} */ a, /** @type {number} */ c) => a >= 0 && c >= 0 && a < B.w && c < B.h && B.C[c * B.w + a] >= 0; if (on(u, v) && !(on(u - 2, v) && on(u + 2, v) && on(u, v - 2))) spots.push([B.x + u, B.y + v]); }
  const F = Array.from({ length: n }, (_, i) => ({ h: spots[Math.floor(hash1(i, s) * spots.length)] ?? [0, 0], a: hash1(i, s + 1) * TAU, q: hash1(i, s + 2), w: 0.4 + 1.1 * hash1(i, s + 3), at: hash1(i, s + 4) * 0.6, big: hash1(i, s + 6) }));
  return { draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
    const k = K(t); if (k <= 0) return; const p = L.at(o.x ?? 240, o.y ?? L.ground, shot, r), few = Math.min(1, k * 6), core = smooth((k - 0.42) / 0.5);
    // where they sit close one sees only black: in clots that join
    if (core > 0) layDots(r, B, p.x, p.y, { z: L.z + 0.001, f: (u, v, c) => (hash2(u >> 2, (v >> 2) + Math.floor(t * 1.2 + hash2(u >> 2, v >> 2, s)), s + 9) * 0.55 + hash2(u >> 1, v >> 1, s + 8) * 0.45 < core * 0.93 ? (c === GHOST[2] || c === GHOST[3] ? GHOST[2] : c) : -1) });
    const b = r.batch.style({ z: L.z, occ: 0, emis: 0 });
    F.forEach((q, i) => { if (q.q > few) return; const u = i % 7 === 0 ? 0.2 * k : smooth((k - q.at * 0.8) / 0.42), T = t * q.w + q.a, far = q.q ** 0.7, ox = Math.cos(T) * size * (0.12 + 0.72 * far) + Math.sin(T * 2.3) * 7, oy = -size * 0.62 + Math.sin(T * 1.27 + q.a) * size * 0.42 * far, j = 1.2 + 2.4 * (1 - u), x = ox + (q.h[0] - ox) * u + Math.sin(t * 5.1 + q.a * 5) * j, y = oy + (q.h[1] - oy) * u + Math.cos(t * 4.3 + q.a * 3) * j, wing = Math.floor(t * 12 + i) & 1; b.rect(p.x + Math.round(x), Math.min(p.y - 1, p.y + Math.round(y)), q.big > 0.66 ? 2 : 1, q.big > 0.9 && wing ? 2 : 1, R[i % 6 === 0 ? 2 : i % 2]); });
  } };
}, { high: 66 });

/**
 * THE DEAD CHANNEL. An old set plays nothing; in the grain of the glass somebody stands, and after every cut nearer. stages · on a table of its own (stand: false leaves it out)
 */
const deadChannel = entry((ctx, o) => {
  const L = laneOf(ctx, { silhouette: false, ...o, depth: o.depth ?? 2 }), K = force(o, { rise: 3 }), m = L.scale * heroSize(ctx) / 62, w = Math.round(46 * m), h = Math.round(38 * m), sw = Math.round(31 * m), sh = Math.round(25 * m), up = o.stand === false ? 0 : Math.round(24 * m), C = cuts(o), n = o.stages ?? 4, S = Array.from({ length: n }, (_, i) => createStill({ size: clamp(14 + (62 * m - 14) * (i / (n - 1)) ** 1.5, 14, 160) })), G = [0x10181c, 0x1e2c31, 0x35494e, 0x587076, 0x8aa2a4];
  const set = createArt(w, h + up + 1, w >> 1, h + up, (A) => {
    if (up) { A.mass(3, h, w - 6, 3, TIMBER, 3.6, { grain: 0.5, cell: [5, 1] }); for (const x of [4, w - 7]) A.rect(x, h + 3, 2, up - 3, TIMBER[2]); A.rect(5, h + Math.round(up * 0.6), w - 11, 1, TIMBER[1]); A.mass(9, h + Math.round(up * 0.6) - 4, Math.round(w * 0.4), 4, PAPER, 1.2, { grain: 0.8, cell: [6, 1] }); }
    A.mass(0, 0, w, h, TIMBER, (/** @type {number} */ u, /** @type {number} */ v) => 2.9 - v * 1.3, { grain: 0.5, cell: [9, 1] }); A.rect(0, 0, w, 1, TIMBER[5]).rect(0, h - 1, w, 1, TIMBER[0]); const x = Math.round(3 * m), y = Math.round(4 * m); A.rect(x - 1, y - 1, sw + 2, sh + 2, SLATE[0]); A.rect(x - 1, y + sh + 1, sw + 2, 1, SLATE[3]);
    const kx = x + sw + 3, kw = w - kx - 2; for (let j = 0; j < 4; j++) A.rect(kx, y + sh - 2 - j * 2, kw, 1, TIMBER[0]); A.disc(kx + kw / 2, y + 4, 2.6 * m, 2.6 * m, BRONZE, 3, { grain: 0.4 }); A.disc(kx + kw / 2, y + 4 + 7 * m, 2 * m, 2 * m, BRONZE, 2, { grain: 0.4 }); A.line(w * 0.3, 0, w * 0.3, 1, 1, SLATE[4]);
  }, 6);
  return { reset: C.reset, update(/** @type {number} */ _, /** @type {number} */ __, /** @type {any} */ shot) { C.tick(shot); },
    draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
      const p = L.at(o.x ?? 240, o.y ?? L.ground, shot, r), k = K(t); set.draw(r, p.x, p.y, { z: L.z, dye: L.dye }); if (k <= 0) return;
      const x0 = p.x - (w >> 1) + Math.round(3 * m), y0 = p.y - h - up + Math.round(4 * m), B = S[Math.min(n - 1, C.at(t), Math.round((typeof o.k === 'number' ? o.k : 1) * (n - 1)))].dots({ heading: FRONT }), f = Math.floor(t * 9), cx = x0 + Math.round(sw * 0.56), foot = y0 + sh - 2 + Math.max(0, B.h - sh - 2 > 0 ? Math.round((B.h - sh) * 0.86) : 0), b = r.batch.style({ z: L.z - 0.003, occ: 0, emis: Math.round(48 * k) }), roll = (t * 5) % (sh + 22);
      for (let j = 0; j < sh; j++) { let run = -1, from = 0; const wob = Math.abs(j - roll) < 3 ? 2 : 0; for (let i = 0; i <= sw; i++) { let c = -1; if (i < sw && !((i < 1 || i > sw - 2) && (j < 1 || j > sh - 2))) { const u = x0 + i - wob - cx - B.x, v = y0 + j - foot - B.y, body = u >= 0 && v >= 0 && u < B.w && v < B.h && B.C[v * B.w + u] >= 0, e = Math.hypot(i / sw - 0.45, j / sh - 0.4), g = hash2(i >> 1, j * 131 + f, 7); let q = body ? (g > 0.9 ? 1 : 0) : 2.9 - e * 1.1 + (g - 0.5) * 2 + (wob ? 0.8 : 0); c = G[clamp(Math.round(q), 0, 4)]; } if (c === run) continue; if (run >= 0) b.rect(x0 + from, y0 + j, i - from, 1, run); run = c; from = i; } }
      r.addLight({ name: `${o.id ?? 'set'}_glass`, x: x0 + sw / 2, y: y0 + sh / 2, color: lightColor('fluor'), intensity: 0.4 * k * (1 + 0.05 * Math.sin(t * 5.3)), radius: 84 * m, kind: 'point', scatter: 0.35, gi: 0.3 });
    } };
}, { high: 62, ramps: [[0x10181c, 0x1e2c31, 0x35494e, 0x587076, 0x8aa2a4], TIMBER, BRONZE, SLATE] });

/**
 * MANNEQUINS. They stand where they were put. After a cut one has its head elsewhere, after the next an arm, and all a little nearer to the mark `of`. One has lost a forearm. xs: [px, …]
 */
const mannequins = entry((ctx, o) => {
  const L0 = o.depth ?? 1.6, x = o.x ?? 240, xs = o.xs ?? [x - 66, x - 27, x + 38, x + 70], C = cuts(o), K = force(o, { rise: 0 }), s = o.seed, own = ownerOf(ctx, { ...o, x: o.toX ?? x }), R = o.ramp ?? [0x2e2c2a, 0x57524b, 0x857d70, 0xb1a794, 0xd2c9b4];
  const ARMS = [[[0.1, 0.04], [0.14, 0.1]], [[0.5, -0.75], [0.12, 0.04]], [[0.14, 0.5], [0.6, 1.9]], [[0.1, 0.02], [1.35, 1.5]], [[0.35, 2.5], [0.3, 2.4]], [[0.9, 2.2], [0.14, 0.1]]], kept = new Map();
  const who = xs.map((/** @type {number} */ px, /** @type {number} */ i) => { const L = laneOf(ctx, { depth: L0 + [0, 1.1, 0.5, 1.9, 0.8][i % 5], silhouette: false }); return { x: px, L, H: heroSize(ctx) * L.lane * (0.98 + 0.06 * hash1(i, s)), wide: [0.1, 0.075, 0.095, 0.085][i % 4], first: Math.floor(hash1(i, s + 3) * 2.99) }; });
  const pic = (/** @type {any} */ q, /** @type {number} */ i, /** @type {number} */ arm, /** @type {number} */ turn, /** @type {number} */ side) => { const key = `${i}:${arm}:${turn}:${side}`; let B = kept.get(key); if (B) return B; const D = puppet(q.H, { head: 0.066, neck: 0.05, sh: 0.815, wide: q.wide, girth: 0.92, limb: 0.95, arm: 0.185, hand: 0.082, curl: 0.12, spread: 0.06, side, tilt: turn * 0.14, arms: ARMS[arm], legs: i % 2 ? [[0.03, 0], [0.16, -0.04]] : [[0.05, 0.03], [0.05, 0.03]] }), P = D.rods; B = modelled(i === 1 ? P.filter((p) => !(p.length > 6 && p[2] < 0)) : P, { ramp: R, mid: 1.9, span: 1.5, seam: 1.2, seed: i }); B.head = D.head; B.turn = turn; kept.set(key, B); return B; };
  return { reset: C.reset, update(/** @type {number} */ _, /** @type {number} */ __, /** @type {any} */ shot) { C.tick(shot); },
    draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
      const k = K(t); if (k <= 0 || C.gone(t)) return; const c = Math.min(C.at(t), Math.round(k * (o.stages ?? 6))), goal = own(t);
      who.forEach((/** @type {any} */ q, /** @type {number} */ i) => {
        // whose turn it was up to now: the head, the arm, the place
        let n = 0; for (let j = 1; j <= c; j++) if (hash2(j, i, s) < 0.62 || j === c && i === c % who.length) n++;
        const to = goal > q.x ? 1 : -1, px = q.x + clamp((goal - q.x) * 0.07 * n, -26, 26), turn = n >= 1 ? to : hash1(i, s + 4) > 0.5 ? -to : 0, arm = n >= 2 ? 1 + Math.floor(hash2(n, i, s + 2) * 4.99) : q.first, B = pic(q, i, arm, turn, i & 1 ? -1 : 1), p = q.L.at(px, o.y ?? q.L.ground, shot, r), m = q.H / 62, b = r.batch.style({ z: q.L.z + 0.002, occ: 0, emis: 0 }), fx = r.fx, w = Math.round(9 * m);
        fx.style({ ...SHADE, z: q.L.z + 0.003 }); fx.rect(p.x - w - 2, p.y - 1, w * 2 + 8, 3, 0x04060a, 0.45);
        b.rect(p.x - w, p.y - 1, w * 2, 2, SLATE[1]).rect(p.x - w + 1, p.y - 2, w * 2 - 2, 1, SLATE[4]).rect(p.x - 1, p.y - Math.round(14 * m), 1, Math.round(12 * m), SLATE[3]);
        // joints at neck, waist, knees: a dark line; the paint is off here and there
        const lost = i === 1, hd = B.head; layDots(r, B, p.x, p.y - 2, { z: q.L.z, occ: 80, f: (u, v, cc) => { const y = (B.y + v) / q.H, X = B.x + u; if (lost && X * (i & 1 ? -1 : 1) > q.H * 0.095 && y > -0.62) return -1; if (Math.abs(y + 0.515) < 0.5 / q.H || Math.abs(y + 0.25) < 0.5 / q.H || Math.abs(y + 0.835) < 0.5 / q.H) return R[0]; return hash2(u >> 1, v >> 1, i + 40) > 0.97 ? R[1] : cc; } });
        // the face has no face: a ridge where a nose would be, and the hollows beside it
        const fxx = p.x + Math.round(hd[0] + turn * hd[2] * 0.42), fy = p.y - 2 + Math.round(hd[1]), g = Math.max(1, Math.round(hd[2] * 0.4)); b.style({ z: q.L.z - 0.002, occ: 0, emis: 0 }).rect(fxx - g, fy - 1, g, Math.max(1, g - 1), R[1]).rect(fxx + 1, fy - 1, g, Math.max(1, g - 1), R[1]).rect(fxx, fy - 1, 1, g + 1, R[4]);
      });
    } };
}, { high: 62, ramps: [[0x2e2c2a, 0x57524b, 0x857d70, 0xb1a794, 0xd2c9b4], SLATE] });

export const HORROR_EFFECTS = { nearing, tooTall, peeker, copy, emptyClothes, turningHeads, oneFace, longNeck, darkSmile, eyesOpen, handsFromWater, fogGiant, ceilingFigure, feetUnderDoor, growingShadow, wrongShadow, lateReflection, sandShape, swarmBody, deadChannel, mannequins };
export const HORROR_RAMPS = Object.freeze([GHOST, PALLID]);
