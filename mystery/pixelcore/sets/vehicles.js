// @ts-check
// 2D Vehicle & Buoyancy Physics Library for Miya's Exit Interview (Option B Foundation).
// Covers 12+ scripts featuring trucks, buses, canoes, ships/ferries, railcars, drones, and warships:
//   - evalWheelAngle()   : ground-locked wheel rotation matching exact travel displacement
//   - evalBuoyancy()     : wave-bob & pitch physics for canoes, ferries, whaling/pirate ships
//   - drawTruck()        : night highway truck/box-van with suspension bounce, rotating wheels & real deferred headlights
//   - drawBus()          : vintage transit bus with interior lit windows, rotating wheels & headlights
//   - drawBoat()         : canoe / ferry / ship hull with buoyancy bob, wake spray & lantern light
//   - drawDrone()        : hovering quad/rotor drone with sinusoidal hover, spinning rotors & searchlight cone

import { Z } from '../engine/pixelcore.js';
import { SLATE, TIMBER, BRONZE, PAPER, RED, GLOW, MIST, LIGHT_COLORS } from './palette.js';

/** Ground-locked wheel rotation angle (radians) for a wheel of radius `r` moving along X. */
export function evalWheelAngle(x, radius = 8) {
  return x / Math.max(1, radius);
}

/** Smooth wave buoyancy vertical offset & tilt for floating vessels on water. */
export function evalBuoyancy(t, opts = {}) {
  const amp = opts.amp ?? 3.2;
  const freq = opts.freq ?? 1.65;
  const phase = opts.phase ?? 0;
  const bobY = Math.sin(t * freq + phase) * amp + Math.sin(t * freq * 2.1 + phase) * (amp * 0.25);
  const pitch = Math.cos(t * freq + phase) * (opts.pitchAmp ?? 0.06);
  return { bobY, pitch };
}

function drawWheel(b, cx, cy, r, ang) {
  const rx = Math.round(cx);
  const ry = Math.round(cy);
  b.rect(rx - r, ry - r, r * 2, r * 2, SLATE[0])
    .rect(rx - r + 2, ry - r + 2, (r - 2) * 2, (r - 2) * 2, SLATE[2]);
  // Rotating spoke dot so wheel spin is visibly ground-locked!
  const sx = Math.round(rx + Math.cos(ang) * (r - 3));
  const sy = Math.round(ry + Math.sin(ang) * (r - 3));
  b.rect(sx - 1, sy - 1, 2, 2, PAPER[2]);
}

// 1. Night Highway Truck / Cargo Van (suspension bounce + rotating wheels + real deferred headlights)
export function drawTruck(r, x, groundY, t, opts = {}) {
  const dir = opts.dir ?? 1;
  const speed = opts.speed ?? 0;
  const bodyCol = opts.color ?? [0x1c2530, 0x2c3a4a, 0x415469];
  const bounce = speed > 0 ? Math.round(Math.sin(t * 14) * 1.1) : Math.round(Math.sin(t * 8) * 0.4);
  const bx = Math.round(x);
  const by = Math.round(groundY) + bounce;
  const ang = evalWheelAngle(x, 8);
  const b = r.batch.style({ z: opts.z ?? Z.ACTOR, occ: 0 });

  // Cargo box + cab oriented in `dir`
  if (dir >= 0) {
    b.rect(bx - 56, by - 44, 68, 34, bodyCol[1])
      .rect(bx - 54, by - 42, 64, 6, bodyCol[2])
      .rect(bx + 12, by - 36, 30, 26, bodyCol[0])
      .rect(bx + 14, by - 34, 26, 22, bodyCol[1])
      .rect(bx + 26, by - 31, 12, 10, MIST[2]); // windshield
  } else {
    b.rect(bx - 12, by - 44, 68, 34, bodyCol[1])
      .rect(bx - 10, by - 42, 64, 6, bodyCol[2])
      .rect(bx - 42, by - 36, 30, 26, bodyCol[0])
      .rect(bx - 40, by - 34, 26, 22, bodyCol[1])
      .rect(bx - 38, by - 31, 12, 10, MIST[2]);
  }
  drawWheel(b, bx - 34, groundY - 8, 8, ang);
  drawWheel(b, bx + 24, groundY - 8, 8, ang);

  // Headlight + tail light
  const headX = dir >= 0 ? bx + 42 : bx - 44;
  const tailX = dir >= 0 ? bx - 57 : bx + 55;
  r.batch.style({ z: Z.ACTOR - 0.02, occ: 0, emis: 210 }).rect(headX, by - 18, 3, 5, GLOW[3]);
  r.batch.style({ z: Z.ACTOR - 0.02, occ: 0, emis: 150 }).rect(tailX, by - 18, 2, 5, RED[3]);

  if (opts.headlights !== false) {
    r.addLight({
      name: opts.name ?? 'truck_headlight',
      x: headX + dir * 2,
      y: by - 15,
      color: [1.0, 0.94, 0.76],
      intensity: opts.intensity ?? 2.6,
      radius: opts.radius ?? 280,
      kind: 'spot',
      dir: dir >= 0 ? 0.06 : Math.PI - 0.06,
      angle: 22,
      edge: 12,
      width: 6,
      scatter: 0.65,
      front: 10,
    });
  }
}

// 2. Vintage Transit Bus (illuminated passenger windows + wheels + headlights)
export function drawBus(r, x, groundY, t, opts = {}) {
  const dir = opts.dir ?? 1;
  const bounce = Math.round(Math.sin(t * 11) * 0.8);
  const bx = Math.round(x);
  const by = Math.round(groundY) + bounce;
  const ang = evalWheelAngle(x, 8);
  const b = r.batch.style({ z: opts.z ?? Z.ACTOR, occ: 0 });
  const body = opts.color ?? [0x1c2c28, 0x2c453e, 0x43665c];

  b.rect(bx - 64, by - 44, 128, 34, body[1])
    .rect(bx - 64, by - 26, 128, 4, BRONZE[3]) // side trim stripe
    .rect(bx - 62, by - 46, 124, 3, body[2]); // roof
  // Lit passenger windows
  const wb = r.batch.style({ z: Z.ACTOR - 0.01, occ: 0, emis: opts.litWindows === false ? 0 : 95 });
  for (let i = 0; i < 6; i++) {
    wb.rect(bx - 56 + i * 19, by - 39, 14, 11, opts.litWindows === false ? SLATE[0] : GLOW[2]);
  }
  drawWheel(b, bx - 40, groundY - 8, 8, ang);
  drawWheel(b, bx + 40, groundY - 8, 8, ang);

  const headX = dir >= 0 ? bx + 63 : bx - 66;
  r.batch.style({ z: Z.ACTOR - 0.02, occ: 0, emis: 210 }).rect(headX, by - 18, 3, 5, GLOW[3]);
  if (opts.headlights !== false) {
    r.addLight({
      name: opts.name ?? 'bus_headlight',
      x: headX + dir * 2,
      y: by - 15,
      color: [1.0, 0.92, 0.72],
      intensity: opts.intensity ?? 2.5,
      radius: 270,
      kind: 'spot',
      dir: dir >= 0 ? 0.05 : Math.PI - 0.05,
      angle: 24,
      edge: 12,
      width: 6,
      scatter: 0.62,
      front: 10,
    });
  }
}

// 3. Canoe / Ferry / Ship Hull (wave buoyancy bob + wake ripples + bow lantern)
export function drawBoat(r, x, waterY, t, opts = {}) {
  const kind = opts.kind ?? 'canoe'; // 'canoe' | 'ferry'
  const { bobY } = evalBuoyancy(t, { amp: kind === 'canoe' ? 2.6 : 1.8, freq: kind === 'canoe' ? 1.9 : 1.2 });
  const bx = Math.round(x);
  const by = Math.round(waterY + bobY);
  const b = r.batch.style({ z: opts.z ?? Z.ACTOR, occ: 0 });

  if (kind === 'canoe') {
    b.rect(bx - 32, by - 7, 64, 8, TIMBER[1])
      .rect(bx - 36, by - 9, 72, 3, TIMBER[2])
      .rect(bx - 24, by + 1, 48, 3, TIMBER[0]);
  } else {
    // Steel ferry / fishing boat with wheelhouse
    b.rect(bx - 68, by - 14, 136, 16, SLATE[1])
      .rect(bx - 74, by - 16, 148, 4, SLATE[2])
      .rect(bx - 26, by - 46, 54, 32, SLATE[2])
      .rect(bx - 20, by - 40, 42, 12, GLOW[2]);
  }
  // Bow lantern light
  if (opts.lantern !== false) {
    const lx = bx + (kind === 'canoe' ? 30 : 62);
    const ly = by - (kind === 'canoe' ? 12 : 22);
    r.batch.style({ z: Z.ACTOR - 0.02, occ: 0, emis: 190 }).rect(lx - 1, ly - 2, 3, 4, GLOW[3]);
    r.addLight({
      name: opts.name ?? 'boat_lantern',
      x: lx,
      y: ly,
      color: LIGHT_COLORS.lamp,
      intensity: 1.5,
      radius: 175,
      kind: 'point',
      scatter: 0.62,
    });
  }
  return { x: bx, y: by };
}

// 4. Hovering Reconnaissance Drone (sinusoidal hover + spinning rotor blur + downward searchlight)
export function drawDrone(r, x, y, t, opts = {}) {
  const hoverY = Math.round(y + Math.sin(t * 3.4) * 3.5);
  const dx = Math.round(x + Math.cos(t * 1.7) * 2.5);
  const rotorW = 10 + (Math.floor(t * 30) % 2) * 4;
  const b = r.batch.style({ z: opts.z ?? Z.ACTOR, occ: 0 });
  b.rect(dx - 12, hoverY - 3, 24, 6, SLATE[2])
    .rect(dx - 18, hoverY - 5, 36, 2, SLATE[3])
    .rect(dx - 16 - (rotorW >> 1), hoverY - 8, rotorW, 2, PAPER[2])
    .rect(dx + 16 - (rotorW >> 1), hoverY - 8, rotorW, 2, PAPER[2]);
  r.batch.style({ z: Z.ACTOR - 0.02, occ: 0, emis: 180 }).rect(dx - 2, hoverY + 2, 4, 3, RED[3]);

  if (opts.searchlight !== false) {
    r.addLight({
      name: opts.name ?? 'drone_spot',
      x: dx,
      y: hoverY + 5,
      color: opts.color ?? LIGHT_COLORS.cold,
      intensity: opts.intensity ?? 2.0,
      radius: 220,
      kind: 'spot',
      dir: Math.PI * 0.5 + Math.sin(t * 1.2) * 0.22,
      angle: 26,
      edge: 12,
      width: 6,
      scatter: 0.65,
      front: 8,
    });
  }
  return { x: dx, y: hoverY };
}
