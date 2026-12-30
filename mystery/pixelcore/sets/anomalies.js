// @ts-check
// Modular SCP Anomaly & Atmospheric Visual Effects for Miya's Exit Interview.
// These are composable visual/physical primitives (NOT recycled fixed monsters!) so every
// episode can craft bespoke, script-accurate anomalies:
//   - drawCognitoVoid()      : optical blind-spot cutout / wall-through refraction
//   - drawFloatingObjects()  : zero-gravity drifting keepsakes, debris, papers, or dust
//   - drawShadowElongation() : unnatural stretching floor/wall shadow reacting to light
//   - drawSignalGlitch()     : CRT scanline / radio wave / temporal tear distortion
//   - drawBiolumGlow()       : deep-sea / subterranean pulsing organic light nodes

import { Z } from '../engine/pixelcore.js';
import { SLATE, BRONZE, PAPER, RED, GLOW, MIST } from './palette.js';

// 1. Optical Cognitohazard Blind-Spot (background shows through with subtle shifting shimmer)
export function drawCognitoVoid(r, x, y, w, h, t, opts = {}) {
  const intensity = opts.intensity ?? 1.0;
  if (intensity <= 0.02) return;
  const bgCol = opts.bgColor ?? SLATE[1];
  const lineCol = opts.lineColor ?? SLATE[2];
  const b = r.batch.style({ z: Z.ACTOR - 0.01, occ: 0 });
  b.rect(Math.round(x), Math.round(y), w, h, bgCol);
  const shift = Math.floor(t * 9) % 4;
  for (let row = 0; row < h; row += 4) {
    b.rect(Math.round(x), Math.round(y) + ((row + shift) % h), w, 1, lineCol);
  }
  const shimmer = Math.round((50 + 45 * Math.sin(t * 6.5)) * intensity);
  const be = r.batch.style({ z: Z.ACTOR - 0.02, occ: 0, emis: shimmer });
  be.rect(Math.round(x) - 1, Math.round(y) + 1, 1, h - 2, PAPER[2])
    .rect(Math.round(x) + w, Math.round(y) + 1, 1, h - 2, PAPER[2])
    .rect(Math.round(x) + 2, Math.round(y) + (Math.floor(t * 15) % Math.max(2, h - 2)), Math.max(2, w - 4), 1, PAPER[3]);
}

// 2. Zero-Gravity / Memory-Drift Floating Objects (keepsakes, papers, debris, embers)
export function drawFloatingObjects(r, cx, cy, t, opts = {}) {
  const count = opts.count ?? 14;
  const spreadX = opts.spreadX ?? 160;
  const spreadY = opts.spreadY ?? 84;
  const speed = opts.speed ?? 5.5;
  const colors = opts.colors ?? [BRONZE[3], PAPER[2], GLOW[2], MIST[2]];
  for (let i = 0; i < count; i++) {
    const col = i % Math.max(1, Math.ceil(Math.sqrt(count * 1.5)));
    const row = Math.floor(i / Math.max(1, Math.ceil(Math.sqrt(count * 1.5))));
    const drift = (t * speed + i * 7.3) % 28;
    const gx = Math.round(cx - spreadX * 0.5 + (col / Math.max(1, Math.ceil(Math.sqrt(count * 1.5)) - 1)) * spreadX + Math.sin(t * 0.9 + i) * 3);
    const gy = Math.round(cy - row * (spreadY / 3) - drift * 0.45);
    const pulse = 0.45 + 0.55 * Math.sin(t * 2.2 + i * 1.4);
    const b = r.batch.style({ z: Z.WALL - 0.03, occ: 0, emis: Math.round(95 * pulse) });
    const c = colors[i % colors.length];
    if (i % 3 === 0) b.rect(gx - 3, gy - 2, 7, 4, c);
    else if (i % 3 === 1) b.rect(gx - 2, gy - 2, 4, 4, c);
    else b.rect(gx - 1, gy - 3, 2, 6, c).rect(gx - 3, gy - 1, 6, 2, c);
  }
}

// 3. Unnatural Stretching Shadow (reacts to light, stretches impossibly far across floor/wall)
export function drawShadowElongation(r, x, groundY, t, opts = {}) {
  const dir = opts.dir ?? 1;
  const reach = Math.round((opts.baseLen ?? 48) + (opts.extraLen ?? 72) * (0.5 + 0.5 * Math.sin(t * 0.7)));
  const b = r.batch.style({ z: Z.SURFACE - 0.02, occ: 0 });
  for (let i = 0; i < reach; i += 4) {
    const u = i / Math.max(1, reach);
    const h = Math.max(2, Math.round(14 * (1 - u * 0.65)));
    b.rect(Math.round(x + dir * i), groundY - h + 2, 5, h, SLATE[0]);
  }
}

// 4. Signal / Temporal Tear Glitch Bands (radio interference, time-skip, reality seam)
export function drawSignalGlitch(r, x, y, w, h, t, intensity = 0.8) {
  if (intensity <= 0.02) return;
  const slices = Math.max(2, Math.round(6 * intensity));
  const be = r.batch.style({ z: Z.ACTOR - 0.03, occ: 0, emis: Math.round(110 * intensity) });
  for (let i = 0; i < slices; i++) {
    const seed = Math.sin(t * 19 + i * 31.7) * 43758.5453;
    const f = seed - Math.floor(seed);
    if (f < 0.45) continue;
    const sy = Math.round(y + ((f * 97) % 1) * h);
    const sw = Math.round(w * (0.25 + (f * 0.65)));
    const sx = Math.round(x + ((f * 13) % 1) * Math.max(1, w - sw));
    be.rect(sx, sy, sw, 1 + (i % 2), i % 2 === 0 ? RED[3] : PAPER[3]);
  }
}

// 5. Bioluminescent / Organic Pulsing Nodes (deep ocean, caves, fungal/aquarium anomalies)
export function drawBiolumGlow(r, cx, cy, t, opts = {}) {
  const count = opts.count ?? 6;
  const spread = opts.spread ?? 64;
  const color = opts.color ?? [0.22, 0.82, 0.86];
  const hex = opts.hex ?? 0x52b0b0;
  for (let i = 0; i < count; i++) {
    const ang = (i / count) * Math.PI * 2 + t * 0.25;
    const rad = spread * (0.35 + 0.55 * ((i * 37 % 10) / 10));
    const nx = Math.round(cx + Math.cos(ang) * rad);
    const ny = Math.round(cy + Math.sin(ang) * rad * 0.45);
    const pulse = 0.4 + 0.6 * Math.sin(t * 2.8 + i * 1.7);
    r.batch.style({ z: Z.ACTOR - 0.02, occ: 0, emis: Math.round(160 * pulse) })
      .rect(nx - 1, ny - 1, 3, 3, hex);
  }
  r.addLight({
    name: opts.name ?? `biolum_${Math.round(cx)}`,
    x: cx,
    y: cy,
    color,
    intensity: (opts.intensity ?? 1.2) * (0.75 + 0.25 * Math.sin(t * 2.2)),
    radius: opts.radius ?? 160,
    kind: 'point',
    scatter: 0.65,
  });
}
