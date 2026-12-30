// @ts-check
// Weather, Fire, Underwater & Celestial Effects Library for Miya's Exit Interview (Option B Foundation).
// Expands beyond rain/mist to cover 20+ snow, fire/coal, lake/underwater, and space/sunrise scripts:
//   - drawSnowfall()         : drifting winter snowflakes / driving blizzard streaks
//   - drawFireAndEmbers()    : flickering forge/coal/wildfire flames + rising embers + warm deferred point light
//   - drawUnderwaterBubbles(): rising aquarium / deep-sea bubble columns & caustic shimmer
//   - drawCelestialSky()     : starfield, glowing planet (Jupiter/Pluto), or apocalyptic crimson sunrise

import { Z } from '../engine/pixelcore.js';
import { PAPER, RED, GLOW, BRONZE, MIST, RAIN } from './palette.js';

function hash1(n) {
  const s = Math.sin(n * 127.1 + 311.7) * 43758.5453;
  return s - Math.floor(s);
}

// 1. Drifting Snowfall / Driving Blizzard (deterministic, zero allocation)
export function drawSnowfall(r, camX, camY, W, H, t, opts = {}) {
  const count = opts.count ?? 90;
  const windX = opts.windX ?? -32;
  const fallY = opts.fallY ?? 38;
  const b = r.batch.style({ z: opts.z ?? Z.ACTOR - 0.04, occ: 0, emis: opts.emis ?? 65 });
  for (let i = 0; i < count; i++) {
    const sx = hash1(i * 3.1) * W;
    const sy = hash1(i * 7.3) * H;
    const sp = 0.65 + hash1(i * 11.7) * 0.7;
    const sway = Math.sin(t * 2.1 + i) * 6;
    const x = camX + ((((sx + t * windX * sp + sway) % W) + W) % W);
    const y = camY + ((((sy + t * fallY * sp) % H) + H) % H);
    const sz = i % 5 === 0 ? 2 : 1;
    b.rect(Math.round(x), Math.round(y), sz, sz, i % 3 === 0 ? PAPER[3] : MIST[2]);
  }
}

// 2. Flickering Fire, Forge Coals & Rising Embers + Real Deferred Light
export function drawFireAndEmbers(r, x, y, t, opts = {}) {
  const scale = opts.scale ?? 1.0;
  const embers = opts.embers ?? 14;
  const flick = 0.8 + 0.2 * Math.sin(t * 17) * Math.cos(t * 11);
  const bx = Math.round(x);
  const by = Math.round(y);

  // Flame tongues (red outer -> amber mid -> bright core)
  const b = r.batch.style({ z: opts.z ?? Z.ACTOR - 0.02, occ: 0, emis: 220 });
  for (let k = -2; k <= 2; k++) {
    const h = Math.round((10 + 7 * Math.abs(Math.sin(t * 13 + k * 1.9))) * scale * (1 - Math.abs(k) * 0.16));
    const wx = bx + Math.round(k * 4 * scale);
    b.rect(wx - 2, by - h, 4, h, RED[3]);
    b.rect(wx - 1, by - Math.round(h * 0.65), 3, Math.round(h * 0.65), BRONZE[4]);
    b.rect(wx - 1, by - Math.round(h * 0.35), 2, Math.round(h * 0.35), GLOW[3]);
  }
  // Rising glowing embers
  for (let i = 0; i < embers; i++) {
    const life = (t * 0.55 + hash1(i * 5.9)) % 1;
    const ex = bx + Math.round((hash1(i * 2.3) - 0.5) * 32 * scale + Math.sin(t * 3.2 + i) * 6);
    const ey = by - Math.round(life * 68 * scale);
    const col = life < 0.5 ? GLOW[3] : RED[3];
    r.batch.style({ z: Z.ACTOR - 0.03, occ: 0, emis: Math.round(210 * (1 - life)) })
      .rect(ex, ey, 2, 2, col);
  }
  if (opts.light !== false) {
    r.addLight({
      name: opts.name ?? `fire_${bx}`,
      x: bx,
      y: by - Math.round(10 * scale),
      color: [1.0, 0.54, 0.20],
      intensity: (opts.intensity ?? 2.2) * flick,
      radius: (opts.radius ?? 210) * scale,
      kind: 'point',
      scatter: 0.65,
    });
  }
}

// 3. Underwater / Aquarium Rising Bubble Columns & Caustics
export function drawUnderwaterBubbles(r, x0, x1, yTop, yBot, t, opts = {}) {
  const count = opts.count ?? 28;
  const speed = opts.speed ?? 22;
  const spanY = Math.max(10, yBot - yTop);
  const b = r.batch.style({ z: opts.z ?? Z.WALL - 0.02, occ: 0, emis: 110 });
  for (let i = 0; i < count; i++) {
    const bx = x0 + hash1(i * 4.7) * (x1 - x0) + Math.sin(t * 2.6 + i) * 4;
    const prog = (t * speed * (0.6 + hash1(i * 8.1) * 0.7) + hash1(i * 2.9) * spanY) % spanY;
    const by = yBot - prog;
    const sz = i % 4 === 0 ? 2 : 1;
    b.rect(Math.round(bx), Math.round(by), sz, sz, RAIN[2]);
  }
}

// 4. Celestial Sky (Starfield + Jupiter/Pluto Planet or Crimson Sunrise)
export function drawCelestialSky(r, camX, camY, W, H, t, opts = {}) {
  const mode = opts.mode ?? 'space'; // 'space' | 'sunrise'
  if (mode === 'space') {
    const stars = opts.stars ?? 55;
    for (let i = 0; i < stars; i++) {
      const sx = camX + Math.round(hash1(i * 6.1) * W);
      const sy = camY + Math.round(hash1(i * 9.3) * (H * 0.58));
      const tw = 0.5 + 0.5 * Math.sin(t * 2.4 + i * 3.1);
      r.batch.style({ z: Z.WALL + 0.03, occ: 0, emis: Math.round(140 * tw) })
        .rect(sx, sy, 1, 1, PAPER[3]);
    }
    if (opts.planet) {
      const px = camX + Math.round((opts.planetX ?? 0.74) * W);
      const py = camY + Math.round((opts.planetY ?? 0.28) * H);
      const pr = opts.planetR ?? 22;
      const pb = r.batch.style({ z: Z.WALL + 0.02, occ: 0, emis: 70 });
      for (let dy = -pr; dy <= pr; dy++) {
        const half = Math.round(Math.sqrt(Math.max(0, pr * pr - dy * dy)));
        const band = Math.abs(dy) % 6 < 2 ? BRONZE[3] : BRONZE[2];
        pb.rect(px - half, py + dy, half * 2, 1, band);
      }
    }
  } else {
    // Apocalyptic crimson/amber sunrise disk on horizon
    const sx = camX + Math.round((opts.sunX ?? 0.5) * W);
    const sy = camY + Math.round((opts.sunY ?? 0.55) * H);
    const sr = opts.sunR ?? 26;
    const sb = r.batch.style({ z: Z.WALL + 0.02, occ: 0, emis: 190 });
    for (let dy = -sr; dy <= sr; dy++) {
      const half = Math.round(Math.sqrt(Math.max(0, sr * sr - dy * dy)));
      sb.rect(sx - half, sy + dy, half * 2, 1, dy < 0 ? RED[3] : BRONZE[4]);
    }
  }
}
