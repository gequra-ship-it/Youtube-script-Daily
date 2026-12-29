// @ts-check
// Reusable SCP horror entities, anomalies, and 1st-person flashlight POV helpers
// for Miya's Exit Interview (Pixelcore).
// Keeps the channel's dark atmospheric pixel-art aesthetic while delivering genuine
// unsettling mystery/SCP tension (no cheap bright jump-scare flashes, no cartoon gore).

import { Z } from '../engine/pixelcore.js';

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
  b.rect(x - Math.round(5 * s), groundY - Math.round(36 * s), Math.max(2, Math.round(3 * s)), Math.round(36 * s), VOID_DARK[0]);
  b.rect(x + Math.round(2 * s), groundY - Math.round(36 * s), Math.max(2, Math.round(3 * s)), Math.round(36 * s), VOID_DARK[1]);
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
